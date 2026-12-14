package com.rajdeep.powerprep.dashboard;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import java.math.BigDecimal;
import java.time.Instant;
import java.time.LocalDate;
import java.util.List;
import org.junit.jupiter.api.Test;

class Paper2ServiceTest {

    private static Paper2Repository.ChapterRow ch(String slug, String part, boolean studied, int correct, int wrong) {
        return new Paper2Repository.ChapterRow(slug, slug, part, studied, false, 40, 30, correct + wrong, correct + wrong,
            correct, wrong);
    }

    private static Paper2Progress.Mock mock(String code, String mode, String score, String max) {
        return new Paper2Progress.Mock(1, code, code, "MOCK", mode, Instant.EPOCH,
            score == null ? null : new BigDecimal(score), max == null ? null : new BigDecimal(max), null, null, null);
    }

    @Test
    void likelyIsTwentyFiveQuestionsAtTheUsersRate() {
        assertEquals(new BigDecimal("25.0"), Paper2Service.likely(10, 0));
        // 8 right, 2 wrong: (8 - 0.5) / 10 per question = 0.75, times 25 = 18.75
        assertEquals(new BigDecimal("18.8"), Paper2Service.likely(8, 2));
        assertEquals(new BigDecimal("-6.3"), Paper2Service.likely(0, 5));
        assertNull(Paper2Service.likely(3, 1));
    }

    @Test
    void partsComeInSyllabusOrderAndTotalNeedsAllFour() {
        var p = Paper2Service.build(List.of(
                ch("gk", "GK", true, 5, 5), ch("ei", "Emotional intelligence", false, 10, 0),
                ch("grammar", "English", true, 4, 1), ch("vocab", "English", false, 4, 1),
                ch("apt", "Aptitude and reasoning", false, 2, 0)),
            List.of(), List.of(), List.of(), new Dashboard.Calendar(LocalDate.EPOCH, LocalDate.EPOCH, List.of()));
        assertEquals(List.of("English", "Aptitude and reasoning", "Emotional intelligence", "GK"),
            p.parts().stream().map(Paper2Progress.Part::name).toList());
        var english = p.parts().getFirst();
        assertEquals(2, english.chapters());
        assertEquals(1, english.studied());
        assertEquals(8, english.correct());
        assertEquals(2, english.wrong());
        assertNull(p.parts().get(1).likely());          // aptitude has only 2 answers
        assertNull(p.summary().likely());               // so no total yet
        assertEquals(5, p.summary().chapters());
        assertEquals(2, p.summary().studied());
        assertEquals(150, p.summary().pyqWritten());
        assertEquals(32, p.summary().answered());
    }

    @Test
    void partsPastCountsAddUpToTheSummary() {
        // A chapter with 11 past questions and 66 practice (current affairs) questions, as Assam GK has.
        var gk = new Paper2Repository.ChapterRow("assam-gk", "Assam GK", "GK", false, false, 77, 11, 20, 4, 15, 5);
        var p = Paper2Service.build(List.of(gk, ch("static-gk", "GK", false, 3, 1)),
            List.of(), List.of(), List.of(), new Dashboard.Calendar(LocalDate.EPOCH, LocalDate.EPOCH, List.of()));
        var part = p.parts().getFirst();
        assertEquals(117, part.written());
        assertEquals(41, part.pastWritten());
        assertEquals(8, part.pastAnswered());
        assertEquals(p.summary().pyqWritten(), p.parts().stream().mapToInt(Paper2Progress.Part::pastWritten).sum());
        assertEquals(p.summary().pyqSolved(), p.parts().stream().mapToInt(Paper2Progress.Part::pastAnswered).sum());
        assertEquals(11, part.chapterRows().getFirst().pastWritten());
    }

    @Test
    void totalAddsTheFourParts() {
        var p = Paper2Service.build(List.of(
                ch("e", "English", false, 10, 0), ch("a", "Aptitude and reasoning", false, 10, 0),
                ch("i", "Emotional intelligence", false, 8, 2), ch("g", "GK", false, 5, 5)),
            List.of(), List.of(), List.of(), new Dashboard.Calendar(LocalDate.EPOCH, LocalDate.EPOCH, List.of()));
        // 25 + 25 + 18.8 + 9.4 (5 right, 5 wrong: 0.375 x 25 = 9.375)
        assertEquals(new BigDecimal("78.2"), p.summary().likely());
    }

    @Test
    void partMockScoresWithTheTestsMarking() {
        var row = new Paper2Repository.PartMockRow("English", "gs-paper-apdcl-2023", "APDCL", Instant.EPOCH, 25, 18, 4,
            BigDecimal.ONE, new BigDecimal("0.25"));
        var part = Paper2Service.part("English", List.of(ch("g", "English", false, 1, 0)), row);
        assertEquals(0, new BigDecimal("17").compareTo(part.lastMock().score()));
        assertEquals(25, part.lastMock().total());
    }

    @Test
    void bestMockIsTheHighestPercentInTestMode() {
        var a = mock("a", "TEST", "40", "66");
        var b = mock("b", "TEST", "20", "25");
        var c = mock("c", "PREPARE", "25", "25");
        var d = mock("d", "TEST", null, null);
        assertEquals(b, Paper2Service.best(List.of(d, c, a, b)));
        assertNull(Paper2Service.best(List.of(c, d)));
    }

    @Test
    void paperParamPicksTheScope() {
        assertEquals(Scope.PAPER1, Scope.fromParam("1"));
        assertEquals(Scope.PAPER2, Scope.fromParam("2"));
        assertEquals(Scope.ALL, Scope.fromParam(null));
        assertEquals(Scope.ALL, Scope.fromParam("x"));
    }
}
