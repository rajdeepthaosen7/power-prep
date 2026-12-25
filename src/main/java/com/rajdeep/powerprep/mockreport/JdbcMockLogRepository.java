package com.rajdeep.powerprep.mockreport;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcMockLogRepository implements MockLogRepository {
    private final JdbcClient jdbc;

    JdbcMockLogRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<MockLogEntry> entries() {
        return jdbc.sql("""
                SELECT l.id, l.test_attempt_id AS try_id, l.title, l.body, l.updated_at
                FROM mock_log l LEFT JOIN test_attempt ta ON ta.id = l.test_attempt_id
                ORDER BY coalesce(ta.submitted_at, l.created_at) DESC, l.id DESC""")
            .query(Rows.of(MockLogEntry.class)).list();
    }
}
