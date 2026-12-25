package com.rajdeep.powerprep.mockreport;

/**
 * Was a try at a mock a real one? Some submitted tries were opened and closed with nearly every question blank; their
 * scores say nothing, so only {@link #REAL} tries count in averages and as "finished".
 */
public enum TryKind {
    /** Submitted with at least half of the questions answered. */
    REAL,
    /** Submitted with 20% to 50% answered: stopped midway. */
    PARTIAL,
    /** Submitted with under 20% answered. */
    ABANDONED,
    /** Started, not submitted. */
    RUNNING;

    static final int REAL_FROM_PCT = 50, PARTIAL_FROM_PCT = 20;

    static TryKind of(boolean submitted, int answered, int questions) {
        if (!submitted) return RUNNING;
        int part = answered * 100;
        if (questions > 0 && part >= REAL_FROM_PCT * questions) return REAL;
        return questions > 0 && part >= PARTIAL_FROM_PCT * questions ? PARTIAL : ABANDONED;
    }
}
