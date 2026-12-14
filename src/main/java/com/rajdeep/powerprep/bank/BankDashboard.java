package com.rajdeep.powerprep.bank;

import java.util.List;

/**
 * The Question bank's dashboard: how many questions there are, where each paper stands and where its copy is kept,
 * each subject's share, why questions are not written, and the GATE 1-mark questions still missing.
 */
public record BankDashboard(Totals totals, List<Paper> papers, List<Subject> subjects, List<WhyCount> why,
                            List<Gap> gateOneMarkGaps) {

    /**
     * {@code pastWritten}: past questions with text and answer; {@code pastListed}: past questions listed with a topic,
     * no text yet; {@code missing}: questions of our papers with no row; {@code practice}: our own questions;
     * {@code papers}: papers we have questions from; {@code tagged}: questions with a topic.
     */
    public record Totals(int pastWritten, int pastListed, int missing, int practice, int papers, int tagged) {}

    /**
     * One paper. {@code inPaper} is its question count when known (GATE: from totals.yml), {@code inPortal} how many
     * of its questions have a row, {@code written} how many of those have text; the one-mark numbers are for GATE.
     * {@code file} is where our copy of the paper is kept.
     */
    public record Paper(String code, String exam, int year, String kind, String title, Integer inPaper,
                        int inPortal, int written, int missingListed, Integer oneMarkInPaper, int oneMarkWritten,
                        String file, String note) {}

    /** One subject: written and listed past questions, our own questions, and how many topics they cover. */
    public record Subject(String slug, String name, int pastWritten, int pastListed, int practice, int topics) {}

    /** How many questions are not written for each reason. */
    public record WhyCount(String why, int count) {}

    /** A GATE 1-mark question not written: LISTED (has an item number) or MISSING (no row). */
    public record Gap(String source, int year, String qNo, String status, Integer num, String subjectName,
                      String why, String reason) {}
}
