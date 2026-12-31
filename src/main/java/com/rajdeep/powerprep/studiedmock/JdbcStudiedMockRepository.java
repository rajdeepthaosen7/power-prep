package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.jdbc.Rows;
import com.rajdeep.powerprep.mistakes.RetestRule;
import java.util.Collection;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcStudiedMockRepository implements StudiedMockRepository {
    /** Code prefix of these tests (kind PYQ_SET, owned by the user): "own:<user>:studied:<hash>". */
    static final String CODE_PREFIX = "own:";

    /** A full solution (content/solutions) always has this part; the short ones never do. */
    private static final String EXPLAINED = "(coalesce(q.solution_md, '') LIKE '%### The idea%')";

    /**
     * A question a mock may ask: written, in a chapter, and either a past question of GATE or a state exam
     * (ESE-only and bank-only ones left out, as on the Office tab, old current affairs that are over and sealed papers) or one of our own mock questions.
     */
    private static final String POOL = """
            WITH src AS (
              SELECT qs.question_id, bool_or(s.kind IN ('GATE', 'STATE')) AS exam
              FROM question_source qs JOIN source s ON s.id = qs.source_id
              WHERE qs.q_no NOT LIKE '~%' GROUP BY qs.question_id),
            pool AS (
              SELECT q.id, t.chapter_id, (q.origin = 'PYQ') AS pyq,
                     (SELECT a.is_correct FROM attempt a WHERE a.question_id = q.id AND a.user_id = :uid
                      ORDER BY a.attempted_at DESC, a.id DESC LIMIT 1) AS last_correct,
                     EXISTS (SELECT 1 FROM attempt a WHERE a.question_id = q.id AND a.user_id = :uid
                             AND a.self_mark IN ('GUESSED', 'DONT_KNOW')) AS unsure
              FROM question q JOIN topic t ON t.id = q.topic_id LEFT JOIN src ON src.question_id = q.id
              WHERE q.status = 'READY' AND q.stem_md IS NOT NULL AND t.chapter_id IS NOT NULL AND NOT q.news_over
                AND q.id NOT IN (SELECT question_id FROM sealed_question)
                AND ((q.origin = 'PYQ' AND coalesce(src.exam, FALSE)) OR q.origin = 'PRACTICE'))
            """;

    private final JdbcClient jdbc;

    JdbcStudiedMockRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<StudiedMockSummary.Chapter> studiedChapters(long userId) {
        return jdbc.sql(POOL + """
                SELECT c.id AS chapter_id, s.slug AS subject_slug, s.name AS subject_name, c.slug AS chapter_slug,
                       c.name AS chapter_name, cp.studied_at,
                       count(p.id) FILTER (WHERE p.pyq) AS pyq, count(p.id) FILTER (WHERE NOT p.pyq) AS ours,
                       count(p.id) FILTER (WHERE p.last_correct IS NULL) AS untried,
                       count(p.id) FILTER (WHERE p.last_correct = FALSE) AS wrong
                FROM chapter_progress cp JOIN chapter c ON c.id = cp.chapter_id JOIN subject s ON s.id = c.subject_id
                LEFT JOIN pool p ON p.chapter_id = c.id
                WHERE cp.user_id = :uid AND cp.studied_at IS NOT NULL
                GROUP BY c.id, s.slug, s.name, s.sort_order, c.slug, c.name, c.sort_order, cp.studied_at
                ORDER BY cp.studied_at DESC, s.sort_order, c.sort_order""")
            .param("uid", userId).query(Rows.of(StudiedMockSummary.Chapter.class)).list();
    }

    @Override
    public List<StudiedMockSummary.Mock> mocks(long userId) {
        return jdbc.sql("""
                SELECT ta.id AS attempt_id, t.id AS test_id, upper(split_part(t.code, ':', 3)) AS kind,
                       CASE WHEN split_part(t.code, ':', 3) = 'fix' THEN split_part(t.code, ':', 4)::bigint END AS of_attempt, t.title, ta.status, ta.mode, ta.style, ta.started_at, ta.submitted_at,
                       ta.score, ta.max_score, ta.n_correct, ta.n_wrong, ta.n_unattempted AS n_skipped,
                       (SELECT count(*) FROM test_question tq WHERE tq.test_id = t.id)::int AS questions,
                       p1.score AS paper1_score, p1.max_score AS paper1_max,
                       coalesce(ag.solved, 0)::int AS solved_again, coalesce(ag.right_now, 0)::int AS right_again
                FROM test_attempt ta JOIN test t ON t.id = ta.test_id
                LEFT JOIN LATERAL (
                  SELECT count(*) * t.marks_correct AS max_score,
                         count(*) FILTER (WHERE a.is_correct) * t.marks_correct
                           - count(*) FILTER (WHERE a.is_correct = FALSE) * t.marks_wrong AS score
                  FROM test_question tq LEFT JOIN attempt a ON a.test_attempt_id = ta.id AND a.question_id = tq.question_id
                  WHERE tq.test_id = t.id AND tq.section = :paperOne HAVING count(*) > 0
                ) p1 ON ta.status = 'SUBMITTED' AND ta.style = 'APSC'
                LEFT JOIN LATERAL (
                  SELECT count(*) AS solved, count(*) FILTER (WHERE x.is_correct) AS right_now FROM (
                    SELECT DISTINCT ON (a.question_id) a.is_correct
                    FROM test_question tq JOIN attempt a ON a.user_id = ta.user_id AND a.question_id = tq.question_id
                      AND a.attempted_at > ta.submitted_at AND a.test_attempt_id IS DISTINCT FROM ta.id
                    WHERE tq.test_id = t.id AND NOT EXISTS (SELECT 1 FROM attempt m WHERE m.test_attempt_id = ta.id
                      AND m.question_id = tq.question_id AND m.is_correct)
                    ORDER BY a.question_id, a.attempted_at DESC, a.id DESC) x
                ) ag ON ta.status = 'SUBMITTED'
                WHERE ta.user_id = :uid AND t.owner_user_id = :uid AND t.code LIKE :prefix AND split_part(t.code, ':', 3) <> 'gate'
                ORDER BY ta.started_at DESC LIMIT 60""")
            .param("uid", userId).param("prefix", CODE_PREFIX + userId + ":%")
            .param("paperOne", StudiedMockService.PAPER_ONE)
            .query(Rows.of(StudiedMockSummary.Mock.class)).list();
    }

    @Override
    public List<Integer> pick(long userId, Collection<Integer> chapterIds, boolean pyqOnly, int length) {
        return jdbc.sql(POOL + """
                , ranked AS (
                  SELECT p.id, row_number() OVER (PARTITION BY p.chapter_id ORDER BY
                           CASE WHEN p.last_correct = FALSE THEN 0 WHEN p.last_correct IS NULL OR p.unsure THEN 1 ELSE 2 END,
                           random()) AS rn
                  FROM pool p
                  WHERE p.chapter_id IN (:chapters) AND (p.pyq OR NOT CAST(:pyqOnly AS boolean)))
                SELECT id FROM ranked ORDER BY rn, random() LIMIT :length""")
            .param("uid", userId).param("chapters", chapterIds).param("pyqOnly", pyqOnly).param("length", length)
            .query(Integer.class).list();
    }

    /** What can be solved today of the retest list (view mistake_state, RetestRule): Level 1, and Level 2 from the day after. */
    private static final String DUE = """
            FROM mistake_state ms JOIN question q ON q.id = ms.question_id JOIN subject sb ON sb.id = q.subject_id
            WHERE ms.user_id = :uid AND q.status = 'READY' AND q.stem_md IS NOT NULL
              AND q.id NOT IN (SELECT question_id FROM sealed_question) AND\s""" + RetestRule.DUE_SQL;
    private static final String PAPER_ONE_ONLY = " AND sb.slug NOT IN ('engineering-maths', 'general-studies')";
    /** The last two electrical mocks and APSC papers first, then the latest. */
    private static final String ORDER = " ORDER BY ms.sure_days, ms.priority, ms.last_bad_at DESC, random() LIMIT :length";

    @Override
    public List<Integer> pickWrong(long userId, int length) {
        return jdbc.sql("SELECT q.id " + DUE + PAPER_ONE_ONLY + ORDER)
            .param("uid", userId).param("length", length).query(Integer.class).list();
    }

    @Override
    public long wrongOpen(long userId) {
        return jdbc.sql("SELECT count(*) " + DUE + PAPER_ONE_ONLY).param("uid", userId).query(Long.class).single();
    }

    @Override
    public List<Integer> pickLevel(long userId, int level, String subject, Long attemptId, int length) {
        return jdbc.sql("SELECT q.id " + DUE + """
                 AND ms.sure_days = :days AND (CAST(:subject AS text) IS NULL OR sb.slug = :subject)
                  AND (CAST(:attempt AS bigint) IS NULL OR EXISTS (SELECT 1 FROM test_attempt ta JOIN test_question tq ON tq.test_id = ta.test_id
                       WHERE ta.id = :attempt AND ta.user_id = :uid AND tq.question_id = q.id))""" + ORDER)
            .param("uid", userId).param("days", level - 1).param("subject", subject).param("attempt", attemptId).param("length", length)
            .query(Integer.class).list();
    }

    @Override
    public List<Integer> pickEasyMistakes(long userId, int electrical, int general) {
        return jdbc.sql("""
                WITH asked AS (
                  SELECT t.chapter_id, count(DISTINCT qs.question_id) AS n FROM question_source qs JOIN source s ON s.id = qs.source_id
                  JOIN question q ON q.id = qs.question_id JOIN topic t ON t.id = q.topic_id
                  WHERE s.kind = 'STATE' AND s.year = 2023 AND s.code NOT LIKE 'JM%' AND qs.q_no NOT LIKE '~%' GROUP BY t.chapter_id),
                open AS (
                  SELECT q.id, sb.slug = 'general-studies' AS gs, sb.sort_order AS subject_sort, c.sort_order AS chapter_sort, t.sort_order AS topic_sort,
                         ms.last_bad_blank AS blank, coalesce(k.n, 0) AS n, ms.last_bad_at,
                         row_number() OVER (PARTITION BY q.topic_id ORDER BY ms.last_bad_blank, ms.last_bad_at DESC, q.id) AS of_topic
                """ + DUE.replace("JOIN subject sb ON sb.id = q.subject_id",
                    "JOIN subject sb ON sb.id = q.subject_id JOIN topic t ON t.id = q.topic_id JOIN chapter c ON c.id = t.chapter_id LEFT JOIN asked k ON k.chapter_id = c.id") + """
                    AND ms.sure_days = 0 AND q.difficulty = 1 AND q.answer_type = 'MCQ' AND q.origin = 'PYQ' AND NOT coalesce(q.news_over, FALSE)
                    AND sb.slug <> 'engineering-maths' AND q.id NOT IN (SELECT question_id FROM question_linked)
                    AND q.id NOT IN (SELECT tq.question_id FROM test_question tq JOIN test x ON x.id = tq.test_id WHERE x.code LIKE 'crash-week-easy-%')),
                ranked AS (
                  SELECT o.*, row_number() OVER (PARTITION BY gs ORDER BY blank, n DESC, last_bad_at DESC, id) AS place FROM open o WHERE of_topic <= 2)
                SELECT id FROM ranked WHERE place <= CASE WHEN gs THEN :general ELSE :electrical END
                ORDER BY gs, subject_sort, chapter_sort, topic_sort, id""")
            .param("uid", userId).param("electrical", electrical).param("general", general).query(Integer.class).list();
    }

    @Override
    public List<Integer> mistakesOf(long userId, long attemptId) {
        return jdbc.sql("""
                SELECT tq.question_id FROM test_attempt ta JOIN test_question tq ON tq.test_id = ta.test_id
                WHERE ta.id = :attempt AND ta.user_id = :uid AND ta.status = 'SUBMITTED'
                  AND NOT EXISTS (SELECT 1 FROM attempt a WHERE a.test_attempt_id = ta.id AND a.question_id = tq.question_id AND a.is_correct)
                ORDER BY tq.position""")
            .param("attempt", attemptId).param("uid", userId).query(Integer.class).list();
    }

    @Override
    public String submittedTitle(long userId, long attemptId) {
        return jdbc.sql("""
                SELECT t.title FROM test_attempt ta JOIN test t ON t.id = ta.test_id
                WHERE ta.id = :attempt AND ta.user_id = :uid AND ta.status = 'SUBMITTED'""")
            .param("attempt", attemptId).param("uid", userId).query(String.class).optional().orElse(null);
    }

    @Override
    public List<MockCandidate> apgclCandidates(long userId) {
        return jdbc.sql("""
                WITH pool AS (
                  SELECT q.id, q.topic_id, q.subject_id, q.difficulty, q.answer_type, q.stem_md, (%s) AS explained FROM question q JOIN subject sb ON sb.id = q.subject_id
                  WHERE q.status = 'READY' AND q.stem_md IS NOT NULL AND q.origin = 'PYQ' AND q.topic_id IS NOT NULL
                    AND q.answer_type IN ('MCQ', 'NAT') AND sb.slug NOT IN ('engineering-maths', 'general-studies')
                    AND q.id NOT IN (SELECT question_id FROM sealed_question)),
                asked AS (
                  SELECT DISTINCT p.id, p.topic_id, s.id AS source_id, s.kind, s.code, s.year, qs.marks
                  FROM pool p JOIN question_source qs ON qs.question_id = p.id JOIN source s ON s.id = qs.source_id
                  WHERE qs.q_no NOT LIKE '~%' AND s.kind IN ('GATE', 'STATE')),
                src AS (
                  SELECT id, min(year) FILTER (WHERE kind = 'GATE') AS gate_year, bool_or(code = 'APGCL-2023') AS apgcl2023,
                         count(*) FILTER (WHERE kind = 'STATE' AND code <> 'APGCL-2023')::int AS other_apsc,
                         bool_or(kind = 'STATE' OR marks <= 1) AS one_mark
                  FROM asked GROUP BY id),
                topic_paper AS (
                  SELECT topic_id, code, count(*) AS n FROM asked WHERE kind = 'STATE' GROUP BY topic_id, code),
                topic_ask AS (
                  SELECT topic_id, count(*)::int AS papers, max(n)::int AS most,
                         coalesce(sum(n) FILTER (WHERE code = 'APGCL-2023'), 0)::int AS apgcl
                  FROM topic_paper GROUP BY topic_id),
                seen AS (
                  SELECT a.question_id, a.attempted_at AS at, (a.is_correct AND coalesce(a.self_mark, '') NOT IN ('GUESSED', 'DONT_KNOW')) AS knew
                  FROM attempt a WHERE a.user_id = :uid AND a.is_correct IS NOT NULL
                  UNION ALL
                  -- left blank in a timed mock that was handed in with at least one answer
                  SELECT tq.question_id, ta.submitted_at, false FROM test_attempt ta JOIN test_question tq ON tq.test_id = ta.test_id
                  WHERE ta.user_id = :uid AND ta.status = 'SUBMITTED' AND ta.mode = 'TEST' AND coalesce(ta.n_correct, 0) + coalesce(ta.n_wrong, 0) > 0
                    AND NOT EXISTS (SELECT 1 FROM attempt a WHERE a.test_attempt_id = ta.id AND a.question_id = tq.question_id)),
                last AS (SELECT DISTINCT ON (question_id) question_id, knew, at FROM seen ORDER BY question_id, at DESC, knew),
                opts AS (SELECT question_id, count(*) AS n FROM question_option GROUP BY question_id),
                figs AS (SELECT DISTINCT question_id FROM figure WHERE question_id IS NOT NULL AND storage_key NOT LIKE 'sol-%')
                SELECT p.id, sb.slug AS subject, p.topic_id, src.gate_year, src.apgcl2023, src.other_apsc,
                       coalesce(ta.papers, 0) AS topic_papers, coalesce(ta.apgcl, 0) AS topic_apgcl, coalesce(ta.most, 0) AS topic_most,
                       coalesce(p.difficulty, 2)::int AS difficulty, length(p.stem_md) AS stem_length,
                       (f.question_id IS NOT NULL) AS figure,
                       (p.answer_type = 'MCQ' AND coalesce(o.n, 0) >= 4) AS four_options, src.one_mark, l.knew AS last_correct, l.at AS last_at, p.explained
                FROM pool p JOIN src ON src.id = p.id JOIN subject sb ON sb.id = p.subject_id
                LEFT JOIN topic_ask ta ON ta.topic_id = p.topic_id LEFT JOIN last l ON l.question_id = p.id
                LEFT JOIN opts o ON o.question_id = p.id LEFT JOIN figs f ON f.question_id = p.id""".replace("(%s)", EXPLAINED))
            .param("uid", userId).query(Rows.of(MockCandidate.class)).list();
    }

    /**
     * Past questions only: every one of an APSC paper, and the GATE ones that look like it (a topic APGCL or AEGCL asked in
     * 2023, four options, short). Old current affairs that were only news of their year (news_over) stay out; the ones whose fact
     * lasts stay in.
     */
    @Override
    public List<GsCandidate> gsCandidates(long userId) {
        return jdbc.sql("""
                WITH last AS (
                  SELECT DISTINCT ON (a.question_id) a.question_id, a.is_correct, a.attempted_at FROM attempt a
                  WHERE a.user_id = :uid ORDER BY a.question_id, a.attempted_at DESC, a.id DESC),
                src AS (
                  SELECT qs.question_id, bool_or(s.kind = 'STATE') AS apsc, bool_or(s.code = 'APGCLGS-2023') AS apgcl2023
                  FROM question_source qs JOIN source s ON s.id = qs.source_id
                  WHERE qs.q_no NOT LIKE '~%' AND s.kind IN ('GATE', 'STATE') GROUP BY qs.question_id),
                asked AS (
                  SELECT q.topic_id, count(DISTINCT q.id)::int AS n FROM question q JOIN question_source qs ON qs.question_id = q.id
                  JOIN source s ON s.id = qs.source_id
                  WHERE s.code IN ('APGCLGS-2023', 'AEGCLGS-2023') AND qs.q_no NOT LIKE '~%' GROUP BY q.topic_id),
                opts AS (SELECT question_id, count(*) AS n FROM question_option GROUP BY question_id)
                SELECT q.id, q.topic_id, c.slug AS chapter, src.apsc,
                       (src.apgcl2023 AND NOT EXISTS (SELECT 1 FROM test_attempt ta JOIN test x ON x.id = ta.test_id
                          WHERE ta.user_id = :uid AND ta.status = 'SUBMITTED' AND x.code = 'gs-paper-apgcl-2023')) AS kept,
                       coalesce(ask.n, 0) AS topic_asked, coalesce(q.difficulty, 2)::int AS difficulty,
                       l.is_correct AS last_correct, l.attempted_at AS last_at, (%s) AS explained
                FROM question q JOIN src ON src.question_id = q.id JOIN subject sb ON sb.id = q.subject_id
                JOIN topic t ON t.id = q.topic_id JOIN chapter c ON c.id = t.chapter_id
                LEFT JOIN last l ON l.question_id = q.id LEFT JOIN asked ask ON ask.topic_id = q.topic_id
                LEFT JOIN opts o ON o.question_id = q.id
                WHERE sb.slug = 'general-studies' AND q.status = 'READY' AND q.stem_md IS NOT NULL AND q.answer_type = 'MCQ'
                  AND q.origin = 'PYQ' AND NOT q.news_over AND q.id NOT IN (SELECT question_id FROM sealed_question)
                  AND (src.apsc OR (ask.n > 0 AND o.n = 4 AND length(q.stem_md) <= :longest))""".replace("(%s)", EXPLAINED))
            .param("uid", userId).param("longest", MockCandidate.LONGEST_STEM).query(Rows.of(GsCandidate.class)).list();
    }

    @Override
    public List<SameQuestions.Text> texts(long userId, Collection<Integer> questionIds) {
        if (questionIds.isEmpty()) return List.of();
        return jdbc.sql("""
                WITH pool AS (
                  SELECT q.id, q.stem_md, q.nat_min FROM question q WHERE q.id = ANY(:ids)),
                opts AS (
                  SELECT o.question_id, string_agg(o.body_md, E'\n') AS options, string_agg(o.body_md, E'\n') FILTER (WHERE o.is_correct) AS answers
                  FROM question_option o JOIN pool p ON p.id = o.question_id GROUP BY o.question_id),
                last AS (
                  SELECT DISTINCT ON (a.question_id) a.question_id, a.is_correct, a.attempted_at FROM attempt a JOIN pool p ON p.id = a.question_id
                  WHERE a.user_id = :uid ORDER BY a.question_id, a.attempted_at DESC, a.id DESC)
                SELECT p.id, EXISTS (SELECT 1 FROM question_source qs JOIN source s ON s.id = qs.source_id
                                     WHERE qs.question_id = p.id AND qs.q_no NOT LIKE '~%' AND s.kind = 'STATE') AS apsc,
                       p.stem_md AS stem, o.options, coalesce(o.answers, p.nat_min::text) AS answers,
                       l.is_correct AS last_correct, l.attempted_at AS last_at, k.set_key AS linked_set, k.part::int AS linked_part,
                       (SELECT count(*) FROM question_linked n WHERE n.set_key = k.set_key)::int AS linked_size
                FROM pool p LEFT JOIN opts o ON o.question_id = p.id LEFT JOIN last l ON l.question_id = p.id
                LEFT JOIN question_linked k ON k.question_id = p.id""")
            .param("uid", userId).param("ids", questionIds.toArray(Integer[]::new)).query(Rows.of(SameQuestions.Text.class)).list();
    }

    @Override
    public LinkedQuestions linked() {
        return new LinkedQuestions(jdbc.sql("SELECT question_id, set_key, part::int AS part FROM question_linked")
            .query(Rows.of(LinkedQuestions.Part.class)).list());
    }

    @Override
    public List<StudiedMockSummary.OldGate> oldGate(long userId) {
        return jdbc.sql("""
                WITH old AS (
                  SELECT DISTINCT q.id, sb.slug, sb.name, sb.sort_order
                  FROM question q JOIN subject sb ON sb.id = q.subject_id
                  JOIN question_source qs ON qs.question_id = q.id JOIN source s ON s.id = qs.source_id
                  WHERE q.status = 'READY' AND q.stem_md IS NOT NULL AND s.kind = 'GATE' AND s.year BETWEEN 1992 AND 2006
                    AND qs.q_no NOT LIKE '~%' AND sb.slug NOT IN ('engineering-maths', 'general-studies')),
                last AS (
                  SELECT DISTINCT ON (a.question_id) a.question_id, a.is_correct FROM attempt a
                  WHERE a.user_id = :uid ORDER BY a.question_id, a.attempted_at DESC, a.id DESC)
                SELECT o.slug AS subject_slug, o.name AS subject_name, count(*) AS total,
                       count(l.question_id) AS tried, count(*) FILTER (WHERE l.is_correct = FALSE) AS wrong
                FROM old o LEFT JOIN last l ON l.question_id = o.id
                GROUP BY o.slug, o.name, o.sort_order ORDER BY o.sort_order""")
            .param("uid", userId).query(Rows.of(StudiedMockSummary.OldGate.class)).list();
    }

    @Override
    public List<String> chapterNames(Collection<Integer> chapterIds) {
        return jdbc.sql("""
                SELECT c.name FROM chapter c JOIN subject s ON s.id = c.subject_id
                WHERE c.id IN (:ids) ORDER BY s.sort_order, c.sort_order""")
            .param("ids", chapterIds).query(String.class).list();
    }

    @Override
    public List<GrowingMock.Candidate> growingCandidates(long userId) {
        return jdbc.sql("""
                WITH asked AS (
                  SELECT qs.question_id, min(qs.marks) FILTER (WHERE s.year BETWEEN :from AND :to) AS marks, bool_or(s.year > :to) AS later
                  FROM question_source qs JOIN source s ON s.id = qs.source_id
                  WHERE s.kind = 'GATE' AND qs.q_no NOT LIKE '~%' GROUP BY qs.question_id),
                used AS (
                  SELECT DISTINCT tq.question_id FROM test t JOIN test_question tq ON tq.test_id = t.id
                  WHERE t.owner_user_id = :uid AND t.code LIKE :gate),
                seen AS (
                  SELECT a.question_id, a.attempted_at AS at, (a.is_correct AND coalesce(a.self_mark, '') NOT IN ('GUESSED', 'DONT_KNOW')) AS knew
                  FROM attempt a WHERE a.user_id = :uid AND a.is_correct IS NOT NULL
                  UNION ALL
                  SELECT tq.question_id, ta.submitted_at, false FROM test_attempt ta JOIN test_question tq ON tq.test_id = ta.test_id
                  WHERE ta.user_id = :uid AND ta.status = 'SUBMITTED' AND ta.mode = 'TEST' AND coalesce(ta.n_correct, 0) + coalesce(ta.n_wrong, 0) > 0
                    AND NOT EXISTS (SELECT 1 FROM attempt a WHERE a.test_attempt_id = ta.id AND a.question_id = tq.question_id)),
                last AS (SELECT DISTINCT ON (question_id) question_id, knew, at FROM seen ORDER BY question_id, at DESC, knew)
                SELECT q.id, sb.slug AS subject, c.slug AS chapter, t.slug AS topic, asked.marks::int AS marks, (u.question_id IS NOT NULL) AS used,
                       l.knew, l.at AS last_at, (%s) AS explained
                FROM asked JOIN question q ON q.id = asked.question_id JOIN subject sb ON sb.id = q.subject_id
                JOIN topic t ON t.id = q.topic_id JOIN chapter c ON c.id = t.chapter_id
                LEFT JOIN used u ON u.question_id = q.id LEFT JOIN last l ON l.question_id = q.id
                WHERE asked.marks IN (1, 2) AND NOT asked.later AND q.status = 'READY' AND q.stem_md IS NOT NULL AND q.origin = 'PYQ'
                  AND sb.slug <> '8085-microprocessor' AND c.slug <> 'numerical-methods'""".replace("(%s)", EXPLAINED))
            .param("uid", userId).param("gate", growingCode(userId, "%")).param("from", GrowingMock.FIRST_YEAR).param("to", GrowingMock.LAST_YEAR)
            .query(Rows.of(GrowingMock.Candidate.class)).list();
    }

    /** "own:<user>:gate:<number>": one test for each growing mock, so a second press opens the same questions. */
    static String growingCode(long userId, String no) { return CODE_PREFIX + userId + ":gate:" + no; }

    @Override
    public List<GrowingMock.Try> growingTries(long userId) {
        return jdbc.sql("""
                SELECT split_part(t.code, ':', 4)::int AS no, t.id AS test_id, ta.id AS attempt_id, ta.status, ta.mode, ta.style, ta.started_at,
                       ta.submitted_at, ta.score, ta.max_score, ta.n_correct, ta.n_wrong, ta.n_unattempted AS n_skipped
                FROM test t JOIN test_attempt ta ON ta.test_id = t.id
                WHERE t.owner_user_id = :uid AND ta.user_id = :uid AND t.code LIKE :gate ORDER BY ta.started_at DESC""")
            .param("uid", userId).param("gate", growingCode(userId, "%")).query(Rows.of(GrowingMock.Try.class)).list();
    }

    @Override
    public int createGrowing(String code, String title, String description, long ownerId, List<GrowingMock.Section> sections) {
        int id = jdbc.sql("""
                INSERT INTO test(code, title, kind, status, marks_correct, marks_wrong, description, owner_user_id)
                VALUES (:code, :title, 'PYQ_SET', 'PUBLISHED', 1, 0.25, :description, :owner) RETURNING id""")
            .param("code", code).param("title", title).param("description", description).param("owner", ownerId).query(Integer.class).single();
        int position = 1;
        for (GrowingMock.Section section : sections)
            for (GrowingMock.Marked q : section.questions())
                jdbc.sql("INSERT INTO test_question(test_id, position, question_id, marks, section) VALUES (:tid, :pos, :qid, :marks, :section)")
                    .param("tid", id).param("pos", position++).param("qid", q.id()).param("marks", q.marks()).param("section", section.name()).update();
        return id;
    }

    @Override
    public Integer testIdByCode(String code) {
        return jdbc.sql("SELECT id FROM test WHERE code = :code").param("code", code).query(Integer.class).optional().orElse(null);
    }

    @Override
    public int createTest(String code, String title, String description, long ownerId, List<Section> sections) {
        int id = jdbc.sql("""
                INSERT INTO test(code, title, kind, status, marks_correct, marks_wrong, description, owner_user_id)
                VALUES (:code, :title, 'PYQ_SET', 'PUBLISHED', 1, 0.25, :description, :owner) RETURNING id""")
            .param("code", code).param("title", title).param("description", description).param("owner", ownerId)
            .query(Integer.class).single();
        int position = 1;
        for (Section section : sections) {
            for (int qid : section.questionIds()) {
                jdbc.sql("INSERT INTO test_question(test_id, position, question_id, marks, section) VALUES (:tid, :pos, :qid, 1, :section)")
                    .param("tid", id).param("pos", position++).param("qid", qid).param("section", section.name()).update();
            }
        }
        return id;
    }
}
