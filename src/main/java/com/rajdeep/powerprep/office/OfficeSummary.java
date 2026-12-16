package com.rajdeep.powerprep.office;

import java.util.List;

/**
 * How many questions each paper and kind has, and how many the user has tried at least once (in any tab).
 * {@code apsc} and {@code gate} count the questions asked in APSC/state papers and in GATE (a question can be both).
 */
public record OfficeSummary(List<Row> rows) {
    public record Row(String paper, String kind, long total, long done, long apsc, long apscDone, long gate, long gateDone) {}
}
