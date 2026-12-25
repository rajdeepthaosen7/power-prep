package com.rajdeep.powerprep.bank;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import com.rajdeep.powerprep.common.error.BadRequestException;
import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import org.junit.jupiter.api.Test;

class BankServiceTest {
    private final List<BankFilters> asked = new ArrayList<>();
    private final List<String> sorts = new ArrayList<>();
    private final List<Integer> offsets = new ArrayList<>();

    private static BankRepository.Row written(int id, int num) {
        return new BankRepository.Row(id, num, "WRITTEN", "PYQ", "power-systems", "Power Systems", "per-unit",
            "Per-unit system", "pu-base", "Choosing a base", "MCQ", 2, true, "A 100 MVA base …",
            null, null, null, null, null, null, null, 2023, 2);
    }

    private static BankRepository.Row missing() {
        return new BankRepository.Row(null, null, "MISSING", "PYQ", null, null, null, null, null, null, null, null,
            false, "", "GATE-2004", "GATE", 2004, "12", 1.0, "FIGURE", "The figure shows no source voltages.", null, 2);
    }

    private final BankRepository repo = new BankRepository() {
        @Override public List<Row> questions(BankFilters f, String sort, int limit, int offset) {
            asked.add(f);
            sorts.add(sort);
            offsets.add(offset);
            return List.of(written(7, 482), missing());
        }
        @Override public List<SourceRow> sources(Collection<Integer> ids) {
            return List.of(new SourceRow(7, "APGCL-2023", "APGCL", 2023, "36", 1.5, true),
                new SourceRow(7, "GATE-2005", "GATE", 2005, "1.7", 1.0, false));
        }
        @Override public BankDashboard.Totals totals() { return new BankDashboard.Totals(1, 2, 3, 4, 5, 6); }
        @Override public List<BankDashboard.Paper> papers() { return List.of(); }
        @Override public List<BankDashboard.Subject> subjects() { return List.of(); }
        @Override public List<BankDashboard.WhyCount> why() { return List.of(); }
        @Override public List<BankDashboard.Gap> gateOneMarkGaps() { return List.of(); }
        @Override public List<SubjectChapter> subjectChapters() {
            return List.of(new SubjectChapter("power-systems", "Power Systems", "per-unit", "Per-unit system"),
                new SubjectChapter("power-systems", "Power Systems", "faults", "Faults"),
                new SubjectChapter("general-studies", "General Studies", null, null));
        }
        @Override public List<ExamPaper> examPapers() {
            return List.of(new ExamPaper("APGCL", "APGCL-2023", 2023), new ExamPaper("GATE", "GATE-2004", 2004),
                new ExamPaper("GATE", "GATE-2005", 2005));
        }
    };

    private final BankService service = new BankService(repo);

    @Test
    void listsQuestionsWithTheirSourcesAndTags() {
        BankPage p = service.questions(null, null, null, null, null, null, null, null, null, null, 0, null);
        assertEquals(2, p.total());
        assertEquals(BankService.DEFAULT_SIZE, p.size());
        BankQuestion q = p.items().get(0);
        assertEquals("Q482", q.code());
        assertEquals(2, q.sources().size());
        assertEquals(List.of("Power Systems", "Per-unit system", "Choosing a base", "APGCL 2023", "GATE 2005", "1.5 marks",
            "1 mark", "MCQ", "Past question", "Old current affairs 2023", "Figure"), q.tags());
    }

    @Test
    void aMissingQuestionHasNoNumberAndItsPaperAsSource() {
        BankQuestion q = service.questions(null, null, null, null, null, null, null, null, null, null, 0, 10).items().get(1);
        assertNull(q.code());
        assertEquals("MISSING", q.status());
        assertEquals(List.of(new BankSource("GATE-2004", "GATE", 2004, "12", 1.0, true)), q.sources());
        assertEquals(List.of("GATE 2004", "1 mark", "Past question"), q.tags());
        assertEquals("FIGURE", q.why());
    }

    @Test
    void anItemNumberIsLookedUpAndWordsAreEscaped() {
        service.questions(null, null, null, null, null, null, null, null, "Q482", null, 0, null);
        service.questions(null, null, null, null, null, null, null, null, "#99", null, 0, null);
        service.questions(null, null, null, null, null, null, null, null, "100% load_flow", null, 0, null);
        assertEquals(482, asked.get(0).num());
        assertEquals(List.of(), asked.get(0).words());
        assertEquals(99, asked.get(1).num());
        assertEquals(List.of("%100\\%%", "%load\\_flow%"), asked.get(2).words());
    }

    @Test
    void filtersAreNormalised() {
        service.questions("Power-Systems", null, "gate", "gate-2017_1", 2017, 1.0, "listed", "pyq", null, "Paper", 2, 20);
        BankFilters f = asked.get(0);
        assertEquals("power-systems", f.subject());
        assertEquals("GATE", f.exam());
        assertEquals("GATE-2017_1", f.source());
        assertEquals("LISTED", f.status());
        assertEquals("PYQ", f.origin());
        assertEquals("paper", sorts.get(0));
        assertEquals(40, offsets.get(0));
    }

    @Test
    void badFiltersAreRefused() {
        assertThrows(BadRequestException.class,
            () -> service.questions(null, null, null, null, null, 3.0, null, null, null, null, 0, null));
        assertThrows(BadRequestException.class,
            () -> service.questions(null, null, null, null, null, null, "DONE", null, null, null, 0, null));
        assertThrows(BadRequestException.class,
            () -> service.questions(null, null, null, null, null, null, null, null, null, "random", 0, null));
        assertThrows(BadRequestException.class,
            () -> service.questions(null, null, null, null, null, null, null, null, null, null, 0, 500));
        assertThrows(BadRequestException.class,
            () -> service.questions("Power Systems", null, null, null, null, null, null, null, null, null, 0, null));
    }

    @Test
    void filterOptionsGroupChaptersAndPapers() {
        BankFilterOptions o = service.filters();
        assertEquals(2, o.subjects().size());
        assertEquals(2, o.subjects().get(0).chapters().size());
        assertEquals(List.of(), o.subjects().get(1).chapters());
        assertEquals(2, o.exams().get(1).papers().size());
    }
}
