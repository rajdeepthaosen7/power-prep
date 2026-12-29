package com.rajdeep.powerprep.offline;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

/** Chooses the questions of every offline set. No question comes twice, not even as a copy under another number. */
final class OfflinePicker {
    private OfflinePicker() {}

    /**
     * An easy question with one right option. {@code open}: on the user's mistakes, Level 1; {@code blank}: what put it there was a
     * blank; {@code place}: its place in the mistakes (1 = first), null when it is not there; {@code tried}: answered before.
     */
    record Candidate(int id, String topic, boolean electrical, boolean ours, boolean apsc, boolean open, boolean blank, boolean tried, Integer place, String stem) {}

    static Map<OfflineSet, List<Candidate>> pick(List<OfflineSet> sets, List<Candidate> all) {
        Map<OfflineSet, List<Candidate>> out = new LinkedHashMap<>();
        sets.forEach(s -> out.put(s, new ArrayList<>()));
        Set<String> seen = new HashSet<>();
        // the topic sets choose first: a mistake about breakers belongs with the breakers, beside their lesson
        for (OfflineSet s : sets) if (!s.topics().isEmpty()) fill(out.get(s), s.size(), ofTopics(s, all), seen);
        for (OfflineSet s : sets) if (s.topics().isEmpty())
            fill(out.get(s), s.size(), all.stream().filter(c -> c.electrical() && c.open()).sorted(Comparator.comparing(Candidate::place)).toList(), seen);
        return out;
    }

    /** Mistakes, then new APSC questions, new GATE ones, then ours; inside each kind one topic after the other, so every topic gets its turn. */
    private static List<Candidate> ofTopics(OfflineSet s, List<Candidate> all) {
        Map<String, Integer> turn = new HashMap<>();
        record Ranked(Candidate c, int kind, int turn, int topic) {}
        return all.stream()
            .filter(c -> s.topics().contains(c.topic()) && (c.open() || !c.tried()) && (s.ours() || !c.ours()))
            .map(c -> {
                int kind = c.open() ? 0 : c.ours() ? 3 : c.apsc() ? 1 : 2;
                return new Ranked(c, kind, turn.merge(kind + c.topic(), 1, Integer::sum), s.topics().indexOf(c.topic()));
            })
            .sorted(Comparator.comparingInt(Ranked::kind).thenComparingInt(Ranked::turn).thenComparingInt(Ranked::topic))
            .map(Ranked::c).toList();
    }

    private static void fill(List<Candidate> set, int size, List<Candidate> from, Set<String> seen) {
        for (Candidate c : from) {
            if (set.size() == size) return;
            if (seen.add(words(c.stem()))) set.add(c);
        }
    }

    /** The bare letters and numbers of a question: the same for a copy with other spaces or signs. */
    static String words(String stem) { return stem.toLowerCase().replaceAll("[^a-z0-9α-ω]", ""); }
}
