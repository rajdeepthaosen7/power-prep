package com.rajdeep.powerprep.sheet;

import java.util.List;
import java.util.Map;

/**
 * A subject's formula and fact sheet: every formula, remember and watch-out box of its notes, chapter by chapter, in the
 * order of the notes. {@code figures}: the pictures these boxes show, by key.
 */
public record FactSheet(String subjectSlug, String subjectName, List<Chapter> chapters, Map<String, String> figures) {
    public record Chapter(String slug, String name, int sortOrder, List<Box> boxes) {}

    /** {@code kind} formula / remember / watchout; {@code meta} the words after the fence name; {@code body} the box text. */
    public record Box(String kind, String meta, String body, String topic) {}
}
