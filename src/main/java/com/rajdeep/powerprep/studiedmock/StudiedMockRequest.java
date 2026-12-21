package com.rajdeep.powerprep.studiedmock;

import com.rajdeep.powerprep.common.error.BadRequestException;
import java.util.List;

/**
 * What to put in the mock: {@code length} questions (default 50), from {@code chapterIds} (null or empty = every
 * studied chapter), {@code from} PYQ (past questions only) or ALL (past questions and our own mock questions, the
 * default). {@code mode} TEST / PREPARE / REVISION and {@code style} APSC / GATE as for any test.
 */
public record StudiedMockRequest(Integer length, List<Integer> chapterIds, String from, String mode, String style) {
    static final int MIN = 5, MAX = 150, DEFAULT = 50;

    int lengthOrDefault() {
        int n = length == null ? DEFAULT : length;
        if (n < MIN || n > MAX) throw new BadRequestException("length must be " + MIN + " to " + MAX);
        return n;
    }

    boolean pyqOnly() {
        if (from == null || from.isBlank() || from.equalsIgnoreCase("ALL")) return false;
        if (from.equalsIgnoreCase("PYQ")) return true;
        throw new BadRequestException("from must be ALL or PYQ");
    }

    List<Integer> chapters() { return chapterIds == null ? List.of() : chapterIds; }
}
