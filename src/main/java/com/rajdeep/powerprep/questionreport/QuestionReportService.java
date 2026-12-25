package com.rajdeep.powerprep.questionreport;

import com.rajdeep.powerprep.auth.AppUser;
import com.rajdeep.powerprep.auth.UserRepository;
import com.rajdeep.powerprep.common.error.NotFoundException;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.SourceView;
import com.rajdeep.powerprep.questionreport.QuestionReportRepository.Row;
import java.time.Clock;
import java.time.Instant;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * Questions the user found broken (symbols lost, figure missing, wrong text), reported from wherever the question shows.
 * Reporting touches nothing else: no attempt, no test, no answer. Everyone sees their own reports; the admin sees all
 * and marks a question fixed.
 */
@Service
public class QuestionReportService {
    private final QuestionReportRepository reports;
    private final QuestionBank bank;
    private final UserRepository users;
    private final Clock clock;

    public QuestionReportService(QuestionReportRepository reports, QuestionBank bank, UserRepository users, Clock clock) {
        this.reports = reports;
        this.bank = bank;
        this.users = users;
        this.clock = clock;
    }

    public record Reported(int questionId) {}

    @Transactional
    public Reported report(long userId, NewReport report) {
        if (!reports.questionExists(report.questionId())) throw new NotFoundException("no such question");
        reports.add(userId, report);
        return new Reported(report.questionId());
    }

    public QuestionReports list(long userId) {
        boolean admin = isAdmin(userId);
        List<Row> rows = reports.list(admin ? null : userId);
        Map<Integer, List<Row>> byQuestion = rows.stream()
            .collect(Collectors.groupingBy(Row::questionId, LinkedHashMap::new, Collectors.toList()));
        Map<Integer, List<OptionRow>> options = bank.options(byQuestion.keySet());
        Map<Integer, List<SourceView>> sources = bank.sources(byQuestion.keySet());
        List<QuestionReports.Question> questions = byQuestion.values().stream()
            .map(rs -> question(userId, rs, options, sources))
            .sorted(Comparator.comparing(QuestionReports.Question::open).reversed())   // stable: the latest report stays first
            .toList();
        long open = questions.stream().filter(QuestionReports.Question::open).count();
        return new QuestionReports(clock.instant(), open, questions.size() - open, admin, questions,
            bank.figuresOfQuestions(byQuestion.keySet()));
    }

    /** {@code rows}: all reports of one question, newest first. */
    private static QuestionReports.Question question(long userId, List<Row> rows, Map<Integer, List<OptionRow>> options,
                                                     Map<Integer, List<SourceView>> sources) {
        Row q = rows.getFirst();
        boolean open = rows.stream().anyMatch(r -> r.fixedAt() == null);
        Instant fixedAt = open ? null : rows.stream().map(Row::fixedAt).max(Comparator.naturalOrder()).orElseThrow();
        return new QuestionReports.Question(q.questionId(), q.num(), q.contentKey(), q.origin(), q.answerType(), q.stemMd(),
            options.getOrDefault(q.questionId(), List.of()).stream().map(OptionView::of).toList(),
            sources.getOrDefault(q.questionId(), List.of()), q.subjectName(), q.chapterName(), q.topicName(), open, fixedAt,
            q.createdAt(), rows.stream().map(r -> new QuestionReports.Report(r.id(), r.createdAt(), r.place(), r.path(),
                r.comment(), r.fixedAt(), r.userId() == userId ? null : r.userName())).toList());
    }

    /** Marks the question's open reports as fixed, or opens the last fixed ones again. Admin only. */
    @Transactional
    public void setFixed(long userId, int questionId, boolean fixed) {
        // the same answer as for a question without reports, so nothing is told to others
        if (!isAdmin(userId)) throw new NotFoundException("no report of this question");
        int changed = fixed ? reports.markFixed(questionId) : reports.reopen(questionId);
        if (changed == 0) throw new NotFoundException(fixed ? "no open report of this question" : "no fixed report of this question");
    }

    private boolean isAdmin(long userId) {
        return users.findById(userId).map(AppUser::isAdmin).orElse(false);
    }
}
