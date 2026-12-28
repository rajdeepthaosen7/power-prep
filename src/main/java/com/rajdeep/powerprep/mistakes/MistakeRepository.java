package com.rajdeep.powerprep.mistakes;

import java.util.List;

public interface MistakeRepository {
    /** Every question that was ever wrong, unsure or left blank in a mock: Level 1, Level 2, cleared; in each the last two electrical mocks and APSC papers first. */
    List<MistakeRow> log(long userId);
    /** Every question the user answered, latest answer first (at most {@code limit}). */
    List<MistakeRow> attempted(long userId, int limit);
    long wrongAttempts(long userId, int questionId);
    void saveReason(long userId, int questionId, MistakeReason reason);
    void clearReason(long userId, int questionId);
}
