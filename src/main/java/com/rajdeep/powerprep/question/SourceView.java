package com.rajdeep.powerprep.question;

import java.math.BigDecimal;

/** Where a question was asked: paper code, exam, year, question number. */
public record SourceView(String code, String kind, String exam, Integer year, String setLabel, String qNo,
                         BigDecimal marks, boolean primary, String url) {

    /**
     * What a test shows while the question is still open: only where it was asked. The marks there are left out (owner,
     * 25 Dec 2026), and so is the link, which can lead to a page with the answer.
     */
    public SourceView paperOnly() { return new SourceView(code, kind, exam, year, setLabel, qNo, null, primary, null); }
}
