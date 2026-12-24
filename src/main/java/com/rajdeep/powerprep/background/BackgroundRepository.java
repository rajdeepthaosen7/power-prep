package com.rajdeep.powerprep.background;

import java.util.List;
import java.util.Optional;

interface BackgroundRepository {
    record Thumb(long id, byte[] thumb) {}

    /** Oldest first. */
    List<Long> ids(long userId);
    List<Thumb> thumbs(long userId);
    Optional<byte[]> find(long userId, long id);
    long add(long userId, byte[] jpeg, byte[] thumb);
    /** @return false if this user has no such picture */
    boolean delete(long userId, long id);
}
