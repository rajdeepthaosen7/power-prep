package com.rajdeep.powerprep.mocktest;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import com.rajdeep.powerprep.attempt.AttemptRecorder;
import com.rajdeep.powerprep.common.web.CurrentUser;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.grading.AnswerGrading;
import java.math.BigDecimal;
import java.time.Clock;
import java.time.Instant;
import java.util.Arrays;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;

/** A set handed in half done tells how many of its questions are left; one never opened tells nothing. */
class QuestionsLeftTest {
    @Test
    void comesWithEverySetThatWasOpened() {
        MockTestRepository tests = mock(MockTestRepository.class);
        CurrentUser user = new CurrentUser(1L);
        when(tests.crashTests()).thenReturn(List.of(set(10), set(11)));
        when(tests.crashAttempts(1L)).thenReturn(List.of(new TestList.Attempt(22, 10, "SUBMITTED", Instant.now(), Instant.now(),
            BigDecimal.ONE, BigDecimal.TEN, 6, 9, 12, "PREPARE", "APSC")));
        when(tests.leftByTest(1L)).thenReturn(Map.of(10, 12));
        MockTestService service = new MockTestService(tests, mock(QuestionBank.class), new AnswerGrading(List.of()),
            mock(AttemptRecorder.class), Clock.systemUTC());

        assertEquals(Arrays.asList(12, null), service.crash(user).stream().map(TestList.Test::left).toList());
    }

    private static TestList.Test set(int id) {
        return new TestList.Test(id, null, "crash-week-" + id, "", null, null, null, BigDecimal.ONE, BigDecimal.ONE, null, 27, List.of(), null);
    }
}
