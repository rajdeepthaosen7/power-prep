package com.rajdeep.powerprep.studiedmock;

import java.time.Instant;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

/**
 * Finds past questions that are the same question under two numbers: APSC reuses GATE questions and its own, often with a
 * word changed (owner, 25 Dec 2026: "repeated", on two copies in one mock). The bank keeps both; a mock takes one.
 *
 * <p>Two levels. <b>Copies</b>: nearly the same words and the same answer; a mock treats them as one question, shown as the
 * APSC copy, and an answer to one counts for the other. <b>Alike</b>: nearly the same words only (the reverse ratio); they
 * stay two questions, but never sit in one mock.
 *
 * <p>The parts of a linked set ({@link LinkedQuestions}) are neither, however alike their words: a mock takes all of them
 * together, or none ({@link #partsOf}).
 */
final class SameQuestions {
    /** Words two texts must share, of all the words in either. */
    private static final double NEARLY = 0.8;
    /** A shorter question ("Choose the correct spelling") says too little by itself. */
    private static final int ENOUGH_WORDS = 5;
    private static final Set<String> SMALL = Set.of("a", "an", "the", "of", "in", "to", "is", "are", "and", "for", "with", "at", "by",
        "be", "on", "its", "it", "that", "this", "which", "one", "following", "has", "have");
    private static final Pattern FIGURE = Pattern.compile("!\\[[^\\]]*\\]\\([^)]*\\)|\\(figure in words:.*?\\)", Pattern.DOTALL);
    private static final Pattern LATEX = Pattern.compile("\\\\(?:text|mathrm|mathbf|dfrac|tfrac|frac|left|right|quad|cdot|times)");
    private static final Pattern WORD = Pattern.compile("[a-zα-ω]+|\\d+(?:\\.\\d+)?");

    /**
     * What is compared. {@code options} and {@code answers}: one a line; {@code apsc}: asked in an APSC paper. {@code linkedSet},
     * {@code linkedPart}, {@code linkedSize}: its linked set, its place there and how many parts the set has (null: stands alone).
     */
    record Text(int id, boolean apsc, String stem, String options, String answers, Boolean lastCorrect, Instant lastAt,
                String linkedSet, Integer linkedPart, Integer linkedSize) {
        Text(int id, boolean apsc, String stem, String options, String answers, Boolean lastCorrect, Instant lastAt) {
            this(id, apsc, stem, options, answers, lastCorrect, lastAt, null, null, null);
        }
    }

    private record Parsed(Text text, String inOrder, Set<String> words, Set<String> options, Set<String> answers) {}

    private final Map<Integer, Parsed> byId = new HashMap<>();
    /** Every question that has copies, with all of them; the first is the one a mock shows. */
    private final Map<Integer, List<Integer>> copies = new HashMap<>();
    private final LinkedQuestions linked;

    static final SameQuestions NONE = new SameQuestions(List.of());

    SameQuestions(Collection<Text> texts) {
        linked = new LinkedQuestions(texts.stream().filter(t -> t.linkedSet() != null)
            .map(t -> new LinkedQuestions.Part(t.id(), t.linkedSet(), t.linkedPart())).toList());
        List<Parsed> all = texts.stream().map(SameQuestions::parse)
            .sorted(Comparator.comparingInt(p -> p.words().size())).toList();
        all.forEach(p -> byId.put(p.text().id(), p));
        for (int i = 0; i < all.size(); i++) {
            Parsed a = all.get(i);
            // sorted by size: past this many words two texts cannot be nearly the same
            for (int j = i + 1; j < all.size() && a.words().size() >= NEARLY * all.get(j).words().size(); j++)
                if (!linked.linked(a.text().id(), all.get(j).text().id()) && copy(a, all.get(j))) join(a.text().id(), all.get(j).text().id());
        }
        Comparator<Integer> apscFirst = Comparator.comparing(id -> !byId.get(id).text().apsc());
        new HashSet<>(copies.values()).forEach(group -> group.sort(apscFirst.thenComparing(Comparator.naturalOrder())));
    }

    private void join(int a, int b) {
        List<Integer> group = copies.computeIfAbsent(a, k -> new ArrayList<>(List.of(k)));
        List<Integer> other = copies.getOrDefault(b, List.of(b));
        if (group == other) return;
        group.addAll(other);
        group.forEach(id -> copies.put(id, group));
    }

    /** All copies of a question, itself included; the first one is the copy to show. */
    List<Integer> copiesOf(int id) { return copies.getOrDefault(id, List.of(id)); }

    /**
     * The one call a picker needs for linked questions: what goes into the mock when this question does, side by side and in this
     * order. Alone: only the question. Part of a linked set (it or a copy of it): every part, each as the copy to show. Empty: a
     * part of its set is not among these texts, so leave the question out.
     */
    List<Integer> partsOf(int id) {
        for (int copy : copiesOf(id)) {
            Text t = byId.containsKey(copy) ? byId.get(copy).text() : null;
            if (t == null || t.linkedSet() == null) continue;
            List<Integer> set = linked.setOf(copy);
            if (set.size() < t.linkedSize()) return List.of();
            return set.stream().map(part -> part == copy ? (Integer) id : copiesOf(part).get(0)).toList();
        }
        return List.of(id);
    }

    /** The same questions, with the parts of a linked set side by side and in order, where the first of them stood. */
    List<Integer> sideBySide(List<Integer> ids) {
        Set<Integer> all = new HashSet<>(ids), out = new LinkedHashSet<>();
        ids.forEach(id -> {
            partsOf(id).stream().filter(all::contains).forEach(out::add);
            out.add(id);
        });
        return List.copyOf(out);
    }

    /** The latest answer to any copy; null when none was tried. */
    Text latest(int id) {
        return copiesOf(id).stream().map(byId::get).filter(p -> p != null && p.text().lastAt() != null).map(Parsed::text)
            .max(Comparator.comparing(Text::lastAt)).orElse(null);
    }

    /** Would the two look like a repeat in one mock? Never the parts of one linked set. */
    boolean alike(int a, int b) {
        Parsed p = byId.get(a), q = byId.get(b);
        if (p == null || q == null || linked.linked(a, b)) return false;
        double share = share(p.words(), q.words());
        if (share < NEARLY) return false;
        return Math.min(p.words().size(), q.words().size()) >= ENOUGH_WORDS || sameAnswer(p, q);
    }

    private static boolean copy(Parsed a, Parsed b) {
        double share = share(a.words(), b.words());
        return share >= NEARLY && sameAnswer(a, b);
    }

    /** The same right answer, or word for word the same question with mostly the same options (a right answer spelled another way). */
    private static boolean sameAnswer(Parsed a, Parsed b) {
        return !a.answers().isEmpty() && a.answers().equals(b.answers()) || a.inOrder().equals(b.inOrder()) && share(a.options(), b.options()) >= 0.5;
    }

    private static double share(Set<String> a, Set<String> b) {
        if (a.isEmpty() || b.isEmpty()) return 0;
        Set<String> small = a.size() <= b.size() ? a : b, big = small == a ? b : a;
        if (small.size() < NEARLY / 2 * big.size()) return 0;
        long both = small.stream().filter(big::contains).count();
        return (double) both / (a.size() + b.size() - both);
    }

    private static Parsed parse(Text t) {
        String s = LATEX.matcher(FIGURE.matcher(t.stem().toLowerCase()).replaceAll(" ")).replaceAll(" ").replaceAll("three[- ]phase", "3 phase");
        List<String> out = new ArrayList<>();
        Matcher m = WORD.matcher(s);
        while (m.find()) if (!SMALL.contains(m.group())) out.add(m.group());
        return new Parsed(t, String.join(" ", out), Set.copyOf(new HashSet<>(out)), lines(t.options()), lines(t.answers()));
    }

    private static Set<String> lines(String s) {
        if (s == null) return Set.of();
        return Arrays.stream(s.split("\n")).map(x -> x.toLowerCase().replace('\u2212', '-').replaceAll("[^a-z0-9α-ω.+-]", "")).filter(x -> !x.isEmpty())
            .collect(Collectors.toSet());
    }
}
