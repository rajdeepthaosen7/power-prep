package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.StudiedMockRepository.Section;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.Set;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;

class GsMixTest {
    private static final Instant T0 = Instant.parse("2026-12-01T00:00:00Z");
    private static final List<String> CHAPTERS = List.of("emotional-intelligence", "reasoning", "english-grammar", "english-vocabulary",
        "assam-gk", "static-gk", "aptitude-arithmetic");

    /** {@code perChapter} questions a chapter, three levels, topics asked 0 to 3 times; every emotional intelligence one tried. */
    private static List<GsCandidate> pool(int perChapter) {
        List<GsCandidate> pool = new ArrayList<>();
        int id = 1;
        for (String chapter : CHAPTERS)
            for (int i = 0; i < perChapter; i++) {
                boolean seen = chapter.startsWith("emotional");
                pool.add(new GsCandidate(id++, CHAPTERS.indexOf(chapter) * 10 + i % 4, chapter, i % 3 != 0, false, i % 4, 1 + i % 3,
                    seen ? i % 5 != 0 : null, seen ? T0.plusSeconds(i) : null, i % 2 == 0));
            }
        return pool;
    }

    private static GsCandidate q(int id, boolean apsc, boolean kept, int topicAsked, Boolean correct, int day) {
        return new GsCandidate(id, topicAsked, "reasoning", apsc, kept, topicAsked, 1, correct, correct == null ? null : T0.plusSeconds(86_400L * day), true);
    }

    private static Set<Integer> ids(List<Section> sections) {
        return sections.stream().flatMap(s -> s.questionIds().stream()).collect(Collectors.toSet());
    }

    @Test
    void fourEqualPartsAsInTheApgclPaper() {
        List<Section> full = GsMix.pick(pool(60), SameQuestions.NONE, false, new Random(1)), half = GsMix.pick(pool(60), SameQuestions.NONE, true, new Random(1));
        assertEquals(List.of("English", "Aptitude and reasoning", "Emotional intelligence", "GK"), full.stream().map(Section::name).toList());
        full.forEach(s -> assertEquals(25, s.questionIds().size(), s.name()));
        assertEquals(List.of(13, 12, 13, 12), half.stream().map(s -> s.questionIds().size()).toList());
        assertEquals(100, ids(full).size());
        assertEquals(List.of(100, 50), List.of(GsMix.size(false), GsMix.size(true)));
    }

    @Test
    void nothingHardAndOnlyAFewNumericalOnes() {
        Map<Integer, GsCandidate> byId = pool(60).stream().collect(Collectors.toMap(GsCandidate::id, c -> c));
        List<GsCandidate> gs = ids(GsMix.pick(pool(60), SameQuestions.NONE, true, new Random(3))).stream().map(byId::get).toList();
        assertTrue(gs.stream().noneMatch(c -> c.difficulty() == 3));
        assertEquals(3, gs.stream().filter(c -> c.chapter().startsWith("aptitude")).count());
    }

    @Test
    void newAndWrongOnesFirstThenTheOldestAnswers() {
        List<GsCandidate> pool = new ArrayList<>();
        for (int i = 1; i <= 3; i++) pool.add(q(i, true, false, 5, null, 0));     // new, APSC
        for (int i = 4; i <= 6; i++) pool.add(q(i, true, false, 5, false, 1));    // wrong last time
        for (int i = 7; i <= 9; i++) pool.add(q(i, false, false, 5, null, 0));    // new, GATE
        for (int i = 10; i <= 11; i++) pool.add(q(i, true, false, 0, null, 0));   // new, on a topic APGCL and AEGCL did not ask
        for (int i = 12; i <= 15; i++) pool.add(q(i, true, false, 5, true, i));   // right: the oldest answer first
        for (int i = 16; i <= 20; i++) pool.add(q(i, true, true, 5, null, 0));    // of the real paper, not sat yet
        assertEquals(Set.of(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12), ids(GsMix.pick(pool, SameQuestions.NONE, true, new Random(2))));
        assertEquals(20, ids(GsMix.pick(pool, SameQuestions.NONE, false, new Random(2))).size());     // the kept ones only when nothing else is left
    }

    @Test
    void aShortChapterGivesItsPlacesToTheOtherOneAndTheRestStayEmpty() {
        List<GsCandidate> pool = pool(60).stream().filter(c -> !c.chapter().equals("assam-gk") && !c.chapter().startsWith("english")).toList();
        List<Section> full = GsMix.pick(pool, SameQuestions.NONE, false, new Random(4));
        assertEquals(List.of("Aptitude and reasoning", "Emotional intelligence", "GK"), full.stream().map(Section::name).toList());
        assertEquals(List.of(25, 25, 25), full.stream().map(s -> s.questionIds().size()).toList());
        assertTrue(ids(GsMix.pick(pool(12), SameQuestions.NONE, false, new Random(4))).size() < 100);
    }
}
