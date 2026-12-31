package com.rajdeep.powerprep.dashboard;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.time.LocalDate;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcDashboardRepository implements DashboardRepository {
    private final JdbcClient jdbc;

    JdbcDashboardRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<PaperRow> papers(long userId) {
        return jdbc.sql("""
                WITH solved AS (SELECT DISTINCT question_id FROM attempt WHERE user_id = :uid)
                SELECT s.code AS source, s.year, t.set_code,
                       t.one_mark AS one_mark_paper,
                       count(*) FILTER (WHERE p.marks = 1 AND q.status = 'READY') AS one_mark_portal,
                       count(*) FILTER (WHERE p.marks = 1 AND sv.question_id IS NOT NULL) AS one_mark_solved,
                       t.two_mark AS two_mark_paper,
                       count(*) FILTER (WHERE p.marks = 2 AND q.status = 'READY') AS two_mark_portal,
                       count(*) FILTER (WHERE p.marks = 2 AND sv.question_id IS NOT NULL) AS two_mark_solved,
                       t.basis
                FROM gate_paper_total t JOIN source s ON s.id = t.source_id
                LEFT JOIN gate_paper_question p ON p.source_id = t.source_id AND p.set_code = t.set_code
                LEFT JOIN question q ON q.id = p.question_id
                LEFT JOIN solved sv ON sv.question_id = p.question_id
                GROUP BY s.code, s.year, t.set_code, t.one_mark, t.two_mark, t.basis
                ORDER BY s.year, s.code, t.set_code""")
            .param("uid", userId).query(Rows.of(PaperRow.class)).list();
    }

    @Override
    public List<Dashboard.Subject> subjects(long userId, Scope scope) {
        return jdbc.sql("""
                WITH latest AS (
                  SELECT DISTINCT ON (question_id) question_id, is_correct, self_mark
                  FROM attempt WHERE user_id = :uid ORDER BY question_id, attempted_at DESC, id DESC),
                gate AS (
                  SELECT question_id, bool_or(marks = 1) AS one, bool_or(marks = 2) AS two
                  FROM gate_paper_question GROUP BY question_id),
                qq AS (
                  SELECT q.subject_id, q.origin, q.status = 'READY' AS ready, l.question_id IS NOT NULL AS solved,
                         coalesce(l.is_correct, FALSE) AS correct, l.self_mark, coalesce(g.one, FALSE) AS one, coalesce(g.two, FALSE) AS two
                  FROM question q LEFT JOIN latest l ON l.question_id = q.id LEFT JOIN gate g ON g.question_id = q.id),
                progress AS (
                  SELECT c.subject_id, count(*) AS studied, count(cp.rev1_at) AS revised
                  FROM chapter_progress cp JOIN chapter c ON c.id = cp.chapter_id WHERE cp.user_id = :uid GROUP BY c.subject_id)
                SELECT sub.slug, sub.name,
                       (SELECT count(*) FROM chapter c WHERE c.subject_id = sub.id) AS chapters,
                       coalesce(max(pr.studied), 0) AS studied, coalesce(max(pr.revised), 0) AS revised,
                       count(*) FILTER (WHERE qq.origin = 'PYQ' AND qq.ready) AS pyq_written,
                       count(*) FILTER (WHERE qq.origin = 'PYQ' AND qq.solved) AS pyq_solved,
                       count(*) FILTER (WHERE qq.origin = 'PRACTICE') AS own_written,
                       count(*) FILTER (WHERE qq.origin = 'PRACTICE' AND qq.solved) AS own_solved,
                       count(*) FILTER (WHERE qq.one AND qq.ready) AS gate1_portal,
                       count(*) FILTER (WHERE qq.one AND qq.solved) AS gate1_solved,
                       count(*) FILTER (WHERE qq.two AND qq.ready) AS gate2_portal,
                       count(*) FILTER (WHERE qq.two AND qq.solved) AS gate2_solved,
                       count(*) FILTER (WHERE qq.solved) AS answered,
                       count(*) FILTER (WHERE qq.correct) AS correct,
                       count(*) FILTER (WHERE qq.correct AND qq.self_mark = 'GUESSED') AS guessed_right
                FROM subject sub
                LEFT JOIN qq ON qq.subject_id = sub.id
                LEFT JOIN progress pr ON pr.subject_id = sub.id
                WHERE :scope = 'ALL' OR (sub.slug = :gs) = (:scope = 'PAPER2')
                GROUP BY sub.id, sub.slug, sub.name, sub.sort_order
                HAVING count(*) FILTER (WHERE qq.ready) > 0
                ORDER BY sub.sort_order""")
            .param("uid", userId).param("scope", scope.name()).param("gs", Scope.GS_SLUG)
            .query(Rows.of(Dashboard.Subject.class)).list();
    }

    @Override
    public List<HeatRowData> heat(long userId) {
        return jdbc.sql("""
                WITH solved AS (SELECT DISTINCT question_id FROM attempt WHERE user_id = :uid),
                tagged AS (  -- a year whose papers have every question tagged, so subject counts of the paper are known
                  SELECT s.year
                  FROM gate_paper_total t JOIN source s ON s.id = t.source_id
                  LEFT JOIN (SELECT source_id, set_code, count(*) AS n FROM gate_paper_question GROUP BY 1, 2) c
                         ON c.source_id = t.source_id AND c.set_code = t.set_code
                  GROUP BY s.year HAVING bool_and(coalesce(c.n, 0) = t.one_mark + t.two_mark))
                SELECT sub.slug, sub.name, sub.sort_order, p.year,
                       count(*) FILTER (WHERE q.status = 'READY') AS portal,
                       count(*) FILTER (WHERE sv.question_id IS NOT NULL) AS solved,
                       CASE WHEN p.year IN (SELECT year FROM tagged) THEN count(*) END AS paper
                FROM gate_paper_question p
                JOIN question q ON q.id = p.question_id JOIN subject sub ON sub.id = q.subject_id
                LEFT JOIN solved sv ON sv.question_id = p.question_id
                GROUP BY sub.slug, sub.name, sub.sort_order, p.year
                ORDER BY sub.sort_order, p.year""")
            .param("uid", userId).query(Rows.of(HeatRowData.class)).list();
    }

    @Override
    public List<Dashboard.Day> days(long userId, LocalDate from, Scope scope) {
        return jdbc.sql("""
                WITH inscope AS (  -- subjects counted in this scope
                  SELECT id FROM subject WHERE :scope = 'ALL' OR (slug = :gs) = (:scope = 'PAPER2')),
                ev AS (
                  SELECT (a.attempted_at AT TIME ZONE 'Asia/Kolkata')::date AS d, a.question_id, 1 AS answers,
                         CASE WHEN a.is_correct THEN 1 ELSE 0 END AS correct, coalesce(a.time_ms, 0) AS ms, 0 AS studied, 0 AS revisions
                  FROM attempt a JOIN question q ON q.id = a.question_id
                  WHERE a.user_id = :uid AND a.attempted_at >= (:from::date AT TIME ZONE 'Asia/Kolkata')
                    AND q.subject_id IN (SELECT id FROM inscope)
                  UNION ALL
                  SELECT (cp.studied_at AT TIME ZONE 'Asia/Kolkata')::date, NULL, 0, 0, 0, 1, 0
                  FROM chapter_progress cp JOIN chapter c ON c.id = cp.chapter_id
                  WHERE cp.user_id = :uid AND cp.studied_at >= (:from::date AT TIME ZONE 'Asia/Kolkata')
                    AND c.subject_id IN (SELECT id FROM inscope)
                  UNION ALL
                  SELECT (r AT TIME ZONE 'Asia/Kolkata')::date, NULL, 0, 0, 0, 0, 1
                  FROM chapter_progress cp JOIN chapter c ON c.id = cp.chapter_id, unnest(ARRAY[cp.rev1_at, cp.rev2_at, cp.rev3_at]) AS r
                  WHERE cp.user_id = :uid AND r >= (:from::date AT TIME ZONE 'Asia/Kolkata')
                    AND c.subject_id IN (SELECT id FROM inscope))
                SELECT d AS date, count(DISTINCT question_id) AS questions, sum(answers) AS answers, sum(correct) AS correct,
                       round(sum(ms) / 60000.0) AS minutes, sum(studied) AS chapters_studied, sum(revisions) AS revisions
                FROM ev GROUP BY d ORDER BY d""")
            .param("uid", userId).param("from", from).param("scope", scope.name()).param("gs", Scope.GS_SLUG)
            .query(Rows.of(Dashboard.Day.class)).list();
    }

    @Override
    public List<Activity.Row> answers(long userId, LocalDate day) {
        return jdbc.sql("""
                SELECT a.id, a.attempted_at AS at, q.id AS question_id, q.num, coalesce(c.part, s.name) AS subject, c.name AS chapter,
                       left(q.stem_md, 600) AS stem, a.is_correct AS correct, a.self_mark, a.mode, a.test_attempt_id AS try_id,
                       t.title AS try_title, a.time_ms
                FROM attempt a JOIN question q ON q.id = a.question_id JOIN subject s ON s.id = q.subject_id
                LEFT JOIN topic tp ON tp.id = q.topic_id LEFT JOIN chapter c ON c.id = tp.chapter_id
                LEFT JOIN test_attempt ta ON ta.id = a.test_attempt_id LEFT JOIN test t ON t.id = ta.test_id
                LEFT JOIN test_question tq ON tq.test_id = ta.test_id AND tq.question_id = a.question_id
                WHERE a.user_id = :uid AND a.attempted_at >= (:day::date::timestamp AT TIME ZONE 'Asia/Kolkata')
                  AND a.attempted_at < ((:day::date + 1)::timestamp AT TIME ZONE 'Asia/Kolkata')
                -- a timed test saves all its answers at one moment: there the order of the test
                ORDER BY a.attempted_at DESC, tq.position, a.id DESC""")
            .param("uid", userId).param("day", day).query(Rows.of(Activity.Row.class)).list();
    }
}
