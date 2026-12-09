package com.rajdeep.powerprep.common.timing;

import java.util.Locale;

/**
 * Time spent on one API request, split into the part waiting for a database connection,
 * the part using it (queries and the round trips to Neon) and everything else.
 * One instance lives on the request thread; Hikari reports into it (see {@link TimingMetrics}).
 */
public final class RequestTiming {
    private static final ThreadLocal<RequestTiming> CURRENT = new ThreadLocal<>();

    private long waitNanos;
    private long usedMillis;
    private int uses;

    static RequestTiming start() {
        RequestTiming t = new RequestTiming();
        CURRENT.set(t);
        return t;
    }

    static void end() { CURRENT.remove(); }

    /** Wraps work that runs on another thread, so its database time still counts for this request. */
    public static <T> java.util.function.Supplier<T> carry(java.util.function.Supplier<T> work) {
        RequestTiming t = CURRENT.get();
        return () -> {
            RequestTiming before = CURRENT.get();
            if (t != null) CURRENT.set(t);
            try { return work.get(); } finally { if (before == null) CURRENT.remove(); else CURRENT.set(before); }
        };
    }

    static RequestTiming current() { return CURRENT.get(); }

    synchronized void addWait(long nanos) { waitNanos += nanos; }

    synchronized void addUsed(long millis) { usedMillis += millis; uses++; }

    /** Value of the Server-Timing header, e.g. {@code db;dur=12.0;desc="3 uses", conn;dur=0.4, app;dur=5.1, total;dur=17.5}. */
    public synchronized String header(long totalNanos) {
        double total = totalNanos / 1_000_000.0;
        double wait = waitNanos / 1_000_000.0;
        double db = usedMillis;
        double app = Math.max(0, total - wait - db);
        return String.format(Locale.ROOT,
                "db;dur=%.1f;desc=\"%d connection uses\", conn;dur=%.1f;desc=\"wait for a connection (includes opening a new one)\", app;dur=%.1f, total;dur=%.1f",
                db, uses, wait, app, total);
    }
}
