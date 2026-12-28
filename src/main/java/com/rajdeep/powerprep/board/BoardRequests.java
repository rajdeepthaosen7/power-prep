package com.rajdeep.powerprep.board;

import java.util.List;

/**
 * Request bodies. On a change (PATCH) a missing field is left as it is; for iteration, milestone, dueDate and item
 * an empty string clears it. iteration and dueDate are dates like 2026-12-14 (an iteration is moved to its Monday).
 * milestones (exam codes) sets every exam the card counts for; it wins over milestone, which sets just one.
 */
public final class BoardRequests {
    private BoardRequests() {}

    public record NewCard(String title, String body, String state, Long status, String priority, Integer weight, String iteration,
                          String milestone, List<String> milestones, String dueDate, String item, List<String> labels) {}

    public record CardChange(String title, String body, String state, Long status, String priority, Integer weight, String iteration,
                             String milestone, List<String> milestones, String dueDate, String item, List<String> labels) {}

    public record CommentBody(String body) {}

    /** One check box: its line in the text (1 first), that line as the page showed it, and ticked or not. */
    public record TaskTick(Integer line, String text, Boolean done) {}

    /** kind: BLOCKS (this card blocks {@code to}), BLOCKED_BY or RELATED. */
    public record LinkBody(Integer to, String kind) {}

    /**
     * color: a named colour or #rrggbb. description: "" clears it. starred: true puts it last in the priority
     * order, false takes it out. priority: its new place in that order (1 first). archived: true hides it from the
     * label picker.
     */
    public record LabelBody(String name, String color, String description, Boolean starred, Integer priority,
                            Boolean archived) {}

    /**
     * A status. category: BACKLOG, TODO, DOING, REVISING or DONE. position: its place among its category's statuses
     * (0 first). makeDefault: true makes it the status cards get when the site moves them into that category.
     * On delete, moveTo names the status its cards move to (default: its category's default status).
     */
    public record StatusBody(String name, String color, String category, String description, Integer position,
                             Boolean makeDefault) {}

    public record MilestoneBody(String code, String title, String dueDate, Boolean closed) {}
}
