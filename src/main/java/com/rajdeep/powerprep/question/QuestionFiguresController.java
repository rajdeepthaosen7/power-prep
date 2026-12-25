package com.rajdeep.powerprep.question;

import java.util.List;
import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/** The pictures of a plain list of questions (a topic's list, a cell of the PYQ table), whose rows carry only the text. */
@RestController
public class QuestionFiguresController {
    private final QuestionBank bank;

    public QuestionFiguresController(QuestionBank bank) { this.bank = bank; }

    /** SVG by key ("q-gate2008-08"); the pictures of the solutions stay out, as the lists show no solution. */
    @GetMapping("/api/question-figures")
    public Map<String, String> figures(@RequestParam List<Integer> ids) {
        Map<String, String> figures = bank.figuresOfQuestions(ids);
        figures.keySet().removeIf(k -> k.startsWith("sol-"));
        return figures;
    }
}
