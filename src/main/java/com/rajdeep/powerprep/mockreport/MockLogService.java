package com.rajdeep.powerprep.mockreport;

import java.util.List;
import org.springframework.stereotype.Service;

/** Reads the log. Entries are added in the database, not through the site, so an entry needs no release (see CLAUDE.md). */
@Service
public class MockLogService {
    private final MockLogRepository repo;

    public MockLogService(MockLogRepository repo) { this.repo = repo; }

    /** The newest mock first. */
    public List<MockLogEntry> entries() { return repo.entries(); }
}
