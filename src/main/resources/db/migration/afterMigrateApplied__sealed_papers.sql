-- Runs after every migration that changed something (Flyway callback), because the content scripts fill the ready-made tests again.
-- Takes the questions of sealed papers (R__sealed_papers) out of the chapter mocks and the crash-course mocks. A test someone took
-- before the paper was sealed keeps its questions, so its results stay as they were. Once a paper opens, the next run of the
-- content script of a subject puts its questions back.
DELETE FROM test_question tq USING test t, sealed_question sq
WHERE t.id = tq.test_id AND sq.question_id = tq.question_id AND t.owner_user_id IS NULL AND t.kind IN ('CHAPTER', 'MOCK')
  AND NOT EXISTS (SELECT 1 FROM test_attempt ta WHERE ta.test_id = t.id AND ta.started_at < sq.sealed_from::timestamp AT TIME ZONE 'Asia/Kolkata');
