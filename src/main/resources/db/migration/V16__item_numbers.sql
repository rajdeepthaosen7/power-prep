-- V16: every chapter, topic, question and published test gets a short number that never changes
-- (shown as C14, T57, Q482, M8), like a GitLab issue number.
-- * Numbers are given once, by the database, and are never reused or changed: the content imports
--   update rows by their natural keys and never touch num.
-- * Today's rows are numbered in study order (subject, chapter, topic, then question id).
-- * New rows get the next number from an AFTER INSERT trigger. A trigger, not a column default,
--   because the imports use INSERT ... ON CONFLICT DO UPDATE: a default (or a BEFORE trigger)
--   would take a number for every row that only gets updated, leaving big gaps.
-- * Tests a user makes for himself (owner_user_id set) get no number.

CREATE SEQUENCE chapter_num_seq;
CREATE SEQUENCE topic_num_seq;
CREATE SEQUENCE question_num_seq;
CREATE SEQUENCE test_num_seq;

ALTER TABLE chapter  ADD COLUMN num INT;
ALTER TABLE topic    ADD COLUMN num INT;
ALTER TABLE question ADD COLUMN num INT;
ALTER TABLE test     ADD COLUMN num INT;

UPDATE chapter c SET num = o.n
FROM (SELECT c2.id, row_number() OVER (ORDER BY s.sort_order, s.id, c2.sort_order, c2.id) AS n
      FROM chapter c2 JOIN subject s ON s.id = c2.subject_id) o
WHERE o.id = c.id;

UPDATE topic t SET num = o.n
FROM (SELECT t2.id, row_number() OVER (ORDER BY s.sort_order, s.id, c.sort_order NULLS LAST, c.id NULLS LAST,
                                               t2.sort_order, t2.id) AS n
      FROM topic t2 JOIN subject s ON s.id = t2.subject_id LEFT JOIN chapter c ON c.id = t2.chapter_id) o
WHERE o.id = t.id;

UPDATE question q SET num = o.n
FROM (SELECT q2.id, row_number() OVER (ORDER BY s.sort_order NULLS LAST, s.id NULLS LAST, c.sort_order NULLS LAST,
                                               c.id NULLS LAST, t.sort_order NULLS LAST, t.id NULLS LAST, q2.id) AS n
      FROM question q2 LEFT JOIN subject s ON s.id = q2.subject_id
      LEFT JOIN topic t ON t.id = q2.topic_id LEFT JOIN chapter c ON c.id = t.chapter_id) o
WHERE o.id = q.id;

UPDATE test x SET num = o.n
FROM (SELECT id, row_number() OVER (ORDER BY id) AS n FROM test WHERE owner_user_id IS NULL) o
WHERE o.id = x.id;

SELECT setval('chapter_num_seq',  coalesce((SELECT max(num) FROM chapter), 0) + 1, false);
SELECT setval('topic_num_seq',    coalesce((SELECT max(num) FROM topic), 0) + 1, false);
SELECT setval('question_num_seq', coalesce((SELECT max(num) FROM question), 0) + 1, false);
SELECT setval('test_num_seq',     coalesce((SELECT max(num) FROM test), 0) + 1, false);

ALTER TABLE chapter  ADD CONSTRAINT ux_chapter_num  UNIQUE (num);
ALTER TABLE topic    ADD CONSTRAINT ux_topic_num    UNIQUE (num);
ALTER TABLE question ADD CONSTRAINT ux_question_num UNIQUE (num);
ALTER TABLE test     ADD CONSTRAINT ux_test_num     UNIQUE (num);

CREATE FUNCTION give_item_num() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF TG_TABLE_NAME = 'test' THEN
        IF NEW.owner_user_id IS NOT NULL THEN
            RETURN NULL;
        END IF;
    END IF;
    EXECUTE format('UPDATE %I SET num = nextval(%L) WHERE id = $1 AND num IS NULL', TG_TABLE_NAME, TG_ARGV[0])
        USING NEW.id;
    RETURN NULL;
END $$;

CREATE TRIGGER trg_chapter_num  AFTER INSERT ON chapter  FOR EACH ROW EXECUTE FUNCTION give_item_num('chapter_num_seq');
CREATE TRIGGER trg_topic_num    AFTER INSERT ON topic    FOR EACH ROW EXECUTE FUNCTION give_item_num('topic_num_seq');
CREATE TRIGGER trg_question_num AFTER INSERT ON question FOR EACH ROW EXECUTE FUNCTION give_item_num('question_num_seq');
CREATE TRIGGER trg_test_num     AFTER INSERT ON test     FOR EACH ROW EXECUTE FUNCTION give_item_num('test_num_seq');
