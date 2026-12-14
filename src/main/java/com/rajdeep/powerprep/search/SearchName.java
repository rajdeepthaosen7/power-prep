package com.rajdeep.powerprep.search;

/**
 * A chapter, topic or mock name, for the search box to match instantly in the browser while the full search runs.
 * Same fields as {@link SearchHit}, without the marks and the snippet.
 */
public record SearchName(String kind, Integer num, String scope, String title, String place,
                         String subjectSlug, String chapterSlug, String topicSlug, String testCode) {}
