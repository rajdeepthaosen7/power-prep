package com.rajdeep.powerprep.common.timing;

import com.zaxxer.hikari.metrics.IMetricsTracker;
import com.zaxxer.hikari.metrics.MetricsTrackerFactory;
import com.zaxxer.hikari.metrics.PoolStats;

/** Hikari calls this on the thread that uses the connection, so it can add to that request's timing. */
public final class TimingMetrics implements MetricsTrackerFactory {
    @Override
    public IMetricsTracker create(String poolName, PoolStats poolStats) {
        return new IMetricsTracker() {
            @Override
            public void recordConnectionAcquiredNanos(long nanos) {
                RequestTiming t = RequestTiming.current();
                if (t != null) t.addWait(nanos);
            }

            @Override
            public void recordConnectionUsageMillis(long millis) {
                RequestTiming t = RequestTiming.current();
                if (t != null) t.addUsed(millis);
            }

            @Override
            public void recordConnectionCreatedMillis(long millis) {
                RequestTiming t = RequestTiming.current();
                if (t != null) t.addCreated(millis);
            }

            @Override
            public void recordConnectionTimeout() { }
        };
    }
}
