-- "Revisited" on the questions of a finished test (owner, 27 Dec 2026: "I dont have a choice to see if I have revisited that
-- or not. may be revisit attempt can be tick and counted as well"). Solving a question again counts by itself (a later row in
-- attempt), so only what attempt cannot tell is kept here: how often he marked the solution as read, and when he took the
-- tick off. Tries up to off_at do not count any more. The score and the answers of the test are never touched.
CREATE TABLE test_revisit (
    test_attempt_id BIGINT NOT NULL REFERENCES test_attempt(id) ON DELETE CASCADE,
    question_id     INT    NOT NULL REFERENCES question(id) ON DELETE CASCADE,
    times_read      INT    NOT NULL DEFAULT 0 CHECK (times_read >= 0),
    off_at          TIMESTAMPTZ,
    PRIMARY KEY (test_attempt_id, question_id)
);
