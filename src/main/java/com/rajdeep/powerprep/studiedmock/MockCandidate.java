package com.rajdeep.powerprep.studiedmock;

/**
 * A past question the APGCL-pattern mock may ask. {@code gateYear}: its first GATE year (null = only state papers);
 * {@code apgcl2023}: asked in the APGCL 2023 paper itself; {@code otherApsc}: how many other APSC electrical papers asked it;
 * {@code topicPapers} / {@code topicApgcl}: how many APSC electrical papers asked its topic, and how many questions APGCL 2023
 * had on it; {@code topicMost}: the most questions one APSC paper had on it; {@code stemLength}: characters of the question;
 * {@code fourOptions}: a single-answer MCQ with 4 options; {@code lastCorrect}: the user's latest answer (null = not tried).
 */
record MockCandidate(int id, String subject, int topicId, Integer gateYear, boolean apgcl2023, int otherApsc,
                     int topicPapers, int topicApgcl, int topicMost, int difficulty, int stemLength, boolean figure,
                     boolean fourOptions, Boolean lastCorrect) {
    static final int OLD_GATE_LAST = 2006;
    /** 97 of the 99 electrical questions of APGCL 2023 are this short; half of the newer GATE questions are longer. */
    static final int LONGEST_STEM = 300;

    ApgclMix.Origin origin() {
        if (gateYear == null) return ApgclMix.Origin.APSC;
        return gateYear <= OLD_GATE_LAST ? ApgclMix.Origin.OLD_GATE : ApgclMix.Origin.NEW_GATE;
    }

    /**
     * Would an APSC examiner take it? Only a question that looks like the past APSC papers: its topic was asked in one of
     * them, it has one right answer out of four, and it is short. A question an APSC paper used passes as it is.
     */
    boolean likely() {
        if (apgcl2023 || otherApsc > 0) return true;
        return topicPapers > 0 && fourOptions && stemLength <= LONGEST_STEM;
    }

    boolean untried() { return lastCorrect == null; }

    boolean wrongLastTime() { return Boolean.FALSE.equals(lastCorrect); }
}
