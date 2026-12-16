package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.jdbc.Rows;
import com.rajdeep.powerprep.study.QuestionRow;
import java.util.Collection;
import java.util.List;
import java.util.Optional;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcOfficeRepository implements OfficeRepository {
    /**
     * The Office pool: every written APSC or GATE past question of Paper I (ESE-only ones and engineering maths left out)
     * and of Paper II, plus our own General Studies questions (Paper II has few past papers). MSQ is left out
     * (APSC asks single-answer MCQs). {@code kind} follows {@link OfficeKind}.
     */
    private static final String POOL = """
            WITH src AS (
              SELECT qs.question_id, max(qs.marks) FILTER (WHERE s.kind = 'GATE') AS gate_marks,
                     bool_or(s.kind = 'STATE') AS apsc, bool_or(s.kind = 'GATE') AS gate
              FROM question_source qs JOIN source s ON s.id = qs.source_id
              WHERE qs.q_no NOT LIKE '~%' GROUP BY qs.question_id),
            base AS (
              SELECT q.id, q.num, q.topic_id, q.content_key AS key, q.stem_md, q.answer_type, q.nature, q.difficulty,
                     q.answer_status,
                     CASE WHEN sub.slug = 'general-studies' THEN 'GS' ELSE 'EE' END AS paper,
                     coalesce(src.apsc, FALSE) AS apsc, coalesce(src.gate, FALSE) AS gate, src.gate_marks,
                     CASE WHEN q.nature IS NOT NULL THEN q.nature = 'NUMERICAL'
                          ELSE q.answer_type = 'NAT' OR (
                            (SELECT count(*) FROM question_option o WHERE o.question_id = q.id) > 0
                            AND (SELECT count(*) FILTER (WHERE o.body_md ~ '[0-9]') + 1 >= count(*)
                                 FROM question_option o WHERE o.question_id = q.id))
                     END AS numerical
              FROM question q JOIN subject sub ON sub.id = q.subject_id
              LEFT JOIN src ON src.question_id = q.id
              WHERE q.status = 'READY' AND q.topic_id IS NOT NULL AND q.answer_type IN ('MCQ', 'NAT')
                AND sub.slug <> 'engineering-maths'
                AND ((q.origin = 'PYQ' AND (src.apsc OR src.gate))
                     OR (q.origin = 'PRACTICE' AND sub.slug = 'general-studies'))),
            pool AS (
              SELECT b.*,
                     CASE WHEN b.gate_marks >= 2 THEN 'HARD'
                          WHEN NOT b.numerical THEN 'ONE_LINER'
                          WHEN b.gate_marks IS NULL AND b.difficulty = 3 THEN 'HARD'
                          ELSE 'EASY_SUM' END AS kind,
                     EXISTS (SELECT 1 FROM attempt a WHERE a.question_id = b.id AND a.user_id = :uid) AS done
              FROM base b)
            """;

    private static final String CHOICE = """
             WHERE p.paper = :paper
               AND (CAST(:kind AS text) IS NULL OR p.kind = :kind)
               AND (:from = 'ALL' OR (:from = 'APSC' AND p.apsc) OR (:from = 'GATE' AND p.gate))""";

    private final JdbcClient jdbc;

    JdbcOfficeRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<OfficeSummary.Row> summary(long userId) {
        return jdbc.sql(POOL + """
                SELECT p.paper, p.kind, count(*) AS total, count(*) FILTER (WHERE p.done) AS done,
                       count(*) FILTER (WHERE p.apsc) AS apsc, count(*) FILTER (WHERE p.apsc AND p.done) AS apsc_done,
                       count(*) FILTER (WHERE p.gate) AS gate, count(*) FILTER (WHERE p.gate AND p.done) AS gate_done
                FROM pool p GROUP BY p.paper, p.kind
                ORDER BY p.paper, CASE p.kind WHEN 'ONE_LINER' THEN 0 WHEN 'EASY_SUM' THEN 1 ELSE 2 END""")
            .param("uid", userId).query(Rows.of(OfficeSummary.Row.class)).list();
    }

    @Override
    public Optional<Picked> pick(long userId, OfficePaper paper, OfficeKind kind, OfficeFrom from, Collection<Integer> skip) {
        return jdbc.sql(POOL + """
                , choice AS (SELECT p.* FROM pool p""" + " " + CHOICE + """
                )
                SELECT c.id, c.num, c.topic_id, c.key, c.stem_md, c.answer_type, c.nature, c.difficulty, c.answer_status,
                       c.kind, (SELECT count(*) FROM choice x WHERE NOT x.done) AS left_count,
                       (SELECT count(*) FROM choice) AS total
                FROM choice c
                WHERE NOT (c.id = ANY (CAST(:skip AS int[])))
                ORDER BY c.done, random()
                LIMIT 1""")
            .param("uid", userId).param("paper", paper.name()).param("kind", kind == null ? null : kind.name())
            .param("from", from.name()).param("skip", skip.toArray(Integer[]::new))
            .query(Rows.of(PickRow.class)).optional()
            .map(r -> new Picked(new QuestionRow(r.id(), r.num(), r.topicId(), r.key(), r.stemMd(), r.answerType(),
                    r.nature(), r.difficulty(), r.answerStatus()), r.kind(), r.leftCount(), r.total()));
    }

    record PickRow(int id, Integer num, int topicId, String key, String stemMd, String answerType, String nature,
                   Integer difficulty, String answerStatus, String kind, long leftCount, long total) {}
}
