package com.rajdeep.powerprep.bank;

import java.util.List;

/**
 * One row of the Question bank. A written or listed question has its item number ({@code code} "Q482"); a MISSING one
 * (in a paper, not in the portal) has none, and its only source is the paper and question number it is missing from.
 * {@code tags} are made from the rest (subject, chapter, topic, exam and year, marks, answer type, origin, figure), so
 * the list can be searched and filtered by any of them. {@code why}/{@code reason} say why it is not written, when
 * it is not.
 */
public record BankQuestion(Integer num, String code, String status, String origin,
                           String subjectSlug, String subjectName, String chapterSlug, String chapterName,
                           String topicSlug, String topicName, String answerType, Integer difficulty,
                           boolean hasFigure, String summary, List<BankSource> sources, List<String> tags,
                           String why, String reason) {}
