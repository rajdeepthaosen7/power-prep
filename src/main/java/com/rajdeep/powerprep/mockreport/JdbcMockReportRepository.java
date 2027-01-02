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

    /**
     * known_score: the score with every guess taken as left blank, the same rule as guessView.ts on the web (the result page). Where the switch
     * "Experiment" was used, a guess is every answer given after it, and an answer changed then counts as it was first; in the
     * other tries it is every answer marked as guessed or not known. Marks as in TestScore.
     */
    @Override
    public List<TryRow> tries(long userId) {
        return jdbc.sql("""
                WITH answer AS (
                  SELECT ta.id AS try_id, a.is_correct AS final,
                         CASE WHEN e.part IS NOT NULL THEN e.before_correct
                              WHEN a.self_mark IN ('GUESSED', 'DONT_KNOW') AND NOT EXISTS (SELECT 1 FROM test_experiment x WHERE x.test_attempt_id = ta.id) THEN NULL
                              ELSE a.is_correct END AS known,
                         CASE WHEN ta.style = 'GATE' THEN coalesce(tq.marks, 1) ELSE t.marks_correct END AS plus,
                         CASE WHEN ta.style <> 'GATE' THEN t.marks_wrong WHEN q.answer_type = 'MCQ' THEN coalesce(tq.marks, 1)::numeric / 3 ELSE 0 END AS minus
                  FROM test_attempt ta JOIN test t ON t.id = ta.test_id JOIN test_question tq ON tq.test_id = ta.test_id
                  JOIN question q ON q.id = tq.question_id
                  LEFT JOIN attempt a ON a.test_attempt_id = ta.id AND a.question_id = tq.question_id
                  LEFT JOIN test_experiment e ON e.test_attempt_id = ta.id AND e.question_id = tq.question_id
                  WHERE ta.user_id = :uid AND ta.status = 'SUBMITTED'),
                guesses AS (
                  SELECT try_id, sum(CASE WHEN known THEN plus WHEN NOT known THEN -minus ELSE 0 END
                                   - CASE WHEN final THEN plus WHEN NOT final THEN -minus ELSE 0 END) AS off
                  FROM answer WHERE known IS DISTINCT FROM final GROUP BY try_id)
                SELECT ta.id, ta.test_id, ta.status, ta.started_at, ta.submitted_at, ta.score, ta.max_score, ta.n_correct,
                       ta.n_wrong, ta.n_unattempted AS n_blank, ta.time_ms, ta.mode, ta.style,
                       (SELECT count(*) FROM attempt a WHERE a.test_attempt_id = ta.id)::int AS answers_saved,
                       round(ta.score + coalesce(g.off, 0), 2) AS known_score
                FROM test_attempt ta LEFT JOIN guesses g ON g.try_id = ta.id WHERE ta.user_id = :uid ORDER BY ta.started_at, ta.id""")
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

    @Override
    public List<CommentRow> comments(long userId) {
        return jdbc.sql("""
                SELECT ta.id AS try_id, ta.style, q.id AS question_id, q.num,
                       (SELECT count(*) FROM test_question x WHERE x.test_id = tq.test_id AND x.position <= tq.position)::int AS question_no,
                       coalesce(c.part, s.name) AS subject, c.name AS chapter, t.name AS topic, co.comment, q.stem_md,
                       q.answer_type, q.nat_min, q.nat_max, a.chosen_labels AS chosen, a.nat_value, a.is_correct AS correct, a.self_mark
                FROM test_comment co JOIN test_attempt ta ON ta.id = co.test_attempt_id
                JOIN test_question tq ON tq.test_id = ta.test_id AND tq.question_id = co.question_id
                JOIN question q ON q.id = co.question_id JOIN subject s ON s.id = q.subject_id
                LEFT JOIN topic t ON t.id = q.topic_id LEFT JOIN chapter c ON c.id = t.chapter_id
                LEFT JOIN attempt a ON a.test_attempt_id = ta.id AND a.question_id = q.id
                WHERE ta.user_id = :uid ORDER BY ta.started_at DESC, ta.id DESC, tq.position""")
            .param("uid", userId).query(Rows.of(CommentRow.class)).list();
    }

    @Override
    public List<MockReport.Experiment> experiments(long userId) {
        return jdbc.sql("""
                SELECT ta.id AS try_id,
                       count(*) FILTER (WHERE CASE WHEN e.part IS NULL THEN a.is_correct ELSE e.before_correct END)::int AS known_right,
                       count(*) FILTER (WHERE NOT CASE WHEN e.part IS NULL THEN a.is_correct ELSE e.before_correct END)::int AS known_wrong,
                       count(*) FILTER (WHERE e.part = 'CUT' AND e.before_correct IS NULL AND a.is_correct)::int AS cut_right,
                       count(*) FILTER (WHERE e.part = 'CUT' AND e.before_correct IS NULL AND NOT a.is_correct)::int AS cut_wrong,
                       count(*) FILTER (WHERE e.part = 'GUESS' AND e.before_correct IS NULL AND a.is_correct)::int AS guess_right,
                       count(*) FILTER (WHERE e.part = 'GUESS' AND e.before_correct IS NULL AND NOT a.is_correct)::int AS guess_wrong,
                       count(*) FILTER (WHERE e.before_correct IS NOT NULL)::int AS changed
                FROM test_attempt ta JOIN test_question tq ON tq.test_id = ta.test_id
                LEFT JOIN attempt a ON a.test_attempt_id = ta.id AND a.question_id = tq.question_id
                LEFT JOIN test_experiment e ON e.test_attempt_id = ta.id AND e.question_id = tq.question_id
                WHERE ta.user_id = :uid AND EXISTS (SELECT 1 FROM test_experiment x WHERE x.test_attempt_id = ta.id)
                GROUP BY ta.id ORDER BY ta.id DESC""")
            .param("uid", userId).query(Rows.of(MockReport.Experiment.class)).list();
    }
}
