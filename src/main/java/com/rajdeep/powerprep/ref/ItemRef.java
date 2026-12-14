package com.rajdeep.powerprep.ref;

/**
 * What an item number points to, with what the site needs to show it and open it.
 *
 * <ul><li>{@code title}: the chapter or topic name, the test title, or for a question where it was asked
 * ("GATE EE 2005 Q1.7"; "Our question" for one we wrote).</li>
 * <li>{@code subject*}, {@code chapter*}, {@code topic*}: where it lives (null where it has no such place;
 * a whole-subject mock has no chapter).</li>
 * <li>{@code testCode}: the test's code, for a mock.</li>
 * <li>{@code inStudy}: a question that shows on its chapter page (a written past question). Our own mock
 * questions and unwritten past questions are only inside tests, so they cannot be opened on their own.</li></ul>
 */
public record ItemRef(String code, String kind, int num, String title,
                      String subjectSlug, String subjectName, String chapterSlug, String chapterName,
                      String topicSlug, String topicName, String testCode, boolean inStudy) {}
