package com.rajdeep.powerprep.mocktest;

/**
 * How often the user went back to a question after the test: {@code solved} = answered again anywhere since the submit (saved
 * tries), {@code read} = marked as read by hand. Both 0 = not revisited. Opening a question does not count.
 */
public record Revisit(int solved, int read) {
    public static final Revisit NONE = new Revisit(0, 0);
}
