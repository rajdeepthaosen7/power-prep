-- V19: site search (PR 11 of the study-board plan).
-- * search_doc holds one row per thing the search box can find: chapters, topics, lesson notes (one row per
--   note section), written past questions and published mocks. Our own mock questions are left out.
-- * search_word is every word that appears in those rows, so a slip like "tranformer" can be put right
--   (pg_trgm finds the nearest real word).
-- * Both tables are rebuilt by rebuild_search_index() (R__search_index.sql), which the Flyway callback
--   afterMigrateApplied.sql runs after every deploy that changed any migration or content.

CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE TABLE search_doc (
    id           BIGSERIAL PRIMARY KEY,
    grp          TEXT NOT NULL,          -- PAGE (chapters, topics), NOTE, QUESTION, MOCK
    kind         TEXT NOT NULL,          -- CHAPTER, TOPIC, NOTE, QUESTION, MOCK
    ref_id       INT NOT NULL,           -- id in its own table
    num          INT,                    -- item number (C14, T57, Q482, M8), where it has one
    scope        TEXT NOT NULL,          -- P1 (Paper I), P2 (Paper II, GS), MATHS
    title        TEXT NOT NULL,
    place        TEXT NOT NULL DEFAULT '',   -- where it lives: "Power Systems › Per-unit system"
    body         TEXT NOT NULL DEFAULT '',   -- plain words (formulas, figures and markup taken out)
    subject_slug TEXT,
    chapter_slug TEXT,
    topic_slug   TEXT,
    section_id   INT,
    test_code    TEXT,
    exams        TEXT[] NOT NULL DEFAULT '{}', -- past questions: the exams it was asked in (GATE, APGCL ...)
    years        INT[] NOT NULL DEFAULT '{}',  -- past questions: the years it was asked in
    sort         INT NOT NULL DEFAULT 0, -- study order, to break ties
    doc          TSVECTOR NOT NULL
);
CREATE INDEX ix_search_doc_doc ON search_doc USING gin (doc);
CREATE INDEX ix_search_doc_grp ON search_doc (grp);
CREATE INDEX ix_search_doc_subject ON search_doc (subject_slug, chapter_slug);

CREATE TABLE search_word (
    word TEXT PRIMARY KEY,
    n    INT NOT NULL                    -- in how many rows of search_doc it appears
);
CREATE INDEX ix_search_word_trgm ON search_word USING gin (word gin_trgm_ops);
