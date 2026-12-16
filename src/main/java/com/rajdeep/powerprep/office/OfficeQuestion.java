package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.question.TopicLink;
import com.rajdeep.powerprep.study.StudyQuestion;
import java.util.Map;

/**
 * The next random question of the Office tab, shown fresh (no earlier attempt, no answer) so it can simply be solved.
 * {@code question} is null when nothing matches. {@code left} = questions of this choice not tried yet, {@code total}
 * = all of them. {@code topic} says where the question is taught.
 */
public record OfficeQuestion(StudyQuestion question, String kind, TopicLink topic, Map<String, String> figures,
                             long left, long total) {}
