package com.rajdeep.powerprep.dashboard;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

interface Paper2Repository {
    /** One row per GS chapter, in chapter order. */
    List<ChapterRow> chapters(long userId);

    /** GS topics with at least {@code minAnswers} answers, lowest accuracy first, at most {@code limit}. */
    List<Paper2Progress.WeakTopic> weakTopics(long userId, int minAnswers, int limit);

    /** Finished GS tests, newest first, at most {@code limit}. */
    List<Paper2Progress.Mock> mocks(long userId, int limit);

    /** For each part, its questions in the newest finished GS test that had any. */
    List<PartMockRow> lastMockByPart(long userId);

    record ChapterRow(String slug, String name, String part, boolean studied, boolean revised, int written,
                      int pyqWritten, int answered, int pyqAnswered, int correct, int wrong) {}

    record PartMockRow(String part, String code, String title, Instant at, int total, int correct, int wrong,
                       BigDecimal marksCorrect, BigDecimal marksWrong) {}
}
