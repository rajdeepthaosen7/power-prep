package com.rajdeep.powerprep.background;

import com.rajdeep.powerprep.auth.AuthService;
import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import java.util.Base64;
import java.util.List;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * The owner's private background pictures. Only the owner's account (the ADMIN_EMAIL one, not every admin) has them: for
 * anyone else these calls answer "not found", so they do not even show that pictures exist.
 */
@Service
public class BackgroundService {
    static final int MAX_BYTES = 1_572_864, MAX_THUMB = 65_536, MAX_PICTURES = 60;

    private final BackgroundRepository pictures;
    private final AuthService auth;

    public BackgroundService(BackgroundRepository pictures, AuthService auth) {
        this.pictures = pictures;
        this.auth = auth;
    }

    /** Pictures travel as base64. */
    public record Picture(long id, String jpeg) {}
    public record NewPicture(String jpeg, String thumb) {}
    public record Thumb(long id, String thumb) {}
    public record Ids(List<Long> ids) {}

    public Ids ids(long userId) {
        requireOwner(userId);
        return new Ids(pictures.ids(userId));
    }

    public List<Thumb> album(long userId) {
        requireOwner(userId);
        return pictures.thumbs(userId).stream().map(t -> new Thumb(t.id(), Base64.getEncoder().encodeToString(t.thumb()))).toList();
    }

    public Picture get(long userId, long id) {
        requireOwner(userId);
        return pictures.find(userId, id).map(b -> new Picture(id, Base64.getEncoder().encodeToString(b)))
            .orElseThrow(() -> new NotFoundException("not found"));
    }

    @Transactional
    public Thumb add(long userId, NewPicture p) {
        requireOwner(userId);
        if (p == null) throw new BadRequestException("choose a picture");
        byte[] jpeg = jpeg(p.jpeg(), MAX_BYTES), thumb = jpeg(p.thumb(), MAX_THUMB);
        if (pictures.ids(userId).size() >= MAX_PICTURES) throw new BadRequestException("The album is full (" + MAX_PICTURES + " pictures). Remove one first.");
        return new Thumb(pictures.add(userId, jpeg, thumb), p.thumb());
    }

    @Transactional
    public void delete(long userId, long id) {
        requireOwner(userId);
        if (!pictures.delete(userId, id)) throw new NotFoundException("not found");
    }

    /** The bytes of a base64 JPEG of a fair size; nothing else is kept. */
    private static byte[] jpeg(String base64, int max) {
        if (base64 == null || base64.isBlank()) throw new BadRequestException("choose a picture");
        if (base64.length() > max / 3 * 4 + 4) throw new BadRequestException("this picture is too large");
        byte[] b;
        try {
            b = Base64.getDecoder().decode(base64);
        } catch (IllegalArgumentException e) {
            throw new BadRequestException("this is not a picture");
        }
        // a JPEG starts with FF D8 FF
        if (b.length < 4 || (b[0] & 0xFF) != 0xFF || (b[1] & 0xFF) != 0xD8 || (b[2] & 0xFF) != 0xFF) throw new BadRequestException("this is not a JPEG picture");
        if (b.length > max) throw new BadRequestException("this picture is too large");
        return b;
    }

    private void requireOwner(long userId) {
        if (!auth.isOwner(userId)) throw new NotFoundException("not found");
    }
}
