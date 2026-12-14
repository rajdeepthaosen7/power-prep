package com.rajdeep.powerprep.board;

import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Finds GitLab-style references in a card's text or a comment: {@code #12} (card), {@code C14 T57 Q482 M8} (chapter,
 * topic, question, mock), {@code ~Weak}, {@code ~topic::Machines} or {@code ~"Two words"} (label) and {@code %APGCL} (milestone).
 * Text inside code (`like this` or a ``` block) is skipped, as GitLab does.
 */
public final class MentionParser {
    public enum Kind { CARD, ITEM, LABEL, MILESTONE }

    /** One reference: {@code token} as written, {@code value} what it names (#12 → "12", ~"A b" → "A b"). */
    public record Ref(Kind kind, String token, String value) {
        /** The board_mention target for cards and items (#12, Q482); null for labels and milestones. */
        public String target() {
            return switch (kind) {
                case CARD -> "#" + value;
                case ITEM -> value;
                default -> null;
            };
        }
    }

    static final int MAX_REFS = 100;
    private static final Pattern CODE = Pattern.compile("```.*?(```|\\z)|`[^`\\n]*`", Pattern.DOTALL);
    private static final Pattern REF = Pattern.compile(
        "(?<![\\w#~%/&])#(?<card>[1-9][0-9]{0,8})\\b"
            + "|(?<![\\w/#])(?<item>[CTQM][1-9][0-9]{0,8})\\b"
            + "|(?<![\\w~])~\"(?<qlabel>[^\"\\n]{1,40})\""
            + "|(?<![\\w~])~(?<label>[A-Za-z0-9][A-Za-z0-9_-]{0,39}(?:::[A-Za-z0-9][A-Za-z0-9_-]{0,37})*)"
            + "|(?<![\\w%])%(?<ms>[A-Za-z0-9][A-Za-z0-9_-]{0,23})\\b");

    private MentionParser() {}

    /** The references in {@code text}, each once, in the order they first appear (at most {@value #MAX_REFS}). */
    public static List<Ref> parse(String text) {
        if (text == null || text.isBlank()) return List.of();
        String plain = blankOutCode(text);
        Set<Ref> out = new LinkedHashSet<>();
        Matcher m = REF.matcher(plain);
        while (m.find() && out.size() < MAX_REFS) {
            if (m.group("card") != null) out.add(new Ref(Kind.CARD, m.group(), m.group("card")));
            else if (m.group("item") != null) out.add(new Ref(Kind.ITEM, m.group(), m.group("item")));
            else if (m.group("qlabel") != null) out.add(new Ref(Kind.LABEL, m.group(), m.group("qlabel").strip()));
            else if (m.group("label") != null) out.add(new Ref(Kind.LABEL, m.group(), m.group("label")));
            else out.add(new Ref(Kind.MILESTONE, m.group(), m.group("ms")));
        }
        return List.copyOf(out);
    }

    /** The #12 / Q482 targets in {@code text}, for "mentioned in". */
    public static List<String> targets(String text) {
        List<String> out = new ArrayList<>();
        for (Ref r : parse(text)) if (r.target() != null && !out.contains(r.target())) out.add(r.target());
        return out;
    }

    /** Replaces code with spaces, keeping every other character where it was. */
    static String blankOutCode(String text) {
        Matcher m = CODE.matcher(text);
        StringBuilder sb = new StringBuilder(text);
        while (m.find()) for (int i = m.start(); i < m.end(); i++) if (sb.charAt(i) != '\n') sb.setCharAt(i, ' ');
        return sb.toString();
    }
}
