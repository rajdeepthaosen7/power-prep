package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.Collection;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcStudiedMockRepository implements StudiedMockRepository {
    /** Code prefix of these tests (kind PYQ_SET, owned by the user): "own:<user>:studied:<hash>". */
    static final String CODE_PREFIX = "own:";

    /**
     * A question a mock may ask: written, in a chapter, and either a past question of GATE or a state exam
     * (ESE-only and bank-only ones left out, as on the Office tab) or one of our own mock questions.
     */
    private static final String POOL = """
            WITH src AS (
              SELECT qs.question_id, bool_or(s.kind IN ('GATE', 'STATE')) AS exam
              FROM question_source qs JOIN source s ON s.id = qs.source_id
              WHERE qs.q_no NOT LIKE '~%' GROUP BY qs.question_id),
            pool AS (
              SELECT q.id, t.chapter_id, (q.origin = 'PYQ') AS pyq,
                     (SELECT a.is_correct FROM attempt a WHERE a.question_id = q.id AND a.user_id = :uid
                      ORDER BY a.attempted_at DESC, a.id DESC LIMIT 1) AS last_correct,
                     EXISTS (SELECT 1 FROM attempt a WHERE a.question_id = q.id AND a.user_id = :uid
                             AND a.self_mark IN ('GUESSED', 'DONT_KNOW')) AS unsure
              FROM question q JOIN topic t ON t.id = q.topic_id LEFT JOIN src ON src.question_id = q.id
              WHERE q.status = 'READY' AND q.stem_md IS NOT NULL AND t.chapter_id IS NOT NULL
                AND ((q.origin = 'PYQ' AND coalesce(src.exam, FALSE)) OR q.origin = 'PRACTICE'))
            """;

    private final JdbcClient jdbc;

    JdbcStudiedMockRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<StudiedMockSummary.Chapter> studiedChapters(long userId) {
        return jdbc.sql(POOL + """
                SELECT c.id AS chapter_id, s.slug AS subject_slug, s.name AS subject_name, c.slug AS chapter_slug,
                       c.name AS chapter_name, cp.studied_at,
                       count(p.id) FILTER (WHERE p.pyq) AS pyq, count(p.id) FILTER (WHERE NOT p.pyq) AS ours,
                       count(p.id) FILTER (WHERE p.last_correct IS NULL) AS untried,
                       count(p.id) FILTER (WHERE p.last_correct = FALSE) AS wrong
                FROM chapter_progress cp JOIN chapter c ON c.id = cp.chapter_id JOIN subject s ON s.id = c.subject_id
                LEFT JOIN pool p ON p.chapter_id = c.id
                WHERE cp.user_id = :uid AND cp.studied_at IS NOT NULL
                GROUP BY c.id, s.slug, s.name, s.sort_order, c.slug, c.name, c.sort_order, cp.studied_at
                ORDER BY cp.studied_at DESC, s.sort_order, c.sort_order""")
            .param("uid", userId).query(Rows.of(StudiedMockSummary.Chapter.class)).list();
    }

    @Override
    public List<StudiedMockSummary.Mock> mocks(long userId) {
        return jdbc.sql("""
                SELECT ta.id AS attempt_id, t.id AS test_id, upper(split_part(t.code, ':', 3)) AS kind, t.title, ta.status, ta.mode, ta.style, ta.started_at, ta.submitted_at,
                       ta.score, ta.max_score, ta.n_correct, ta.n_wrong, ta.n_unattempted AS n_skipped,
                       (SELECT count(*) FROM test_question tq WHERE tq.test_id = t.id)::int AS questions
                FROM test_attempt ta JOIN test t ON t.id = ta.test_id
                WHERE ta.user_id = :uid AND t.owner_user_id = :uid AND t.code LIKE :prefix
                ORDER BY ta.started_at DESC LIMIT 60""")
            .param("uid", userId).param("prefix", CODE_PREFIX + userId + ":%")
            .query(Rows.of(StudiedMockSummary.Mock.class)).list();
    }

    @Override
    public List<Integer> pick(long userId, Collection<Integer> chapterIds, boolean pyqOnly, int length) {
        return jdbc.sql(POOL + """
                , ranked AS (
                  SELECT p.id, row_number() OVER (PARTITION BY p.chapter_id ORDER BY
                           CASE WHEN p.last_correct = FALSE THEN 0 WHEN p.last_correct IS NULL OR p.unsure THEN 1 ELSE 2 END,
                           random()) AS rn
                  FROM pool p
                  WHERE p.chapter_id IN (:chapters) AND (p.pyq OR NOT CAST(:pyqOnly AS boolean)))
                SELECT id FROM ranked ORDER BY rn, random() LIMIT :length""")
            .param("uid", userId).param("chapters", chapterIds).param("pyqOnly", pyqOnly).param("length", length)
            .query(Integer.class).list();
    }

    /** Paper I subjects (no maths, no GS) and a written question with a GATE or state-exam source (not ESE-only). */
    private static final String PAPER_ONE_PYQ = """
            q.status = 'READY' AND q.stem_md IS NOT NULL AND q.origin = 'PYQ' AND q.topic_id IS NOT NULL
            AND sb.slug NOT IN ('engineering-maths', 'general-studies')
            AND EXISTS (SELECT 1 FROM question_source qs JOIN source s ON s.id = qs.source_id
                        WHERE qs.question_id = q.id AND qs.q_no NOT LIKE '~%' AND s.kind IN ('GATE', 'STATE'))""";

    /** The retest list (view retest_state, RetestRule: not yet right and sure on two days) for Paper I. */
    private static final String WRONG = """
            WITH w AS (
              SELECT q.id, (SELECT a.is_correct FROM attempt a WHERE a.question_id = q.id AND a.user_id = :uid
                            ORDER BY a.attempted_at DESC, a.id DESC LIMIT 1) AS last_correct
              FROM retest_state rs JOIN question q ON q.id = rs.question_id JOIN subject sb ON sb.id = q.subject_id
              WHERE rs.user_id = :uid AND rs.sure_days < 2 AND q.status = 'READY' AND q.stem_md IS NOT NULL
                AND sb.slug NOT IN ('engineering-maths', 'general-studies'))
            """;

    @Override
    public List<Integer> pickWrong(long userId, int length) {
        return jdbc.sql(WRONG + "SELECT id FROM w ORDER BY last_correct NULLS FIRST, random() LIMIT :length")
            .param("uid", userId).param("length", length).query(Integer.class).list();
    }

    @Override
    public long wrongOpen(long userId) {
        return jdbc.sql(WRONG + "SELECT count(*) FROM w").param("uid", userId).query(Long.class).single();
    }

    @Override
    public List<Integer> pickSubject(long userId, String subjectSlug, int count, Collection<Integer> exclude) {
        return jdbc.sql("""
                SELECT q.id FROM question q JOIN subject sb ON sb.id = q.subject_id
                LEFT JOIN LATERAL (SELECT a.is_correct FROM attempt a WHERE a.question_id = q.id AND a.user_id = :uid
                                   ORDER BY a.attempted_at DESC, a.id DESC LIMIT 1) la ON TRUE
                WHERE sb.slug = :subject AND NOT (q.id = ANY (CAST(:exclude AS int[]))) AND\s""" + PAPER_ONE_PYQ + """
                ORDER BY CASE WHEN la.is_correct IS NULL THEN 0 WHEN NOT la.is_correct THEN 1 ELSE 2 END, random()
                LIMIT :count""")
            .param("uid", userId).param("subject", subjectSlug).param("count", count)
            .param("exclude", exclude.toArray(Integer[]::new)).query(Integer.class).list();
    }

    @Override
    public List<StudiedMockSummary.OldGate> oldGate(long userId) {
        return jdbc.sql("""
                WITH old AS (
                  SELECT DISTINCT q.id, sb.slug, sb.name, sb.sort_order
                  FROM question q JOIN subject sb ON sb.id = q.subject_id
                  JOIN question_source qs ON qs.question_id = q.id JOIN source s ON s.id = qs.source_id
                  WHERE q.status = 'READY' AND q.stem_md IS NOT NULL AND s.kind = 'GATE' AND s.year BETWEEN 1992 AND 2006
                    AND qs.q_no NOT LIKE '~%' AND sb.slug NOT IN ('engineering-maths', 'general-studies')),
                last AS (
                  SELECT DISTINCT ON (a.question_id) a.question_id, a.is_correct FROM attempt a
                  WHERE a.user_id = :uid ORDER BY a.question_id, a.attempted_at DESC, a.id DESC)
                SELECT o.slug AS subject_slug, o.name AS subject_name, count(*) AS total,
                       count(l.question_id) AS tried, count(*) FILTER (WHERE l.is_correct = FALSE) AS wrong
                FROM old o LEFT JOIN last l ON l.question_id = o.id
                GROUP BY o.slug, o.name, o.sort_order ORDER BY o.sort_order""")
            .param("uid", userId).query(Rows.of(StudiedMockSummary.OldGate.class)).list();
    }

    @Override
    public List<String> chapterNames(Collection<Integer> chapterIds) {
        return jdbc.sql("""
                SELECT c.name FROM chapter c JOIN subject s ON s.id = c.subject_id
                WHERE c.id IN (:ids) ORDER BY s.sort_order, c.sort_order""")
            .param("ids", chapterIds).query(String.class).list();
    }

    @Override
    public Integer testIdByCode(String code) {
        return jdbc.sql("SELECT id FROM test WHERE code = :code").param("code", code).query(Integer.class).optional().orElse(null);
    }

    @Override
    public int createTest(String code, String title, String description, long ownerId, List<Integer> questionIds) {
        int id = jdbc.sql("""
                INSERT INTO test(code, title, kind, status, marks_correct, marks_wrong, description, owner_user_id)
                VALUES (:code, :title, 'PYQ_SET', 'PUBLISHED', 1, 0.25, :description, :owner) RETURNING id""")
            .param("code", code).param("title", title).param("description", description).param("owner", ownerId)
            .query(Integer.class).single();
        int position = 1;
        for (int qid : questionIds) {
            jdbc.sql("INSERT INTO test_question(test_id, position, question_id, marks) VALUES (:tid, :pos, :qid, 1)")
                .param("tid", id).param("pos", position++).param("qid", qid).update();
        }
        return id;
    }
}
