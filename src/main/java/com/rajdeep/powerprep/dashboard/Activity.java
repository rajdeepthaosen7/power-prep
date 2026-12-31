package com.rajdeep.powerprep.dashboard;

import com.rajdeep.powerprep.question.SourceView;
import java.time.Instant;
import java.time.LocalDate;
import java.util.List;

/**
 * One day of the activity calendar (owner, 30 Dec 2026, a history like GitLab's): every answer given that day, the latest first. A question
 * answered twice is there twice. The mocks of the day are not repeated here: each answer names its try ({@code tryId}), and the
 * tries with their scores are in the mock report.
 */
public record Activity(LocalDate date, List<Answer> answers) {

    /** {@code subject} is the part (English, GK, ...) for Paper II; {@code stem}: the start of the question's text. */
    record Row(long id, Instant at, int questionId, Integer num, String subject, String chapter, String stem, boolean correct,
               String selfMark, String mode, Long tryId, String tryTitle, Integer timeMs) {}

    /** {@code source}: where it was asked first of all; null for our own questions. */
    public record Answer(@com.fasterxml.jackson.annotation.JsonUnwrapped Row row, SourceView source) {}
}
