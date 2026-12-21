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
        assertEquals(OfficeFrom.APGCL, OfficeFrom.parse("apgcl"));
        assertEquals(OfficeStatus.ANY, OfficeStatus.parse(null));
        assertEquals(OfficeStatus.WRONG, OfficeStatus.parse("wrong"));
        assertThrows(BadRequestException.class, () -> OfficeStatus.parse("maybe"));
    }

    @Test
    void filterChecksSlugsAndYears() {
        OfficeFilter f = new OfficeFilter(null, null, null, "all", " power-systems ", 1992, 2006, null);
        assertEquals(OfficePaper.EE, f.paper());
        assertNull(f.subject());
        assertEquals("power-systems", f.chapter());
        assertEquals(true, f.bySource());
        assertEquals(false, OfficeFilter.of(OfficePaper.GS, null, OfficeFrom.ALL).bySource());
        assertEquals(true, OfficeFilter.of(OfficePaper.EE, null, OfficeFrom.GATE).bySource());
        assertThrows(BadRequestException.class, () -> new OfficeFilter(null, null, null, "x'; drop", null, null, null, null));
        assertThrows(BadRequestException.class, () -> new OfficeFilter(null, null, null, null, null, 2006, 1992, null));
    }
}
