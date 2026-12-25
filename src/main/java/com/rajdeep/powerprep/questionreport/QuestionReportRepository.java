package com.rajdeep.powerprep.questionreport;

import java.time.Instant;
import java.util.List;

public interface QuestionReportRepository {

    /** One report with its question's text and place in the portal. */
    record Row(long id, long userId, String userName, int questionId, String comment, String place, String path,
               Instant createdAt, Instant fixedAt, Integer num, String contentKey, String origin, String answerType,
               String stemMd, String subjectName, String chapterName, String topicName) {}

    boolean questionExists(int questionId);

    /** Saves a report, unless the user has the very same one open already (a second tap, or a send that was tried again). */
    void add(long userId, NewReport report);

    /** Reports, newest first; {@code userId} null = everyone's. */
    List<Row> list(Long userId);

    /** @return how many open reports of the question were closed */
    int markFixed(int questionId);

    /** Undoes the last {@link #markFixed}. @return how many reports are open again */
    int reopen(int questionId);
}
