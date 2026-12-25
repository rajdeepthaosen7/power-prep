package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.SourceView;
import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

/**
 * A running test: questions without answers. {@code serverNow} lets the browser correct its clock for the timer.
 * {@code mode} TEST, PREPARE or REVISION ({@code timeLimitMin} null: no timer), {@code style} APSC or GATE. Each question says how it is asked ({@code askedAs}:
 * MCQ, MSQ or NAT), its GATE marks and its {@code section} of the paper (null: none),
 * and the papers it was asked in ({@code sources}, empty for our own; {@link SourceView#paperOnly(boolean)}). In PREPARE mode, {@code answered} holds the questions already answered,
 * with their solutions, so a resumed attempt shows them again.
 */
public record StartedTest(long attemptId, String startedAt, String serverNow, TestMeta test, String mode, String style,
                          Integer timeLimitMin, List<Question> questions, Map<String, String> figures,
                          List<PreparedAnswer> answered) {
    public record Question(int id, int position, String stemMd, List<OptionView> options, String askedAs, BigDecimal marks, String section,
                           List<SourceView> sources) {}

    record QuestionRow(int id, int position, String stemMd, String answerType, BigDecimal natMin, BigDecimal natMax,
                       BigDecimal marks, String section) {}
}
