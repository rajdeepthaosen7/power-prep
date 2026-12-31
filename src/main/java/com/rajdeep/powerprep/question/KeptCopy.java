package com.rajdeep.powerprep.question;

import java.util.List;

/**
 * The copy that stays of a question that was in the portal twice. {@code letters} says where the options A, B, C, D of the dropped copy
 * stand in the kept one: "CABD" = A is C there, B is A; "-" = that option is not there. An answer to the old copy (from an offline page
 * saved before the join) is saved for the kept one.
 */
public record KeptCopy(int questionId, String letters) {
    /** The chosen options, as they are lettered in the kept copy. One that is not there is left out. */
    public List<String> lettersOf(List<String> chosen) {
        if (chosen == null) return List.of();
        return chosen.stream().filter(l -> l != null && !l.isBlank()).map(l -> {
            int i = l.trim().toUpperCase().charAt(0) - 'A';
            return i >= 0 && i < letters.length() ? letters.substring(i, i + 1) : l;
        }).filter(l -> !l.equals("-")).toList();
    }
}
