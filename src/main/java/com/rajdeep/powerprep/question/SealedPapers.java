package com.rajdeep.powerprep.question;

/**
 * GATE papers kept unseen until the day they are taken (V28: table sealed_paper, view sealed_question, which empties by itself
 * when a paper opens). Everything the portal puts together by itself leaves their questions out; a whole paper, a year picked
 * by hand and the chapters do not.
 */
public final class SealedPapers {
    private SealedPapers() {}

    /** SQL: true when a year range from {@code :param} on is only about sealed years, so they were picked by hand. */
    public static String pickedFrom(String param) { return ":" + param + " >= (SELECT min(year) FROM sealed_paper)"; }
}
