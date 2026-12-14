package com.rajdeep.powerprep.content;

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
 * Content check for content/bank/bank.yml: a gap must fit its paper's marks. (A gap whose question is now written
 * is allowed: the bank ignores it, so writing a question updates the bank by itself. Deleting the line is tidy but
 * not required.) Like PaperTotalsCheckTest it runs all
 * migrations on an EMPTY database named by PP_CHECK_DB_URL, and is skipped when that is not set.
 */
class BankCheckTest {

    @Test
    void gapsFitTheirPapers() throws Exception {
        String url = System.getenv("PP_CHECK_DB_URL");
        assumeTrue(url != null && !url.isBlank(), "PP_CHECK_DB_URL not set: content check skipped");
        String user = System.getenv().getOrDefault("PP_CHECK_DB_USER", "postgres");
        String password = System.getenv().getOrDefault("PP_CHECK_DB_PASSWORD", "postgres");

        Flyway.configure().dataSource(url, user, password).locations("classpath:db/migration").load().migrate();

        try (Connection c = DriverManager.getConnection(url, user, password)) {
            List<String> problems = new ArrayList<>();
            try (ResultSet rs = c.createStatement().executeQuery("""
                    SELECT s.code || ' ' || g.q_no || ': marks differ from the portal'
                    FROM bank_gap g JOIN source s ON s.id = g.source_id
                    JOIN question_source qs ON qs.source_id = g.source_id AND qs.q_no = g.q_no
                    JOIN question q ON q.id = qs.question_id
                    WHERE qs.marks IS DISTINCT FROM g.marks
                    ORDER BY s.code, g.q_no""")) {
                while (rs.next()) problems.add(rs.getString(1));
            }
            assertTrue(problems.isEmpty(), "content/bank/bank.yml gaps that are out of date:\n" + String.join("\n", problems));
        }
    }
}
