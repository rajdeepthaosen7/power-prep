package com.rajdeep.powerprep.strategy;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.Collection;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcStrategyRepository implements StrategyRepository {
    private final JdbcClient jdbc;

    JdbcStrategyRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<SourceRow> bySource(Collection<String> sources) {
        if (sources.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT s.code AS source, sub.slug AS subject, sub.name AS subject_name, coalesce(c.part, '') AS part,
                       count(DISTINCT q.id) AS questions
                FROM question_source qs JOIN source s ON s.id = qs.source_id
                JOIN question q ON q.id = qs.question_id AND q.status = 'READY'
                JOIN subject sub ON sub.id = q.subject_id
                JOIN topic t ON t.id = q.topic_id JOIN chapter c ON c.id = t.chapter_id
                WHERE s.code IN (:sources)
                GROUP BY s.code, sub.slug, sub.name, coalesce(c.part, '')""")
            .param("sources", sources).query(Rows.of(SourceRow.class)).list();
    }

    @Override
    public List<AreaRow> areas() {
        return jdbc.sql("""
                SELECT sub.slug AS subject, sub.name AS subject_name, coalesce(c.part, '') AS part,
                       count(*) FILTER (WHERE q.origin = 'PYQ') AS pyq,
                       count(*) FILTER (WHERE q.origin <> 'PYQ') AS practice
                FROM question q JOIN subject sub ON sub.id = q.subject_id
                JOIN topic t ON t.id = q.topic_id JOIN chapter c ON c.id = t.chapter_id
                WHERE q.status = 'READY'
                GROUP BY sub.slug, sub.name, coalesce(c.part, '')""")
            .query(Rows.of(AreaRow.class)).list();
    }
}
