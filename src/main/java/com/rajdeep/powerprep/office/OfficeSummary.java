package com.rajdeep.powerprep.office;

import java.util.List;

/**
 * How many questions each paper and kind has, and how many the user has tried at least once (in any tab).
 * {@code chapters} breaks the pool down by subject and chapter. {@code apsc} and {@code gate} count the questions asked in APSC/state papers and in GATE (a question can be both).
 */
public record OfficeSummary(List<Row> rows, List<ChapterRow> chapters) {
    public record Row(String paper, String kind, long total, long done, long apsc, long apscDone, long gate, long gateDone) {}

    /** One chapter of the pool, for the subject and chapter filters ({@code chapterSlug} null: topics outside a chapter). */
    public record ChapterRow(String paper, String subjectSlug, String subjectName, String chapterSlug, String chapterName,
                             long total, long done, long wrong) {}
}
