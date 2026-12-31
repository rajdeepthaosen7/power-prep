package com.rajdeep.powerprep.pyq;

import com.rajdeep.powerprep.common.error.BadRequestException;
import java.util.Optional;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * One exam paper, worked out from a source code and question numbers.
 * Most GATE years are one source with plain numbers ("GATE-2012", q "14"). 2014-2016 keep their sets in the
 * question number ("GATE-2014", q "S2-Q14"), 2017 has one source per set ("GATE-2017_1"). Each set is its own paper.
 * The key is what the API uses: "GATE-2012", "GATE-2014-S2", "GATE-2017_1".
 */
public record PaperRef(String key, String sourceCode, String qPrefix, String exam, int year, Integer set) {
    private static final Pattern SOURCE = Pattern.compile("([A-Z]+)-(\\d{4})(?:_(\\d+))?");
    private static final Pattern KEY = Pattern.compile("([A-Z]+-\\d{4}(?:_\\d+)?)(?:-S(\\d+))?");
    private static final Pattern SET_Q = Pattern.compile("S(\\d+)-Q((?:GA)?\\d+)");
    private static final Pattern NUMBER_Q = Pattern.compile("(GA)?(\\d+)");
    /** General Aptitude questions that a paper numbers on their own ("GA1".."GA10") come after its technical ones. */
    private static final int APTITUDE_OFFSET = 100;

    /** The two parts of a GATE paper, named as on the exam's screen. */
    public static final String APTITUDE = "General Aptitude", TECHNICAL = "Electrical Engineering";

    /** The paper a question belongs to: its source plus the set in its question number, if any. */
    public static PaperRef of(String sourceCode, String qNo) {
        Matcher q = SET_Q.matcher(qNo == null ? "" : qNo);
        return q.matches() ? fromKey(sourceCode + "-S" + q.group(1)) : fromKey(sourceCode);
    }

    public static PaperRef fromKey(String key) {
        Matcher k = KEY.matcher(key == null ? "" : key.trim());
        if (!k.matches()) throw new BadRequestException("unknown paper " + key);
        String source = k.group(1);
        Matcher s = SOURCE.matcher(source);
        if (!s.matches()) throw new BadRequestException("unknown paper " + key);
        Integer set = k.group(2) != null ? Integer.valueOf(k.group(2)) : s.group(3) != null ? Integer.valueOf(s.group(3)) : null;
        String prefix = k.group(2) != null ? "S" + k.group(2) + "-Q" : null;
        return new PaperRef(k.group(0), source, prefix, s.group(1), Integer.parseInt(s.group(2)), set);
    }

    /** "GATE EE 2014, Set 2". */
    public String title() {
        String exam = "GATE".equals(this.exam) ? "GATE EE" : "ESE".equals(this.exam) ? "UPSC ESE (Electrical)" : this.exam;
        return exam + " " + year + (set == null ? "" : ", Set " + set);
    }

    /**
     * A General Aptitude question of a GATE paper, by its number: "GA3" where the paper numbers them on their own, the last ten
     * (56 to 65) from 2010 to 2013 and in 2017, else the first ten. GATE EE had no aptitude part before 2010.
     */
    public boolean isAptitude(String qNo) {
        if (!"GATE".equals(exam) || year < 2010) return false;
        return number(qNo).map(n -> n > APTITUDE_OFFSET || (year <= 2013 || year == 2017 ? n > 55 : (year == 2015 || year >= 2022) && n <= 10))
            .orElse(false);
    }

    /**
     * The question's place inside its paper: 14 for "14" or "S2-Q14", 103 for "GA3" or "S2-QGA3" (aptitude after the
     * technical questions); empty for old rows kept by name only.
     */
    public static Optional<Integer> number(String qNo) {
        if (qNo == null) return Optional.empty();
        Matcher set = SET_Q.matcher(qNo);
        Matcher n = NUMBER_Q.matcher(set.matches() ? set.group(2) : qNo);
        if (!n.matches()) return Optional.empty();
        return Optional.of(Integer.parseInt(n.group(2)) + (n.group(1) == null ? 0 : APTITUDE_OFFSET));
    }
}
