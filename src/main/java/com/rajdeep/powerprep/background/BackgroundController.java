package com.rajdeep.powerprep.background;

import com.rajdeep.powerprep.background.BackgroundService.Ids;
import com.rajdeep.powerprep.background.BackgroundService.NewPicture;
import com.rajdeep.powerprep.background.BackgroundService.Picture;
import com.rajdeep.powerprep.background.BackgroundService.Thumb;
import com.rajdeep.powerprep.common.web.CurrentUser;
import java.util.List;
import org.springframework.http.CacheControl;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;

/** Base64 in JSON, not raw bytes: it passes through the Lambda adapter and the Worker unchanged. */
@RestController
@RequestMapping("/api/background")
public class BackgroundController {
    private final BackgroundService backgrounds;

    public BackgroundController(BackgroundService backgrounds) { this.backgrounds = backgrounds; }

    /** The numbers of the pictures, oldest first; the page then fetches only the one it shows. */
    @GetMapping
    public ResponseEntity<Ids> ids(CurrentUser user) { return fresh(backgrounds.ids(user.requireId())); }

    /** Small copies of all pictures, for the album. */
    @GetMapping("/album")
    public ResponseEntity<List<Thumb>> album(CurrentUser user) { return fresh(backgrounds.album(user.requireId())); }

    @GetMapping("/{id:\\d+}")
    public ResponseEntity<Picture> get(CurrentUser user, @PathVariable long id) { return fresh(backgrounds.get(user.requireId(), id)); }

    @PostMapping
    public Thumb add(CurrentUser user, @RequestBody NewPicture picture) { return backgrounds.add(user.requireId(), picture); }

    @DeleteMapping("/{id:\\d+}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void delete(CurrentUser user, @PathVariable long id) { backgrounds.delete(user.requireId(), id); }

    private static <T> ResponseEntity<T> fresh(T body) { return ResponseEntity.ok().cacheControl(CacheControl.noStore()).body(body); }
}
