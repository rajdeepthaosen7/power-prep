package com.rajdeep.powerprep.offline;

import com.rajdeep.powerprep.common.web.CurrentUser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

/** Under /api/office, so signed-in, approved users only: the pack carries the answers. */
@RestController
public class OfflinePackController {
    private final OfflinePackService packs;

    public OfflinePackController(OfflinePackService packs) { this.packs = packs; }

    @GetMapping("/api/office/offline-pack")
    public OfflinePack pack(CurrentUser user) { return packs.pack(user.requireId()); }
}
