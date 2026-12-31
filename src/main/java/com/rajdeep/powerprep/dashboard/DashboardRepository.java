package com.rajdeep.powerprep.dashboard;

import java.time.LocalDate;
import java.util.List;

interface DashboardRepository {
    /** One row per GATE paper (or set), oldest first. */
    List<PaperRow> papers(long userId);

    /** One row per subject in the scope, in subject order. */
    List<Dashboard.Subject> subjects(long userId, Scope scope);

    /** One row per subject and GATE year that has any question. */
    List<HeatRowData> heat(long userId);

    /** Study days from {@code from} (inclusive), Indian date, counting only work in the scope. */
    List<Dashboard.Day> days(long userId, LocalDate from, Scope scope);

    /** Every answer of one Indian day, the latest first. */
    List<Activity.Row> answers(long userId, LocalDate day);

    record PaperRow(String source, int year, String setCode, int oneMarkPaper, int oneMarkPortal, int oneMarkSolved,
                    int twoMarkPaper, int twoMarkPortal, int twoMarkSolved, String basis) {}

    record HeatRowData(String slug, String name, int sortOrder, int year, int portal, int solved, Integer paper) {}
}
