package com.rajdeep.powerprep.ref;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class RefCodeTest {

    @Test
    void readsEveryKindInAnyCase() {
        assertEquals(Optional.of(new RefCode(ItemKind.CHAPTER, 14)), RefCode.parse("C14"));
        assertEquals(Optional.of(new RefCode(ItemKind.TOPIC, 57)), RefCode.parse("t57"));
        assertEquals(Optional.of(new RefCode(ItemKind.QUESTION, 482)), RefCode.parse(" Q 482 "));
        assertEquals(Optional.of(new RefCode(ItemKind.MOCK, 8)), RefCode.parse("m8"));
        assertEquals("Q482", RefCode.parse("q482").orElseThrow().code());
    }

    @Test
    void rejectsWhatIsNotACode() {
        for (String s : new String[] {null, "", "Q", "482", "X12", "Q0", "Q-3", "Q12a", "#12", "Q99999999999"}) {
            assertTrue(RefCode.parse(s).isEmpty(), s);
        }
    }

    @Test
    void listKeepsOrderDropsRepeatsAndJunkAndStopsAtMax() {
        assertEquals(List.of(new RefCode(ItemKind.QUESTION, 1), new RefCode(ItemKind.CHAPTER, 2)),
            List.copyOf(RefCode.parseList("Q1, junk, C2, q1", 10)));
        assertEquals(2, RefCode.parseList("Q1,Q2,Q3", 2).size());
        assertTrue(RefCode.parseList(null, 5).isEmpty());
    }
}
