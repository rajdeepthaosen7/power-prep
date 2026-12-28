package com.rajdeep.powerprep.mocktest;

import com.rajdeep.powerprep.common.web.CurrentUser;
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class MockTestController {
    private final MockTestService tests;

    public MockTestController(MockTestService tests) { this.tests = tests; }

    @GetMapping("/tests")
    public TestList list(@RequestParam String subject, CurrentUser user) {
        return tests.list(subject, user);
    }

    /** Reset: deletes a running attempt (not a submitted one). */
    @org.springframework.web.bind.annotation.DeleteMapping("/test-attempts/{id}")
    public void discard(@PathVariable long id, CurrentUser user) {
        tests.discard(user.requireId(), id);
    }

    /** Crash course mocks (all subjects mixed, round by round). */
    @GetMapping("/crash")
    public List<TestList.Test> crash(CurrentUser user) {
        return tests.crash(user);
    }

    /** mode: TEST (default) or PREPARE; style: APSC (default) or GATE. */
    @PostMapping("/tests/{id}/start")
    public StartedTest start(@PathVariable int id, @RequestParam(required = false) String mode,
                             @RequestParam(required = false) String style, CurrentUser user) {
        return tests.start(user.requireId(), id, TestMode.parseOrTest(mode), TestStyle.parseOrApsc(style));
    }

    /** PREPARE mode: one answer, its solution comes back at once. */
    @PostMapping("/test-attempts/{id}/answers")
    public PreparedAnswer answer(@PathVariable long id, @RequestBody MockTestService.Answer answer, CurrentUser user) {
        return tests.answer(user.requireId(), id, answer);
    }

    public record SubmitRequest(List<MockTestService.Answer> answers, Long timeMs) {}

    @PostMapping("/test-attempts/{id}/submit")
    public TestResult submit(@PathVariable long id, @RequestBody SubmitRequest req, CurrentUser user) {
        return tests.submit(user.requireId(), id, req.answers(), req.timeMs());
    }

    /** Result page: one question solved again, after the test. The test itself does not change. */
    @PostMapping("/test-attempts/{id}/reattempts")
    public Reattempt reattempt(@PathVariable long id, @RequestBody MockTestService.Answer answer, CurrentUser user) {
        return tests.reattempt(user.requireId(), id, answer);
    }

    public record RevisitRequest(boolean on) {}

    /** Result page: the tick "Revisited". on = its solution was read once more, off = take the tick off. */
    @PostMapping("/test-attempts/{id}/revisits/{questionId}")
    public Revisit revisit(@PathVariable long id, @PathVariable int questionId, @RequestBody RevisitRequest req, CurrentUser user) {
        return tests.markRevisit(user.requireId(), id, questionId, req.on());
    }

    /** Result page: the tag "Not studied" on or off. */
    @PostMapping("/test-attempts/{id}/not-studied/{questionId}")
    public void notStudied(@PathVariable long id, @PathVariable int questionId, @RequestBody RevisitRequest req, CurrentUser user) {
        tests.tagNotStudied(user.requireId(), id, questionId, req.on());
    }

    @GetMapping("/test-attempts/{id}")
    public TestResult result(@PathVariable long id, CurrentUser user) {
        return tests.result(user.requireId(), id);
    }
}
