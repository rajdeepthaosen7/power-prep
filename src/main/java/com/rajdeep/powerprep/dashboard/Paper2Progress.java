package com.rajdeep.powerprep.dashboard;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

/**
 * Progress on APSC Paper II (General Studies and General English): 100 MCQs, +1 / -0.25, about 25 questions from each
 * of the four parts. Answer counts use the latest answer to each question, as the Paper I dashboard does.
 */
public record Paper2Progress(Summary summary, List<Part> parts, List<WeakTopic> weakTopics, List<Mock> mocks,
                             Dashboard.Calendar calendar) {

    /**
     * The four boxes at the top. likely: the rough Paper II score out of 100 (25 questions per part at the user's
     * accuracy in that part, +1 / -0.25); null until every part has at least {@link Paper2Service#MIN_ANSWERS} answers.
     */
    public record Summary(int chapters, int studied, int pyqWritten, int pyqSolved, int answered, int correct, int wrong,
                          Mock bestMock, BigDecimal likely) {}

    /**
     * One APSC part (English, Aptitude and reasoning, Emotional intelligence, GK). written = all questions on the site
     * (past and practice, such as the current affairs questions); pastWritten / pastAnswered = the past APSC questions
     * only, which is what the summary's pyqWritten / pyqSolved add up; likely = this part's share of the rough score, out of 25, or null with fewer than {@link Paper2Service#MIN_ANSWERS}
     * answers; lastMock = this part's questions in the latest GS test that had any.
     */
    public record Part(String name, int chapters, int studied, int written, int answered, int pastWritten,
                       int pastAnswered, int correct, int wrong, BigDecimal likely, PartMock lastMock, List<Chapter> chapterRows) {}

    public record Chapter(String slug, String name, boolean studied, boolean revised, int written, int answered,
                          int pastWritten, int pastAnswered, int correct, int wrong) {}

    /** total = this part's questions in that test; score uses the test's own marking. */
    public record PartMock(String code, String title, Instant at, int total, int correct, int wrong, BigDecimal score) {}

    /** A GS topic with low accuracy; chapterSlug is where its notes and questions live. */
    public record WeakTopic(String slug, String name, String chapterSlug, String chapterName, int answered, int correct) {}

    /** One finished GS test (every question in it is a GS question). mode: TEST, PREPARE or REVISION. */
    public record Mock(long attemptId, String code, String title, String kind, String mode, Instant at,
                       BigDecimal score, BigDecimal maxScore, Integer correct, Integer wrong, Integer skipped) {}
}
