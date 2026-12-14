package com.rajdeep.powerprep.strategy;

import java.util.List;

/**
 * What the Strategy page counts live: for each APSC 2023 paper, how many of its questions are written in the portal
 * (in total and per subject or GS part), and how many questions the portal has to practise per subject and GS part.
 * The page itself (the analysis, the advice, what each paper asked) is written in the web app.
 */
public record StrategyCoverage(List<Paper> papers, List<Area> areas) {

    /**
     * One APSC 2023 paper. exam: APGCL / AEGCL / APDCL; paper: 1 (Electrical) or 2 (GS); source: its source code;
     * inPortal: its questions written in the portal (text, options and answer), which is what a test can ask.
     */
    public record Paper(String exam, int paper, String source, int inPortal, List<Section> sections) {}

    /** key: the subject slug for Paper I, the GS part name ("English", "GK"...) for Paper II. */
    public record Section(String key, String name, int inPortal) {}

    /**
     * A Paper I subject or a Paper II part with every question the portal has on it. pyq: past exam questions (any exam);
     * practice: questions written by us (only in tests).
     */
    public record Area(String key, String name, int paper, int questions, int pyq, int practice) {}
}
