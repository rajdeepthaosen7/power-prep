-- "Add comment" on a mock question (owner, 25 Dec 2026: "a comment for you to know my knowledge", for example which options
-- were ruled out). One per question of a try, saved when the test is submitted; also for a question left blank, which has
-- no attempt row. Shown beside the question in the result, and on the mock report.
CREATE TABLE test_comment (
    test_attempt_id BIGINT NOT NULL REFERENCES test_attempt(id) ON DELETE CASCADE,
    question_id     INT    NOT NULL REFERENCES question(id) ON DELETE CASCADE,
    comment         TEXT   NOT NULL CHECK (comment <> '' AND char_length(comment) <= 1000),
    PRIMARY KEY (test_attempt_id, question_id)
);
