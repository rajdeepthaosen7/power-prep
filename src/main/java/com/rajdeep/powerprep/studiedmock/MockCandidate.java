package com.rajdeep.powerprep.studiedmock;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.stream.Collectors;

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

    /**
     * One candidate for each question, however many numbers it has in the bank: the APSC copy, with the first GATE year, the
     * APSC papers and the latest answer of all its copies.
     */
    static List<MockCandidate> onePerQuestion(List<MockCandidate> pool, SameQuestions same) {
        Map<Integer, MockCandidate> byId = pool.stream().collect(Collectors.toMap(MockCandidate::id, c -> c, (a, b) -> a, LinkedHashMap::new));
        List<MockCandidate> out = new ArrayList<>();
        for (MockCandidate c : pool) {
            List<MockCandidate> copies = same.copiesOf(c.id()).stream().map(byId::get).filter(Objects::nonNull).toList();
            if (copies.size() < 2) { out.add(c); continue; }
            if (copies.get(0) != c) continue;
            SameQuestions.Text last = same.latest(c.id());
            out.add(new MockCandidate(c.id, c.subject, c.topicId,
                copies.stream().map(MockCandidate::gateYear).filter(Objects::nonNull).min(Integer::compare).orElse(null),
                copies.stream().anyMatch(MockCandidate::apgcl2023), copies.stream().mapToInt(MockCandidate::otherApsc).sum(),
                c.topicPapers, c.topicApgcl, c.topicMost, c.difficulty, c.stemLength, c.figure, c.fourOptions, last == null ? null : last.lastCorrect()));
        }
        return out;
    }

    boolean untried() { return lastCorrect == null; }

    boolean wrongLastTime() { return Boolean.FALSE.equals(lastCorrect); }
}
