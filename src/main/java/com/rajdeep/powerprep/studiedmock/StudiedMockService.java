package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.mocktest.MockTestService;
import com.rajdeep.powerprep.mocktest.StartedTest;
import com.rajdeep.powerprep.mocktest.TestMode;
import com.rajdeep.powerprep.mocktest.TestStyle;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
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

    private final StudiedMockRepository repo;
    private final MockTestService tests;

    public StudiedMockService(StudiedMockRepository repo, MockTestService tests) {
        this.repo = repo;
        this.tests = tests;
    }

    public StudiedMockSummary summary(long userId) {
        return new StudiedMockSummary(repo.studiedChapters(userId), repo.mocks(userId));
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
        String code = JdbcStudiedMockRepository.CODE_PREFIX + userId + ":studied:" + hash(picked);
        Integer existing = repo.testIdByCode(code);
        int testId = existing != null ? existing : repo.createTest(code, title, description, userId, picked);
        return tests.start(userId, testId, mode, style);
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
