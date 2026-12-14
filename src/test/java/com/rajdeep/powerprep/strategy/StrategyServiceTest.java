package com.rajdeep.powerprep.strategy;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.List;
import org.junit.jupiter.api.Test;

class StrategyServiceTest {

    @Test
    void countsEachPaperBySubjectOrGsPartAndSumsAreas() {
        var bySource = List.of(
            new StrategyRepository.SourceRow("APGCL-2023", "power-systems", "Power Systems", "", 15),
            new StrategyRepository.SourceRow("APGCL-2023", "electrical-machines", "Electrical Machines", "", 12),
            new StrategyRepository.SourceRow("APGCLGS-2023", "general-studies", "General Studies", "English", 25),
            new StrategyRepository.SourceRow("APGCLGS-2023", "general-studies", "General Studies", "GK", 11),
            new StrategyRepository.SourceRow("APGCLGS-2023", "general-studies", "General Studies", "", 1),
            new StrategyRepository.SourceRow("GATE-2005", "power-systems", "Power Systems", "", 40));
        var areas = List.of(
            new StrategyRepository.AreaRow("power-systems", "Power Systems", "", 300, 120),
            new StrategyRepository.AreaRow("general-studies", "General Studies", "GK", 56, 700),
            new StrategyRepository.AreaRow("general-studies", "General Studies", "Emotional intelligence", 42, 64));

        StrategyCoverage c = StrategyService.assemble(bySource, areas);

        assertEquals(6, c.papers().size());
        var p1 = c.papers().get(0);
        assertEquals("APGCL", p1.exam());
        assertEquals(1, p1.paper());
        assertEquals(27, p1.inPortal());
        assertEquals(List.of("power-systems", "electrical-machines"), p1.sections().stream().map(StrategyCoverage.Section::key).toList());
        var p2 = c.papers().get(1);
        assertEquals(37, p2.inPortal());
        assertEquals(List.of("English", "GK", "Other"), p2.sections().stream().map(StrategyCoverage.Section::key).toList());
        assertEquals(0, c.papers().get(2).inPortal());
        assertEquals(List.of(), c.papers().get(2).sections());

        assertEquals(List.of("Power Systems", "Emotional intelligence", "GK"), c.areas().stream().map(StrategyCoverage.Area::name).toList());
        var gk = c.areas().get(2);
        assertEquals(2, gk.paper());
        assertEquals(756, gk.questions());
        assertEquals(56, gk.pyq());
    }
}
