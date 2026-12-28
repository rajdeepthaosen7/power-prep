package com.rajdeep.powerprep.studiedmock;

import java.util.ArrayList;
import java.util.Collection;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * Past questions that share one statement, data or figure (table question_linked, content/linked.yml). Owner, 28 Dec 2026: "the
 * second question from that linked question is only given in mock". A set the portal makes takes every part, side by side and in
 * the order of the paper, or none of them.
 */
final class LinkedQuestions {
    /** One part of the set {@code setKey}; {@code part} counts from 1. */
    record Part(int questionId, String setKey, int part) {}

    static final LinkedQuestions NONE = new LinkedQuestions(List.of());

    private final Map<Integer, List<Integer>> sets = new HashMap<>();

    LinkedQuestions(Collection<Part> parts) {
        Map<String, List<Integer>> byKey = new HashMap<>();
        parts.stream().sorted(Comparator.comparingInt(Part::part)).forEach(p -> byKey.computeIfAbsent(p.setKey(), k -> new ArrayList<>()).add(p.questionId()));
        byKey.values().forEach(set -> set.forEach(id -> sets.put(id, List.copyOf(set))));
    }

    /** Every part in order, the question itself included; only the question when it stands alone. */
    List<Integer> setOf(int id) { return sets.getOrDefault(id, List.of(id)); }

    /** All the sets, each in order. */
    List<List<Integer>> sets() { return sets.values().stream().distinct().toList(); }

    boolean linked(int a, int b) { return a != b && setOf(a).contains(b); }

    /** The same questions, with the parts of a set side by side and in order, where the first of them stood. */
    List<Integer> sideBySide(List<Integer> ids) {
        Set<Integer> all = new HashSet<>(ids), out = new LinkedHashSet<>();
        ids.forEach(id -> setOf(id).stream().filter(all::contains).forEach(out::add));
        return List.copyOf(out);
    }

    /** The first {@code length} of these, but a set only when all its parts are among them and still fit. */
    List<Integer> first(List<Integer> ranked, int length) {
        Set<Integer> all = new HashSet<>(ranked), out = new LinkedHashSet<>();
        for (int id : ranked) {
            if (out.size() == length) break;
            List<Integer> set = setOf(id);
            if (all.containsAll(set) && out.size() + set.size() <= length) out.addAll(set);
        }
        return List.copyOf(out);
    }
}
