package com.rajdeep.powerprep.search;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.ref.ItemKind;
import com.rajdeep.powerprep.ref.ItemRef;
import com.rajdeep.powerprep.ref.RefCode;
import com.rajdeep.powerprep.ref.RefService;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.Set;
import java.util.regex.Pattern;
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
    /** Most rows of each group the search page may ask for. */
    public static final int MAX_PER_GROUP = 50;
    /** Wrap the matched words in titles and snippets: the site shows them in bold. Never in the site's own text. */
    public static final String MARK_START = "";
    public static final String MARK_END = "";
    public static final Set<String> SCOPES = Set.of("P1", "P2", "MATHS");
    private static final Pattern SLUG = Pattern.compile("[a-z0-9][a-z0-9-]{0,79}");
    private static final Pattern EXAM = Pattern.compile("[A-Z]{2,12}");

    /** Words shorter than this, or with a digit, are searched as typed, never corrected. */
    static final int MIN_CORRECT = 4;

    private final SearchRepository search;
    private final RefService refs;

    public SearchService(SearchRepository search, RefService refs) {
        this.search = search;
        this.refs = refs;
    }

    public SearchResult search(String raw, String scopeRaw) {
        return search(raw, scopeRaw, null, null, null, null);
    }

    public SearchResult search(String raw, String scopeRaw, String subject, String chapter, String exam,
                               Integer year) {
        return search(raw, scopeRaw, subject, chapter, exam, year, null);
    }

    /** A search narrowed by filter chips; with no words, lists what the filters keep. */
    public SearchResult search(String raw, String scopeRaw, String subject, String chapter, String exam,
                               Integer year, Integer limit) {
        int per = limit == null ? PER_GROUP : Math.max(1, Math.min(MAX_PER_GROUP, limit));
        SearchFilters f = new SearchFilters(scope(scopeRaw), slug(subject, "subject"), slug(chapter, "chapter"),
            exam(exam), year(year));
        SearchQuery q = SearchQuery.of(raw);
        List<ItemRef> jumps = jumps(q);
        if (q.isEmpty()) return f.narrows() ? grouped(q.text(), null, null, jumps, f, per) : SearchResult.empty(q.text(), jumps);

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

        return grouped(q.text(), SearchQuery.tsquery(words, q.paperCode().isEmpty()),
            corrected ? String.join(" ", words) : null, jumps, f, per);
    }

    private SearchResult grouped(String text, String tsquery, String corrected, List<ItemRef> jumps, SearchFilters f,
                                 int per) {
        Map<String, List<SearchHit>> groups = new HashMap<>();
        Map<String, Integer> totals = new HashMap<>();
        for (SearchRepository.Row r : search.search(tsquery, f, per)) {
            groups.computeIfAbsent(r.grp(), g -> new ArrayList<>()).add(r.hit());
            totals.put(r.grp(), r.total());
        }
        return new SearchResult(text, corrected, jumps,
            groups.getOrDefault("PAGE", List.of()), groups.getOrDefault("NOTE", List.of()),
            groups.getOrDefault("QUESTION", List.of()), groups.getOrDefault("MOCK", List.of()),
            new SearchResult.Counts(totals.getOrDefault("PAGE", 0), totals.getOrDefault("NOTE", 0),
                totals.getOrDefault("QUESTION", 0), totals.getOrDefault("MOCK", 0)));
    }

    /** Every chapter, topic and mock by name, for the site to match while the person types, before any search. */
    public List<SearchName> names() {
        return search.names();
    }

    /** The subjects and exams the search box can offer as filter chips. */
    public SearchFilterOptions filters() {
        Map<String, List<Integer>> years = new LinkedHashMap<>();
        for (SearchRepository.ExamYear e : search.examYears()) {
            years.computeIfAbsent(e.exam(), k -> new ArrayList<>()).add(e.year());
        }
        return new SearchFilterOptions(search.subjects(),
            years.entrySet().stream().map(e -> new SearchFilterOptions.Exam(e.getKey(), List.copyOf(e.getValue()))).toList());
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

    private static String slug(String raw, String what) {
        if (raw == null || raw.isBlank()) return null;
        String s = raw.strip().toLowerCase(Locale.ROOT);
        if (!SLUG.matcher(s).matches()) throw new BadRequestException(what + " must be a slug like power-systems");
        return s;
    }

    private static String exam(String raw) {
        if (raw == null || raw.isBlank()) return null;
        String s = raw.strip().toUpperCase(Locale.ROOT);
        if (!EXAM.matcher(s).matches()) throw new BadRequestException("exam must be letters, like GATE or APGCL");
        return s;
    }

    private static Integer year(Integer year) {
        if (year == null) return null;
        if (year < 1980 || year > 2100) throw new BadRequestException("year must be between 1980 and 2100");
        return year;
    }

    private static String scope(String raw) {
        if (raw == null || raw.isBlank()) return null;
        String s = raw.strip().toUpperCase(Locale.ROOT);
        if (!SCOPES.contains(s)) throw new BadRequestException("scope must be P1, P2 or MATHS");
        return s;
    }
}
