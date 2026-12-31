package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.GrowingMock.Candidate;
import com.rajdeep.powerprep.studiedmock.GrowingMock.Marked;
import java.time.Instant;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.Set;
import java.util.function.Predicate;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;

class GrowingMockPickerTest {
    /** Every chapter 16 questions, 1 and 2 marks by turns, aptitude 80. {@code knew}: the answers so far. */
    private static List<Candidate> pool(Set<Integer> used, Map<Integer, Boolean> knew) {
        List<Candidate> out = new ArrayList<>();
        GrowingMock.ALL.forEach(m -> m.chapters().forEach(k -> add(out, k, 16, used, knew)));
        add(out, "general-studies/reasoning", 80, used, knew);
        return out;
    }

    private static void add(List<Candidate> out, String key, int n, Set<Integer> used, Map<Integer, Boolean> knew) {
        String[] k = key.split("/");
        for (int i = 0; i < n; i++) {
            int id = out.size() + 1;
            out.add(new Candidate(id, k[0], k[1], key + "/" + i % 5, 1 + i % 2, used.contains(id), knew.get(id), Instant.EPOCH, true));
        }
    }

    private static Map<Integer, Candidate> byId(List<Candidate> pool) { return pool.stream().collect(Collectors.toMap(Candidate::id, c -> c)); }

    private static List<Marked> pick(int no, List<Candidate> pool, List<List<Integer>> linked, int seed) {
        return GrowingMockPicker.pick(GrowingMock.of(no), pool, linked, SameQuestions.NONE, new Random(seed)).stream().flatMap(s -> s.questions().stream()).toList();
    }

    @Test
    void everyChapterIsNewInOneMock() {
        List<String> all = GrowingMock.ALL.stream().flatMap(m -> m.chapters().stream()).toList();
        assertEquals(74 + 6, all.size());
        assertEquals(all.size(), new HashSet<>(all).size());
    }

    @Test
    void everyMockIsAWholeGatePaperWithEveryNewChapterAndFewOldMarks() {
        Set<Integer> used = new HashSet<>();
        Map<Integer, Boolean> knew = new HashMap<>();
        int[] old = {0, 10, 20, 20, 20, 20};
        for (GrowingMock mock : GrowingMock.ALL) {
            List<Candidate> pool = pool(used, knew);
            Map<Integer, Candidate> byId = byId(pool);
            List<Marked> all = pick(mock.no(), pool, List.of(), mock.no());
            assertEquals(65, all.size());
            assertEquals(65, all.stream().map(Marked::id).distinct().count());
            assertEquals(100, all.stream().mapToInt(Marked::marks).sum());
            assertEquals(85 - old[mock.no() - 1], marks(all, byId, c -> mock.chapters().contains(c.key())));
            assertEquals(old[mock.no() - 1], marks(all, byId, c -> mock.earlier().contains(c.key())));
            Set<String> came = all.stream().map(q -> byId.get(q.id()).key()).filter(mock.chapters()::contains).collect(Collectors.toSet());
            assertEquals(without(mock.chapters(), GrowingMock.QUICK_READ), without(came, GrowingMock.QUICK_READ));
            for (Marked q : all) {
                assertTrue(used.add(q.id()) || Boolean.FALSE.equals(knew.get(q.id())), "twice, and it was not wrong: " + q.id());
                knew.put(q.id(), q.id() % 3 != 0);
            }
        }
    }

    private static Set<String> without(Set<String> from, Set<String> what) { return from.stream().filter(k -> !what.contains(k)).collect(Collectors.toSet()); }

    /** One small topic of Bode and Nyquist among 200 other questions of its chapter. */
    @Test
    void aRepeatedIdeaComesInTheMockWhereItsChapterIsNew() {
        List<Candidate> pool = new ArrayList<>(pool(Set.of(), Map.of()));
        for (int i = 0; i < 200; i++) pool.add(new Candidate(5000 + i, "control-systems", "frequency-response", "big" + i % 40, 1 + i % 2, false, null, null, true));
        pool.add(new Candidate(9999, "control-systems", "frequency-response", "ct5-nyquist", 2, false, null, null, true));
        for (int seed = 0; seed < 20; seed++) assertTrue(pick(5, pool, List.of(), seed).stream().anyMatch(q -> q.id() == 9999));
        assertEquals(26, RepeatedIdea.ALL.size());
    }

    @Test
    void newQuestionsComeFirstAndTheOldPartStartsWithTheWrongOnes() {
        Map<Integer, Boolean> knew = new HashMap<>();
        for (Candidate c : pool(Set.of(), knew)) if (c.id() % 16 < 6) knew.put(c.id(), c.id() % 16 < 3);
        List<Candidate> pool = pool(Set.of(), knew);
        Map<Integer, Candidate> byId = byId(pool);
        List<Candidate> all = pick(3, pool, List.of(), 1).stream().map(q -> byId.get(q.id())).toList();
        Set<String> earlier = GrowingMock.of(3).earlier();
        assertEquals(7, all.stream().filter(c -> earlier.contains(c.key()) && Boolean.FALSE.equals(c.knew())).count());
        assertEquals(7, all.stream().filter(c -> c.knew() != null).count());
    }

    /** 5 topics a chapter, each with questions of both marks. */
    @Test
    void theQuestionsOfAChapterAreSpreadOverItsTopics() {
        List<Candidate> pool = pool(Set.of(), Map.of());
        Map<Integer, Candidate> byId = byId(pool);
        for (int seed = 0; seed < 20; seed++) {
            Map<String, Map<String, Long>> topics = pick(1, pool, List.of(), seed).stream().map(q -> byId.get(q.id()))
                .collect(Collectors.groupingBy(Candidate::key, Collectors.groupingBy(Candidate::topic, Collectors.counting())));
            topics.values().forEach(t -> assertEquals(Math.min(5, t.values().stream().mapToLong(n -> n).sum()), t.size(), t.toString()));
        }
    }

    /** Magnetic circuits: topics A and B have both marks, C (one question) only 2 marks. All three come in every mock 1. */
    @Test
    void aTopicWithOnlyTwoMarkQuestionsIsNotMissed() {
        List<Candidate> pool = pool(Set.of(), Map.of()).stream().map(c -> !c.chapter().equals("magnetic-basics") ? c
            : new Candidate(c.id(), c.subject(), c.chapter(), c.id() % 16 == 2 ? "C" : c.id() % 16 < 9 ? "A" : "B", c.id() % 16 == 2 ? 2 : c.marks(), false, null, null, true)).toList();
        Map<Integer, Candidate> byId = byId(pool);
        for (int seed = 0; seed < 20; seed++) {
            List<Marked> all = pick(1, pool, List.of(), seed);
            assertEquals(100, all.stream().mapToInt(Marked::marks).sum());
            assertEquals(3, all.stream().map(q -> byId.get(q.id())).filter(c -> c.chapter().equals("magnetic-basics")).map(Candidate::topic).distinct().count());
        }
    }

    @Test
    void linkedQuestionsComeTogetherOrNotAtAll() {
        List<Candidate> pool = pool(Set.of(), Map.of());
        // every chapter's 2nd and 4th question (2 marks both), and one of a first with a later chapter, which has to wait
        List<List<Integer>> linked = new ArrayList<>();
        for (int i = 0; i < pool.size() - 80; i += 16) linked.add(List.of(pool.get(i + 1).id(), pool.get(i + 3).id()));
        String later = GrowingMock.of(6).chapters().iterator().next();
        List<Integer> waits = List.of(1, pool.stream().filter(c -> c.key().equals(later)).findFirst().orElseThrow().id());
        linked.add(waits);
        int together = 0;
        for (int seed = 0; seed < 20; seed++) {
            List<Marked> all = pick(1, pool, linked, seed);
            assertEquals(100, all.stream().mapToInt(Marked::marks).sum());
            List<Integer> ids = all.stream().map(Marked::id).toList();
            assertFalse(ids.contains(1));
            for (List<Integer> pair : linked) {
                int at = ids.indexOf(pair.get(0));
                assertEquals(at < 0 ? -1 : at + 1, ids.indexOf(pair.get(1)));
                if (at >= 0) together++;
            }
        }
        assertTrue(together > 0);
    }

    private static int marks(List<Marked> all, Map<Integer, Candidate> byId, Predicate<Candidate> of) {
        return all.stream().filter(q -> of.test(byId.get(q.id()))).mapToInt(Marked::marks).sum();
    }
}
