package com.rajdeep.powerprep.search;

/**
 * One search result.
 *
 * <ul><li>{@code kind}: CHAPTER, TOPIC, NOTE, QUESTION or MOCK.</li>
 * <li>{@code num}: the item number (C14, T57, Q482, M8) where it has one; a note has none.</li>
 * <li>{@code scope}: P1 (Paper I), P2 (Paper II, GS) or MATHS.</li>
 * <li>{@code title} and {@code snippet}: the matching words are wrapped in {@link SearchService#MARK_START} and
 * {@link SearchService#MARK_END} (characters that never appear in content), for the site to show in bold.
 * {@code snippet} is null when the row has no text beyond its title.</li>
 * <li>{@code place}: where it lives ("Power Systems › Per-unit system").</li>
 * <li>{@code subjectSlug}, {@code chapterSlug}, {@code topicSlug}, {@code sectionId}, {@code testCode}: what the
 * site needs to open it (null where it has no such place).</li></ul>
 */
public record SearchHit(String kind, Integer num, String scope, String title, String snippet, String place,
                        String subjectSlug, String chapterSlug, String topicSlug, Integer sectionId,
                        String testCode) {}
