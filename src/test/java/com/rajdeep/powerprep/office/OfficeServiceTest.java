package com.rajdeep.powerprep.office;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import com.rajdeep.powerprep.common.error.BadRequestException;
import org.junit.jupiter.api.Test;

class OfficeServiceTest {

    @Test
    void parsesChoicesWithSafeDefaults() {
        assertNull(OfficeKind.parseOrAny(null));
        assertNull(OfficeKind.parseOrAny("any"));
        assertEquals(OfficeKind.EASY_SUM, OfficeKind.parseOrAny("easy_sum"));
        assertEquals(OfficePaper.EE, OfficePaper.parse(null));
        assertEquals(OfficePaper.GS, OfficePaper.parse("gs"));
        assertEquals(OfficeFrom.ALL, OfficeFrom.parse(""));
        assertEquals(OfficeFrom.APSC, OfficeFrom.parse("apsc"));
        assertThrows(BadRequestException.class, () -> OfficeKind.parseOrAny("tough"));
        assertThrows(BadRequestException.class, () -> OfficePaper.parse("III"));
        assertThrows(BadRequestException.class, () -> OfficeFrom.parse("ESE"));
    }
}
