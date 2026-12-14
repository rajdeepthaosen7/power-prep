-- "What's new": one row per site update (a deployment), with its plain-English lines and its links.
-- Filled by R__site_updates.sql, which content/tools/build_updates.py builds from content/updates/*.yml.
CREATE TABLE site_update (
    key          TEXT PRIMARY KEY,                 -- the entry's file name, e.g. 2026-12-14-electric-circuits-rewrite
    published_at TIMESTAMPTZ NOT NULL,             -- when it went live (IST time in the file, or the deploy time)
    title        TEXT NOT NULL
);
CREATE INDEX idx_site_update_published ON site_update(published_at DESC);

CREATE TABLE site_update_line (
    update_key TEXT NOT NULL REFERENCES site_update(key) ON DELETE CASCADE,
    pos        INT  NOT NULL,
    text       TEXT NOT NULL,
    PRIMARY KEY (update_key, pos)
);

CREATE TABLE site_update_link (
    update_key TEXT NOT NULL REFERENCES site_update(key) ON DELETE CASCADE,
    pos        INT  NOT NULL,
    kind       TEXT NOT NULL CHECK (kind IN ('chapter', 'lesson', 'page', 'pr')),
    label      TEXT NOT NULL,
    context    TEXT NOT NULL DEFAULT '',          -- e.g. the subject name of a chapter link
    href       TEXT NOT NULL,                     -- a site path (/study/...) or a GitHub pull request URL
    PRIMARY KEY (update_key, pos)
);

-- Updates a user has opened on the What's new page. No foreign key to site_update: entries are rewritten by the content build.
CREATE TABLE site_update_seen (
    user_id    BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
    update_key TEXT   NOT NULL,
    seen_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (user_id, update_key)
);
