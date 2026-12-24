package com.rajdeep.powerprep.background;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.rajdeep.powerprep.auth.AdminUserView;
import com.rajdeep.powerprep.auth.AppUser;
import com.rajdeep.powerprep.auth.AuthProperties;
import com.rajdeep.powerprep.auth.AuthService;
import com.rajdeep.powerprep.auth.IdentityToken;
import com.rajdeep.powerprep.auth.Role;
import com.rajdeep.powerprep.auth.UserRepository;
import com.rajdeep.powerprep.auth.UserStatus;
import com.rajdeep.powerprep.background.BackgroundService.NewPicture;
import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import java.util.ArrayList;
import java.util.Base64;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import org.junit.jupiter.api.Test;

class BackgroundServiceTest {
    private static final long OWNER = 1, OTHER_ADMIN = 2, USER = 3;
    private static final byte[] JPEG = {(byte) 0xFF, (byte) 0xD8, (byte) 0xFF, 1, 2, 3};

    private record Row(long id, long user, byte[] jpeg, byte[] thumb) {}
    private final List<Row> kept = new ArrayList<>();
    private long next = 1;
    private final BackgroundRepository repo = new BackgroundRepository() {
        public List<Long> ids(long u) { return kept.stream().filter(r -> r.user() == u).map(Row::id).toList(); }
        public List<Thumb> thumbs(long u) { return kept.stream().filter(r -> r.user() == u).map(r -> new Thumb(r.id(), r.thumb())).toList(); }
        public Optional<byte[]> find(long u, long id) { return kept.stream().filter(r -> r.user() == u && r.id() == id).map(Row::jpeg).findFirst(); }
        public long add(long u, byte[] j, byte[] t) { kept.add(new Row(next, u, j, t)); return next++; }
        public boolean delete(long u, long id) { return kept.removeIf(r -> r.user() == u && r.id() == id); }
    };
    private final UserRepository users = new UserRepository() {
        public Optional<AppUser> findById(long id) {
            return Optional.ofNullable(Map.of(
                OWNER, new AppUser(OWNER, "Owner@example.test", "", "", "ADMIN", "APPROVED"),
                OTHER_ADMIN, new AppUser(OTHER_ADMIN, "second@example.test", "", "", "ADMIN", "APPROVED"),
                USER, new AppUser(USER, "user@example.test", "", "", "USER", "APPROVED")).get(id));
        }
        public AppUser upsertSignedIn(IdentityToken i, boolean a) { throw new UnsupportedOperationException(); }
        public List<AdminUserView> list(UserStatus s) { return List.of(); }
        public boolean setStatus(long id, UserStatus s, long a) { return false; }
        public boolean setRole(long id, Role r) { return false; }
    };
    private final AuthService auth = new AuthService(null, users, null, new AuthProperties("", "", "owner@example.test", "", 30, true));
    private final BackgroundService service = new BackgroundService(repo, auth);

    private static String b64(byte[] b) { return Base64.getEncoder().encodeToString(b); }
    private static NewPicture picture(byte[] b) { return new NewPicture(b64(b), b64(JPEG)); }

    @Test
    void theOwnerKeepsSeveralPicturesAndRemovesOne() {
        long first = service.add(OWNER, picture(JPEG)).id();
        byte[] other = {(byte) 0xFF, (byte) 0xD8, (byte) 0xFF, 9};
        long second = service.add(OWNER, picture(other)).id();
        assertEquals(List.of(first, second), service.ids(OWNER).ids());
        assertEquals(2, service.album(OWNER).size());
        assertArrayEquals(other, Base64.getDecoder().decode(service.get(OWNER, second).jpeg()));
        service.delete(OWNER, first);
        assertEquals(List.of(second), service.ids(OWNER).ids());
        assertThrows(NotFoundException.class, () -> service.get(OWNER, first));
        assertThrows(NotFoundException.class, () -> service.delete(OWNER, first));
    }

    @Test
    void nobodyElseEvenAnotherAdminCanReachThem() {
        long id = service.add(OWNER, picture(JPEG)).id();
        for (long who : new long[] {OTHER_ADMIN, USER, 99}) {
            assertThrows(NotFoundException.class, () -> service.ids(who));
            assertThrows(NotFoundException.class, () -> service.album(who));
            assertThrows(NotFoundException.class, () -> service.get(who, id));
            assertThrows(NotFoundException.class, () -> service.add(who, picture(JPEG)));
            assertThrows(NotFoundException.class, () -> service.delete(who, id));
        }
        assertEquals(1, kept.size());
    }

    @Test
    void theAlbumHasALimit() {
        for (int i = 0; i < BackgroundService.MAX_PICTURES; i++) service.add(OWNER, picture(JPEG));
        assertThrows(BadRequestException.class, () -> service.add(OWNER, picture(JPEG)));
    }

    @Test
    void onlyTheOwnerIsToldItIsThere() {
        assertTrue(auth.me(OWNER).privateBackground());
        assertEquals(false, auth.me(OTHER_ADMIN).privateBackground());
        assertEquals(false, auth.me(USER).privateBackground());
    }

    @Test
    void onlyJpegPicturesOfAFairSizeAreKept() {
        byte[] big = new byte[BackgroundService.MAX_BYTES + 1];
        System.arraycopy(JPEG, 0, big, 0, 3);
        String ok = b64(JPEG);
        for (NewPicture p : new NewPicture[] {null, new NewPicture(null, ok), new NewPicture(ok, null), new NewPicture("not base64!", ok),
                new NewPicture(b64("<svg onload=x>".getBytes()), ok), new NewPicture(ok, b64("<svg>x".getBytes())), new NewPicture(b64(big), ok), new NewPicture(ok, b64(big))})
            assertThrows(BadRequestException.class, () -> service.add(OWNER, p));
        assertTrue(kept.isEmpty());
    }
}
