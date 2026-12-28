-- V28: papers kept unseen until the day they are taken (owner, 28 Dec 2026: "reserve the actual GATE 2025 and 2026 EE papers for
-- the final week", "untouched until then"). A sealed question stays out of everything the portal puts together by itself:
-- mocks, one-at-a-time sets, subject and chapter sets, and the list of mistakes. A whole paper, a year picked by hand and the
-- chapters show it as before. opens_on: the day after the paper is planned (GATE plan page, src/gatePlan.ts in power-prep-web:
-- 3 and 5 February), so its mistakes can be practised from then on.
CREATE TABLE sealed_paper (
    year     INT PRIMARY KEY,   -- year of the GATE EE paper
    opens_on DATE NOT NULL      -- first day (India) on which its questions may come up again
);
INSERT INTO sealed_paper(year, opens_on) VALUES (2025, '2027-02-04'), (2026, '2027-02-06');

-- A question that an APSC paper asked too is not sealed: it is past APSC material.
CREATE VIEW sealed_question AS
SELECT DISTINCT qs.question_id
FROM sealed_paper sp JOIN source s ON s.kind = 'GATE' AND s.year = sp.year JOIN question_source qs ON qs.source_id = s.id
WHERE qs.q_no NOT LIKE '~%' AND (now() AT TIME ZONE 'Asia/Kolkata')::date < sp.opens_on
  AND NOT EXISTS (SELECT 1 FROM question_source x JOIN source o ON o.id = x.source_id
                  WHERE x.question_id = qs.question_id AND x.q_no NOT LIKE '~%' AND o.kind = 'STATE');
