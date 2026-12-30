package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.common.error.BadRequestException;
import java.util.List;
import org.junit.jupiter.api.Test;

class StudiedMockServiceTest {

    @Test
    void requestDefaultsAndLimits() {
        StudiedMockRequest r = new StudiedMockRequest(null, null, null, null, null);
        assertEquals(50, r.lengthOrDefault());
        assertFalse(r.pyqOnly());
        assertTrue(r.chapters().isEmpty());
        assertTrue(new StudiedMockRequest(25, List.of(3), "pyq", null, null).pyqOnly());
        assertThrows(BadRequestException.class, () -> new StudiedMockRequest(4, null, null, null, null).lengthOrDefault());
        assertThrows(BadRequestException.class, () -> new StudiedMockRequest(151, null, null, null, null).lengthOrDefault());
        assertThrows(BadRequestException.class, () -> new StudiedMockRequest(20, null, "ESE", null, null).pyqOnly());
    }

    @Test
    void titleNamesUpToFourChapters() {
        assertEquals("Studied-chapters mock (20 Q): A, B", StudiedMockService.titleOf(List.of("A", "B"), 20));
        assertEquals("Studied-chapters mock (50 Q): A, B, C, D and 2 more",
            StudiedMockService.titleOf(List.of("A", "B", "C", "D", "E", "F"), 50));
    }

    @Test
    void aDayOfTheEasyMistakesEndsAtFourInIndia() {
        assertEquals(java.time.LocalDate.of(2026, 12, 31), StudiedMockService.planDay(java.time.Instant.parse("2026-12-31T22:29:00Z")));   // 3:59 AM
        assertEquals(java.time.LocalDate.of(2027, 1, 1), StudiedMockService.planDay(java.time.Instant.parse("2026-12-31T22:30:00Z")));
    }
}
