package com.rajdeep.powerprep.questionreport;

import com.rajdeep.powerprep.common.web.CurrentUser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/** "Report a problem" on a question, and the list of what was reported (the site's /reports page). */
@RestController
@RequestMapping("/api/question-reports")
public class QuestionReportController {
    private final QuestionReportService reports;

    public QuestionReportController(QuestionReportService reports) { this.reports = reports; }

    @GetMapping
    public QuestionReports list(CurrentUser user) {
        return reports.list(user.requireId());
    }

    /** The comment may be empty. */
    public record ReportRequest(Integer questionId, String comment, String place, String path) {}

    @PostMapping
    public QuestionReportService.Reported report(@RequestBody ReportRequest r, CurrentUser user) {
        return reports.report(user.requireId(), NewReport.of(r.questionId(), r.comment(), r.place(), r.path()));
    }

    public record FixedRequest(boolean fixed) {}

    /** Marks a question fixed (or open again); answers with the new list. Admin only. */
    @PostMapping("/questions/{questionId}/fixed")
    public QuestionReports fixed(@PathVariable int questionId, @RequestBody FixedRequest r, CurrentUser user) {
        long uid = user.requireId();
        reports.setFixed(uid, questionId, r.fixed());
        return reports.list(uid);
    }
}
