package com.rajdeep.powerprep.studiedmock;

import java.time.Instant;

/**
 * A General Studies question a Paper II mock may ask. {@code past}: asked in a real paper (else one of ours);
 * {@code inGsMock}: part of a fixed Paper II full mock, so kept for that mock as long as others are left;
 * {@code topicAsked}: questions of its topic in APGCL and AEGCL 2023 Paper II, the two papers of this shape;
 * {@code news}: current affairs of 2026; {@code lastCorrect} / {@code lastAt}: the user's latest answer (null = not tried).
 */
record GsCandidate(int id, int topicId, String chapter, boolean past, boolean inGsMock, int topicAsked, boolean news, int difficulty,
                   Boolean lastCorrect, Instant lastAt) {
    boolean untried() { return lastCorrect == null; }

    boolean wrongLastTime() { return Boolean.FALSE.equals(lastCorrect); }
}
