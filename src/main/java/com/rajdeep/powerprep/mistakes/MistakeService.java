package com.rajdeep.powerprep.mistakes;

import com.rajdeep.powerprep.common.error.NotFoundException;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.SourceView;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * Mistake log: every question the user got wrong (Study or Tests), with a one-tap reason.
 * A mistake stays open (on the retest list) until RetestRule clears it: right and sure on two different days.
 */
@Service
public class MistakeService {
    private final MistakeRepository mistakes;
    private final QuestionBank bank;

    public MistakeService(MistakeRepository mistakes, QuestionBank bank) {
        this.mistakes = mistakes;
        this.bank = bank;
    }

    /** The "attempted" list holds at most this many questions (newest first), so the answer stays small enough. */
    static final int MAX_ATTEMPTED = 3000;

    public MistakeLog log(long userId) {
        return logOf(mistakes.log(userId));
    }

    /** Every question the user has answered, in any tab, with the latest answer: to look back at any of them. */
    public MistakeLog attempted(long userId) {
        return logOf(mistakes.attempted(userId, MAX_ATTEMPTED));
    }

    private MistakeLog logOf(List<MistakeRow> rows) {
        List<Integer> ids = rows.stream().map(MistakeRow::id).toList();
        Map<Integer, List<OptionRow>> options = bank.options(ids);
        Map<Integer, List<SourceView>> sources = bank.sources(ids);
        List<MistakeLog.Question> questions = rows.stream().map(r -> {
            List<OptionRow> opts = options.getOrDefault(r.id(), List.of());
            return new MistakeLog.Question(r, opts.stream().map(OptionView::of).toList(),
                QuestionBank.correctLabels(opts), sources.getOrDefault(r.id(), List.of()));
        }).toList();

        Map<String, Long> byReason = new LinkedHashMap<>();
        for (MistakeReason k : MistakeReason.values()) byReason.put(k.name(), 0L);
        long untagged = 0;
        for (MistakeRow r : rows) {
            if (!r.isOpen()) continue;
            if (r.reason() != null) byReason.merge(r.reason(), 1L, Long::sum);
            else if (r.wrong() > 0) untagged++;   // a reason is asked only for wrong answers, not for guesses
        }
        return new MistakeLog(questions, byReason, untagged, bank.figuresOfQuestions(ids));
    }

    public record ReasonSaved(int questionId, String reason) {}

    @Transactional
    public ReasonSaved setReason(long userId, int questionId, MistakeReason reason) {
        if (mistakes.wrongAttempts(userId, questionId) == 0) throw new NotFoundException("not in your mistake log");
        if (reason == null) mistakes.clearReason(userId, questionId);
        else mistakes.saveReason(userId, questionId, reason);
        return new ReasonSaved(questionId, reason == null ? "" : reason.name());
    }
}
