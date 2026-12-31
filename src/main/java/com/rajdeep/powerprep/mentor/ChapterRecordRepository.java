package com.rajdeep.powerprep.mentor;

import java.time.Instant;
import java.util.List;

interface ChapterRecordRepository {
    /** Every chapter with a first answer after {@code since} or an open mistake, in the site's order. */
    List<ChapterRecord> chapters(long userId, Instant since);
}
