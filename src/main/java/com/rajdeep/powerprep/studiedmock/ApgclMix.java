package com.rajdeep.powerprep.studiedmock;

import java.util.ArrayList;
import java.util.List;

/**
 * What APGCL 2023 Paper I asked, counted question by question (content/analysis/apsc-2023-sources.csv for the source,
 * question.difficulty for the level): 43 questions from GATE EE 1992-2006, 33 from GATE EE 2007 on and 24 from other
 * sources; 79 easy, 20 medium, 1 hard. The full mock copies this table cell by cell, in the paper's subject order.
 */
final class ApgclMix {
    /** Where a question comes from. A question of both GATE and a state paper counts as GATE, by its first GATE year. */
    enum Origin { OLD_GATE, NEW_GATE, APSC }

    /** {@code easy} / {@code medium} / {@code hard} questions of one subject from one origin. */
    record Cell(String subject, Origin origin, int easy, int medium, int hard) {
        int total() { return easy + medium + hard; }
    }

    /** The sources outside GATE were fact banks and other JE/AE exams; the past APSC papers stand in for them. */
    static final List<Cell> CELLS = List.of(
        new Cell("electric-circuits", Origin.OLD_GATE, 1, 1, 0),
        new Cell("electric-circuits", Origin.NEW_GATE, 3, 0, 0),
        new Cell("electric-circuits", Origin.APSC, 1, 1, 0),
        new Cell("signals-systems", Origin.OLD_GATE, 2, 1, 0),
        new Cell("signals-systems", Origin.NEW_GATE, 1, 1, 0),
        new Cell("signals-systems", Origin.APSC, 5, 2, 0),
        new Cell("electrical-machines", Origin.OLD_GATE, 4, 2, 0),
        new Cell("electrical-machines", Origin.APSC, 9, 0, 0),
        new Cell("power-systems", Origin.OLD_GATE, 8, 0, 0),
        new Cell("power-systems", Origin.NEW_GATE, 5, 1, 0),
        new Cell("power-systems", Origin.APSC, 3, 0, 0),
        new Cell("control-systems", Origin.OLD_GATE, 4, 2, 0),
        new Cell("control-systems", Origin.NEW_GATE, 3, 3, 0),
        new Cell("control-systems", Origin.APSC, 1, 0, 0),
        new Cell("measurements", Origin.OLD_GATE, 5, 1, 1),
        new Cell("measurements", Origin.NEW_GATE, 3, 0, 0),
        new Cell("analog-digital", Origin.OLD_GATE, 3, 2, 0),
        new Cell("analog-digital", Origin.NEW_GATE, 4, 0, 0),
        new Cell("8085-microprocessor", Origin.OLD_GATE, 2, 0, 0),
        new Cell("power-electronics", Origin.OLD_GATE, 2, 0, 0),
        new Cell("power-electronics", Origin.NEW_GATE, 5, 2, 0),
        new Cell("power-electronics", Origin.APSC, 2, 0, 0),
        new Cell("electromagnetic-fields", Origin.OLD_GATE, 2, 0, 0),
        new Cell("electromagnetic-fields", Origin.NEW_GATE, 1, 1, 0));

    private ApgclMix() {}

    /**
     * Half the paper: 50 questions, every second place of the table. {@code second}: the other 50, so that two half mocks
     * together have the mix of the whole paper.
     */
    static List<Cell> half(boolean second) {
        List<Cell> out = new ArrayList<>();
        int[] place = {second ? 1 : 0};
        for (Cell c : CELLS)
            out.add(new Cell(c.subject(), c.origin(), everySecond(place, c.easy()), everySecond(place, c.medium()), everySecond(place, c.hard())));
        return out;
    }

    private static int everySecond(int[] place, int n) {
        int before = place[0] / 2;
        place[0] += n;
        return place[0] / 2 - before;
    }
}
