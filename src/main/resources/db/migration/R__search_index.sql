-- Site search: how the search index is built (tables in V19__search.sql). The Flyway callback
-- afterMigrateApplied.sql calls rebuild_search_index() after every deploy that changed content.

-- The plain words of a lesson or a question: figures, formulas ($...$ and $$...$$), links and markup are
-- taken out, so a formula is found only by the words around it. A picture keeps its caption.
CREATE OR REPLACE FUNCTION search_plain(t TEXT) RETURNS TEXT LANGUAGE sql IMMUTABLE AS $f$
    SELECT btrim(regexp_replace(
        regexp_replace(
        regexp_replace(
        regexp_replace(
        regexp_replace(
        regexp_replace(
        regexp_replace(coalesce(t, ''),
            '<svg.*?</svg>', ' ', 'gi'),               -- drawn figures
            '\$\$.*?\$\$', ' ', 'g'),                  -- display formulas
            '\$[^$\n]*\$', ' ', 'g'),                  -- inline formulas
            '!?\[([^]]*)\]\([^)]*\)', '\1', 'g'),      -- pictures and links: keep the words
            '```[a-z]*', ' ', 'gi'),                   -- fences like ```definition
            '<[^>]+>|[#*_>|`~]', ' ', 'g'),            -- tags and markdown marks
        '\s+', ' ', 'g'))
$f$;

-- Which chip a subject belongs to: Paper I (EE), Paper II (GS) or Maths.
CREATE OR REPLACE FUNCTION search_scope(subject_slug TEXT) RETURNS TEXT LANGUAGE sql IMMUTABLE AS $f$
    SELECT CASE subject_slug WHEN 'general-studies' THEN 'P2' WHEN 'engineering-maths' THEN 'MATHS' ELSE 'P1' END
$f$;

-- A subject's short name for "where it lives" lines.
CREATE OR REPLACE FUNCTION search_subject_name(name TEXT) RETURNS TEXT LANGUAGE sql IMMUTABLE AS $f$
    SELECT regexp_replace(coalesce(name, ''), '^Paper II: ', '')
$f$;

CREATE OR REPLACE FUNCTION rebuild_search_index() RETURNS VOID LANGUAGE plpgsql AS $f$
BEGIN
    TRUNCATE search_doc, search_word;

    -- Chapters
    INSERT INTO search_doc (grp, kind, ref_id, num, scope, title, place, body, subject_slug, chapter_slug, sort, doc)
    SELECT 'PAGE', 'CHAPTER', c.id, c.num, search_scope(s.slug), c.name, search_subject_name(s.name),
           search_plain(c.description), s.slug, c.slug, coalesce(c.num, 0),
           setweight(to_tsvector('english', c.name), 'A')
           || setweight(to_tsvector('english', search_subject_name(s.name)), 'B')
           || setweight(to_tsvector('english', search_plain(c.description)), 'C')
    FROM chapter c JOIN subject s ON s.id = c.subject_id;

    -- Topics
    INSERT INTO search_doc (grp, kind, ref_id, num, scope, title, place, body, subject_slug, chapter_slug, topic_slug,
                            sort, doc)
    SELECT 'PAGE', 'TOPIC', t.id, t.num, search_scope(s.slug), t.name,
           concat_ws(' › ', search_subject_name(s.name), c.name),
           search_plain(t.description), s.slug, c.slug, t.slug, 100000 + coalesce(t.num, 0),
           setweight(to_tsvector('english', t.name), 'A')
           || setweight(to_tsvector('english', concat_ws(' ', search_subject_name(s.name), c.name)), 'B')
           || setweight(to_tsvector('english', search_plain(t.description)), 'C')
    FROM topic t JOIN subject s ON s.id = t.subject_id LEFT JOIN chapter c ON c.id = t.chapter_id;

    -- Lesson notes: one row per note section
    INSERT INTO search_doc (grp, kind, ref_id, num, scope, title, place, body, subject_slug, chapter_slug, topic_slug,
                            section_id, sort, doc)
    SELECT 'NOTE', 'NOTE', cs.id, NULL, search_scope(s.slug), coalesce(nullif(cs.title, ''), t.name),
           concat_ws(' › ', search_subject_name(s.name), c.name, t.name),
           search_plain(cs.body_md), s.slug, c.slug, t.slug, cs.id,
           coalesce(t.num, 0) * 1000 + coalesce(cs.sort_order, 0),
           setweight(to_tsvector('english', coalesce(cs.title, '')), 'A')
           || setweight(to_tsvector('english', concat_ws(' ', c.name, t.name)), 'B')
           || setweight(to_tsvector('english', search_plain(cs.body_md)), 'C')
    FROM concept_section cs JOIN topic t ON t.id = cs.topic_id JOIN subject s ON s.id = t.subject_id
    LEFT JOIN chapter c ON c.id = t.chapter_id
    WHERE cs.status = 'PUBLISHED';

    -- Past questions that are written and shown in Study (never our own mock questions)
    INSERT INTO search_doc (grp, kind, ref_id, num, scope, title, place, body, subject_slug, chapter_slug, topic_slug,
                            exams, years, sort, doc)
    SELECT 'QUESTION', 'QUESTION', q.id, q.num, search_scope(s.slug), src.title,
           concat_ws(' › ', search_subject_name(s.name), c.name, t.name),
           concat_ws(' Solution: ', search_plain(q.stem_md), nullif(search_plain(q.solution_md), '')),
           s.slug, c.slug, t.slug, src.exams, src.years, coalesce(q.num, 0),
           setweight(to_tsvector('english', src.title || ' ' || src.also), 'A')
           || setweight(to_tsvector('english', coalesce(q.summary, '')), 'B')
           || setweight(to_tsvector('english', search_plain(q.stem_md)), 'B')
           || setweight(to_tsvector('english', search_plain(q.solution_md)), 'D')
    FROM question q
    JOIN topic t ON t.id = q.topic_id JOIN chapter c ON c.id = t.chapter_id
    JOIN subject s ON s.id = coalesce(q.subject_id, t.subject_id)
    CROSS JOIN LATERAL (
        SELECT coalesce((SELECT concat_ws(' ', coalesce(x.title, x.exam || ' ' || x.year), nullif(x.set_label, ''),
                                          'Q' || qs.q_no)
                         FROM question_source qs JOIN source x ON x.id = qs.source_id
                         WHERE qs.question_id = q.id ORDER BY qs.is_primary DESC, x.year, x.code LIMIT 1),
                        'Past question') AS title,
               coalesce((SELECT string_agg(x.exam || ' ' || x.year, ' ')
                         FROM question_source qs JOIN source x ON x.id = qs.source_id
                         WHERE qs.question_id = q.id), '') AS also,
               coalesce((SELECT array_agg(DISTINCT upper(x.exam))
                         FROM question_source qs JOIN source x ON x.id = qs.source_id
                         WHERE qs.question_id = q.id), '{}') AS exams,
               coalesce((SELECT array_agg(DISTINCT x.year)
                         FROM question_source qs JOIN source x ON x.id = qs.source_id
                         WHERE qs.question_id = q.id), '{}') AS years
    ) src
    WHERE q.origin = 'PYQ' AND q.status = 'READY' AND coalesce(q.stem_md, '') <> '';

    -- Published mocks (never a test that a user made for himself)
    INSERT INTO search_doc (grp, kind, ref_id, num, scope, title, place, body, subject_slug, chapter_slug, test_code,
                            sort, doc)
    SELECT 'MOCK', 'MOCK', x.id, x.num,
           -- a mock with no subject takes the paper most of its questions come from
           coalesce(CASE WHEN s.id IS NOT NULL THEN search_scope(s.slug) END,
                    (SELECT search_scope(qs.slug) FROM test_question tq JOIN question q ON q.id = tq.question_id
                     JOIN topic t ON t.id = q.topic_id JOIN subject qs ON qs.id = coalesce(q.subject_id, t.subject_id)
                     WHERE tq.test_id = x.id GROUP BY 1 ORDER BY count(*) DESC, 1 LIMIT 1), 'P1'),
           x.title,
           coalesce(concat_ws(' › ', search_subject_name(s.name), c.name), ''),
           search_plain(x.description), s.slug, c.slug, x.code, coalesce(x.num, 0),
           setweight(to_tsvector('english', x.title), 'A')
           || setweight(to_tsvector('english', concat_ws(' ', search_subject_name(s.name), c.name)), 'B')
           || setweight(to_tsvector('english', search_plain(x.description)), 'C')
    FROM test x LEFT JOIN subject s ON s.id = x.subject_id LEFT JOIN chapter c ON c.id = x.chapter_id
    WHERE x.status = 'PUBLISHED' AND x.owner_user_id IS NULL;

    -- Every real word, for putting spelling slips right
    INSERT INTO search_word (word, n)
    SELECT word, ndoc FROM ts_stat($q$SELECT to_tsvector('simple', title || ' ' || place || ' ' || body) FROM search_doc$q$)
    WHERE length(word) BETWEEN 3 AND 30 AND word ~ '^[a-z][a-z0-9-]*$';

    ANALYZE search_doc;
    ANALYZE search_word;
END
$f$;
