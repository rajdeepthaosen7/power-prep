package com.rajdeep.powerprep.search;

/**
 * The filter chips of a search, like GitLab's: each one narrows the results and may be used with no words at all.
 *
 * <ul><li>{@code scope}: P1 (Paper I), P2 (Paper II, GS) or MATHS.</li>
 * <li>{@code subject} and {@code chapter}: slugs, for "in this subject" and "in this chapter".</li>
 * <li>{@code exam} and {@code year}: the paper a past question was asked in ("GATE", 2019). Only questions carry
 * these, so either one leaves only questions.</li></ul>
 * Null means not filtered.
 */
public record SearchFilters(String scope, String subject, String chapter, String exam, Integer year) {
    public static final SearchFilters NONE = new SearchFilters(null, null, null, null, null);

    /** Whether a filter beyond the paper is set, so that a search with no words still has something to list. */
    public boolean narrows() {
        return subject != null || chapter != null || exam != null || year != null;
    }
}
