package com.rajdeep.powerprep.board;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.Optional;
import org.junit.jupiter.api.Test;

class TaskListTest {
    private static final String PLAN = "Plan for today\n\n- [ ] Transformers\n- [x] Protection\n  - [ ] Relays\n1. [ ] Mock\n> - [X] Quoted\n\nEnd";

    @Test
    void countsBoxesAndTicks() {
        assertEquals(new TaskList.Count(5, 2), TaskList.count(PLAN));
        assertEquals(new TaskList.Count(0, 0), TaskList.count(null));
        assertEquals(new TaskList.Count(0, 0), TaskList.count("- plain\n[ ] no bullet\n- [ ]\n- [y] x\n-[ ] x\ntext - [ ] x"));
    }

    @Test
    void leavesOutCodeBlocks() {
        assertEquals(new TaskList.Count(1, 0), TaskList.count("```\n- [ ] code\n```\n- [ ] real"));
        assertEquals(new TaskList.Count(0, 0), TaskList.count("~~~\n- [ ] code\n```\n- [ ] still code"));
        assertEquals(new TaskList.Count(1, 1), TaskList.count("```not a block```\n- [x] real"));
    }

    @Test
    void ticksOnlyThatLine() {
        assertEquals(Optional.of(PLAN.replace("- [ ] Transformers", "- [x] Transformers")), TaskList.set(PLAN, 3, "- [ ] Transformers", true));
        assertEquals(Optional.of(PLAN.replace("[X]", "[ ]")), TaskList.set(PLAN, 7, "> - [X] Quoted", false));
        // already as asked: nothing changes, not even a capital X
        assertEquals(Optional.of(PLAN), TaskList.set(PLAN, 7, "> - [ ] Quoted", true));
    }

    @Test
    void twoTicksFromTheSamePageBothStay() {
        String one = TaskList.set(PLAN, 3, "- [ ] Transformers", true).orElseThrow();
        String two = TaskList.set(one, 5, "  - [ ] Relays", true).orElseThrow();
        assertEquals(new TaskList.Count(5, 4), TaskList.count(two));
    }

    @Test
    void findsABoxThatMovedAndRefusesOneThatIsGone() {
        String moved = "New first line\n" + PLAN;
        assertEquals(Optional.of(moved.replace("[ ] Mock", "[x] Mock")), TaskList.set(moved, 6, "1. [ ] Mock", true));
        assertTrue(TaskList.set(PLAN, 3, "- [ ] Something else", true).isEmpty());
        assertTrue(TaskList.set("- [ ] a\n- [ ] a", 9, "- [ ] a", true).isEmpty());
        assertEquals(Optional.of("- [ ] a\n- [x] a"), TaskList.set("- [ ] a\n- [ ] a", 2, "- [ ] a", true));
    }

    @Test
    void keepsEveryOtherCharacter() {
        assertEquals(Optional.of("- [x] a \r\n\r\n\n"), TaskList.set("- [ ] a \r\n\r\n\n", 1, "- [ ] a ", true));
        assertTrue(TaskList.set(null, 1, "- [ ] a", true).isEmpty());
    }
}
