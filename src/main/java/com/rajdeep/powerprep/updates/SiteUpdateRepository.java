package com.rajdeep.powerprep.updates;

import java.time.Instant;
import java.util.List;

public interface SiteUpdateRepository {

    /** An update with whether this user has seen it (updates from before the account was made count as seen). */
    record UpdateRow(String key, Instant publishedAt, String title, boolean seen) {}

    record LineRow(String updateKey, String text) {}

    record LinkRow(String updateKey, String kind, String label, String context, String href) {}

    /** Newest first. */
    List<UpdateRow> updates(long userId);

    /** All lines, in order within each update. */
    List<LineRow> lines();

    /** All links, in order within each update. */
    List<LinkRow> links();

    int unseenCount(long userId);

    /** Marks every current update as seen by the user. */
    void markAllSeen(long userId);
}
