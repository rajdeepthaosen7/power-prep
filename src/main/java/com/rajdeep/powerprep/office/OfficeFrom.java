package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.error.BadRequestException;

/** Which past papers: ALL, APSC (state exams: APSC AM, JE, AE and the like) or GATE. */
public enum OfficeFrom {
    ALL, APSC, GATE;

    public static OfficeFrom parse(String value) {
        if (value == null || value.isBlank()) return ALL;
        try {
            return valueOf(value.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new BadRequestException("from must be ALL, APSC or GATE");
        }
    }
}
