package com.rajdeep.powerprep.studiedmock;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.studiedmock.SameQuestions.Text;
import java.time.Instant;
import java.util.List;
import java.util.Random;
import java.util.stream.IntStream;
import org.junit.jupiter.api.Test;

/** The texts are real pairs of the bank. */
class SameQuestionsTest {
    private static final Instant T0 = Instant.parse("2026-12-01T00:00:00Z");
    private static final String LATCH = "The typical ratio of latching current to holding current in a 20 A thyristor is\n";

    private static Text t(int id, boolean apsc, String stem, String options, String answer) { return new Text(id, apsc, stem, options, answer, null, null); }

    @Test
    void theSameQuestionWithItsOptionsInAnotherOrderIsACopyAndTheApscOneIsShown() {
        SameQuestions same = new SameQuestions(List.of(
            new Text(664, false, LATCH, "5.0\n2.0\n1.0\n0.5", "2.0", true, T0),
            new Text(5536, true, LATCH, "5.0\n0.5\n2.0\n1.0", "2.0", false, T0.plusSeconds(60)),
            t(9, true, "The typical ratio of holding current to latching current in a 20 A thyristor is", "5\n2\n1\n0.5", "0.5")));
        assertEquals(List.of(5536, 664), same.copiesOf(664));
        assertEquals(false, same.latest(664).lastCorrect());
        assertEquals(List.of(9), same.copiesOf(9));   // the other way round: another answer, so another question
        assertTrue(same.alike(9, 664));               // but not in the same mock
    }

    @Test
    void aChangedWordOrAnotherSpellingOfTheAnswerIsStillACopy() {
        SameQuestions same = new SameQuestions(List.of(
            t(1, false, "A three-phase, 33 kV oil circuit breaker is rated 1200 A, 2000 MVA, 3 s. The symmetrical breaking current is", "1200 A\n3600 A\n35 kA\n104.8 kA", "35 kA"),
            t(2, true, "A 3-phase, 33 kV oil circuit breaker is rated 1200 A, 2000 MVA, 3 s. The symmetrical breaking current is", "35 kA\n104 kA\n3.6 kA\n1200 A", "35 kA"),
            t(3, false, "The bridge method commonly used for finding mutual inductance is", "Heaviside Campbell bridge\nSchering bridge\nDe Sauty bridge\nWien bridge", "Heaviside Campbell bridge"),
            t(4, true, "The bridge method commonly used for finding mutual inductance is", "Heaviside-Campbell bridge\nSchering bridge\nDe Sauty bridge\nWien bridge", "Heaviside-Campbell bridge")));
        assertEquals(List.of(2, 1), same.copiesOf(1));
        assertEquals(List.of(4, 3), same.copiesOf(3));
    }

    @Test
    void shortCommonWordsAloneAreNoRepeat() {
        SameQuestions same = new SameQuestions(List.of(
            t(1, true, "Choose the correct spelling", "Accomodate\nAccommodate", "Accommodate"), t(2, true, "Choose the correct spelling", "Seperate\nSeparate", "Separate"),
            t(3, true, "In an HVDC system", "a\nb\nc\nd", "a"), t(4, true, "In an HVDC system", "a\nb\nc\nd", "a")));
        assertFalse(same.alike(1, 2));
        assertTrue(same.alike(3, 4));
    }

    @Test
    void aGsMockTakesOneOfTheCopiesAndFillsThePlace() {
        List<GsCandidate> pool = IntStream.rangeClosed(1, 40).mapToObj(i -> new GsCandidate(i, 1, "reasoning", i % 2 == 0, false, 1, 1, null, null, true)).toList();
        // 1 and 2, 3 and 4, ... are copies
        SameQuestions same = new SameQuestions(IntStream.rangeClosed(1, 40)
            .mapToObj(i -> t(i, i % 2 == 0, "Trains leave " + (i + 1) / 2 + " and " + (100 + (i + 1) / 2) + " minutes after " + (200 + (i + 1) / 2) + ". Which is late?", "p\nq", "p" + (i + 1) / 2)).toList());
        List<Integer> ids = GsMix.pick(pool, same, true, new Random(1)).get(0).questionIds();
        assertEquals(12, ids.size());
        assertTrue(ids.stream().allMatch(i -> i % 2 == 0), ids.toString());
    }

    @Test
    void copiesOfAnElectricalQuestionBecomeOneCandidate() {
        MockCandidate gate = new MockCandidate(664, "power-electronics", 7, 2012, false, 0, 3, 1, 2, 1, 80, false, true, true, false, T0, true);
        MockCandidate apsc = new MockCandidate(5536, "power-electronics", 7, null, false, 1, 3, 1, 2, 1, 80, false, true, true, null, null, true);
        SameQuestions same = new SameQuestions(List.of(new Text(664, false, LATCH, "5\n2", "2", false, T0), t(5536, true, LATCH, "2\n5", "2")));
        List<MockCandidate> one = MockCandidate.onePerQuestion(List.of(gate, apsc), same);
        assertEquals(1, one.size());
        assertEquals(List.of(5536, 2012, 1, false), List.of(one.get(0).id(), one.get(0).gateYear(), one.get(0).otherApsc(), one.get(0).lastCorrect()));
    }
}
