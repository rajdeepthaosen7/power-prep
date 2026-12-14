package com.rajdeep.powerprep.search;

import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/**
 * {@code GET /api/search?q=transformer&scope=P1} searches (scope P1, P2 or MATHS, or none for all);
 * {@code GET /api/search/names} lists chapters, topics and mocks by name for matching as the person types.
 */
@RestController
@RequestMapping("/api/search")
public class SearchController {
    private final SearchService search;

    public SearchController(SearchService search) { this.search = search; }

    @GetMapping
    public SearchResult search(@RequestParam(defaultValue = "") String q,
                               @RequestParam(required = false) String scope) {
        return search.search(q, scope);
    }

    @GetMapping("/names")
    public List<SearchName> names() {
        return search.names();
    }
}
