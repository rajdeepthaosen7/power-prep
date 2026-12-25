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

    /** Every Paper I past question the APGCL-pattern mock may ask (GATE and state papers, no MSQ), with the user's latest answer. */
    List<MockCandidate> apgclCandidates(long userId);

    /** Every General Studies question the full mock may add (past ones and ours), with the user's latest answer. */
    List<GsCandidate> gsCandidates(long userId);

    List<StudiedMockSummary.OldGate> oldGate(long userId);

    /** The chapters' names, in the order given. */
    List<String> chapterNames(Collection<Integer> chapterIds);

    Integer testIdByCode(String code);

    /** A named part of a test ({@code name} null: the test has no parts). */
    record Section(String name, List<Integer> questionIds) {}

    int createTest(String code, String title, String description, long ownerId, List<Section> sections);
}
