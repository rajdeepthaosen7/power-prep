package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.studiedmock.GrowingMock.Candidate;
import com.rajdeep.powerprep.studiedmock.GrowingMock.Marked;
import com.rajdeep.powerprep.studiedmock.GrowingMock.Section;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.Set;
import java.util.function.Predicate;
import java.util.stream.Collectors;

/**
 * Sets one growing mock as a full GATE EE paper: 65 questions, 100 marks. Aptitude 10 (15 marks), maths 9 (13), the new part 23 (36)
 * and the parts before it 23 (36); the first mock has nothing before it, so its new part takes both. In the maths, 5 are of the new
 * chapter and 4 of the earlier ones.
 *
 * <p>Inside a part the chapters share the places by the square root of what GATE asked from them: a big chapter gets more, a small one
 * still comes. No question comes in two growing mocks. New ones first, then those that went wrong, then those known, the oldest first.
 */
final class GrowingMockPicker {
    static final String APTITUDE = "General Aptitude", TECHNICAL = "Electrical Engineering";
    private static final String GS = "general-studies", MATHS = "engineering-maths";

    /** How many of 1 and of 2 marks. */
    private record Places(int one, int two) {
        Places plus(Places p) { return new Places(one + p.one, two + p.two); }
    }

    private static final Places GA = new Places(5, 5), NEW_MATHS = new Places(3, 2), OLD_MATHS = new Places(2, 2),
        NEW_PART = new Places(10, 13), OLD_PARTS = new Places(10, 13);

    private final SameQuestions same;
    private final Random random;
    private final List<Candidate> pool;
    private final Set<Integer> taken = new HashSet<>();

    private GrowingMockPicker(List<Candidate> all, SameQuestions same, Random random) {
        this.same = same;
        this.random = random;
        this.pool = new ArrayList<>(all.stream().filter(c -> !c.used()).toList());
        all.stream().filter(Candidate::used).forEach(c -> taken.add(c.id()));
        Collections.shuffle(pool, random);
        pool.sort(Comparator.comparingInt(GrowingMockPicker::rank).thenComparing(c -> !c.explained())
            .thenComparing(c -> Boolean.TRUE.equals(c.knew()) ? c.lastAt() : null, Comparator.nullsFirst(Comparator.naturalOrder())));
    }

    static List<Section> pick(GrowingMock mock, List<Candidate> all, SameQuestions same, Random random) {
        GrowingMockPicker p = new GrowingMockPicker(all, same, random);
        boolean first = mock.no() == 1;
        List<Candidate> aptitude = p.take(GA, c -> c.subject().equals(GS));
        List<Candidate> technical = new ArrayList<>();
        technical.addAll(p.take(first ? NEW_MATHS.plus(OLD_MATHS) : NEW_MATHS, c -> c.subject().equals(MATHS) && c.chapter().equals(mock.maths())));
        technical.addAll(p.take(first ? NEW_PART.plus(OLD_PARTS) : NEW_PART, c -> mock.subjects().contains(c.subject())));
        if (!first) {
            technical.addAll(p.take(OLD_MATHS, c -> c.subject().equals(MATHS) && mock.earlierMaths().contains(c.chapter())));
            technical.addAll(p.take(OLD_PARTS, c -> mock.earlierSubjects().contains(c.subject())));
        }
        return List.of(p.section(APTITUDE, aptitude), p.section(TECHNICAL, technical));
    }

    private static int rank(Candidate c) { return c.knew() == null ? 0 : c.knew() ? 2 : 1; }

    /** Like the paper: the 1-mark questions first, then the 2-mark ones, subjects mixed. */
    private Section section(String name, List<Candidate> questions) {
        List<Candidate> order = new ArrayList<>(questions);
        Collections.shuffle(order, random);
        order.sort(Comparator.comparingInt(Candidate::marks));
        return new Section(name, order.stream().map(c -> new Marked(c.id(), c.marks())).toList());
    }

    private List<Candidate> take(Places places, Predicate<Candidate> of) {
        Map<String, List<Candidate>> byChapter = pool.stream().filter(of).collect(Collectors.groupingBy(c -> c.subject() + "/" + c.chapter()));
        Map<String, Double> weight = new HashMap<>();
        byChapter.forEach((k, list) -> weight.put(k, Math.sqrt(list.size())));
        Map<String, Integer> has = new HashMap<>();
        List<Candidate> out = new ArrayList<>();
        for (int i = 0; i < places.two() + places.one(); i++) {
            int marks = i < places.two() ? 2 : 1;
            List<String> chapters = new ArrayList<>(byChapter.keySet());
            Collections.shuffle(chapters, random);
            chapters.sort(Comparator.comparingDouble(k -> -weight.get(k) / (has.getOrDefault(k, 0) + 0.5)));
            for (String k : chapters) {
                Candidate c = byChapter.get(k).stream().filter(x -> x.marks() == marks && isFree(x)).findFirst().orElse(null);
                if (c == null) continue;
                taken.add(c.id());
                has.merge(k, 1, Integer::sum);
                out.add(c);
                break;
            }
        }
        return out;
    }

    private boolean isFree(Candidate c) {
        return !taken.contains(c.id()) && taken.stream().noneMatch(id -> same.alike(id, c.id()));
    }
}
