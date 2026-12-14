package com.rajdeep.powerprep.dashboard;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcPaper2Repository implements Paper2Repository {
    /** Finished tests whose every question is a GS question (the crash GS mocks, the 2023 papers, GS chapter tests). */
    private static final String GS_TESTS = """
            gs_tests AS (
              SELECT tq.test_id FROM test_question tq JOIN question q ON q.id = tq.question_id
              JOIN subject s ON s.id = q.subject_id
              GROUP BY tq.test_id HAVING bool_and(s.slug = :gs))""";

    private final JdbcClient jdbc;

    JdbcPaper2Repository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<ChapterRow> chapters(long userId) {
        return jdbc.sql("""
                WITH latest AS (
                  SELECT DISTINCT ON (question_id) question_id, is_correct
                  FROM attempt WHERE user_id = :uid ORDER BY question_id, attempted_at DESC, id DESC)
                SELECT c.slug, c.name, coalesce(c.part, 'Other') AS part,
                       cp.chapter_id IS NOT NULL AS studied, cp.rev1_at IS NOT NULL AS revised,
                       count(q.id) FILTER (WHERE q.status = 'READY') AS written,
                       count(q.id) FILTER (WHERE q.status = 'READY' AND q.origin = 'PYQ') AS pyq_written,
                       count(l.question_id) AS answered,
                       count(l.question_id) FILTER (WHERE q.origin = 'PYQ') AS pyq_answered,
                       count(l.question_id) FILTER (WHERE l.is_correct) AS correct,
                       count(l.question_id) FILTER (WHERE l.is_correct = FALSE) AS wrong
                FROM chapter c JOIN subject s ON s.id = c.subject_id AND s.slug = :gs
                LEFT JOIN chapter_progress cp ON cp.chapter_id = c.id AND cp.user_id = :uid
                LEFT JOIN topic t ON t.chapter_id = c.id
                LEFT JOIN question q ON q.topic_id = t.id
                LEFT JOIN latest l ON l.question_id = q.id
                GROUP BY c.id, c.slug, c.name, c.part, c.sort_order, cp.chapter_id, cp.rev1_at
                ORDER BY c.sort_order, c.id""")
            .param("uid", userId).param("gs", Scope.GS_SLUG).query(Rows.of(ChapterRow.class)).list();
    }

    @Override
    public List<Paper2Progress.WeakTopic> weakTopics(long userId, int minAnswers, int limit) {
        return jdbc.sql("""
                WITH latest AS (
                  SELECT DISTINCT ON (question_id) question_id, is_correct
                  FROM attempt WHERE user_id = :uid ORDER BY question_id, attempted_at DESC, id DESC)
                SELECT t.slug, t.name, c.slug AS chapter_slug, c.name AS chapter_name,
                       count(*) AS answered, count(*) FILTER (WHERE l.is_correct) AS correct
                FROM latest l JOIN question q ON q.id = l.question_id
                JOIN topic t ON t.id = q.topic_id JOIN chapter c ON c.id = t.chapter_id
                JOIN subject s ON s.id = q.subject_id AND s.slug = :gs
                GROUP BY t.id, t.slug, t.name, c.slug, c.name
                HAVING count(*) >= :min
                ORDER BY count(*) FILTER (WHERE l.is_correct)::numeric / count(*), count(*) DESC, t.slug
                LIMIT :limit""")
            .param("uid", userId).param("gs", Scope.GS_SLUG).param("min", minAnswers).param("limit", limit)
            .query(Rows.of(Paper2Progress.WeakTopic.class)).list();
    }

    @Override
    public List<Paper2Progress.Mock> mocks(long userId, int limit) {
        return jdbc.sql("WITH " + GS_TESTS + """

                SELECT ta.id AS attempt_id, t.code, t.title, t.kind, ta.mode, ta.submitted_at AS at,
                       ta.score, ta.max_score, ta.n_correct AS correct, ta.n_wrong AS wrong, ta.n_unattempted AS skipped
                FROM test_attempt ta JOIN test t ON t.id = ta.test_id JOIN gs_tests g ON g.test_id = t.id
                WHERE ta.user_id = :uid AND ta.status = 'SUBMITTED'
                ORDER BY ta.submitted_at DESC, ta.id DESC
                LIMIT :limit""")
            .param("uid", userId).param("gs", Scope.GS_SLUG).param("limit", limit)
            .query(Rows.of(Paper2Progress.Mock.class)).list();
    }

    @Override
    public List<PartMockRow> lastMockByPart(long userId) {
        return jdbc.sql("WITH " + GS_TESTS + """
                ,
                done AS (
                  SELECT ta.id, ta.test_id, ta.submitted_at FROM test_attempt ta JOIN gs_tests g ON g.test_id = ta.test_id
                  WHERE ta.user_id = :uid AND ta.status = 'SUBMITTED'),
                answer AS (  -- the last answer to each question inside each finished test (skipped questions have no row)
                  SELECT DISTINCT ON (a.test_attempt_id, a.question_id) a.test_attempt_id, a.question_id, a.is_correct
                  FROM attempt a JOIN done d ON d.id = a.test_attempt_id
                  ORDER BY a.test_attempt_id, a.question_id, a.attempted_at DESC, a.id DESC),
                per AS (
                  SELECT coalesce(c.part, 'Other') AS part, d.id, d.submitted_at, count(*) AS total,
                         count(*) FILTER (WHERE an.is_correct) AS correct,
                         count(*) FILTER (WHERE an.is_correct = FALSE) AS wrong
                  FROM done d JOIN test_question tq ON tq.test_id = d.test_id
                  JOIN question q ON q.id = tq.question_id JOIN topic tp ON tp.id = q.topic_id JOIN chapter c ON c.id = tp.chapter_id
                  LEFT JOIN answer an ON an.test_attempt_id = d.id AND an.question_id = q.id
                  GROUP BY 1, d.id, d.submitted_at)
                SELECT DISTINCT ON (per.part) per.part, t.code, t.title, per.submitted_at AS at, per.total, per.correct, per.wrong,
                       coalesce(t.marks_correct, 1) AS marks_correct, coalesce(t.marks_wrong, 0.25) AS marks_wrong
                FROM per JOIN done d ON d.id = per.id JOIN test t ON t.id = d.test_id
                ORDER BY per.part, per.submitted_at DESC, per.id DESC""")
            .param("uid", userId).param("gs", Scope.GS_SLUG).query(Rows.of(PartMockRow.class)).list();
    }
}
