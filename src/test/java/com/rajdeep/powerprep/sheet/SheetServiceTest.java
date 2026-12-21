package com.rajdeep.powerprep.sheet;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.List;
import org.junit.jupiter.api.Test;

class SheetServiceTest {

    @Test
    void takesOnlyFormulaRememberAndWatchoutBoxes() {
        String md = """
                Some text.

                ```formula
                $$P = VI$$
                ```

                ```example Find P
                :::given V = 2
                ```

                ```remember Key idea
                Line one
                Line two
                ```
                ```watchout
                Not this
                ```""";
        List<FactSheet.Box> boxes = SheetController.SheetService.boxes(md, "T");
        assertEquals(3, boxes.size());
        assertEquals("formula", boxes.get(0).kind());
        assertEquals("$$P = VI$$", boxes.get(0).body());
        assertEquals("Key idea", boxes.get(1).meta());
        assertEquals("Line one\nLine two", boxes.get(1).body());
        assertEquals("watchout", boxes.get(2).kind());
    }
}
