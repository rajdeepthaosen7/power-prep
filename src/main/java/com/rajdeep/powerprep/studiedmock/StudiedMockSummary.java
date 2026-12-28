package com.rajdeep.powerprep.studiedmock;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

/**
 * The chapters marked studied (newest first) and how many questions each can give: {@code pyq} past questions,
 * {@code ours} our own mock questions, {@code untried} never answered, {@code wrong} latest answer wrong.
 * {@code mocks}: the user's own mocks made here before (studied chapters, wrong-answers sprint, APGCL pattern, mistakes again), newest first.
 * {@code wrongOpen}: Paper I questions on the retest list that can be solved today (for the wrong-answers sprint); {@code oldGate}: GATE 1992-2006
 * questions per subject and how many the user has tried (the countdown on Today).
 */
public record StudiedMockSummary(List<Chapter> chapters, List<Mock> mocks, long wrongOpen, List<OldGate> oldGate) {
    public record Chapter(int chapterId, String subjectSlug, String subjectName, String chapterSlug, String chapterName,
                          Instant studiedAt, long pyq, long ours, long untried, long wrong) {}

    /** Old GATE (1992-2006) questions of one Paper I subject: written, tried, latest answer wrong. */
    public record OldGate(String subjectSlug, String subjectName, long total, long tried, long wrong) {}

    /**
     * {@code kind}: STUDIED (from studied chapters), WRONG (wrong-answers sprint), APGCL (APGCL-pattern full
     * mock of Paper I), APGCL-HALF (the half one), GS / GS-HALF (the same for Paper II), LEVEL (one level of the mistakes) or FIX (the mistakes of one test
     * again; {@code ofAttempt} = that test's attempt, null for every other kind).
     * {@code paper1Score} / {@code paper1Max}: the electrical part alone, for the mocks of 25 December 2026 that also had General Studies
     * questions (APSC style, submitted); null otherwise.
     * {@code solvedAgain} / {@code rightAgain}: of its wrong and blank questions, how many were answered again anywhere since the
     * submit, and how many of those were right the last time (the plan counts the mistakes as solved when none is left).
     */
    public record Mock(long attemptId, int testId, String kind, Long ofAttempt, String title, String status, String mode, String style, Instant startedAt,
                       Instant submittedAt, BigDecimal score, BigDecimal maxScore, Integer nCorrect, Integer nWrong,
                       Integer nSkipped, int questions, BigDecimal paper1Score, BigDecimal paper1Max,
                       int solvedAgain, int rightAgain) {}
}
