package com.rajdeep.powerprep.dashboard;

import static com.rajdeep.powerprep.common.concurrent.ParallelReads.await;
import static com.rajdeep.powerprep.common.concurrent.ParallelReads.start;

import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.SourceView;
import java.time.Clock;
import java.time.DayOfWeek;
import java.time.LocalDate;
import java.time.ZoneId;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.springframework.stereotype.Service;

@Service
public class DashboardService {
    static final ZoneId INDIA = ZoneId.of("Asia/Kolkata");
    /** The calendar shows the last 26 full weeks plus this week, starting on a Monday. */
    static final int CALENDAR_WEEKS = 26;

    /** The activity page looks back a year, as GitLab's does. */
    static final int ACTIVITY_WEEKS = 52;

    private final DashboardRepository repo;
    private final QuestionBank bank;
    private final Clock clock;

    public DashboardService(DashboardRepository repo, QuestionBank bank, Clock clock) {
        this.repo = repo;
        this.bank = bank;
        this.clock = clock;
    }

    /** The day squares of both papers together, a year back. */
    public Dashboard.Calendar activity(long userId) {
        LocalDate today = today(clock), from = today.minusWeeks(ACTIVITY_WEEKS).with(DayOfWeek.MONDAY);
        return new Dashboard.Calendar(from, today, repo.days(userId, from, Scope.ALL));
    }

    public Activity activityOn(long userId, LocalDate day) {
        List<Activity.Row> rows = repo.answers(userId, day);
        Map<Integer, List<SourceView>> sources = bank.sources(rows.stream().map(Activity.Row::questionId).distinct().toList());
        return new Activity(day, rows.stream().map(r -> new Activity.Answer(r, mainSource(sources.get(r.questionId())))).toList());
    }

    static SourceView mainSource(List<SourceView> all) {
        if (all == null || all.isEmpty()) return null;
        return all.stream().filter(SourceView::primary).findFirst().orElse(all.getFirst());
    }

    public Dashboard dashboard(long userId, Scope scope) {
        LocalDate today = today(clock);
        LocalDate from = calendarStart(today);
        // Four independent reads at the same time: one trip to the database instead of four.
        var papers = start(() -> repo.papers(userId));
        var subjects = start(() -> repo.subjects(userId, scope));
        var heat = start(() -> repo.heat(userId));
        var days = start(() -> repo.days(userId, from, scope));
        return new Dashboard(papers(await(papers)), await(subjects), heat(await(heat)),
            new Dashboard.Calendar(from, today, await(days)));
    }

    static LocalDate today(Clock clock) { return LocalDate.now(clock.withZone(INDIA)); }

    /** The Monday that starts the study-days calendar. */
    static LocalDate calendarStart(LocalDate today) { return today.minusWeeks(CALENDAR_WEEKS).with(DayOfWeek.MONDAY); }

    static List<Dashboard.Paper> papers(List<DashboardRepository.PaperRow> rows) {
        return rows.stream().map(r -> new Dashboard.Paper(r.source(), r.year(), r.setCode(), label(r),
            new Dashboard.Count(r.oneMarkPaper(), r.oneMarkPortal(), r.oneMarkSolved()),
            new Dashboard.Count(r.twoMarkPaper(), r.twoMarkPortal(), r.twoMarkSolved()), r.basis())).toList();
    }

    /** "2016 Set 1" for S1 rows, "2017 Set 2" for source GATE-2017_2, else the year. */
    static String label(DashboardRepository.PaperRow r) {
        if (r.setCode() != null && r.setCode().matches("S\\d")) return r.year() + " Set " + r.setCode().substring(1);
        int u = r.source().lastIndexOf('_');
        if (u > 0) return r.year() + " Set " + r.source().substring(u + 1);
        return String.valueOf(r.year());
    }

    /** Groups the flat cells by subject, keeping subject order and adding nothing for years a subject never had. */
    static List<Dashboard.HeatRow> heat(List<DashboardRepository.HeatRowData> cells) {
        Map<String, List<Dashboard.HeatCell>> bySubject = new LinkedHashMap<>();
        Map<String, String> names = new LinkedHashMap<>();
        for (var c : cells) {
            names.putIfAbsent(c.slug(), c.name());
            bySubject.computeIfAbsent(c.slug(), k -> new ArrayList<>())
                .add(new Dashboard.HeatCell(c.year(), c.portal(), c.solved(), c.paper()));
        }
        return bySubject.entrySet().stream()
            .map(e -> new Dashboard.HeatRow(e.getKey(), names.get(e.getKey()), List.copyOf(e.getValue()))).toList();
    }
}
