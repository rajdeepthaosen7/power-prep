package com.rajdeep.powerprep.ref;

/** The things that carry a fixed number, and the letter their number is shown with (C14, T57, Q482, M8). */
public enum ItemKind {
    CHAPTER('C'), TOPIC('T'), QUESTION('Q'), MOCK('M');

    private final char letter;

    ItemKind(char letter) { this.letter = letter; }

    public char letter() { return letter; }

    public String code(int num) { return letter + Integer.toString(num); }

    static ItemKind ofLetter(char c) {
        char up = Character.toUpperCase(c);
        for (ItemKind k : values()) if (k.letter == up) return k;
        return null;
    }
}
