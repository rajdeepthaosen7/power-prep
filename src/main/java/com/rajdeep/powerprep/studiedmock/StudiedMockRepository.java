package com.rajdeep.powerprep.studiedmock;

import java.util.Collection;
import java.util.List;

interface StudiedMockRepository {
    int ALL = Integer.MAX_VALUE;

    List<StudiedMockSummary.Chapter> studiedChapters(long userId);

    List<StudiedMockSummary.Mock> mocks(long userId);

    /**
     * Up to {@code length} questions of the chapters, spread evenly over them; inside a chapter the ones answered wrong
     * last time come first, then the untried and the unsure ones, then the rest, at random. With {@code length}
     * {@link #ALL}: all of them, in that order.
     */
    List<Integer> pick(long userId, Collection<Integer> chapterIds, boolean pyqOnly, int length);

    /** Paper I questions on the retest list that can be solved today: Level 1, then what is open of Level 2; the last two electrical mocks and APSC papers first. */
    List<Integer> pickWrong(long userId, int length);

    long wrongOpen(long userId);
    /** Questions of one level (1 or 2) that can be solved today, of one subject or one test when given: last two electrical mocks and APSC papers first. */
    /**
     * Easy Level 1 mistakes with one right option, the wrong and guessed ones before the blank ones, and what APGCL, AEGCL and APDCL asked most in
     * 2023 first; at most two of a topic. Returned topic by topic. The questions of the easy linked mocks are left out: they come there.
     */
    List<Integer> pickEasyMistakes(long userId, int electrical, int general);

    List<Integer> pickLevel(long userId, int level, String subject, Long attemptId, int length);

    /** Every Paper I past question the APGCL-pattern mock may ask (GATE and state papers, no MSQ), with the user's latest answer. */
    List<MockCandidate> apgclCandidates(long userId);

    /** The questions of a submitted test answered wrong or left blank, in its order (none when it is not the user's, or not submitted). */
    List<Integer> mistakesOf(long userId, long attemptId);

    /** The title of the user's submitted test; null when there is none with this id. */
    String submittedTitle(long userId, long attemptId);

    /** Every past General Studies question a Paper II mock may ask, with the user's latest answer. */
    List<GsCandidate> gsCandidates(long userId);

    /** The words, options and right answers of these questions, to find the same question under another number. */
    List<SameQuestions.Text> texts(long userId, Collection<Integer> questionIds);

    /** The past questions that share one statement, data or figure. */
    LinkedQuestions linked();

    List<StudiedMockSummary.OldGate> oldGate(long userId);

    /** The chapters' names, in the order given. */
    List<String> chapterNames(Collection<Integer> chapterIds);

    /** The past questions of 2010 to 2022 a growing GATE mock may ask, and those already in one of the user's. */
    List<GrowingMock.Candidate> growingCandidates(long userId);

    /** The user's tries at the growing mocks, newest first. */
    List<GrowingMock.Try> growingTries(long userId);

    int createGrowing(String code, String title, String description, long ownerId, List<GrowingMock.Section> sections);

    Integer testIdByCode(String code);

    /** A named part of a test ({@code name} null: the test has no parts). */
    record Section(String name, List<Integer> questionIds) {}

    int createTest(String code, String title, String description, long ownerId, List<Section> sections);
}
