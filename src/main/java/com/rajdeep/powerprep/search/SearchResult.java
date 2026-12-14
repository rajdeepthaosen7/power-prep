package com.rajdeep.powerprep.search;

import com.rajdeep.powerprep.ref.ItemRef;
import java.util.List;

/**
 * What a search finds.
 *
 * <ul><li>{@code corrected}: the words actually searched when a spelling slip was put right ("transformer" for
 * "tranformer"); null when the words were searched as typed.</li>
 * <li>{@code jumps}: items the words name directly: an item number like Q482, or a paper code like
 * "GATE 2005 Q1.7" or "APGCL 2023 Q36" (several when a paper has sets). Empty when the words are not a code.</li>
 * <li>{@code pages}, {@code notes}, {@code questions}, {@code mocks}: the groups, best first, at most
 * {@link SearchService#PER_GROUP} each. Pages are chapters and topics; the site adds its own pages (Progress and
 * so on) itself.</li></ul>
 */
public record SearchResult(String q, String corrected, List<ItemRef> jumps,
                           List<SearchHit> pages, List<SearchHit> notes, List<SearchHit> questions,
                           List<SearchHit> mocks) {
    static SearchResult empty(String q, List<ItemRef> jumps) {
        return new SearchResult(q, null, jumps, List.of(), List.of(), List.of(), List.of());
    }
}
