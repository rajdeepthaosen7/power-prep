package com.rajdeep.powerprep.search;

import java.util.List;

/**
 * What the search box can offer as filter chips, so it can spot them in what is typed: the subjects (with their
 * paper) and the exams past questions come from (with their years).
 */
public record SearchFilterOptions(List<Subject> subjects, List<Exam> exams) {
    public record Subject(String slug, String name, String scope) {}

    public record Exam(String exam, List<Integer> years) {}
}
