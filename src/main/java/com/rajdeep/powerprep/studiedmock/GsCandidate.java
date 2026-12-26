package com.rajdeep.powerprep.studiedmock;

import java.time.Instant;

/**
 * A past General Studies question a Paper II mock may ask. {@code apsc}: asked in an APSC paper (else only in GATE);
 * {@code kept}: part of the real APGCL 2023 paper, which the user has not sat yet; {@code topicAsked}: questions of its topic
 * in APGCL and AEGCL 2023 Paper II, the two papers of this shape; {@code lastCorrect} / {@code lastAt}: the user's latest
 * answer (null = not tried); {@code explained}: it has a full solution, not only a short one.
 */
record GsCandidate(int id, int topicId, String chapter, boolean apsc, boolean kept, int topicAsked, int difficulty,
                   Boolean lastCorrect, Instant lastAt, boolean explained) {
    boolean untried() { return lastCorrect == null; }

    boolean wrongLastTime() { return Boolean.FALSE.equals(lastCorrect); }
}
