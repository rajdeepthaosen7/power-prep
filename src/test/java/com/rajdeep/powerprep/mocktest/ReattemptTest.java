package com.rajdeep.powerprep.mocktest;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyInt;
import static org.mockito.ArgumentMatchers.anyLong;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import com.rajdeep.powerprep.attempt.AttemptMode;
import com.rajdeep.powerprep.attempt.AttemptRecorder;
import com.rajdeep.powerprep.attempt.NewAttempt;
import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.ConflictException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import com.rajdeep.powerprep.question.AnswerReview;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.grading.AnswerGrader;
import com.rajdeep.powerprep.question.grading.AnswerGrading;
import com.rajdeep.powerprep.question.grading.AnswerKey;
import com.rajdeep.powerprep.question.grading.AnswerType;
import com.rajdeep.powerprep.question.grading.GivenAnswer;
import java.math.BigDecimal;
import java.time.Clock;
import java.time.Instant;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;

/** A question of a finished test solved again on its result page: a try of its own, never a change to the test. */
class ReattemptTest {
    private static final long USER = 1, ATTEMPT = 19;
    private static final int NUMERICAL = 7;

    /** Only the grader for options: asking for the numerical one would fail, so a pass shows it was graded as asked. */
    private static final AnswerGrader OPTIONS_ONLY = new AnswerGrader() {
        @Override public AnswerType type() { return AnswerType.MCQ; }
        @Override public boolean isCorrect(AnswerKey key, GivenAnswer answer) { return key.correctLabels().contains(answer.chosenLabels()); }
    };

    private final MockTestRepository tests = mock(MockTestRepository.class);
    private final QuestionBank bank = mock(QuestionBank.class);
    private final AttemptRecorder recorder = mock(AttemptRecorder.class);
    private final MockTestService service = new MockTestService(tests, bank,
        new AnswerGrading(List.of(OPTIONS_ONLY)), recorder, Clock.systemUTC());

    @BeforeEach
    void aMockWithOneNumericalAskedWithOptions() {
        status("SUBMITTED");
        when(tests.questionIds(5)).thenReturn(List.of(NUMERICAL));
        when(tests.questionsOf(5)).thenReturn(List.of(new StartedTest.QuestionRow(NUMERICAL, 1, "stem", "NAT",
            BigDecimal.TEN, BigDecimal.TEN, BigDecimal.ONE, null)));
        when(tests.optionsOf(5)).thenReturn(Map.of(NUMERICAL, List.of(new OptionRow(NUMERICAL, "A", "5", false), new OptionRow(NUMERICAL, "B", "10", true))));
        when(bank.review(NUMERICAL)).thenReturn(new AnswerReview("solution", BigDecimal.TEN, BigDecimal.TEN, "REVIEWED", List.of("B")));
        when(tests.revisits(ATTEMPT)).thenReturn(Map.of(NUMERICAL, new Revisit(1, 0)));
    }

    private void status(String status) {
        when(tests.attempt(ATTEMPT, USER)).thenReturn(Optional.of(new TestAttemptRow(ATTEMPT, USER, 5, status, Instant.now(), Instant.now(),
            BigDecimal.ONE, BigDecimal.TEN, 1, 2, 3, 4L, "TEST", "APSC")));
    }

    private static MockTestService.Answer pick(int question, String label, String sure) {
        return new MockTestService.Answer(question, label, null, null, 900, null, sure, null, null);
    }

    @Test
    void isGradedAsTheMockAskedItAndSavedOutsideTheMock() {
        Reattempt r = service.reattempt(USER, ATTEMPT, pick(NUMERICAL, "B", "GUESSED"));
        assertTrue(r.answer().correct());
        assertEquals(List.of("B"), r.answer().correctLabels());
        assertEquals(new Revisit(1, 0), r.revisit());
        ArgumentCaptor<NewAttempt> saved = ArgumentCaptor.forClass(NewAttempt.class);
        verify(recorder).record(saved.capture());
        assertNull(saved.getValue().testAttemptId());
        assertEquals(AttemptMode.REVISION, saved.getValue().mode());
        assertEquals("GUESSED", saved.getValue().selfMark().name());
        verify(tests, never()).saveScore(anyLong(), any(), any());
        assertFalse(service.reattempt(USER, ATTEMPT, pick(NUMERICAL, "A", "KNEW")).answer().correct());
    }

    @Test
    void onlyForAQuestionOfAFinishedTestAndWithAnAnswer() {
        assertThrows(BadRequestException.class, () -> service.reattempt(USER, ATTEMPT, pick(NUMERICAL, null, "KNEW")));
        assertThrows(NotFoundException.class, () -> service.reattempt(USER, ATTEMPT, pick(99, "A", "KNEW")));
        assertThrows(NotFoundException.class, () -> service.markRevisit(USER, ATTEMPT, 99, true));
        assertThrows(NotFoundException.class, () -> service.markRevisit(2, ATTEMPT, NUMERICAL, true));
        status("IN_PROGRESS");
        assertThrows(ConflictException.class, () -> service.reattempt(USER, ATTEMPT, pick(NUMERICAL, "B", "KNEW")));
        assertThrows(ConflictException.class, () -> service.markRevisit(USER, ATTEMPT, NUMERICAL, true));
        verify(recorder, never()).record(any());
        verify(tests, never()).addRead(anyLong(), anyInt());
    }

    @Test
    void theTickGoesOnAndOff() {
        service.markRevisit(USER, ATTEMPT, NUMERICAL, true);
        verify(tests).addRead(ATTEMPT, NUMERICAL);
        when(tests.revisits(ATTEMPT)).thenReturn(Map.of());
        assertEquals(Revisit.NONE, service.markRevisit(USER, ATTEMPT, NUMERICAL, false));
        verify(tests).clearRevisits(ATTEMPT, NUMERICAL);
    }
}
