package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.web.CurrentUser;
import com.rajdeep.powerprep.mocktest.StartedTest;
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * The user's own mocks made on the spot (under /api/office: signed-in, approved users): from the chapters marked studied,
 * the wrong-answers sprint, the APGCL-pattern mocks of both papers and the mistakes of one test again. GET also gives the old-GATE countdown for Today.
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

    public record EasyMistakesRequest(String mode, String style) {}

    /** The day's 20 easy mistakes: made at the first press of the day, the same set after that. */
    @PostMapping("/easy-mistakes")
    public StartedTest easyMistakes(@RequestBody(required = false) EasyMistakesRequest request, CurrentUser user) {
        EasyMistakesRequest r = request == null ? new EasyMistakesRequest(null, null) : request;
        return mocks.startEasyMistakes(user.requireId(), r.mode(), r.style());
    }

    public record LevelRequest(int level, String subject, Long attemptId, Integer length, String mode, String style) {}

    /** One level of the mistakes that can be solved today, as a set; of one subject or one finished test when given. */
    @PostMapping("/level")
    public StartedTest level(@RequestBody LevelRequest r, CurrentUser user) {
        return mocks.startLevel(user.requireId(), r.level(), r.subject(), r.attemptId(), r.length(), r.mode(), r.style());
    }

    /** {@code size}: FULL (the default: about 100 questions) or HALF (about 50). */
    public record ApgclMockRequest(String size, String mode, String style) {
        boolean half() {
            if (size == null || size.isBlank() || size.equalsIgnoreCase("FULL")) return false;
            if (size.equalsIgnoreCase("HALF")) return true;
            throw new BadRequestException("size must be FULL or HALF");
        }
    }

    /** APGCL-pattern mock: likely past questions in the subject, source and level mix of APGCL 2023. */
    @PostMapping("/apgcl")
    public StartedTest apgcl(@RequestBody(required = false) ApgclMockRequest request, CurrentUser user) {
        ApgclMockRequest r = request == null ? new ApgclMockRequest(null, null, null) : request;
        return mocks.startApgclMock(user.requireId(), r.half(), r.mode(), r.style());
    }

    /** The same for Paper II: English, aptitude and reasoning, emotional intelligence and GK in equal shares. */
    @PostMapping("/gs")
    public StartedTest gs(@RequestBody(required = false) ApgclMockRequest request, CurrentUser user) {
        ApgclMockRequest r = request == null ? new ApgclMockRequest(null, null, null) : request;
        return mocks.startGsMock(user.requireId(), r.half(), r.mode(), r.style());
    }

    /** The tries at the six growing GATE mocks, newest first. */
    @GetMapping("/growing")
    public List<GrowingMock.Try> growing(CurrentUser user) { return mocks.growingTries(user.requireId()); }

    public record GrowingRequest(int no, String mode) {}

    /** Starts a growing GATE mock, or carries on with it: 65 questions, 100 marks, GATE style. */
    @PostMapping("/growing")
    public StartedTest startGrowing(@RequestBody GrowingRequest r, CurrentUser user) {
        return mocks.startGrowing(user.requireId(), r.no(), r.mode());
    }

    public record MistakesRequest(Long attemptId, String mode, String style) {}

    /** What was wrong or left blank in one of the user's submitted tests, as a set of its own. */
    @PostMapping("/mistakes")
    public StartedTest mistakes(@RequestBody MistakesRequest request, CurrentUser user) {
        if (request.attemptId() == null) throw new BadRequestException("attemptId is missing");
        return mocks.startMistakes(user.requireId(), request.attemptId(), request.mode(), request.style());
    }

    /** Makes a new mock and starts it; then the Tests screens run it through /api/test-attempts/... */
    @PostMapping("/start")
    public StartedTest start(@RequestBody StudiedMockRequest request, CurrentUser user) {
        return mocks.start(user.requireId(), request);
    }
}
