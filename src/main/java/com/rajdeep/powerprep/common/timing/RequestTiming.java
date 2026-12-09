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
    private long createdMillis;
    private int uses;

    static RequestTiming start() {
        RequestTiming t = new RequestTiming();
        CURRENT.set(t);
        return t;
    }

    static void end() { CURRENT.remove(); }

    static RequestTiming current() { return CURRENT.get(); }

    void addWait(long nanos) { waitNanos += nanos; }

    void addUsed(long millis) { usedMillis += millis; uses++; }

    void addCreated(long millis) { createdMillis += millis; }

    /** Value of the Server-Timing header, e.g. {@code db;dur=12.0;desc="3 uses", conn;dur=0.4, app;dur=5.1, total;dur=17.5}. */
    public String header(long totalNanos) {
        double total = totalNanos / 1_000_000.0;
        double wait = waitNanos / 1_000_000.0;
        double db = usedMillis;
        double app = Math.max(0, total - wait - db);
        return String.format(Locale.ROOT,
                "db;dur=%.1f;desc=\"%d connection uses\", conn;dur=%.1f;desc=\"wait for a connection (%.0f ms of it opening a new one)\", app;dur=%.1f, total;dur=%.1f",
                db, uses, wait, (double) createdMillis, app, total);
    }
}
