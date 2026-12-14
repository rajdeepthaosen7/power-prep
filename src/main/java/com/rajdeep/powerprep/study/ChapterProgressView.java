package com.rajdeep.powerprep.study;

import java.math.BigDecimal;

/**
 * One chapter on the Study overview: is it written (notes), how many of its exam questions the user has solved,
 * whether it is marked studied and how many of the 3 revisions are done, and the best Mixed-mock score (percent).
 */
public record ChapterProgressView(String subjectSlug, int id, Integer num, String slug, String name, int sortOrder, long notes,
                                  long ready, long attempted, boolean studied, int revisions, BigDecimal mixedBestPct) {}
