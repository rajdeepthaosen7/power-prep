package com.rajdeep.powerprep.mockreport;

import java.util.List;
import org.springframework.http.CacheControl;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * The log shown on /mock-report. Under /api/admin, so only approved admins reach it (see SecurityConfig); anyone else gets
 * the same answer as for an admin address that does not exist. It is a call of its own, so the report other users can
 * open says nothing about it.
 */
@RestController
@RequestMapping("/api/admin/mock-log")
public class MockLogController {
    private final MockLogService log;

    public MockLogController(MockLogService log) { this.log = log; }

    @GetMapping
    public ResponseEntity<List<MockLogEntry>> entries() {
        return ResponseEntity.ok().cacheControl(CacheControl.noStore()).body(log.entries());
    }
}
