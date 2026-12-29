package com.rajdeep.powerprep.offline;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.offline.OfflinePicker.Candidate;
import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;

class OfflinePickerTest {
    private static final OfflineSet MISSED = new OfflineSet("missed", "", "", 2, List.of(), List.of(), false);
    private static final OfflineSet GATES = new OfflineSet("gates", "", "", 4, List.of("gates", "algebra"), List.of(), false);
    private static final OfflineSet WORDS = new OfflineSet("words", "", "", 3, List.of("words"), List.of(), true);

    private static Candidate past(int id, String topic, boolean apsc, boolean tried) { return new Candidate(id, topic, true, false, apsc, false, false, tried, null, "Q" + id); }
    private static Candidate mistake(int id, String topic, int place) { return new Candidate(id, topic, true, false, true, true, false, true, place, "Q" + id); }
    private static List<Integer> ids(OfflineSet set, List<OfflineSet> sets, Candidate... all) {
        return OfflinePicker.pick(sets, List.of(all)).get(set).stream().map(Candidate::id).toList();
    }

    @Test
    void mistakesThenApscThenGateAndTheTopicsTakeTurns() {
        assertEquals(List.of(9, 1, 3, 2), ids(GATES, List.of(GATES), past(1, "gates", true, false), past(2, "gates", true, false),
            past(3, "algebra", true, false), past(4, "gates", false, false), mistake(9, "algebra", 1)));
    }

    @Test
    void aQuestionAlreadyRightStaysOut() {
        assertEquals(List.of(2), ids(GATES, List.of(GATES), past(1, "gates", true, true), past(2, "gates", true, false)));
    }

    @Test
    void aMistakeOfATopicSetIsNotAskedAgainInTheGeneralOne() {
        List<OfflineSet> sets = List.of(MISSED, GATES);
        Candidate[] all = {mistake(1, "gates", 1), mistake(2, "other", 3), mistake(3, "other", 2), mistake(4, "other", 4)};
        assertEquals(List.of(3, 2), ids(MISSED, sets, all));
        assertEquals(List.of(1), ids(GATES, sets, all));
    }

    @Test
    void aCopyUnderAnotherNumberComesOnce() {
        Candidate a = new Candidate(1, "gates", true, false, true, false, false, false, null, "A NAND gate, $Y$ is");
        Candidate b = new Candidate(2, "gates", true, false, false, false, false, false, null, "A NAND gate  Y is:");
        assertEquals(List.of(1), ids(GATES, List.of(GATES), a, b));
    }

    @Test
    void ourOwnQuestionsOnlyInGeneralStudies() {
        Candidate ours = new Candidate(1, "gates", true, true, false, false, false, false, null, "ours");
        assertEquals(List.of(), ids(GATES, List.of(GATES), ours));
        Candidate word = new Candidate(2, "words", false, true, false, false, false, false, null, "word");
        assertEquals(List.of(2), ids(WORDS, List.of(WORDS), word));
        assertTrue(OfflineSet.ALL.stream().filter(OfflineSet::ours).allMatch(s -> s.topics().stream().allMatch(t -> t.startsWith("gs-"))));
    }

    @Test
    void everySetHasItsOwnKey() {
        Set<String> keys = OfflineSet.ALL.stream().map(OfflineSet::key).collect(Collectors.toSet());
        assertEquals(OfflineSet.ALL.size(), keys.size());
    }
}
