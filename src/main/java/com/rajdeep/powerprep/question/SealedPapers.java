package com.rajdeep.powerprep.question;

/**
 * GATE papers kept unseen until the day they are taken (R__sealed_papers: table sealed_paper, view sealed_question, which
 * empties by itself when a paper opens). Everything the portal puts together by itself leaves their questions out; a whole paper, a year picked
 * by hand and the chapters do not.
 */
public final class SealedPapers {
    private SealedPapers() {}

    /** SQL: true when every GATE paper of the years {@code :from} to {@code :to} is a sealed one, so they were picked by hand. */
    public static String pickedByHand(String from, String to) {
        return "NOT EXISTS (SELECT 1 FROM source gp WHERE gp.kind = 'GATE' AND gp.year BETWEEN :" + from + " AND :" + to
            + " AND gp.year NOT IN (SELECT year FROM sealed_paper))";
    }
}
