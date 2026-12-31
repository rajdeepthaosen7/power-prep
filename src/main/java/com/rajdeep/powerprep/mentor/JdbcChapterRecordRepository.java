package com.rajdeep.powerprep.mentor;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.sql.Timestamp;
import java.time.Instant;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcChapterRecordRepository implements ChapterRecordRepository {
    private final JdbcClient jdbc;

    JdbcChapterRecordRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<ChapterRecord> chapters(long userId, Instant since) {
        return jdbc.sql("""
                WITH first AS (
                  SELECT DISTINCT ON (question_id) question_id, is_correct, attempted_at,
                         coalesce(self_mark IN ('GUESSED', 'DONT_KNOW'), FALSE) AS unsure
                  FROM attempt WHERE user_id = :uid ORDER BY question_id, attempted_at, id),
                q AS (
                  SELECT question_id, 1 AS tried, (is_correct AND NOT unsure)::int AS known, (is_correct AND unsure)::int AS guessed, 0 AS open, 0 AS blank
                  FROM first WHERE attempted_at >= :since
                  UNION ALL
                  SELECT question_id, 0, 0, 0, 1, last_bad_blank::int FROM mistake_state
                  WHERE user_id = :uid AND sure_days = 0 AND question_id NOT IN (SELECT question_id FROM sealed_question))
                SELECT s.slug AS subject_slug, coalesce(c.part, s.name) AS subject, c.slug AS chapter_slug, c.name AS chapter,
                       sum(q.tried)::int AS tried, sum(q.known)::int AS known, sum(q.guessed)::int AS guessed,
                       sum(q.open)::int AS open, sum(q.blank)::int AS open_blank
                FROM q JOIN question x ON x.id = q.question_id JOIN topic t ON t.id = x.topic_id JOIN chapter c ON c.id = t.chapter_id
                JOIN subject s ON s.id = c.subject_id
                GROUP BY s.id, s.slug, s.name, s.sort_order, c.id, c.slug, c.name, c.part, c.sort_order
                ORDER BY s.sort_order, c.sort_order""")
            .param("uid", userId).param("since", Timestamp.from(since)).query(Rows.of(ChapterRecord.class)).list();
    }
}
