package com.rajdeep.powerprep.bank;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.Collection;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcBankRepository implements BankRepository {
    /**
     * Every row of the bank: questions in the portal (not RETIRED) and, as MISSING rows, the bank_gap entries no
     * question_source row matches. A gap whose question is now written is simply ignored (its reason no longer shows),
     * so writing a question updates the bank by itself. {@code first_year}/{@code first_key} order rows by the earliest paper.
     */
    private static final String ROWS = """
            WITH src AS (
              SELECT qs.question_id,
                     array_agg(DISTINCT s.exam) AS exams, array_agg(DISTINCT s.code) AS codes,
                     array_agg(DISTINCT s.year) AS years, array_agg(DISTINCT qs.marks) AS marks,
                     min(s.year) AS first_year
              FROM question_source qs JOIN source s ON s.id = qs.source_id GROUP BY qs.question_id),
            gap_of AS (
              SELECT DISTINCT ON (qs.question_id) qs.question_id, g.why, g.reason
              FROM bank_gap g JOIN question_source qs ON qs.source_id = g.source_id AND qs.q_no = g.q_no
              JOIN question gq ON gq.id = qs.question_id AND gq.status <> 'READY'
              ORDER BY qs.question_id, g.why),
            bank AS (
              SELECT q.id, q.num,
                     CASE WHEN q.status = 'READY' THEN 'WRITTEN' ELSE 'LISTED' END AS status, q.origin,
                     sub.slug AS subject_slug, sub.name AS subject_name, sub.sort_order AS subject_sort,
                     c.slug AS chapter_slug, c.name AS chapter_name, t.slug AS topic_slug, t.name AS topic_name,
                     q.answer_type, q.difficulty::int AS difficulty,
                     fig.question_id IS NOT NULL AS has_figure,
                     left(regexp_replace(coalesce(nullif(q.summary, ''), q.stem_md, ''), '\\s+', ' ', 'g'), 200) AS summary,
                     coalesce(q.summary, '') || ' ' || coalesce(q.stem_md, '') AS words,
                     NULL::text AS gap_source, NULL::text AS gap_exam, NULL::int AS gap_year, NULL::text AS gap_q_no,
                     NULL::numeric AS gap_marks,
                     coalesce(go.why, CASE WHEN q.status = 'READY' THEN NULL ELSE 'NOT_WRITTEN' END) AS why,
                     coalesce(go.reason, CASE WHEN q.status = 'READY' THEN NULL
                              ELSE 'Listed with its topic; the question is not written yet.' END) AS reason,
                     coalesce(src.exams, '{}') AS exams, coalesce(src.codes, '{}') AS codes,
                     coalesce(src.years, '{}') AS years, coalesce(src.marks, '{}') AS marks,
                     coalesce(src.first_year, 9999) AS first_year, q.news_year::int AS news_year
              FROM question q JOIN subject sub ON sub.id = q.subject_id
              LEFT JOIN topic t ON t.id = q.topic_id LEFT JOIN chapter c ON c.id = t.chapter_id
              LEFT JOIN src ON src.question_id = q.id LEFT JOIN gap_of go ON go.question_id = q.id
              LEFT JOIN (SELECT DISTINCT question_id FROM figure WHERE question_id IS NOT NULL AND storage_key NOT LIKE 'sol-%') fig ON fig.question_id = q.id
              WHERE q.status <> 'RETIRED'
              UNION ALL
              SELECT NULL, NULL, 'MISSING', 'PYQ', NULL, NULL, 9999, NULL, NULL, NULL, NULL, NULL, NULL, FALSE,
                     '', '', s.code, s.exam, s.year, g.q_no, g.marks, g.why, g.reason,
                     ARRAY[s.exam], ARRAY[s.code], ARRAY[s.year], ARRAY[g.marks], s.year, NULL
              FROM bank_gap g JOIN source s ON s.id = g.source_id
              WHERE NOT EXISTS (SELECT 1 FROM question_source qs WHERE qs.source_id = g.source_id AND qs.q_no = g.q_no))
            """;

    private final JdbcClient jdbc;

    JdbcBankRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<Row> questions(BankFilters f, String sort, int limit, int offset) {
        String order = switch (sort) {
            case "paper" -> "b.first_year, b.gap_source NULLS FIRST, b.num NULLS LAST, b.gap_q_no";
            case "subject" -> "b.subject_sort, b.chapter_name NULLS LAST, b.topic_name NULLS LAST, b.num NULLS LAST, b.first_year";
            default -> "b.num NULLS LAST, b.first_year, b.gap_source, b.gap_q_no";
        };
        return jdbc.sql(ROWS + """
                SELECT b.id, b.num, b.status, b.origin, b.subject_slug, b.subject_name, b.chapter_slug, b.chapter_name,
                       b.topic_slug, b.topic_name, b.answer_type, b.difficulty, b.has_figure, b.summary,
                       b.gap_source, b.gap_exam, b.gap_year, b.gap_q_no, b.gap_marks, b.why, b.reason, b.news_year,
                       count(*) OVER () AS total
                FROM bank b
                WHERE (CAST(:subject AS text) IS NULL OR b.subject_slug = :subject)
                  AND (CAST(:chapter AS text) IS NULL OR b.chapter_slug = :chapter)
                  AND (CAST(:exam AS text) IS NULL OR CAST(:exam AS text) = ANY (b.exams))
                  AND (CAST(:source AS text) IS NULL OR CAST(:source AS text) = ANY (b.codes))
                  AND (CAST(:year AS int) IS NULL OR CAST(:year AS int) = ANY (b.years))
                  AND (CAST(:marks AS numeric) IS NULL OR CAST(:marks AS numeric) = ANY (b.marks))
                  AND (CAST(:status AS text) IS NULL OR b.status = :status)
                  AND (CAST(:origin AS text) IS NULL OR b.origin = :origin)
                  AND (CAST(:num AS int) IS NULL OR b.num = :num)
                  AND NOT EXISTS (SELECT 1 FROM unnest(CAST(:words AS text[])) AS w(p)
                       WHERE NOT (b.words ILIKE w.p ESCAPE '\\' OR coalesce(b.topic_name, '') ILIKE w.p ESCAPE '\\'
                                  OR coalesce(b.chapter_name, '') ILIKE w.p ESCAPE '\\'))
                ORDER BY""" + " " + order + " LIMIT :limit OFFSET :offset")
            .param("subject", f.subject()).param("chapter", f.chapter()).param("exam", f.exam())
            .param("source", f.source()).param("year", f.year()).param("marks", f.marks())
            .param("status", f.status()).param("origin", f.origin()).param("num", f.num())
            .param("words", f.words().toArray(String[]::new))
            .param("limit", limit).param("offset", offset)
            .query(Rows.of(Row.class)).list();
    }

    @Override
    public List<SourceRow> sources(Collection<Integer> questionIds) {
        if (questionIds.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT qs.question_id, s.code, s.exam, s.year, qs.q_no, qs.marks, qs.is_primary AS "primary"
                FROM question_source qs JOIN source s ON s.id = qs.source_id
                WHERE qs.question_id IN (:ids) AND qs.q_no NOT LIKE '~%'
                ORDER BY qs.question_id, qs.is_primary DESC, s.year, s.code, qs.q_no""")
            .param("ids", questionIds).query(Rows.of(SourceRow.class)).list();
    }

    @Override
    public BankDashboard.Totals totals() {
        return jdbc.sql("""
                SELECT count(*) FILTER (WHERE origin = 'PYQ' AND status = 'READY') AS past_written,
                       count(*) FILTER (WHERE origin = 'PYQ' AND status NOT IN ('READY', 'RETIRED')) AS past_listed,
                       (SELECT count(*) FROM bank_gap g WHERE NOT EXISTS (SELECT 1 FROM question_source qs
                          WHERE qs.source_id = g.source_id AND qs.q_no = g.q_no)) AS missing,
                       count(*) FILTER (WHERE origin = 'PRACTICE' AND status <> 'RETIRED') AS practice,
                       (SELECT count(DISTINCT source_id) FROM question_source) AS papers,
                       count(*) FILTER (WHERE status <> 'RETIRED' AND topic_id IS NOT NULL) AS tagged
                FROM question""")
            .query(Rows.of(BankDashboard.Totals.class)).single();
    }

    @Override
    public List<BankDashboard.Paper> papers() {
        return jdbc.sql("""
                WITH gt AS (SELECT source_id, sum(one_mark + two_mark)::int AS in_paper, sum(one_mark)::int AS one_mark
                            FROM gate_paper_total GROUP BY source_id),
                     qq AS (SELECT qs.source_id, qs.q_no, qs.marks, q.status
                            FROM question_source qs JOIN question q ON q.id = qs.question_id
                            WHERE q.status <> 'RETIRED' AND qs.q_no NOT LIKE '~%')
                SELECT s.code, s.exam, s.year, s.kind, s.title,
                       coalesce(gt.in_paper, bp.total) AS in_paper,
                       (SELECT count(*) FROM qq WHERE qq.source_id = s.id)::int AS in_portal,
                       (SELECT count(*) FROM qq WHERE qq.source_id = s.id AND qq.status = 'READY')::int AS written,
                       (SELECT count(*) FROM bank_gap g WHERE g.source_id = s.id AND NOT EXISTS (SELECT 1 FROM question_source x
                          WHERE x.source_id = g.source_id AND x.q_no = g.q_no))::int AS missing_listed,
                       gt.one_mark AS one_mark_in_paper,
                       (SELECT count(*) FROM qq WHERE qq.source_id = s.id AND qq.status = 'READY' AND qq.marks = 1)::int
                         AS one_mark_written,
                       coalesce(bp.file_ref, 'Not recorded') AS file, coalesce(bp.note, '') AS note
                FROM source s LEFT JOIN gt ON gt.source_id = s.id LEFT JOIN bank_paper bp ON bp.source_id = s.id
                WHERE EXISTS (SELECT 1 FROM question_source x WHERE x.source_id = s.id) OR bp.source_id IS NOT NULL
                ORDER BY CASE s.kind WHEN 'STATE' THEN 0 WHEN 'GATE' THEN 1 ELSE 2 END, s.exam, s.year, s.code""")
            .query(Rows.of(BankDashboard.Paper.class)).list();
    }

    @Override
    public List<BankDashboard.Subject> subjects() {
        return jdbc.sql("""
                SELECT sub.slug, sub.name,
                       count(*) FILTER (WHERE q.origin = 'PYQ' AND q.status = 'READY')::int AS past_written,
                       count(*) FILTER (WHERE q.origin = 'PYQ' AND q.status <> 'READY')::int AS past_listed,
                       count(*) FILTER (WHERE q.origin = 'PRACTICE')::int AS practice,
                       count(DISTINCT q.topic_id)::int AS topics
                FROM subject sub JOIN question q ON q.subject_id = sub.id AND q.status <> 'RETIRED'
                GROUP BY sub.id ORDER BY sub.sort_order, sub.id""")
            .query(Rows.of(BankDashboard.Subject.class)).list();
    }

    @Override
    public List<BankDashboard.WhyCount> why() {
        return jdbc.sql(ROWS + """
                SELECT why, count(*)::int AS count FROM bank WHERE status <> 'WRITTEN' AND origin = 'PYQ'
                GROUP BY why ORDER BY count(*) DESC, why""")
            .query(Rows.of(BankDashboard.WhyCount.class)).list();
    }

    @Override
    public List<BankDashboard.Gap> gateOneMarkGaps() {
        return jdbc.sql("""
                SELECT s.code AS source, s.year, qs.q_no, 'LISTED' AS status, q.num, sub.name AS subject_name,
                       coalesce(g.why, 'NOT_WRITTEN') AS why,
                       coalesce(g.reason, 'Listed with its topic; the question is not written yet.') AS reason
                FROM question_source qs JOIN source s ON s.id = qs.source_id JOIN question q ON q.id = qs.question_id
                JOIN subject sub ON sub.id = q.subject_id
                LEFT JOIN bank_gap g ON g.source_id = qs.source_id AND g.q_no = qs.q_no
                WHERE s.exam = 'GATE' AND qs.marks = 1 AND q.status NOT IN ('READY', 'RETIRED')
                UNION ALL
                SELECT s.code, s.year, g.q_no, 'MISSING', NULL, NULL, g.why, g.reason
                FROM bank_gap g JOIN source s ON s.id = g.source_id
                WHERE s.exam = 'GATE' AND g.marks = 1
                  AND NOT EXISTS (SELECT 1 FROM question_source qs WHERE qs.source_id = g.source_id AND qs.q_no = g.q_no)
                ORDER BY 2, 1, 3""")
            .query(Rows.of(BankDashboard.Gap.class)).list();
    }

    @Override
    public List<SubjectChapter> subjectChapters() {
        return jdbc.sql("""
                SELECT sub.slug AS subject_slug, sub.name AS subject_name, c.slug AS chapter_slug, c.name AS chapter_name
                FROM subject sub LEFT JOIN chapter c ON c.subject_id = sub.id
                WHERE EXISTS (SELECT 1 FROM question q WHERE q.subject_id = sub.id AND q.status <> 'RETIRED')
                ORDER BY sub.sort_order, sub.id, c.sort_order, c.id""")
            .query(Rows.of(SubjectChapter.class)).list();
    }

    @Override
    public List<ExamPaper> examPapers() {
        return jdbc.sql("""
                SELECT s.exam, s.code, s.year FROM source s
                WHERE EXISTS (SELECT 1 FROM question_source qs WHERE qs.source_id = s.id)
                   OR EXISTS (SELECT 1 FROM bank_gap g WHERE g.source_id = s.id)
                ORDER BY CASE s.kind WHEN 'STATE' THEN 0 WHEN 'GATE' THEN 1 ELSE 2 END, s.exam, s.year, s.code""")
            .query(Rows.of(ExamPaper.class)).list();
    }
}
