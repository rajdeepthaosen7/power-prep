-- A chapter can belong to a named part of its paper (owner, 14 Dec 2026: Paper II GS gets its own page, grouped like the
-- APSC paper: English, Aptitude and reasoning, Emotional intelligence, GK). NULL for subjects that have no parts.
ALTER TABLE chapter ADD COLUMN part TEXT;
