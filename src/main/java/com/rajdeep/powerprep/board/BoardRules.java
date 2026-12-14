package com.rajdeep.powerprep.board;

import java.time.DayOfWeek;
import java.time.LocalDate;
import java.time.ZoneId;
import java.time.temporal.ChronoUnit;
import java.time.temporal.TemporalAdjusters;
import java.util.List;

/** The board's fixed rules, kept in one place so the tests can check them. */
public final class BoardRules {
    static final ZoneId INDIA = ZoneId.of("Asia/Kolkata");
    public static final List<String> STATES = List.of("BACKLOG", "TODO", "DOING", "REVISING", "DONE");
    public static final List<String> PRIORITIES = List.of("URGENT", "HIGH", "MEDIUM", "LOW");
    /** A chapter's card moves to Done when its Mixed mock reaches this percent (as on the Today page). */
    static final int MIXED_DONE_PCT = 85;
    /** A card for an exam this close (or closer) starts as High. */
    static final int HIGH_WITHIN_DAYS = 21;
    static final String WEAK = "Weak";
    static final String PAPER_1 = "Paper I", PAPER_2 = "Paper II", MATHS = "Maths", PYQ = "PYQ", MOCK = "Mock";
    static final String GS_SLUG = "general-studies", MATHS_SLUG = "engineering-maths";

    /** The exams every new board starts with (code, title, date). */
    record DefaultMilestone(String code, String title, LocalDate due) {}
    static final List<DefaultMilestone> DEFAULT_MILESTONES = List.of(
        new DefaultMilestone("APGCL", "APGCL Assistant Manager (Electrical)", LocalDate.of(2027, 1, 3)),
        new DefaultMilestone("BHEL", "BHEL Engineer Trainee", LocalDate.of(2027, 1, 27)),
        new DefaultMilestone("GATE", "GATE EE 2027", LocalDate.of(2027, 2, 7)));

    /** The labels every new board starts with (name, colour); subject labels are added with the chapter cards. */
    static final List<List<String>> DEFAULT_LABELS = List.of(
        List.of(PAPER_1, "blue"), List.of(PAPER_2, "teal"), List.of(MATHS, "purple"), List.of(PYQ, "amber"),
        List.of(MOCK, "green"), List.of(WEAK, "red"));

    private BoardRules() {}

    /** A category's name in plain words, for messages. */
    static String categoryName(String category) {
        return switch (category) {
            case "BACKLOG" -> "Backlog";
            case "TODO" -> "To do";
            case "DOING" -> "Doing";
            case "REVISING" -> "Revising";
            case "DONE" -> "Done";
            default -> category;
        };
    }

    /** The Monday of the week that holds {@code day}: iterations run Monday to Sunday. */
    public static LocalDate weekOf(LocalDate day) {
        return day.with(TemporalAdjusters.previousOrSame(DayOfWeek.MONDAY));
    }

    /**
     * A chapter card's starting weight from how many APSC 2023 questions came from that chapter:
     * none 1, 1-2 → 2, 3-5 → 3, 6-9 → 4, 10 or more 5.
     */
    public static int weightFor(int apscQuestions) {
        if (apscQuestions <= 0) return 1;
        if (apscQuestions <= 2) return 2;
        if (apscQuestions <= 5) return 3;
        if (apscQuestions <= 9) return 4;
        return 5;
    }

    /**
     * A new card's priority: High when its exam is the next one and is {@value #HIGH_WITHIN_DAYS} days away or less,
     * otherwise Medium; the label Weak raises it one step (High becomes Urgent).
     *
     * @param due     the card's exam date, or null without a milestone
     * @param nextDue the date of the next exam still ahead, or null
     */
    public static String startPriority(LocalDate due, LocalDate nextDue, LocalDate today, boolean weak) {
        boolean soon = due != null && due.equals(nextDue) && !due.isBefore(today)
            && ChronoUnit.DAYS.between(today, due) <= HIGH_WITHIN_DAYS;
        String p = soon ? "HIGH" : "MEDIUM";
        return weak ? raise(p) : p;
    }

    static String raise(String priority) {
        int i = PRIORITIES.indexOf(priority);
        return i <= 0 ? PRIORITIES.getFirst() : PRIORITIES.get(i - 1);
    }

    /** Which paper label a subject's chapter card gets. */
    static String paperLabel(String subjectSlug) {
        if (GS_SLUG.equals(subjectSlug)) return PAPER_2;
        if (MATHS_SLUG.equals(subjectSlug)) return MATHS;
        return PAPER_1;
    }

    /**
     * Which default exams a subject's chapter card counts for: GATE for maths, APGCL for GS, and APGCL, BHEL and
     * GATE for an electrical subject (GATE EE covers the same subjects). The first is the card's main exam.
     */
    static List<String> milestonesFor(String subjectSlug) {
        if (MATHS_SLUG.equals(subjectSlug)) return List.of("GATE");
        if (GS_SLUG.equals(subjectSlug)) return List.of("APGCL");
        return List.of("APGCL", "BHEL", "GATE");
    }

    /**
     * A scoped label's scope, as in GitLab: the part before the last {@code ::} ("topic::Machines" → "topic"), or
     * null for a plain label. A card keeps only one label of each scope.
     */
    static String scopeOf(String labelName) {
        int i = labelName == null ? -1 : labelName.lastIndexOf("::");
        return i <= 0 ? null : labelName.substring(0, i).toLowerCase();
    }
}
