package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.NotFoundException;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

/**
 * One of the six growing GATE mocks of the January plan (owner, 28 Dec 2026): each brings a new part of the syllabus with its maths
 * chapter, and the parts before it come back. {@code subjects} and {@code maths}: slugs of the new part. The days are in
 * src/gatePlan.ts of power-prep-web. Not in the GATE 2027 EE syllabus, so left out: the 8085 and numerical methods.
 */
public record GrowingMock(int no, String name, Set<String> subjects, String maths) {
    static final List<GrowingMock> ALL = List.of(
        new GrowingMock(1, "Circuits and measurements", Set.of("electric-circuits", "measurements"), "linear-algebra"),
        new GrowingMock(2, "Signals and control", Set.of("signals-systems", "control-systems"), "calculus"),
        new GrowingMock(3, "Machines", Set.of("electrical-machines"), "probability-statistics"),
        new GrowingMock(4, "Power systems and fields", Set.of("power-systems", "electromagnetic-fields"), "vector-calculus"),
        new GrowingMock(5, "Power electronics", Set.of("power-electronics"), "differential-equations"),
        new GrowingMock(6, "Analog and digital", Set.of("analog-digital"), "complex-variables"));

    /** The papers they are made from. 2023 to 2026 are taken whole, so a question that came again in one of those stays out too. */
    static final int FIRST_YEAR = 2010, LAST_YEAR = 2022;

    static GrowingMock of(int no) {
        return ALL.stream().filter(m -> m.no() == no).findFirst().orElseThrow(() -> new NotFoundException("There is no growing mock " + no));
    }

    private Set<GrowingMock> before() { return ALL.stream().filter(m -> m.no() < no).collect(Collectors.toSet()); }

    Set<String> earlierSubjects() { return before().stream().flatMap(m -> m.subjects().stream()).collect(Collectors.toSet()); }

    Set<String> earlierMaths() { return before().stream().map(GrowingMock::maths).collect(Collectors.toSet()); }

    /**
     * A past question one of them may ask. {@code used}: already in one of the user's growing mocks. {@code knew}: the latest answer
     * was right and sure; null: never seen.
     */
    record Candidate(int id, String subject, String chapter, int marks, boolean used, Boolean knew, Instant lastAt, boolean explained) {}

    /** A question with its GATE marks. */
    record Marked(int id, int marks) {}

    record Section(String name, List<Marked> questions) {}

    /** A try at a growing mock, for the plan page. */
    public record Try(int no, int testId, long attemptId, String status, String mode, String style, Instant startedAt, Instant submittedAt,
                      BigDecimal score, BigDecimal maxScore, Integer nCorrect, Integer nWrong, Integer nSkipped) {}
}
