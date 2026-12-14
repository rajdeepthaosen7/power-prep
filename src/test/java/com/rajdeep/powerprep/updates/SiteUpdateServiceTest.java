package com.rajdeep.powerprep.updates;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.time.Instant;
import java.util.List;
import org.junit.jupiter.api.Test;

class SiteUpdateServiceTest {

    @Test
    void putsLinesAndLinksUnderTheirUpdateInOrderAndCountsUnseen() {
        var t = Instant.parse("2026-12-14T05:30:00Z");
        var updates = List.of(
            new SiteUpdateRepository.UpdateRow("2026-12-14-b", t, "B", false),
            new SiteUpdateRepository.UpdateRow("2026-12-13-a", t.minusSeconds(86400), "A", true));
        var lines = List.of(
            new SiteUpdateRepository.LineRow("2026-12-13-a", "a1"),
            new SiteUpdateRepository.LineRow("2026-12-14-b", "b1"),
            new SiteUpdateRepository.LineRow("2026-12-14-b", "b2"));
        var links = List.of(new SiteUpdateRepository.LinkRow("2026-12-14-b", "chapter", "Ch 1. X", "Power Systems", "/study/power-systems/c/x"));

        SiteUpdates s = SiteUpdateService.assemble(updates, lines, links);

        assertEquals(1, s.unseen());
        assertEquals(List.of("2026-12-14-b", "2026-12-13-a"), s.items().stream().map(SiteUpdates.Item::key).toList());
        assertEquals(List.of("b1", "b2"), s.items().get(0).lines());
        assertEquals("/study/power-systems/c/x", s.items().get(0).links().getFirst().href());
        assertEquals(List.of(), s.items().get(1).links());
    }
}
