-- GATE EE paper totals: the number of technical 1-mark and 2-mark questions in each paper (and set), counted from the paper.
-- Source of truth for "in paper" on the Dashboard. Filled by R__gate_paper_totals.sql from content/gate-papers/totals.yml.
CREATE TABLE gate_paper_total (
    source_id INT  NOT NULL REFERENCES source(id),
    set_code  TEXT NOT NULL DEFAULT '',        -- 'S1'..'S3' for 2014-2016 (q_no prefix), '' otherwise
    one_mark  INT  NOT NULL CHECK (one_mark >= 0),
    two_mark  INT  NOT NULL CHECK (two_mark >= 0),
    basis     TEXT NOT NULL,                   -- how it was counted
    PRIMARY KEY (source_id, set_code)
);

-- Every GATE question_source row with its paper set. Used by the Dashboard and by the totals check.
CREATE VIEW gate_paper_question AS
SELECT qs.source_id, s.year,
       CASE WHEN qs.q_no ~ '^S[0-9]-' THEN substr(qs.q_no, 1, 2) ELSE '' END AS set_code,
       qs.q_no, qs.question_id, qs.marks
FROM question_source qs JOIN source s ON s.id = qs.source_id
WHERE s.exam = 'GATE';

-- Rows that break the paper totals: more questions than the paper has, marks other than 1 or 2, or a paper with no total.
-- Must be empty; PaperTotalsCheckTest fails the build otherwise.
CREATE VIEW gate_paper_total_problem AS
WITH c AS (
  SELECT source_id, set_code,
         count(*) FILTER (WHERE marks = 1) AS one_mark,
         count(*) FILTER (WHERE marks = 2) AS two_mark,
         count(*) FILTER (WHERE marks IS NULL OR marks NOT IN (1, 2)) AS bad_marks
  FROM gate_paper_question GROUP BY source_id, set_code)
SELECT s.code, c.set_code,
       CASE WHEN t.source_id IS NULL THEN 'no total for this paper'
            WHEN c.bad_marks > 0 THEN c.bad_marks || ' question(s) with marks other than 1 or 2'
            WHEN c.one_mark > t.one_mark THEN 'portal has ' || c.one_mark || ' one-mark questions, paper has ' || t.one_mark
            ELSE 'portal has ' || c.two_mark || ' two-mark questions, paper has ' || t.two_mark END AS problem
FROM c JOIN source s ON s.id = c.source_id
LEFT JOIN gate_paper_total t ON t.source_id = c.source_id AND t.set_code = c.set_code
WHERE t.source_id IS NULL OR c.bad_marks > 0 OR c.one_mark > t.one_mark OR c.two_mark > t.two_mark;
