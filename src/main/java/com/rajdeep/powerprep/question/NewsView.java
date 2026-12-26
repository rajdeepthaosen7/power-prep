package com.rajdeep.powerprep.question;

/**
 * An old current-affairs question (owner, 26 Dec 2026): the year of its news, and {@code over} when it was only news of that
 * year, so the mocks made on press leave it out. Not over: the fact lasts (a "first in India", a scheme), so it can still come.
 */
public record NewsView(int year, boolean over) {
    static NewsView orNull(Integer year, boolean over) { return year == null ? null : new NewsView(year, over); }
}
