package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import com.rajdeep.powerprep.mocktest.MockTestService;
import com.rajdeep.powerprep.mocktest.StartedTest;
import com.rajdeep.powerprep.mocktest.TestMode;
import com.rajdeep.powerprep.mocktest.TestStyle;
import com.rajdeep.powerprep.studiedmock.StudiedMockRepository.Section;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.security.SecureRandom;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;
import java.util.HexFormat;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.stream.Collectors;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * A mock built on the spot from the chapters the user marked studied (owner, 21 Dec 2026: "dynamically create a mock
 * collecting questions from chapters I marked studied"). The questions are spread evenly over the chosen chapters, and
 * the ones answered wrong last time come first, then the untried and unsure ones. Each new mock is the user's own test
 * (kind PYQ_SET, code "own:<user>:studied:<hash>"), run like any other test.
 */
@Service
public class StudiedMockService {
    private static final int TITLE_CHAPTERS = 4;
    /** The electrical section of the few mocks that also had General Studies questions (made on 25 December 2026 only). */
    static final String PAPER_ONE = "Paper I";

    private final StudiedMockRepository repo;
    private final MockTestService tests;

    public StudiedMockService(StudiedMockRepository repo, MockTestService tests) {
        this.repo = repo;
        this.tests = tests;
    }

    /** Questions of a full and of a half APGCL-pattern mock, Paper I or Paper II (a mock may have a few fewer). */
    public static final int APGCL_QUESTIONS = 100, APGCL_HALF_QUESTIONS = 50;

    /** A wrong-answers sprint asks at most this many (the whole retest list when it is smaller). */
    static final int SPRINT_MAX = 150;

    public StudiedMockSummary summary(long userId) {
        return new StudiedMockSummary(repo.studiedChapters(userId), repo.mocks(userId), repo.wrongOpen(userId), repo.oldGate(userId));
    }

    /**
     * Wrong-answers sprint (owner, 21 Dec 2026): a timed set of the Paper I questions on the retest list, the ones
     * wrong last time first. {@code length} null = all of them (at most {@value #SPRINT_MAX}).
     */
    @Transactional
    public StartedTest startWrongSprint(long userId, Integer length, String mode, String style) {
        int n = length == null ? SPRINT_MAX : length;
        if (n < StudiedMockRequest.MIN || n > SPRINT_MAX) throw new BadRequestException("length must be " + StudiedMockRequest.MIN + " to " + SPRINT_MAX);
        List<Integer> picked = repo.pickWrong(userId, n);
        if (picked.isEmpty()) throw new BadRequestException("Your retest list is empty: nothing to put in a sprint.");
        String title = "Wrong-answers sprint (" + picked.size() + " Q)";
        String description = "Paper I questions on your retest list: wrong last time first, then the ones you guessed or did not know.";
        return startOwn(userId, "wrong", List.of(new Section(null, picked)), title, description, mode, style);
    }

    /**
     * APGCL-pattern mock (owner, 21 and 25 Dec 2026): about 100 likely past questions in the subject, source and level mix
     * of APGCL 2023 ({@link ApgclMockPicker}). Electrical only: General Studies is a mock of its own ({@link #startGsMock}).
     * {@code half}: about 50.
     */
    @Transactional
    public StartedTest startApgclMock(long userId, boolean half, String mode, String style) {
        SecureRandom random = new SecureRandom();
        List<MockCandidate> pool = repo.apgclCandidates(userId);
        List<Integer> picked = ApgclMockPicker.pick(pool, new SameQuestions(repo.texts(userId, pool.stream().map(MockCandidate::id).toList())), half, Instant.now(), random);
        if (picked.isEmpty()) throw new BadRequestException("No past questions are written yet.");
        String title = "APGCL-pattern " + (half ? "half" : "full") + " mock (" + picked.size() + " Q)";
        String description = "Set as an APSC examiner would: short four-option past questions on topics the APSC electrical papers "
            + "have asked, with the subjects, sources (43% GATE 1992-2006, 33% newer GATE, 24% past APSC papers) and level of "
            + "APGCL 2023. About 80 of 100 are new to you, 10 went wrong or were left blank before, and 10 were right before. It is a judgement from past papers, not a promise. The real paper gives "
            + "1.5 marks a question and cuts a quarter for a wrong one.";
        return startOwn(userId, half ? "apgcl-half" : "apgcl", List.of(new Section(null, picked)), title, description, mode, style);
    }

    /** Paper II mock in the shape of APGCL 2023 (owner, 25 Dec 2026: a General Studies mock at 9 PM): {@link GsMix}. */
    @Transactional
    public StartedTest startGsMock(long userId, boolean half, String mode, String style) {
        List<GsCandidate> pool = repo.gsCandidates(userId);
        List<Section> sections = GsMix.pick(pool, new SameQuestions(repo.texts(userId, pool.stream().map(GsCandidate::id).toList())), half, new SecureRandom());
        if (sections.isEmpty()) throw new BadRequestException("No past General Studies questions are written yet.");
        int n = sections.stream().mapToInt(s -> s.questionIds().size()).sum();
        String title = "Paper II (GS) APGCL-pattern " + (half ? "half" : "full") + " mock (" + n + " Q)";
        String parts = sections.stream().map(s -> s.name() + " " + s.questionIds().size()).collect(Collectors.joining(", "));
        int empty = GsMix.size(half) - n;
        String description = "Past questions only, in the four parts of APGCL 2023 Paper II: " + parts + ". "
            + (empty > 0 ? empty + " fewer than planned, because no more past questions fit. " : "")
            + "New ones and the ones you got wrong come first, and some you have seen come back. None of them is hard.";
        return startOwn(userId, half ? "gs-half" : "gs", sections, title, description, mode, style);
    }

    public List<GrowingMock.Try> growingTries(long userId) { return repo.growingTries(userId); }

    /**
     * Growing GATE mock {@code no} (1 to 6), always in GATE style: made at the first press, the same questions after that
     * ({@link GrowingMockPicker}).
     */
    @Transactional
    public StartedTest startGrowing(long userId, int no, String mode) {
        GrowingMock mock = GrowingMock.of(no);
        String code = JdbcStudiedMockRepository.growingCode(userId, String.valueOf(no));
        Integer testId = repo.testIdByCode(code);
        if (testId == null) {
            List<GrowingMock.Candidate> pool = repo.growingCandidates(userId);
            List<GrowingMock.Section> sections = GrowingMockPicker.pick(mock, pool, repo.linked().sets(),
                new SameQuestions(repo.texts(userId, pool.stream().map(GrowingMock.Candidate::id).toList())), new SecureRandom());
            testId = repo.createGrowing(code, "GATE growing mock " + no, "Past questions of GATE EE " + GrowingMock.FIRST_YEAR + " to "
                + GrowingMock.LAST_YEAR + ": " + GrowingMockPicker.mix(no) + ".", userId, sections);
        }
        return tests.start(userId, testId, TestMode.parseOrTest(mode), TestStyle.GATE);
    }

    /**
     * One level of the mistakes as a set (owner, 27 Dec 2026): Level 1, or what is open today of Level 2 (a question opens there the
     * day after it was right). {@code subject} and {@code attemptId}: only those of one subject or of one finished test.
     */
    @Transactional
    public StartedTest startLevel(long userId, int level, String subject, Long attemptId, Integer length, String mode, String style) {
        if (level != 1 && level != 2) throw new BadRequestException("level must be 1 or 2");
        int n = length == null ? SPRINT_MAX : length;
        if (n < 1 || n > SPRINT_MAX) throw new BadRequestException("length must be 1 to " + SPRINT_MAX);
        List<Integer> ids = repo.pickLevel(userId, level, subject == null || subject.isBlank() ? null : subject, attemptId, n);
        if (ids.isEmpty()) throw new BadRequestException("Nothing to solve in Level " + level + " today.");
        return startOwn(userId, "level", List.of(new Section(null, ids)), "Level " + level + " mistakes (" + ids.size() + " Q)",
            level == 1 ? "Wrong, guessed or left blank. Right and sure moves a question to Level 2." : "Right once already. Right and sure again clears a question.", mode, style);
    }

    /** The day's easy mistakes: this many electrical ones and this many of Paper II. */
    static final int EASY_ELECTRICAL = 15, EASY_GENERAL = 5;

    /**
     * 20 easy questions that went wrong before, to start each of the last days before APGCL with (owner, 30 Dec 2026). One set a day, so
     * pressing it again carries on with the same questions. A day ends at 4 AM in India, as on the week plan.
     */
    @Transactional
    public StartedTest startEasyMistakes(long userId, String mode, String style) {
        LocalDate day = planDay(Instant.now());
        String code = JdbcStudiedMockRepository.CODE_PREFIX + userId + ":easy:" + day;
        List<Integer> ids = repo.testIdByCode(code) != null ? List.of() : repo.pickEasyMistakes(userId, EASY_ELECTRICAL, EASY_GENERAL);
        if (ids.isEmpty() && repo.testIdByCode(code) == null) throw new BadRequestException("No easy mistake is left to solve. Well done.");
        return startCoded(userId, code, List.of(new Section(null, ids)), "Easy mistakes, " + day.format(DAY_NAME) + " (" + ids.size() + " Q)",
            "Easy questions that went wrong, were guessed or left blank before, topic by topic.", mode, style);
    }

    private static final DateTimeFormatter DAY_NAME = DateTimeFormatter.ofPattern("d MMMM", Locale.ENGLISH);

    static LocalDate planDay(Instant now) { return now.minus(4, ChronoUnit.HOURS).atZone(ZoneId.of("Asia/Kolkata")).toLocalDate(); }

    /**
     * The mistakes of one submitted test again (owner, 25 Dec 2026: "then also solve the mistakes I have done"): what was
     * wrong or left blank, in the test's order. One set per attempt, so pressing it again carries on or repeats the same set.
     */
    @Transactional
    public StartedTest startMistakes(long userId, long attemptId, String mode, String style) {
        String of = repo.submittedTitle(userId, attemptId);
        if (of == null) throw new NotFoundException("no finished test with this number");
        List<Integer> ids = repo.mistakesOf(userId, attemptId);
        if (ids.isEmpty()) throw new BadRequestException("Nothing was wrong or left blank in this test.");
        String code = JdbcStudiedMockRepository.CODE_PREFIX + userId + ":fix:" + attemptId;
        return startCoded(userId, code, List.of(new Section(null, ids)), "Mistakes again (" + ids.size() + " Q): " + of,
            "What you got wrong or left blank in that test.", mode, style);
    }

    private StartedTest startOwn(long userId, String kind, List<Section> sections, String title, String description,
                                 String mode, String style) {
        List<Integer> all = sections.stream().flatMap(s -> s.questionIds().stream()).toList();
        String code = JdbcStudiedMockRepository.CODE_PREFIX + userId + ":" + kind + ":" + hash(all);
        return startCoded(userId, code, sections, title, description, mode, style);
    }

    /** The parts of a linked set always stand side by side, in the order of the paper ({@link LinkedQuestions}). */
    private StartedTest startCoded(long userId, String code, List<Section> sections, String title, String description, String mode, String style) {
        Integer existing = repo.testIdByCode(code);
        LinkedQuestions linked = existing != null ? LinkedQuestions.NONE : repo.linked();
        int testId = existing != null ? existing : repo.createTest(code, title, description, userId,
            sections.stream().map(s -> new Section(s.name(), linked.sideBySide(s.questionIds()))).toList());
        return tests.start(userId, testId, TestMode.parseOrTest(mode), TestStyle.parseOrApsc(style));
    }

    @Transactional
    public StartedTest start(long userId, StudiedMockRequest request) {
        int length = request.lengthOrDefault();
        boolean pyqOnly = request.pyqOnly();
        TestMode mode = TestMode.parseOrTest(request.mode());
        TestStyle style = TestStyle.parseOrApsc(request.style());
        Set<Integer> studied = repo.studiedChapters(userId).stream().map(StudiedMockSummary.Chapter::chapterId)
            .collect(Collectors.toCollection(LinkedHashSet::new));
        if (studied.isEmpty()) throw new BadRequestException("Mark a chapter as studied first (the button at the end of a chapter).");
        Set<Integer> chosen = new LinkedHashSet<>(request.chapters());
        if (chosen.isEmpty()) chosen = studied;
        else if (!studied.containsAll(chosen)) throw new BadRequestException("Choose only chapters you have marked studied.");

        List<Integer> picked = repo.linked().first(repo.pick(userId, chosen, pyqOnly, StudiedMockRepository.ALL), length);
        if (picked.isEmpty()) throw new BadRequestException("These chapters have no questions for a mock yet.");
        List<String> names = repo.chapterNames(chosen);
        String title = titleOf(names, picked.size());
        String description = "Made from your studied chapters: " + String.join(", ", names) + ". "
            + (pyqOnly ? "Past questions only." : "Past questions and our own mock questions.")
            + " Questions you got wrong last time come first, then the ones you have not tried.";
        return startOwn(userId, "studied", List.of(new Section(null, picked)), title, description, mode.name(), style.name());
    }

    static String titleOf(List<String> chapters, int questions) {
        String which = chapters.size() <= TITLE_CHAPTERS ? String.join(", ", chapters)
            : String.join(", ", chapters.subList(0, TITLE_CHAPTERS)) + " and " + (chapters.size() - TITLE_CHAPTERS) + " more";
        return "Studied-chapters mock (" + questions + " Q): " + which;
    }

    private static String hash(List<Integer> ids) {
        String text = ids.stream().map(String::valueOf).collect(Collectors.joining(","));
        try {
            byte[] d = MessageDigest.getInstance("SHA-256").digest(text.getBytes(StandardCharsets.UTF_8));
            return HexFormat.of().formatHex(d, 0, 8);
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException(e);
        }
    }
}
