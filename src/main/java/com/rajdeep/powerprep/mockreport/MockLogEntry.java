package com.rajdeep.powerprep.mockreport;

import java.time.Instant;

/** What one mock showed and what changed after it. {@code tryId}: the try it is about, null for a note on no single mock. */
public record MockLogEntry(long id, Long tryId, String title, String body, Instant updatedAt) {}
