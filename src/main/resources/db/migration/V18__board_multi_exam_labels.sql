-- Study board, part 2:
-- 1. A card can count for more than one exam (board_card_milestone). The old board_card.milestone_id is copied
--    over and no longer used (it is kept for now so a server still running the old code keeps working while a
--    deploy rolls out; a later migration can drop it).
--    A chapter card from an electrical subject also counts for BHEL and GATE (GATE EE covers the same subjects).
-- 2. Labels get a description, and the colour may be any #rrggbb as well as a named colour.

CREATE TABLE board_card_milestone (
  card_id      BIGINT NOT NULL REFERENCES board_card(id) ON DELETE CASCADE,
  milestone_id BIGINT NOT NULL REFERENCES board_milestone(id) ON DELETE CASCADE,
  PRIMARY KEY (card_id, milestone_id)
);
CREATE INDEX idx_board_card_milestone_ms ON board_card_milestone(milestone_id);

INSERT INTO board_card_milestone(card_id, milestone_id)
SELECT id, milestone_id FROM board_card WHERE milestone_id IS NOT NULL;

WITH added AS (
  INSERT INTO board_card_milestone(card_id, milestone_id)
  SELECT b.id, m.id
  FROM board_card b JOIN chapter c ON c.id = b.chapter_id JOIN subject s ON s.id = c.subject_id
  JOIN board_milestone m ON m.user_id = b.user_id AND m.closed_at IS NULL AND upper(m.code) IN ('BHEL', 'GATE')
  WHERE s.slug NOT IN ('general-studies', 'engineering-maths')
  ON CONFLICT DO NOTHING
  RETURNING card_id, milestone_id)
INSERT INTO board_event(card_id, kind, from_value, to_value, auto, note)
SELECT a.card_id, 'MILESTONE', NULL, m.code, TRUE, 'Chapter cards now count for every exam that covers them'
FROM added a JOIN board_milestone m ON m.id = a.milestone_id;

ALTER TABLE board_label ADD COLUMN description TEXT;
ALTER TABLE board_label ADD CONSTRAINT board_label_description_chk CHECK (description IS NULL OR length(description) <= 300);
ALTER TABLE board_label ADD CONSTRAINT board_label_color_chk
  CHECK (color IN ('gray', 'red', 'orange', 'amber', 'green', 'teal', 'blue', 'purple', 'pink') OR color ~ '^#[0-9a-f]{6}$');

-- 3. Like GitLab's Labels page: a starred (prioritized) label has a place in the priority order (1 first), and a
--    label can be archived (kept on its cards, left out of the label picker).
ALTER TABLE board_label ADD COLUMN priority INT;
ALTER TABLE board_label ADD COLUMN archived_at TIMESTAMPTZ;

-- 4. Statuses you can name, colour, order and add, like GitLab's work item statuses. Each status belongs to one
--    of the five fixed categories (board_card.state keeps the category, so Done, weeks and exams work as before).
--    The site's own moves (studied → Revising, Mixed mock → Done) go to the category's default status.
CREATE TABLE board_status (
  id         BIGSERIAL PRIMARY KEY,
  user_id    BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
  name       TEXT NOT NULL,
  color      TEXT NOT NULL DEFAULT 'gray',
  category   TEXT NOT NULL,
  position   INT NOT NULL DEFAULT 0,
  is_default BOOLEAN NOT NULL DEFAULT FALSE,
  description TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT board_status_category_chk CHECK (category IN ('BACKLOG', 'TODO', 'DOING', 'REVISING', 'DONE')),
  CONSTRAINT board_status_name_chk CHECK (length(name) BETWEEN 1 AND 32 AND name !~ '\n'),
  CONSTRAINT board_status_color_chk
    CHECK (color IN ('gray', 'red', 'orange', 'amber', 'green', 'teal', 'blue', 'purple', 'pink') OR color ~ '^#[0-9a-f]{6}$'),
  CONSTRAINT board_status_description_chk CHECK (description IS NULL OR length(description) <= 300)
);
CREATE UNIQUE INDEX ux_board_status_name ON board_status(user_id, lower(name));
CREATE UNIQUE INDEX ux_board_status_default ON board_status(user_id, category) WHERE is_default;

INSERT INTO board_status(user_id, name, color, category, position, is_default)
SELECT u.user_id, s.name, s.color, s.category, 0, TRUE
FROM (SELECT DISTINCT user_id FROM board_card UNION SELECT user_id FROM board_label UNION SELECT user_id FROM board_milestone) u
CROSS JOIN (VALUES ('Backlog', 'gray', 'BACKLOG'), ('To do', 'blue', 'TODO'), ('Doing', 'amber', 'DOING'),
                   ('Revising', 'purple', 'REVISING'), ('Done', 'green', 'DONE')) AS s(name, color, category);

ALTER TABLE board_card ADD COLUMN status_id BIGINT REFERENCES board_status(id) ON DELETE SET NULL;
UPDATE board_card b SET status_id = s.id FROM board_status s
WHERE s.user_id = b.user_id AND s.category = b.state AND s.is_default;
CREATE INDEX idx_board_card_status ON board_card(status_id);
