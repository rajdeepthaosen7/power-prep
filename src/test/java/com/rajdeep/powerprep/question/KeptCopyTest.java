package com.rajdeep.powerprep.question;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.List;
import org.junit.jupiter.api.Test;

class KeptCopyTest {

    @Test
    void lettersFollowTheOptionToTheKeptCopy() {
        KeptCopy kept = new KeptCopy(7, "CDBA");
        assertEquals(List.of("C"), kept.lettersOf(List.of("A")));
        assertEquals(List.of("A", "B"), kept.lettersOf(List.of("d", " C")));
    }

    @Test
    void anOptionOnlyTheDroppedCopyHadIsLeftOut() {
        assertEquals(List.of(), new KeptCopy(7, "BA-D").lettersOf(List.of("C")));
        assertEquals(List.of(), new KeptCopy(7, "ABCD").lettersOf(null));
    }
}
