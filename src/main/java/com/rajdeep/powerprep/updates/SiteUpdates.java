package com.rajdeep.powerprep.updates;

import java.time.Instant;
import java.util.List;

/** The What's new page: every site update, newest first, and how many the user has not seen yet. */
public record SiteUpdates(int unseen, List<Item> items) {

    /** One update (usually one deployment). {@code seen} is false for an update the user has not opened yet. */
    public record Item(String key, Instant publishedAt, String title, List<String> lines, List<Link> links, boolean seen) {}

    /** A link of an update: kind chapter, lesson or page (a site path) or pr (a GitHub pull request URL). */
    public record Link(String kind, String label, String context, String href) {}

    /** The bell's number. */
    public record Unseen(int unseen) {}
}
