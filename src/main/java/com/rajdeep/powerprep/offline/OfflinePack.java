package com.rajdeep.powerprep.offline;

import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.SourceView;
import java.time.Instant;
import java.util.List;
import java.util.Map;

/** Questions with their answers and lessons, to keep on a phone and use without internet. {@code figures}: SVG by key. */
public record OfflinePack(Instant madeAt, List<Set> sets, Map<String, String> figures) {
    public record Set(String key, String title, String about, List<Question> questions, List<Note> notes) {}

    public record Note(String topic, String title, String bodyMd) {}

    /** {@code why}: WRONG, BLANK (left blank in a mock) or NEW. */
    public record Question(int id, Integer num, String stemMd, List<OptionView> options, List<String> correctLabels, String solutionMd,
                           String answerStatus, List<SourceView> sources, String topic, String why) {}
}
