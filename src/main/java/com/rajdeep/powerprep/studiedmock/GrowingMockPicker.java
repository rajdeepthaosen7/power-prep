package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.pyq.PaperRef;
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
import java.util.function.Function;
import java.util.function.Predicate;
import java.util.function.ToDoubleFunction;
import java.util.stream.Collectors;

/**
 * Sets one growing mock as a full GATE EE paper: 65 questions, 100 marks. Aptitude is 15 marks. The chapters of the mocks before get
 * 0, 10 and then 20 marks, never more, so the new chapters keep 85, 75 and then 65 (owner, 29 Dec 2026).
 *
 * <p><b>New chapters</b>: they share the places by the square root of what GATE asked from them, so a big chapter gets more and a small
 * one still comes. Known questions come last. The maths chapter has its own places. <b>Old chapters</b>: about half are questions that went wrong or were left blank, the rest questions not asked yet, more of
 * them from the weak chapters; their few places are drawn by lot, or the biggest chapters would take them every time. Only a question
 * that went wrong can come in a second growing mock.
 *
 * <p><b>Inside a chapter</b> the questions are spread over its topics (owner, 31 Dec 2026: "are you also taking care of holistic
 * coverage?"): a topic comes twice only when no other has a fitting question left. First the topics that no growing mock has asked,
 * then the ones GATE asked most.
 *
 * <p>Before that, each {@link RepeatedIdea} whose chapter is new gets one question.
 *
 * <p>Linked questions (one figure or data for both) are taken together, in their order, or not at all.
 */
final class GrowingMockPicker {
    static final String APTITUDE = PaperRef.APTITUDE, TECHNICAL = PaperRef.TECHNICAL;
    private static final String GS = "general-studies";
    /** {@link GrowingMock#QUICK_READ} counts as one small chapter: about 2 questions for all of it. */
    private static final String QUICK = "quick read";
    private static final double QUICK_SHARE = 1.5;

    /** How many of 1 and of 2 marks. */
    private record Places(int one, int two) {
        int marks() { return one + 2 * two; }
        Places plus(Places p) { return new Places(one + p.one, two + p.two); }
        Places minus(Places p) { return new Places(one - p.one, two - p.two); }
    }

    private static final Places GA = new Places(5, 5), TECH = new Places(25, 30);

    /** The marks of one mock: {@code again} = questions that went wrong, {@code weak} = new questions of old chapters. */
    private record Mix(Places maths, Places again, Places weak) {
        Places old() { return again.plus(weak); }
        Places chapters() { return TECH.minus(maths).minus(old()); }

        static Mix of(int no) {
            return switch (no) {
                case 1 -> new Mix(new Places(5, 4), new Places(0, 0), new Places(0, 0));
                case 2 -> new Mix(new Places(3, 4), new Places(2, 2), new Places(2, 1));
                default -> new Mix(new Places(3, 4), new Places(3, 4), new Places(3, 3));
            };
        }
    }

    /** One question, or linked ones in their order. */
    private record Unit(List<Candidate> questions) {
        Places places() {
            int two = (int) questions.stream().filter(c -> c.marks() == 2).count();
            return new Places(questions.size() - two, two);
        }
        boolean linked() { return questions.size() > 1; }
        Candidate first() { return questions.get(0); }
        String topic() { return first().topic(); }
        int marks() { return first().marks(); }
        boolean any(Predicate<Candidate> p) { return questions.stream().anyMatch(p); }
        boolean all(Predicate<Candidate> p) { return questions.stream().allMatch(p); }
        <T extends Comparable<T>> T most(Function<Candidate, T> of) { return questions.stream().map(of).max(Comparator.naturalOrder()).orElseThrow(); }
    }

    private final GrowingMock mock;
    private final Set<String> earlier;
    private final SameQuestions same;
    private final Random random;
    private final List<Unit> units = new ArrayList<>();
    /** Asked in another growing mock, and taken for this one. */
    private final Set<Integer> used, taken = new HashSet<>();
    /** By topic: its questions in this mock, those in the other growing mocks, and all that GATE asked. */
    private final Map<String, Integer> here = new HashMap<>(), before = new HashMap<>(), asked = new HashMap<>();
    /** By chapter: how sure it is that a question of it goes wrong, from 0 to 1. */
    private final Map<String, Double> weakness;

    private GrowingMockPicker(GrowingMock mock, List<Candidate> all, List<List<Integer>> linked, SameQuestions same, Random random) {
        this.mock = mock;
        this.earlier = mock.earlier();
        this.same = same;
        this.random = random;
        this.used = all.stream().filter(Candidate::used).map(Candidate::id).collect(Collectors.toSet());
        this.weakness = all.stream().collect(Collectors.groupingBy(Candidate::key, Collectors.collectingAndThen(Collectors.toList(), GrowingMockPicker::weakness)));
        for (Candidate c : all) {
            asked.merge(c.topic(), 1, Integer::sum);
            if (c.used()) before.merge(c.topic(), 1, Integer::sum);
        }
        Map<Integer, Candidate> byId = all.stream().collect(Collectors.toMap(Candidate::id, c -> c));
        Set<Integer> inPair = new HashSet<>();
        for (List<Integer> ids : linked) {
            inPair.addAll(ids);
            if (byId.keySet().containsAll(ids)) units.add(new Unit(ids.stream().map(byId::get).toList()));
        }
        all.stream().filter(c -> !inPair.contains(c.id())).forEach(c -> units.add(new Unit(List.of(c))));
        Collections.shuffle(units, random);
        units.sort(Comparator.comparing((Unit u) -> u.most(GrowingMockPicker::rank)).thenComparing(u -> !u.all(Candidate::explained))
            .thenComparing(u -> u.all(c -> Boolean.TRUE.equals(c.knew())) ? u.most(Candidate::lastAt) : null, Comparator.nullsFirst(Comparator.naturalOrder())));
    }

    /** {@code linked}: the ids of questions that belong together, in their order. */
    static List<Section> pick(GrowingMock mock, List<Candidate> all, List<List<Integer>> linked, SameQuestions same, Random random) {
        GrowingMockPicker p = new GrowingMockPicker(mock, all, linked, same, random);
        Mix mix = Mix.of(mock.no());
        String maths = GrowingMock.MATHS + "/" + mock.maths();
        Predicate<Unit> fresh = u -> !u.any(Candidate::used);
        List<Unit> aptitude = p.take(GA, u -> fresh.test(u) && u.all(c -> c.subject().equals(GS)), null);
        List<Unit> technical = new ArrayList<>(p.take(mix.maths(), u -> fresh.test(u) && u.any(c -> c.key().equals(maths)) && p.isNew(u), null));
        technical.addAll(p.take(mix.chapters(), u -> fresh.test(u) && p.isNew(u) && !u.any(c -> c.key().equals(maths)), null));
        List<Unit> again = p.take(mix.again(), u -> p.isOld(u) && u.any(c -> Boolean.FALSE.equals(c.knew())), k -> 1);
        technical.addAll(again);
        technical.addAll(p.take(mix.old().minus(total(again)), u -> fresh.test(u) && p.isOld(u), p.weakness::get));
        return List.of(p.section(APTITUDE, aptitude), p.section(TECHNICAL, technical));
    }

    /** "85 marks of new chapters, 15 aptitude" */
    static String mix(int no) {
        int old = Mix.of(no).old().marks();
        return (TECH.marks() - old) + " marks of new chapters, " + (old == 0 ? "" : old + " of the chapters before, ") + GA.marks() + " aptitude";
    }

    /** Linked questions of two chapters are new when the later of the two is. */
    private boolean isNew(Unit u) { return u.any(c -> mock.chapters().contains(c.key())) && u.all(c -> mock.chapters().contains(c.key()) || earlier.contains(c.key())); }

    private boolean isOld(Unit u) { return u.all(c -> earlier.contains(c.key())); }

    private static int rank(Candidate c) { return c.knew() == null ? 0 : c.knew() ? 2 : 1; }

    private static double weakness(List<Candidate> chapter) {
        long seen = chapter.stream().filter(c -> c.knew() != null).count(), wrong = chapter.stream().filter(c -> Boolean.FALSE.equals(c.knew())).count();
        return (wrong + 1.0) / (seen + 2.0);
    }

    private static Places total(List<Unit> units) { return units.stream().map(Unit::places).reduce(new Places(0, 0), Places::plus); }

    /** Like the paper: the 1-mark questions first, then the 2-mark ones, subjects mixed. */
    private Section section(String name, List<Unit> units) {
        List<Unit> order = new ArrayList<>(units);
        Collections.shuffle(order, random);
        order.sort(Comparator.comparing(u -> u.most(Candidate::marks)));
        return new Section(name, order.stream().flatMap(u -> u.questions().stream()).map(c -> new Marked(c.id(), c.marks())).toList());
    }

    /** Fills the places from the chapters of {@code of}, by their size; with {@code lot}, by a draw where a chapter's chance is its size times this. */
    private List<Unit> take(Places places, Predicate<Unit> of, ToDoubleFunction<String> lot) {
        Map<String, List<Unit>> byChapter = units.stream().filter(of).collect(Collectors.groupingBy(this::chapterOf));
        Map<String, Double> share = new HashMap<>();
        byChapter.forEach((k, list) -> share.put(k, (k.equals(QUICK) ? QUICK_SHARE : Math.sqrt(list.size())) * (lot == null ? 1 : lot.applyAsDouble(k))));
        Map<String, Integer> has = new HashMap<>();
        List<Unit> out = new ArrayList<>();
        Places left = places;
        if (lot == null)
            for (RepeatedIdea idea : RepeatedIdea.ALL) {
                Unit u = repeated(idea, byChapter, left);
                if (u == null) continue;
                left = left.minus(u.places());
                has.merge(chapterOf(u), u.questions().size(), Integer::sum);
                add(out, u);
            }
        // the 2-mark ones first: some chapters have no other
        for (int marks = 2; marks > 0; ) {
            Unit next = next(byChapter, k -> share.get(k) / (has.getOrDefault(k, 0) + 0.5), lot != null, left, marks);
            if (next == null) { marks--; continue; }
            left = left.minus(next.places());
            has.merge(chapterOf(next), next.questions().size(), Integer::sum);
            add(out, next);
        }
        for (Unit twice : List.copyOf(out)) bringMissedTopic(out, twice, byChapter.get(chapterOf(twice)));
        return out;
    }

    /** A question of this idea; null when none of its chapters is in these places. */
    private Unit repeated(RepeatedIdea idea, Map<String, List<Unit>> byChapter, Places left) {
        return byChapter.values().stream().flatMap(List::stream).filter(u -> u.any(c -> idea.topics().contains(c.topic()) && mock.chapters().contains(c.key())))
            .filter(u -> u.places().one() <= left.one() && u.places().two() <= left.two() && isFree(u)).min(byTopic()).orElse(null);
    }

    private void add(List<Unit> out, Unit u) {
        out.add(u);
        for (Candidate c : u.questions()) {
            taken.add(c.id());
            here.merge(c.topic(), 1, Integer::sum);
        }
    }

    private void remove(List<Unit> out, Unit u) {
        out.remove(u);
        for (Candidate c : u.questions()) {
            taken.remove(c.id());
            here.merge(c.topic(), -1, Integer::sum);
        }
    }

    /**
     * The 2-mark places are filled first, so a topic with only 2-mark questions can miss its place while another topic comes twice. Then
     * a question goes out for it: one of the topic that is there {@code twice}, or one of a third topic that has another question with
     * the marks of {@code twice}.
     */
    private void bringMissedTopic(List<Unit> out, Unit twice, List<Unit> chapter) {
        if (twice.linked() || here.get(twice.topic()) < 2) return;
        List<Unit> free = chapter.stream().filter(u -> !u.linked() && isFree(u) && (rank(u.first()) < 2 || rank(twice.first()) == 2)).toList();
        for (Unit missed : free.stream().filter(u -> here.getOrDefault(u.topic(), 0) == 0).sorted(byTopic()).toList()) {
            if (missed.marks() == twice.marks()) {
                remove(out, twice);
                add(out, missed);
                return;
            }
            for (Unit third : List.copyOf(out)) {
                if (third.linked() || third.marks() != missed.marks() || !chapter.contains(third)) continue;
                Unit other = free.stream().filter(u -> u.topic().equals(third.topic()) && u.marks() == twice.marks()).findFirst().orElse(null);
                if (other == null || same.alike(other.first().id(), missed.first().id())) continue;
                remove(out, twice);
                remove(out, third);
                add(out, missed);
                add(out, other);
                return;
            }
        }
    }

    private Unit next(Map<String, List<Unit>> byChapter, ToDoubleFunction<String> turn, boolean lot, Places left, int marks) {
        List<String> chapters = new ArrayList<>(byChapter.keySet());
        Collections.shuffle(chapters, random);
        Map<String, Double> order = new HashMap<>();
        chapters.forEach(k -> order.put(k, lot ? Math.log(1 - random.nextDouble()) / turn.applyAsDouble(k) : turn.applyAsDouble(k)));
        chapters.sort(Comparator.comparingDouble((String k) -> order.get(k)).reversed());
        Predicate<Unit> fits = u -> u.places().one() <= left.one() && u.places().two() <= left.two() && u.any(c -> c.marks() == marks) && isFree(u);
        for (String k : chapters) {
            Unit best = byChapter.get(k).stream().filter(fits).min(byTopic()).orElse(null);
            if (best != null) return best;
        }
        return null;
    }

    /** A known question last; then the topic with the fewest questions here, and in the other growing mocks; new before wrong; the biggest topic. */
    private Comparator<Unit> byTopic() {
        return Comparator.comparing((Unit u) -> u.any(c -> rank(c) == 2)).thenComparing(u -> u.most(c -> here.getOrDefault(c.topic(), 0)))
            .thenComparing(u -> u.most(c -> before.getOrDefault(c.topic(), 0))).thenComparing(u -> u.most(GrowingMockPicker::rank)).thenComparing(u -> -u.most(c -> asked.get(c.topic())));
    }

    /** Where it counts: its new chapter, when it has one; the quick read is one chapter here. */
    private String chapterOf(Unit u) {
        if (u.any(c -> GrowingMock.QUICK_READ.contains(c.key()))) return QUICK;
        return u.questions().stream().map(Candidate::key).filter(mock.chapters()::contains).findFirst().orElse(u.first().key());
    }

    /** Nothing nearly the same is in this mock, nor, for a question that is not asked again, in another growing one. */
    private boolean isFree(Unit u) {
        return u.all(c -> !taken.contains(c.id()) && taken.stream().noneMatch(id -> same.alike(id, c.id()))
            && (c.used() || used.stream().noneMatch(id -> same.alike(id, c.id()))));
    }
}
