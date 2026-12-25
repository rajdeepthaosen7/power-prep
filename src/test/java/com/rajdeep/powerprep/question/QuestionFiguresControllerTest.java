package com.rajdeep.powerprep.question;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.lang.reflect.Proxy;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import org.junit.jupiter.api.Test;

class QuestionFiguresControllerTest {
    @Test
    void givesTheQuestionPicturesWithoutThoseOfTheSolution() {
        QuestionBank bank = (QuestionBank) Proxy.newProxyInstance(getClass().getClassLoader(), new Class<?>[] {QuestionBank.class},
            (p, m, args) -> new HashMap<>(Map.of("q-gate2008-08", "<svg/>", "sol-gate2008-08", "<svg/>")));
        assertEquals(Set.of("q-gate2008-08"), new QuestionFiguresController(bank).figures(List.of(1, 2)).keySet());
    }
}
