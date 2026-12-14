package com.rajdeep.powerprep.ref;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.Collection;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcRefRepository implements RefRepository {
    private final JdbcClient jdbc;

    JdbcRefRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<ItemRef> chapters(Collection<Integer> nums) {
        if (nums.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT 'C' || c.num AS code, 'CHAPTER' AS kind, c.num, c.name AS title,
                       s.slug AS subject_slug, s.name AS subject_name, c.slug AS chapter_slug, c.name AS chapter_name,
                       NULL AS topic_slug, NULL AS topic_name, NULL AS test_code, false AS in_study
                FROM chapter c JOIN subject s ON s.id = c.subject_id WHERE c.num IN (:nums)""")
            .param("nums", nums).query(Rows.of(ItemRef.class)).list();
    }

    @Override
    public List<ItemRef> topics(Collection<Integer> nums) {
        if (nums.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT 'T' || t.num AS code, 'TOPIC' AS kind, t.num, t.name AS title,
                       s.slug AS subject_slug, s.name AS subject_name, c.slug AS chapter_slug, c.name AS chapter_name,
                       t.slug AS topic_slug, t.name AS topic_name, NULL AS test_code, false AS in_study
                FROM topic t JOIN subject s ON s.id = t.subject_id LEFT JOIN chapter c ON c.id = t.chapter_id
                WHERE t.num IN (:nums)""")
            .param("nums", nums).query(Rows.of(ItemRef.class)).list();
    }

    @Override
    public List<ItemRef> questions(Collection<Integer> nums) {
        if (nums.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT 'Q' || q.num AS code, 'QUESTION' AS kind, q.num,
                       coalesce((SELECT concat_ws(' ', coalesce(src.title, src.exam || ' ' || src.year),
                                                  NULLIF(src.set_label, ''), 'Q' || qs.q_no)
                                 FROM question_source qs JOIN source src ON src.id = qs.source_id
                                 WHERE qs.question_id = q.id ORDER BY qs.is_primary DESC, src.year, src.code LIMIT 1),
                                'Our question') AS title,
                       s.slug AS subject_slug, s.name AS subject_name, c.slug AS chapter_slug, c.name AS chapter_name,
                       t.slug AS topic_slug, t.name AS topic_name, NULL AS test_code,
                       (q.origin = 'PYQ' AND q.status = 'READY' AND c.id IS NOT NULL) AS in_study
                FROM question q LEFT JOIN topic t ON t.id = q.topic_id LEFT JOIN chapter c ON c.id = t.chapter_id
                LEFT JOIN subject s ON s.id = q.subject_id
                WHERE q.num IN (:nums) AND q.status <> 'RETIRED'""")
            .param("nums", nums).query(Rows.of(ItemRef.class)).list();
    }

    @Override
    public List<ItemRef> mocks(Collection<Integer> nums) {
        if (nums.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT 'M' || x.num AS code, 'MOCK' AS kind, x.num, x.title,
                       s.slug AS subject_slug, s.name AS subject_name, c.slug AS chapter_slug, c.name AS chapter_name,
                       NULL AS topic_slug, NULL AS topic_name, x.code AS test_code, false AS in_study
                FROM test x LEFT JOIN subject s ON s.id = x.subject_id LEFT JOIN chapter c ON c.id = x.chapter_id
                WHERE x.num IN (:nums) AND x.status = 'PUBLISHED' AND x.owner_user_id IS NULL""")
            .param("nums", nums).query(Rows.of(ItemRef.class)).list();
    }
}
