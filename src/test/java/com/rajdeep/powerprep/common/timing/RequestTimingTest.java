package com.rajdeep.powerprep.common.timing;

import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

class RequestTimingTest {
    @Test
    void splitsTotalIntoDbWaitAndApp() {
        RequestTiming t = RequestTiming.start();
        try {
            t.addUsed(40);
            t.addUsed(60);
            t.addWait(5_000_000);
            t.addCreated(4);
            String h = t.header(200_000_000L);
            assertTrue(h.contains("db;dur=100.0;desc=\"2 connection uses\""), h);
            assertTrue(h.contains("conn;dur=5.0"), h);
            assertTrue(h.contains("app;dur=95.0"), h);
            assertTrue(h.contains("total;dur=200.0"), h);
        } finally {
            RequestTiming.end();
        }
        assertNull(RequestTiming.current());
    }

    @Test
    void appTimeNeverGoesBelowZero() {
        RequestTiming t = RequestTiming.start();
        try {
            t.addUsed(50);
            assertTrue(t.header(10_000_000L).contains("app;dur=0.0"));
        } finally {
            RequestTiming.end();
        }
    }

    @Test
    void metricsTrackerFeedsTheCurrentRequest() {
        RequestTiming t = RequestTiming.start();
        try {
            var tracker = new TimingMetrics().create("pool", null);
            tracker.recordConnectionUsageMillis(30);
            tracker.recordConnectionAcquiredNanos(2_000_000);
            assertTrue(t.header(100_000_000L).contains("db;dur=30.0;desc=\"1 connection uses\""));
        } finally {
            RequestTiming.end();
        }
        // no request running: must not fail
        new TimingMetrics().create("pool", null).recordConnectionUsageMillis(5);
    }
}
