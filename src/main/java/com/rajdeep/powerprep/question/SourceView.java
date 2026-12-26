package com.rajdeep.powerprep.question;

import java.math.BigDecimal;

/** Where a question was asked: paper code, exam, year, question number. {@code news}: set when it asks old current affairs. */
public record SourceView(String code, String kind, String exam, Integer year, String setLabel, String qNo,
                         BigDecimal marks, boolean primary, String url, NewsView news) {

    /**
     * What a test shows while the question is still open: only where it was asked. The marks there are left out (owner,
     * 25 Dec 2026), and so is the link, which can lead to a page with the answer. {@code withNews}: keep the old current
     * affairs mark, which says nothing about the answer; a mock (timed or not) leaves it out until it is submitted.
     */
    public SourceView paperOnly(boolean withNews) {
        return new SourceView(code, kind, exam, year, setLabel, qNo, null, primary, null, withNews ? news : null);
    }
}
