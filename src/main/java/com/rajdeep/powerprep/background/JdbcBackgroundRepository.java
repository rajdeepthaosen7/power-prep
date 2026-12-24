package com.rajdeep.powerprep.background;

import java.util.List;
import java.util.Optional;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

/** Every statement names the user, so a picture's number alone never opens it. */
@Repository
class JdbcBackgroundRepository implements BackgroundRepository {
    private final JdbcClient jdbc;

    JdbcBackgroundRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<Long> ids(long userId) {
        return jdbc.sql("SELECT id FROM private_background WHERE user_id = :user ORDER BY id").param("user", userId).query(Long.class).list();
    }

    @Override
    public List<Thumb> thumbs(long userId) {
        return jdbc.sql("SELECT id, thumb FROM private_background WHERE user_id = :user ORDER BY id").param("user", userId)
            .query((rs, n) -> new Thumb(rs.getLong(1), rs.getBytes(2))).list();
    }

    @Override
    public Optional<byte[]> find(long userId, long id) {
        return jdbc.sql("SELECT jpeg FROM private_background WHERE user_id = :user AND id = :id").param("user", userId).param("id", id)
            .query((rs, n) -> rs.getBytes(1)).optional();
    }

    @Override
    public long add(long userId, byte[] jpeg, byte[] thumb) {
        return jdbc.sql("INSERT INTO private_background (user_id, jpeg, thumb) VALUES (:user, :jpeg, :thumb) RETURNING id")
            .param("user", userId).param("jpeg", jpeg).param("thumb", thumb).query(Long.class).single();
    }

    @Override
    public boolean delete(long userId, long id) {
        return jdbc.sql("DELETE FROM private_background WHERE user_id = :user AND id = :id").param("user", userId).param("id", id).update() > 0;
    }
}
