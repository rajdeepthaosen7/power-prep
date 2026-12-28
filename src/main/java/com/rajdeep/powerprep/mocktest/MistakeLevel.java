package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.mistakes.RetestRule;

/**
 * Where a question stands in the mistakes now: {@code level} 1 or 2, null when cleared. {@code due}: can be solved today (Level 2
 * opens the day after it was right). A question that never went wrong has no MistakeLevel.
 */
public record MistakeLevel(Integer level, boolean due) {
    static MistakeLevel of(long sureDays, boolean due) { return new MistakeLevel(RetestRule.level(sureDays), due); }
}
