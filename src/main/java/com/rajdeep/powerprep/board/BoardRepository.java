package com.rajdeep.powerprep.board;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.sql.Array;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.time.Instant;
import java.time.LocalDate;
import java.time.OffsetDateTime;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.List;
import java.util.Optional;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

/** SQL for the study board. Every query is limited to one user's rows. */
@Repository
public class BoardRepository {
    /** Advisory-lock key space for "one board change at a time per user" (keeps #numbers and syncs in order). */
    private static final long LOCK_BASE = 0x426F617264L << 24;
    private static final String STATE_ORDER = "ARRAY['BACKLOG','TODO','DOING','REVISING','DONE']";
    private static final String PRIORITY_ORDER = "ARRAY['URGENT','HIGH','MEDIUM','LOW']";
    /** The name of a category's default status (params :uid and :cat). */
    private static final String DEFAULT_NAME = "(SELECT name FROM board_status WHERE user_id = :uid AND category = :cat AND is_default)";

    private final JdbcClient jdbc;

    public BoardRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    /** Card row with its database id, for the service. */
    record CardRow(long id, int num, String title, String bodyMd, String state, String priority, int weight,
                   LocalDate iteration, LocalDate dueDate, String itemCode, Integer chapterId, Integer testId,
                   Long statusId) {}

    record StatusRow(long id, String name, String color, String category, int position, boolean isDefault,
                     String description) {}

    record MilestoneRow(long id, String code, String title, LocalDate dueDate, boolean closed) {}

    record LabelRow(long id, String name, String color, String description, Integer priority, boolean archived) {}

    record ChapterLine(long cardId, int chapterId) {}

    // ---- locking and first open ----

    void lock(long userId) {
        jdbc.sql("SELECT pg_advisory_xact_lock(:k)").param("k", LOCK_BASE + userId).query(Object.class).single();
    }

    void insertMilestone(long userId, String code, String title, LocalDate due) {
        jdbc.sql("INSERT INTO board_milestone(user_id, code, title, due_date) VALUES (:uid, :code, :title, :due) ON CONFLICT DO NOTHING")
            .param("uid", userId).param("code", code).param("title", title).param("due", due).update();
    }

    long insertLabel(long userId, String name, String color) {
        return jdbc.sql("""
                INSERT INTO board_label(user_id, name, color) VALUES (:uid, :name, :color)
                ON CONFLICT (user_id, lower(name)) DO UPDATE SET name = board_label.name RETURNING id""")
            .param("uid", userId).param("name", name).param("color", color).query(Long.class).single();
    }

    /** The five statuses every board starts with, one default per category. */
    void insertDefaultStatuses(long userId) {
        jdbc.sql("""
                INSERT INTO board_status(user_id, name, color, category, position, is_default)
                SELECT :uid, s.name, s.color, s.category, 0, TRUE
                FROM (VALUES ('Backlog', 'gray', 'BACKLOG'), ('To do', 'blue', 'TODO'), ('Doing', 'amber', 'DOING'),
                             ('Revising', 'purple', 'REVISING'), ('Done', 'green', 'DONE')) AS s(name, color, category)
                ON CONFLICT DO NOTHING""")
            .param("uid", userId).update();
        jdbc.sql("""
                UPDATE board_card b SET status_id = s.id FROM board_status s
                WHERE b.user_id = :uid AND b.status_id IS NULL AND s.user_id = :uid AND s.category = b.state AND s.is_default""")
            .param("uid", userId).update();
    }

    // ---- syncing: chapter cards and cards that move by themselves ----

    /** Which sync steps have work to do, checked in one round trip so an up-to-date board costs one query. */
    record Pending(boolean empty, boolean statuses, boolean chapters, boolean studied, boolean mixed, boolean mocks,
                   boolean carry) {}

    Pending pending(long userId, LocalDate week) {
        return jdbc.sql("""
                SELECT NOT EXISTS (SELECT 1 FROM board_card WHERE user_id = :uid)
                         AND NOT EXISTS (SELECT 1 FROM board_label WHERE user_id = :uid)
                         AND NOT EXISTS (SELECT 1 FROM board_milestone WHERE user_id = :uid) AS empty,
                       NOT EXISTS (SELECT 1 FROM board_status WHERE user_id = :uid) AS statuses,
                       EXISTS (SELECT 1 FROM chapter c
                               WHERE EXISTS (SELECT 1 FROM concept_section cs JOIN topic t ON t.id = cs.topic_id
                                             WHERE t.chapter_id = c.id AND cs.status = 'PUBLISHED')
                                 AND NOT EXISTS (SELECT 1 FROM board_card b WHERE b.user_id = :uid AND b.chapter_id = c.id)) AS chapters,
                       EXISTS (SELECT 1 FROM board_card b JOIN chapter_progress cp ON cp.user_id = b.user_id AND cp.chapter_id = b.chapter_id
                               WHERE b.user_id = :uid AND NOT b.auto_studied) AS studied,
                       EXISTS (SELECT 1 FROM board_card b JOIN test t ON t.chapter_id = b.chapter_id AND t.variant = 'MIX'
                               JOIN test_attempt ta ON ta.test_id = t.id AND ta.user_id = b.user_id AND ta.status = 'SUBMITTED'
                                    AND ta.mode <> 'PREPARE' AND ta.max_score > 0
                               WHERE b.user_id = :uid AND NOT b.auto_done AND ta.score / ta.max_score * 100 >= :pct) AS mixed,
                       EXISTS (SELECT 1 FROM board_card b JOIN test_attempt ta ON ta.test_id = b.test_id AND ta.user_id = b.user_id
                                    AND ta.status = 'SUBMITTED' AND ta.submitted_at >= b.created_at
                               WHERE b.user_id = :uid AND NOT b.auto_done AND b.chapter_id IS NULL) AS mocks,
                       EXISTS (SELECT 1 FROM board_card WHERE user_id = :uid AND state <> 'DONE' AND iteration < CAST(:week AS date)) AS carry""")
            .param("uid", userId).param("week", week).param("pct", BoardRules.MIXED_DONE_PCT)
            .query(Rows.of(Pending.class)).single();
    }

    /** Gives every chapter that has notes its own card (once). Returns how many were made. */
    int addChapterCards(long userId, LocalDate today, LocalDate nextDue) {
        List<ChapterLine> made = jdbc.sql("""
                WITH ch AS (
                  SELECT c.id, c.num, c.name, s.slug AS sslug, s.name AS sname, s.sort_order AS ssort, c.sort_order AS csort,
                         (SELECT count(DISTINCT q.id) FROM question q JOIN topic t ON t.id = q.topic_id
                            JOIN question_source qs ON qs.question_id = q.id JOIN source src ON src.id = qs.source_id
                           WHERE t.chapter_id = c.id AND src.kind = 'STATE' AND src.year = 2023 AND q.status = 'READY') AS apsc
                  FROM chapter c JOIN subject s ON s.id = c.subject_id
                  WHERE EXISTS (SELECT 1 FROM concept_section cs JOIN topic t ON t.id = cs.topic_id
                                WHERE t.chapter_id = c.id AND cs.status = 'PUBLISHED')
                    AND NOT EXISTS (SELECT 1 FROM board_card b WHERE b.user_id = :uid AND b.chapter_id = c.id)),
                base AS (SELECT coalesce(max(num), 0) AS n FROM board_card WHERE user_id = :uid)
                INSERT INTO board_card(user_id, num, title, state, priority, weight, item_code, chapter_id, status_id)
                SELECT :uid, base.n + row_number() OVER (ORDER BY ch.ssort, ch.sslug, ch.csort, ch.id),
                       left(CASE ch.sslug WHEN :gs THEN 'GS' WHEN :maths THEN 'Maths' ELSE ch.sname END || ': ' || ch.name, 200), 'BACKLOG',
                       CASE WHEN m.due_date = CAST(:nextDue AS date) AND m.due_date - CAST(:today AS date) BETWEEN 0 AND :high
                            THEN 'HIGH' ELSE 'MEDIUM' END,
                       CASE WHEN ch.apsc = 0 THEN 1 WHEN ch.apsc <= 2 THEN 2 WHEN ch.apsc <= 5 THEN 3 WHEN ch.apsc <= 9 THEN 4 ELSE 5 END,
                       CASE WHEN ch.num IS NOT NULL THEN 'C' || ch.num END, ch.id, (SELECT id FROM board_status WHERE user_id = :uid AND category = 'BACKLOG' AND is_default)
                FROM ch CROSS JOIN base
                LEFT JOIN board_milestone m ON m.user_id = :uid AND m.closed_at IS NULL
                     AND upper(m.code) = CASE WHEN ch.sslug = :maths THEN 'GATE' ELSE 'APGCL' END
                RETURNING id AS card_id, chapter_id""")
            .param("uid", userId).param("today", today).param("nextDue", nextDue)
            .param("high", BoardRules.HIGH_WITHIN_DAYS).param("maths", BoardRules.MATHS_SLUG).param("gs", BoardRules.GS_SLUG)
            .query(Rows.of(ChapterLine.class)).list();
        if (made.isEmpty()) return 0;
        Long[] ids = made.stream().map(ChapterLine::cardId).toArray(Long[]::new);
        // The exams each new card counts for (BoardRules.milestonesFor), where the user still has them open.
        jdbc.sql("""
                INSERT INTO board_card_milestone(card_id, milestone_id)
                SELECT b.id, m.id FROM board_card b JOIN chapter c ON c.id = b.chapter_id JOIN subject s ON s.id = c.subject_id
                JOIN board_milestone m ON m.user_id = :uid AND m.closed_at IS NULL
                     AND upper(m.code) = ANY(CASE s.slug WHEN :maths THEN ARRAY['GATE'] WHEN :gs THEN ARRAY['APGCL']
                                                         ELSE ARRAY['APGCL', 'BHEL', 'GATE'] END)
                WHERE b.id = ANY(:ids)
                ON CONFLICT DO NOTHING""")
            .param("uid", userId).param("ids", ids).param("gs", BoardRules.GS_SLUG).param("maths", BoardRules.MATHS_SLUG).update();
        // A label for each Paper I subject (GS and Maths have their own paper labels), then the subject and paper
        // labels on each new card (if the user still has them).
        jdbc.sql("""
                INSERT INTO board_label(user_id, name, color)
                SELECT DISTINCT :uid, left(s.name, 40), 'gray' FROM board_card b JOIN chapter c ON c.id = b.chapter_id
                JOIN subject s ON s.id = c.subject_id WHERE b.id = ANY(:ids) AND s.slug NOT IN (:gs, :maths)
                ON CONFLICT DO NOTHING""")
            .param("uid", userId).param("ids", ids).param("gs", BoardRules.GS_SLUG).param("maths", BoardRules.MATHS_SLUG).update();
        jdbc.sql("""
                INSERT INTO board_card_label(card_id, label_id)
                SELECT b.id, l.id FROM board_card b JOIN chapter c ON c.id = b.chapter_id JOIN subject s ON s.id = c.subject_id
                JOIN board_label l ON l.user_id = :uid AND lower(l.name) IN (
                       CASE WHEN s.slug NOT IN (:gs, :maths) THEN lower(left(s.name, 40)) END,
                       lower(CASE s.slug WHEN :gs THEN :p2 WHEN :maths THEN :mathsLabel ELSE :p1 END))
                WHERE b.id = ANY(:ids)
                ON CONFLICT DO NOTHING""")
            .param("uid", userId).param("ids", ids).param("gs", BoardRules.GS_SLUG).param("maths", BoardRules.MATHS_SLUG)
            .param("p1", BoardRules.PAPER_1).param("p2", BoardRules.PAPER_2).param("mathsLabel", BoardRules.MATHS).update();
        jdbc.sql("INSERT INTO board_event(card_id, kind, to_value, auto) SELECT unnest(:ids), 'CREATED', " + DEFAULT_NAME + ", TRUE")
            .param("ids", ids).param("uid", userId).param("cat", "BACKLOG").update();
        return made.size();
    }

    /** A chapter marked studied moves its card from Backlog, To do or Doing to Revising (once). */
    int moveStudiedChapters(long userId) {
        return jdbc.sql("""
                WITH hit AS (
                  SELECT b.id, b.state, b.status_id, greatest(coalesce(cp.studied_at, now()), b.created_at) AS at
                  FROM board_card b JOIN chapter_progress cp ON cp.user_id = b.user_id AND cp.chapter_id = b.chapter_id
                  WHERE b.user_id = :uid AND NOT b.auto_studied
                  FOR UPDATE OF b),
                upd AS (
                  UPDATE board_card b SET auto_studied = TRUE,
                         state = CASE WHEN hit.state IN ('BACKLOG', 'TODO', 'DOING') THEN 'REVISING' ELSE b.state END,
                         status_id = CASE WHEN hit.state IN ('BACKLOG', 'TODO', 'DOING') THEN (SELECT id FROM board_status WHERE user_id = :uid AND category = 'REVISING' AND is_default) ELSE b.status_id END
                  FROM hit WHERE b.id = hit.id RETURNING b.id)
                INSERT INTO board_event(card_id, at, kind, from_value, to_value, auto, note)
                SELECT hit.id, hit.at, 'STATUS', (SELECT name FROM board_status WHERE id = hit.status_id),
                       (SELECT name FROM board_status WHERE user_id = :uid AND category = 'REVISING' AND is_default), TRUE, 'Marked studied'
                FROM hit JOIN upd ON upd.id = hit.id WHERE hit.state IN ('BACKLOG', 'TODO', 'DOING')""")
            .param("uid", userId).update();
    }

    /** A chapter whose Mixed mock reached the target (in a test or revision, not prepare mode) moves to Done (once). */
    int moveMixedPassed(long userId) {
        return jdbc.sql("""
                WITH hit AS (
                  SELECT DISTINCT ON (b.id) b.id, b.state, b.status_id, greatest(ta.submitted_at, b.created_at) AS at,
                         round(ta.score / ta.max_score * 100) AS pct
                  FROM board_card b JOIN test t ON t.chapter_id = b.chapter_id AND t.variant = 'MIX'
                  JOIN test_attempt ta ON ta.test_id = t.id AND ta.user_id = b.user_id AND ta.status = 'SUBMITTED'
                       AND ta.mode <> 'PREPARE' AND ta.max_score > 0
                  WHERE b.user_id = :uid AND NOT b.auto_done AND ta.score / ta.max_score * 100 >= :pct
                  ORDER BY b.id, ta.submitted_at),
                upd AS (
                  UPDATE board_card b SET auto_done = TRUE, state = 'DONE', done_at = coalesce(b.done_at, hit.at),
                         status_id = CASE WHEN hit.state <> 'DONE' THEN (SELECT id FROM board_status WHERE user_id = :uid AND category = 'DONE' AND is_default) ELSE b.status_id END
                  FROM hit WHERE b.id = hit.id RETURNING b.id)
                INSERT INTO board_event(card_id, at, kind, from_value, to_value, auto, note)
                SELECT hit.id, hit.at, 'STATUS', (SELECT name FROM board_status WHERE id = hit.status_id),
                       (SELECT name FROM board_status WHERE user_id = :uid AND category = 'DONE' AND is_default), TRUE, 'Mixed mock ' || hit.pct || '%'
                FROM hit JOIN upd ON upd.id = hit.id WHERE hit.state <> 'DONE'""")
            .param("uid", userId).param("pct", BoardRules.MIXED_DONE_PCT).update();
    }

    /** A "take this mock" card moves to Done the first time that mock is finished after the card was made (once). */
    int moveFinishedMocks(long userId) {
        return jdbc.sql("""
                WITH hit AS (
                  SELECT DISTINCT ON (b.id) b.id, b.state, b.status_id, ta.submitted_at AS at, trim_scale(ta.score) AS score,
                         trim_scale(ta.max_score) AS max_score
                  FROM board_card b JOIN test_attempt ta ON ta.test_id = b.test_id AND ta.user_id = b.user_id
                       AND ta.status = 'SUBMITTED' AND ta.submitted_at >= b.created_at
                  WHERE b.user_id = :uid AND NOT b.auto_done AND b.chapter_id IS NULL
                  ORDER BY b.id, ta.submitted_at),
                upd AS (
                  UPDATE board_card b SET auto_done = TRUE, state = 'DONE', done_at = coalesce(b.done_at, hit.at),
                         status_id = CASE WHEN hit.state <> 'DONE' THEN (SELECT id FROM board_status WHERE user_id = :uid AND category = 'DONE' AND is_default) ELSE b.status_id END
                  FROM hit WHERE b.id = hit.id RETURNING b.id)
                INSERT INTO board_event(card_id, at, kind, from_value, to_value, auto, note)
                SELECT hit.id, hit.at, 'STATUS', (SELECT name FROM board_status WHERE id = hit.status_id),
                       (SELECT name FROM board_status WHERE user_id = :uid AND category = 'DONE' AND is_default), TRUE,
                       'Mock finished' || CASE WHEN hit.score IS NOT NULL THEN ', score ' || hit.score || ' of ' || hit.max_score ELSE '' END
                FROM hit JOIN upd ON upd.id = hit.id WHERE hit.state <> 'DONE'""")
            .param("uid", userId).update();
    }

    /** Unfinished cards of an earlier week move to this week, with a "carried over" mark. */
    int carryOver(long userId, LocalDate week) {
        return jdbc.sql("""
                WITH old AS (
                  SELECT id, iteration FROM board_card
                  WHERE user_id = :uid AND state <> 'DONE' AND iteration < CAST(:week AS date) FOR UPDATE),
                upd AS (
                  UPDATE board_card b SET iteration = CAST(:week AS date), carried_over = least(b.carried_over + 1, 999)
                  FROM old WHERE b.id = old.id RETURNING b.id)
                INSERT INTO board_event(card_id, kind, from_value, to_value, auto)
                SELECT old.id, 'CARRIED', old.iteration::text, CAST(:week AS date)::text, TRUE FROM old JOIN upd ON upd.id = old.id""")
            .param("uid", userId).param("week", week).update();
    }

    // ---- reading ----

    List<BoardView.Card> cards(long userId) {
        return jdbc.sql(CARD_SELECT + " WHERE b.user_id = :uid ORDER BY array_position(" + STATE_ORDER + ", b.state), "
                + "array_position(" + PRIORITY_ORDER + ", b.priority), b.weight DESC, b.num")
            .param("uid", userId).query(CARD).list();
    }

    Optional<BoardView.Card> card(long userId, int num) {
        return jdbc.sql(CARD_SELECT + " WHERE b.user_id = :uid AND b.num = :num").param("uid", userId).param("num", num)
            .query(CARD).optional();
    }

    private static final String CARD_SELECT = """
            SELECT b.num, b.title, b.state, b.status_id AS status, b.priority, b.weight, b.iteration, b.carried_over,
                   (SELECT array_agg(m.code ORDER BY m.due_date, m.id) FROM board_card_milestone cm
                      JOIN board_milestone m ON m.id = cm.milestone_id WHERE cm.card_id = b.id) AS milestones,
                   b.due_date, b.item_code,
                   CASE WHEN b.chapter_id IS NOT NULL THEN 'CHAPTER' WHEN b.test_id IS NOT NULL THEN 'MOCK' END AS kind,
                   (SELECT array_agg(cl.label_id ORDER BY cl.label_id) FROM board_card_label cl WHERE cl.card_id = b.id) AS label_ids,
                   (SELECT array_agg(f.num ORDER BY f.num) FROM board_card_link l JOIN board_card f ON f.id = l.from_card
                     WHERE l.to_card = b.id AND l.kind = 'BLOCKS' AND f.state <> 'DONE') AS blocked_by,
                   (SELECT count(*) FROM board_comment c WHERE c.card_id = b.id) AS comments, b.done_at, b.updated_at,
                   CASE WHEN b.body_md ~ '\\[[ xX]\\]' THEN b.body_md END AS task_text
            FROM board_card b""";

    private static final RowMapper<BoardView.Card> CARD = (rs, i) -> card(rs, TaskList.count(rs.getString("task_text")));

    private static BoardView.Card card(ResultSet rs, TaskList.Count tasks) throws SQLException {
        return new BoardView.Card(
            rs.getInt("num"), rs.getString("title"), rs.getString("state"), (Long) rs.getObject("status", Long.class),
            rs.getString("priority"), rs.getInt("weight"),
            rs.getObject("iteration", LocalDate.class), rs.getInt("carried_over"), first(strings(rs.getArray("milestones"))),
            strings(rs.getArray("milestones")), rs.getObject("due_date", LocalDate.class), rs.getString("item_code"), rs.getString("kind"),
            longs(rs.getArray("label_ids")), ints(rs.getArray("blocked_by")), rs.getInt("comments"),
            tasks.total(), tasks.done(), instant(rs, "done_at"), instant(rs, "updated_at"));
    }

    Optional<CardRow> cardRow(long userId, int num) {
        return jdbc.sql("""
                SELECT id, num, title, body_md, state, priority, weight, iteration, due_date, item_code,
                       chapter_id, test_id, status_id
                FROM board_card WHERE user_id = :uid AND num = :num""")
            .param("uid", userId).param("num", num).query(Rows.of(CardRow.class)).optional();
    }

    /** Starred labels first in their priority order, then the rest by name. */
    List<BoardView.Label> labels(long userId) {
        return jdbc.sql("""
                SELECT l.id, l.name, l.color, l.description, l.priority, l.archived_at IS NOT NULL AS archived,
                       count(b.id) FILTER (WHERE b.state <> 'DONE') AS open_cards, count(b.id) AS cards
                FROM board_label l LEFT JOIN board_card_label cl ON cl.label_id = l.id
                LEFT JOIN board_card b ON b.id = cl.card_id
                WHERE l.user_id = :uid GROUP BY l.id ORDER BY l.priority NULLS LAST, lower(l.name)""")
            .param("uid", userId).query((rs, i) -> new BoardView.Label(rs.getLong("id"), rs.getString("name"),
                rs.getString("color"), rs.getString("description"), (Integer) rs.getObject("priority", Integer.class),
                rs.getBoolean("archived"), BoardRules.scopeOf(rs.getString("name")), rs.getInt("open_cards"),
                rs.getInt("cards"))).list();
    }

    List<LabelRow> labelRows(long userId) {
        return jdbc.sql("""
                SELECT id, name, color, description, priority, archived_at IS NOT NULL AS archived
                FROM board_label WHERE user_id = :uid ORDER BY priority NULLS LAST, lower(name)""")
            .param("uid", userId).query(Rows.of(LabelRow.class)).list();
    }

    List<BoardView.Milestone> milestones(long userId, LocalDate today) {
        return jdbc.sql(MILESTONE_SELECT + " WHERE m.user_id = :uid GROUP BY m.id ORDER BY m.due_date, m.id")
            .param("uid", userId).param("today", today).query(Rows.of(BoardView.Milestone.class)).list();
    }

    Optional<BoardView.Milestone> milestone(long userId, String code, LocalDate today) {
        return jdbc.sql(MILESTONE_SELECT + " WHERE m.user_id = :uid AND upper(m.code) = upper(:code) GROUP BY m.id")
            .param("uid", userId).param("code", code).param("today", today).query(Rows.of(BoardView.Milestone.class)).optional();
    }

    private static final String MILESTONE_SELECT = """
            SELECT m.id, m.code, m.title, m.due_date, (m.due_date - CAST(:today AS date)) AS days_left,
                   m.closed_at IS NOT NULL AS closed, count(b.id) AS cards,
                   count(b.id) FILTER (WHERE b.state = 'DONE') AS done_cards, coalesce(sum(b.weight), 0) AS weight,
                   coalesce(sum(b.weight) FILTER (WHERE b.state = 'DONE'), 0) AS done_weight
            FROM board_milestone m LEFT JOIN board_card_milestone cm ON cm.milestone_id = m.id
            LEFT JOIN board_card b ON b.id = cm.card_id""";

    List<MilestoneRow> milestoneRows(long userId) {
        return jdbc.sql("SELECT id, code, title, due_date, closed_at IS NOT NULL AS closed FROM board_milestone WHERE user_id = :uid ORDER BY due_date")
            .param("uid", userId).query(Rows.of(MilestoneRow.class)).list();
    }

    List<BoardView.LinkedCard> linked(long cardId, String sql) {
        return jdbc.sql(sql).param("id", cardId).query(Rows.of(BoardView.LinkedCard.class)).list();
    }

    List<BoardView.LinkedCard> blocks(long cardId) {
        return linked(cardId, "SELECT t.num, t.title, t.state FROM board_card_link l JOIN board_card t ON t.id = l.to_card WHERE l.from_card = :id AND l.kind = 'BLOCKS' ORDER BY t.num");
    }

    List<BoardView.LinkedCard> blockedBy(long cardId) {
        return linked(cardId, "SELECT f.num, f.title, f.state FROM board_card_link l JOIN board_card f ON f.id = l.from_card WHERE l.to_card = :id AND l.kind = 'BLOCKS' ORDER BY f.num");
    }

    List<BoardView.LinkedCard> related(long cardId) {
        return linked(cardId, """
                SELECT o.num, o.title, o.state FROM board_card_link l
                JOIN board_card o ON o.id = CASE WHEN l.from_card = :id THEN l.to_card ELSE l.from_card END
                WHERE (l.from_card = :id OR l.to_card = :id) AND l.kind = 'RELATED' ORDER BY o.num""");
    }

    List<BoardView.Comment> comments(long cardId) {
        return jdbc.sql("SELECT id, body_md AS body, created_at, edited_at FROM board_comment WHERE card_id = :id ORDER BY created_at, id")
            .param("id", cardId).query(Rows.of(BoardView.Comment.class)).list();
    }

    List<BoardView.Event> history(long cardId) {
        return jdbc.sql("""
                SELECT at, kind, from_value AS "from", to_value AS "to", auto, note
                FROM board_event WHERE card_id = :id ORDER BY at, id""")
            .param("id", cardId).query(Rows.of(BoardView.Event.class)).list();
    }

    /** See {@link BoardView.ItemCard}: cards about an item, its chapter's card or its topics' cards, then mentions. */
    List<BoardView.ItemCard> cardsFor(long userId, com.rajdeep.powerprep.ref.RefCode code) {
        return jdbc.sql("""
                WITH near AS (
                    -- a topic's chapter card
                    SELECT 'C' || c.num AS item, 'CHAPTER' AS why FROM topic t JOIN chapter c ON c.id = t.chapter_id
                    WHERE :letter = 'T' AND t.num = :num AND c.num IS NOT NULL
                    UNION ALL
                    -- a chapter's topic cards
                    SELECT 'T' || t.num, 'TOPIC' FROM topic t JOIN chapter c ON c.id = t.chapter_id
                    WHERE :letter = 'C' AND c.num = :num AND t.num IS NOT NULL),
                found AS (
                    SELECT b.id, 'ABOUT' AS why, 1 AS rank FROM board_card b WHERE b.user_id = :uid AND b.item_code = :code
                    UNION ALL
                    SELECT b.id, n.why, 2 FROM board_card b JOIN near n ON n.item = b.item_code WHERE b.user_id = :uid
                    UNION ALL
                    SELECT bm.card_id, 'MENTION', 3 FROM board_mention bm WHERE bm.user_id = :uid AND bm.target = :code),
                best AS (SELECT DISTINCT ON (id) id, why, rank FROM found ORDER BY id, rank)
                SELECT b.num, b.title, b.state, s.name AS status, s.color AS status_color, b.item_code, best.why
                FROM best JOIN board_card b ON b.id = best.id LEFT JOIN board_status s ON s.id = b.status_id
                ORDER BY best.rank, b.num LIMIT 20""")
            .param("uid", userId).param("code", code.code()).param("letter", code.code().substring(0, 1))
            .param("num", code.num())
            .query(Rows.of(BoardView.ItemCard.class)).list();
    }

    /** Cards (other than {@code exceptCardId}) whose text or comments mention {@code target} (#12 or Q482). */
    List<BoardView.Mention> mentionsOf(long userId, String target, Long exceptCardId) {
        return jdbc.sql("""
                SELECT b.num, b.title, b.state, bm.comment_id, bm.created_at AS at
                FROM board_mention bm JOIN board_card b ON b.id = bm.card_id
                WHERE bm.user_id = :uid AND bm.target = :target AND b.id <> coalesce(CAST(:except AS bigint), 0)
                ORDER BY bm.created_at, b.num""")
            .param("uid", userId).param("target", target).param("except", exceptCardId)
            .query(Rows.of(BoardView.Mention.class)).list();
    }

    List<BoardView.LinkedCard> cardsByNum(long userId, Collection<Integer> nums) {
        if (nums.isEmpty()) return List.of();
        return jdbc.sql("SELECT num, title, state FROM board_card WHERE user_id = :uid AND num = ANY(:nums)")
            .param("uid", userId).param("nums", nums.toArray(Integer[]::new)).query(Rows.of(BoardView.LinkedCard.class)).list();
    }

    /** The id of a published shared mock by its number (M8), or empty. */
    Optional<Integer> testIdByNum(int num) {
        return jdbc.sql("SELECT id FROM test WHERE num = :num AND owner_user_id IS NULL AND status = 'PUBLISHED'")
            .param("num", num).query(Integer.class).optional();
    }

    /** Weeks: planned = cards planned for the week now plus cards carried out of it; done = cards finished that week. */
    List<BoardView.Week> weeks(long userId, LocalDate from, LocalDate to, LocalDate current) {
        return jdbc.sql("""
                WITH w AS (SELECT generate_series(CAST(:from AS date), CAST(:to AS date), interval '7 days')::date AS week),
                carried AS (
                  SELECT CAST(e.from_value AS date) AS week, e.card_id FROM board_event e JOIN board_card b ON b.id = e.card_id
                  WHERE b.user_id = :uid AND e.kind = 'CARRIED')
                SELECT w.week,
                       (SELECT count(*) FROM board_card b WHERE b.user_id = :uid AND b.iteration = w.week)
                         + (SELECT count(*) FROM carried c WHERE c.week = w.week) AS planned_cards,
                       coalesce((SELECT sum(b.weight) FROM board_card b WHERE b.user_id = :uid AND b.iteration = w.week), 0)
                         + coalesce((SELECT sum(b.weight) FROM carried c JOIN board_card b ON b.id = c.card_id WHERE c.week = w.week), 0) AS planned_weight,
                       (SELECT count(*) FROM board_card b WHERE b.user_id = :uid AND b.state = 'DONE'
                          AND (b.done_at AT TIME ZONE 'Asia/Kolkata')::date BETWEEN w.week AND w.week + 6) AS done_cards,
                       coalesce((SELECT sum(b.weight) FROM board_card b WHERE b.user_id = :uid AND b.state = 'DONE'
                          AND (b.done_at AT TIME ZONE 'Asia/Kolkata')::date BETWEEN w.week AND w.week + 6), 0) AS done_weight,
                       (SELECT count(*) FROM carried c WHERE c.week = w.week) AS carried_out,
                       w.week = CAST(:current AS date) AS current
                FROM w ORDER BY w.week""")
            .param("uid", userId).param("from", from).param("to", to).param("current", current)
            .query(Rows.of(BoardView.Week.class)).list();
    }

    /** The earliest week the board knows of (first card or first planned week), or null for an empty board. */
    LocalDate firstDay(long userId) {
        return jdbc.sql("""
                SELECT least(min((created_at AT TIME ZONE 'Asia/Kolkata')::date), min(iteration))
                FROM board_card WHERE user_id = :uid""")
            .param("uid", userId).query(LocalDate.class).optional().orElse(null);
    }

    /** The day (India time) the milestone's first card was made, or null when it has none. */
    LocalDate firstCardDay(long milestoneId) {
        return jdbc.sql("""
                SELECT min((b.created_at AT TIME ZONE 'Asia/Kolkata')::date)
                FROM board_card b JOIN board_card_milestone cm ON cm.card_id = b.id WHERE cm.milestone_id = :mid""")
            .param("mid", milestoneId).query(LocalDate.class).optional().orElse(null);
    }

    /** Weight done on the whole board between two days (India time), for the weekly pace. */
    int doneWeightBetween(long userId, LocalDate from, LocalDate toExclusive) {
        return jdbc.sql("""
                SELECT coalesce(sum(weight), 0) FROM board_card WHERE user_id = :uid AND state = 'DONE'
                  AND (done_at AT TIME ZONE 'Asia/Kolkata')::date >= CAST(:from AS date)
                  AND (done_at AT TIME ZONE 'Asia/Kolkata')::date < CAST(:to AS date)""")
            .param("uid", userId).param("from", from).param("to", toExclusive).query(Integer.class).single();
    }

    /** Weight of a milestone's cards still open at the end of each given day. */
    List<Integer> leftOn(long milestoneId, List<LocalDate> days) {
        if (days.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT (SELECT coalesce(sum(b.weight), 0) FROM board_card b JOIN board_card_milestone cm ON cm.card_id = b.id
                        WHERE cm.milestone_id = :mid AND (b.created_at AT TIME ZONE 'Asia/Kolkata')::date <= d.day
                          AND NOT (b.state = 'DONE' AND (b.done_at AT TIME ZONE 'Asia/Kolkata')::date <= d.day))::int
                FROM unnest(CAST(:days AS date[])) WITH ORDINALITY AS d(day, i) ORDER BY d.i""")
            .param("mid", milestoneId).param("days", days.stream().map(LocalDate::toString).toArray(String[]::new)).query(Integer.class).list();
    }

    // ---- writing ----

    int nextNum(long userId) {
        return jdbc.sql("SELECT coalesce(max(num), 0) + 1 FROM board_card WHERE user_id = :uid").param("uid", userId)
            .query(Integer.class).single();
    }

    long insertCard(long userId, int num, String title, String body, String state, String priority, int weight,
                    LocalDate iteration, LocalDate due, String itemCode, Integer testId, Long statusId) {
        return jdbc.sql("""
                INSERT INTO board_card(user_id, num, title, body_md, state, priority, weight, iteration,
                                       due_date, item_code, test_id, status_id, done_at)
                VALUES (:uid, :num, :title, :body, :state, :priority, :weight, :iteration, :due, :item, :test, :status,
                        CASE WHEN :state = 'DONE' THEN now() END)
                RETURNING id""")
            .param("uid", userId).param("num", num).param("title", title).param("body", body).param("state", state)
            .param("priority", priority).param("weight", weight).param("iteration", iteration)
            .param("due", due).param("item", itemCode).param("test", testId).param("status", statusId)
            .query(Long.class).single();
    }

    void updateCard(CardRow c) {
        jdbc.sql("""
                UPDATE board_card SET title = :title, body_md = :body, state = :state, priority = :priority,
                       weight = :weight, iteration = :iteration, due_date = :due, item_code = :item,
                       test_id = :test, status_id = :status,
                       done_at = CASE WHEN :state <> 'DONE' THEN NULL WHEN state = 'DONE' THEN done_at ELSE now() END,
                       carried_over = CASE WHEN iteration IS DISTINCT FROM CAST(:iteration AS date) THEN 0 ELSE carried_over END
                WHERE id = :id""")
            .param("id", c.id()).param("title", c.title()).param("body", c.bodyMd()).param("state", c.state())
            .param("priority", c.priority()).param("weight", c.weight()).param("iteration", c.iteration())
            .param("due", c.dueDate()).param("item", c.itemCode()).param("test", c.testId()).param("status", c.statusId())
            .update();
    }

    void deleteCard(long cardId) {
        jdbc.sql("DELETE FROM board_card WHERE id = :id").param("id", cardId).update();
    }

    List<Long> labelIdsOf(long cardId) {
        return jdbc.sql("SELECT label_id FROM board_card_label WHERE card_id = :id ORDER BY label_id").param("id", cardId)
            .query(Long.class).list();
    }

    void setLabel(long cardId, long labelId, boolean on) {
        jdbc.sql(on ? "INSERT INTO board_card_label(card_id, label_id) VALUES (:c, :l) ON CONFLICT DO NOTHING"
                    : "DELETE FROM board_card_label WHERE card_id = :c AND label_id = :l")
            .param("c", cardId).param("l", labelId).update();
    }

    List<Long> milestoneIdsOf(long cardId) {
        return jdbc.sql("""
                SELECT cm.milestone_id FROM board_card_milestone cm JOIN board_milestone m ON m.id = cm.milestone_id
                WHERE cm.card_id = :id ORDER BY m.due_date, m.id""")
            .param("id", cardId).query(Long.class).list();
    }

    void setMilestone(long cardId, long milestoneId, boolean on) {
        jdbc.sql(on ? "INSERT INTO board_card_milestone(card_id, milestone_id) VALUES (:c, :m) ON CONFLICT DO NOTHING"
                    : "DELETE FROM board_card_milestone WHERE card_id = :c AND milestone_id = :m")
            .param("c", cardId).param("m", milestoneId).update();
    }

    void event(long cardId, String kind, String from, String to, boolean auto, String note) {
        jdbc.sql("INSERT INTO board_event(card_id, kind, from_value, to_value, auto, note) VALUES (:c, :k, :f, :t, :a, :n)")
            .param("c", cardId).param("k", kind).param("f", from).param("t", to).param("a", auto).param("n", note).update();
    }

    long insertComment(long cardId, String body) {
        return jdbc.sql("INSERT INTO board_comment(card_id, body_md) VALUES (:c, :b) RETURNING id").param("c", cardId)
            .param("b", body).query(Long.class).single();
    }

    /** The card id of a comment on one of the user's cards, or empty. */
    Optional<Long> commentCard(long userId, long commentId) {
        return jdbc.sql("SELECT c.card_id FROM board_comment c JOIN board_card b ON b.id = c.card_id WHERE c.id = :id AND b.user_id = :uid")
            .param("id", commentId).param("uid", userId).query(Long.class).optional();
    }

    /** Only the text, for a ticked check box. */
    void setBody(long cardId, String body) {
        jdbc.sql("UPDATE board_card SET body_md = :b WHERE id = :id").param("id", cardId).param("b", body).update();
    }

    String commentText(long commentId) {
        return jdbc.sql("SELECT body_md FROM board_comment WHERE id = :id").param("id", commentId).query(String.class).single();
    }

    /** A ticked check box in a comment; it does not count as editing the comment. */
    void setCommentText(long commentId, String body) {
        jdbc.sql("UPDATE board_comment SET body_md = :b WHERE id = :id").param("id", commentId).param("b", body).update();
    }

    void updateComment(long commentId, String body) {
        jdbc.sql("UPDATE board_comment SET body_md = :b, edited_at = now() WHERE id = :id").param("id", commentId)
            .param("b", body).update();
    }

    void deleteComment(long commentId) {
        jdbc.sql("DELETE FROM board_comment WHERE id = :id").param("id", commentId).update();
    }

    /** Replaces the mentions written in one place (the card's text when commentId is null, else one comment). */
    List<String> replaceMentions(long userId, long cardId, Long commentId, List<String> targets) {
        List<String> before = jdbc.sql("SELECT target FROM board_mention WHERE card_id = :c AND coalesce(comment_id, 0) = coalesce(CAST(:m AS bigint), 0)")
            .param("c", cardId).param("m", commentId).query(String.class).list();
        jdbc.sql("DELETE FROM board_mention WHERE card_id = :c AND coalesce(comment_id, 0) = coalesce(CAST(:m AS bigint), 0)")
            .param("c", cardId).param("m", commentId).update();
        if (!targets.isEmpty()) {
            jdbc.sql("""
                    INSERT INTO board_mention(user_id, target, card_id, comment_id)
                    SELECT :uid, t, :c, :m FROM unnest(:targets) AS t ON CONFLICT DO NOTHING""")
                .param("uid", userId).param("c", cardId).param("m", commentId)
                .param("targets", targets.toArray(String[]::new)).update();
        }
        List<String> added = new ArrayList<>(targets);
        added.removeAll(before);
        return added;
    }

    /** The database id of one of the user's cards by number, or empty. */
    Optional<Long> cardId(long userId, int num) {
        return jdbc.sql("SELECT id FROM board_card WHERE user_id = :uid AND num = :num").param("uid", userId)
            .param("num", num).query(Long.class).optional();
    }

    Optional<Integer> numOf(long userId, long cardId) {
        return jdbc.sql("SELECT num FROM board_card WHERE user_id = :uid AND id = :id").param("uid", userId)
            .param("id", cardId).query(Integer.class).optional();
    }

    boolean link(long from, long to, String kind) {
        return jdbc.sql("INSERT INTO board_card_link(from_card, to_card, kind) VALUES (:f, :t, :k) ON CONFLICT DO NOTHING")
            .param("f", from).param("t", to).param("k", kind).update() > 0;
    }

    boolean unlink(long from, long to, String kind) {
        return jdbc.sql("DELETE FROM board_card_link WHERE from_card = :f AND to_card = :t AND kind = :k")
            .param("f", from).param("t", to).param("k", kind).update() > 0;
    }

    Optional<LabelRow> labelRow(long userId, long id) {
        return jdbc.sql("""
                SELECT id, name, color, description, priority, archived_at IS NOT NULL AS archived
                FROM board_label WHERE user_id = :uid AND id = :id""").param("uid", userId)
            .param("id", id).query(Rows.of(LabelRow.class)).optional();
    }

    boolean labelNameTaken(long userId, String name, long exceptId) {
        return jdbc.sql("SELECT EXISTS (SELECT 1 FROM board_label WHERE user_id = :uid AND lower(name) = lower(:n) AND id <> :id)")
            .param("uid", userId).param("n", name).param("id", exceptId).query(Boolean.class).single();
    }

    void updateLabel(long id, String name, String color, String description, boolean archived) {
        jdbc.sql("""
                UPDATE board_label SET name = :n, color = :c, description = :d,
                       archived_at = CASE WHEN :a THEN coalesce(archived_at, now()) END WHERE id = :id""")
            .param("id", id).param("n", name).param("c", color).param("d", description).param("a", archived).update();
    }

    /** Sets the priority order of the starred labels: the given ids get 1, 2, 3 ...; every other label none. */
    void setLabelPriorities(long userId, List<Long> starredInOrder) {
        jdbc.sql("""
                UPDATE board_label l SET priority = o.i
                FROM (SELECT l2.id, s.i FROM board_label l2
                      LEFT JOIN unnest(CAST(:ids AS bigint[])) WITH ORDINALITY AS s(id, i) ON s.id = l2.id
                      WHERE l2.user_id = :uid) o
                WHERE l.id = o.id AND l.priority IS DISTINCT FROM o.i""")
            .param("uid", userId).param("ids", starredInOrder.toArray(Long[]::new)).update();
    }

    void deleteLabel(long id) {
        jdbc.sql("DELETE FROM board_label WHERE id = :id").param("id", id).update();
    }

    long insertMilestoneReturning(long userId, String code, String title, LocalDate due) {
        return jdbc.sql("INSERT INTO board_milestone(user_id, code, title, due_date) VALUES (:uid, :code, :title, :due) RETURNING id")
            .param("uid", userId).param("code", code).param("title", title).param("due", due).query(Long.class).single();
    }

    void updateMilestone(long id, String code, String title, LocalDate due, boolean closed) {
        jdbc.sql("""
                UPDATE board_milestone SET code = :code, title = :title, due_date = :due,
                       closed_at = CASE WHEN :closed THEN coalesce(closed_at, now()) END WHERE id = :id""")
            .param("id", id).param("code", code).param("title", title).param("due", due).param("closed", closed).update();
    }

    // ---- statuses ----

    /** In category order (Backlog ... Done), then position. */
    List<BoardView.Status> statuses(long userId) {
        return jdbc.sql("""
                SELECT s.id, s.name, s.color, s.category, s.position, s.is_default AS default_status, s.description,
                       (SELECT count(*) FROM board_card b WHERE b.status_id = s.id) AS cards
                FROM board_status s WHERE s.user_id = :uid
                ORDER BY array_position(""" + STATE_ORDER + """
                , s.category), s.position, s.id""")
            .param("uid", userId).query(Rows.of(BoardView.Status.class)).list();
    }

    List<StatusRow> statusRows(long userId) {
        return jdbc.sql("""
                SELECT id, name, color, category, position, is_default, description FROM board_status WHERE user_id = :uid
                ORDER BY array_position(""" + STATE_ORDER + """
                , category), position, id""")
            .param("uid", userId).query(Rows.of(StatusRow.class)).list();
    }

    long insertStatus(long userId, String name, String color, String category, String description) {
        return jdbc.sql("""
                INSERT INTO board_status(user_id, name, color, category, description, position)
                VALUES (:uid, :name, :color, :cat, :d,
                        (SELECT coalesce(max(position), -1) + 1 FROM board_status WHERE user_id = :uid AND category = :cat))
                RETURNING id""")
            .param("uid", userId).param("name", name).param("color", color).param("cat", category).param("d", description)
            .query(Long.class).single();
    }

    void updateStatus(long id, String name, String color, String category, String description) {
        jdbc.sql("UPDATE board_status SET name = :n, color = :c, category = :cat, description = :d WHERE id = :id")
            .param("id", id).param("n", name).param("c", color).param("cat", category).param("d", description).update();
    }

    /** Sets the order of statuses inside one category (positions 0, 1, 2 ...). */
    void orderStatuses(List<Long> idsInOrder) {
        for (int i = 0; i < idsInOrder.size(); i++)
            jdbc.sql("UPDATE board_status SET position = :p WHERE id = :id").param("p", i).param("id", idsInOrder.get(i)).update();
    }

    void makeDefaultStatus(long userId, long id, String category) {
        jdbc.sql("UPDATE board_status SET is_default = FALSE WHERE user_id = :uid AND category = :cat AND is_default AND id <> :id")
            .param("uid", userId).param("cat", category).param("id", id).update();
        jdbc.sql("UPDATE board_status SET is_default = TRUE WHERE id = :id").param("id", id).update();
    }

    /** Moves every card of one status to another (and its category), as the site does before a status is deleted. */
    int moveCardsToStatus(long fromId, long toId, String category) {
        return jdbc.sql("""
                UPDATE board_card SET status_id = :to, state = :cat,
                       done_at = CASE WHEN :cat <> 'DONE' THEN NULL WHEN state = 'DONE' THEN done_at ELSE now() END
                WHERE status_id = :from""")
            .param("from", fromId).param("to", toId).param("cat", category).update();
    }

    /** After a status moves to another category, its cards follow. */
    void setCategoryOfCards(long statusId, String category) {
        jdbc.sql("""
                UPDATE board_card SET state = :cat,
                       done_at = CASE WHEN :cat <> 'DONE' THEN NULL WHEN state = 'DONE' THEN done_at ELSE now() END
                WHERE status_id = :id AND state <> :cat""")
            .param("id", statusId).param("cat", category).update();
    }

    void deleteStatus(long id) {
        jdbc.sql("DELETE FROM board_status WHERE id = :id").param("id", id).update();
    }

    // ---- helpers ----

    private static List<Long> longs(Array a) throws SQLException {
        if (a == null) return List.of();
        return Arrays.stream((Object[]) a.getArray()).map(o -> ((Number) o).longValue()).toList();
    }

    private static List<String> strings(Array a) throws SQLException {
        if (a == null) return List.of();
        return Arrays.stream((Object[]) a.getArray()).map(String::valueOf).toList();
    }

    private static String first(List<String> l) { return l.isEmpty() ? null : l.getFirst(); }

    private static List<Integer> ints(Array a) throws SQLException {
        if (a == null) return List.of();
        return Arrays.stream((Object[]) a.getArray()).map(o -> ((Number) o).intValue()).toList();
    }

    private static Instant instant(ResultSet rs, String col) throws SQLException {
        OffsetDateTime t = rs.getObject(col, OffsetDateTime.class);
        return t == null ? null : t.toInstant();
    }
}
