package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.ApgclMix.Cell;
import com.rajdeep.powerprep.studiedmock.ApgclMix.Origin;
import java.time.Duration;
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
    private static final Instant NOW = Instant.parse("2026-12-26T05:30:00Z");

    private static MockCandidate q(int id, String subject, int topic, Integer year, int level) {
        // even topics came in 5 APSC papers and 3 times in APGCL 2023; odd ones in 1 paper
        return new MockCandidate(id, subject, topic, year, false, year == null ? 1 : 0, topic % 2 == 0 ? 5 : 1, topic % 2 == 0 ? 3 : 0,
            5, level, 120, false, true, true, null, null, true);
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
        List<Integer> ids = ApgclMockPicker.pick(pool, SameQuestions.NONE, half, NOW, new Random(seed));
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

    /** A third of the pool each: new, wrong {@code days} ago, right {@code days} ago (the smaller the id, the older). */
    private static List<MockCandidate> thirds(int days) {
        return pool(c -> c.id() % 3 == 0 ? c : seen(c, c.id() % 3 == 1, NOW.minus(Duration.ofDays(days)).plusSeconds(c.id())));
    }

    @Test
    void eightyNewTenWeakTenRight() {
        for (boolean half : new boolean[] {false, true}) for (int seed = 0; seed < 8; seed++) {
            List<MockCandidate> mock = pick(thirds(5), half, seed);
            int part = half ? 2 : 1;
            assertEquals(100 / part, mock.size());
            assertEquals(80 / part, count(mock, MockCandidate::unseen));
            assertEquals(10 / part, count(mock, c -> c.weak(NOW)));
            assertEquals(10 / part, count(mock, c -> c.known(NOW)));
        }
        List<MockCandidate> mock = pick(thirds(5), false, 1);   // the mix of the paper stays
        for (Cell cell : ApgclMix.CELLS)
            assertEquals(cell.total(), count(mock, c -> c.subject().equals(cell.subject()) && c.origin() == cell.origin()), cell.toString());
        assertTrue(mock.stream().filter(c -> !c.unseen()).collect(Collectors.groupingBy(MockCandidate::subject, Collectors.counting()))
            .entrySet().stream().allMatch(e -> e.getValue() <= Math.ceil(0.35 * sum(ApgclMix.CELLS, c -> c.subject().equals(e.getKey()) ? c.total() : 0))));
    }

    @Test
    void theOldestRightOnesComeBackFirst() {
        List<MockCandidate> pool = pool(c -> c.id() % 2 == 0 ? c : seen(c, true, NOW.minus(Duration.ofDays(c.id() % 4 == 1 ? 20 : 3))));
        assertEquals(10, count(pick(pool, false, 6), c -> !c.unseen() && c.lastAt().isBefore(NOW.minus(Duration.ofDays(19)))));
    }

    @Test
    void explainedOnesFirstAmongEquals() {
        // half of every kind has only a short solution: none of them is needed
        UnaryOperator<MockCandidate> half = c -> c.id() / 3 % 2 == 0 ? c : shortSolution(c);
        for (boolean halfMock : new boolean[] {false, true}) {
            assertEquals(halfMock ? 50 : 100, count(pick(pool(half), halfMock, 4), MockCandidate::explained));
            List<MockCandidate> mock = pick(thirds(5).stream().map(half).toList(), halfMock, 4);
            assertEquals(halfMock ? 10 : 20, count(mock, c -> !c.unseen() && c.explained()));
            assertEquals(halfMock ? 40 : 80, count(mock, MockCandidate::unseen));
        }
        // a short one still fills a place that no other can
        assertEquals(100, pick(pool(ApgclMockPickerTest::shortSolution), false, 4).size());
        // the level and the mark come before it
        assertEquals(100, count(pick(pool(c -> c.id() % 2 == 0 ? shortSolution(c) : twoMarks(c)), false, 3), MockCandidate::oneMark));
    }

    @Test
    void newOnesFillInWhenNothingIsADayOld() {
        assertEquals(100, count(pick(pool(c -> c), false, 3), MockCandidate::unseen));
        assertEquals(100, count(pick(thirds(0), false, 3), MockCandidate::unseen));   // all seen today
    }

    @Test
    void nothingNewLeft() {
        List<MockCandidate> mock = pick(pool(c -> seen(c, c.id() % 2 == 0, NOW.minus(Duration.ofDays(3)))), false, 3);
        assertEquals(100, mock.size());
        assertTrue(count(mock, c -> c.weak(NOW)) > 85, "the weak ones fill the empty places");
    }

    @Test
    void oneMarkAndApscQuestionsBeforeOtherNewOnes() {
        assertEquals(100, count(pick(pool(c -> c.id() % 2 == 0 ? c : twoMarks(c)), false, 3), MockCandidate::oneMark));
        MockCandidate c = q(1, "power-systems", 2, 1998, 1);
        assertTrue(ApgclMockPicker.rank(twoMarks(c), 1) < ApgclMockPicker.rank(c, 2));
        assertTrue(ApgclMockPicker.rank(c, 2) < ApgclMockPicker.rank(seen(c, false, NOW), 1));
    }

    @Test
    void copiesShareTheLatestTry() {
        MockCandidate a = seen(q(1, "power-systems", 2, 1998, 1), true, NOW.minus(Duration.ofDays(9))), b = seen(q(2, "power-systems", 2, null, 1), false, NOW.minus(Duration.ofDays(2)));
        SameQuestions same = new SameQuestions(List.of(
            new SameQuestions.Text(1, false, "The skin effect in a long round conductor depends on supply frequency", "yes\nno", "yes", null, null),
            new SameQuestions.Text(2, true, "The skin effect in a long round conductor depends on supply frequency", "yes\nno", "yes", null, null)));
        List<MockCandidate> one = MockCandidate.onePerQuestion(List.of(a, b), same);
        assertEquals(1, one.size());
        assertEquals(2, one.getFirst().id());
        assertTrue(one.getFirst().weak(NOW));
    }

    @Test
    void keepsTheLimitsOfAnApscPaper() {
        List<MockCandidate> mock = pick(pool(c -> new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear(), c.id() % 7 == 0,
            c.otherApsc(), c.topicPapers(), c.topicApgcl(), 2, c.difficulty(), 120, c.id() % 3 == 0, true, true, null, null, true)), false, 5);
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

    private static MockCandidate seen(MockCandidate c, boolean right, Instant at) {
        return new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear(), c.apgcl2023(), c.otherApsc(), c.topicPapers(), c.topicApgcl(),
            c.topicMost(), c.difficulty(), c.stemLength(), c.figure(), c.fourOptions(), c.oneMark(), right, at, c.explained());
    }

    private static MockCandidate shortSolution(MockCandidate c) {
        return new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear(), c.apgcl2023(), c.otherApsc(), c.topicPapers(), c.topicApgcl(),
            c.topicMost(), c.difficulty(), c.stemLength(), c.figure(), c.fourOptions(), c.oneMark(), c.lastCorrect(), c.lastAt(), false);
    }

    private static MockCandidate twoMarks(MockCandidate c) {
        return new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear(), c.apgcl2023(), c.otherApsc(), c.topicPapers(), c.topicApgcl(),
            c.topicMost(), c.difficulty(), c.stemLength(), c.figure(), c.fourOptions(), false, c.lastCorrect(), c.lastAt(), c.explained());
    }

    private static MockCandidate with(MockCandidate c, int topicPapers, int length, boolean fourOptions, int otherApsc) {
        return new MockCandidate(c.id(), c.subject(), c.topicId(), c.gateYear() == null ? 1998 : c.gateYear(), false, otherApsc, topicPapers, 0,
            c.topicMost(), c.difficulty(), length, c.figure(), fourOptions, true, c.lastCorrect(), c.lastAt(), c.explained());
    }
}
