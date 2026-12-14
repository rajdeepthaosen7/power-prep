package com.rajdeep.powerprep.bank;

import java.util.List;

/** What the Question bank's filters can offer: subjects with their chapters, exams with their papers. */
public record BankFilterOptions(List<Subject> subjects, List<Exam> exams) {
    public record Subject(String slug, String name, List<Chapter> chapters) {}

    public record Chapter(String slug, String name) {}

    public record Exam(String exam, List<Paper> papers) {}

    public record Paper(String code, int year) {}
}
