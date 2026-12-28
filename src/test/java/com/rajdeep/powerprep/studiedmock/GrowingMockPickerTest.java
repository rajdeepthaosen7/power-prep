package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.GrowingMock.Candidate;
import com.rajdeep.powerprep.studiedmock.GrowingMock.Marked;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.Set;
import java.util.function.Predicate;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;

class GrowingMockPickerTest {
    /** Each electrical subject 90 questions in 3 chapters (60, 24 and 6), each maths chapter 30, aptitude 80. */
    private static List<Candidate> pool(Set<Integer> used, Predicate<Integer> seen) {
        List<Candidate> out = new ArrayList<>();
        GrowingMock.ALL.forEach(m -> {
            m.subjects().stream().sorted().forEach(s -> { add(out, s, "big", 60, used, seen); add(out, s, "middle", 24, used, seen); add(out, s, "small", 6, used, seen); });
            add(out, "engineering-maths", m.maths(), 30, used, seen);
        });
        add(out, "general-studies", "reasoning", 80, used, seen);
        return out;
    }

    private static void add(List<Candidate> out, String subject, String chapter, int n, Set<Integer> used, Predicate<Integer> seen) {
        for (int i = 0; i < n; i++) {
            int id = out.size() + 1;
            out.add(new Candidate(id, subject, chapter, 1 + i % 2, used.contains(id), seen.test(id) ? id % 3 == 0 : null, null, true));
        }
    }

    @Test
    void everyMockIsAWholeGatePaperOfNewAndEarlierPartsAndNothingComesTwice() {
        Set<Integer> used = new HashSet<>();
        for (GrowingMock mock : GrowingMock.ALL) {
            Map<Integer, Candidate> byId = pool(used, id -> false).stream().collect(Collectors.toMap(Candidate::id, c -> c));
            List<GrowingMock.Section> sections = GrowingMockPicker.pick(mock, List.copyOf(byId.values()), SameQuestions.NONE, new Random(mock.no()));
            List<Marked> all = sections.stream().flatMap(s -> s.questions().stream()).toList();
            assertEquals(65, all.size());
            assertEquals(100, all.stream().mapToInt(Marked::marks).sum());
            assertEquals(10, sections.get(0).questions().size());
            all.forEach(q -> assertTrue(used.add(q.id()), "twice: " + q.id()));
            int fresh = marks(all, byId, c -> mock.subjects().contains(c.subject())), before = marks(all, byId, c -> mock.earlierSubjects().contains(c.subject()));
            assertEquals(mock.no() == 1 ? 72 : 36, fresh);
            assertEquals(mock.no() == 1 ? 0 : 36, before);
            assertEquals(mock.no() == 1 ? 13 : 7, marks(all, byId, c -> c.chapter().equals(mock.maths())));
            for (String s : mock.earlierSubjects()) assertTrue(all.stream().anyMatch(q -> byId.get(q.id()).subject().equals(s)), mock.no() + " has no " + s);
            for (String s : mock.subjects()) assertEquals(3, all.stream().map(q -> byId.get(q.id())).filter(c -> c.subject().equals(s)).map(Candidate::chapter).distinct().count());
        }
    }

    @Test
    void unseenQuestionsComeFirst() {
        Map<Integer, Candidate> byId = pool(Set.of(), id -> id % 4 != 0 && id % 4 != 3).stream().collect(Collectors.toMap(Candidate::id, c -> c));
        List<Marked> all = GrowingMockPicker.pick(GrowingMock.of(3), List.copyOf(byId.values()), SameQuestions.NONE, new Random(1)).stream()
            .flatMap(s -> s.questions().stream()).toList();
        long seen = all.stream().filter(q -> byId.get(q.id()).knew() != null).count();
        assertTrue(seen <= 8, seen + " seen ones although there are enough new ones");
    }

    private static int marks(List<Marked> all, Map<Integer, Candidate> byId, Predicate<Candidate> of) {
        return all.stream().filter(q -> of.test(byId.get(q.id()))).mapToInt(Marked::marks).sum();
    }
}
