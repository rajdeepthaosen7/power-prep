package com.rajdeep.powerprep.mockreport;

import static com.rajdeep.powerprep.common.concurrent.ParallelReads.await;
import static com.rajdeep.powerprep.common.concurrent.ParallelReads.start;

import com.rajdeep.powerprep.mockreport.MockReport.Area;
import com.rajdeep.powerprep.mockreport.MockReport.Comment;
import com.rajdeep.powerprep.mockreport.MockReport.Group;
import com.rajdeep.powerprep.mockreport.MockReport.Mock;
import com.rajdeep.powerprep.mockreport.MockReport.Totals;
import com.rajdeep.powerprep.mockreport.MockReport.Try;
import com.rajdeep.powerprep.mockreport.MockReportRepository.CommentRow;
import com.rajdeep.powerprep.mockreport.MockReportRepository.TestRow;
import com.rajdeep.powerprep.mockreport.MockReportRepository.TopicRow;
import com.rajdeep.powerprep.mockreport.MockReportRepository.TryRow;
import com.rajdeep.powerprep.mocktest.AskedQuestion;
import com.rajdeep.powerprep.mocktest.TestMode;
import com.rajdeep.powerprep.mocktest.TestStyle;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.grading.AnswerType;
import com.rajdeep.powerprep.studiedmock.StudiedMockService;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.Clock;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.function.Function;
import java.util.stream.Collectors;
import org.springframework.stereotype.Service;

@Service
public class MockReportService {
    private static final BigDecimal HUNDRED = BigDecimal.valueOf(100);
    /** APSC pace, for sets with no time of their own: 1.2 minutes a question (as MockTestService). */
    private static final BigDecimal MIN_PER_QUESTION = new BigDecimal("1.2");

    private final MockReportRepository repo;
    private final QuestionBank bank;
    private final Clock clock;

    public MockReportService(MockReportRepository repo, QuestionBank bank, Clock clock) {
        this.repo = repo;
        this.bank = bank;
        this.clock = clock;
    }

    public MockReport report(long userId) {
        var tests = start(() -> repo.tests(userId));
        var tries = start(() -> repo.tries(userId));
        var topics = start(() -> repo.topics(userId));
        var comments = start(() -> repo.comments(userId));
        var experiments = start(() -> repo.experiments(userId));
        return build(clock.instant(), await(tests), await(tries), await(topics))
            .with(comments(await(comments)), await(experiments));
    }

    /** Each comment with its question as it was asked in that try (APSC style can turn a number or MSQ into one choice). */
    private List<Comment> comments(List<CommentRow> rows) {
        List<Integer> ids = rows.stream().map(CommentRow::questionId).distinct().toList();
        Map<Integer, List<OptionRow>> options = bank.options(ids), mcqOptions = bank.mcqOptions(ids);
        return rows.stream().map(r -> comment(r, options.get(r.questionId()), mcqOptions.get(r.questionId()))).toList();
    }

    static Comment comment(CommentRow r, List<OptionRow> options, List<OptionRow> mcqOptions) {
        AskedQuestion q = AskedQuestion.of(TestStyle.parseOrApsc(r.style()), r.questionId(), AnswerType.valueOf(r.answerType()),
            options, mcqOptions, r.natMin(), r.natMax());
        boolean typed = q.askedAs() == AnswerType.NAT;
        return new Comment(r.tryId(), r.questionNo(), r.num(), r.subject(), r.chapter(), r.topic(), r.comment(), r.stemMd(),
            q.options().stream().map(OptionView::of).toList(),
            r.chosen() == null || r.chosen().isBlank() ? List.of() : List.of(r.chosen().split(",")),
            q.key().correctLabels().stream().sorted().toList(), r.natValue(), typed ? r.natMin() : null, typed ? r.natMax() : null,
            r.correct(), r.selfMark());
    }

    static MockReport build(Instant now, List<TestRow> tests, List<TryRow> tryRows, List<TopicRow> topicRows) {
        Map<Integer, TestRow> testById = tests.stream().collect(Collectors.toMap(TestRow::id, Function.identity()));
        Map<Long, List<TopicRow>> topicsByTry = topicRows.stream().collect(Collectors.groupingBy(TopicRow::tryId));
        List<Try> tries = tryRows.stream().filter(r -> testById.containsKey(r.testId()))   // a test taken off the site is left out
            .map(r -> tryOf(r, testById.get(r.testId()), topicsByTry.getOrDefault(r.id(), List.of()))).toList();
        List<Mock> mocks = mocks(tests, tries);
        List<Group> groups = Arrays.stream(MockGroup.values()).map(g -> group(g, mocks, tries)).toList();

        Map<Long, TryKind> kinds = tries.stream().collect(Collectors.toMap(Try::id, Try::kind));
        List<TopicRow> counted = topicRows.stream().filter(r -> kinds.containsKey(r.tryId())).toList();
        return new MockReport(now, totals(tests, groups, tries), groups, mocks, tries,
            areas(counted, kinds, r -> new AreaKey(r.subject(), null, null)),
            areas(counted, kinds, r -> new AreaKey(r.subject(), r.chapter(), null)),
            areas(counted, kinds, r -> new AreaKey(r.subject(), r.chapter(), r.topic())), List.of(), List.of());
    }

    // ------------------------------------------------------------------ helpers

    private static MockGroup groupOf(TestRow t) { return MockGroup.of(t.kind(), t.code(), t.own()); }

    private static Try tryOf(TryRow r, TestRow t, List<TopicRow> topics) {
        boolean submitted = "SUBMITTED".equals(r.status());
        TestMode mode = TestMode.parseOrTest(r.mode());
        int right = zero(r.nCorrect()), wrong = zero(r.nWrong()), blank = zero(r.nBlank());
        // the counts kept with the score: the test may have gained or lost a question since
        int questions = submitted ? right + wrong + blank : t.questions();
        Integer answered = submitted ? Integer.valueOf(right + wrong) : mode == TestMode.PREPARE ? r.answersSaved() : null;
        TryKind kind = TryKind.of(submitted, answered == null ? 0 : answered, questions);
        boolean timed = mode == TestMode.TEST;
        Integer allowed = !timed ? null : groupOf(t) == MockGroup.GATE_GROWING ? Integer.valueOf(180) : t.durationMin() != null ? t.durationMin()
            : MIN_PER_QUESTION.multiply(BigDecimal.valueOf(t.questions())).setScale(0, RoundingMode.CEILING).intValue();
        Integer taken = r.timeMs() == null ? null : (int) Math.round(r.timeMs() / 60000.0);
        return new Try(r.id(), t.id(), t.num(), t.title(), groupOf(t), kind, timed, mode.name(), r.style(), r.startedAt(),
            r.submittedAt(), taken, allowed, questions, answered, submitted ? right : null, submitted ? wrong : null,
            submitted ? blank : null, r.score(), r.maxScore(), pct(r.score(), r.maxScore()),
            submitted ? pct(right, right + wrong) : null,
            areas(topics, Map.of(r.id(), kind), x -> new AreaKey(x.subject(), null, null)),
            areas(topics, Map.of(r.id(), kind), x -> new AreaKey(x.subject(), x.chapter(), null)),
            submitted ? r.knownScore() : null);
    }

    /** The ready-made mocks in site order, with each kind of mock made on press as one entry; then the user's own sets. */
    private static List<Mock> mocks(List<TestRow> tests, List<Try> tries) {
        Map<Integer, List<Try>> byTest = tries.stream().collect(Collectors.groupingBy(Try::testId));
        Set<Integer> ownTests = tests.stream().filter(TestRow::own).map(TestRow::id).collect(Collectors.toSet());
        List<Try> made = tries.stream().filter(t -> ownTests.contains(t.testId())).toList();
        List<Mock> out = new ArrayList<>();
        out.add(madeOnPress("APGCL-pattern full mock", MockGroup.FULL_PAPER_1, StudiedMockService.APGCL_QUESTIONS, made));
        out.add(madeOnPress("APGCL-pattern half mock", MockGroup.HALF_PAPER_1, StudiedMockService.APGCL_HALF_QUESTIONS, made));
        out.add(madeOnPress("APGCL-pattern Paper II full mock", MockGroup.FULL_PAPER_2, StudiedMockService.APGCL_QUESTIONS, made));
        out.add(madeOnPress("APGCL-pattern Paper II half mock", MockGroup.HALF_PAPER_2, StudiedMockService.APGCL_HALF_QUESTIONS, made));
        for (TestRow t : tests) {
            MockGroup g = groupOf(t);
            if (t.own() && g != MockGroup.OWN_SET && g != MockGroup.GATE_GROWING) continue;
            List<Try> own = byTest.getOrDefault(t.id(), List.of());
            out.add(new Mock(t.id(), t.num(), t.title(), g, t.subject(), t.chapterNo(), t.chapter(), t.variant(), t.questions(),
                t.durationMin(), ids(own), finished(own)));
        }
        out.sort(Comparator.comparing(Mock::group));   // stable: keeps the site order inside a group
        return out;
    }

    private static Mock madeOnPress(String title, MockGroup group, int questions, List<Try> tries) {
        List<Try> own = tries.stream().filter(t -> t.group() == group).toList();
        int minutes = MIN_PER_QUESTION.multiply(BigDecimal.valueOf(questions)).setScale(0, RoundingMode.CEILING).intValue();
        return new Mock(null, null, title, group, null, null, null, group == MockGroup.FULL_PAPER_1 || group == MockGroup.HALF_PAPER_1 ? "PYQ" : "MIX", questions, minutes, ids(own), finished(own));
    }

    private static List<Long> ids(List<Try> tries) { return tries.stream().map(Try::id).toList(); }

    private static boolean finished(List<Try> tries) { return tries.stream().anyMatch(t -> t.kind() == TryKind.REAL); }

    private static Group group(MockGroup g, List<Mock> mocks, List<Try> tries) {
        List<Mock> in = mocks.stream().filter(m -> m.group() == g).toList();
        List<BigDecimal> scores = tries.stream().filter(t -> t.group() == g && t.kind() == TryKind.REAL && t.scorePct() != null)
            .map(Try::scorePct).toList();
        BigDecimal average = scores.isEmpty() ? null
            : scores.stream().reduce(BigDecimal.ZERO, BigDecimal::add).divide(BigDecimal.valueOf(scores.size()), 1, RoundingMode.HALF_UP);
        return new Group(g, g.label(), g.about(), g.fullLength(), in.size(), (int) in.stream().filter(m -> !m.tryIds().isEmpty()).count(),
            (int) in.stream().filter(Mock::finished).count(), average, scores.stream().max(Comparator.naturalOrder()).orElse(null));
    }

    private static Totals totals(List<TestRow> tests, List<Group> groups, List<Try> tries) {
        Map<TryKind, Long> n = tries.stream().collect(Collectors.groupingBy(Try::kind, Collectors.counting()));
        Function<TryKind, Integer> count = k -> n.getOrDefault(k, 0L).intValue();
        return new Totals(groups.stream().filter(Group::fullLength).mapToInt(Group::ready).sum(),
            groups.stream().filter(Group::fullLength).mapToInt(Group::finished).sum(),
            (int) tests.stream().filter(t -> !t.own()).count(), count.apply(TryKind.REAL), count.apply(TryKind.PARTIAL),
            count.apply(TryKind.ABANDONED), count.apply(TryKind.RUNNING));
    }

    private record AreaKey(String subject, String chapter, String topic) {}

    /** Adds the rows up by key; areas with nothing answered and nothing left blank are dropped. Most wrong first. */
    private static List<Area> areas(List<TopicRow> rows, Map<Long, TryKind> kinds, Function<TopicRow, AreaKey> key) {
        Map<AreaKey, int[]> by = new LinkedHashMap<>();   // right, wrong, guessed, blank
        for (TopicRow r : rows) {
            int[] n = by.computeIfAbsent(key.apply(r), k -> new int[4]);
            n[0] += r.correct();
            n[1] += r.wrong();
            n[2] += r.guessed();
            TryKind kind = kinds.get(r.tryId());
            if (kind == TryKind.REAL || kind == TryKind.PARTIAL) n[3] += r.total() - r.correct() - r.wrong();
        }
        return by.entrySet().stream().filter(e -> e.getValue()[0] + e.getValue()[1] + e.getValue()[3] > 0)
            .map(e -> {
                AreaKey k = e.getKey();
                int[] n = e.getValue();
                return new Area(k.subject(), k.chapter(), k.topic(), n[0] + n[1], n[0], n[1], n[2], n[3], pct(n[0], n[0] + n[1]));
            })
            .sorted(Comparator.comparingInt((Area a) -> -a.wrong())
                .thenComparing(Area::accuracyPct, Comparator.nullsLast(Comparator.naturalOrder())))
            .toList();
    }

    private static int zero(Integer n) { return n == null ? 0 : n; }

    private static BigDecimal pct(int part, int whole) { return pct(BigDecimal.valueOf(part), BigDecimal.valueOf(whole)); }

    /** One decimal; null when there is nothing to divide by. */
    private static BigDecimal pct(BigDecimal part, BigDecimal whole) {
        if (part == null || whole == null || whole.signum() == 0) return null;
        return part.multiply(HUNDRED).divide(whole, 1, RoundingMode.HALF_UP);
    }
}
