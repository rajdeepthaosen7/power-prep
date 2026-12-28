package com.rajdeep.powerprep.mistakes;

/**
 * When a question is on the retest list (docs/pyq-plan.md), and on which level (owner, 27 Dec 2026). Its data: view mistake_state (V27).
 * It goes on the list, Level 1, when an answer is wrong, or right but marked "I guessed" / "I didn't know", or when it is left
 * blank in a timed mock. Right and sure moves it to Level 2, which opens the next day; right and sure then clears it. A bad
 * answer at any time puts it back to Level 1.
 * It leaves the list only after it is answered right, and not marked unsure, on two different days after that.
 * Days are counted in India time.
 */
public final class RetestRule {
    public static final int SURE_DAYS_TO_CLEAR = 2;

    private RetestRule() {}

    /**
     * @param hadBadAnswer  the question was ever wrong or marked unsure
     * @param sureDaysAfter distinct days with a right, sure answer after the last bad one
     */
    public static boolean isOpen(boolean hadBadAnswer, long sureDaysAfter) {
        return hadBadAnswer && sureDaysAfter < SURE_DAYS_TO_CLEAR;
    }

    /** 1 or 2 while the question is on the list, null when it never was or is cleared. {@code sureDaysAfter} null = never a bad answer. */
    public static Integer level(Long sureDaysAfter) {
        return isOpen(sureDaysAfter != null, sureDaysAfter == null ? 0 : sureDaysAfter) ? Integer.valueOf(1 + sureDaysAfter.intValue()) : null;
    }

    /** SQL for a row {@code ms} of mistake_state that can be solved today: Level 1, or Level 2 from the day after it was right. */
    public static final String DUE_SQL = "(ms.sure_days = 0 OR (ms.sure_days = 1 AND ms.last_sure_on < (now() AT TIME ZONE 'Asia/Kolkata')::date))";
}
