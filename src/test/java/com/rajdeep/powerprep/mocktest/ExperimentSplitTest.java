package com.rajdeep.powerprep.mocktest;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import com.rajdeep.powerprep.mocktest.ExperimentAnswer.Part;
import com.rajdeep.powerprep.mocktest.ScoredAnswer.Outcome;
import com.rajdeep.powerprep.question.grading.AnswerType;
import java.math.BigDecimal;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The score of a mock split into knowledge, options cut and pure guess. */
class ExperimentSplitTest {
    private static ExperimentSplit.Final q(int id, Outcome o) {
        return new ExperimentSplit.Final(id, new ScoredAnswer(AnswerType.MCQ, BigDecimal.ONE, o));
    }

    private static TestScore apsc(List<ScoredAnswer> answers) {
        int[] n = new int[3];
        answers.forEach(a -> n[a.outcome().ordinal()]++);
        return TestScore.of(BigDecimal.ONE, new BigDecimal("0.25"), n[0], n[1], n[2]);
    }

    @Test
    void thePartsAddUpToTheTotal() {
        List<ExperimentSplit.Final> all = List.of(q(1, Outcome.CORRECT), q(2, Outcome.WRONG), q(3, Outcome.CORRECT), q(4, Outcome.CORRECT),
            q(5, Outcome.WRONG), q(6, Outcome.WRONG), q(7, Outcome.CORRECT), q(8, Outcome.SKIPPED), q(9, Outcome.SKIPPED));
        ExperimentSplit s = ExperimentSplit.of(all, List.of(new ExperimentAnswer(3, Part.CUT, null), new ExperimentAnswer(4, Part.CUT, null),
            new ExperimentAnswer(5, Part.CUT, null), new ExperimentAnswer(6, Part.GUESS, null),
            new ExperimentAnswer(7, Part.GUESS, false),    // wrong before, changed to the right one
            new ExperimentAnswer(8, Part.CUT, true)),      // right before, cleared
            ExperimentSplitTest::apsc);
        assertEquals(new ExperimentSplit.Part(2, 2, new BigDecimal("1.50")), s.knowledge());   // 1 and 8 right, 2 and 7 wrong
        assertEquals(new ExperimentSplit.Part(2, 1, new BigDecimal("1.75")), s.cut());
        assertEquals(new ExperimentSplit.Part(0, 1, new BigDecimal("-0.25")), s.guess());
        assertEquals(new ExperimentSplit.Changed(2, new BigDecimal("0.25")), s.changed());     // +1.25 and -1
        BigDecimal total = apsc(all.stream().map(ExperimentSplit.Final::answer).toList()).score();
        assertEquals(total, s.knowledge().score().add(s.cut().score()).add(s.guess().score()).add(s.changed().score()));
    }

    @Test
    void nothingWhenTheSwitchWasOff() {
        assertNull(ExperimentSplit.of(List.of(q(1, Outcome.CORRECT)), List.of(), ExperimentSplitTest::apsc));
    }

    @Test
    void anUnknownPartNeverStopsASubmit() {
        assertEquals(Part.CUT, Part.parseOrNull("odd"));
        assertEquals(Part.GUESS, Part.parseOrNull("guess"));
        assertNull(Part.parseOrNull(" "));
    }
}
