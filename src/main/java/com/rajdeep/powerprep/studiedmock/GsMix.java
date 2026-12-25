package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.studiedmock.StudiedMockRepository.Section;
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
 * Sets one Paper II mock (General Studies) in the shape of APGCL 2023: 25 questions each of English, aptitude with
 * reasoning, emotional intelligence and GK, and about half of that in the half mock. Since 25 Dec 2026 it is a mock of its
 * own, taken at 9 PM (owner: "we can decouple ... the electrical part and GS"), and no longer the end of a Paper I mock.
 * Inside a part the owner's priorities hold: the past emotional intelligence questions come back until they are known by
 * heart; reasoning is easy; numerical aptitude is only what the paper asks (6 of 100 in APGCL 2023). Nothing hard is asked,
 * because no question of the 2023 papers was. Topics APSC asked in APGCL and AEGCL 2023 come first, by how often.
 */
final class GsMix {
    /** Which questions of a chapter: PAST_AGAIN = past ones he has seen, to learn them by heart; PAST; OURS = our own; NEWS = current affairs of 2026. */
    enum Take { PAST_AGAIN, PAST, OURS, NEWS }

    /** {@code full} / {@code half}: questions in a full and in a half mock. */
    record Part(String section, String chapter, Take take, int full, int half) {}

    static final String ENGLISH = "English", APTITUDE = "Aptitude and reasoning", EI = "Emotional intelligence", GK = "GK";

    /** In the order of the APGCL paper; the section names are those of the fixed Paper II mocks. */
    static final List<Part> PARTS = List.of(
        new Part(ENGLISH, "english-grammar", Take.PAST, 10, 5), new Part(ENGLISH, "english-grammar", Take.OURS, 6, 3),
        new Part(ENGLISH, "english-vocabulary", Take.PAST, 6, 3), new Part(ENGLISH, "english-vocabulary", Take.OURS, 3, 2),
        new Part(APTITUDE, "reasoning", Take.PAST, 10, 5), new Part(APTITUDE, "reasoning", Take.OURS, 9, 4),
        new Part(APTITUDE, "aptitude-arithmetic", Take.PAST, 3, 2), new Part(APTITUDE, "aptitude-arithmetic", Take.OURS, 3, 1),
        new Part(EI, "emotional-intelligence", Take.PAST_AGAIN, 14, 7), new Part(EI, "emotional-intelligence", Take.OURS, 11, 6),
        new Part(GK, "static-gk", Take.PAST, 6, 3), new Part(GK, "static-gk", Take.OURS, 6, 3),
        new Part(GK, "assam-gk", Take.PAST, 3, 2), new Part(GK, "assam-gk", Take.OURS, 3, 1), new Part(GK, "assam-gk", Take.NEWS, 2, 1),
        new Part(GK, "current-affairs-2026", Take.NEWS, 5, 2));   // the past papers' current affairs are out of date

    private static final int HARD = 3;

    private GsMix() {}

    /** The four sections; a place with no fitting question left stays empty. */
    static List<Section> pick(List<GsCandidate> pool, boolean half, Random random) {
        Map<Integer, Double> draw = drawKeys(pool, random);
        Map<String, List<Integer>> sections = new LinkedHashMap<>();
        Set<Integer> taken = new HashSet<>();
        for (Part part : PARTS) {
            List<Integer> ids = sections.computeIfAbsent(part.section(), k -> new ArrayList<>());
            pool.stream().filter(c -> c.chapter().equals(part.chapter()) && fits(c, part.take()) && !taken.contains(c.id()))
                .sorted(order(part.take()).thenComparing(c -> draw.get(c.id()))).limit(half ? part.half() : part.full())
                .forEach(c -> { ids.add(c.id()); taken.add(c.id()); });
        }
        List<Section> out = new ArrayList<>();
        sections.forEach((name, ids) -> {
            Collections.shuffle(ids, random);
            if (!ids.isEmpty()) out.add(new Section(name, ids));
        });
        return out;
    }

    private static boolean fits(GsCandidate c, Take take) {
        if (c.difficulty() >= HARD) return false;
        return switch (take) {
            case PAST_AGAIN, PAST -> c.past() && !c.news();
            case OURS -> !c.past() && !c.news();
            case NEWS -> !c.past() && c.news();
        };
    }

    /**
     * PAST_AGAIN: never tried, then wrong last time, then the ones answered longest ago, so they all come round.
     * The rest: untried on a topic APSC asked, then wrong last time, then the untried ones kept for a fixed mock, then the
     * other untried ones, then the oldest answers.
     */
    private static Comparator<GsCandidate> order(Take take) {
        Comparator<GsCandidate> rank = Comparator.comparingInt(c -> rank(c, take));
        return rank.thenComparing(GsCandidate::lastAt, Comparator.nullsFirst(Comparator.naturalOrder()));
    }

    private static int rank(GsCandidate c, Take take) {
        if (take == Take.PAST_AGAIN) return c.untried() ? 0 : c.wrongLastTime() ? 1 : 2;
        if (c.wrongLastTime()) return 1;
        if (!c.untried()) return 4;
        if (c.topicAsked() == 0 && take != Take.NEWS) return 3;
        return c.inGsMock() ? 2 : 0;
    }

    /** Weighted random order, as in {@link ApgclMockPicker}: a topic counts by how often APSC asked it, shared by its questions. */
    private static Map<Integer, Double> drawKeys(List<GsCandidate> pool, Random random) {
        Map<String, Integer> size = new HashMap<>();
        pool.forEach(c -> size.merge(c.topicId() + "/" + c.past(), 1, Integer::sum));
        Map<Integer, Double> keys = new HashMap<>();
        for (GsCandidate c : pool) {
            double weight = (double) Math.max(1, c.topicAsked()) / size.get(c.topicId() + "/" + c.past());
            keys.put(c.id(), -Math.log(1.0 - random.nextDouble()) / weight);
        }
        return keys;
    }
}
