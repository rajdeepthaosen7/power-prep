package com.rajdeep.powerprep.mentor;

/**
 * How one chapter stands, from the user's own answers. {@code tried}: questions answered for the first time in the last weeks; the first
 * answer is the one that shows what was known, as a later one can come from the solution just read. {@code known}: right then and not a
 * guess; {@code guessed}: right then, but marked as a guess or not known. {@code open}: mistakes in Level 1 now (wrong, guessed or left
 * blank in a timed mock), {@code openBlank} of them left blank. {@code subject}: the part (English, GK, ...) for Paper II.
 */
public record ChapterRecord(String subjectSlug, String subject, String chapterSlug, String chapter, int tried, int known, int guessed,
                            int open, int openBlank) {}
