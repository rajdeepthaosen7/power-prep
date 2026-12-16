package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.error.BadRequestException;

/**
 * The three kinds of the Office tab, the same split the mock timer uses (content/analysis/README.md "Test timing"):
 * a GATE 2-mark question, or another numerical of difficulty 3, is HARD; any other numerical is an EASY_SUM; the rest
 * are ONE_LINERs. A question with no theory/numerical tag counts as numerical when it is NAT or nearly all its
 * options hold a number.
 */
public enum OfficeKind {
    ONE_LINER, EASY_SUM, HARD;

    /** null or "ANY" = every kind. */
    public static OfficeKind parseOrAny(String value) {
        if (value == null || value.isBlank() || value.equalsIgnoreCase("ANY")) return null;
        try {
            return valueOf(value.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new BadRequestException("kind must be ONE_LINER, EASY_SUM, HARD or ANY");
        }
    }
}
