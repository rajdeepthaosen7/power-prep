package com.rajdeep.powerprep.studiedmock;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

/**
 * The chapters marked studied (newest first) and how many questions each can give: {@code pyq} past questions,
 * {@code ours} our own mock questions, {@code untried} never answered, {@code wrong} latest answer wrong.
 * {@code mocks}: the mocks made from studied chapters before, newest first.
 */
public record StudiedMockSummary(List<Chapter> chapters, List<Mock> mocks) {
    public record Chapter(int chapterId, String subjectSlug, String subjectName, String chapterSlug, String chapterName,
                          Instant studiedAt, long pyq, long ours, long untried, long wrong) {}

    public record Mock(long attemptId, int testId, String title, String status, String mode, String style, Instant startedAt,
                       Instant submittedAt, BigDecimal score, BigDecimal maxScore, Integer nCorrect, Integer nWrong,
                       Integer nSkipped, int questions) {}
}
