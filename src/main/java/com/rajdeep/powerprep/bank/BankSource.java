package com.rajdeep.powerprep.bank;

/** A paper a question was asked in: "GATE-2005" Q "1.7", 1 mark (APSC papers: 1.5). {@code primary} is the paper it was taken from. */
public record BankSource(String code, String exam, int year, String qNo, Double marks, boolean primary) {}
