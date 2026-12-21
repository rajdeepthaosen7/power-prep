package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.error.BadRequestException;

/**
 * One choice on the Office tab. {@code kind} null = every kind; {@code subject} / {@code chapter} are slugs (null = all);
 * {@code yearFrom} / {@code yearTo} keep questions asked in a paper of {@code from} in those years (null = any year).
 */
public record OfficeFilter(OfficePaper paper, OfficeKind kind, OfficeFrom from, String subject, String chapter,
                           Integer yearFrom, Integer yearTo, OfficeStatus status) {
    static final int FIRST_YEAR = 1950, LAST_YEAR = 2100;

    public OfficeFilter {
        if (paper == null) paper = OfficePaper.EE;
        if (from == null) from = OfficeFrom.ALL;
        if (status == null) status = OfficeStatus.ANY;
        subject = slug(subject, "subject");
        chapter = slug(chapter, "chapter");
        if (yearFrom != null && (yearFrom < FIRST_YEAR || yearFrom > LAST_YEAR)) throw new BadRequestException("yearFrom is out of range");
        if (yearTo != null && (yearTo < FIRST_YEAR || yearTo > LAST_YEAR)) throw new BadRequestException("yearTo is out of range");
        if (yearFrom != null && yearTo != null && yearFrom > yearTo) throw new BadRequestException("yearFrom must not be after yearTo");
    }

    /** Only paper and kind, as before the extra filters. */
    public static OfficeFilter of(OfficePaper paper, OfficeKind kind, OfficeFrom from) {
        return new OfficeFilter(paper, kind, from, null, null, null, null, OfficeStatus.ANY);
    }

    /** The papers matter: a paper or a year range is chosen. Our own GS questions (no paper) then drop out. */
    boolean bySource() { return from != OfficeFrom.ALL || yearFrom != null || yearTo != null; }

    int fromYear() { return yearFrom == null ? FIRST_YEAR : yearFrom; }

    int toYear() { return yearTo == null ? LAST_YEAR : yearTo; }

    private static String slug(String s, String what) {
        if (s == null || s.isBlank() || s.equalsIgnoreCase("ALL")) return null;
        String t = s.trim();
        if (!t.matches("[a-z0-9-]{1,80}")) throw new BadRequestException("unknown " + what + " " + s);
        return t;
    }
}
