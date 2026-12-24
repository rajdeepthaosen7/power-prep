package com.rajdeep.powerprep.auth;

/** The signed-in user as the app shows it. privateBackground: this is the owner's account, which has its own background pictures. */
public record UserView(long id, String email, String name, String avatarUrl, String role, String status,
                       boolean privateBackground) {
    public static UserView of(AppUser u) { return of(u, false); }

    public static UserView of(AppUser u, boolean owner) {
        return new UserView(u.id(), u.email(), u.name() == null ? "" : u.name(),
                u.avatarUrl() == null ? "" : u.avatarUrl(), u.role(), u.status(), owner);
    }
}
