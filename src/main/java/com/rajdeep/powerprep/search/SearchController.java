package com.rajdeep.powerprep.search;

import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/**
 * {@code GET /api/search?q=transformer&scope=P1} searches (scope P1, P2 or MATHS, or none for all), and may be
 * narrowed by {@code subject} and {@code chapter} (slugs) and {@code exam} and {@code year} (past questions only);
 * {@code limit} (1 to 50, default 5) is how many of each group to return, for the search page;
 * {@code GET /api/search/names} lists chapters, topics and mocks by name for matching as the person types;
 * {@code GET /api/search/filters} lists the subjects and exams the search box can offer as filter chips.
 */
@RestController
@RequestMapping("/api/search")
public class SearchController {
    private final SearchService search;

    public SearchController(SearchService search) { this.search = search; }

    @GetMapping
    public SearchResult search(@RequestParam(defaultValue = "") String q,
                               @RequestParam(required = false) String scope,
                               @RequestParam(required = false) String subject,
                               @RequestParam(required = false) String chapter,
                               @RequestParam(required = false) String exam,
                               @RequestParam(required = false) Integer year,
                               @RequestParam(required = false) Integer limit) {
        return search.search(q, scope, subject, chapter, exam, year, limit);
    }

    @GetMapping("/filters")
    public SearchFilterOptions filters() {
        return search.filters();
    }

    @GetMapping("/names")
    public List<SearchName> names() {
        return search.names();
    }
}
