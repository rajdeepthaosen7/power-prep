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

    /**
     * skip = ids of the questions shown lately (comma separated), so the same one does not come straight back.
     * from = ALL, APSC, GATE, APGCL, APDCL, AEGCL or OTHER_APSC; yearFrom / yearTo = the years of those papers;
     * subject / chapter = slugs; status = ANY, UNTRIED, TRIED or WRONG (latest answer wrong).
     */
    @GetMapping("/next")
    public OfficeQuestion next(CurrentUser user,
                               @RequestParam(required = false) String paper,
                               @RequestParam(required = false) String kind,
                               @RequestParam(required = false) String from,
                               @RequestParam(required = false) String subject,
                               @RequestParam(required = false) String chapter,
                               @RequestParam(required = false) Integer yearFrom,
                               @RequestParam(required = false) Integer yearTo,
                               @RequestParam(required = false) String status,
                               @RequestParam(required = false) List<Integer> skip) {
        OfficeFilter filter = new OfficeFilter(OfficePaper.parse(paper), OfficeKind.parseOrAny(kind), OfficeFrom.parse(from),
            subject, chapter, yearFrom, yearTo, OfficeStatus.parse(status));
        return office.next(user, filter, skip == null ? List.of() : skip);
    }
}
