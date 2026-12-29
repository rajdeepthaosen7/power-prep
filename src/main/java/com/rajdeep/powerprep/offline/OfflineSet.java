package com.rajdeep.powerprep.offline;

import java.util.List;

/**
 * One set of the offline pack. {@code topics}: where its questions come from, in teaching order (empty = the user's own easy
 * mistakes of all electrical subjects); {@code notes}: the topics whose lesson goes with it; {@code ours}: fill up with our own
 * General Studies questions, which the page marks as ours.
 */
record OfflineSet(String key, String title, String about, int size, List<String> topics, List<String> notes, boolean ours) {

    /**
     * For the flight two days before APGCL (owner, 29 Dec 2026: "is there any walk around like questions or contents available in
     * offline mode as well?"). The most useful first: marks he lost on easy questions, then the easy topics he has hardly tried, then
     * General Studies. Electrical holds past questions only.
     */
    static final List<OfflineSet> ALL = List.of(
        new OfflineSet("missed", "Easy ones you missed", "Easy electrical questions that went wrong, were guessed or left blank in your mocks, and are not right yet.",
            50, List.of(), List.of(), false),
        easy("breakers", "Circuit breakers and fuses", "ps16-arc", "ps16-types", "ps16-ratings"),
        easy("protection", "Protection and relays", "ps15-basics", "ps15-equipment", "ps15-distance"),
        easy("meters", "Meter shunts and multipliers", "me1-range-extension"),
        easy("phasors", "Phasors", "ec6-phasors"),
        easy("gates", "Logic gates", "ad1-logic-gates", "ad1-boolean-algebra"),
        easy("transistors", "Transistors", "ad6-bjt", "ad6-mosfet-feedback"),
        easy("renewables", "Solar and wind", "ps1-renewables"),
        easy("transformer", "Transformer efficiency", "em3-efficiency"),
        gs("ei", "Emotional intelligence", 18, List.of("gs-ei-brain", "gs-ei-models", "gs-ei-trait-mixed", "gs-ei-criticism", "gs-ei-intelligence",
            "gs-ei-disorders", "gs-ei-relationships", "gs-ei-work", "gs-ei-improving"), List.of("gs-ei-brain", "gs-ei-models", "gs-ei-trait-mixed", "gs-ei-disorders")),
        gs("words", "Vocabulary", 20, List.of("gs-en-words", "gs-en-idioms"), List.of("gs-en-word-stories", "gs-en-saying-stories")),
        gs("sums", "Sums and number series", 20, List.of("gs-apt-speed", "gs-re-series", "gs-apt-numbers", "gs-apt-basics", "gs-apt-work"),
            List.of("gs-apt-speed", "gs-re-series", "gs-apt-numbers")),
        gs("assam", "Assam GK", 20, List.of("gs-as-culture", "gs-as-geography", "gs-as-literature", "gs-as-ca-culture", "gs-as-sankardeva", "gs-as-schemes", "gs-as-after-1947"),
            List.of("gs-as-culture", "gs-as-geography", "gs-as-ca-culture")));

    private static OfflineSet easy(String key, String title, String... topics) {
        return new OfflineSet(key, title, "Easy past questions you have not tried, and the ones that went wrong.", 15, List.of(topics), List.of(topics), false);
    }

    private static OfflineSet gs(String key, String title, int size, List<String> topics, List<String> notes) {
        return new OfflineSet(key, title, "Your mistakes and new past questions first, then our own.", size, topics, notes, true);
    }
}
