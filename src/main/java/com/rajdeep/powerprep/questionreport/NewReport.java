package com.rajdeep.powerprep.questionreport;

import com.rajdeep.powerprep.common.error.BadRequestException;
import java.util.regex.Pattern;

/**
 * A report as it is saved. {@code place}: where the user was, in words (Mock "APGCL Paper I", question 12).
 * {@code path}: that page on the site, null when it is not a plain path of ours.
 */
public record NewReport(int questionId, String comment, String place, String path) {
    static final int MAX_COMMENT = 1000, MAX_PLACE = 200, MAX_PATH = 300;
    /** Starts with one slash, so a stored link can never lead to another site. */
    private static final Pattern PATH = Pattern.compile("/(?![/\\\\])[\\w\\-./?=&%:+~]*");

    public static NewReport of(Integer questionId, String comment, String place, String path) {
        if (questionId == null) throw new BadRequestException("say which question");
        String c = clean(comment);
        if (c.length() > MAX_COMMENT) throw new BadRequestException("The comment is too long (" + MAX_COMMENT + " letters at most).");
        String p = clean(place);
        String link = clean(path);
        return new NewReport(questionId, c, p.length() > MAX_PLACE ? p.substring(0, MAX_PLACE) : p,
            link.length() <= MAX_PATH && PATH.matcher(link).matches() ? link : null);
    }

    private static String clean(String s) { return s == null ? "" : s.replace("\u0000", "").strip(); }
}
