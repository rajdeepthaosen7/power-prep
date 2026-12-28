package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.LinkedQuestions.Part;
import com.rajdeep.powerprep.studiedmock.SameQuestions.Text;
import java.time.Duration;
import java.time.Instant;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Random;
import java.util.stream.IntStream;
import org.junit.jupiter.api.Test;

/** Owner, 28 Dec 2026: "the second question from that linked question is only given in mock". */
class LinkedQuestionsTest {
    private static final Instant NOW = Instant.parse("2026-12-29T02:00:00Z");
    private static final LinkedQuestions PAIR = new LinkedQuestions(List.of(new Part(12, "a", 2), new Part(11, "a", 1), new Part(21, "b", 1), new Part(22, "b", 2)));

    @Test
    void partsComeSideBySideInTheOrderOfThePaper() {
        assertEquals(List.of(1, 11, 12, 2, 22), PAIR.sideBySide(List.of(1, 12, 2, 11, 22)));   // 21 was not asked for
        assertEquals(List.of(11, 12), PAIR.setOf(12));
        assertEquals(List.of(5), PAIR.setOf(5));
    }

    @Test
    void aSetComesOnlyWholeAndWhenItFits() {
        assertEquals(List.of(1, 11, 12), PAIR.first(List.of(1, 12, 11, 2), 3));
        assertEquals(List.of(1, 2), PAIR.first(List.of(1, 12, 11, 2), 2));    // no room for two
        assertEquals(List.of(1, 2), PAIR.first(List.of(1, 21, 2), 5));        // its other part is not there
    }

    private static Text part(int id, boolean apsc, String set, Integer part, Integer size, String answer) {
        return new Text(id, apsc, "The inverter feeds a star load of 20 ohm from 300 V dc, question " + answer, "p\nq", answer, null, null, set, part, size);
    }

    @Test
    void partsAreNoCopiesAndAnApscCopyTakesThePlaceOfItsPart() {
        SameQuestions same = new SameQuestions(List.of(part(1, false, "a", 1, 2, "x"), part(2, false, "a", 2, 2, "x"), part(3, false, "b", 1, 2, "z"),
            new Text(9, true, "Another question about something else entirely", "p\nq", "p", null, null)));
        assertEquals(List.of(1, 2), same.partsOf(2));
        assertEquals(List.of(1), same.copiesOf(1));
        assertFalse(same.alike(1, 2));
        assertEquals(List.of(), same.partsOf(3));   // its second part is not in the pool: leave it out
        assertEquals(List.of(9), same.partsOf(9));
        SameQuestions apsc = new SameQuestions(List.of(part(1, false, "a", 1, 2, "x"), part(2, false, "a", 2, 2, "y"),
            new Text(7, true, part(2, false, "a", 2, 2, "y").stem(), "p\nq", "y", null, null)));
        assertEquals(List.of(1, 7), apsc.partsOf(7));
        assertEquals(List.of(1, 7), apsc.partsOf(1));
        assertEquals(List.of(1, 2), apsc.partsOf(2));
    }

    /** Every third question of the pool is the first of a pair with the next one, half of them seen before. */
    @Test
    void theApgclMockHasBothPartsOrNoneAndKeepsItsSize() {
        List<MockCandidate> pool = new ArrayList<>();
        List<Text> texts = new ArrayList<>();
        int id = 1, topic = 0;
        for (String subject : ApgclMix.CELLS.stream().map(ApgclMix.Cell::subject).distinct().toList())
            for (Integer year : new Integer[] {1998, 2015, null}) for (int level = 1; level <= 3; level++) for (int i = 0; i < 30; i++, id++) {
                Boolean last = i / 3 % 3 == 0 ? null : i / 3 % 3 == 1;
                pool.add(new MockCandidate(id, subject, topic + i % 10, year, false, 0, 5, 3, 5, level, 120, i % 10 == 0, true, true,
                    last, last == null ? null : NOW.minus(Duration.ofDays(4)), true));
                String set = i % 3 < 2 ? "s" + (id - i % 3) : null;
                texts.add(new Text(id, false, "Question number " + id + " asks for value " + id * 7 + " of thing " + id * 13, "p\nq", "p" + id, null, null,
                    set, set == null ? null : i % 3 + 1, set == null ? null : 2));
                if (i == 29) topic += 10;
            }
        SameQuestions same = new SameQuestions(texts);
        int pairs = 0;
        for (boolean half : new boolean[] {false, true}) for (int seed = 0; seed < 10; seed++) {
            List<Integer> ids = ApgclMockPicker.pick(pool, same, half, NOW, new Random(seed));
            assertEquals(half ? 50 : 100, ids.size());
            assertEquals(ids.size(), new HashSet<>(ids).size());
            for (int at = 0; at < ids.size(); at++) {
                List<Integer> set = same.partsOf(ids.get(at));
                if (set.size() == 1) continue;
                int first = at - set.indexOf(ids.get(at));
                assertTrue(first >= 0 && first + 2 <= ids.size() && ids.subList(first, first + 2).equals(set), "together: " + set + " in " + ids);
                pairs++;
            }
        }
        assertTrue(pairs > 40, "pairs do come: " + pairs);
    }

    @Test
    void aPassageComesWholeInAFullGsMockAndNeverInAHalfOne() {
        List<GsCandidate> pool = new ArrayList<>();
        List<Text> texts = new ArrayList<>();
        String[] chapters = {"english-grammar", "english-vocabulary", "reasoning", "aptitude-arithmetic", "emotional-intelligence", "static-gk", "assam-gk"};
        int id = 1;
        for (String chapter : chapters) for (int i = 0; i < 26; i++, id++) {
            boolean blank = chapter.equals("english-grammar") && i < 8;
            pool.add(new GsCandidate(id, blank ? 99 : id % 7, chapter, true, false, blank ? 9 : 1, 1, null, null, true));
            texts.add(new Text(id, true, blank ? "Choose the word that fits the blank of this long passage about folklore" : "Question " + id + " of value " + id * 11 + " or " + id * 17,
                "p\nq", "p" + id, null, null, blank ? "p" : null, blank ? i + 1 : null, blank ? 8 : null));
        }
        SameQuestions same = new SameQuestions(texts);
        List<Integer> passage = IntStream.rangeClosed(1, 8).boxed().toList();
        int whole = 0;
        for (int seed = 0; seed < 10; seed++) {
            List<Integer> full = GsMix.pick(pool, same, false, new Random(seed)).get(0).questionIds();
            assertEquals(25, full.size());
            long blanks = full.stream().filter(passage::contains).count();
            assertTrue(blanks == 0 || blanks == 8 && full.subList(full.indexOf(1), full.indexOf(1) + 8).equals(passage), full.toString());
            if (blanks == 8) whole++;
            List<Integer> half = GsMix.pick(pool, same, true, new Random(seed)).get(0).questionIds();
            assertEquals(13, half.size());
            assertTrue(half.stream().noneMatch(passage::contains));
        }
        assertTrue(whole > 0);
    }
}
