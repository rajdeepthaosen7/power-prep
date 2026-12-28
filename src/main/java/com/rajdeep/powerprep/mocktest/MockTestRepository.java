package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.question.OptionRow;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.Set;

public interface MockTestRepository {
    List<TestList.Chapter> chaptersOf(String subjectSlug);
    List<TestList.Test> publishedTests(String subjectSlug);
    List<TestList.Attempt> attempts(long userId, String subjectSlug);
    /** Crash-course mocks (code crash-*), in order, and the user's attempts at them. */
    List<TestList.Test> crashTests();
    List<TestList.Attempt> crashAttempts(long userId);

    /** Of every test the user opened, by test id: how many of its questions have no answer by the user since then. */
    Map<Integer, Integer> leftByTest(long userId);

    /** A published test the user may take: a shared mock, or the user's own PYQ selection. */
    Optional<TestMeta> publishedTest(int testId, long userId);
    Optional<Long> openAttempt(long userId, int testId, TestMode mode, TestStyle style);
    long createAttempt(long userId, int testId, TestMode mode, TestStyle style);
    Optional<TestAttemptRow> attempt(long attemptId, long userId);
    /** Deletes a running attempt of the user (answers saved in it go too). */
    void deleteRunningAttempt(long attemptId, long userId);

    List<StartedTest.QuestionRow> questionsOf(int testId);
    List<Integer> questionIds(int testId);
    /** Options (with answer flags) of every question of the test, by question id. */
    Map<Integer, List<OptionRow>> optionsOf(int testId);
    /** Single-answer MCQ versions of the test's MSQ questions, by question id. */
    Map<Integer, List<OptionRow>> mcqOptionsOf(int testId);
    /** Answers already saved inside this test attempt (PREPARE mode saves them one by one). */
    List<AnsweredRow> answeredIn(long attemptId);
    /** SVG figures of the test's questions, by key; those of the full solutions (key {@code sol-...}) only when asked for. */
    Map<String, String> figuresOf(int testId, boolean withSolutions);

    record AnsweredRow(int questionId, String chosenLabels, java.math.BigDecimal natValue, boolean correct, String selfMark) {}

    /** The user's comments on questions of this attempt, by question id. */
    void saveComments(long attemptId, Map<Integer, String> comments);
    /** The answers given or changed after the switch "Experiment" was put on. */
    void saveExperiment(long attemptId, List<ExperimentAnswer> answers);
    Map<Integer, ExperimentAnswer> experiment(long attemptId);
    void saveScore(long attemptId, TestScore score, Long timeMs);
    List<TestResult.QuestionRow> resultQuestions(long attemptId, int testId);
    List<TestResult.HistoryEntry> history(long userId, int testId);

    /** How often each question of a submitted attempt was gone back to, by question id; one never revisited is left out. */
    Map<Integer, Revisit> revisits(long attemptId);
    /** Where the questions of a test stand in the user's mistakes now, by question id; one that never went wrong is left out. */
    Map<Integer, MistakeLevel> levels(long userId, int testId);
    /** The user's tag "Not studied" on questions of this test, and putting it on or off. */
    Set<Integer> notStudied(long userId, int testId);
    void setNotStudied(long userId, int questionId, boolean on);
    /** The user has read this question's solution: one more. */
    void addRead(long attemptId, int questionId);
    /** Takes the tick off: reads and tries so far no longer count. */
    void clearRevisits(long attemptId, int questionId);
}
