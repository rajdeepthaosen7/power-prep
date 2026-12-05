-- Revision mode for tests: every question at once like TEST, answers after submit, but no timer.
ALTER TABLE test_attempt DROP CONSTRAINT IF EXISTS test_attempt_mode_check;
ALTER TABLE test_attempt ADD CONSTRAINT test_attempt_mode_check CHECK (mode IN ('TEST', 'PREPARE', 'REVISION'));
