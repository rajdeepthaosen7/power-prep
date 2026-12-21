package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.study.QuestionRow;
import java.util.Collection;
import java.util.List;
import java.util.Optional;

interface OfficeRepository {

    /** Counts by paper and kind; {@code done} counts the user's tried questions (-1 = nobody signed in: all 0). */
    List<OfficeSummary.Row> summary(long userId);

    /** Counts by paper, subject and chapter (for the filters); {@code wrong} = latest answer wrong. */
    List<OfficeSummary.ChapterRow> chapters(long userId);

    /** A random question of the choice: one the user has not tried yet if any is left, never one in {@code skip}. */
    Optional<Picked> pick(long userId, OfficeFilter filter, Collection<Integer> skip);

    record Picked(QuestionRow question, String kind, long left, long total) {}
}
