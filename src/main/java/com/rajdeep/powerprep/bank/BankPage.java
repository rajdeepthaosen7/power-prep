package com.rajdeep.powerprep.bank;

import java.util.List;

/** One page of the Question bank list: {@code total} rows match the filters, {@code items} are this page's. */
public record BankPage(int total, int page, int size, String sort, List<BankQuestion> items) {}
