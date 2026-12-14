package com.rajdeep.powerprep.bank;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/**
 * The Question bank: every question we have touched, in one list, with its item number, tags and sources.
 * <ul><li>{@code GET /api/bank/questions} lists them, narrowed by {@code subject}, {@code chapter}, {@code exam},
 * {@code source}, {@code year}, {@code marks}, {@code status} (WRITTEN, LISTED, MISSING), {@code origin} (PYQ,
 * PRACTICE) and {@code q} (words, or an item number like Q482); {@code sort} is num, paper or subject;
 * {@code page} from 0, {@code size} up to 200.</li>
 * <li>{@code GET /api/bank/dashboard}: the numbers on top of the page.</li>
 * <li>{@code GET /api/bank/filters}: what the filters can offer.</li></ul>
 */
@RestController
@RequestMapping("/api/bank")
public class BankController {
    private final BankService bank;

    public BankController(BankService bank) { this.bank = bank; }

    @GetMapping("/questions")
    public BankPage questions(@RequestParam(required = false) String subject,
                              @RequestParam(required = false) String chapter,
                              @RequestParam(required = false) String exam,
                              @RequestParam(required = false) String source,
                              @RequestParam(required = false) Integer year,
                              @RequestParam(required = false) Double marks,
                              @RequestParam(required = false) String status,
                              @RequestParam(required = false) String origin,
                              @RequestParam(required = false) String q,
                              @RequestParam(required = false) String sort,
                              @RequestParam(defaultValue = "0") int page,
                              @RequestParam(required = false) Integer size) {
        return bank.questions(subject, chapter, exam, source, year, marks, status, origin, q, sort, page, size);
    }

    @GetMapping("/dashboard")
    public BankDashboard dashboard() {
        return bank.dashboard();
    }

    @GetMapping("/filters")
    public BankFilterOptions filters() {
        return bank.filters();
    }
}
