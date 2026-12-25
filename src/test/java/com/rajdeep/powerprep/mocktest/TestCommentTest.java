package com.rajdeep.powerprep.mocktest;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import org.junit.jupiter.api.Test;

class TestCommentTest {
    @Test
    void anEmptyCommentIsNone() {
        assertNull(TestComment.cleanOrNull(null));
        assertNull(TestComment.cleanOrNull(" \n "));
        assertNull(TestComment.cleanOrNull("\u0000"));
        assertEquals("A and D are out", TestComment.cleanOrNull(" A and D are out\n"));
    }

    @Test
    void aLongCommentIsCutInsteadOfStoppingTheSubmit() {
        assertEquals(1000, TestComment.cleanOrNull("x".repeat(5000)).length());
        assertEquals("x".repeat(999), TestComment.cleanOrNull("x".repeat(999) + "\uD83D\uDE00" + "y"));
    }
}
