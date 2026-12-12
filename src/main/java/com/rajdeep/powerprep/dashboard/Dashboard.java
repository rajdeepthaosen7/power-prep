package com.rajdeep.powerprep.dashboard;

import java.time.LocalDate;
import java.util.List;

/** Everything on the Dashboard page. Paper totals come from gate_paper_total; the rest is counted live. */
public record Dashboard(List<Paper> papers, List<Subject> subjects, List<HeatRow> heat, Calendar calendar) {

    /** One GATE paper (or one set of it). {@code label}: "2016 Set 1". */
    public record Paper(String source, int year, String set, String label, Count oneMark, Count twoMark, String basis) {}

    /** paper = questions in the paper; portal = with a full solution here; solved = answered by the user at least once. */
    public record Count(int paper, int portal, int solved) {}

    /**
     * The user's coverage of one subject. pyq* = past questions of every exam; own* = our practice questions;
     * gate1 / gate2 = GATE 1-mark / 2-mark questions; answered / correct / guessedRight use the latest answer to each question.
     */
    public record Subject(String slug, String name, int chapters, int studied, int revised,
                          int pyqWritten, int pyqSolved, int ownWritten, int ownSolved,
                          int gate1Portal, int gate1Solved, int gate2Portal, int gate2Solved,
                          int answered, int correct, int guessedRight) {}

    /** GATE questions of one subject, year by year. */
    public record HeatRow(String slug, String name, List<HeatCell> cells) {}

    /** paper: questions of this subject in that year's paper(s), only when every question of the year is tagged; else null. */
    public record HeatCell(int year, int portal, int solved, Integer paper) {}

    /** Study days (Indian date). Days with no activity are left out. */
    public record Calendar(LocalDate from, LocalDate today, List<Day> days) {}

    /** questions = different questions answered that day; answers = all answers (a question can be answered twice). */
    public record Day(LocalDate date, int questions, int answers, int correct, int minutes, int chaptersStudied, int revisions) {}
}
