package com.rajdeep.powerprep.studiedmock;

import java.time.Duration;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Comparator;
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
 * {@code fourOptions}: a single-answer MCQ with 4 options; {@code oneMark}: an APSC paper asked it, or GATE gave it 1 mark;
 * {@code lastCorrect}: how it went the last time the user saw it (null = never seen). Only a right answer that was no guess
 * is true: a wrong one, a guess and one left blank in a mock that was handed in are false. {@code lastAt}: when that was;
 * {@code explained}: it has a full solution (the idea, the steps, why not the others), not only a short one.
 */
record MockCandidate(int id, String subject, int topicId, Integer gateYear, boolean apgcl2023, int otherApsc,
                     int topicPapers, int topicApgcl, int topicMost, int difficulty, int stemLength, boolean figure,
                     boolean fourOptions, boolean oneMark, Boolean lastCorrect, Instant lastAt, boolean explained) {
    /** An earlier question comes back after at least this long. */
    static final Duration REST = Duration.ofDays(1);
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
     * APSC papers and the latest try of all its copies.
     */
    static List<MockCandidate> onePerQuestion(List<MockCandidate> pool, SameQuestions same) {
        Map<Integer, MockCandidate> byId = pool.stream().collect(Collectors.toMap(MockCandidate::id, c -> c, (a, b) -> a, LinkedHashMap::new));
        List<MockCandidate> out = new ArrayList<>();
        for (MockCandidate c : pool) {
            List<MockCandidate> copies = same.copiesOf(c.id()).stream().map(byId::get).filter(Objects::nonNull).toList();
            if (copies.size() < 2) { out.add(c); continue; }
            if (copies.get(0) != c) continue;
            MockCandidate last = copies.stream().filter(x -> x.lastAt != null).max(Comparator.comparing(MockCandidate::lastAt)).orElse(c);
            out.add(new MockCandidate(c.id, c.subject, c.topicId,
                copies.stream().map(MockCandidate::gateYear).filter(Objects::nonNull).min(Integer::compare).orElse(null),
                copies.stream().anyMatch(MockCandidate::apgcl2023), copies.stream().mapToInt(MockCandidate::otherApsc).sum(),
                c.topicPapers, c.topicApgcl, c.topicMost, c.difficulty, c.stemLength, c.figure, c.fourOptions,
                copies.stream().anyMatch(MockCandidate::oneMark), last.lastCorrect, last.lastAt, c.explained));
        }
        return out;
    }

    /**
     * One candidate for each linked set ({@link SameQuestions#partsOf}), under the number of its first part and with that part's
     * place in the paper; the other parts are left out here and come with it. It is likely only when every part is, new when no
     * part was seen, weak when one went wrong. A set with a part that is not in the pool is left out.
     */
    static List<MockCandidate> onePerSet(List<MockCandidate> pool, SameQuestions same) {
        Map<Integer, MockCandidate> byId = pool.stream().collect(Collectors.toMap(MockCandidate::id, c -> c, (a, b) -> a));
        List<MockCandidate> out = new ArrayList<>();
        for (MockCandidate c : pool) {
            List<Integer> ids = same.partsOf(c.id());
            if (ids.size() == 1) { out.add(c); continue; }
            if (ids.isEmpty() || ids.get(0) != c.id()) continue;
            List<MockCandidate> parts = ids.stream().map(byId::get).toList();
            if (parts.contains(null)) continue;
            List<Boolean> went = parts.stream().map(MockCandidate::lastCorrect).toList();
            Boolean last = went.contains(false) ? Boolean.FALSE : went.contains(true) ? Boolean.TRUE : null;
            out.add(new MockCandidate(c.id, c.subject, c.topicId, c.gateYear, parts.stream().anyMatch(MockCandidate::apgcl2023),
                parts.stream().mapToInt(MockCandidate::otherApsc).max().orElse(0), parts.stream().mapToInt(MockCandidate::topicPapers).min().orElse(0),
                c.topicApgcl, c.topicMost, c.difficulty, parts.stream().mapToInt(MockCandidate::stemLength).max().orElse(0),
                parts.stream().anyMatch(MockCandidate::figure), parts.stream().allMatch(MockCandidate::fourOptions),
                parts.stream().anyMatch(MockCandidate::oneMark), last,
                parts.stream().map(MockCandidate::lastAt).filter(Objects::nonNull).max(Comparator.naturalOrder()).orElse(null),
                parts.stream().allMatch(MockCandidate::explained)));
        }
        return out;
    }

    boolean unseen() { return lastCorrect == null; }

    /** Wrong, guessed or left blank the last time, and long enough ago. */
    boolean weak(Instant now) { return Boolean.FALSE.equals(lastCorrect) && rested(now); }

    /** Right the last time, and long enough ago. */
    boolean known(Instant now) { return Boolean.TRUE.equals(lastCorrect) && rested(now); }

    private boolean rested(Instant now) { return lastAt == null || !lastAt.isAfter(now.minus(REST)); }
}
