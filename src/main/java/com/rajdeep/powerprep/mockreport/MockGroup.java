package com.rajdeep.powerprep.mockreport;

/** The kinds of mock on the portal, told apart by test kind and code. {@code fullLength}: counts as a full mock. */
public enum MockGroup {
    FULL_PAPER_1("Paper I full mock (Electrical)", true,
        "Made new on every press: 100 past questions in the APGCL 2023 pattern, untried ones first. It is one mock you can take again and again, so a plain count of ready tests misses it."),
    FULL_PAPER_2("Paper II full mocks (GS and English)", true, "Ready-made, one for each exam: 100 questions, 2 hours."),
    PAPER_2_PAST("Paper II past papers, 2023", false, "Real APSC papers. A paper with fewer than 100 questions here is incomplete. Not counted as full mocks."),
    ROUND("Mixed electrical rounds", false, "Short sets of all the electrical subjects mixed (the crash course and revision rounds). Not full length."),
    PAPER_2_TOPIC("Paper II single-topic sets", false, "One part of Paper II at a time. Not full length."),
    CHAPTER("Chapter mocks", false, "One chapter at a time: past questions, fresh questions, or both mixed."),
    OWN_SET("Sets made on press", false,
        "Made by the user: mocks from studied chapters, wrong-answers sprints and past-question sets or papers. Listed only once started.");

    private final String label;
    private final boolean fullLength;
    private final String about;

    MockGroup(String label, boolean fullLength, String about) {
        this.label = label;
        this.fullLength = fullLength;
        this.about = about;
    }

    public String label() { return label; }
    public boolean fullLength() { return fullLength; }
    public String about() { return about; }

    /** {@code kind} and {@code code} of a row of the test table; {@code own}: the test belongs to one user. */
    static MockGroup of(String kind, String code, boolean own) {
        if (own) return code.matches("own:\\d+:apgcl:.*") ? FULL_PAPER_1 : OWN_SET;
        return switch (kind) {
            case "CHAPTER", "TOPIC" -> CHAPTER;
            case "PYQ_PAPER" -> PAPER_2_PAST;
            default -> code.startsWith("gs-model-") ? FULL_PAPER_2 : code.startsWith("crash-gs-") ? PAPER_2_TOPIC : ROUND;
        };
    }
}
