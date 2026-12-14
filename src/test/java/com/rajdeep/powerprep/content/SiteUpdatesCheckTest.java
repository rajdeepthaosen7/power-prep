package com.rajdeep.powerprep.content;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.junit.jupiter.api.Assumptions.assumeTrue;

import java.nio.file.Files;
import java.nio.file.Path;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.util.stream.Stream;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;

/**
 * Content check for the What's new log: R__site_updates.sql holds every file in content/updates (so nobody forgot to run
 * content/tools/build_updates.py) and every update has at least one line. Needs an EMPTY database, like
 * {@link PaperTotalsCheckTest}: set PP_CHECK_DB_URL; skipped otherwise. Never point it at the live database.
 */
class SiteUpdatesCheckTest {

    @Test
    void everyUpdateFileIsBuiltAndHasLines() throws Exception {
        String url = System.getenv("PP_CHECK_DB_URL");
        assumeTrue(url != null && !url.isBlank(), "PP_CHECK_DB_URL not set: content check skipped");
        String user = System.getenv().getOrDefault("PP_CHECK_DB_USER", "postgres");
        String password = System.getenv().getOrDefault("PP_CHECK_DB_PASSWORD", "postgres");
        Path dir = Path.of("content/updates");
        assumeTrue(Files.isDirectory(dir), "content/updates not found from " + Path.of("").toAbsolutePath());
        long files;
        try (Stream<Path> s = Files.list(dir)) {
            files = s.filter(p -> p.getFileName().toString().endsWith(".yml")).count();
        }

        Flyway.configure().dataSource(url, user, password).locations("classpath:db/migration").load().migrate();

        try (Connection c = DriverManager.getConnection(url, user, password)) {
            try (ResultSet rs = c.createStatement().executeQuery("SELECT count(*) FROM site_update")) {
                rs.next();
                assertEquals(files, rs.getLong(1),
                    "updates in the database vs files in content/updates: run python3 content/tools/build_updates.py");
            }
            try (ResultSet rs = c.createStatement().executeQuery(
                    "SELECT count(*) FROM site_update u WHERE NOT EXISTS (SELECT 1 FROM site_update_line l WHERE l.update_key = u.key)")) {
                rs.next();
                assertTrue(rs.getLong(1) == 0, "every update needs at least one line");
            }
        }
    }
}
