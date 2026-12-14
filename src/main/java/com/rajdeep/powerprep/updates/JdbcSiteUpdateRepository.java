package com.rajdeep.powerprep.updates;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcSiteUpdateRepository implements SiteUpdateRepository {
    /** Updates the user has not opened, made after the account was. */
    private static final String UNSEEN = """
            NOT EXISTS (SELECT 1 FROM site_update_seen s WHERE s.user_id = :uid AND s.update_key = u.key)
            AND u.published_at > (SELECT created_at FROM app_user WHERE id = :uid)""";

    private final JdbcClient jdbc;

    JdbcSiteUpdateRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<UpdateRow> updates(long userId) {
        return jdbc.sql("SELECT u.key, u.published_at, u.title, NOT (" + UNSEEN + ") AS seen "
                        + "FROM site_update u ORDER BY u.published_at DESC, u.key DESC")
            .param("uid", userId).query(Rows.of(UpdateRow.class)).list();
    }

    @Override
    public List<LineRow> lines() {
        return jdbc.sql("SELECT update_key, text FROM site_update_line ORDER BY update_key, pos")
            .query(Rows.of(LineRow.class)).list();
    }

    @Override
    public List<LinkRow> links() {
        return jdbc.sql("SELECT update_key, kind, label, context, href FROM site_update_link ORDER BY update_key, pos")
            .query(Rows.of(LinkRow.class)).list();
    }

    @Override
    public int unseenCount(long userId) {
        return jdbc.sql("SELECT count(*) FROM site_update u WHERE " + UNSEEN)
            .param("uid", userId).query(Integer.class).single();
    }

    @Override
    public void markAllSeen(long userId) {
        jdbc.sql("INSERT INTO site_update_seen(user_id, update_key) SELECT :uid, key FROM site_update ON CONFLICT DO NOTHING")
            .param("uid", userId).update();
    }
}
