package com.rajdeep.powerprep.mentor;

import com.rajdeep.powerprep.common.web.CurrentUser;
import java.time.Clock;
import java.time.Duration;
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * Behind the page /mentor (owner, 28 Dec 2026: "As a mentor. Add reviews to my progress and suggest"). The reviews are the mock log
 * and the scores the mock report (package mockreport); only the chapters are counted here. This repo is public: no review, score or
 * remark of a user goes into a file.
 */
@RestController
@RequestMapping("/api/mentor")
public class MentorController {
    /** Older first answers say little about today. */
    static final Duration WINDOW = Duration.ofDays(30);

    private final ChapterRecordRepository repo;
    private final Clock clock;

    MentorController(ChapterRecordRepository repo, Clock clock) {
        this.repo = repo;
        this.clock = clock;
    }

    @GetMapping("/chapters")
    public List<ChapterRecord> chapters(CurrentUser user) {
        return repo.chapters(user.requireId(), clock.instant().minus(WINDOW));
    }
}
