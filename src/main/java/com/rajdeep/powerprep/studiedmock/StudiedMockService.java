package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.mocktest.MockTestService;
import com.rajdeep.powerprep.mocktest.StartedTest;
import com.rajdeep.powerprep.mocktest.TestMode;
import com.rajdeep.powerprep.mocktest.TestStyle;
import com.rajdeep.powerprep.studiedmock.StudiedMockRepository.Section;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.security.SecureRandom;
import java.util.HexFormat;
import java.util.LinkedHashSet;
import java.util.List;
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
    /** The two sections of a full mock, each with its own score. */
    static final String PAPER_ONE = "Paper I", GENERAL_STUDIES = "General Studies";

    private final StudiedMockRepository repo;
    private final MockTestService tests;

    public StudiedMockService(StudiedMockRepository repo, MockTestService tests) {
        this.repo = repo;
        this.tests = tests;
    }

    /** Questions of a full and of a half APGCL-pattern mock, General Studies included (a mock may have a few fewer). */
    public static final int APGCL_QUESTIONS = 120, APGCL_HALF_QUESTIONS = 60;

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
     * of APGCL 2023 ({@link ApgclMockPicker}), then 20 General Studies ones as a section of their own ({@link GsMix}).
     * {@code half}: the weeknight one, about 50 and 10.
     */
    @Transactional
    public StartedTest startApgclMock(long userId, boolean half, String mode, String style) {
        SecureRandom random = new SecureRandom();
        List<Integer> picked = ApgclMockPicker.pick(repo.apgclCandidates(userId), half, random);
        if (picked.isEmpty()) throw new BadRequestException("No past questions are written yet.");
        List<Integer> gs = GsMix.pick(repo.gsCandidates(userId), half, random);
        String title = "APGCL-pattern " + (half ? "half" : "full") + " mock (" + picked.size() + " Q"
            + (gs.isEmpty() ? "" : " + " + gs.size() + " GS") + ")";
        String description = "Set as an APSC examiner would: short four-option past questions on topics the APSC electrical papers "
            + "have asked, with the subjects, sources (43% GATE 1992-2006, 33% newer GATE, 24% past APSC papers) and level of "
            + "APGCL 2023. Untried questions first. It is a judgement from past papers, not a promise. The General Studies questions "
            + "at the end have their own score: emotional intelligence, easy reasoning, English and GK. The real paper gives "
            + "1.5 marks a question and cuts a quarter for a wrong one.";
        return startOwn(userId, half ? "apgcl-half" : "apgcl",
            List.of(new Section(PAPER_ONE, picked), new Section(GENERAL_STUDIES, gs)), title, description, mode, style);
    }

    private StartedTest startOwn(long userId, String kind, List<Section> sections, String title, String description,
                                 String mode, String style) {
        List<Integer> all = sections.stream().flatMap(s -> s.questionIds().stream()).toList();
        String code = JdbcStudiedMockRepository.CODE_PREFIX + userId + ":" + kind + ":" + hash(all);
        Integer existing = repo.testIdByCode(code);
        int testId = existing != null ? existing : repo.createTest(code, title, description, userId, sections);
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

        List<Integer> picked = repo.pick(userId, chosen, pyqOnly, length);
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
