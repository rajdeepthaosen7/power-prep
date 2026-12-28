-- V30: past questions that share one statement, data or figure (owner, 28 Dec 2026: "the second question from that linked question is
-- only given in mock"). A mock takes every part of a set, side by side and in order, or none (studiedmock/LinkedQuestions).
-- Filled from content/linked.yml by R__content_zzzz_linked.sql.
CREATE TABLE question_linked (
    question_id INT PRIMARY KEY REFERENCES question(id) ON DELETE CASCADE,
    set_key     TEXT NOT NULL,      -- content key of the first part
    part        SMALLINT NOT NULL,  -- 1, 2, ... in the order of the paper
    UNIQUE (set_key, part)
);
