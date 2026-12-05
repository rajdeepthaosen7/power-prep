package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.common.error.BadRequestException;

/**
 * TEST: timed, answers and solutions only after submit. REVISION: the same, but with no timer.
 * PREPARE: one question at a time, solution right after each answer.
 */
public enum TestMode {
    TEST, PREPARE, REVISION;

    public static TestMode parseOrTest(String value) {
        if (value == null || value.isBlank()) return TEST;
        try {
            return valueOf(value.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new BadRequestException("mode must be TEST, PREPARE or REVISION");
        }
    }
}
