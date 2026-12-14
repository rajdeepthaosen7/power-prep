package com.rajdeep.powerprep.dashboard;

import static com.rajdeep.powerprep.common.concurrent.ParallelReads.await;
import static com.rajdeep.powerprep.common.concurrent.ParallelReads.start;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.Clock;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.springframework.stereotype.Service;

@Service
public class Paper2Service {
    /** APSC Paper II takes about this many questions from each part. */
    static final int QUESTIONS_PER_PART = 25;
    /** A part's accuracy counts toward the likely score only after this many answers. */
    static final int MIN_ANSWERS = 5;
    static final int WEAK_TOPICS = 5;
    static final int MOCKS = 30;
    static final BigDecimal RIGHT = BigDecimal.ONE, WRONG = new BigDecimal("0.25");
    /** The order of the parts on the page, as in the APSC syllabus. Parts not listed come after, by name. */
    static final List<String> PART_ORDER = List.of("English", "Aptitude and reasoning", "Emotional intelligence", "GK");

    private final Paper2Repository repo;
    private final DashboardRepository dashboard;
    private final Clock clock;

    public Paper2Service(Paper2Repository repo, DashboardRepository dashboard, Clock clock) {
        this.repo = repo;
        this.dashboard = dashboard;
        this.clock = clock;
    }

    public Paper2Progress progress(long userId) {
        LocalDate today = DashboardService.today(clock);
        LocalDate from = DashboardService.calendarStart(today);
        // At most four reads at a time (the Lambda pool has 5 connections), so the fifth waits for the first.
        var chapters = start(() -> repo.chapters(userId));
        var weak = start(() -> repo.weakTopics(userId, MIN_ANSWERS, WEAK_TOPICS));
        var mocks = start(() -> repo.mocks(userId, MOCKS));
        var partMocks = start(() -> repo.lastMockByPart(userId));
        List<Paper2Repository.ChapterRow> chapterRows = await(chapters);
        var days = start(() -> dashboard.days(userId, from, Scope.PAPER2));
        List<Paper2Progress.Mock> mockRows = await(mocks);
        return build(chapterRows, await(partMocks), await(weak), mockRows,
            new Dashboard.Calendar(from, today, await(days)));
    }

    static Paper2Progress build(List<Paper2Repository.ChapterRow> chapters, List<Paper2Repository.PartMockRow> partMocks,
                                List<Paper2Progress.WeakTopic> weak, List<Paper2Progress.Mock> mocks,
                                Dashboard.Calendar calendar) {
        Map<String, List<Paper2Repository.ChapterRow>> byPart = new LinkedHashMap<>();
        for (var c : chapters) byPart.computeIfAbsent(c.part(), k -> new ArrayList<>()).add(c);
        Map<String, Paper2Repository.PartMockRow> lastMock = new LinkedHashMap<>();
        for (var m : partMocks) lastMock.put(m.part(), m);

        List<Paper2Progress.Part> parts = byPart.entrySet().stream()
            .sorted(Comparator.comparingInt((Map.Entry<String, ?> e) -> partRank(e.getKey())).thenComparing(Map.Entry::getKey))
            .map(e -> part(e.getKey(), e.getValue(), lastMock.get(e.getKey())))
            .toList();

        int studied = 0, pyqWritten = 0, pyqSolved = 0, answered = 0, correct = 0, wrong = 0;
        for (var c : chapters) {
            if (c.studied()) studied++;
            pyqWritten += c.pyqWritten();
            pyqSolved += c.pyqAnswered();
            answered += c.answered();
            correct += c.correct();
            wrong += c.wrong();
        }
        var summary = new Paper2Progress.Summary(chapters.size(), studied, pyqWritten, pyqSolved, answered, correct, wrong,
            best(mocks), likelyTotal(parts));
        return new Paper2Progress(summary, parts, weak, mocks, calendar);
    }

    static int partRank(String part) {
        int i = PART_ORDER.indexOf(part);
        return i < 0 ? PART_ORDER.size() : i;
    }

    static Paper2Progress.Part part(String name, List<Paper2Repository.ChapterRow> rows, Paper2Repository.PartMockRow m) {
        int studied = 0, written = 0, answered = 0, pastWritten = 0, pastAnswered = 0, correct = 0, wrong = 0;
        List<Paper2Progress.Chapter> out = new ArrayList<>();
        for (var c : rows) {
            if (c.studied()) studied++;
            written += c.written();
            answered += c.answered();
            pastWritten += c.pyqWritten();
            pastAnswered += c.pyqAnswered();
            correct += c.correct();
            wrong += c.wrong();
            out.add(new Paper2Progress.Chapter(c.slug(), c.name(), c.studied(), c.revised(), c.written(), c.answered(),
                c.pyqWritten(), c.pyqAnswered(), c.correct(), c.wrong()));
        }
        Paper2Progress.PartMock last = m == null ? null : new Paper2Progress.PartMock(m.code(), m.title(), m.at(), m.total(),
            m.correct(), m.wrong(), m.marksCorrect().multiply(BigDecimal.valueOf(m.correct()))
                .subtract(m.marksWrong().multiply(BigDecimal.valueOf(m.wrong()))).stripTrailingZeros());
        return new Paper2Progress.Part(name, rows.size(), studied, written, answered, pastWritten, pastAnswered, correct, wrong,
            likely(correct, wrong), last, List.copyOf(out));
    }

    /**
     * A part's share of the rough score: 25 questions, each worth +1 if right and -0.25 if wrong, at the user's rate.
     * Every answered question is counted as attempted in the exam, so a careful user scores more than this.
     * Null below {@link #MIN_ANSWERS} answers. One decimal.
     */
    static BigDecimal likely(int correct, int wrong) {
        int n = correct + wrong;
        if (n < MIN_ANSWERS) return null;
        BigDecimal perQuestion = RIGHT.multiply(BigDecimal.valueOf(correct)).subtract(WRONG.multiply(BigDecimal.valueOf(wrong)))
            .divide(BigDecimal.valueOf(n), 6, RoundingMode.HALF_UP);
        return perQuestion.multiply(BigDecimal.valueOf(QUESTIONS_PER_PART)).setScale(1, RoundingMode.HALF_UP);
    }

    /** Sum of the four named parts' shares; null until each of them has one. */
    static BigDecimal likelyTotal(List<Paper2Progress.Part> parts) {
        BigDecimal sum = BigDecimal.ZERO;
        int named = 0;
        for (var p : parts) {
            if (!PART_ORDER.contains(p.name())) continue;
            if (p.likely() == null) return null;
            sum = sum.add(p.likely());
            named++;
        }
        return named == PART_ORDER.size() ? sum.setScale(1, RoundingMode.HALF_UP) : null;
    }

    /** The best finished full test (TEST mode, with a score), by percent of the maximum; ties go to the newer one. */
    static Paper2Progress.Mock best(List<Paper2Progress.Mock> mocks) {
        Paper2Progress.Mock best = null;
        BigDecimal bestPct = null;
        for (var m : mocks) {   // newest first
            if (!"TEST".equals(m.mode()) || m.score() == null || m.maxScore() == null || m.maxScore().signum() <= 0) continue;
            BigDecimal pct = m.score().divide(m.maxScore(), 6, RoundingMode.HALF_UP);
            if (bestPct == null || pct.compareTo(bestPct) > 0) {
                best = m;
                bestPct = pct;
            }
        }
        return best;
    }
}
