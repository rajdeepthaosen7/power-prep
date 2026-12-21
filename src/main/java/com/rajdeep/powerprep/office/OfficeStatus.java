package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.error.BadRequestException;

/** The user's own record on a question: ANY, UNTRIED (never attempted), TRIED (attempted at least once) or WRONG (the latest answer was wrong). */
public enum OfficeStatus {
    ANY, UNTRIED, TRIED, WRONG;

    public static OfficeStatus parse(String value) {
        if (value == null || value.isBlank()) return ANY;
        try {
            return valueOf(value.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new BadRequestException("status must be ANY, UNTRIED, TRIED or WRONG");
        }
    }
}
