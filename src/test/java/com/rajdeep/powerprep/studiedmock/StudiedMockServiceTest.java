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
    void apgclPatternIsAHundredQuestions() {
        assertEquals(100, StudiedMockService.APGCL_2023.values().stream().mapToInt(Integer::intValue).sum());
        assertEquals(17, StudiedMockService.APGCL_2023.get("power-systems"));
    }

    @Test
    void titleNamesUpToFourChapters() {
        assertEquals("Studied-chapters mock (20 Q): A, B", StudiedMockService.titleOf(List.of("A", "B"), 20));
        assertEquals("Studied-chapters mock (50 Q): A, B, C, D and 2 more",
            StudiedMockService.titleOf(List.of("A", "B", "C", "D", "E", "F"), 50));
    }
}
