package com.rajdeep.powerprep.mockreport;

import java.util.List;

interface MockLogRepository {
    /** Every entry, the newest mock first (by when it was submitted; a note without a mock by when it was written). */
    List<MockLogEntry> entries();
}
