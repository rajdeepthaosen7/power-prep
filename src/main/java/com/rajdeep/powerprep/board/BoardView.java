package com.rajdeep.powerprep.board;

import com.rajdeep.powerprep.ref.ItemRef;
import java.math.BigDecimal;
import java.time.Instant;
import java.time.LocalDate;
import java.util.List;
import java.util.Map;

/** What the board API returns. Cards are named by their per-user number (#12), never by database id. */
public final class BoardView {
    private BoardView() {}

    /** GET /api/board: everything the Board and List views need. week = this week's Monday (India time). */
    public record Board(LocalDate today, LocalDate week, List<Card> cards, List<Label> labels, List<Milestone> milestones,
                        List<Status> statuses) {}

    /**
     * A status (a board column), in category order then position. category is one of the five fixed states;
     * defaultStatus = the status a card gets when it moves into that category by itself. cards = how many cards have it.
     */
    public record Status(long id, String name, String color, String category, int position, boolean defaultStatus,
                         String description, int cards) {}

    /**
     * One card in a column or a list row. milestones: the exams it counts for, soonest first; milestone is the first
     * of them (kept for older pages). kind: CHAPTER (a chapter's own card, moves by itself), MOCK (a "take this
     * mock" card, moves to Done when the mock is finished) or null (your own card). blockedBy: numbers of open cards
     * that block this one. tasks: how many check boxes its text has; tasksDone: how many of them are ticked.
     */
    public record Card(int num, String title, String state, Long status, String priority, int weight, LocalDate iteration,
                       int carriedOver, String milestone, List<String> milestones, LocalDate dueDate, String itemCode,
                       String kind, List<Long> labelIds, List<Integer> blockedBy, int comments, int tasks,
                       int tasksDone, Instant doneAt, Instant updatedAt) {}

    /**
     * priority: the place of a starred label in the priority order (1 first), null when not starred. archived labels
     * stay on their cards but are left out of the label picker. scope: the part before {@code ::}, or null.
     */
    public record Label(long id, String name, String color, String description, Integer priority, boolean archived,
                        String scope, int openCards, int cards) {}

    /** daysLeft is negative after the exam. */
    public record Milestone(long id, String code, String title, LocalDate dueDate, long daysLeft, boolean closed,
                            int cards, int doneCards, int weight, int doneWeight) {}

    /** GET /api/board/cards/{num}. refs: every #12, C14, ~label and %milestone written in the body and comments. */
    public record CardDetail(Card card, String body, ItemRef item, List<LinkedCard> blocks, List<LinkedCard> blockedBy,
                             List<LinkedCard> related, List<Comment> comments, List<Event> history,
                             List<Mention> mentionedIn, Map<String, RefInfo> refs) {}

    public record LinkedCard(int num, String title, String state) {}

    /**
     * GET /api/board/for?item=C14: the cards a chapter, topic, question or mock page shows, so content links back to
     * the board. why: ABOUT (the card is about this item), CHAPTER (a topic's chapter card), TOPIC (a card about one
     * of this chapter's topics) or MENTION (a card that mentions the item). status is the card's column name.
     */
    public record ItemCard(int num, String title, String state, String status, String statusColor, String itemCode,
                           String why) {}

    public record Comment(long id, String body, Instant createdAt, Instant editedAt) {}

    /** One history line. auto = the site did it by itself (studied, Mixed mock, carried over). */
    public record Event(Instant at, String kind, String from, String to, boolean auto, String note) {}

    /** A card that mentions this card or item; commentId null when it is in the card's own text. */
    public record Mention(int num, String title, String state, Long commentId, Instant at) {}

    /**
     * What a reference in the text points to, for drawing it as a link. kind: CARD, ITEM, LABEL, MILESTONE.
     * found = false when it names nothing (the text is then shown as written).
     */
    public record RefInfo(String kind, boolean found, String title, String state, ItemRef item) {}

    /** GET /api/board/iterations: one row per week, oldest first. planned counts cards carried out of the week too. */
    public record Week(LocalDate week, int plannedCards, int plannedWeight, int doneCards, int doneWeight,
                       int carriedOut, boolean current) {}

    /**
     * GET /api/board/milestones/{code}: progress toward one exam. pace = weight done per week over the last 28 days
     * (whole board); onTrack = the weight left fits in the weeks left at that pace (null until something is done).
     * burndown: weight left on the day the first card was made, each Monday after it, today and the exam day, with
     * the ideal straight line to zero (days after today only have the ideal line).
     */
    public record MilestoneReport(Milestone milestone, BigDecimal pace, Boolean onTrack, List<BurnPoint> burndown) {}

    public record BurnPoint(LocalDate day, Integer left, BigDecimal ideal) {}
}
