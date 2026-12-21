package com.rajdeep.powerprep.studiedmock;

import java.util.Collection;
import java.util.List;

interface StudiedMockRepository {
    List<StudiedMockSummary.Chapter> studiedChapters(long userId);

    List<StudiedMockSummary.Mock> mocks(long userId);

    /**
     * Up to {@code length} questions of the chapters, spread evenly over them; inside a chapter the ones answered wrong
     * last time come first, then the untried and the unsure ones, then the rest, at random.
     */
    List<Integer> pick(long userId, Collection<Integer> chapterIds, boolean pyqOnly, int length);

    /** The chapters' names, in the order given. */
    List<String> chapterNames(Collection<Integer> chapterIds);

    Integer testIdByCode(String code);

    int createTest(String code, String title, String description, long ownerId, List<Integer> questionIds);
}
