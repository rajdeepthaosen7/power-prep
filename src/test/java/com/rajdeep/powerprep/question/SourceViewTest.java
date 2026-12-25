package com.rajdeep.powerprep.question;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import java.math.BigDecimal;
import org.junit.jupiter.api.Test;

class SourceViewTest {
    @Test
    void aRunningTestGetsThePaperWithoutMarksAndLink() {
        SourceView s = new SourceView("GATE-2012", "GATE", "GATE", 2012, "", "5", new BigDecimal("2"), true, "https://example.com/answer", null);
        assertEquals(new SourceView("GATE-2012", "GATE", "GATE", 2012, "", "5", null, true, null, null), s.paperOnly(false));
    }

    @Test
    void theOldNewsMarkShowsWhileAQuestionIsOpenOnlyOutsideAMock() {
        NewsView sudan = NewsView.orNull(2023, true);
        SourceView s = new SourceView("AEGCLGS-2023", "STATE", "AEGCLGS", 2023, "", "55", BigDecimal.ONE, true, null, sudan);
        assertNull(s.paperOnly(false).news());
        assertEquals(sudan, s.paperOnly(true).news());
        assertNull(NewsView.orNull(null, false));
    }
}
