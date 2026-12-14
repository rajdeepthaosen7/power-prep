-- Study board: each user's own GitHub/GitLab-style project board.
-- Cards (with a per-user number #1, #2 ...), labels, exam milestones, weekly iterations (a card's week is the
-- Monday it starts on), links between cards, comments, history and "mentioned in" backlinks.

-- The old todo_item table (never used by the site) stays: the content scripts still look at it.

CREATE TABLE board_milestone (
  id         BIGSERIAL PRIMARY KEY,
  user_id    BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
  code       TEXT NOT NULL,                     -- written %CODE in comments, e.g. APGCL
  title      TEXT NOT NULL,
  due_date   DATE NOT NULL,
  closed_at  TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT board_milestone_code_chk CHECK (code ~ '^[A-Za-z0-9_-]{1,24}$')
);
CREATE UNIQUE INDEX ux_board_milestone_code ON board_milestone(user_id, upper(code));

CREATE TABLE board_label (
  id         BIGSERIAL PRIMARY KEY,
  user_id    BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
  name       TEXT NOT NULL,                     -- written ~Name or ~"Two words" in comments
  color      TEXT NOT NULL DEFAULT 'gray',
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT board_label_name_chk CHECK (length(name) BETWEEN 1 AND 40 AND name !~ '["\n]')
);
CREATE UNIQUE INDEX ux_board_label_name ON board_label(user_id, lower(name));

CREATE TABLE board_card (
  id             BIGSERIAL PRIMARY KEY,
  user_id        BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
  num            INT NOT NULL,                  -- #12, counted per user
  title          TEXT NOT NULL,
  body_md        TEXT,
  state          TEXT NOT NULL DEFAULT 'BACKLOG',
  priority       TEXT NOT NULL DEFAULT 'MEDIUM',
  weight         SMALLINT NOT NULL DEFAULT 1,
  iteration      DATE,                          -- the Monday of the planned week
  carried_over   SMALLINT NOT NULL DEFAULT 0,   -- weeks it was moved on unfinished
  milestone_id   BIGINT REFERENCES board_milestone(id) ON DELETE SET NULL,
  due_date       DATE,
  item_code      TEXT,                          -- the chapter, topic, question or mock it is about (C14, T57, Q482, M8)
  chapter_id     INT REFERENCES chapter(id) ON DELETE CASCADE,  -- set on the chapter's own card (moves by itself)
  test_id        INT REFERENCES test(id) ON DELETE SET NULL,     -- set on a "take this mock" card (moves by itself)
  auto_studied   BOOLEAN NOT NULL DEFAULT FALSE, -- the "studied -> Revising" move has happened once
  auto_done      BOOLEAN NOT NULL DEFAULT FALSE, -- the "-> Done" move has happened once
  done_at        TIMESTAMPTZ,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT board_card_state_chk CHECK (state IN ('BACKLOG', 'TODO', 'DOING', 'REVISING', 'DONE')),
  CONSTRAINT board_card_priority_chk CHECK (priority IN ('URGENT', 'HIGH', 'MEDIUM', 'LOW')),
  CONSTRAINT board_card_weight_chk CHECK (weight BETWEEN 1 AND 5),
  CONSTRAINT board_card_iteration_chk CHECK (iteration IS NULL OR extract(isodow FROM iteration) = 1),
  CONSTRAINT board_card_item_chk CHECK (item_code IS NULL OR item_code ~ '^[CTQM][0-9]{1,9}$'),
  CONSTRAINT board_card_title_chk CHECK (length(title) BETWEEN 1 AND 200)
);
CREATE UNIQUE INDEX ux_board_card_num ON board_card(user_id, num);
CREATE UNIQUE INDEX ux_board_card_chapter ON board_card(user_id, chapter_id) WHERE chapter_id IS NOT NULL;
CREATE INDEX idx_board_card_test ON board_card(user_id, test_id) WHERE test_id IS NOT NULL;
CREATE INDEX idx_board_card_iteration ON board_card(user_id, iteration);
CREATE TRIGGER trg_board_card_updated_at BEFORE UPDATE ON board_card FOR EACH ROW EXECUTE FUNCTION set_updated_at();

CREATE TABLE board_card_label (
  card_id  BIGINT NOT NULL REFERENCES board_card(id) ON DELETE CASCADE,
  label_id BIGINT NOT NULL REFERENCES board_label(id) ON DELETE CASCADE,
  PRIMARY KEY (card_id, label_id)
);
CREATE INDEX idx_board_card_label_label ON board_card_label(label_id);

-- from blocks to, or from is related to to (related links are stored once, smaller id first).
CREATE TABLE board_card_link (
  from_card BIGINT NOT NULL REFERENCES board_card(id) ON DELETE CASCADE,
  to_card   BIGINT NOT NULL REFERENCES board_card(id) ON DELETE CASCADE,
  kind      TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY (from_card, to_card, kind),
  CONSTRAINT board_card_link_kind_chk CHECK (kind IN ('BLOCKS', 'RELATED')),
  CONSTRAINT board_card_link_self_chk CHECK (from_card <> to_card),
  CONSTRAINT board_card_link_order_chk CHECK (kind <> 'RELATED' OR from_card < to_card)
);
CREATE INDEX idx_board_card_link_to ON board_card_link(to_card);

CREATE TABLE board_comment (
  id         BIGSERIAL PRIMARY KEY,
  card_id    BIGINT NOT NULL REFERENCES board_card(id) ON DELETE CASCADE,
  body_md    TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  edited_at  TIMESTAMPTZ,
  CONSTRAINT board_comment_body_chk CHECK (length(body_md) BETWEEN 1 AND 20000)
);
CREATE INDEX idx_board_comment_card ON board_comment(card_id, created_at);

-- History, like GitLab's system notes: what changed, from and to, and whether the site did it by itself.
CREATE TABLE board_event (
  id         BIGSERIAL PRIMARY KEY,
  card_id    BIGINT NOT NULL REFERENCES board_card(id) ON DELETE CASCADE,
  at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  kind       TEXT NOT NULL,                     -- CREATED, STATE, PRIORITY, WEIGHT, ITERATION, CARRIED, MILESTONE, LABEL_ADDED ...
  from_value TEXT,
  to_value   TEXT,
  auto       BOOLEAN NOT NULL DEFAULT FALSE,
  note       TEXT                               -- e.g. "Mixed mock 88%"
);
CREATE INDEX idx_board_event_card ON board_event(card_id, at);

-- "Mentioned in #12": every reference written in a card's text or comments. target is #12, C14, T57, Q482 or M8.
CREATE TABLE board_mention (
  user_id    BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
  target     TEXT NOT NULL,
  card_id    BIGINT NOT NULL REFERENCES board_card(id) ON DELETE CASCADE,
  comment_id BIGINT REFERENCES board_comment(id) ON DELETE CASCADE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT board_mention_target_chk CHECK (target ~ '^(#|[CTQM])[0-9]{1,9}$')
);
CREATE UNIQUE INDEX ux_board_mention ON board_mention(card_id, coalesce(comment_id, 0), target);
CREATE INDEX idx_board_mention_target ON board_mention(user_id, target);
