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

    /**
     * SQL: takes the questions of papers kept unseen today out of a ready-made test {@code :tid}, unless it was taken before they were kept
     * (as afterMigrateApplied__sealed_papers does for all of them, but that runs only with a release).
     */
    public static final String CLEAN_TEST = """
            DELETE FROM test_question tq USING test t, sealed_question sq
            WHERE t.id = :tid AND t.id = tq.test_id AND sq.question_id = tq.question_id AND t.owner_user_id IS NULL AND t.kind IN ('CHAPTER', 'MOCK')
              AND NOT EXISTS (SELECT 1 FROM test_attempt ta WHERE ta.test_id = t.id AND ta.started_at < sq.sealed_from::timestamp AT TIME ZONE 'Asia/Kolkata')""";
}
