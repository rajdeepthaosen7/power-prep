package com.rajdeep.powerprep.board;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * The check boxes of a card's text or a comment ({@code - [ ] step}, {@code 1. [x] step}), one per line, as GitHub's
 * markdown writes them. Lines inside a ``` or ~~~ block are code, not check boxes.
 */
public final class TaskList {
    private static final Pattern TASK = Pattern.compile("^([ \\t]*(?:>[ \\t]?)*[ \\t]*(?:[-*+]|\\d{1,9}[.)])[ \\t]+\\[)([ xX])(\\][ \\t]+\\S.*)$");
    private static final Pattern FENCE = Pattern.compile("^[ \\t]*(?:>[ \\t]?)*[ \\t]*(?:(?:[-*+]|\\d{1,9}[.)])[ \\t]+)?(`{3,}|~{3,})(.*)$");

    /** How many check boxes a text has, and how many of them are ticked. */
    public record Count(int total, int done) {}

    private TaskList() {}

    public static Count count(String text) {
        if (text == null || text.indexOf('[') < 0) return new Count(0, 0);
        List<String> lines = lines(text);
        int total = 0, done = 0;
        for (int i : taskLines(lines)) {
            total++;
            if (ticked(lines.get(i))) done++;
        }
        return new Count(total, done);
    }

    /**
     * Ticks or clears one check box and leaves every other character as it is. {@code line} counts from 1;
     * {@code expected} is that line as the page showed it (ticked or not makes no difference). When the text has
     * changed since, the box is looked for by its line; empty when it is gone or two lines read the same.
     */
    public static Optional<String> set(String text, int line, String expected, boolean done) {
        if (text == null || expected == null) return Optional.empty();
        List<String> lines = lines(text);
        List<Integer> tasks = taskLines(lines);
        String want = plain(expected);
        int at = line - 1;
        if (!tasks.contains(at) || !plain(lines.get(at)).equals(want)) {
            List<Integer> same = tasks.stream().filter(i -> plain(lines.get(i)).equals(want)).toList();
            if (same.size() != 1) return Optional.empty();
            at = same.get(0);
        }
        if (ticked(lines.get(at)) != done) lines.set(at, mark(lines.get(at), done ? "x" : " "));
        return Optional.of(String.join("\n", lines));
    }

    private static List<String> lines(String text) { return new ArrayList<>(List.of(text.split("\n", -1))); }

    private static List<Integer> taskLines(List<String> lines) {
        List<Integer> out = new ArrayList<>();
        String fence = null;
        for (int i = 0; i < lines.size(); i++) {
            String l = strip(lines.get(i));
            Matcher f = FENCE.matcher(l);
            if (f.matches()) {
                String marks = f.group(1);
                if (fence == null) {
                    // a line like ```code``` is not the start of a block
                    if (marks.charAt(0) == '~' || f.group(2).indexOf('`') < 0) fence = marks;
                } else if (marks.charAt(0) == fence.charAt(0) && marks.length() >= fence.length() && f.group(2).isBlank()) {
                    fence = null;
                }
                continue;
            }
            if (fence == null && TASK.matcher(l).matches()) out.add(i);
        }
        return out;
    }

    /** A line without the \r that a text from Windows may end with. */
    private static String strip(String line) { return line.endsWith("\r") ? line.substring(0, line.length() - 1) : line; }

    private static boolean ticked(String line) {
        Matcher m = TASK.matcher(strip(line));
        return m.matches() && !m.group(2).equals(" ");
    }

    private static String mark(String line, String mark) {
        Matcher m = TASK.matcher(strip(line));
        return m.matches() ? m.group(1) + mark + m.group(3) + (line.endsWith("\r") ? "\r" : "") : line;
    }

    private static String plain(String line) { return mark(strip(line), " "); }
}
