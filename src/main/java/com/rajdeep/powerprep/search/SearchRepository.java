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

    /** The best rows of each group for a tsquery (see {@link SearchQuery#tsquery}); scope null means all. */
    List<Row> search(String tsquery, String scope, int perGroup);

    /** Question numbers asked in a paper as that question. */
    List<Integer> paperQuestions(SearchQuery.PaperCode code);

    List<SearchName> names();
}
