package com.rajdeep.powerprep.study;

/** {@code num}: the chapter's fixed number (shown as C14); never changes. {@code part}: the named part of the paper the chapter belongs to (Paper II GS: English, Aptitude and reasoning, ...); null if none. */
public record ChapterRow(int id, Integer num, String slug, String name, String description, int sortOrder, String subjectName, String part) {}
