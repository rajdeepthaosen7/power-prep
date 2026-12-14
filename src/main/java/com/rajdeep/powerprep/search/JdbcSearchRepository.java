package com.rajdeep.powerprep.search;

import com.rajdeep.powerprep.common.jdbc.Rows;
import java.util.List;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;

@Repository
class JdbcSearchRepository implements SearchRepository {
    /** Lowest pg_trgm similarity at which a word counts as the one meant. */
    static final double NEAR = 0.45;

    private final JdbcClient jdbc;

    JdbcSearchRepository(JdbcClient jdbc) { this.jdbc = jdbc; }

    @Override
    public List<WordState> words(List<String> words) {
        if (words.isEmpty()) return List.of();
        return jdbc.sql("""
                SELECT w AS word,
                       EXISTS (SELECT 1 FROM search_word s WHERE s.word = w) AS known,
                       EXISTS (SELECT 1 FROM search_word s WHERE left(s.word, length(w)) = w) AS start_of_known
                FROM unnest(CAST(:words AS text[])) WITH ORDINALITY AS u(w, i) ORDER BY i""")
            .param("words", words.toArray(String[]::new))
            .query(Rows.of(WordState.class)).list();
    }

    @Override
    public String nearest(String word) {
        return jdbc.sql("""
                SELECT word FROM search_word
                WHERE word % :w AND similarity(word, :w) >= :near
                ORDER BY similarity(word, :w) DESC, n DESC, word LIMIT 1""")
            .param("w", word).param("near", NEAR)
            .query(String.class).optional().orElse(null);
    }

    @Override
    public List<Row> search(String tsquery, String scope, int perGroup) {
        return jdbc.sql("""
                WITH q AS (SELECT to_tsquery('english', :tsq) AS query, to_tsquery('simple', :tsq) AS exact,
                                  'StartSel=' || chr(57344) || ', StopSel=' || chr(57345) AS sel),
                hits AS (
                    SELECT d.*, count(*) OVER (PARTITION BY d.grp) AS total,
                           row_number() OVER (PARTITION BY d.grp ORDER BY
                               ts_rank_cd(d.doc, q.query, 1)
                               + CASE WHEN to_tsvector('simple', d.title) @@ q.exact THEN 1 ELSE 0 END
                               + ts_rank_cd(to_tsvector('simple', d.body), q.exact, 1) DESC,
                               d.sort, d.id) AS rn
                    FROM search_doc d, q
                    WHERE d.doc @@ q.query AND (CAST(:scope AS text) IS NULL OR d.scope = :scope))
                SELECT h.grp, h.total, h.kind, h.num, h.scope,
                       ts_headline('english', h.title, q.query, q.sel || ', HighlightAll=true') AS title,
                       CASE WHEN h.body = '' THEN NULL
                            ELSE ts_headline('english', h.body, q.query,
                                 q.sel || ', MaxWords=26, MinWords=12, MaxFragments=2, FragmentDelimiter=" … "') END AS snippet,
                       h.place, h.subject_slug, h.chapter_slug, h.topic_slug, h.section_id, h.test_code
                FROM hits h, q WHERE h.rn <= :per ORDER BY h.grp, h.rn""")
            .param("tsq", tsquery).param("scope", scope).param("per", perGroup)
            .query(Rows.of(Row.class)).list();
    }

    @Override
    public List<Integer> paperQuestions(SearchQuery.PaperCode code) {
        String qNo = code.set().isEmpty() ? code.qNo() : code.set() + "-Q" + code.qNo();
        return jdbc.sql("""
                SELECT DISTINCT q.num FROM question_source qs JOIN source s ON s.id = qs.source_id
                JOIN question q ON q.id = qs.question_id
                WHERE upper(s.exam) = :exam AND s.year = :year AND q.num IS NOT NULL AND q.status <> 'RETIRED'
                  AND (qs.q_no = :qno OR (:set = '' AND qs.q_no ~ ('^S[1-3]-Q' || regexp_replace(:qno, '\\.', '\\\\.', 'g') || '$')))
                ORDER BY q.num LIMIT 6""")
            .param("exam", code.exam()).param("year", code.year()).param("qno", qNo).param("set", code.set())
            .query(Integer.class).list();
    }

    @Override
    public List<SearchName> names() {
        return jdbc.sql("""
                SELECT kind, num, scope, title, place, subject_slug, chapter_slug, topic_slug, test_code
                FROM search_doc WHERE grp IN ('PAGE', 'MOCK') ORDER BY grp DESC, sort, id""")
            .query(Rows.of(SearchName.class)).list();
    }
}
