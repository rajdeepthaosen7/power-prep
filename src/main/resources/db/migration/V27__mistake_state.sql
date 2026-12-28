-- V27: the two levels of mistakes (owner, 27 Dec 2026: "2 buckets, level 1 and level 2 for wrong and left out question, clear
-- level 1, it stays in level 2, then cleared"; "build it dynamically so that upcoming mocks fall automatically").
-- Takes over from retest_state (V10, kept for the app version still running during a deploy). New here: a question left
-- blank in a timed test handed in with at least one answer is a bad answer too, at the time the test was handed in. A set
-- made of earlier mistakes (codes own:<user>:fix / wrong / level) is not a new mock: a blank there changes nothing.
-- sure_days: distinct days (India) with a right, sure answer after the last bad one. 0 = Level 1, 1 = Level 2, 2 = cleared
-- (mistakes.RetestRule). last_sure_on: the day of the latest of them; Level 2 opens the day after.
-- priority: 0 = in one of the user's last two electrical mocks, 1 = asked in an APSC paper, 2 = the rest.
CREATE VIEW mistake_state AS
WITH bad_answer AS (
    SELECT user_id, question_id, attempted_at AS at, FALSE AS blank
    FROM attempt WHERE is_correct = FALSE OR self_mark IN ('GUESSED', 'DONT_KNOW')
    UNION ALL
    SELECT ta.user_id, tq.question_id, ta.submitted_at, TRUE
    FROM test_attempt ta JOIN test t ON t.id = ta.test_id JOIN test_question tq ON tq.test_id = ta.test_id
    WHERE ta.status = 'SUBMITTED' AND ta.mode = 'TEST' AND coalesce(ta.n_correct, 0) + coalesce(ta.n_wrong, 0) > 0
      AND NOT (t.code LIKE 'own:%' AND split_part(t.code, ':', 3) IN ('fix', 'wrong', 'level'))
      AND NOT EXISTS (SELECT 1 FROM attempt a WHERE a.test_attempt_id = ta.id AND a.question_id = tq.question_id)),
bad AS (
    SELECT user_id, question_id, max(at) AS last_bad_at, (array_agg(blank ORDER BY at DESC, blank))[1] AS last_bad_blank
    FROM bad_answer GROUP BY user_id, question_id),
recent AS (
    SELECT user_id, test_id, row_number() OVER (PARTITION BY user_id ORDER BY submitted_at DESC) AS nth
    FROM (SELECT ta.user_id, ta.test_id, ta.submitted_at FROM test_attempt ta JOIN test t ON t.id = ta.test_id
          WHERE ta.status = 'SUBMITTED' AND ta.mode = 'TEST' AND coalesce(ta.n_correct, 0) + coalesce(ta.n_wrong, 0) > 0
            AND t.code LIKE 'own:%' AND split_part(t.code, ':', 3) IN ('apgcl', 'apgcl-half')) m)
SELECT b.user_id, b.question_id, b.last_bad_at, b.last_bad_blank, s.sure_days, s.last_sure_on,
       CASE WHEN EXISTS (SELECT 1 FROM recent r JOIN test_question tq ON tq.test_id = r.test_id
                         WHERE r.user_id = b.user_id AND r.nth <= 2 AND tq.question_id = b.question_id) THEN 0
            WHEN EXISTS (SELECT 1 FROM question_source qs JOIN source so ON so.id = qs.source_id
                         WHERE qs.question_id = b.question_id AND so.kind = 'STATE' AND qs.q_no NOT LIKE '~%') THEN 1
            ELSE 2 END AS priority
FROM bad b CROSS JOIN LATERAL (
    SELECT count(DISTINCT (x.attempted_at AT TIME ZONE 'Asia/Kolkata')::date) AS sure_days,
           max((x.attempted_at AT TIME ZONE 'Asia/Kolkata')::date) AS last_sure_on
    FROM attempt x WHERE x.user_id = b.user_id AND x.question_id = b.question_id AND x.is_correct
      AND (x.self_mark IS NULL OR x.self_mark = 'KNEW') AND x.attempted_at > b.last_bad_at) s;
