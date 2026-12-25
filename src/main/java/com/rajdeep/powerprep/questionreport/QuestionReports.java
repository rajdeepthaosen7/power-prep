package com.rajdeep.powerprep.questionreport;

import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.SourceView;
import java.time.Instant;
import java.util.List;
import java.util.Map;

/**
 * Every reported question, one entry per question: the open ones first, each part with the latest report on top.
 * {@code canFix}: the user may mark questions as fixed (the admin).
 */
public record QuestionReports(Instant asOf, long open, long fixed, boolean canFix, List<Question> questions,
                              Map<String, String> figures) {

    /**
     * {@code key}: the question's key in the content files. {@code fixedAt}: null while the question is open.
     * The right answer is never here: the question may be one the user has not tried yet.
     */
    public record Question(int id, Integer num, String key, String origin, String answerType, String stemMd,
                           List<OptionView> options, List<SourceView> sources, String subjectName, String chapterName,
                           String topicName, boolean open, Instant fixedAt, Instant lastReportedAt, List<Report> reports) {}

    /** One report, newest first inside its question. {@code by}: who sent it, only when it was someone else. */
    public record Report(long id, Instant at, String place, String path, String comment, Instant fixedAt, String by) {}
}
