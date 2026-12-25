package com.rajdeep.powerprep.questionreport;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcQuestionReportRepository implements QuestionReportRepository {
    private final JdbcClient jdbc;

    JdbcQuestionReportRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public boolean questionExists(int questionId) {
        return jdbc.sql("SELECT EXISTS (SELECT 1 FROM question WHERE id = :id)").param("id", questionId).query(Boolean.class).single();
    }

    @Override
    public void add(long userId, NewReport r) {
        jdbc.sql("""
                INSERT INTO question_report(user_id, question_id, comment, place, path)
                SELECT :uid, :qid, :comment, :place, :path
                WHERE NOT EXISTS (SELECT 1 FROM question_report WHERE user_id = :uid AND question_id = :qid
                                  AND comment = :comment AND place = :place AND fixed_at IS NULL)""")
            .param("uid", userId).param("qid", r.questionId()).param("comment", r.comment()).param("place", r.place())
            .param("path", r.path()).update();
    }

    @Override
    public List<Row> list(Long userId) {
        String mine = userId == null ? "" : "WHERE r.user_id = :uid ";
        var q = jdbc.sql("""
                SELECT r.id, r.user_id, u.name AS user_name, r.question_id, r.comment, r.place, r.path, r.created_at, r.fixed_at,
                       q.num, q.content_key, q.origin, q.answer_type, q.stem_md,
                       s.name AS subject_name, c.name AS chapter_name, t.name AS topic_name
                FROM question_report r JOIN app_user u ON u.id = r.user_id JOIN question q ON q.id = r.question_id
                LEFT JOIN subject s ON s.id = q.subject_id LEFT JOIN topic t ON t.id = q.topic_id
                LEFT JOIN chapter c ON c.id = t.chapter_id
                """ + mine + "ORDER BY r.created_at DESC, r.id DESC");
        if (userId != null) q = q.param("uid", userId);
        return q.query(Rows.of(Row.class)).list();
    }

    @Override
    public int markFixed(int questionId) {
        return jdbc.sql("UPDATE question_report SET fixed_at = now() WHERE question_id = :qid AND fixed_at IS NULL")
            .param("qid", questionId).update();
    }

    @Override
    public int reopen(int questionId) {
        return jdbc.sql("""
                UPDATE question_report SET fixed_at = NULL WHERE question_id = :qid
                  AND fixed_at = (SELECT max(fixed_at) FROM question_report WHERE question_id = :qid)""")
            .param("qid", questionId).update();
    }
}
