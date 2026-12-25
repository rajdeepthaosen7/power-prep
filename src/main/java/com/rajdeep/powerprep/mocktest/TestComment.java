package com.rajdeep.powerprep.mocktest;

/**
 * What the user wrote on a mock question about their own thinking ("A and D are out, not sure between B and C").
 * It comes in with the submitted test, so it is put right here instead of refused: a comment must never stop a submit.
 */
final class TestComment {
    static final int MAX = 1000;

    private TestComment() {}

    /** Trimmed and cut to {@link #MAX}; null when there is nothing in it. */
    static String cleanOrNull(String s) {
        if (s == null) return null;
        String c = s.replace("\u0000", "").strip();
        if (c.length() > MAX) c = c.substring(0, Character.isHighSurrogate(c.charAt(MAX - 1)) ? MAX - 1 : MAX).strip();
        return c.isEmpty() ? null : c;
    }
}
