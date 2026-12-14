package com.rajdeep.powerprep.updates;

import com.rajdeep.powerprep.common.web.CurrentUser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/** What's new: the log of site updates and the bell's unseen count. */
@RestController
@RequestMapping("/api/updates")
public class SiteUpdateController {
    private final SiteUpdateService updates;

    public SiteUpdateController(SiteUpdateService updates) { this.updates = updates; }

    @GetMapping
    public SiteUpdates list(CurrentUser user) {
        return updates.list(user.requireId());
    }

    @GetMapping("/unseen")
    public SiteUpdates.Unseen unseen(CurrentUser user) {
        return updates.unseen(user.requireId());
    }

    /** Marks every update as seen (the What's new page calls this when it opens); returns the new count, 0. */
    @PostMapping("/seen")
    public SiteUpdates.Unseen seen(CurrentUser user) {
        return updates.markAllSeen(user.requireId());
    }
}
