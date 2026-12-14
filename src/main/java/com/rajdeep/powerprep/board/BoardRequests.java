package com.rajdeep.powerprep.board;

import java.util.List;

/**
 * Request bodies. On a change (PATCH) a missing field is left as it is; for iteration, milestone, dueDate and item
 * an empty string clears it. iteration and dueDate are dates like 2026-12-14 (an iteration is moved to its Monday).
 */
public final class BoardRequests {
    private BoardRequests() {}

    public record NewCard(String title, String body, String state, String priority, Integer weight, String iteration,
                          String milestone, String dueDate, String item, List<String> labels) {}

    public record CardChange(String title, String body, String state, String priority, Integer weight, String iteration,
                             String milestone, String dueDate, String item, List<String> labels) {}

    public record CommentBody(String body) {}

    /** kind: BLOCKS (this card blocks {@code to}), BLOCKED_BY or RELATED. */
    public record LinkBody(Integer to, String kind) {}

    public record LabelBody(String name, String color) {}

    public record MilestoneBody(String code, String title, String dueDate, Boolean closed) {}
}
