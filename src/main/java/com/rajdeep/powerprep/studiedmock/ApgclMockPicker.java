package com.rajdeep.powerprep.studiedmock;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.Set;

/**
 * Sets one APGCL-pattern mock the way an APSC examiner would (owner, 25 Dec 2026: "think like an examiner ... don't fill
 * it because you need to fill it"). Only {@link MockCandidate#likely() likely} questions are used, in the subject, source
 * and level mix of {@link ApgclMix}. For each place the untried ones of the right level come first, then the ones wrong
 * last time. Among equals, topics that come back in the APSC papers, most of all in APGCL 2023, tend to come first: a
 * weighted draw, so every likely question still gets its turn over several mocks. A place with no likely question left
 * stays empty, so a mock can be shorter than planned.
 */
final class ApgclMockPicker {
    /**
     * Questions of the APGCL 2023 paper itself in one full mock, at most. APSC does reuse a few of its own questions
     * (6 of these 100 came again in four later papers), but a mock full of them would test memory only.
     */
    static final int MAX_FROM_APGCL_2023 = 5;
    /** Questions with a figure in one full mock, at most: APGCL 2023 had 6 in 100. */
    static final int MAX_WITH_FIGURE = 6;
    private static final double REUSED_BY_APSC = 2.0;
    private static final int EASY = 1, MEDIUM = 2, HARD = 3, LAST_USEFUL_RANK = 3, ANY_RANK = 6;

    private ApgclMockPicker() {}

    /** The question ids, subjects in the order of the paper; inside a subject the sources are shuffled. {@code half}: about 50. */
    static List<Integer> pick(List<MockCandidate> all, SameQuestions same, boolean half, Random random) {
        List<MockCandidate> pool = MockCandidate.onePerQuestion(all.stream().filter(MockCandidate::likely).toList(), same);
        Map<Integer, Double> draw = drawKeys(pool, random);
        Picked picked = new Picked(half ? 2 : 1, same);
        List<ApgclMix.Cell> cells = new ArrayList<>(half ? ApgclMix.half(random.nextBoolean()) : ApgclMix.CELLS);
        Collections.shuffle(cells, random);   // so the limits do not always bite in the same subjects
        Map<String, Integer> missing = new LinkedHashMap<>();
        for (ApgclMix.Cell cell : cells) {
            List<MockCandidate> here = pool.stream()
                .filter(c -> c.subject().equals(cell.subject()) && c.origin() == cell.origin()).toList();
            int left = fill(picked, here, draw, HARD, cell.hard(), LAST_USEFUL_RANK)
                + fill(picked, here, draw, MEDIUM, cell.medium(), LAST_USEFUL_RANK)
                + fill(picked, here, draw, EASY, cell.easy(), LAST_USEFUL_RANK);
            if (left > 0) missing.merge(cell.subject(), left, Integer::sum);
        }
        // a source with nothing likely left: the same subject's other sources, then the likely ones already answered right
        missing.forEach((subject, n) -> {
            List<MockCandidate> here = pool.stream().filter(c -> c.subject().equals(subject)).toList();
            fill(picked, here, draw, EASY, fill(picked, here, draw, EASY, n, LAST_USEFUL_RANK), ANY_RANK);
        });

        Map<String, List<Integer>> bySubject = new LinkedHashMap<>();
        ApgclMix.CELLS.forEach(c -> bySubject.putIfAbsent(c.subject(), new ArrayList<>()));
        picked.questions.forEach(c -> bySubject.get(c.subject()).add(c.id()));
        List<Integer> ids = new ArrayList<>();
        bySubject.values().forEach(list -> {
            Collections.shuffle(list, random);
            ids.addAll(list);
        });
        return ids;
    }

    /** Takes {@code n} questions for places of this level, none ranked below {@code lastRank}; returns how many places stayed empty. */
    private static int fill(Picked picked, List<MockCandidate> from, Map<Integer, Double> draw, int level, int n, int lastRank) {
        if (n == 0) return 0;
        List<MockCandidate> order = from.stream().filter(c -> rank(c, level) <= lastRank)
            .sorted(Comparator.<MockCandidate>comparingInt(c -> rank(c, level)).thenComparing(c -> draw.get(c.id())))
            .toList();
        int left = n;
        for (MockCandidate c : order) {
            if (left == 0) break;
            if (picked.add(c)) left--;
        }
        return left;
    }

    /** Lower = asked sooner for a place of this level. A hard question only takes an easy or medium place as the last resort. */
    static int rank(MockCandidate c, int level) {
        boolean right = c.difficulty() == level;
        if (right && c.untried()) return 0;
        if (right && c.wrongLastTime()) return 1;
        boolean tooHard = c.difficulty() == HARD && level != HARD;
        if (!tooHard && c.untried()) return 2;
        if (!tooHard && c.wrongLastTime()) return 3;
        if (right) return 4;
        return tooHard ? 6 : 5;
    }

    /**
     * Weighted random order (Efraimidis-Spirakis): the smaller key goes first, and a bigger weight makes small keys likelier.
     * A topic's weight is the number of APSC papers that asked it plus its questions in APGCL 2023, shared by its questions
     * of the same source and level.
     */
    private static Map<Integer, Double> drawKeys(List<MockCandidate> pool, Random random) {
        Map<String, Integer> size = new HashMap<>();
        pool.forEach(c -> size.merge(groupKey(c), 1, Integer::sum));
        Map<Integer, Double> keys = new HashMap<>();
        for (MockCandidate c : pool) {
            double weight = (double) (c.topicPapers() + c.topicApgcl()) / size.get(groupKey(c));
            boolean again = c.gateYear() == null && !c.apgcl2023() ? c.otherApsc() >= 2 : c.otherApsc() >= 1;
            if (again) weight *= REUSED_BY_APSC;
            keys.put(c.id(), -Math.log(1.0 - random.nextDouble()) / weight);
        }
        return keys;
    }

    private static String groupKey(MockCandidate c) { return c.topicId() + "/" + c.origin() + "/" + c.difficulty(); }

    /** The questions taken so far, with the limits an APSC paper keeps. */
    private static final class Picked {
        final List<MockCandidate> questions = new ArrayList<>();
        final Set<Integer> ids = new HashSet<>();
        final Map<Integer, Integer> perTopic = new HashMap<>();
        final int part;
        final SameQuestions same;
        int fromApgcl2023, withFigure;

        /** {@code part}: 1 for a full mock, 2 for a half one (half the limits, rounded up). */
        Picked(int part, SameQuestions same) { this.part = part; this.same = same; }

        private int limit(int full) { return (full + part - 1) / part; }

        boolean add(MockCandidate c) {
            if (ids.contains(c.id()) || ids.stream().anyMatch(id -> same.alike(id, c.id()))) return false;
            if (c.apgcl2023() && fromApgcl2023 >= limit(MAX_FROM_APGCL_2023)) return false;
            if (c.figure() && withFigure >= limit(MAX_WITH_FIGURE)) return false;
            // no more from one topic than an APSC paper has ever asked
            if (perTopic.getOrDefault(c.topicId(), 0) >= limit(Math.max(1, c.topicMost()))) return false;
            ids.add(c.id());
            perTopic.merge(c.topicId(), 1, Integer::sum);
            if (c.apgcl2023()) fromApgcl2023++;
            if (c.figure()) withFigure++;
            return questions.add(c);
        }
    }
}
