package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.mocktest.MockTestService;
import com.rajdeep.powerprep.mocktest.StartedTest;
import com.rajdeep.powerprep.mocktest.TestMode;
import com.rajdeep.powerprep.mocktest.TestStyle;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.Map;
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

    private final StudiedMockRepository repo;
    private final MockTestService tests;

    public StudiedMockService(StudiedMockRepository repo, MockTestService tests) {
        this.repo = repo;
        this.tests = tests;
    }

    /**
     * The APGCL pattern (owner, 21 Dec 2026, "APGCL-pattern full mock"): how many questions each Paper I subject had in
     * APGCL 2023 (content/analysis, also the /strategy page). 100 in all.
     */
    static final Map<String, Integer> APGCL_2023 = apgcl2023();

    private static Map<String, Integer> apgcl2023() {
        Map<String, Integer> m = new LinkedHashMap<>();
        m.put("power-systems", 17);
        m.put("electrical-machines", 15);
        m.put("control-systems", 13);
        m.put("signals-systems", 12);
        m.put("power-electronics", 11);
        m.put("measurements", 10);
        m.put("analog-digital", 9);
        m.put("electric-circuits", 7);
        m.put("electromagnetic-fields", 4);
        m.put("8085-microprocessor", 2);
        return Collections.unmodifiableMap(m);
    }

    /** Questions in the APGCL-pattern full mock. */
    public static final int APGCL_QUESTIONS = APGCL_2023.values().stream().mapToInt(Integer::intValue).sum();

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
        return startOwn(userId, "wrong", picked, title, description, mode, style);
    }

    /**
     * APGCL-pattern full mock (owner, 21 Dec 2026): 100 past questions (GATE and APSC papers) spread over the subjects
     * as APGCL 2023 asked them; inside a subject the untried ones first, then the ones wrong last time.
     */
    @Transactional
    public StartedTest startApgclMock(long userId, String mode, String style) {
        List<Integer> picked = new ArrayList<>();
        APGCL_2023.forEach((subject, count) -> picked.addAll(repo.pickSubject(userId, subject, count, picked)));
        if (picked.isEmpty()) throw new BadRequestException("No past questions are written yet.");
        String title = "APGCL-pattern full mock (" + picked.size() + " Q)";
        String description = "Subjects as APGCL 2023 asked them: Power Systems 17, Machines 15, Control 13, Signals 12, "
            + "Power Electronics 11, Measurements 10, Analog & Digital 9, Circuits 7, EMF 4, 8085 2. "
            + "Questions you have not tried come first. The real paper gives 1.5 marks a question and cuts a quarter for a wrong one.";
        return startOwn(userId, "apgcl", picked, title, description, mode, style);
    }

    private StartedTest startOwn(long userId, String kind, List<Integer> picked, String title, String description,
                                 String mode, String style) {
        String code = JdbcStudiedMockRepository.CODE_PREFIX + userId + ":" + kind + ":" + hash(picked);
        Integer existing = repo.testIdByCode(code);
        int testId = existing != null ? existing : repo.createTest(code, title, description, userId, picked);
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
        return startOwn(userId, "studied", picked, title, description, mode.name(), style.name());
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
