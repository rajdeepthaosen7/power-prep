package com.rajdeep.powerprep.mistakes;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcMistakeRepository implements MistakeRepository {
    /** Each answered question with its latest attempt (a.rn = 1) and counts over all its attempts; ms: its place on the retest list. */
    private static final String ANSWERED = """
            WITH a AS (
              SELECT question_id, is_correct, chosen_labels, nat_value, mode, attempted_at, self_mark,
                     row_number() OVER (PARTITION BY question_id ORDER BY attempted_at DESC, id DESC) AS rn,
                     count(*) FILTER (WHERE is_correct = FALSE) OVER (PARTITION BY question_id) AS wrong,
                     count(*) FILTER (WHERE self_mark IN ('GUESSED', 'DONT_KNOW')) OVER (PARTITION BY question_id) AS unsure,
                     count(*) OVER (PARTITION BY question_id) AS tries,
                     max(attempted_at) FILTER (WHERE is_correct = FALSE) OVER (PARTITION BY question_id) AS last_wrong_at
              FROM attempt WHERE user_id = :uid)
            """;
    private static final String COLUMNS = """
            SELECT q.id, q.stem_md, q.answer_type, q.origin, q.difficulty, q.solution_md, q.answer_status, q.nat_min, q.nat_max,
                   t.name AS topic, c.slug AS chapter_slug, c.name AS chapter_name, c.sort_order AS chapter_sort,
                   s.slug AS subject_slug, s.name AS subject_name,
                   a.is_correct AS last_correct, a.chosen_labels AS last_chosen, a.nat_value AS last_nat, a.mode AS last_mode,
                   a.attempted_at AS last_at, coalesce(a.wrong, 0) AS wrong, a.last_wrong_at, mn.reason,
                   a.self_mark AS last_self_mark, ms.sure_days, coalesce(a.unsure, 0) AS unsure, coalesce(a.tries, 0) AS tries,
                   coalesce(""" + RetestRule.DUE_SQL + """
            , FALSE) AS due, coalesce(ms.last_bad_blank, FALSE) AS left_blank
            """;
    private static final String DETAILS = """
            JOIN topic t ON t.id = q.topic_id JOIN subject s ON s.id = q.subject_id
            LEFT JOIN chapter c ON c.id = t.chapter_id
            LEFT JOIN mistake_note mn ON mn.user_id = :uid AND mn.question_id = q.id
            """;

    private final JdbcClient jdbc;

    JdbcMistakeRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<MistakeRow> log(long userId) {
        return jdbc.sql(ANSWERED + COLUMNS + """
                FROM mistake_state ms JOIN question q ON q.id = ms.question_id
                LEFT JOIN a ON a.question_id = q.id AND a.rn = 1
                """ + DETAILS + """
                WHERE ms.user_id = :uid AND q.stem_md IS NOT NULL AND q.id NOT IN (SELECT question_id FROM sealed_question)
                ORDER BY ms.sure_days, ms.priority, ms.last_bad_at DESC, q.id""")
            .param("uid", userId).query(Rows.of(MistakeRow.class)).list();
    }

    @Override
    public List<MistakeRow> attempted(long userId, int limit) {
        return jdbc.sql(ANSWERED + COLUMNS + """
                FROM a JOIN question q ON q.id = a.question_id
                LEFT JOIN mistake_state ms ON ms.user_id = :uid AND ms.question_id = q.id
                """ + DETAILS + """
                WHERE a.rn = 1 AND q.stem_md IS NOT NULL
                ORDER BY a.attempted_at DESC, q.id DESC
                LIMIT :limit""")
            .param("uid", userId).param("limit", limit).query(Rows.of(MistakeRow.class)).list();
    }

    @Override
    public long wrongAttempts(long userId, int questionId) {
        return jdbc.sql("SELECT count(*) FROM attempt WHERE user_id = :uid AND question_id = :qid AND is_correct = FALSE")
            .param("uid", userId).param("qid", questionId).query(Long.class).single();
    }

    @Override
    public void saveReason(long userId, int questionId, MistakeReason reason) {
        jdbc.sql("""
                INSERT INTO mistake_note(user_id, question_id, reason) VALUES (:uid, :qid, :reason)
                ON CONFLICT (user_id, question_id) DO UPDATE SET reason = EXCLUDED.reason, updated_at = now()""")
            .param("uid", userId).param("qid", questionId).param("reason", reason.name()).update();
    }

    @Override
    public void clearReason(long userId, int questionId) {
        jdbc.sql("DELETE FROM mistake_note WHERE user_id = :uid AND question_id = :qid")
            .param("uid", userId).param("qid", questionId).update();
    }
}
