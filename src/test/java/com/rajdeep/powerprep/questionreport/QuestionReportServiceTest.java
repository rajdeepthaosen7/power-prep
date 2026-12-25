package com.rajdeep.powerprep.questionreport;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.auth.AppUser;
import com.rajdeep.powerprep.auth.UserRepository;
import com.rajdeep.powerprep.common.error.NotFoundException;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.QuestionBank;
import java.lang.reflect.Proxy;
import java.time.Clock;
import java.time.Instant;
import java.time.ZoneOffset;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class QuestionReportServiceTest {
    private static final long OWNER = 1, OTHER = 2;
    private static final Instant T0 = Instant.parse("2026-12-25T10:00:00Z");

    private final List<QuestionReportRepository.Row> rows = new ArrayList<>();
    private int fixedCalls;

    private final QuestionReportRepository repo = new QuestionReportRepository() {
        @Override public boolean questionExists(int id) { return id < 100; }
        @Override public void add(long userId, NewReport r) { rows.addFirst(row(rows.size() + 1, userId, r.questionId(), r.comment(), null)); }
        @Override public List<Row> list(Long userId) { return rows.stream().filter(r -> userId == null || r.userId() == userId).toList(); }
        @Override public int markFixed(int id) { fixedCalls++; return id == 7 ? 1 : 0; }
        @Override public int reopen(int id) { return 0; }
    };

    /** Answers only what the list asks for. */
    private final QuestionBank bank = stub(QuestionBank.class, Map.of(
        "options", Map.of(7, List.of(new OptionRow(7, "A", "one", false), new OptionRow(7, "B", "two", true))),
        "sources", Map.of(), "figuresOfQuestions", Map.of("f1", "<svg/>")));

    private final UserRepository users = stub(UserRepository.class, Map.of());

    private final QuestionReportService service = new QuestionReportService(repo, bank, users, Clock.fixed(T0, ZoneOffset.UTC));

    @SuppressWarnings("unchecked")
    private static <T> T stub(Class<T> type, Map<String, Object> answers) {
        return (T) Proxy.newProxyInstance(type.getClassLoader(), new Class<?>[] {type}, (p, m, args) -> {
            if (m.getName().equals("findById")) return Optional.of(new AppUser((long) args[0], "a@b.c", "A", null, (long) args[0] == OWNER ? "ADMIN" : "USER", "APPROVED"));
            if (answers.containsKey(m.getName())) return answers.get(m.getName());
            throw new UnsupportedOperationException(m.getName());
        });
    }

    private static QuestionReportRepository.Row row(long id, long user, int question, String comment, Instant fixedAt) {
        return new QuestionReportRepository.Row(id, user, "User " + user, question, comment, "Study", "/study", T0.plusSeconds(id), fixedAt,
            question * 10, "key-" + question, "PYQ", "MCQ", "stem", "Signals", "Fourier", "Convolution");
    }

    @Test
    void reportsOfOneQuestionAreOneEntryAndOpenOnesComeFirst() {
        rows.add(row(4, OWNER, 8, "", T0));               // fixed, although it was reported last
        rows.add(row(3, OWNER, 7, "still wrong", null));
        rows.add(row(2, OWNER, 9, "", null));
        rows.add(row(1, OWNER, 7, "symbols lost", T0));   // reported, fixed, and reported again: open
        QuestionReports r = service.list(OWNER);
        assertEquals(List.of(7, 9, 8), r.questions().stream().map(QuestionReports.Question::id).toList());
        assertEquals(2, r.open());
        assertEquals(1, r.fixed());
        QuestionReports.Question q = r.questions().getFirst();
        assertTrue(q.open());
        assertNull(q.fixedAt());
        assertEquals(List.of("still wrong", "symbols lost"), q.reports().stream().map(QuestionReports.Report::comment).toList());
        assertEquals(T0, r.questions().getLast().fixedAt());
    }

    @Test
    void theRightAnswerIsNotInTheList() {
        rows.add(row(1, OWNER, 7, "", null));
        assertEquals(List.of(new OptionView("A", "one"), new OptionView("B", "two")), service.list(OWNER).questions().getFirst().options());
    }

    @Test
    void othersSeeOnlyTheirOwnReportsAndCannotMarkFixed() {
        rows.add(row(2, OTHER, 7, "theirs", null));
        rows.add(row(1, OWNER, 9, "mine", null));
        QuestionReports theirs = service.list(OTHER);
        assertEquals(List.of(7), theirs.questions().stream().map(QuestionReports.Question::id).toList());
        assertFalse(theirs.canFix());
        assertThrows(NotFoundException.class, () -> service.setFixed(OTHER, 7, true));
        assertEquals(0, fixedCalls);

        QuestionReports all = service.list(OWNER);
        assertTrue(all.canFix());
        assertEquals("User 2", all.questions().get(0).reports().getFirst().by());
        assertNull(all.questions().get(1).reports().getFirst().by());
    }

    @Test
    void unknownQuestionsAndEmptyFixesAreRefused() {
        assertThrows(NotFoundException.class, () -> service.report(OWNER, NewReport.of(100, "", "", "")));
        assertTrue(rows.isEmpty());
        service.report(OWNER, NewReport.of(7, "", "", ""));
        assertEquals(1, rows.size());
        service.setFixed(OWNER, 7, true);
        assertThrows(NotFoundException.class, () -> service.setFixed(OWNER, 9, true));
    }
}
