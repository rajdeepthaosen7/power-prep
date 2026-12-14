package com.rajdeep.powerprep.search;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.ref.ItemRef;
import com.rajdeep.powerprep.ref.RefRepository;
import com.rajdeep.powerprep.ref.RefService;
import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import java.util.Map;
import java.util.Set;
import org.junit.jupiter.api.Test;

class SearchServiceTest {

    /** Words the fake index knows. */
    private static final Set<String> KNOWN = Set.of("transformer", "efficiency", "induction", "motor", "gate");
    private static final Map<String, String> NEAR = Map.of("tranformer", "transformer", "efficency", "efficiency");

    private final List<String> searched = new ArrayList<>();
    private final List<Integer> perGroups = new ArrayList<>();
    private final List<SearchQuery.PaperCode> papers = new ArrayList<>();

    private static SearchRepository.Row row(String grp, int total, String title) {
        return new SearchRepository.Row(grp, total, grp, 1, "P1", title, null, "", "s", null, null, null, null);
    }

    private final SearchRepository repo = new SearchRepository() {
        @Override public List<WordState> words(List<String> words) {
            return words.stream().map(w -> new WordState(w, KNOWN.contains(w),
                KNOWN.stream().anyMatch(k -> k.startsWith(w)))).toList();
        }
        @Override public String nearest(String word) { return NEAR.get(word); }
        @Override public List<Row> search(String tsquery, SearchFilters f, int perGroup) {
            perGroups.add(perGroup);
            searched.add(tsquery + (f.scope() == null ? "" : " @" + f.scope())
                + (f.narrows() ? " " + f.subject() + "/" + f.chapter() + "/" + f.exam() + "/" + f.year() : ""));
            return List.of(row("PAGE", 7, "Transformers"), row("QUESTION", 42, "GATE 2007 Q3"),
                row("QUESTION", 42, "GATE 2010 Q5"));
        }
        @Override public List<Integer> paperQuestions(SearchQuery.PaperCode code) {
            papers.add(code);
            return code.year() == 2015 ? List.of(629, 631) : List.of();
        }
        @Override public List<SearchName> names() { return List.of(); }
        @Override public List<SearchFilterOptions.Subject> subjects() {
            return List.of(new SearchFilterOptions.Subject("power-systems", "Power Systems", "P1"));
        }
        @Override public List<ExamYear> examYears() {
            return List.of(new ExamYear("APGCL", 2023), new ExamYear("GATE", 2019), new ExamYear("GATE", 2021));
        }
    };

    private final RefService refs = new RefService(new RefRepository() {
        private List<ItemRef> of(String kind, char letter, Collection<Integer> nums) {
            return nums.stream().map(n -> new ItemRef(letter + Integer.toString(n), kind, n, kind + " " + n,
                "s", "S", null, null, null, null, null, false)).toList();
        }
        @Override public List<ItemRef> chapters(Collection<Integer> nums) { return of("CHAPTER", 'C', nums); }
        @Override public List<ItemRef> topics(Collection<Integer> nums) { return List.of(); }
        @Override public List<ItemRef> questions(Collection<Integer> nums) { return of("QUESTION", 'Q', nums); }
        @Override public List<ItemRef> mocks(Collection<Integer> nums) { return List.of(); }
    });

    private final SearchService service = new SearchService(repo, refs);

    @Test
    void groupsRowsAndCountsThem() {
        SearchResult r = service.search("transformer", null);
        assertEquals(List.of("transformer:*"), searched);
        assertNull(r.corrected());
        assertEquals(1, r.pages().size());
        assertEquals(2, r.questions().size());
        assertTrue(r.notes().isEmpty());
        assertEquals(new SearchResult.Counts(7, 0, 42, 0), r.counts());
    }

    @Test
    void putsSpellingSlipsRightAndSaysSo() {
        SearchResult r = service.search("Tranformer efficency", "p1");
        assertEquals("transformer efficiency", r.corrected());
        assertEquals(List.of("transformer & efficiency:* @P1"), searched);
    }

    @Test
    void leavesTheStartOfAWordShortWordsAndNumbersAlone() {
        SearchResult r = service.search("induc mot 2005", null);
        assertNull(r.corrected());
        assertEquals(List.of("induc & mot & 2005:*"), searched);
    }

    @Test
    void itemNumberJumpsStraightToTheItem() {
        SearchResult r = service.search(" q482 ", null);
        assertEquals(List.of("Q482"), r.jumps().stream().map(ItemRef::code).toList());
    }

    @Test
    void paperCodeJumpsToEachSetAndSearchesWithoutAPrefix() {
        SearchResult r = service.search("GATE 2015 Q12", null);
        assertEquals(List.of("Q629", "Q631"), r.jumps().stream().map(ItemRef::code).toList());
        assertEquals(List.of("gate & 2015 & q12"), searched);
        assertTrue(service.search("GATE 2005 Q7", null).jumps().isEmpty());
    }

    @Test
    void emptySearchAsksNothing() {
        SearchResult r = service.search("   ", null);
        assertTrue(searched.isEmpty());
        assertEquals(SearchResult.Counts.NONE, r.counts());
    }

    @Test
    void unknownScopeIsRefused() {
        assertThrows(BadRequestException.class, () -> service.search("motor", "P3"));
    }

    @Test
    void filtersNarrowTheSearchAndWorkWithNoWords() {
        service.search("transformer", null, "Power-Systems", "per-unit", "gate", 2019);
        service.search("", "P1", null, null, "APGCL", null);
        assertEquals(List.of("transformer:* power-systems/per-unit/GATE/2019", "null @P1 null/null/APGCL/null"), searched);
    }

    @Test
    void aPaperAloneWithNoWordsStillAsksNothing() {
        service.search("", "P2", null, null, null, null);
        assertTrue(searched.isEmpty());
    }

    @Test
    void badFiltersAreRefused() {
        assertThrows(BadRequestException.class, () -> service.search("x", null, "power systems", null, null, null));
        assertThrows(BadRequestException.class, () -> service.search("x", null, null, null, "GATE'--", null));
        assertThrows(BadRequestException.class, () -> service.search("x", null, null, null, null, 1700));
    }

    @Test
    void filterOptionsGroupYearsByExam() {
        SearchFilterOptions o = service.filters();
        assertEquals(1, o.subjects().size());
        assertEquals(List.of(new SearchFilterOptions.Exam("APGCL", List.of(2023)),
            new SearchFilterOptions.Exam("GATE", List.of(2019, 2021))), o.exams());
    }

    @Test
    void theSearchPageMayAskForMoreOfEachGroupUpToFifty() {
        service.search("transformer", null);
        service.search("transformer", null, null, null, null, null, 20);
        service.search("transformer", null, null, null, null, null, 500);
        service.search("transformer", null, null, null, null, null, 0);
        assertEquals(List.of(5, 20, 50, 1), perGroups);
    }
}
