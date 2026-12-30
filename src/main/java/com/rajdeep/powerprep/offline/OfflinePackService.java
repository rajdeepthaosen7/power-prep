package com.rajdeep.powerprep.offline;

import com.rajdeep.powerprep.common.jdbc.Rows;
import com.rajdeep.powerprep.offline.OfflinePicker.Candidate;
import com.rajdeep.powerprep.question.OptionRow;
import com.rajdeep.powerprep.question.OptionView;
import com.rajdeep.powerprep.question.QuestionBank;
import com.rajdeep.powerprep.question.SourceView;
import java.time.Instant;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Function;
import java.util.stream.Collectors;
import java.util.stream.Stream;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Service;

/** Puts the offline pack together from the user's answers as they are now; it changes nothing. */
@Service
public class OfflinePackService {
    private final JdbcClient jdbc;
    private final QuestionBank bank;

    public OfflinePackService(JdbcClient jdbc, QuestionBank bank) {
        this.jdbc = jdbc;
        this.bank = bank;
    }

    record Row(int id, Integer num, String stemMd, String solutionMd, String answerStatus, String topic) {}
    record NoteRow(String slug, String topic, String title, String bodyMd) {}

    public OfflinePack pack(long userId) {
        List<MockRow> mocks = easyMocks(userId);
        Map<Integer, List<MockRow>> byMock = mocks.stream().collect(Collectors.groupingBy(MockRow::testId, LinkedHashMap::new, Collectors.toList()));
        java.util.Set<Integer> inMocks = mocks.stream().map(MockRow::questionId).collect(Collectors.toSet());
        Map<OfflineSet, List<Candidate>> picked = OfflinePicker.pick(OfflineSet.ALL, candidates(userId).stream().filter(c -> !inMocks.contains(c.id())).toList());
        List<Integer> ids = Stream.concat(inMocks.stream(), picked.values().stream().flatMap(List::stream).map(Candidate::id)).toList();
        Map<Integer, List<OptionRow>> options = bank.options(ids);
        Map<Integer, List<SourceView>> sources = bank.sources(ids);
        Map<String, String> figures = bank.figuresOfQuestions(ids);
        Map<Integer, Row> rows = ids.isEmpty() ? Map.of() : jdbc.sql("""
                SELECT q.id, q.num, q.stem_md, q.solution_md, q.answer_status, t.name AS topic
                FROM question q JOIN topic t ON t.id = q.topic_id WHERE q.id IN (:ids)""")
            .param("ids", ids).query(Rows.of(Row.class)).list().stream().collect(Collectors.toMap(Row::id, Function.identity()));
        List<String> slugs = OfflineSet.ALL.stream().flatMap(s -> s.notes().stream()).distinct().toList();
        Map<String, List<NoteRow>> notes = jdbc.sql("""
                SELECT t.slug, t.name AS topic, cs.title, cs.body_md FROM concept_section cs JOIN topic t ON t.id = cs.topic_id
                WHERE t.slug IN (:slugs) AND cs.status = 'PUBLISHED' ORDER BY t.sort_order, t.id, cs.sort_order, cs.id""")
            .param("slugs", slugs).query(Rows.of(NoteRow.class)).list().stream().collect(Collectors.groupingBy(NoteRow::slug));
        jdbc.sql("""
                SELECT f.storage_key, f.svg FROM figure f JOIN concept_section cs ON cs.id = f.concept_section_id JOIN topic t ON t.id = cs.topic_id
                WHERE f.svg IS NOT NULL AND t.slug IN (:slugs) AND cs.status = 'PUBLISHED'""")
            .param("slugs", slugs).query(rs -> { figures.put(rs.getString(1), rs.getString(2)); });

        interface Made { OfflinePack.Question of(int id, boolean open, boolean blank); }
        Made made = (id, open, blank) -> {
            Row r = rows.get(id);
            List<OptionRow> opts = options.getOrDefault(id, List.of());
            return new OfflinePack.Question(r.id(), r.num(), r.stemMd(), opts.stream().map(OptionView::of).toList(), QuestionBank.correctLabels(opts),
                r.solutionMd(), r.answerStatus(), sources.getOrDefault(id, List.of()), r.topic(), !open ? "NEW" : blank ? "BLANK" : "WRONG");
        };
        List<OfflinePack.Set> sets = new ArrayList<>();
        byMock.forEach((testId, list) -> sets.add(new OfflinePack.Set(testId, list.getFirst().code(), list.getFirst().title(), list.getFirst().about(),
            list.stream().map(m -> made.of(m.questionId(), m.open(), m.blank())).toList(), List.of())));
        picked.forEach((s, list) -> {
            if (list.isEmpty()) return;
            sets.add(new OfflinePack.Set(null, s.key(), s.title(), s.about(), list.stream().map(c -> made.of(c.id(), c.open(), c.blank())).toList(), s.notes().stream().flatMap(t -> notes.getOrDefault(t, List.of()).stream())
                .map(n -> new OfflinePack.Note(n.topic(), n.title(), n.bodyMd())).toList()));
        });
        return new OfflinePack(Instant.now(), sets, figures);
    }

    record MockRow(int testId, String code, String title, String about, int questionId, boolean open, boolean blank) {}

    /** The easy linked mocks of the last days that are not handed in yet, in their order (the timed one needs its clock, so it stays online). */
    private List<MockRow> easyMocks(long userId) {
        return jdbc.sql("""
                SELECT x.id AS test_id, x.code, x.title, x.description AS about, tq.question_id, coalesce(ms.sure_days = 0, FALSE) AS open,
                       coalesce(ms.last_bad_blank, FALSE) AS blank
                FROM test x JOIN test_question tq ON tq.test_id = x.id JOIN question q ON q.id = tq.question_id
                LEFT JOIN mistake_state ms ON ms.question_id = q.id AND ms.user_id = :uid
                WHERE x.code LIKE 'crash-week-easy-%' AND x.code <> 'crash-week-easy-timed' AND x.status = 'PUBLISHED' AND q.answer_type = 'MCQ' AND q.solution_md IS NOT NULL
                  AND NOT EXISTS (SELECT 1 FROM test_attempt ta WHERE ta.test_id = x.id AND ta.user_id = :uid AND ta.status = 'SUBMITTED')
                ORDER BY x.sort_order, x.id, tq.position""").param("uid", userId).query(Rows.of(MockRow.class)).list();
    }

    /**
     * Easy questions with one right option: the user's Level 1 mistakes, and every one of the sets' topics. Left out: papers kept unseen,
     * news of one past year, and the parts of a linked question, which must not stand alone.
     */
    private List<Candidate> candidates(long userId) {
        List<String> topics = OfflineSet.ALL.stream().flatMap(s -> s.topics().stream()).distinct().toList();
        return jdbc.sql("""
                SELECT q.id, t.slug AS topic, s.slug <> 'general-studies' AS electrical, q.origin = 'PRACTICE' AS ours,
                       EXISTS (SELECT 1 FROM question_source qs JOIN source so ON so.id = qs.source_id
                               WHERE qs.question_id = q.id AND so.kind = 'STATE' AND qs.q_no NOT LIKE '~%') AS apsc,
                       coalesce(ms.sure_days = 0, FALSE) AS open, coalesce(ms.last_bad_blank, FALSE) AS blank,
                       (ms.question_id IS NOT NULL OR EXISTS (SELECT 1 FROM attempt a WHERE a.question_id = q.id AND a.user_id = :uid)) AS tried,
                       CASE WHEN ms.question_id IS NOT NULL THEN
                         row_number() OVER (ORDER BY ms.sure_days, ms.priority, ms.last_bad_at DESC, q.id)::int END AS place,
                       q.stem_md AS stem
                FROM question q JOIN topic t ON t.id = q.topic_id JOIN subject s ON s.id = q.subject_id
                LEFT JOIN mistake_state ms ON ms.question_id = q.id AND ms.user_id = :uid
                WHERE q.status = 'READY' AND q.answer_type = 'MCQ' AND q.difficulty = 1 AND q.stem_md IS NOT NULL AND q.solution_md IS NOT NULL
                  AND s.slug <> 'engineering-maths' AND NOT coalesce(q.news_over, FALSE)
                  AND (ms.sure_days = 0 OR t.slug IN (:topics))
                  AND q.id NOT IN (SELECT question_id FROM sealed_question) AND q.id NOT IN (SELECT question_id FROM question_linked)
                ORDER BY ms.sure_days, ms.priority, ms.last_bad_at DESC, t.sort_order, q.id""")
            .param("uid", userId).param("topics", topics).query(Rows.of(Candidate.class)).list();
    }
}
