-- Old current affairs (owner, 26 Dec 2026: "is this not an old current affairs? ... mind it with a tag as current affairs").
-- news_year: the year of the news a past question is about (NULL: not a news question).
-- news_over: it was only news of that year, so the mocks made on press leave it out; FALSE: the fact lasts and can still come.
ALTER TABLE question
    ADD COLUMN news_year SMALLINT CHECK (news_year BETWEEN 2000 AND 2100),
    ADD COLUMN news_over BOOLEAN NOT NULL DEFAULT FALSE,
    ADD CONSTRAINT question_news_over_has_year CHECK (NOT news_over OR news_year IS NOT NULL);
