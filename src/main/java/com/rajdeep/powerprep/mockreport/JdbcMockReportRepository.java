package com.rajdeep.powerprep.mockreport;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcMockReportRepository implements MockReportRepository {
    private final JdbcClient jdbc;

    JdbcMockReportRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<TestRow> tests(long userId) {
        return jdbc.sql("""
                SELECT t.id, t.num, t.code, t.title, t.kind, t.variant, t.duration_min, t.owner_user_id IS NOT NULL AS own,
                       s.name AS subject, c.sort_order AS chapter_no, c.name AS chapter,
                       (SELECT count(*) FROM test_question tq WHERE tq.test_id = t.id)::int AS questions
                FROM test t LEFT JOIN subject s ON s.id = t.subject_id LEFT JOIN chapter c ON c.id = t.chapter_id
                WHERE t.status = 'PUBLISHED' AND (t.owner_user_id IS NULL OR t.owner_user_id = :uid)
                ORDER BY s.sort_order NULLS FIRST, c.sort_order NULLS FIRST, t.sort_order, t.id""")
            .param("uid", userId).query(Rows.of(TestRow.class)).list();
    }

    @Override
    public List<TryRow> tries(long userId) {
        return jdbc.sql("""
                SELECT ta.id, ta.test_id, ta.status, ta.started_at, ta.submitted_at, ta.score, ta.max_score, ta.n_correct,
                       ta.n_wrong, ta.n_unattempted AS n_blank, ta.time_ms, ta.mode, ta.style,
                       (SELECT count(*) FROM attempt a WHERE a.test_attempt_id = ta.id)::int AS answers_saved
                FROM test_attempt ta WHERE ta.user_id = :uid ORDER BY ta.started_at, ta.id""")
            .param("uid", userId).query(Rows.of(TryRow.class)).list();
    }

    @Override
    public List<TopicRow> topics(long userId) {
        return jdbc.sql("""
                SELECT ta.id AS try_id, coalesce(c.part, s.name) AS subject, c.name AS chapter, t.name AS topic,
                       count(*)::int AS total, count(*) FILTER (WHERE a.is_correct)::int AS correct,
                       count(*) FILTER (WHERE a.is_correct = FALSE)::int AS wrong,
                       count(*) FILTER (WHERE a.is_correct AND a.self_mark IN ('GUESSED', 'DONT_KNOW'))::int AS guessed
                FROM test_attempt ta JOIN test_question tq ON tq.test_id = ta.test_id
                JOIN question q ON q.id = tq.question_id JOIN subject s ON s.id = q.subject_id
                LEFT JOIN topic t ON t.id = q.topic_id LEFT JOIN chapter c ON c.id = t.chapter_id
                LEFT JOIN attempt a ON a.test_attempt_id = ta.id AND a.question_id = q.id
                WHERE ta.user_id = :uid
                GROUP BY ta.id, s.sort_order, c.sort_order, t.sort_order, coalesce(c.part, s.name), c.name, t.id, t.name
                ORDER BY ta.id, s.sort_order, c.sort_order, t.sort_order""")
            .param("uid", userId).query(Rows.of(TopicRow.class)).list();
    }
}
