-- The log of the mocks (owner, 25 Dec 2026): one entry for each reviewed mock, read by admins only on /mock-report.
-- This repo is public, so the entries themselves are written straight into this table and never into a file here.
-- body: plain lines, each "- **Label:** text". test_attempt_id: the try it is about (none: a note on no single mock).
CREATE TABLE mock_log (
    id              BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    test_attempt_id BIGINT UNIQUE REFERENCES test_attempt(id) ON DELETE SET NULL,
    title           TEXT NOT NULL CHECK (btrim(title) <> '' AND char_length(title) <= 200),
    body            TEXT NOT NULL CHECK (btrim(body) <> '' AND char_length(body) <= 20000),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);
