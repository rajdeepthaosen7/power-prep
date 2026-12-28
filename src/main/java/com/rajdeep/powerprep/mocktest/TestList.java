package com.rajdeep.powerprep.mocktest;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

/** Tests tab of a subject: chapter-wise tests, and whole-subject tests. Each test carries the user's attempts. */
public record TestList(List<Chapter> chapters, List<Test> subjectTests) {

    public record Chapter(int id, String slug, String name, int sortOrder, List<Test> tests) {}

    /** left: how many of its questions the user has not answered since first opening it, in this test or anywhere else in the portal;
     *  null when it was never opened. A set submitted half done still has some left (owner, 28 Dec 2026). */
    public record Test(int id, Integer num, String code, String title, String variant, String description, Integer durationMin,
                       BigDecimal marksCorrect, BigDecimal marksWrong, Integer chapterId, long questions,
                       List<Attempt> attempts, Integer left) {
        Test withAttempts(List<Attempt> a, Integer left) {
            return new Test(id, num, code, title, variant, description, durationMin, marksCorrect, marksWrong, chapterId, questions, a, left);
        }
    }

    /** mode: TEST, PREPARE or REVISION; style: APSC or GATE. */
    public record Attempt(long id, int testId, String status, Instant startedAt, Instant submittedAt, BigDecimal score,
                          BigDecimal maxScore, Integer nCorrect, Integer nWrong, Integer nSkipped, String mode, String style) {}
}
