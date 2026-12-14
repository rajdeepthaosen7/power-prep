package com.rajdeep.powerprep.search;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Optional;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * What was typed in the search box, made safe for Postgres: lower-case words of letters and digits only (so nothing
 * typed can change the query), at most {@link #MAX_WORDS}. Also reads a paper code like "GATE 2005 Q1.7",
 * "APGCL 2023 Q36", "APDCL GS 2023 Q5" or "GATE 2015 S2 Q12".
 */
public record SearchQuery(String text, List<String> words) {
    public static final int MAX_WORDS = 8;
    public static final int MAX_LENGTH = 120;

    private static final Pattern WORD = Pattern.compile("[\\p{L}\\p{N}]+");
    private static final Pattern PAPER = Pattern.compile(
        "\\s*([a-z]{3,8})\\s*(gs\\s*)?(?:ee\\s*)?(\\d{4})\\s*(?:set\\s*)?(?:(s[1-3])\\s*[-\\s]?\\s*)?(?:q\\.?|question)?\\s*(\\d{1,3}(?:\\.\\d{1,3})?)\\s*",
        Pattern.CASE_INSENSITIVE);

    /** A paper code: the exam ("GATE", "APGCL"), the year, the GATE set ("S2"; empty when none) and the question number. */
    public record PaperCode(String exam, int year, String set, String qNo) {}

    public static SearchQuery of(String raw) {
        String text = raw == null ? "" : raw.strip();
        if (text.length() > MAX_LENGTH) text = text.substring(0, MAX_LENGTH);
        List<String> words = new ArrayList<>();
        Matcher m = WORD.matcher(text.toLowerCase(Locale.ROOT));
        while (m.find() && words.size() < MAX_WORDS) {
            String w = m.group();
            if (w.chars().allMatch(c -> c < 128)) words.add(w); // the index holds English words only
        }
        return new SearchQuery(text, List.copyOf(words));
    }

    public boolean isEmpty() { return words.isEmpty(); }

    public Optional<PaperCode> paperCode() {
        Matcher m = PAPER.matcher(text);
        if (!m.matches()) return Optional.empty();
        int year = Integer.parseInt(m.group(3));
        if (year < 1980 || year > 2100) return Optional.empty();
        String exam = (m.group(1) + (m.group(2) == null ? "" : "gs")).toUpperCase(Locale.ROOT);
        String set = m.group(4) == null ? "" : m.group(4).toUpperCase(Locale.ROOT);
        return Optional.of(new PaperCode(exam, year, set, m.group(5)));
    }

    /**
     * The words as a Postgres tsquery for the English dictionary: every word must match, and the last one may be
     * the start of a word ("transf" finds "transformer"), because people search while they type; not for a
     * paper code, where "Q7" must not find Q75.
     */
    public static String tsquery(List<String> words, boolean prefixLast) {
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < words.size(); i++) {
            if (i > 0) b.append(" & ");
            b.append(words.get(i));
            if (prefixLast && i == words.size() - 1 && words.get(i).length() >= 2) b.append(":*");
        }
        return b.toString();
    }
}
