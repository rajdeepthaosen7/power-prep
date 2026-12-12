package com.rajdeep.powerprep.content;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.junit.jupiter.api.Assumptions.assumeTrue;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.util.ArrayList;
import java.util.List;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;

/**
 * Content check: every GATE paper in the portal agrees with content/gate-papers/totals.yml (no more questions than the
 * paper has, marks only 1 or 2, every paper has a total). Runs all migrations on an EMPTY database, so it needs one:
 * set PP_CHECK_DB_URL (plus PP_CHECK_DB_USER / PP_CHECK_DB_PASSWORD). The deploy workflow does, with a Postgres service;
 * locally the test is skipped unless the variable is set. Never point it at the live database.
 */
class PaperTotalsCheckTest {

    @Test
    void gatePapersMatchTheirTotals() throws Exception {
        String url = System.getenv("PP_CHECK_DB_URL");
        assumeTrue(url != null && !url.isBlank(), "PP_CHECK_DB_URL not set: content check skipped");
        String user = System.getenv().getOrDefault("PP_CHECK_DB_USER", "postgres");
        String password = System.getenv().getOrDefault("PP_CHECK_DB_PASSWORD", "postgres");

        Flyway.configure().dataSource(url, user, password).locations("classpath:db/migration").load().migrate();

        try (Connection c = DriverManager.getConnection(url, user, password)) {
            List<String> problems = new ArrayList<>();
            try (ResultSet rs = c.createStatement().executeQuery(
                    "SELECT code, set_code, problem FROM gate_paper_total_problem ORDER BY code, set_code")) {
                while (rs.next()) problems.add(rs.getString(1) + " " + rs.getString(2) + ": " + rs.getString(3));
            }
            assertTrue(problems.isEmpty(), "GATE papers that disagree with content/gate-papers/totals.yml:\n" + String.join("\n", problems));
            try (ResultSet rs = c.createStatement().executeQuery("SELECT count(*) FROM gate_paper_total")) {
                rs.next();
                assertEquals(40, rs.getInt(1), "paper rows in gate_paper_total (update this number when a paper is added)");
            }
        }
    }
}
