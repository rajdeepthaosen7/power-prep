package com.rajdeep.powerprep.search;

import java.util.List;

public interface SearchRepository {
    /** One row of a search, with its group (PAGE, NOTE, QUESTION, MOCK) and how many rows of that group matched. */
    record Row(String grp, int total, String kind, Integer num, String scope, String title, String snippet,
               String place, String subjectSlug, String chapterSlug, String topicSlug, Integer sectionId,
               String testCode) {
        SearchHit hit() {
            return new SearchHit(kind, num, scope, title, snippet, place, subjectSlug, chapterSlug, topicSlug,
                sectionId, testCode);
        }
    }

    /** How each word stands in the index. */
    record WordState(String word, boolean known, boolean startOfKnown) {}

    List<WordState> words(List<String> words);

    /** The closest real word to a slip, or null when none is close enough. */
    String nearest(String word);

    /**
     * The best rows of each group for a tsquery (see {@link SearchQuery#tsquery}) within the filters; a null
     * tsquery lists what the filters keep, in study order.
     */
    List<Row> search(String tsquery, SearchFilters filters, int perGroup);

    /** Subjects in study order, with their paper. */
    List<SearchFilterOptions.Subject> subjects();

    /** Every exam and year that a written past question comes from, as "exam year" pairs, by exam then year. */
    List<ExamYear> examYears();

    record ExamYear(String exam, int year) {}

    /** Question numbers asked in a paper as that question. */
    List<Integer> paperQuestions(SearchQuery.PaperCode code);

    List<SearchName> names();
}
