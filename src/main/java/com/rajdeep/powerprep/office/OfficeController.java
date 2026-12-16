package com.rajdeep.powerprep.office;

import com.rajdeep.powerprep.common.web.CurrentUser;
import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/** Office tab: random untimed questions by paper (EE / GS) and kind (one-liner, easy sum, hard). */
@RestController
@RequestMapping("/api/office")
public class OfficeController {
    private final OfficeService office;

    public OfficeController(OfficeService office) { this.office = office; }

    @GetMapping("/summary")
    public OfficeSummary summary(CurrentUser user) {
        return office.summary(user);
    }

    /** skip = ids of the questions shown lately (comma separated), so the same one does not come straight back. */
    @GetMapping("/next")
    public OfficeQuestion next(CurrentUser user,
                               @RequestParam(required = false) String paper,
                               @RequestParam(required = false) String kind,
                               @RequestParam(required = false) String from,
                               @RequestParam(required = false) List<Integer> skip) {
        return office.next(user, OfficePaper.parse(paper), OfficeKind.parseOrAny(kind), OfficeFrom.parse(from),
            skip == null ? List.of() : skip);
    }
}
