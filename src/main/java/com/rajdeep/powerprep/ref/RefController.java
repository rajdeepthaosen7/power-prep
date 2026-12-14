package com.rajdeep.powerprep.ref;

import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/** Item numbers: {@code GET /api/refs/Q482} for one, {@code GET /api/refs?codes=C14,T57,Q482} for many (at most 50). */
@RestController
@RequestMapping("/api/refs")
public class RefController {
    private final RefService refs;

    public RefController(RefService refs) { this.refs = refs; }

    @GetMapping("/{code}")
    public ItemRef one(@PathVariable String code) {
        return refs.one(code);
    }

    @GetMapping
    public List<ItemRef> many(@RequestParam(defaultValue = "") String codes) {
        return refs.many(RefCode.parseList(codes, RefService.MAX_CODES));
    }
}
