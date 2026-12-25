package com.rajdeep.powerprep.studiedmock;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashSet;
import java.util.List;
import java.util.Random;
import java.util.Set;

/**
 * The General Studies questions at the end of a Paper I mock: 20 in a full one, 10 in a half one (owner, 25 Dec 2026).
 * His priorities: the past emotional intelligence questions come back until they are known by heart; easy reasoning; GK and
 * English; no numerical aptitude, because it takes time (the Paper II mocks have it).
 */
final class GsMix {
    /** Which questions of a chapter: PAST_AGAIN = past ones he has seen, to learn them by heart; EASY = past, easy ones; PAST; OURS = our own. */
    enum Take { PAST_AGAIN, EASY, PAST, OURS }

    /** {@code full} / {@code half}: questions in a full and in a half mock. */
    record Part(String chapter, Take take, int full, int half) {}

    static final List<Part> PARTS = List.of(
        new Part("emotional-intelligence", Take.PAST_AGAIN, 4, 2), new Part("emotional-intelligence", Take.OURS, 1, 1),
        new Part("reasoning", Take.EASY, 5, 3),
        new Part("english-grammar", Take.PAST, 3, 1), new Part("english-vocabulary", Take.PAST, 2, 1),
        new Part("assam-gk", Take.PAST, 2, 1), new Part("static-gk", Take.PAST, 2, 1),
        new Part("current-affairs-2026", Take.OURS, 1, 0));   // the past papers' current affairs are out of date

    private static final int EASY = 1, HARD = 3;

    private GsMix() {}

    static List<Integer> pick(List<GsCandidate> pool, boolean half, Random random) {
        List<GsCandidate> shuffled = new ArrayList<>(pool);
        Collections.shuffle(shuffled, random);
        List<Integer> ids = new ArrayList<>();
        Set<Integer> taken = new HashSet<>();
        for (Part part : PARTS) {
            shuffled.stream().filter(c -> c.chapter().equals(part.chapter()) && fits(c, part.take()) && !taken.contains(c.id()))
                .sorted(order(part.take())).limit(half ? part.half() : part.full())
                .forEach(c -> { ids.add(c.id()); taken.add(c.id()); });
        }
        return ids;
    }

    private static boolean fits(GsCandidate c, Take take) {
        return switch (take) {
            case PAST_AGAIN, PAST -> c.past() && c.difficulty() < HARD;
            case EASY -> c.past() && c.difficulty() == EASY;
            case OURS -> !c.past() && c.difficulty() < HARD;
        };
    }

    /**
     * PAST_AGAIN: never tried, then wrong last time, then the ones answered longest ago, so they all come round.
     * The rest: untried and not kept for a Paper II mock, then wrong last time, then the other untried ones, then the oldest answers.
     */
    private static Comparator<GsCandidate> order(Take take) {
        Comparator<GsCandidate> rank = Comparator.comparingInt(c -> take == Take.PAST_AGAIN
            ? (c.untried() ? 0 : c.wrongLastTime() ? 1 : 2)
            : c.untried() && !c.inGsMock() ? 0 : c.wrongLastTime() ? 1 : c.untried() ? 2 : 3);
        return rank.thenComparing(GsCandidate::lastAt, Comparator.nullsFirst(Comparator.naturalOrder()));
    }
}
