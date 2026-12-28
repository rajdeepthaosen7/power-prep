package com.rajdeep.powerprep.pyq;

import com.fasterxml.jackson.annotation.JsonInclude;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;

/**
 * Every GATE EE past question and where the user stands with it (owner, 28 Dec 2026: "maintain a master PYQ tracking sheet").
 * {@code sealedYears}: papers kept unseen for now, so left out.
 */
public record PyqTracker(List<Row> rows, List<Chapter> chapters, List<Integer> sealedYears) {
    /** The names behind the slugs of the rows, in study order. */
    public record Chapter(String subject, String subjectName, String chapter, String name) {}

    /**
     * One question of one paper ({@code paper} "2014 S2", {@code q} "GA3"). {@code mock}: the growing mock it is in, or null.
     * {@code correct}, {@code selfMark}, {@code lastAt}: the latest answer, null when never answered. {@code blank}: left blank in a timed
     * mock after that. {@code level}: 1 or 2 while it is among the mistakes.
     */
    @JsonInclude(JsonInclude.Include.NON_NULL)   // 2,300 rows: what is empty is not sent
    public record Row(Integer num, int year, String paper, String q, BigDecimal marks, String type, String subject, String chapter,
                      Integer mock, long tries, Boolean correct, String selfMark, Instant lastAt, boolean blank, Integer level) {}
}
