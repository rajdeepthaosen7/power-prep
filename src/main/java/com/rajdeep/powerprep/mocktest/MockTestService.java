package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.attempt.AttemptMode;
import com.rajdeep.powerprep.attempt.AttemptRecorder;
import com.rajdeep.powerprep.attempt.NewAttempt;
import com.rajdeep.powerprep.attempt.SelfMark;
import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.ConflictException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import com.rajdeep.powerprep.common.web.CurrentUser;
import com.rajdeep.powerprep.mocktest.ScoredAnswer.Outcome;
import com.rajdeep.powerprep.question.AnswerReview;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.SourceView;
import com.rajdeep.powerprep.question.TopicLink;
import com.rajdeep.powerprep.question.grading.AnswerGrading;
import com.rajdeep.powerprep.question.grading.AnswerType;
import com.rajdeep.powerprep.question.grading.GivenAnswer;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.Clock;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.stream.Collectors;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * Tests tab: chapter mocks and the user's own PYQ selections (GATE papers, subject / chapter sets).
 *
 * <p>TEST mode: questions are sent without answers; the browser keeps the answers while the test runs and sends them once
 * (fewer database writes); answers, analysis and sources come back only after submitting.
 * REVISION mode: like TEST, with no timer.
 * PREPARE mode: each answer is sent on its own and its solution comes back at once; "submit" then only adds up the score.
 *
 * <p>APSC style asks every question as a single-answer MCQ, +1 / -0.25. GATE style keeps MCQ / MSQ / NAT and GATE marks.
 * See {@link AskedQuestion} and {@link TestScore}.
 */
@Service
public class MockTestService {
    private static final BigDecimal APSC_RIGHT = BigDecimal.ONE, APSC_WRONG = new BigDecimal("0.25");
    private static final BigDecimal APSC_MIN_PER_QUESTION = new BigDecimal("1.2"), GATE_MIN_PER_MARK = new BigDecimal("1.8");

    private final MockTestRepository tests;
    private final QuestionBank bank;
    private final AnswerGrading grading;
    private final AttemptRecorder recorder;
    private final Clock clock;

    public MockTestService(MockTestRepository tests, QuestionBank bank, AnswerGrading grading,
                           AttemptRecorder recorder, Clock clock) {
        this.tests = tests;
        this.bank = bank;
        this.grading = grading;
        this.recorder = recorder;
        this.clock = clock;
    }

    public TestList list(String subjectSlug, CurrentUser user) {
        List<TestList.Test> published = tests.publishedTests(subjectSlug);
        Map<Integer, List<TestList.Attempt>> attemptsByTest = user.isSignedIn() && !published.isEmpty()
            ? tests.attempts(user.id(), subjectSlug).stream()
                .collect(Collectors.groupingBy(TestList.Attempt::testId, LinkedHashMap::new, Collectors.toList()))
            : Map.of();
        Map<Integer, Integer> left = attemptsByTest.isEmpty() ? Map.of() : tests.leftByTest(user.id());
        List<TestList.Test> withAttempts = published.stream()
            .map(t -> t.withAttempts(attemptsByTest.getOrDefault(t.id(), List.of()), left.get(t.id()))).toList();
        List<TestList.Chapter> chapters = tests.chaptersOf(subjectSlug).stream()
            .map(c -> new TestList.Chapter(c.id(), c.slug(), c.name(), c.sortOrder(),
                withAttempts.stream().filter(t -> t.chapterId() != null && t.chapterId() == c.id()).toList()))
            .toList();
        return new TestList(chapters, withAttempts.stream().filter(t -> t.chapterId() == null).toList());
    }

    /** Throws away a running attempt so the test can start fresh. */
    @Transactional
    public void discard(long userId, long attemptId) {
        TestAttemptRow attempt = ownAttempt(attemptId, userId);
        if (!attempt.isInProgress()) throw new ConflictException("a submitted test cannot be reset");
        tests.deleteRunningAttempt(attemptId, userId);
    }

    /** Crash course: its mocks in order, each with the user's attempts. */
    public List<TestList.Test> crash(CurrentUser user) {
        List<TestList.Test> all = tests.crashTests();
        if (!user.isSignedIn() || all.isEmpty()) return all;
        Map<Integer, List<TestList.Attempt>> by = tests.crashAttempts(user.id()).stream()
            .collect(Collectors.groupingBy(TestList.Attempt::testId, LinkedHashMap::new, Collectors.toList()));
        Map<Integer, Integer> left = by.isEmpty() ? Map.of() : tests.leftByTest(user.id());
        return all.stream().map(t -> t.withAttempts(by.getOrDefault(t.id(), List.of()), left.get(t.id()))).toList();
    }

    /** Starts a test, or resumes the attempt of the same mode and style that is still running. */
    @Transactional
    public StartedTest start(long userId, int testId, TestMode mode, TestStyle style) {
        TestMeta test = publishedTest(testId, userId);
        long attemptId = tests.openAttempt(userId, testId, mode, style)
            .orElseGet(() -> tests.createAttempt(userId, testId, mode, style));
        TestAttemptRow attempt = tests.attempt(attemptId, userId).orElseThrow();
        List<StartedTest.QuestionRow> rows = tests.questionsOf(testId);
        Map<Integer, AskedQuestion> asked = asked(testId, style, rows);
        Map<Integer, List<SourceView>> sources = bank.sources(rows.stream().map(StartedTest.QuestionRow::id).toList());
        List<StartedTest.Question> questions = rows.stream().map(q -> {
            AskedQuestion a = asked.get(q.id());
            return new StartedTest.Question(q.id(), q.position(), q.stemMd(), a.options().stream().map(OptionView::of).toList(),
                a.askedAs().name(), q.marks(), q.section(),
                sources.getOrDefault(q.id(), List.of()).stream().map(s -> s.paperOnly(mode == TestMode.PREPARE)).toList());
        }).toList();
        List<PreparedAnswer> answered = mode == TestMode.PREPARE ? preparedAnswers(attemptId, asked) : List.of();
        return new StartedTest(attemptId, attempt.startedAt().toString(), clock.instant().toString(), test, mode.name(),
            style.name(), mode == TestMode.TEST ? timeLimitMin(test, style, rows) : null, questions,
            tests.figuresOf(testId, mode == TestMode.PREPARE), answered);
    }

    /**
     * One answer. {@code chosen} is the single label of an MCQ (kept for the chapter-mock screen); {@code chosenLabels}
     * carries MSQ labels; {@code natValue} a typed number. {@code selfMark}: KNEW, GUESSED or DONT_KNOW (optional).
     * {@code comment}: the user's own note on the question (optional, also without an answer), taken when the test is submitted.
     * {@code experiment}: given or changed after the switch "Experiment" was put on (else null); taken when the test is submitted.
     */
    public record Answer(int questionId, String chosen, List<String> chosenLabels, BigDecimal natValue, Integer timeMs,
                         Boolean marked, String selfMark, String comment, Experiment experiment) {
        /** {@code part}: CUT or GUESS; the rest: the answer from before the switch, empty when the question was blank then. */
        public record Experiment(String part, List<String> beforeLabels, BigDecimal beforeNat) {}

        GivenAnswer given() {
            List<String> labels = chosenLabels != null ? chosenLabels : chosen == null ? List.of() : List.of(chosen);
            return GivenAnswer.of(labels, natValue);
        }
    }

    /** PREPARE mode: grades and saves one answer, and returns its solution at once. */
    @Transactional
    public PreparedAnswer answer(long userId, long attemptId, Answer a) {
        TestAttemptRow attempt = ownAttempt(attemptId, userId);
        if (!attempt.isInProgress()) throw new ConflictException("this test is already submitted");
        if (attempt.testMode() != TestMode.PREPARE) throw new BadRequestException("answers are sent one by one only in prepare mode");
        List<StartedTest.QuestionRow> rows = tests.questionsOf(attempt.testId());
        if (rows.stream().noneMatch(q -> q.id() == a.questionId())) throw new NotFoundException("question not in this test");
        if (tests.answeredIn(attemptId).stream().anyMatch(r -> r.questionId() == a.questionId()))
            throw new ConflictException("this question is already answered in this attempt");
        AskedQuestion asked = asked(attempt.testId(), attempt.testStyle(), rows).get(a.questionId());
        GivenAnswer given = a.given();
        if (isBlank(asked, given)) throw new BadRequestException("choose an option or type a number first");
        boolean right = grade(asked, given);
        SelfMark mark = SelfMark.parseOrNull(a.selfMark());
        recorder.record(new NewAttempt(userId, a.questionId(), labelsOf(asked, given), natOf(asked, given), right, a.timeMs(),
            AttemptMode.PRACTICE, attemptId, mark));
        return prepared(asked, new MockTestRepository.AnsweredRow(a.questionId(), labelsOf(asked, given), natOf(asked, given), right,
            mark == null ? null : mark.name()));
    }

    /** TEST mode: grades all answers and saves them. PREPARE mode: adds up the answers already saved. Then returns the result. */
    @Transactional
    public TestResult submit(long userId, long attemptId, List<Answer> answers, Long timeMs) {
        TestAttemptRow attempt = ownAttempt(attemptId, userId);
        if (!attempt.isInProgress()) throw new ConflictException("this test is already submitted");
        TestMeta test = publishedTest(attempt.testId(), userId);
        List<StartedTest.QuestionRow> rows = tests.questionsOf(attempt.testId());
        Map<Integer, AskedQuestion> asked = asked(attempt.testId(), attempt.testStyle(), rows);

        List<ScoredAnswer> scored = new ArrayList<>();
        List<ExperimentAnswer> experiment = new ArrayList<>();
        if (attempt.testMode() == TestMode.PREPARE) {
            Map<Integer, MockTestRepository.AnsweredRow> done = new HashMap<>();
            tests.answeredIn(attemptId).forEach(r -> done.put(r.questionId(), r));
            for (StartedTest.QuestionRow q : rows) {
                MockTestRepository.AnsweredRow r = done.get(q.id());
                Outcome o = r == null ? Outcome.SKIPPED : r.correct() ? Outcome.CORRECT : Outcome.WRONG;
                scored.add(new ScoredAnswer(asked.get(q.id()).askedAs(), q.marks(), o));
            }
        } else {
            Map<Integer, Answer> given = new HashMap<>();
            if (answers != null) answers.forEach(a -> given.put(a.questionId(), a));
            for (StartedTest.QuestionRow q : rows) {
                AskedQuestion aq = asked.get(q.id());
                Answer a = given.get(q.id());
                GivenAnswer g = a == null ? GivenAnswer.of(List.of(), null) : a.given();
                ExperimentAnswer after = experimentOrNull(aq, a);
                if (isBlank(aq, g)) {
                    scored.add(new ScoredAnswer(aq.askedAs(), q.marks(), Outcome.SKIPPED));
                    if (after != null && after.isChange()) experiment.add(after);   // an answer from before was cleared
                    continue;
                }
                boolean right = grade(aq, g);
                // cut options or a pure guess: right by luck is not known, so it stays among the mistakes
                SelfMark mark = after != null ? SelfMark.GUESSED : SelfMark.parseOrNull(a.selfMark());
                recorder.record(new NewAttempt(userId, q.id(), labelsOf(aq, g), natOf(aq, g), right, a.timeMs(), AttemptMode.TEST,
                    attemptId, mark));
                if (after != null) experiment.add(after);
                scored.add(new ScoredAnswer(aq.askedAs(), q.marks(), right ? Outcome.CORRECT : Outcome.WRONG));
            }
        }
        if (answers != null) saveComments(attemptId, answers, asked.keySet());
        tests.saveExperiment(attemptId, experiment);
        tests.saveScore(attemptId, score(attempt.testStyle(), test, scored), timeMs);
        return result(userId, attemptId);
    }

    public TestResult result(long userId, long attemptId) {
        TestAttemptRow a = submittedAttempt(attemptId, userId);
        List<TestResult.QuestionRow> rows = tests.resultQuestions(attemptId, a.testId());
        List<Integer> ids = rows.stream().map(TestResult.QuestionRow::id).toList();
        Map<Integer, AskedQuestion> asked = asked(a.testId(), a.testStyle(), tests.questionsOf(a.testId()));
        Map<Integer, List<SourceView>> sources = bank.sources(ids);
        Map<Integer, TopicLink> links = bank.topicLinks(ids);
        Map<Integer, Revisit> revisits = tests.revisits(attemptId);
        Map<Integer, MistakeLevel> levels = tests.levels(userId, a.testId());
        Set<Integer> notStudied = tests.notStudied(userId, a.testId());
        Map<Integer, ExperimentAnswer> experiment = tests.experiment(attemptId);
        List<TestResult.Question> questions = rows.stream().map(q -> {
            AskedQuestion aq = asked.get(q.id());
            return new TestResult.Question(q, aq.askedAs().name(), aq.options().stream().map(OptionView::of).toList(),
                aq.key().correctLabels().stream().sorted().toList(), sources.getOrDefault(q.id(), List.of()), links.get(q.id()),
                revisits.getOrDefault(q.id(), Revisit.NONE), levels.get(q.id()), notStudied.contains(q.id()),
                experiment.get(q.id()));
        }).toList();
        int nCorrect = a.nCorrect() == null ? 0 : a.nCorrect(), nWrong = a.nWrong() == null ? 0 : a.nWrong();
        TestMeta test = publishedTest(a.testId(), userId);
        return new TestResult(attemptId, test, a.testMode().name(), a.testStyle().name(),
            a.startedAt(), a.submittedAt(), a.timeMs(), a.score(), a.maxScore(), a.nCorrect(), a.nWrong(), a.nUnattempted(),
            TestScore.accuracyPct(nCorrect, nWrong), sectionScores(a.testStyle(), test, rows, asked),
            topicScores(rows), questions, tests.figuresOf(a.testId(), true),
            tests.history(userId, a.testId()), experimentSplit(a.testStyle(), test, rows, asked, experiment));
    }

    /**
     * A question of a finished test solved again on its result page. Saved as a revision try of its own, outside the test, so the
     * test's score and answers stay as they were, while the retest list and the next mocks see it like any other try. Asked and
     * graded the way the test asked it (an APSC-style test asks a numerical question with options).
     */
    @Transactional
    public Reattempt reattempt(long userId, long attemptId, Answer a) {
        TestAttemptRow attempt = submittedAttempt(attemptId, userId);
        AskedQuestion asked = askedIn(attempt, a.questionId());
        GivenAnswer given = a.given();
        if (isBlank(asked, given)) throw new BadRequestException("choose an option or type a number first");
        boolean right = grade(asked, given);
        SelfMark mark = SelfMark.parseOrNull(a.selfMark());
        recorder.record(new NewAttempt(userId, a.questionId(), labelsOf(asked, given), natOf(asked, given), right, a.timeMs(),
            AttemptMode.REVISION, null, mark));
        return new Reattempt(prepared(asked, new MockTestRepository.AnsweredRow(a.questionId(), labelsOf(asked, given),
            natOf(asked, given), right, mark == null ? null : mark.name())), revisit(attemptId, a.questionId()),
            tests.levels(userId, attempt.testId()).get(a.questionId()));
    }

    /** on: the solution was read, one more revisit; off: takes the tick off. Returns the new count. */
    @Transactional
    public Revisit markRevisit(long userId, long attemptId, int questionId, boolean on) {
        checkIn(submittedAttempt(attemptId, userId), questionId);
        if (on) tests.addRead(attemptId, questionId); else tests.clearRevisits(attemptId, questionId);
        return revisit(attemptId, questionId);
    }

    /** The user's tag "Not studied" on a question of a finished test. */
    @Transactional
    public void tagNotStudied(long userId, long attemptId, int questionId, boolean on) {
        checkIn(submittedAttempt(attemptId, userId), questionId);
        tests.setNotStudied(userId, questionId, on);
    }

    // ------------------------------------------------------------------ helpers

    private void checkIn(TestAttemptRow attempt, int questionId) {
        if (!tests.questionIds(attempt.testId()).contains(questionId)) throw new NotFoundException("question not in this test");
    }

    private Revisit revisit(long attemptId, int questionId) {
        return tests.revisits(attemptId).getOrDefault(questionId, Revisit.NONE);
    }

    private TestAttemptRow submittedAttempt(long attemptId, long userId) {
        TestAttemptRow attempt = ownAttempt(attemptId, userId);
        if (!attempt.isSubmitted()) throw new ConflictException("this test is not submitted yet");
        return attempt;
    }

    private AskedQuestion askedIn(TestAttemptRow attempt, int questionId) {
        AskedQuestion q = asked(attempt.testId(), attempt.testStyle(), tests.questionsOf(attempt.testId())).get(questionId);
        if (q == null) throw new NotFoundException("question not in this test");
        return q;
    }

    /** Null when the switch "Experiment" was off, or the answer is not from after it. */
    private ExperimentAnswer experimentOrNull(AskedQuestion q, Answer a) {
        ExperimentAnswer.Part part = a == null || a.experiment() == null ? null : ExperimentAnswer.Part.parseOrNull(a.experiment().part());
        if (part == null) return null;
        List<String> labels = a.experiment().beforeLabels();
        GivenAnswer before = GivenAnswer.of(labels == null ? List.of() : labels, a.experiment().beforeNat());
        Boolean beforeCorrect;
        try {
            beforeCorrect = isBlank(q, before) ? null : grade(q, before);
        } catch (BadRequestException e) {
            beforeCorrect = null;   // an odd first answer must not stop the submit
        }
        return new ExperimentAnswer(q.questionId(), part, beforeCorrect);
    }

    private static ExperimentSplit experimentSplit(TestStyle style, TestMeta test, List<TestResult.QuestionRow> rows,
                                                   Map<Integer, AskedQuestion> asked, Map<Integer, ExperimentAnswer> experiment) {
        return ExperimentSplit.of(rows.stream().map(q -> new ExperimentSplit.Final(q.id(),
                new ScoredAnswer(asked.get(q.id()).askedAs(), q.marks(), outcome(q.correct())))).toList(),
            experiment.values(), answers -> score(style, test, answers));
    }

    private static Outcome outcome(Boolean correct) {
        return correct == null ? Outcome.SKIPPED : correct ? Outcome.CORRECT : Outcome.WRONG;
    }

    private void saveComments(long attemptId, List<Answer> answers, Set<Integer> questionsOfTest) {
        Map<Integer, String> comments = new LinkedHashMap<>();
        for (Answer a : answers) {
            String c = TestComment.cleanOrNull(a.comment());
            if (c != null && questionsOfTest.contains(a.questionId())) comments.put(a.questionId(), c);
        }
        tests.saveComments(attemptId, comments);
    }

    private TestMeta publishedTest(int testId, long userId) {
        return tests.publishedTest(testId, userId).orElseThrow(() -> new NotFoundException("test not found"));
    }

    private TestAttemptRow ownAttempt(long attemptId, long userId) {
        return tests.attempt(attemptId, userId).orElseThrow(() -> new NotFoundException("attempt not found"));
    }

    /** How each question of the test is asked in this style. */
    private Map<Integer, AskedQuestion> asked(int testId, TestStyle style, List<StartedTest.QuestionRow> rows) {
        Map<Integer, List<OptionRow>> options = tests.optionsOf(testId);
        Map<Integer, List<OptionRow>> mcq = tests.mcqOptionsOf(testId);
        Map<Integer, AskedQuestion> out = new LinkedHashMap<>();
        for (StartedTest.QuestionRow q : rows) {
            out.put(q.id(), AskedQuestion.of(style, q.id(), AnswerType.valueOf(q.answerType()), options.get(q.id()),
                mcq.get(q.id()), q.natMin(), q.natMax()));
        }
        return out;
    }

    private static boolean isBlank(AskedQuestion q, GivenAnswer g) {
        return q.askedAs() == AnswerType.NAT ? g.natValue() == null : !g.hasOptions();
    }

    private boolean grade(AskedQuestion q, GivenAnswer g) {
        try {
            return grading.isCorrect(q.key(), g);
        } catch (BadRequestException e) {
            throw new BadRequestException("unknown option for question " + q.questionId());
        }
    }

    private static String labelsOf(AskedQuestion q, GivenAnswer g) { return q.askedAs() == AnswerType.NAT ? null : g.chosenLabels(); }

    private static BigDecimal natOf(AskedQuestion q, GivenAnswer g) { return q.askedAs() == AnswerType.NAT ? g.natValue() : null; }

    private List<PreparedAnswer> preparedAnswers(long attemptId, Map<Integer, AskedQuestion> asked) {
        return tests.answeredIn(attemptId).stream().filter(r -> asked.containsKey(r.questionId()))
            .map(r -> prepared(asked.get(r.questionId()), r)).toList();
    }

    private PreparedAnswer prepared(AskedQuestion q, MockTestRepository.AnsweredRow r) {
        AnswerReview review = bank.review(q.questionId());
        List<SourceView> sources = bank.sources(List.of(q.questionId())).getOrDefault(q.questionId(), List.of());
        TopicLink link = bank.topicLinks(List.of(q.questionId())).get(q.questionId());
        return new PreparedAnswer(q.questionId(), r.chosenLabels(), r.natValue(), r.correct(), r.selfMark(),
            q.key().correctLabels().stream().sorted().toList(), review.natMin(), review.natMax(), review.solutionMd(),
            review.answerStatus(), sources, link);
    }

    private static TestScore score(TestStyle style, TestMeta test, List<ScoredAnswer> scored) {
        if (style == TestStyle.GATE) return TestScore.gate(scored);
        int correct = 0, wrong = 0, skipped = 0;
        for (ScoredAnswer s : scored) {
            switch (s.outcome()) {
                case CORRECT -> correct++;
                case WRONG -> wrong++;
                case SKIPPED -> skipped++;
            }
        }
        BigDecimal right = test.marksCorrect() == null ? APSC_RIGHT : test.marksCorrect();
        BigDecimal minus = test.marksWrong() == null ? APSC_WRONG : test.marksWrong();
        return TestScore.of(right, minus, correct, wrong, skipped);
    }

    /** APSC style: the test's own time, else 1.2 min per question. GATE style: 1.8 min per mark (100 marks = 3 h). */
    private static int timeLimitMin(TestMeta test, TestStyle style, List<StartedTest.QuestionRow> rows) {
        if (style == TestStyle.APSC) {
            if (test.durationMin() != null) return test.durationMin();
            return APSC_MIN_PER_QUESTION.multiply(BigDecimal.valueOf(rows.size())).setScale(0, RoundingMode.CEILING).intValue();
        }
        BigDecimal marks = rows.stream().map(r -> r.marks() == null ? BigDecimal.ONE : r.marks()).reduce(BigDecimal.ZERO, BigDecimal::add);
        return Math.max(1, GATE_MIN_PER_MARK.multiply(marks).setScale(0, RoundingMode.CEILING).intValue());
    }

    /** Each section marked on its own, in the order of the paper; empty when the test has fewer than two sections. */
    static List<SectionScore> sectionScores(TestStyle style, TestMeta test, List<TestResult.QuestionRow> rows, Map<Integer, AskedQuestion> asked) {
        Map<String, List<ScoredAnswer>> bySection = new LinkedHashMap<>();
        for (TestResult.QuestionRow q : rows) {
            if (q.section() == null) continue;
            bySection.computeIfAbsent(q.section(), k -> new ArrayList<>())
                .add(new ScoredAnswer(asked.get(q.id()).askedAs(), q.marks(), outcome(q.correct())));
        }
        if (bySection.size() < 2) return List.of();
        List<SectionScore> out = new ArrayList<>();
        bySection.forEach((name, answers) -> {
            TestScore s = score(style, test, answers);
            out.add(new SectionScore(name, answers.size(), s.correct(), s.wrong(), s.skipped(), s.score(), s.maxScore()));
        });
        return out;
    }

    private static List<TestResult.TopicScore> topicScores(List<TestResult.QuestionRow> rows) {
        record Tally(String slug, String name, int sort, int[] n) {}   // n = total, correct, wrong, skipped
        Map<String, Tally> byTopic = new LinkedHashMap<>();
        for (TestResult.QuestionRow q : rows) {
            Tally t = byTopic.computeIfAbsent(q.topicSlug(), k -> new Tally(k, q.topic(), q.topicSort(), new int[4]));
            t.n()[0]++;
            t.n()[q.correct() == null ? 3 : Boolean.TRUE.equals(q.correct()) ? 1 : 2]++;
        }
        List<TestResult.TopicScore> out = new ArrayList<>();
        byTopic.values().forEach(t -> out.add(new TestResult.TopicScore(t.slug(), t.name(), t.sort(), t.n()[0], t.n()[1], t.n()[2], t.n()[3])));
        out.sort(Comparator.comparingInt(TestResult.TopicScore::sort));
        return out;
    }
}
