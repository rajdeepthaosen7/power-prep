package com.rajdeep.powerprep.questionreport;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import com.rajdeep.powerprep.common.error.BadRequestException;
import org.junit.jupiter.api.Test;

class NewReportTest {
    @Test
    void theCommentIsOptional() {
        assertEquals("", NewReport.of(5, null, null, null).comment());
        assertEquals("", NewReport.of(5, "  \n", "Study", "/study").comment());
        assertEquals("omega is lost", NewReport.of(5, " omega is lost ", "Study", "/study").comment());
    }

    @Test
    void aReportNeedsAQuestionAndAShortComment() {
        assertThrows(BadRequestException.class, () -> NewReport.of(null, "x", "Study", "/study"));
        assertEquals(1000, NewReport.of(5, "x".repeat(1000), "", "").comment().length());
        assertThrows(BadRequestException.class, () -> NewReport.of(5, "x".repeat(1001), "", ""));
        assertEquals(200, NewReport.of(5, "", "y".repeat(500), "").place().length());
    }

    @Test
    void onlyAPathOfThisSiteIsKeptAsALink() {
        assertEquals("/tests/result/17", NewReport.of(5, "", "", "/tests/result/17").path());
        assertEquals("/study/signals/c/ch-1?topic=a%20b&q=7", NewReport.of(5, "", "", "/study/signals/c/ch-1?topic=a%20b&q=7").path());
        for (String bad : new String[] {"", null, "//evil.example/x", "/\\evil.example", "https://evil.example", "javascript:alert(1)", "/a b", "/" + "a".repeat(300)})
            assertNull(NewReport.of(5, "", "", bad).path(), String.valueOf(bad));
    }
}
