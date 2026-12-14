package com.rajdeep.powerprep.ref;

import java.util.LinkedHashSet;
import java.util.Optional;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** A parsed item number like "Q482": its kind and number. Case and spaces around it do not matter ("q482"). */
public record RefCode(ItemKind kind, int num) {
    private static final Pattern CODE = Pattern.compile("\\s*([CTQMctqm])\\s*(\\d{1,9})\\s*");

    public static Optional<RefCode> parse(String text) {
        if (text == null) return Optional.empty();
        Matcher m = CODE.matcher(text);
        if (!m.matches()) return Optional.empty();
        int num;
        try {
            num = Integer.parseInt(m.group(2));
        } catch (NumberFormatException e) {
            return Optional.empty();
        }
        if (num <= 0) return Optional.empty();
        return Optional.of(new RefCode(ItemKind.ofLetter(m.group(1).charAt(0)), num));
    }

    /** Parses a comma-separated list, keeping the first of any repeats and skipping anything that is not a code. */
    public static Set<RefCode> parseList(String text, int max) {
        Set<RefCode> out = new LinkedHashSet<>();
        if (text == null) return out;
        for (String part : text.split(",")) {
            parse(part).ifPresent(out::add);
            if (out.size() >= max) break;
        }
        return out;
    }

    public String code() { return kind.code(num); }
}
