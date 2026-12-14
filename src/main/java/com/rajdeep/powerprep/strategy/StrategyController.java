package com.rajdeep.powerprep.strategy;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/** The Strategy page's live numbers (the page's text is in the web app). */
@RestController
@RequestMapping("/api/strategy")
public class StrategyController {
    private final StrategyService strategy;

    public StrategyController(StrategyService strategy) { this.strategy = strategy; }

    @GetMapping("/coverage")
    public StrategyCoverage coverage() {
        return strategy.coverage();
    }
}
