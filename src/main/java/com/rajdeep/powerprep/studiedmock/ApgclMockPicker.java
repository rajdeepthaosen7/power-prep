package com.rajdeep.powerprep.studiedmock;

import java.time.Instant;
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
 * and level mix of {@link ApgclMix}.
 *
 * <p>Of 100 questions 80 are new, 10 come back because they were wrong, guessed or left blank, and 10 were right before, the
 * oldest first, to see if they are still known (owner, 25 Dec 2026: "unseen question in mock make sense but i think it should
 * also have atemplted questions", then yes to 80, 10 and 10). They come back after a day at the earliest, and take places of
 * their own subject and source. Too few of them: new ones fill the places. Among the new ones, those an APSC paper used or
 * GATE gave 1 mark come first. Among equals, topics that come back in the APSC papers, most of all in APGCL 2023, tend to come first: a
 * weighted draw, so every likely question still gets its turn over several mocks. A place with no likely question left
 * stays empty, so a mock can be shorter than planned.
 *
 * <p>Among equals, a question with a full solution always comes before one with only a short one (owner, 27 Dec 2026: every
 * question of a mock must be explained); the others are used only when a place cannot be filled otherwise.
 *
 * <p>Linked questions (one statement or figure, two or three questions; owner, 28 Dec 2026) come as a whole set, side by side, or not
 * at all. A set takes as many places as it has parts; so the mock keeps its size.
 */
final class ApgclMockPicker {
    /**
     * Questions of the APGCL 2023 paper itself in one full mock, at most. APSC does reuse a few of its own questions
     * (6 of these 100 came again in four later papers), but a mock full of them would test memory only.
     */
    static final int MAX_FROM_APGCL_2023 = 5;
    /** Questions with a figure in one full mock, at most: APGCL 2023 had 6 in 100. */
    static final int MAX_WITH_FIGURE = 6;
    /** Of a full mock: questions that went wrong before, and questions that were right before. */
    static final int WEAK = 10, KNOWN = 10;
    /** At most this share of a subject's places goes to earlier questions, as long as other subjects have some. */
    private static final double MOST_OF_A_SUBJECT = 0.35;
    private static final double REUSED_BY_APSC = 2.0;
    private static final int EASY = 1, MEDIUM = 2, HARD = 3, NEW = 3, ANY_RANK = 9;

    private ApgclMockPicker() {}

    /** The question ids, subjects in the order of the paper; inside a subject the sources are shuffled. {@code half}: about 50. */
    static List<Integer> pick(List<MockCandidate> all, SameQuestions same, boolean half, Instant now, Random random) {
        List<MockCandidate> pool = MockCandidate.onePerSet(MockCandidate.onePerQuestion(all, same), same).stream().filter(MockCandidate::likely).toList();
        Map<Integer, Double> draw = drawKeys(pool, random);
        Picked picked = new Picked(half ? 2 : 1, same);
        List<ApgclMix.Cell> cells = new ArrayList<>(half ? ApgclMix.half(random.nextBoolean()) : ApgclMix.CELLS);
        Collections.shuffle(cells, random);   // so the limits do not always bite in the same subjects
        Places places = new Places(cells);
        int part = half ? 2 : 1;
        Comparator<MockCandidate> byDraw = Comparator.comparing(c -> draw.get(c.id()));
        Comparator<MockCandidate> explainedFirst = Comparator.comparing(c -> !c.explained());
        Comparator<MockCandidate> oldestFirst = Comparator.comparing(MockCandidate::lastAt, Comparator.nullsFirst(Comparator.naturalOrder()));
        again(picked, places, pool.stream().filter(c -> c.weak(now)).sorted(explainedFirst.thenComparing(byDraw)).toList(), WEAK / part);
        again(picked, places, pool.stream().filter(c -> c.known(now)).sorted(explainedFirst.thenComparing(oldestFirst).thenComparing(byDraw)).toList(), KNOWN / part);

        Map<String, Integer> missing = new LinkedHashMap<>();
        for (ApgclMix.Cell cell : cells) {
            List<MockCandidate> here = pool.stream()
                .filter(c -> c.subject().equals(cell.subject()) && c.origin() == cell.origin()).toList();
            int left = 0;
            for (int level = HARD; level >= EASY; level--) left += fill(picked, here, draw, level, places.free(cell, level), NEW);
            if (left > 0) missing.merge(cell.subject(), left, Integer::sum);
        }
        // a source with nothing new left: the same subject's other sources, then its earlier questions, the weak ones first
        missing.forEach((subject, n) -> {
            List<MockCandidate> here = pool.stream().filter(c -> c.subject().equals(subject)).toList();
            fill(picked, here, draw, EASY, fill(picked, here, draw, EASY, n, NEW), ANY_RANK);
        });

        Map<String, List<Integer>> bySubject = new LinkedHashMap<>();
        ApgclMix.CELLS.forEach(c -> bySubject.putIfAbsent(c.subject(), new ArrayList<>()));
        picked.questions.forEach(c -> bySubject.get(c.subject()).add(c.id()));
        List<Integer> ids = new ArrayList<>();
        bySubject.values().forEach(list -> {
            Collections.shuffle(list, random);
            list.forEach(id -> ids.addAll(same.partsOf(id)));
        });
        return ids;
    }

    /** Takes {@code n} questions for places of this level, none ranked below {@code lastRank}; returns how many places stayed empty. */
    private static int fill(Picked picked, List<MockCandidate> from, Map<Integer, Double> draw, int level, int n, int lastRank) {
        if (n == 0) return 0;
        List<MockCandidate> order = from.stream().filter(c -> rank(c, level) <= lastRank)
            .sorted(Comparator.<MockCandidate>comparingInt(c -> rank(c, level)).thenComparing(c -> !c.explained()).thenComparing(c -> draw.get(c.id())))
            .toList();
        int left = n;
        for (MockCandidate c : order) {
            if (left == 0) break;
            int size = picked.size(c);
            if (size <= left && picked.add(c)) left -= size;
        }
        return left;
    }

    /** Gives up to {@code n} places to questions seen before, in this order, but not too many of one subject at first. */
    private static void again(Picked picked, Places places, List<MockCandidate> order, int n) {
        int left = n;
        for (boolean spread : new boolean[] {true, false})
            for (MockCandidate c : order) {
                if (left == 0) return;
                int size = picked.size(c);
                if (size <= left && places.has(c, size) && (!spread || places.roomForAgain(c.subject())) && picked.add(c)) {
                    places.take(c, size);
                    left -= size;
                }
            }
    }

    /** Lower = asked sooner for a place of this level. A hard question only takes an easy or medium place as the last resort. */
    static int rank(MockCandidate c, int level) {
        boolean right = c.difficulty() == level;
        boolean tooHard = c.difficulty() == HARD && level != HARD;
        if (c.unseen() && !tooHard) return (right ? 0 : 2) + (c.oneMark() ? 0 : 1);
        if (tooHard) return c.unseen() ? 8 : 9;
        return (Boolean.FALSE.equals(c.lastCorrect()) ? 4 : 6) + (right ? 0 : 1);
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

    /** The places of the paper still free, by subject, source and level. */
    private static final class Places {
        private final Map<String, Integer> free = new HashMap<>(), again = new HashMap<>(), of = new HashMap<>();

        Places(List<ApgclMix.Cell> cells) {
            for (ApgclMix.Cell c : cells) {
                free.put(key(c.subject(), c.origin(), EASY), c.easy());
                free.put(key(c.subject(), c.origin(), MEDIUM), c.medium());
                free.put(key(c.subject(), c.origin(), HARD), c.hard());
                of.merge(c.subject(), c.total(), Integer::sum);
            }
        }

        private static String key(String subject, ApgclMix.Origin origin, int level) { return subject + "/" + origin + "/" + level; }

        int free(ApgclMix.Cell c, int level) { return free.get(key(c.subject(), c.origin(), level)); }

        boolean has(MockCandidate c, int n) { return free.getOrDefault(key(c.subject(), c.origin(), c.difficulty()), 0) >= n; }

        boolean roomForAgain(String subject) { return again.getOrDefault(subject, 0) < Math.ceil(of.get(subject) * MOST_OF_A_SUBJECT); }

        void take(MockCandidate c, int n) {
            free.merge(key(c.subject(), c.origin(), c.difficulty()), -n, Integer::sum);
            again.merge(c.subject(), n, Integer::sum);
        }
    }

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

        /** Questions it brings: the parts of a linked set, else 1. */
        int size(MockCandidate c) { return same.partsOf(c.id()).size(); }

        private int limit(int full) { return (full + part - 1) / part; }

        boolean add(MockCandidate c) {
            List<Integer> parts = same.partsOf(c.id());
            if (ids.contains(c.id()) || parts.stream().anyMatch(part -> ids.stream().anyMatch(id -> same.alike(id, part)))) return false;
            if (c.apgcl2023() && fromApgcl2023 >= limit(MAX_FROM_APGCL_2023)) return false;
            if (c.figure() && withFigure + parts.size() > limit(MAX_WITH_FIGURE)) return false;
            // no more from one topic than an APSC paper has ever asked (a linked set counts once)
            if (perTopic.getOrDefault(c.topicId(), 0) >= limit(Math.max(1, c.topicMost()))) return false;
            ids.addAll(parts);
            perTopic.merge(c.topicId(), 1, Integer::sum);
            if (c.apgcl2023()) fromApgcl2023++;
            if (c.figure()) withFigure += parts.size();
            return questions.add(c);
        }
    }
}
