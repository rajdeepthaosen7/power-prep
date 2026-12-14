package com.rajdeep.powerprep.dashboard;

/**
 * Which part of the APSC exam a Progress view counts. Paper I is Electrical Engineering (every subject but GS);
 * Paper II is General Studies and General English (the general-studies subject).
 */
public enum Scope {
    ALL, PAPER1, PAPER2;

    /** The subject slug of Paper II. */
    public static final String GS_SLUG = "general-studies";

    /** "1" gives Paper I, "2" gives Paper II, anything else (or nothing) gives everything, as before. */
    public static Scope fromParam(String paper) {
        if ("1".equals(paper)) return PAPER1;
        if ("2".equals(paper)) return PAPER2;
        return ALL;
    }
}
