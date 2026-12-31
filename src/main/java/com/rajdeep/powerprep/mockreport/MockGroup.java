package com.rajdeep.powerprep.mockreport;

/** The kinds of mock on the portal, told apart by test kind and code. {@code fullLength}: counts as a full mock. */
public enum MockGroup {
    FULL_PAPER_1("Paper I full mock (Electrical)", true,
        "Made new on every press: 100 electrical questions, 120 minutes. It is set as an APSC examiner would: only short past questions on topics the APSC papers have asked, in the subject, source and level mix of APGCL 2023: about 80 new ones, 10 that went wrong or were left blank before and 10 that were right before. A try of 120 questions was made on 25 December 2026 and also has 20 General Studies ones in its score; the result page gives its electrical part alone. It is one mock you can take again and again, so a plain count of ready tests misses it."),
    HALF_PAPER_1("Paper I half mock (Electrical)", false,
        "The same mock at half size, for office days: 50 electrical questions, 60 minutes, new on every press. Not counted as a full mock."),
    FULL_PAPER_2("Paper II full mocks (GS and English)", true,
        "100 questions, 2 hours. Three are ready-made, one for each exam (the APDCL one is 75 English and 25 GK, unlike APGCL). One more is made new on every press in the shape of APGCL 2023, 25 questions from each of its four parts."),
    HALF_PAPER_2("Paper II half mock (GS and English)", false,
        "Made new on every press, for 9 PM on office days: 50 questions, 60 minutes, the four parts of the APGCL paper in equal shares. The past emotional intelligence questions come back on purpose. Not counted as a full mock."),
    PAPER_2_PAST("Paper II past papers, 2023", false, "Real APSC papers. A paper with fewer than 100 questions here is incomplete. Not counted as full mocks."),
    ROUND("Mixed electrical rounds", false, "Short sets of all the electrical subjects mixed (the crash course and revision rounds). Not full length."),
    REVISION("Electrical revision sets, APGCL week", false,
        "Past questions of one weak subject at a time, set by the week plan before the electrical mocks. Solved untimed, with the full solution after each answer, so the score is not a mock score."),
    EASY_LINKED("Easy linked mocks, last three days before APGCL", false,
        "25 easy past questions, 1 mark each. Eight tell one story each (warm-up 3, the story 12, an extra topic 3, a look back at the mock before 2, Paper II 5), three are Paper II only, and one is timed: 25 questions in 30 minutes. The others have no clock and show the solution after each answer. Linked questions help each other, so a score here is higher than an exam score would be."),
    PAPER_2_TOPIC("Paper II single-topic sets", false, "One part of Paper II at a time. Not full length."),
    CHAPTER("Chapter mocks", false, "One chapter at a time: past questions, fresh questions, or both mixed."),
    GATE_GROWING("Growing GATE mocks, January 2027", false,
        "Six mocks for GATE EE, made at the first press: 65 past questions of 2010 to 2021, 100 marks, 3 hours, GATE marking. Each takes the next chapters of every subject and one maths chapter, and some of the chapters before come back. Not counted among the full mocks, which are for APSC."),
    OWN_SET("Sets made on press", false,
        "Made by the user: mocks from studied chapters, wrong-answers sprints, the mistakes of one mock again (title \"Mistakes again\", so a high score there is normal) and past-question sets or papers. Listed only once started.");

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
        if (own) return switch (code.split(":", 4).length < 4 ? "" : code.split(":", 4)[2]) {
            case "apgcl" -> FULL_PAPER_1;
            case "apgcl-half" -> HALF_PAPER_1;
            case "gs" -> FULL_PAPER_2;
            case "gs-half" -> HALF_PAPER_2;
            case "gate" -> GATE_GROWING;
            default -> OWN_SET;
        };
        return switch (kind) {
            case "CHAPTER", "TOPIC" -> CHAPTER;
            case "PYQ_PAPER" -> PAPER_2_PAST;
            default -> code.startsWith("gs-model-") ? FULL_PAPER_2 : code.startsWith("crash-week-easy-") ? EASY_LINKED : code.startsWith("crash-gs-") || code.startsWith("crash-week-gs-") ? PAPER_2_TOPIC
                : code.startsWith("crash-week-") ? REVISION : ROUND;
        };
    }
}
