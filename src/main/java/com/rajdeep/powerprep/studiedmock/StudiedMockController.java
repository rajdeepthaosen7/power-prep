package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.web.CurrentUser;
import com.rajdeep.powerprep.mocktest.StartedTest;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/** A mock made on the spot from the chapters the user marked studied (under /api/office: signed-in, approved users). */
@RestController
@RequestMapping("/api/office/studied-mock")
public class StudiedMockController {
    private final StudiedMockService mocks;

    public StudiedMockController(StudiedMockService mocks) { this.mocks = mocks; }

    /** The studied chapters with their question counts, and the mocks made this way before. */
    @GetMapping
    public StudiedMockSummary summary(CurrentUser user) {
        return mocks.summary(user.requireId());
    }

    /** Makes a new mock and starts it; then the Tests screens run it through /api/test-attempts/... */
    @PostMapping("/start")
    public StartedTest start(@RequestBody StudiedMockRequest request, CurrentUser user) {
        return mocks.start(user.requireId(), request);
    }
}
