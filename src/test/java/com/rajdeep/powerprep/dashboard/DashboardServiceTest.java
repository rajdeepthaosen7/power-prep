package com.rajdeep.powerprep.dashboard;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import com.rajdeep.powerprep.question.SourceView;
import java.time.Clock;
import java.time.DayOfWeek;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneOffset;
import java.util.List;
import org.junit.jupiter.api.Test;

class DashboardServiceTest {

    private static DashboardRepository.PaperRow row(String source, int year, String set) {
        return new DashboardRepository.PaperRow(source, year, set, 25, 20, 3, 30, 5, 1, "b");
    }

    @Test
    void labelsSetsFromQuestionPrefixAndFromSourceCode() {
        assertEquals("2016 Set 1", DashboardService.label(row("GATE-2016", 2016, "S1")));
        assertEquals("2017 Set 2", DashboardService.label(row("GATE-2017_2", 2017, "")));
        assertEquals("2004", DashboardService.label(row("GATE-2004", 2004, "")));
    }

    @Test
    void papersKeepTheThreeCountsApart() {
        var p = DashboardService.papers(List.of(row("GATE-2020", 2020, ""))).getFirst();
        assertEquals(new Dashboard.Count(25, 20, 3), p.oneMark());
        assertEquals(new Dashboard.Count(30, 5, 1), p.twoMark());
    }

    @Test
    void heatGroupsCellsBySubjectInOrder() {
        var rows = DashboardService.heat(List.of(
            new DashboardRepository.HeatRowData("ps", "Power Systems", 1, 2004, 9, 2, null),
            new DashboardRepository.HeatRowData("ps", "Power Systems", 1, 2020, 4, 1, 6),
            new DashboardRepository.HeatRowData("em", "Machines", 2, 2020, 5, 0, 7)));
        assertEquals(2, rows.size());
        assertEquals("ps", rows.get(0).slug());
        assertEquals(2, rows.get(0).cells().size());
        assertNull(rows.get(0).cells().get(0).paper());
        assertEquals(7, rows.get(1).cells().get(0).paper());
    }

    @Test
    void calendarStartsOnAMondayTwentySixWeeksBackInIndianTime() {
        // 11 Dec 2026, 20:00 UTC = 12 Dec 01:30 in India: "today" must be the Indian date.
        Clock clock = Clock.fixed(Instant.parse("2026-12-11T20:00:00Z"), ZoneOffset.UTC);
        var repo = new DashboardRepository() {
            LocalDate askedFrom;
            Scope askedScope;
            public List<PaperRow> papers(long u) { return List.of(); }
            public List<Dashboard.Subject> subjects(long u, Scope s) { return List.of(); }
            public List<HeatRowData> heat(long u) { return List.of(); }
            public List<Dashboard.Day> days(long u, LocalDate from, Scope s) { askedFrom = from; askedScope = s; return List.of(); }
            public List<Activity.Row> answers(long u, LocalDate day) { return List.of(); }
        };
        var d = new DashboardService(repo, null, clock).dashboard(7, Scope.PAPER1);
        assertEquals(LocalDate.of(2026, 12, 12), d.calendar().today());
        assertEquals(DayOfWeek.MONDAY, d.calendar().from().getDayOfWeek());
        assertEquals(d.calendar().from(), repo.askedFrom);
        assertEquals(LocalDate.of(2026, 6, 8), d.calendar().from());
        assertEquals(Scope.PAPER1, repo.askedScope);
    }

    @Test
    void anAnswerNamesThePaperThatAskedItFirst() {
        SourceView apgcl = source("APGCL-2023", false), gate = source("GATE-2005", true);
        assertEquals(gate, DashboardService.mainSource(List.of(apgcl, gate)));
        assertEquals(apgcl, DashboardService.mainSource(List.of(apgcl)));
        assertNull(DashboardService.mainSource(null), "our own question");
    }

    private static SourceView source(String code, boolean primary) {
        return new SourceView(code, "GATE", "GATE EE", 2005, null, "1", null, primary, null, null);
    }
}
