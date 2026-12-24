-- The owner's own background pictures for the site (JPEGs with a small copy for the album). Only their owner can read them.
CREATE TABLE private_background (
    id         BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id    BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
    jpeg       BYTEA NOT NULL CHECK (octet_length(jpeg) <= 1572864),
    thumb      BYTEA NOT NULL CHECK (octet_length(thumb) <= 65536),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX private_background_user ON private_background (user_id, id);
