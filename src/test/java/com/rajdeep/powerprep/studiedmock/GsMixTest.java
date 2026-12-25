package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.StudiedMockRepository.Section;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;

class GsMixTest {
    private static final Instant T0 = Instant.parse("2026-12-01T00:00:00Z");
    private static final List<String> CHAPTERS = List.of("emotional-intelligence", "reasoning", "english-grammar", "english-vocabulary",
        "assam-gk", "static-gk", "current-affairs-2026", "aptitude-arithmetic");

    /** 60 questions a chapter: half past, three levels, topics asked 0 to 3 times; every past emotional intelligence one seen. */
    private static List<GsCandidate> pool() {
        List<GsCandidate> pool = new ArrayList<>();
        int id = 1;
        for (String chapter : CHAPTERS)
            for (int i = 0; i < 60; i++) {
                boolean past = i % 2 == 0, seen = chapter.startsWith("emotional") && past;
                boolean news = chapter.startsWith("current") || chapter.equals("assam-gk") && i % 5 == 1;
                pool.add(new GsCandidate(id++, CHAPTERS.indexOf(chapter) * 10 + i % 4, chapter, past && !news, i % 8 == 0, i % 4, news, 1 + i % 3,
                    seen ? i % 20 != 0 : null, seen ? T0.plusSeconds(i) : null));
            }
        return pool;
    }

    private static int size(List<Section> sections, String name) {
        return sections.stream().filter(s -> s.name().equals(name)).mapToInt(s -> s.questionIds().size()).sum();
    }

    @Test
    void fourEqualPartsAsInTheApgclPaper() {
        List<Section> full = GsMix.pick(pool(), false, new Random(1)), half = GsMix.pick(pool(), true, new Random(1));
        assertEquals(List.of("English", "Aptitude and reasoning", "Emotional intelligence", "GK"), full.stream().map(Section::name).toList());
        full.forEach(s -> assertEquals(25, s.questionIds().size(), s.name()));
        assertEquals(List.of(13, 12, 13, 12), half.stream().map(s -> s.questionIds().size()).toList());
        assertEquals(100, full.stream().flatMap(s -> s.questionIds().stream()).distinct().count());
    }

    @Test
    void nothingHardAndPastEmotionalIntelligenceComesBack() {
        Map<Integer, GsCandidate> byId = pool().stream().collect(Collectors.toMap(GsCandidate::id, c -> c));
        List<GsCandidate> gs = GsMix.pick(pool(), true, new Random(3)).stream().flatMap(s -> s.questionIds().stream()).map(byId::get).toList();
        assertTrue(gs.stream().noneMatch(c -> c.difficulty() == 3));
        assertEquals(7, gs.stream().filter(c -> c.chapter().startsWith("emotional") && c.past() && !c.untried()).count());
        assertEquals(3, gs.stream().filter(c -> c.chapter().startsWith("aptitude")).count());
        assertEquals(3, gs.stream().filter(GsCandidate::news).count());
    }

    @Test
    void topicsApscAskedAndWrongAnswersBeforeTheRest() {
        List<GsCandidate> pool = new ArrayList<>();
        for (int i = 1; i <= 10; i++) pool.add(new GsCandidate(i, 1, "reasoning", false, false, 0, false, 1, null, null));   // topic never asked
        for (int i = 11; i <= 12; i++) pool.add(new GsCandidate(i, 2, "reasoning", false, false, 5, false, 1, null, null));
        pool.add(new GsCandidate(13, 2, "reasoning", false, false, 5, false, 1, false, T0));                                 // wrong last time
        pool.add(new GsCandidate(14, 2, "reasoning", false, false, 5, false, 1, true, T0));                                  // right: comes last
        List<Section> half = GsMix.pick(pool, true, new Random(2));
        assertEquals(4, size(half, GsMix.APTITUDE));
        List<Integer> ids = half.get(0).questionIds();
        assertTrue(ids.containsAll(List.of(11, 12, 13)) && !ids.contains(14), ids.toString());
    }
}
