package com.rajdeep.powerprep.bank;

import java.util.List;

/**
 * What the Question bank list is narrowed by. Null means not filtered.
 *
 * <ul><li>{@code subject}, {@code chapter}: slugs.</li>
 * <li>{@code exam} ("GATE", "APGCL"), {@code source} (a paper code like "GATE-2005"), {@code year}: the papers a
 * question was asked in.</li>
 * <li>{@code marks}: 1, 1.5 or 2, as the question carries in any of its papers.</li>
 * <li>{@code status}: WRITTEN (text and answer in the portal), LISTED (a row with a topic and no text yet) or MISSING
 * (a question of a paper with no row at all).</li>
 * <li>{@code origin}: PYQ (asked in a paper) or PRACTICE (our own).</li>
 * <li>{@code num}: an item number (Q482); {@code words}: words that must all be in the question, its topic or
 * chapter (already escaped for LIKE).</li></ul>
 */
public record BankFilters(String subject, String chapter, String exam, String source, Integer year, Double marks,
                          String status, String origin, Integer num, List<String> words) {
    public static final BankFilters NONE = new BankFilters(null, null, null, null, null, null, null, null, null, List.of());
}
