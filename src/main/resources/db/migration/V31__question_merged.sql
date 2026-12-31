-- V31: questions that were in the portal twice and are one now: which question took the place of the dropped copy, so that an answer still
-- sent for the old copy (an offline page saved before the join) is saved for the question that stays.
-- Filled from content/merged.yml by R__content_zzzz_merged.sql.
CREATE TABLE question_merged (
    dropped_id INT PRIMARY KEY REFERENCES question(id) ON DELETE CASCADE,
    kept_id    INT NOT NULL REFERENCES question(id) ON DELETE CASCADE,
    letters    VARCHAR(4) NOT NULL DEFAULT 'ABCD'   -- where options A to D of the dropped copy stand in the kept one, '-' = not there
);
