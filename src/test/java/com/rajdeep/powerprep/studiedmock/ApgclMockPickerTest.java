package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.ApgclMix.Cell;
import com.rajdeep.powerprep.studiedmock.ApgclMix.Origin;
import java.time.Instant;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.function.Predicate;
import java.util.function.ToIntFunction;
import java.util.function.UnaryOperator;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;

class ApgclMockPickerTest {
    private static final int EACH = 30;

    private static MockCandidate q(int id, String subject, int topic, Integer year, int level) {
        // even topics came in 5 APSC papers and 3 times in APGCL 2023; odd ones in 1 paper
        return new MockCandidate(id, subject, topic, year, false, year == null ? 1 : 0, topic % 2 == 0 ? 5 : 1, topic % 2 == 0 ? 3 : 0,
            5, level, 120, false, true, null);
    }

    /** 30 questions of every level for every subject and source, spread over 10 topics a subject. */
    private static List<MockCandidate> pool(UnaryOperator<MockCandidate> change) {
        List<MockCandidate> pool = new ArrayList<>();
        int id = 1, subjectNo = 0;
        for (String subject : ApgclMix.CELLS.stream().map(Cell::subject).distinct().toList()) {
            for (Integer year : new Integer[] {1998, 2015, null})
                for (int level = 1; level <= 3; level++)
                    for (int i = 0; i < EACH; i++) pool.add(change.apply(q(id++, subject, subjectNo * 10 + i % 10, year, level)));
            subjectNo++;
        }
        return pool;
    }

    private static List<MockCandidate> pick(List<MockCandidate> pool, boolean half, long seed) {
        Map<Integer, MockCandidate> byId = pool.stream().collect(Collectors.toMap(MockCandidate::id, c -> c));
        List<Integer> ids = ApgclMockPicker.pick(pool, half, new Random(seed));
        assertEquals(ids.size(), new HashSet<>(ids).size(), "no question twice");
        return ids.stream().map(byId::get).toList();
    }

    private static long count(List<MockCandidate> list, Predicate<MockCandidate> p) { return list.stream().filter(p).count(); }

    private static int sum(List<Cell> cells, ToIntFunction<Cell> f) { return cells.stream().mapToInt(f).sum(); }

    @Test
    void theTableIsThePaper() {
        List<Cell> all = ApgclMix.CELLS;
        assertEquals(100, sum(all, Cell::total));
        assertEquals(43, sum(all, c -> c.origin() == Origin.OLD_GATE ? c.total() : 0));
        assertEquals(33, sum(all, c -> c.origin() == Origin.NEW_GATE ? c.total() : 0));
        assertEquals(79, sum(all, Cell::easy));
        assertEquals(20, sum(all, Cell::medium));
        assertEquals(17, sum(all, c -> c.subject().equals("power-systems") ? c.total() : 0));
    }

    @Test
    void twoHalvesMakeThePaper() {
        List<Cell> a = ApgclMix.half(false), b = ApgclMix.half(true);
        assertEquals(50, sum(a, Cell::total));
        assertEquals(50, sum(b, Cell::total));
        for (int i = 0; i < a.size(); i++) assertEquals(ApgclMix.CELLS.get(i).total(), a.get(i).total() + b.get(i).total());
        assertEquals(50, pick(pool(c -> c), true, 4).size());
    }

    @Test
    void aFullPoolGivesThePapersMix() {
        List<MockCandidate> mock = pick(pool(c -> c), false, 7);
        for (Cell cell : ApgclMix.CELLS) {
            List<MockCandidate> here = mock.stream().filter(c -> c.subject().equals(cell.subject()) && c.origin() == cell.origin()).toList();
            assertEquals(cell.easy(), count(here, c -> c.difficulty() == 1), cell.toString());
            assertEquals(cell.medium(), count(here, c -> c.difficulty() == 2), cell.toString());
            assertEquals(cell.hard(), count(here, c -> c.difficulty() == 3), cell.toString());
        }
        assertEquals("electric-circuits", mock.getFirst().subject());
        assertEquals("electromagnetic-fields", mock.getLast().subject());
    }

    @Test
    void onlyWhatLooksLikeAnApscQuestion() {
        MockCandidate c = q(1, "power-systems", 2, 1998, 1);
        assertTrue(c.likely());
        assertFalse(with(c, 0, 120, true, 0).likely(), "topic never asked");
        assertFalse(with(c, 5, 301, true, 0).likely(), "too long");
        assertFalse(with(c, 5, 120, false, 0).likely(), "not one of four");
        assertTrue(with(c, 5, 301, true, 1).likely(), "an APSC paper used it");
    }

    @Test
    void noFillerWhenLikelyOnesRunOut() {
        // Power Systems has 5 likely questions left: the mock is shorter, and the weak ones stay out
        List<MockCandidate> pool = new ArrayList<>(pool(c -> c.subject().equals("power-systems") && c.id() % 54 != 0 ? with(c, 5, 900, true, 0) : c));
        long likely = pool.stream().filter(c -> c.subject().equals("power-systems") && c.likely()).count();
        List<MockCandidate> mock = pick(pool, false, 2);
        assertEquals(83 + likely, mock.size());
        assertTrue(mock.stream().allMatch(MockCandidate::likely));
    }

    @Test
    void untriedFirstThenWrongLastTime() {
        List<MockCandidate> mock = pick(pool(c -> c.id() % 2 == 0 ? answered(c, true) : c.id() % 4 == 1 ? answered(c, false) : c), false, 3);
        assertEquals(100, mock.size());
        assertEquals(0, count(mock, c -> Boolean.TRUE.equals(c.lastCorrect())));
        MockCandidate c = q(1, "power-systems", 2, 1998, 1);
        assertTrue(ApgclMockPicker.rank(c, 1) < ApgclMockPicker.rank(answered(c, false), 1));
        assertTrue(ApgclMockPicker.rank(answered(c, false), 1) < ApgclMockPicker.rank(c, 2));
    }

    @Test
    void keepsTheLimitsOfAnApscPaper() {
        List<MockCandidate> mock = pick(pool(c -> new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear(), c.id() % 7 == 0,
            c.otherApsc(), c.topicPapers(), c.topicApgcl(), 2, c.difficulty(), 120, c.id() % 3 == 0, true, null)), false, 5);
        assertTrue(count(mock, MockCandidate::apgcl2023) <= ApgclMockPicker.MAX_FROM_APGCL_2023);
        assertTrue(count(mock, MockCandidate::figure) <= ApgclMockPicker.MAX_WITH_FIGURE);
        assertTrue(mock.stream().collect(Collectors.groupingBy(MockCandidate::topicId, Collectors.counting())).values().stream().allMatch(n -> n <= 2));
    }

    @Test
    void topicsThatComeBackAreAskedMore() {
        long often = 0, once = 0;
        for (int seed = 0; seed < 10; seed++) {
            List<MockCandidate> mock = pick(pool(c -> c), false, seed);
            often += count(mock, c -> c.topicPapers() == 5);
            once += count(mock, c -> c.topicPapers() == 1);
        }
        assertTrue(often > 2 * once, often + " and " + once);
    }

    @Test
    void generalStudiesByHisPriorities() {
        assertEquals(20, GsMix.PARTS.stream().mapToInt(GsMix.Part::full).sum());
        assertEquals(10, GsMix.PARTS.stream().mapToInt(GsMix.Part::half).sum());
        List<GsCandidate> pool = new ArrayList<>();
        int id = 1;
        Instant t0 = Instant.parse("2026-12-01T00:00:00Z");
        for (String chapter : List.of("emotional-intelligence", "reasoning", "english-grammar", "english-vocabulary", "assam-gk", "static-gk",
            "current-affairs-2026", "aptitude-arithmetic"))
            for (int i = 0; i < 40; i++) {
                boolean seen = chapter.startsWith("emotional") && i % 2 == 0;
                pool.add(new GsCandidate(id++, chapter, i % 2 == 0, i % 8 == 0, 1 + i % 3, seen ? i % 20 != 0 : null, seen ? t0.plusSeconds(i) : null));
            }
        Map<Integer, GsCandidate> byId = pool.stream().collect(Collectors.toMap(GsCandidate::id, c -> c));
        List<GsCandidate> gs = GsMix.pick(pool, false, new Random(1)).stream().map(byId::get).toList();
        assertEquals(20, gs.size());
        assertTrue(gs.stream().noneMatch(c -> c.chapter().startsWith("aptitude") || c.difficulty() == 3));
        assertEquals(4, gs.stream().filter(c -> c.chapter().startsWith("emotional") && c.past() && !c.untried()).count());
        assertTrue(gs.stream().filter(c -> c.chapter().equals("reasoning")).allMatch(c -> c.past() && c.difficulty() == 1));
        assertEquals(10, GsMix.pick(pool, true, new Random(1)).size());
    }

    private static MockCandidate answered(MockCandidate c, boolean right) {
        return new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear(), c.apgcl2023(), c.otherApsc(), c.topicPapers(), c.topicApgcl(),
            c.topicMost(), c.difficulty(), c.stemLength(), c.figure(), c.fourOptions(), right);
    }

    private static MockCandidate with(MockCandidate c, int topicPapers, int length, boolean fourOptions, int otherApsc) {
        return new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear() == null ? 1998 : c.gateYear(), false, otherApsc, topicPapers, 0,
            c.topicMost(), c.difficulty(), length, c.figure(), fourOptions, c.lastCorrect());
    }
}
