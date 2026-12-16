package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.error.BadRequestException;

/** EE = Paper I (every electrical subject, maths left out as in the APSC syllabus); GS = Paper II (General Studies). */
public enum OfficePaper {
    EE, GS;

    public static OfficePaper parse(String value) {
        if (value == null || value.isBlank()) return EE;
        try {
            return valueOf(value.trim().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new BadRequestException("paper must be EE or GS");
        }
    }
}
