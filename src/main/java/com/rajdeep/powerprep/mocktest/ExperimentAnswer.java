package com.rajdeep.powerprep.mocktest;

/**
 * A question answered (or changed) after the switch "Experiment" of a mock was put on. {@code beforeCorrect}: was the answer
 * given before the switch right; null when the question was still blank then.
 */
public record ExperimentAnswer(int questionId, Part part, Boolean beforeCorrect) {
    /** CUT: some options were ruled out first; GUESS: nothing to go by. */
    public enum Part {
        CUT, GUESS;

        /** Null when there is none. An unknown value counts as CUT, the usual one: this must never stop a submit. */
        static Part parseOrNull(String s) {
            if (s == null || s.isBlank()) return null;
            return "GUESS".equalsIgnoreCase(s.trim()) ? GUESS : CUT;
        }
    }

    /** An answer from before was changed, not a blank filled. */
    boolean isChange() { return beforeCorrect != null; }
}
