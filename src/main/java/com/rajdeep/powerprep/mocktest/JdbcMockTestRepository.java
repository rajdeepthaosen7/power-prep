package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.common.jdbc.Rows;
import com.rajdeep.powerprep.mistakes.RetestRule;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.SealedPapers;
import java.math.BigDecimal;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import java.util.stream.Collectors;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcMockTestRepository implements MockTestRepository {
    private final JdbcClient jdbc;

    JdbcMockTestRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<TestList.Chapter> chaptersOf(String subjectSlug) {
        record Row(int id, String slug, String name, int sortOrder) {}
        return jdbc.sql("""
                SELECT c.id, c.slug, c.name, c.sort_order
                FROM chapter c JOIN subject s ON s.id = c.subject_id WHERE s.slug = :slug ORDER BY c.sort_order""")
            .param("slug", subjectSlug).query(Rows.of(Row.class)).list().stream()
            .map(r -> new TestList.Chapter(r.id(), r.slug(), r.name(), r.sortOrder(), List.of())).toList();
    }

    private record TestRow(int id, Integer num, String code, String title, String variant, String description, Integer durationMin,
                           BigDecimal marksCorrect, BigDecimal marksWrong, Integer chapterId, long questions) {
        TestList.Test toTest() {
            return new TestList.Test(id, num, code, title, variant, description, durationMin, marksCorrect, marksWrong,
                chapterId, questions, List.of(), null);
        }
    }

    @Override
    public List<TestList.Test> publishedTests(String subjectSlug) {
        return jdbc.sql("""
                SELECT t.id, t.num, t.code, t.title, t.variant, t.description, t.duration_min, t.marks_correct, t.marks_wrong, t.chapter_id,
                       (SELECT count(*) FROM test_question tq WHERE tq.test_id = t.id) AS questions
                FROM test t JOIN subject s ON s.id = t.subject_id
                WHERE s.slug = :slug AND t.status = 'PUBLISHED' ORDER BY t.sort_order, t.id""")
            .param("slug", subjectSlug).query(Rows.of(TestRow.class)).list().stream().map(TestRow::toTest).toList();
    }

    @Override
    public List<TestList.Attempt> attempts(long userId, String subjectSlug) {
        return jdbc.sql("""
                SELECT ta.id, ta.test_id, ta.status, ta.started_at, ta.submitted_at, ta.score, ta.max_score,
                       ta.n_correct, ta.n_wrong, ta.n_unattempted AS n_skipped, ta.mode, ta.style
                FROM test_attempt ta JOIN test t ON t.id = ta.test_id JOIN subject s ON s.id = t.subject_id
                WHERE ta.user_id = :uid AND s.slug = :slug ORDER BY ta.started_at DESC""")
            .param("uid", userId).param("slug", subjectSlug).query(Rows.of(TestList.Attempt.class)).list();
    }

    @Override
    public void deleteRunningAttempt(long attemptId, long userId) {
        jdbc.sql("DELETE FROM test_attempt WHERE id = :id AND user_id = :uid AND status = 'IN_PROGRESS'")
            .param("id", attemptId).param("uid", userId).update();
    }

    @Override
    public List<TestList.Test> crashTests() {
        return jdbc.sql("""
                SELECT t.id, t.num, t.code, t.title, t.variant, t.description, t.duration_min, t.marks_correct, t.marks_wrong, t.chapter_id,
                       (SELECT count(*) FROM test_question tq WHERE tq.test_id = t.id) AS questions
                FROM test t WHERE t.kind = 'MOCK' AND t.code LIKE 'crash-%' AND t.status = 'PUBLISHED' ORDER BY t.sort_order, t.id""")
            .query(Rows.of(TestRow.class)).list().stream().map(TestRow::toTest).toList();
    }

    @Override
    public List<TestList.Attempt> crashAttempts(long userId) {
        return jdbc.sql("""
                SELECT ta.id, ta.test_id, ta.status, ta.started_at, ta.submitted_at, ta.score, ta.max_score,
                       ta.n_correct, ta.n_wrong, ta.n_unattempted AS n_skipped, ta.mode, ta.style
                FROM test_attempt ta JOIN test t ON t.id = ta.test_id
                WHERE ta.user_id = :uid AND t.kind = 'MOCK' AND t.code LIKE 'crash-%' ORDER BY ta.started_at DESC""")
            .param("uid", userId).query(Rows.of(TestList.Attempt.class)).list();
    }

    @Override
    public Map<Integer, Integer> leftByTest(long userId) {
        record Row(int testId, int left) {}
        return jdbc.sql("""
                SELECT o.test_id, (count(*) FILTER (WHERE NOT EXISTS (
                         SELECT 1 FROM attempt a WHERE a.user_id = :uid AND a.question_id = tq.question_id AND a.attempted_at >= o.opened)))::int AS "left"
                FROM (SELECT test_id, min(started_at) AS opened FROM test_attempt WHERE user_id = :uid GROUP BY test_id) o
                JOIN test_question tq ON tq.test_id = o.test_id GROUP BY o.test_id""")
            .param("uid", userId).query(Rows.of(Row.class)).list().stream().collect(Collectors.toMap(Row::testId, Row::left));
    }

    @Override
    public Optional<TestMeta> publishedTest(int testId, long userId) {
        return jdbc.sql("""
                SELECT t.id, t.num, t.code, t.title, t.kind, t.variant, t.description, t.duration_min, t.marks_correct, t.marks_wrong,
                       c.slug AS chapter_slug, c.name AS chapter_name, s.slug AS subject_slug, s.name AS subject_name,
                       (SELECT count(*) FROM test_question tq WHERE tq.test_id = t.id) AS questions
                FROM test t LEFT JOIN chapter c ON c.id = t.chapter_id LEFT JOIN subject s ON s.id = t.subject_id
                WHERE t.id = :id AND t.status = 'PUBLISHED' AND (t.owner_user_id IS NULL OR t.owner_user_id = :uid)""")
            .param("id", testId).param("uid", userId).query(Rows.of(TestMeta.class)).optional();
    }

    @Override
    public Optional<Long> openAttempt(long userId, int testId, TestMode mode, TestStyle style) {
        return jdbc.sql("""
                SELECT id FROM test_attempt WHERE user_id = :uid AND test_id = :tid AND status = 'IN_PROGRESS'
                  AND mode = :mode AND style = :style
                ORDER BY started_at DESC LIMIT 1""")
            .param("uid", userId).param("tid", testId).param("mode", mode.name()).param("style", style.name())
            .query(Long.class).optional();
    }

    @Override
    public long createAttempt(long userId, int testId, TestMode mode, TestStyle style) {
        jdbc.sql(SealedPapers.CLEAN_TEST).param("tid", testId).update();   // a paper can have been sealed since the last release
        return jdbc.sql("INSERT INTO test_attempt(user_id, test_id, mode, style) VALUES (:uid, :tid, :mode, :style) RETURNING id")
            .param("uid", userId).param("tid", testId).param("mode", mode.name()).param("style", style.name())
            .query(Long.class).single();
    }

    @Override
    public Optional<TestAttemptRow> attempt(long attemptId, long userId) {
        return jdbc.sql("SELECT * FROM test_attempt WHERE id = :id AND user_id = :uid")
            .param("id", attemptId).param("uid", userId).query(Rows.of(TestAttemptRow.class)).optional();
    }

    @Override
    public List<StartedTest.QuestionRow> questionsOf(int testId) {
        return jdbc.sql("""
                SELECT q.id, tq.position, q.stem_md, q.answer_type, q.nat_min, q.nat_max, tq.marks, tq.section
                FROM test_question tq JOIN question q ON q.id = tq.question_id
                WHERE tq.test_id = :id ORDER BY tq.position""")
            .param("id", testId).query(Rows.of(StartedTest.QuestionRow.class)).list();
    }

    @Override
    public List<Integer> questionIds(int testId) {
        return jdbc.sql("SELECT question_id FROM test_question WHERE test_id = :id ORDER BY position")
            .param("id", testId).query(Integer.class).list();
    }

    @Override
    public Map<Integer, List<OptionRow>> optionsOf(int testId) {
        return jdbc.sql("""
                SELECT o.question_id, o.label, o.body_md, o.is_correct AS correct FROM question_option o
                JOIN test_question tq ON tq.question_id = o.question_id WHERE tq.test_id = :id ORDER BY o.label""")
            .param("id", testId).query(Rows.of(OptionRow.class)).list().stream()
            .collect(Collectors.groupingBy(OptionRow::questionId, LinkedHashMap::new, Collectors.toList()));
    }

    @Override
    public Map<Integer, List<OptionRow>> mcqOptionsOf(int testId) {
        return jdbc.sql("""
                SELECT o.question_id, o.label, o.body_md, o.is_correct AS correct FROM question_mcq_option o
                JOIN test_question tq ON tq.question_id = o.question_id WHERE tq.test_id = :id ORDER BY o.label""")
            .param("id", testId).query(Rows.of(OptionRow.class)).list().stream()
            .collect(Collectors.groupingBy(OptionRow::questionId, LinkedHashMap::new, Collectors.toList()));
    }

    @Override
    public List<AnsweredRow> answeredIn(long attemptId) {
        return jdbc.sql("""
                SELECT question_id, chosen_labels, nat_value, is_correct AS correct, self_mark FROM attempt
                WHERE test_attempt_id = :aid ORDER BY attempted_at, id""")
            .param("aid", attemptId).query(Rows.of(AnsweredRow.class)).list();
    }

    @Override
    public Map<String, String> figuresOf(int testId, boolean withSolutions) {
        Map<String, String> out = new LinkedHashMap<>();
        jdbc.sql("""
                SELECT f.storage_key, f.svg FROM figure f JOIN test_question tq ON tq.question_id = f.question_id
                WHERE tq.test_id = :id AND f.svg IS NOT NULL AND (:solutions OR f.storage_key NOT LIKE 'sol-%')""")
            .param("id", testId).param("solutions", withSolutions).query(rs -> { out.put(rs.getString(1), rs.getString(2)); });
        return out;
    }

    @Override
    public void saveComments(long attemptId, Map<Integer, String> comments) {
        comments.forEach((questionId, comment) ->
            jdbc.sql("INSERT INTO test_comment(test_attempt_id, question_id, comment) VALUES (:aid, :qid, :comment)")
                .param("aid", attemptId).param("qid", questionId).param("comment", comment).update());
    }

    @Override
    public void saveExperiment(long attemptId, List<ExperimentAnswer> answers) {
        answers.forEach(e -> jdbc.sql("""
                INSERT INTO test_experiment(test_attempt_id, question_id, part, before_correct)
                VALUES (:aid, :qid, :part, CAST(:before AS boolean))""")
            .param("aid", attemptId).param("qid", e.questionId()).param("part", e.part().name())
            .param("before", e.beforeCorrect()).update());
    }

    @Override
    public Map<Integer, ExperimentAnswer> experiment(long attemptId) {
        return jdbc.sql("SELECT question_id, part, before_correct FROM test_experiment WHERE test_attempt_id = :aid")
            .param("aid", attemptId).query(Rows.of(ExperimentAnswer.class)).list().stream()
            .collect(Collectors.toMap(ExperimentAnswer::questionId, e -> e));
    }

    @Override
    public void saveScore(long attemptId, TestScore s, Long timeMs) {
        jdbc.sql("""
                UPDATE test_attempt SET status = 'SUBMITTED', submitted_at = now(), score = :score, max_score = :max,
                  n_correct = :correct, n_wrong = :wrong, n_unattempted = :skipped, time_ms = :timeMs WHERE id = :id""")
            .param("score", s.score()).param("max", s.maxScore()).param("correct", s.correct()).param("wrong", s.wrong())
            .param("skipped", s.skipped()).param("timeMs", timeMs).param("id", attemptId).update();
    }

    @Override
    public List<TestResult.QuestionRow> resultQuestions(long attemptId, int testId) {
        return jdbc.sql("""
                SELECT q.id, q.num, tq.position, q.stem_md, q.solution_md, q.answer_status, q.origin, q.difficulty,
                       t.name AS topic, t.slug AS topic_slug, t.sort_order AS topic_sort,
                       a.chosen_labels AS chosen, a.is_correct AS correct, a.time_ms,
                       q.answer_type, q.nat_min, q.nat_max, a.nat_value, a.self_mark, tq.marks, tq.section, co.comment
                FROM test_question tq JOIN question q ON q.id = tq.question_id JOIN topic t ON t.id = q.topic_id
                LEFT JOIN attempt a ON a.test_attempt_id = :aid AND a.question_id = q.id
                LEFT JOIN test_comment co ON co.test_attempt_id = :aid AND co.question_id = q.id
                WHERE tq.test_id = :tid ORDER BY tq.position""")
            .param("aid", attemptId).param("tid", testId).query(Rows.of(TestResult.QuestionRow.class)).list();
    }

    @Override
    public List<TestResult.HistoryEntry> history(long userId, int testId) {
        return jdbc.sql("""
                SELECT id, submitted_at, score, max_score FROM test_attempt
                WHERE user_id = :uid AND test_id = :tid AND status = 'SUBMITTED' ORDER BY submitted_at""")
            .param("uid", userId).param("tid", testId).query(Rows.of(TestResult.HistoryEntry.class)).list();
    }

    @Override
    public Map<Integer, Revisit> revisits(long attemptId) {
        record Row(int questionId, int solved, int read) {}
        Map<Integer, Revisit> out = new LinkedHashMap<>();
        jdbc.sql("""
                SELECT tq.question_id, count(a.id)::int AS solved, coalesce(max(r.times_read), 0)::int AS read
                FROM test_attempt ta JOIN test_question tq ON tq.test_id = ta.test_id
                LEFT JOIN test_revisit r ON r.test_attempt_id = ta.id AND r.question_id = tq.question_id
                LEFT JOIN attempt a ON a.user_id = ta.user_id AND a.question_id = tq.question_id
                  AND a.test_attempt_id IS DISTINCT FROM ta.id AND a.attempted_at > greatest(ta.submitted_at, r.off_at)
                WHERE ta.id = :aid GROUP BY tq.question_id HAVING count(a.id) > 0 OR max(r.times_read) > 0""")
            .param("aid", attemptId).query(Rows.of(Row.class)).list()
            .forEach(r -> out.put(r.questionId(), new Revisit(r.solved(), r.read())));
        return out;
    }

    @Override
    public Map<Integer, MistakeLevel> levels(long userId, int testId) {
        record Row(int questionId, long sureDays, boolean due) {}
        Map<Integer, MistakeLevel> out = new LinkedHashMap<>();
        jdbc.sql("SELECT ms.question_id, ms.sure_days, " + RetestRule.DUE_SQL + """
                 AS due FROM mistake_state ms WHERE ms.user_id = :uid
                  AND ms.question_id IN (SELECT question_id FROM test_question WHERE test_id = :tid)
                  AND ms.question_id NOT IN (SELECT question_id FROM sealed_question)""")
            .param("uid", userId).param("tid", testId).query(Rows.of(Row.class)).list()
            .forEach(r -> out.put(r.questionId(), MistakeLevel.of(r.sureDays(), r.due())));
        return out;
    }

    @Override
    public Set<Integer> notStudied(long userId, int testId) {
        return Set.copyOf(jdbc.sql("""
                SELECT n.question_id FROM question_not_studied n JOIN test_question tq ON tq.question_id = n.question_id
                WHERE n.user_id = :uid AND tq.test_id = :tid""")
            .param("uid", userId).param("tid", testId).query(Integer.class).list());
    }

    @Override
    public void setNotStudied(long userId, int questionId, boolean on) {
        jdbc.sql(on ? "INSERT INTO question_not_studied(user_id, question_id) VALUES (:uid, :qid) ON CONFLICT DO NOTHING"
                : "DELETE FROM question_not_studied WHERE user_id = :uid AND question_id = :qid")
            .param("uid", userId).param("qid", questionId).update();
    }

    @Override
    public void addRead(long attemptId, int questionId) {
        jdbc.sql("""
                INSERT INTO test_revisit(test_attempt_id, question_id, times_read) VALUES (:aid, :qid, 1)
                ON CONFLICT (test_attempt_id, question_id) DO UPDATE SET times_read = test_revisit.times_read + 1""")
            .param("aid", attemptId).param("qid", questionId).update();
    }

    @Override
    public void clearRevisits(long attemptId, int questionId) {
        jdbc.sql("""
                INSERT INTO test_revisit(test_attempt_id, question_id, off_at) VALUES (:aid, :qid, now())
                ON CONFLICT (test_attempt_id, question_id) DO UPDATE SET times_read = 0, off_at = now()""")
            .param("aid", attemptId).param("qid", questionId).update();
    }
}
