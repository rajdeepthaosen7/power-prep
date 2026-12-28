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
import java.util.Objects;
import java.util.Random;
import java.util.Set;

/**
 * Sets one Paper II mock (General Studies) in the shape of APGCL 2023: 25 questions each of English, aptitude with
 * reasoning, emotional intelligence and GK, and about half of that in the half mock.
 *
 * <p>Past questions only (owner, 25 Dec 2026: "APSC dont ask new question ... for mock and marks perspective, I think only
 * PYQs must be there"). There are fewer past ones than the week needs, so they come back over the days, never twice in one
 * mock. Nothing hard is asked, because no question of the 2023 papers was. Old current affairs that were only news of their
 * year stay out ({@code question.news_over}); those whose fact lasts may come. This year's are practised on their own.
 * Among equals, a question with a full solution comes first (owner, 27 Dec 2026: every mock question must be explained).
 *
 * <p>A passage with several blanks (a linked set, {@link SameQuestions#partsOf}) comes whole and in order or not at all, and
 * takes at most half the places of its part; so the 8 blanks of APDCL 2023 come only in a full mock.
 */
final class GsMix {
    /** {@code full} / {@code half}: questions of a chapter in a full and in a half mock. */
    record Part(String section, String chapter, int full, int half) {}

    static final String ENGLISH = "English", APTITUDE = "Aptitude and reasoning", EI = "Emotional intelligence", GK = "GK";

    /** In the order of the APGCL paper; the section names are those of the fixed Paper II mocks. */
    static final List<Part> PARTS = List.of(
        new Part(ENGLISH, "english-grammar", 16, 8), new Part(ENGLISH, "english-vocabulary", 9, 5),
        new Part(APTITUDE, "reasoning", 19, 9), new Part(APTITUDE, "aptitude-arithmetic", 6, 3),   // numerical ones: 6 of 100 in APGCL 2023
        new Part(EI, "emotional-intelligence", 25, 13),
        new Part(GK, "static-gk", 18, 9), new Part(GK, "assam-gk", 7, 3));

    private static final int HARD = 3;

    private GsMix() {}

    /** The four sections. A chapter that runs out gives its places to the other one of its part; after that they stay empty. */
    static List<Section> pick(List<GsCandidate> all, SameQuestions same, boolean half, Random random) {
        List<GsCandidate> pool = onePerSet(onePerQuestion(all.stream().filter(c -> c.difficulty() < HARD).toList(), same), same);
        Map<Integer, Double> draw = drawKeys(pool, random);
        Comparator<GsCandidate> order = Comparator.<GsCandidate>comparingInt(GsMix::rank).thenComparing(c -> !c.explained())
            .thenComparing(GsCandidate::lastAt, Comparator.nullsFirst(Comparator.naturalOrder())).thenComparing(c -> draw.get(c.id()));
        Map<String, List<Integer>> sections = new LinkedHashMap<>();
        Map<String, Integer> places = new HashMap<>();
        Set<Integer> taken = new HashSet<>();
        for (Part part : PARTS) {
            int n = half ? part.half() : part.full();
            places.merge(part.section(), n, Integer::sum);
            take(pool, same, List.of(part.chapter()), n, order, sections.computeIfAbsent(part.section(), k -> new ArrayList<>()), taken);
        }
        sections.forEach((name, ids) -> take(pool, same, PARTS.stream().filter(p -> p.section().equals(name)).map(Part::chapter).toList(),
            places.get(name) - ids.size(), order, ids, taken));
        List<Section> out = new ArrayList<>();
        sections.forEach((name, ids) -> {
            Collections.shuffle(ids, random);
            if (!ids.isEmpty()) out.add(new Section(name, same.sideBySide(ids)));
        });
        return out;
    }

    /** How many questions a mock of this size has when no place stays empty. */
    static int size(boolean half) { return PARTS.stream().mapToInt(p -> half ? p.half() : p.full()).sum(); }

    private static void take(List<GsCandidate> pool, SameQuestions same, List<String> chapters, int n, Comparator<GsCandidate> order,
                             List<Integer> into, Set<Integer> taken) {
        int left = n;
        for (GsCandidate c : pool.stream().filter(x -> chapters.contains(x.chapter())).sorted(order).toList()) {
            if (left <= 0) return;
            List<Integer> parts = same.partsOf(c.id());
            if (parts.size() > 1 && (parts.size() > left || parts.size() * 2 > n)) continue;
            if (taken.contains(c.id()) || parts.stream().anyMatch(part -> taken.stream().anyMatch(id -> same.alike(id, part)))) continue;
            into.addAll(parts);
            taken.addAll(parts);
            left -= parts.size();
        }
    }

    /** One candidate for each question that has copies: the APSC one, with the latest answer to any of them. */
    private static List<GsCandidate> onePerQuestion(List<GsCandidate> pool, SameQuestions same) {
        Map<Integer, GsCandidate> byId = new HashMap<>();
        pool.forEach(c -> byId.put(c.id(), c));
        List<GsCandidate> out = new ArrayList<>();
        for (GsCandidate c : pool) {
            List<GsCandidate> copies = same.copiesOf(c.id()).stream().map(byId::get).filter(Objects::nonNull).toList();
            if (copies.size() < 2) { out.add(c); continue; }
            if (copies.get(0) != c) continue;
            SameQuestions.Text last = same.latest(c.id());
            out.add(new GsCandidate(c.id(), c.topicId(), c.chapter(), c.apsc(), copies.stream().anyMatch(GsCandidate::kept), c.topicAsked(),
                c.difficulty(), last == null ? null : last.lastCorrect(), last == null ? null : last.lastAt(), c.explained()));
        }
        return out;
    }

    /** One candidate for each linked set, under the number of its first part: it waits for the part whose turn comes last. */
    private static List<GsCandidate> onePerSet(List<GsCandidate> pool, SameQuestions same) {
        Map<Integer, GsCandidate> byId = new HashMap<>();
        pool.forEach(c -> byId.put(c.id(), c));
        List<GsCandidate> out = new ArrayList<>();
        for (GsCandidate c : pool) {
            List<Integer> ids = same.partsOf(c.id());
            if (ids.size() == 1) { out.add(c); continue; }
            if (ids.isEmpty() || ids.get(0) != c.id() || !byId.keySet().containsAll(ids)) continue;
            GsCandidate last = ids.stream().map(byId::get).max(Comparator.comparingInt(GsMix::rank)).orElse(c);
            out.add(new GsCandidate(c.id(), last.topicId(), c.chapter(), last.apsc(), last.kept(), last.topicAsked(), last.difficulty(),
                last.lastCorrect(), last.lastAt(), last.explained()));
        }
        return out;
    }

    /**
     * Lower = asked sooner: an untried APSC question on a topic of the 2023 papers, one answered wrong last time, an untried
     * GATE one, an untried APSC one on another topic, then the ones answered right, the oldest answer first. An untried
     * question of the real APGCL 2023 paper comes last of all, so that paper stays new until it is sat.
     */
    private static int rank(GsCandidate c) {
        if (c.wrongLastTime()) return 1;
        if (!c.untried()) return 4;
        if (c.kept()) return 5;
        if (!c.apsc()) return 2;
        return c.topicAsked() > 0 ? 0 : 3;
    }

    /** Weighted random order, as in {@link ApgclMockPicker}: a topic counts by how often APSC asked it, shared by its questions. */
    private static Map<Integer, Double> drawKeys(List<GsCandidate> pool, Random random) {
        Map<String, Integer> size = new HashMap<>();
        pool.forEach(c -> size.merge(c.topicId() + "/" + c.apsc(), 1, Integer::sum));
        Map<Integer, Double> keys = new HashMap<>();
        for (GsCandidate c : pool) {
            double weight = (double) Math.max(1, c.topicAsked()) / size.get(c.topicId() + "/" + c.apsc());
            keys.put(c.id(), -Math.log(1.0 - random.nextDouble()) / weight);
        }
        return keys;
    }
}
