package com.rajdeep.powerprep.mocktest;

import java.math.BigDecimal;

/** The score of one section of a test ({@code test_question.section}), marked like the whole test. */
public record SectionScore(String name, int total, int correct, int wrong, int skipped, BigDecimal score, BigDecimal maxScore) {}
