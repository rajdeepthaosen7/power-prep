package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.web.CurrentUser;
import com.rajdeep.powerprep.mocktest.StartedTest;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * The user's own mocks made on the spot (under /api/office: signed-in, approved users): from the chapters marked studied,
 * the wrong-answers sprint and the APGCL-pattern full mock. GET also gives the old-GATE countdown for Today.
 */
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

    public record OwnMockRequest(Integer length, String mode, String style) {}

    /** Wrong-answers sprint: a timed set of the Paper I questions on the retest list. */
    @PostMapping("/wrong-sprint")
    public StartedTest wrongSprint(@RequestBody(required = false) OwnMockRequest request, CurrentUser user) {
        OwnMockRequest r = request == null ? new OwnMockRequest(null, null, null) : request;
        return mocks.startWrongSprint(user.requireId(), r.length(), r.mode(), r.style());
    }

    /** APGCL-pattern full mock: 100 past questions, subjects as APGCL 2023 asked them. */
    @PostMapping("/apgcl")
    public StartedTest apgcl(@RequestBody(required = false) OwnMockRequest request, CurrentUser user) {
        OwnMockRequest r = request == null ? new OwnMockRequest(null, null, null) : request;
        return mocks.startApgclMock(user.requireId(), r.mode(), r.style());
    }

    /** Makes a new mock and starts it; then the Tests screens run it through /api/test-attempts/... */
    @PostMapping("/start")
    public StartedTest start(@RequestBody StudiedMockRequest request, CurrentUser user) {
        return mocks.start(user.requireId(), request);
    }
}
