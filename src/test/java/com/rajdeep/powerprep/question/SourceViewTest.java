package com.rajdeep.powerprep.question;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.math.BigDecimal;
import org.junit.jupiter.api.Test;

class SourceViewTest {
    @Test
    void aRunningTestGetsThePaperWithoutMarksAndLink() {
        SourceView s = new SourceView("GATE-2012", "GATE", "GATE", 2012, "", "5", new BigDecimal("2"), true, "https://example.com/answer");
        assertEquals(new SourceView("GATE-2012", "GATE", "GATE", 2012, "", "5", null, true, null), s.paperOnly());
    }
}
