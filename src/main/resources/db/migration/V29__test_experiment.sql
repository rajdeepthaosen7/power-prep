-- The switch "Experiment" in a mock (owner, 28 Dec 2026: "in the mocks add this experiment button. Which I'll toggle when my
-- attempt is complete based on my knowledge and then i start eliminations and somewhere pure guess"). One row for each question
-- answered or changed after the switch was put on, saved when the test is submitted. part: options were cut first, or a pure
-- guess. before_correct: was the answer given before the switch right; NULL = it was still blank. The answer itself is in
-- attempt, marked GUESSED, so a lucky one never counts as known. No rows = the switch was not used.
CREATE TABLE test_experiment (
    test_attempt_id BIGINT     NOT NULL REFERENCES test_attempt(id) ON DELETE CASCADE,
    question_id     INT        NOT NULL REFERENCES question(id) ON DELETE CASCADE,
    part            VARCHAR(5) NOT NULL CHECK (part IN ('CUT', 'GUESS')),
    before_correct  BOOLEAN,
    PRIMARY KEY (test_attempt_id, question_id)
);
