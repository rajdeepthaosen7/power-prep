package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.mocktest.ScoredAnswer.Outcome;
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import java.util.Map;
import java.util.function.Function;
import java.util.stream.Collectors;

/**
 * What each part of a mock added to its score, when the switch "Experiment" was used (owner, 28 Dec 2026): the answers from
 * knowledge, the blanks filled after cutting options, and those filled by pure guess. An answer changed after the switch is
 * neither: knowledge keeps the first answer, and {@code changed} holds what the changes did. The four scores add up to the total.
 */
public record ExperimentSplit(Part knowledge, Part cut, Part guess, Changed changed) {
    public record Part(int correct, int wrong, BigDecimal score) {}

    /** {@code questions}: how many answers were changed or cleared; {@code score}: what that added (or took away). */
    public record Changed(int questions, BigDecimal score) {}

    /** One question of the test as it was handed in. */
    record Final(int questionId, ScoredAnswer answer) {}

    /** Null when the switch was not used. {@code marking}: how this test is marked. */
    static ExperimentSplit of(List<Final> all, Collection<ExperimentAnswer> after, Function<List<ScoredAnswer>, TestScore> marking) {
        if (after.isEmpty()) return null;
        Map<Integer, ExperimentAnswer> byId = after.stream().collect(Collectors.toMap(ExperimentAnswer::questionId, Function.identity()));
        List<ScoredAnswer> knowledge = new ArrayList<>(), cut = new ArrayList<>(), guess = new ArrayList<>();
        List<ScoredAnswer> changedFrom = new ArrayList<>(), changedTo = new ArrayList<>();
        for (Final f : all) {
            ExperimentAnswer e = byId.get(f.questionId());
            if (e == null) {
                knowledge.add(f.answer());
            } else if (e.isChange()) {
                ScoredAnswer first = new ScoredAnswer(f.answer().askedAs(), f.answer().marks(), e.beforeCorrect() ? Outcome.CORRECT : Outcome.WRONG);
                knowledge.add(first);
                changedFrom.add(first);
                changedTo.add(f.answer());
            } else {
                (e.part() == ExperimentAnswer.Part.GUESS ? guess : cut).add(f.answer());
            }
        }
        return new ExperimentSplit(part(marking.apply(knowledge)), part(marking.apply(cut)), part(marking.apply(guess)),
            new Changed(changedTo.size(), marking.apply(changedTo).score().subtract(marking.apply(changedFrom).score())));
    }

    private static Part part(TestScore s) { return new Part(s.correct(), s.wrong(), s.score()); }
}
