package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.NotFoundException;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.Collections;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

/**
 * One of the six growing GATE mocks of the January plan. Owner, 29 Dec 2026: "mock 1 will have chapter 1 of all subjects", then the
 * next chapters, and a small part of the old ones. {@code chapters}: the new ones, as "subject/chapter" slugs, in study order; every
 * chapter is new in one mock. Small chapters go together, so the mocks are about even in what GATE asks from them. The same list with
 * names, and the days, are in src/gatePlan.ts of power-prep-web. Not in the GATE 2027 EE syllabus: the 8085, transducers and numerical methods.
 */
public record GrowingMock(int no, String maths, Set<String> chapters) {
    static final List<GrowingMock> ALL = List.of(
        mock(1, "linear-algebra",
            "electric-circuits: circuit-elements basic-laws node-mesh", "measurements: measurement-basics",
            "electromagnetic-fields: vectors-electrostatics", "signals-systems: signals-basics", "control-systems: control-basics",
            "electrical-machines: magnetic-basics", "power-electronics: power-devices", "analog-digital: digital-basics",
            "power-systems: generation-economics overhead-lines-insulators cables-grounding distribution line-parameters"),
        mock(2, "calculus",
            "electric-circuits: theorems transients", "measurements: bridges-potentiometers",
            "electromagnetic-fields: conductors-dielectrics-capacitance", "signals-systems: lti-convolution", "control-systems: time-response",
            "electrical-machines: dc-machines", "power-electronics: diode-rectifiers", "analog-digital: combinational-circuits",
            "power-systems: line-performance power-flow-compensation"),
        mock(3, "probability-statistics",
            "electric-circuits: sinusoidal-steady-state", "measurements: power-energy", "electromagnetic-fields: magnetostatics",
            "signals-systems: fourier-series", "control-systems: stability-routh",
            "electrical-machines: single-phase-transformer three-phase-transformers", "power-electronics: controlled-rectifiers",
            "analog-digital: sequential-circuits", "power-systems: per-unit load-flow economic-dispatch"),
        mock(4, "vector-calculus",
            "electric-circuits: resonance ac-power", "measurements: instrument-transformers", "electromagnetic-fields: time-varying-fields",
            "signals-systems: fourier-transform", "control-systems: root-locus",
            "electrical-machines: energy-conversion-windings induction-motor", "power-electronics: dc-dc-converters",
            "analog-digital: logic-families-converters diodes", "power-systems: load-frequency-control stability"),
        mock(5, "differential-equations",
            "electric-circuits: coupled-circuits two-port", "measurements: cro-digital", "signals-systems: laplace-transform",
            "control-systems: frequency-response", "electrical-machines: induction-motor-control synchronous-generator",
            "power-electronics: inverters", "analog-digital: transistors-amplifiers", "power-systems: symmetrical-faults unsymmetrical-faults"),
        mock(6, "complex-variables",
            "electric-circuits: three-phase", "signals-systems: sampling-dtft z-transform",
            "control-systems: compensators-controllers state-space", "electrical-machines: synchronous-machines-grid",
            "power-electronics: ac-controllers-svc drives", "analog-digital: op-amps",
            "power-systems: protection circuit-breakers hvdc-facts"));

    static final String MATHS = "engineering-maths";

    /** {@code parts}: "subject: chapter chapter". The maths chapter is one of the new ones too. */
    private static GrowingMock mock(int no, String maths, String... parts) {
        Set<String> chapters = new LinkedHashSet<>();
        for (String part : parts) {
            String[] p = part.split(": ");
            for (String chapter : p[1].split(" ")) chapters.add(p[0] + "/" + chapter);
        }
        chapters.add(MATHS + "/" + maths);
        return new GrowingMock(no, maths, Collections.unmodifiableSet(chapters));
    }

    /** The papers they are made from. 2022, 2024, 2025 and 2026 are taken whole, so a question that came again after 2021 stays out too. */
    static final int FIRST_YEAR = 2010, LAST_YEAR = 2021;

    static GrowingMock of(int no) {
        return ALL.stream().filter(m -> m.no() == no).findFirst().orElseThrow(() -> new NotFoundException("There is no growing mock " + no));
    }

    /** The chapters of the mocks before this one. */
    Set<String> earlier() { return ALL.stream().filter(m -> m.no() < no).flatMap(m -> m.chapters().stream()).collect(Collectors.toSet()); }

    /**
     * A past question one of them may ask. {@code used}: already in one of the user's growing mocks. {@code knew}: the latest answer
     * was right and sure; null: never seen.
     */
    record Candidate(int id, String subject, String chapter, String topic, int marks, boolean used, Boolean knew, Instant lastAt, boolean explained) {
        String key() { return subject + "/" + chapter; }
    }

    /** A question with its GATE marks. */
    record Marked(int id, int marks) {}

    record Section(String name, List<Marked> questions) {}

    /** A try at a growing mock, for the plan page. */
    public record Try(int no, int testId, long attemptId, String status, String mode, String style, Instant startedAt, Instant submittedAt,
                      BigDecimal score, BigDecimal maxScore, Integer nCorrect, Integer nWrong, Integer nSkipped) {}
}
