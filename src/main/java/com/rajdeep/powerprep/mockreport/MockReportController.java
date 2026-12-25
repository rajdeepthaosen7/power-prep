package com.rajdeep.powerprep.mockreport;

import com.rajdeep.powerprep.common.web.CurrentUser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class MockReportController {
    private final MockReportService report;

    public MockReportController(MockReportService report) { this.report = report; }

    /** Every mock and the signed-in user's own results in them. Reads only. */
    @GetMapping("/mock-report")
    public MockReport report(CurrentUser user) {
        return report.report(user.requireId());
    }
}
