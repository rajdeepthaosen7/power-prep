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
 * Content check for content/linked.yml, on the EMPTY database of PP_CHECK_DB_URL like {@link BankCheckTest} (skipped when that is
 * not set): every part of a linked set is written, and no question that says it is linked, or points back to another one, is without a set.
 */
class LinkedCheckTest {

    @Test
    void linkedQuestionsAreWholeSets() throws Exception {
        String url = System.getenv("PP_CHECK_DB_URL");
        assumeTrue(url != null && !url.isBlank(), "PP_CHECK_DB_URL not set: content check skipped");
        String user = System.getenv().getOrDefault("PP_CHECK_DB_USER", "postgres");
        String password = System.getenv().getOrDefault("PP_CHECK_DB_PASSWORD", "postgres");

        Flyway.configure().dataSource(url, user, password).locations("classpath:db/migration").load().migrate();

        try (Connection c = DriverManager.getConnection(url, user, password)) {
            List<String> problems = new ArrayList<>();
            try (ResultSet rs = c.createStatement().executeQuery("""
                    SELECT k.set_key || ': a part is missing or not written' FROM question_linked k JOIN question q ON q.id = k.question_id
                    GROUP BY k.set_key HAVING count(*) < 2 OR max(k.part) <> count(*) OR NOT bool_and(q.status = 'READY' AND q.stem_md IS NOT NULL)
                    UNION ALL
                    SELECT q.content_key || ': linked, but not in content/linked.yml' FROM question q
                    WHERE q.status = 'READY' AND q.stem_md ~* '(common data (for|question)|linked answer|statement for q)'
                      AND q.id NOT IN (SELECT question_id FROM question_linked)
                    UNION ALL
                    SELECT q.content_key || ': its stem points to the previous question' FROM question q
                    WHERE q.status = 'READY' AND q.stem_md ~* 'previous question'""")) {
                while (rs.next()) problems.add(rs.getString(1));
            }
            assertTrue(problems.isEmpty(), "content/linked.yml is out of date:\n" + String.join("\n", problems));
        }
    }
}
