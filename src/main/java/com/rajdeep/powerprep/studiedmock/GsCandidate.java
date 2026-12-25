package com.rajdeep.powerprep.studiedmock;

import java.time.Instant;

/**
 * A General Studies question the full mock may add. {@code past}: asked in a real paper (else one of ours);
 * {@code inGsMock}: part of a fixed Paper II full mock, so kept for that mock as long as others are left;
 * {@code lastCorrect} / {@code lastAt}: the user's latest answer (null = not tried).
 */
record GsCandidate(int id, String chapter, boolean past, boolean inGsMock, int difficulty, Boolean lastCorrect, Instant lastAt) {
    boolean untried() { return lastCorrect == null; }

    boolean wrongLastTime() { return Boolean.FALSE.equals(lastCorrect); }
}
