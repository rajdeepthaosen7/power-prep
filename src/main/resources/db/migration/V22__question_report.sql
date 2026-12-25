-- "Report a problem" on a question (owner, 25 Dec 2026: "a report button that will collect such questions, with optional
-- comments"). One row for every time a question is reported; the list shows one entry per question with its reports.
-- fixed_at: when the question was put right. A question is open while it has a report that is not fixed, so reporting a
-- fixed question again opens it again and the old reports stay as history.
CREATE TABLE question_report (
    id          BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id     BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
    question_id INT    NOT NULL REFERENCES question(id) ON DELETE CASCADE,
    comment     TEXT   NOT NULL DEFAULT '' CHECK (char_length(comment) <= 1000),
    place       TEXT   NOT NULL DEFAULT '' CHECK (char_length(place) <= 200),
    path        TEXT CHECK (char_length(path) <= 300),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    fixed_at    TIMESTAMPTZ
);
CREATE INDEX question_report_question ON question_report (question_id, created_at);
