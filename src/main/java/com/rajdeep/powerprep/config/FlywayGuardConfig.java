package com.rajdeep.powerprep.config;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.sql.Timestamp;
import java.time.Instant;

import javax.sql.DataSource;

import com.zaxxer.hikari.HikariDataSource;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.ObjectProvider;
import org.springframework.boot.flyway.autoconfigure.FlywayMigrationStrategy;
import org.springframework.boot.info.BuildProperties;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/**
 * Only the newest build may run the database migrations.
 *
 * <p>On AWS Lambda every published version starts the app (and so Flyway) when it is published, and Lambda can start an
 * old version again later (SnapStart re-initialises a version some minutes after it is published). All content lives in
 * repeatable {@code R__} scripts, so an older build that starts after a newer one re-runs its older scripts and rolls the
 * content back (seen on 23 Dec 2026: questions written in one PR vanished when the previous version started again).
 *
 * <p>So each build records its build time in {@code app_migrated_build} after migrating, and a build older than the one
 * recorded skips the migration. Check, migrate and record happen under one Postgres advisory lock, so two versions that
 * start together cannot interleave. The lock is held on a connection of its own, outside the pool, so Flyway still has
 * every pooled connection it needs. Without build information (tests, local runs) it simply migrates.
 */
@Configuration
public class FlywayGuardConfig {
    private static final Logger log = LoggerFactory.getLogger(FlywayGuardConfig.class);
    /** Any fixed number; it only has to differ from Flyway's own lock key. */
    private static final long LOCK_KEY = 7_365_021_223L;

    @Bean
    FlywayMigrationStrategy newestBuildOnly(ObjectProvider<BuildProperties> buildInfo) {
        return flyway -> {
            BuildProperties build = buildInfo.getIfAvailable();
            Instant mine = build == null ? null : build.getTime();
            if (mine == null) {
                flyway.migrate();
                return;
            }
            DataSource ds = flyway.getConfiguration().getDataSource();
            try (Connection c = lockConnection(ds)) {
                c.setAutoCommit(true);
                try (Statement s = c.createStatement()) {
                    s.execute("CREATE TABLE IF NOT EXISTS app_migrated_build (id INT PRIMARY KEY, build_time TIMESTAMPTZ NOT NULL,"
                            + " build_version TEXT, migrated_at TIMESTAMPTZ NOT NULL DEFAULT now())");
                    s.execute("SELECT pg_advisory_lock(" + LOCK_KEY + ")");
                }
                try {
                    Instant recorded = null;
                    try (Statement s = c.createStatement();
                         ResultSet rs = s.executeQuery("SELECT build_time FROM app_migrated_build WHERE id = 1")) {
                        if (rs.next()) {
                            recorded = rs.getTimestamp(1).toInstant();
                        }
                    }
                    if (recorded != null && recorded.isAfter(mine)) {
                        log.warn("Skipping database migrations: this build ({}) is older than the one that last migrated ({}).",
                                mine, recorded);
                        return;
                    }
                    flyway.migrate();
                    try (PreparedStatement ps = c.prepareStatement(
                            "INSERT INTO app_migrated_build (id, build_time, build_version, migrated_at) VALUES (1, ?, ?, now())"
                                    + " ON CONFLICT (id) DO UPDATE SET build_time = EXCLUDED.build_time,"
                                    + " build_version = EXCLUDED.build_version, migrated_at = now()")) {
                        ps.setTimestamp(1, Timestamp.from(mine));
                        ps.setString(2, build.getVersion());
                        ps.executeUpdate();
                    }
                } finally {
                    try (Statement s = c.createStatement()) {
                        s.execute("SELECT pg_advisory_unlock(" + LOCK_KEY + ")");
                    }
                }
            } catch (SQLException e) {
                throw new IllegalStateException("Could not check which build last migrated the database", e);
            }
        };
    }

    /** A connection outside the pool for the advisory lock (Flyway needs the pooled ones while it runs). */
    private static Connection lockConnection(DataSource ds) throws SQLException {
        if (ds.isWrapperFor(HikariDataSource.class)) {
            HikariDataSource h = ds.unwrap(HikariDataSource.class);
            return DriverManager.getConnection(h.getJdbcUrl(), h.getUsername(), h.getPassword());
        }
        return ds.getConnection();
    }
}
