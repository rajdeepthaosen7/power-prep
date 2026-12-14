package com.rajdeep.powerprep.search;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.ref.ItemKind;
import com.rajdeep.powerprep.ref.ItemRef;
import com.rajdeep.powerprep.ref.RefCode;
import com.rajdeep.powerprep.ref.RefService;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import org.springframework.stereotype.Service;

/**
 * The site's search box. Finds chapters and topics, notes, questions and mocks by their words, best first, and
 * jumps straight to an item when an item number (Q482) or a paper code (GATE 2005 Q1.7) is typed. Small spelling
 * slips are put right ("tranformer" finds "transformer").
 */
@Service
public class SearchService {
    /** Most rows of each group in one answer. */
    public static final int PER_GROUP = 5;
    /** Wrap the matched words in titles and snippets: the site shows them in bold. Never in the site's own text. */
    public static final String MARK_START = "";
    public static final String MARK_END = "";
    public static final Set<String> SCOPES = Set.of("P1", "P2", "MATHS");

    /** Words shorter than this, or with a digit, are searched as typed, never corrected. */
    static final int MIN_CORRECT = 4;

    private final SearchRepository search;
    private final RefService refs;

    public SearchService(SearchRepository search, RefService refs) {
        this.search = search;
        this.refs = refs;
    }

    public SearchResult search(String raw, String scopeRaw) {
        String scope = scope(scopeRaw);
        SearchQuery q = SearchQuery.of(raw);
        List<ItemRef> jumps = jumps(q);
        if (q.isEmpty()) return SearchResult.empty(q.text(), jumps);

        List<String> words = new ArrayList<>(q.words());
        boolean corrected = false;
        List<SearchRepository.WordState> states = search.words(words);
        for (int i = 0; i < words.size() && i < states.size(); i++) {
            SearchRepository.WordState s = states.get(i);
            boolean last = i == words.size() - 1;
            if (s.known() || (last && s.startOfKnown()) || !correctable(s.word())) continue;
            String near = search.nearest(s.word());
            if (near != null && !near.equals(s.word())) {
                words.set(i, near);
                corrected = true;
            }
        }

        Map<String, List<SearchHit>> groups = new HashMap<>();
        Map<String, Integer> totals = new HashMap<>();
        for (SearchRepository.Row r : search.search(SearchQuery.tsquery(words, q.paperCode().isEmpty()), scope, PER_GROUP)) {
            groups.computeIfAbsent(r.grp(), g -> new ArrayList<>()).add(r.hit());
            totals.put(r.grp(), r.total());
        }
        return new SearchResult(q.text(), corrected ? String.join(" ", words) : null, jumps,
            groups.getOrDefault("PAGE", List.of()), groups.getOrDefault("NOTE", List.of()),
            groups.getOrDefault("QUESTION", List.of()), groups.getOrDefault("MOCK", List.of()),
            new SearchResult.Counts(totals.getOrDefault("PAGE", 0), totals.getOrDefault("NOTE", 0),
                totals.getOrDefault("QUESTION", 0), totals.getOrDefault("MOCK", 0)));
    }

    /** Every chapter, topic and mock by name, for the site to match while the person types, before any search. */
    public List<SearchName> names() {
        return search.names();
    }

    private List<ItemRef> jumps(SearchQuery q) {
        Optional<RefCode> code = RefCode.parse(q.text());
        if (code.isPresent()) return refs.many(List.of(code.get()));
        return q.paperCode()
            .map(p -> search.paperQuestions(p).stream().map(n -> new RefCode(ItemKind.QUESTION, n)).toList())
            .filter(l -> !l.isEmpty())
            .map(refs::many)
            .orElse(List.of());
    }

    private static boolean correctable(String word) {
        return word.length() >= MIN_CORRECT && word.chars().noneMatch(Character::isDigit);
    }

    private static String scope(String raw) {
        if (raw == null || raw.isBlank()) return null;
        String s = raw.strip().toUpperCase(Locale.ROOT);
        if (!SCOPES.contains(s)) throw new BadRequestException("scope must be P1, P2 or MATHS");
        return s;
    }
}
