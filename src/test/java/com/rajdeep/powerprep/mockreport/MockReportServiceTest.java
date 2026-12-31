package com.rajdeep.powerprep.mockreport;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.mockreport.MockReportRepository.TestRow;
import com.rajdeep.powerprep.mockreport.MockReportRepository.TopicRow;
import com.rajdeep.powerprep.mockreport.MockReportRepository.TryRow;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.OptionView;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;
import org.junit.jupiter.api.Test;

class MockReportServiceTest {
    private static final Instant NOW = Instant.parse("2026-12-25T09:00:00Z");

    private static TestRow test(int id, String code, String kind, boolean own, int questions) {
        return new TestRow(id, id, code, "T" + id, kind, "MIX", own ? null : 120, own, null, null, null, questions);
    }

    private static TryRow submitted(long id, int testId, int right, int wrong, int blank, String score, String max, String mode) {
        return new TryRow(id, testId, "SUBMITTED", NOW, NOW, new BigDecimal(score), new BigDecimal(max), right, wrong, blank, 600_000L,
            mode, "APSC", right + wrong, new BigDecimal(score).subtract(BigDecimal.ONE));
    }

    @Test
    void triesAreToldApartByTheShareAnswered() {
        assertEquals(TryKind.REAL, TryKind.of(true, 50, 100));
        assertEquals(TryKind.PARTIAL, TryKind.of(true, 29, 66));
        assertEquals(TryKind.ABANDONED, TryKind.of(true, 6, 50));
        assertEquals(TryKind.ABANDONED, TryKind.of(true, 0, 0));
        assertEquals(TryKind.RUNNING, TryKind.of(false, 90, 100));
    }

    @Test
    void groupsComeFromKindAndCode() {
        assertEquals(MockGroup.FULL_PAPER_1, MockGroup.of("PYQ_SET", "own:1:apgcl:ab12", true));
        assertEquals(MockGroup.OWN_SET, MockGroup.of("PYQ_SET", "own:1:studied:ab12", true));
        assertEquals(MockGroup.GATE_GROWING, MockGroup.of("PYQ_SET", "own:1:gate:3", true));
        assertEquals(MockGroup.FULL_PAPER_2, MockGroup.of("MOCK", "gs-model-apgcl", false));
        assertEquals(MockGroup.PAPER_2_TOPIC, MockGroup.of("MOCK", "crash-gs-ei", false));
        assertEquals(MockGroup.ROUND, MockGroup.of("MOCK", "crash-r1-m1", false));
        assertEquals(MockGroup.REVISION, MockGroup.of("MOCK", "crash-week-measurements", false));
        assertEquals(MockGroup.PAPER_2_TOPIC, MockGroup.of("MOCK", "crash-week-gs-tense-learn", false));
        assertEquals(MockGroup.EASY_LINKED, MockGroup.of("MOCK", "crash-week-easy-3", false));
        assertEquals(MockGroup.EASY_LINKED, MockGroup.of("MOCK", "crash-week-easy-p2-1", false));
        assertEquals(MockGroup.PAPER_2_PAST, MockGroup.of("PYQ_PAPER", "gs-paper-apgcl-2023", false));
        assertEquals(MockGroup.CHAPTER, MockGroup.of("CHAPTER", "ec-ch1-mock-pyq", false));
        assertEquals(MockGroup.HALF_PAPER_1, MockGroup.of("PYQ_SET", "own:1:apgcl-half:aa", true));
        assertEquals(MockGroup.FULL_PAPER_2, MockGroup.of("PYQ_SET", "own:1:gs:aa", true));
        assertEquals(MockGroup.HALF_PAPER_2, MockGroup.of("PYQ_SET", "own:1:gs-half:aa", true));
        assertEquals(MockGroup.OWN_SET, MockGroup.of("PYQ_SET", "own:1:fix:12", true));
    }

    @Test
    void mocksMadeOnPressAreCountedBeforeTheyAreEverMade() {
        MockReport r = MockReportService.build(NOW, List.of(test(1, "gs-model-apgcl", "MOCK", false, 100)), List.of(), List.of());
        assertEquals(3, r.totals().fullMocks());
        assertEquals(0, r.totals().fullMocksFinished());
        assertEquals(1, r.totals().readyMade());
        assertNull(r.mocks().get(0).testId());
        assertEquals(100, r.mocks().get(0).questions());
        assertEquals(120, r.mocks().get(0).minutes());
        assertEquals(List.of(MockGroup.HALF_PAPER_1, MockGroup.HALF_PAPER_2),
            r.mocks().stream().filter(m -> m.questions() == 50).map(MockReport.Mock::group).toList());
    }

    @Test
    void readyMadeAndMadePaperTwoMocksKeepTheirOwnTries() {
        List<TestRow> tests = List.of(test(1, "gs-model-apgcl", "MOCK", false, 100), test(2, "own:1:gs:aa", "PYQ_SET", true, 100));
        MockReport r = MockReportService.build(NOW, tests,
            List.of(submitted(1, 1, 60, 20, 20, "55", "100", "TEST"), submitted(2, 2, 70, 20, 10, "65", "100", "TEST")), List.of());
        List<MockReport.Mock> gs = r.mocks().stream().filter(m -> m.group() == MockGroup.FULL_PAPER_2).toList();
        assertEquals(List.of(List.of(2L), List.of(1L)), gs.stream().map(MockReport.Mock::tryIds).toList());
        assertEquals(2, r.groups().get(MockGroup.FULL_PAPER_2.ordinal()).finished());
    }

    @Test
    void twoPaperOneMocksAreOneMockWithTwoTries() {
        List<TestRow> tests = List.of(test(5, "own:1:apgcl:aa", "PYQ_SET", true, 100), test(6, "own:1:apgcl:bb", "PYQ_SET", true, 100));
        MockReport r = MockReportService.build(NOW, tests,
            List.of(submitted(1, 5, 60, 20, 20, "55", "100", "TEST"), submitted(2, 6, 70, 20, 10, "65", "100", "TEST")), List.of());
        MockReport.Group g = r.groups().get(0);
        assertEquals(1, g.ready());
        assertEquals(1, g.finished());
        assertEquals(new BigDecimal("60.0"), g.averagePct());
        assertEquals(new BigDecimal("65.0"), g.bestPct());
        assertEquals(List.of(1L, 2L), r.mocks().get(0).tryIds());
        assertEquals(120, r.tries().get(0).minutesAllowed());   // no time of its own: 1.2 min a question
    }

    @Test
    void abandonedTriesDoNotCountAsFinishedOrBlank() {
        List<TestRow> tests = List.of(test(1, "ec-ch1-mock-pyq", "CHAPTER", false, 10));
        List<TopicRow> topics = List.of(new TopicRow(1, "Circuits", "Ch", "KCL", 10, 0, 1, 0), new TopicRow(2, "Circuits", "Ch", "KCL", 10, 6, 2, 1));
        MockReport.Area a;
        MockReport r = MockReportService.build(NOW, tests,
            List.of(submitted(1, 1, 0, 1, 9, "-0.25", "10", "TEST"), submitted(2, 1, 6, 2, 2, "5.5", "10", "REVISION")), topics);
        assertEquals(1, r.totals().abandonedTries());
        assertEquals(1, r.totals().realTries());
        assertTrue(r.mocks().stream().anyMatch(m -> Integer.valueOf(1).equals(m.testId()) && m.finished()));
        assertFalse(r.tries().get(1).timed());
        assertEquals(List.of("Ch"), r.tries().get(1).chapters().stream().map(MockReport.Area::chapter).toList());
        a = r.subjects().get(0);
        assertEquals(9, a.answered());
        assertEquals(3, a.wrong());
        assertEquals(2, a.blank());      // only the real try's blanks
        assertEquals(1, a.guessed());
        assertEquals(new BigDecimal("66.7"), a.accuracyPct());
    }

    @Test
    void runningTimedTestHasUnknownAnswers() {
        List<TestRow> tests = List.of(test(1, "crash-r1-m1", "MOCK", false, 44));
        TryRow timed = new TryRow(1, 1, "IN_PROGRESS", NOW, null, null, null, null, null, null, null, "TEST", "APSC", 0, new BigDecimal("0"));
        TryRow prepare = new TryRow(2, 1, "IN_PROGRESS", NOW, null, null, null, null, null, null, null, "PREPARE", "APSC", 24, null);
        MockReport r = MockReportService.build(NOW, tests, List.of(timed, prepare), List.of());
        assertNull(r.tries().get(0).answered());
        assertNull(r.tries().get(0).knownScore(), "a running try has no score, so no second one either");
        assertEquals(24, r.tries().get(1).answered());
        assertEquals(2, r.totals().runningTries());
        assertEquals(1, r.groups().get(MockGroup.ROUND.ordinal()).tried());
        assertEquals(0, r.groups().get(MockGroup.ROUND.ordinal()).finished());
    }

    @Test
    void aCommentComesWithTheQuestionAsItWasAsked() {
        // an MSQ asked the APSC way is one choice between combinations, so those are its options and its right answer
        var row = new MockReportRepository.CommentRow(17, "APSC", 5, 12, 482, "Signals", "Fourier", "Convolution", "A and D are out",
            "stem", "MSQ", null, null, null, null, null, null);
        var statements = List.of(new OptionRow(5, "A", "one", true), new OptionRow(5, "B", "two", true));
        var combinations = List.of(new OptionRow(5, "A", "1 only", false), new OptionRow(5, "B", "1 and 2", true));
        MockReport.Comment c = MockReportService.comment(row, statements, combinations);
        assertEquals(List.of("1 only", "1 and 2"), c.options().stream().map(OptionView::bodyMd).toList());
        assertEquals(List.of("B"), c.right());
        assertEquals(List.of(), c.chosen());   // left blank: the comment is there all the same
        assertNull(c.correct());

        var gate = new MockReportRepository.CommentRow(18, "GATE", 6, 1, 483, "Signals", null, null, "x", "stem", "NAT",
            new BigDecimal("1.4"), new BigDecimal("1.6"), null, new BigDecimal("2"), false, "GUESSED");
        MockReport.Comment n = MockReportService.comment(gate, List.of(), null);
        assertEquals(new BigDecimal("1.4"), n.natMin());
        assertEquals(new BigDecimal("2"), n.natValue());
        assertTrue(n.options().isEmpty());
    }
}
