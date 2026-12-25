package com.rajdeep.powerprep.mockreport;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

/**
 * Every mock on the portal and how the signed-in user did in each: one place to read (owner, 25 Dec 2026: "a page where
 * all these mocks are analysed, a dashboard for you, not for me"; "you" is the assistant that answers his questions).
 */
public record MockReport(Instant asOf, Totals totals, List<Group> groups, List<Mock> mocks, List<Try> tries,
                         List<Area> subjects, List<Area> chapters, List<Area> topics) {

    /** {@code fullMocks} counts the Paper I one, which is made on press, once. {@code readyMade}: tests stored for everyone. */
    public record Totals(int fullMocks, int fullMocksFinished, int readyMade, int realTries, int partialTries,
                         int abandonedTries, int runningTries) {}

    /** {@code ready}: mocks one can start; {@code tried}: with any submitted or running try; {@code finished}: with a real try. */
    public record Group(MockGroup key, String label, String about, boolean fullLength, int ready, int tried, int finished,
                        BigDecimal averagePct, BigDecimal bestPct) {}

    /** {@code testId} null: the Paper I full and half mocks, made when they are started. {@code tryIds}: the tries at it, oldest first. */
    public record Mock(Integer testId, Integer num, String title, MockGroup group, String subject, Integer chapterNo,
                       String chapter, String variant, int questions, Integer minutes, List<Long> tryIds, boolean finished) {}

    /**
     * One try. {@code timed}: taken with the clock. {@code answered} is null when it cannot be known: a running timed test
     * keeps its answers in the browser until it is submitted. {@code areas}: its subjects (or parts of Paper II);
     * {@code chapters}: the same by chapter, read by the APGCL week plan to choose the next topic.
     */
    public record Try(long id, int testId, Integer num, String title, MockGroup group, TryKind kind, boolean timed, String mode,
                      String style, Instant startedAt, Instant submittedAt, Integer minutesTaken, Integer minutesAllowed,
                      int questions, Integer answered, Integer right, Integer wrong, Integer blank, BigDecimal score,
                      BigDecimal maxScore, BigDecimal scorePct, BigDecimal accuracyPct, List<Area> areas, List<Area> chapters) {}

    /**
     * Answers given in mocks, added up for a subject (or a part of Paper II), a chapter or a topic. {@code blank} counts
     * only real and partial tries. {@code guessed}: right, but marked as a guess or not known. Accuracy is right / answered.
     */
    public record Area(String subject, String chapter, String topic, int answered, int right, int wrong, int guessed, int blank,
                       BigDecimal accuracyPct) {}
}
