package com.rajdeep.powerprep.board;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import java.time.LocalDate;
import java.util.List;
import org.junit.jupiter.api.Test;

class BoardRulesTest {
    private static final LocalDate TODAY = LocalDate.of(2026, 12, 14); // a Monday
    private static final LocalDate APGCL = LocalDate.of(2027, 1, 3);
    private static final LocalDate GATE = LocalDate.of(2027, 2, 7);

    @Test
    void iterationsStartOnMonday() {
        assertEquals(TODAY, BoardRules.weekOf(TODAY));
        assertEquals(TODAY, BoardRules.weekOf(LocalDate.of(2026, 12, 20))); // Sunday
        assertEquals(LocalDate.of(2026, 12, 21), BoardRules.weekOf(LocalDate.of(2026, 12, 21)));
    }

    @Test
    void weightGrowsWithApscQuestions() {
        assertEquals(1, BoardRules.weightFor(0));
        assertEquals(2, BoardRules.weightFor(1));
        assertEquals(2, BoardRules.weightFor(2));
        assertEquals(3, BoardRules.weightFor(5));
        assertEquals(4, BoardRules.weightFor(9));
        assertEquals(5, BoardRules.weightFor(10));
        assertEquals(5, BoardRules.weightFor(40));
    }

    @Test
    void nextExamWithinThreeWeeksIsHigh() {
        assertEquals("HIGH", BoardRules.startPriority(APGCL, APGCL, TODAY, false)); // 20 days away
        assertEquals("URGENT", BoardRules.startPriority(APGCL, APGCL, TODAY, true));
    }

    @Test
    void laterExamsAndNoExamAreMedium() {
        assertEquals("MEDIUM", BoardRules.startPriority(GATE, APGCL, TODAY, false)); // not the next exam
        assertEquals("MEDIUM", BoardRules.startPriority(null, APGCL, TODAY, false));
        assertEquals("HIGH", BoardRules.startPriority(null, APGCL, TODAY, true)); // Weak raises one step
        assertEquals("MEDIUM", BoardRules.startPriority(APGCL, APGCL, LocalDate.of(2026, 12, 1), false)); // 33 days away
    }

    @Test
    void raiseStopsAtUrgent() {
        assertEquals("HIGH", BoardRules.raise("MEDIUM"));
        assertEquals("URGENT", BoardRules.raise("URGENT"));
    }

    @Test
    void subjectsGetTheirPaperAndExam() {
        assertEquals("Paper II", BoardRules.paperLabel("general-studies"));
        assertEquals("Maths", BoardRules.paperLabel("engineering-maths"));
        assertEquals("Paper I", BoardRules.paperLabel("power-systems"));
        assertEquals(List.of("GATE"), BoardRules.milestonesFor("engineering-maths"));
        assertEquals(List.of("APGCL"), BoardRules.milestonesFor("general-studies"));
        assertEquals(List.of("APGCL", "BHEL", "GATE"), BoardRules.milestonesFor("power-systems"));
    }

    @Test
    void scopedLabelsHaveAScope() {
        assertEquals("topic", BoardRules.scopeOf("Topic::Machines"));
        assertEquals("a::b", BoardRules.scopeOf("a::b::c"));
        assertNull(BoardRules.scopeOf("Weak"));
        assertNull(BoardRules.scopeOf("::x"));
    }
}
