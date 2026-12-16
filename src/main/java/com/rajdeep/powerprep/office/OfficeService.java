package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.web.CurrentUser;
import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.study.QuestionRow;
import com.rajdeep.powerprep.study.StudyQuestion;
import java.util.Collection;
import java.util.List;
import java.util.Optional;
import org.springframework.stereotype.Service;

/**
 * Office tab: untimed, one random question at a time, by paper and kind ("just solve and go").
 * Questions the user has not tried come first; once every one is tried, the round starts again at random.
 * The answer comes only from the normal attempt call, after the user answers.
 */
@Service
public class OfficeService {
    /** The client sends the questions it showed lately so they do not come back at once; more than this is ignored. */
    static final int MAX_SKIP = 200;
    private static final long NO_USER = -1L;

    private final OfficeRepository office;
    private final QuestionBank bank;

    public OfficeService(OfficeRepository office, QuestionBank bank) {
        this.office = office;
        this.bank = bank;
    }

    public OfficeSummary summary(CurrentUser user) {
        return new OfficeSummary(office.summary(user.idOr(NO_USER)));
    }

    public OfficeQuestion next(CurrentUser user, OfficePaper paper, OfficeKind kind, OfficeFrom from, List<Integer> skip) {
        long uid = user.idOr(NO_USER);
        Collection<Integer> recent = skip.size() > MAX_SKIP ? skip.subList(skip.size() - MAX_SKIP, skip.size()) : skip;
        Optional<OfficeRepository.Picked> picked = office.pick(uid, paper, kind, from, recent);
        // a small choice can be all "recent": start the round again rather than show nothing
        if (picked.isEmpty() && !recent.isEmpty()) picked = office.pick(uid, paper, kind, from, List.of());
        if (picked.isEmpty()) return new OfficeQuestion(null, null, null, java.util.Map.of(), 0, 0);
        OfficeRepository.Picked p = picked.get();
        QuestionRow q = p.question();
        List<Integer> ids = List.of(q.id());
        StudyQuestion fresh = new StudyQuestion(q, bank.sources(ids).getOrDefault(q.id(), List.of()),
            bank.options(ids).getOrDefault(q.id(), List.of()).stream().map(OptionView::of).toList(), null, null);
        return new OfficeQuestion(fresh, p.kind(), bank.topicLinks(ids).get(q.id()), bank.figuresOfQuestions(ids),
            p.left(), p.total());
    }
}
