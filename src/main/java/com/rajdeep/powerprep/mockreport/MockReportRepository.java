package com.rajdeep.powerprep.mockreport;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

interface MockReportRepository {
    /** Every published test for everyone, and the user's own ones. */
    List<TestRow> tests(long userId);

    /** The user's tries, oldest first. */
    List<TryRow> tries(long userId);

    /** The questions of each try, counted by topic. */
    List<TopicRow> topics(long userId);

    /** The user's comments on questions of submitted tries, newest try first, in question order. */
    List<CommentRow> comments(long userId);

    /** The user's tries in which the switch "Experiment" was used, newest first. */
    List<MockReport.Experiment> experiments(long userId);

    record CommentRow(long tryId, String style, int questionId, int questionNo, Integer num, String subject, String chapter, String topic,
                      String comment, String stemMd, String answerType, BigDecimal natMin, BigDecimal natMax, String chosen,
                      BigDecimal natValue, Boolean correct, String selfMark) {}

    record TestRow(int id, Integer num, String code, String title, String kind, String variant, Integer durationMin, boolean own,
                   String subject, Integer chapterNo, String chapter, int questions) {}

    record TryRow(long id, int testId, String status, Instant startedAt, Instant submittedAt, BigDecimal score, BigDecimal maxScore,
                  Integer nCorrect, Integer nWrong, Integer nBlank, Long timeMs, String mode, String style, int answersSaved,
                  BigDecimal knownScore) {}

    /** {@code subject} is the part (English, GK, ...) for Paper II. */
    record TopicRow(long tryId, String subject, String chapter, String topic, int total, int correct, int wrong, int guessed) {}
}
