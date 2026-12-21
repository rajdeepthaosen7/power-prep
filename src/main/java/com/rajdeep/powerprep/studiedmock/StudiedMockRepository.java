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

    /** Paper I questions on the retest list (wrong, or right but unsure, not yet cleared): latest-wrong first, then at random. */
    List<Integer> pickWrong(long userId, int length);

    long wrongOpen(long userId);

    /** Past questions of one subject, untried first, then wrong last time, then the rest, at random. */
    List<Integer> pickSubject(long userId, String subjectSlug, int count, Collection<Integer> exclude);

    List<StudiedMockSummary.OldGate> oldGate(long userId);

    /** The chapters' names, in the order given. */
    List<String> chapterNames(Collection<Integer> chapterIds);

    Integer testIdByCode(String code);

    int createTest(String code, String title, String description, long ownerId, List<Integer> questionIds);
}
