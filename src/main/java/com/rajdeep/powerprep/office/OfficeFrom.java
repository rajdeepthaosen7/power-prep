package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.error.BadRequestException;

/**
 * Which past papers: ALL, APSC (every state exam: APSC AM, JE, AE and the like), GATE, one of the three 2023 power-company
 * papers (APGCL, APDCL, AEGCL, each with its GS paper) or OTHER_APSC (the other state papers). {@link #sql()} is the
 * condition on a {@code source s} row; it is a fixed text per value, so it is safe to put into SQL.
 */
public enum OfficeFrom {
    ALL("s.kind IN ('GATE', 'STATE')"),
    APSC("s.kind = 'STATE'"),
    GATE("s.kind = 'GATE'"),
    APGCL("s.exam IN ('APGCL', 'APGCLGS')"),
    APDCL("s.exam IN ('APDCL', 'APDCLGS')"),
    AEGCL("s.exam IN ('AEGCL', 'AEGCLGS')"),
    OTHER_APSC("s.kind = 'STATE' AND s.exam NOT IN ('APGCL', 'APGCLGS', 'APDCL', 'APDCLGS', 'AEGCL', 'AEGCLGS')");

    private final String sql;

    OfficeFrom(String sql) { this.sql = sql; }

    /** The condition on {@code source s} that keeps this choice's papers. */
    String sql() { return sql; }

    public static OfficeFrom parse(String value) {
        if (value == null || value.isBlank()) return ALL;
        try {
            return valueOf(value.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new BadRequestException("from must be ALL, APSC, GATE, APGCL, APDCL, AEGCL or OTHER_APSC");
        }
    }
}
