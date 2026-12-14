-- V20: Question bank (one place for every past question we have touched).
-- * bank_paper: for each source paper, where our copy of the paper is kept and how many questions it has
--   (when gate_paper_total does not already say). Filled by R__content_zzzzz_bank.sql from content/bank/bank.yml.
-- * bank_gap: why a question of a paper is not written in the portal: either it has no row at all (MISSING),
--   or its row is only listed with a topic and no text (status TAGGED). Same file.
-- * Two stale source rows are removed. The content files were corrected long ago, but build_sql.py only
--   upserts source rows, so the old labels stayed in the database and the Progress page counted them:
--   GATE 1992 6.6 (the question is GATE 1993 6.6) and GATE 2006 Q14 (the question is GATE 2006 Q10).

CREATE TABLE bank_paper (
    source_id INT PRIMARY KEY REFERENCES source(id) ON DELETE CASCADE,
    file_ref  TEXT NOT NULL,            -- where our copy is: a repo path, "Google Drive (dump)", "owner's PC (dump/ folder)" ...
    total     INT,                      -- questions in the paper (technical part), when known
    note      TEXT NOT NULL DEFAULT ''
);

CREATE TABLE bank_gap (
    source_id INT NOT NULL REFERENCES source(id) ON DELETE CASCADE,
    q_no      TEXT NOT NULL,            -- as in question_source: "1.12", "37", "S1-Q23"
    marks     NUMERIC(4,2),
    why       TEXT NOT NULL,            -- short code: FIGURE, MISPRINT, TWO_ANSWERS, MATHS, NOT_IN_COPY ...
    reason    TEXT NOT NULL,            -- plain words for the page
    PRIMARY KEY (source_id, q_no)
);

DELETE FROM question_source qs USING source s, question q
 WHERE s.id = qs.source_id AND q.id = qs.question_id
   AND ((s.code = 'GATE-1992' AND qs.q_no = '6.6' AND q.content_key = 'gate-1992-6-6')
     OR (s.code = 'GATE-2006' AND qs.q_no = '14' AND q.content_key = 'gate-2006-14'));
