-- Runs after every migration that changed something (Flyway callback), because the content scripts fill the ready-made tests again.
-- Takes the questions of sealed papers (V28) out of the chapter mocks and the crash-course mocks. A test someone took before
-- 28 Dec 2026 keeps its questions, so its results stay as they were. Once a paper opens, the next run of the content script
-- of a subject puts its questions back.
DELETE FROM test_question tq USING test t
WHERE t.id = tq.test_id AND t.owner_user_id IS NULL AND t.kind IN ('CHAPTER', 'MOCK')
  AND tq.question_id IN (SELECT question_id FROM sealed_question)
  AND NOT EXISTS (SELECT 1 FROM test_attempt ta WHERE ta.test_id = t.id AND ta.started_at < '2026-12-28 00:00+05:30');
