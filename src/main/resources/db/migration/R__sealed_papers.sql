-- The GATE papers kept unseen, and their days (first made in V28; change a day here). GATE 2022 is the whole paper of 26 January
-- (owner, 31 Dec 2026: "GATE 2023 was tough ... can you keep GATE 2022 instead"). It is kept only from 4 January: before that, its
-- questions are part of the practice for APGCL. GATE 2024 is the whole paper of 30 January and is kept from 4 January too (owner, 2 Jan 2027:
-- "Yes, keep it out"). The days of the papers are in src/gatePlan.ts of power-prep-web.
ALTER TABLE sealed_paper ADD COLUMN IF NOT EXISTS sealed_from DATE NOT NULL DEFAULT '2026-12-28';   -- first day (India) it is kept unseen
INSERT INTO sealed_paper(year, sealed_from, opens_on) VALUES
    (2022, '2027-01-04', '2027-01-27'), (2024, '2027-01-04', '2027-01-31'), (2025, '2026-12-28', '2027-02-04'), (2026, '2026-12-28', '2027-02-06')
ON CONFLICT (year) DO UPDATE SET sealed_from = excluded.sealed_from, opens_on = excluded.opens_on;

-- A question that an APSC paper asked too is not sealed: it is past APSC material.
CREATE OR REPLACE VIEW sealed_question AS
SELECT qs.question_id, min(sp.sealed_from) AS sealed_from
FROM sealed_paper sp JOIN source s ON s.kind = 'GATE' AND s.year = sp.year JOIN question_source qs ON qs.source_id = s.id
WHERE qs.q_no NOT LIKE '~%' AND (now() AT TIME ZONE 'Asia/Kolkata')::date BETWEEN sp.sealed_from AND sp.opens_on - 1
  AND NOT EXISTS (SELECT 1 FROM question_source x JOIN source o ON o.id = x.source_id
                  WHERE x.question_id = qs.question_id AND x.q_no NOT LIKE '~%' AND o.kind = 'STATE')
GROUP BY qs.question_id;
