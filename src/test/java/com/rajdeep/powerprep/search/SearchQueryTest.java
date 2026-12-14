package com.rajdeep.powerprep.search;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class SearchQueryTest {

    @Test
    void keepsOnlyPlainWordsSoNothingTypedCanChangeTheQuery() {
        SearchQuery q = SearchQuery.of("  Transformer's EMF: (E = 4.44 f N Φ) & | ! :* ");
        assertEquals(List.of("transformer", "s", "emf", "e", "4", "44", "f", "n"), q.words());
        assertEquals("transformer & s & emf & e & 4 & 44 & f & n", SearchQuery.tsquery(q.words(), true));
    }

    @Test
    void emptyAndOverlongInput() {
        assertTrue(SearchQuery.of(null).isEmpty());
        assertTrue(SearchQuery.of("  ?? ").isEmpty());
        assertEquals(SearchQuery.MAX_LENGTH, SearchQuery.of("a".repeat(500)).text().length());
    }

    @Test
    void lastWordIsAPrefixUnlessItIsOneLetterOrAPaperCode() {
        assertEquals("induction & mot:*", SearchQuery.tsquery(List.of("induction", "mot"), true));
        assertEquals("motor & a", SearchQuery.tsquery(List.of("motor", "a"), true));
        assertEquals("gate & 2005 & q7", SearchQuery.tsquery(List.of("gate", "2005", "q7"), false));
    }

    @Test
    void readsPaperCodes() {
        assertEquals(Optional.of(new SearchQuery.PaperCode("GATE", 2005, "", "1.7")), SearchQuery.of("GATE 2005 Q1.7").paperCode());
        assertEquals(Optional.of(new SearchQuery.PaperCode("APGCL", 2023, "", "36")), SearchQuery.of("apgcl 2023 q36").paperCode());
        assertEquals(Optional.of(new SearchQuery.PaperCode("APDCLGS", 2023, "", "5")), SearchQuery.of("APDCL GS 2023 Q5").paperCode());
        assertEquals(Optional.of(new SearchQuery.PaperCode("GATE", 2015, "S2", "12")), SearchQuery.of("GATE EE 2015 S2 Q12").paperCode());
        assertEquals(Optional.of(new SearchQuery.PaperCode("GATE", 2015, "S1", "12")), SearchQuery.of("gate 2015 s1-q12").paperCode());
        assertTrue(SearchQuery.of("induction motor").paperCode().isEmpty());
        assertTrue(SearchQuery.of("GATE 1066 Q3").paperCode().isEmpty());
        assertTrue(SearchQuery.of("Q482").paperCode().isEmpty());
    }
}
