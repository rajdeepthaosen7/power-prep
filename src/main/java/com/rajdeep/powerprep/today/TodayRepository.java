package com.rajdeep.powerprep.today;

import java.util.Collection;
import java.util.List;
import java.util.Map;

public interface TodayRepository {
    /** Chapters with notes, in study order: Circuits first, then Power Systems (the two tracks), then the rest. */
    List<TrackChapter> chaptersWithNotes(long userId);
    /** For each given chapter: its first topic that still has exam questions the user has not attempted (chapters with none are left out). One query for all chapters. */
    Map<Integer, TodayPlan.TopicLink> firstUnattemptedTopics(Collection<Integer> chapterIds, long userId);
    List<RevisionRow> studiedChapters(long userId);
    TodayPlan.MistakeCounts mistakeCounts(long userId);
    /** Mixed mocks of studied chapters, with the user's best score in percent (null if never taken). */
    List<TodayPlan.MockToRetake> mixedMocksOfStudiedChapters(long userId);
    TodayPlan.Activity activity(long userId);
}
