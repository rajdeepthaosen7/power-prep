package com.rajdeep.powerprep.common.concurrent;

import com.rajdeep.powerprep.common.timing.RequestTiming;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.function.Supplier;

/**
 * Runs independent database reads at the same time. The database is far from the server (about 100 ms a trip), so a
 * page that needs four reads waits for one trip instead of four. Reads only: no transactions span the threads.
 * Database time on the worker threads still counts in the request's Server-Timing header.
 * The Lambda pool allows 5 connections (application-lambda.properties); keep a request at 4 parallel reads or fewer.
 */
public final class ParallelReads {
    private static final ExecutorService READS = Executors.newCachedThreadPool(r -> {
        Thread t = new Thread(r, "parallel-read");
        t.setDaemon(true);
        return t;
    });

    private ParallelReads() {}

    public static <T> CompletableFuture<T> start(Supplier<T> read) {
        return CompletableFuture.supplyAsync(RequestTiming.carry(read), READS);
    }

    /** Waits for a read; a failure is thrown as the original exception, as if it had run on this thread. */
    public static <T> T await(CompletableFuture<T> f) {
        try {
            return f.join();
        } catch (CompletionException e) {
            if (e.getCause() instanceof RuntimeException re) throw re;
            throw e;
        }
    }
}
