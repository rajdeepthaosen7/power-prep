package com.rajdeep.powerprep.dashboard;

import com.rajdeep.powerprep.common.web.CurrentUser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api")
public class DashboardController {
    private final DashboardService dashboard;
    private final Paper2Service paper2;

    public DashboardController(DashboardService dashboard, Paper2Service paper2) {
        this.dashboard = dashboard;
        this.paper2 = paper2;
    }

    /** {@code ?paper=1} leaves Paper II (GS) out of the subject table and the study days; no parameter counts everything. */
    @GetMapping("/dashboard")
    public Dashboard dashboard(CurrentUser user, @RequestParam(required = false) String paper) {
        return dashboard.dashboard(user.requireId(), Scope.fromParam(paper));
    }

    /** Paper II (GS) progress: by APSC part, chapter and topic, with GS mocks and GS study days. */
    @GetMapping("/dashboard/paper2")
    public Paper2Progress paper2(CurrentUser user) {
        return paper2.progress(user.requireId());
    }
}
