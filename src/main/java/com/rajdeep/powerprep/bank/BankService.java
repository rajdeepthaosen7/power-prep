package com.rajdeep.powerprep.bank;

import com.rajdeep.powerprep.common.error.BadRequestException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import org.springframework.stereotype.Service;

/**
 * The Question bank: every question we have touched (written, listed with a topic, or known to be missing from a
 * paper) in one list, each with its item number, tags and sources, plus a dashboard of where every paper stands.
 */
@Service
public class BankService {
    public static final int DEFAULT_SIZE = 50;
    public static final int MAX_SIZE = 200;
    /** Most words of a search that are used. */
    public static final int MAX_WORDS = 8;
    public static final Set<String> STATUSES = Set.of("WRITTEN", "LISTED", "MISSING");
    public static final Set<String> ORIGINS = Set.of("PYQ", "PRACTICE");
    public static final Set<String> SORTS = Set.of("num", "paper", "subject");
    private static final Pattern SLUG = Pattern.compile("[a-z0-9][a-z0-9-]{0,79}");
    private static final Pattern EXAM = Pattern.compile("[A-Z]{2,12}");
    private static final Pattern SOURCE = Pattern.compile("[A-Z]{2,12}-\\d{4}(_\\d)?");
    private static final Pattern ITEM = Pattern.compile("(?i)q\\s*(\\d{1,6})|#?(\\d{1,6})");

    private final BankRepository bank;

    public BankService(BankRepository bank) { this.bank = bank; }

    public BankPage questions(String subject, String chapter, String exam, String source, Integer year, Double marks,
                              String status, String origin, String q, String sortRaw, int page, Integer sizeRaw) {
        if (page < 0) throw new BadRequestException("page must be 0 or more");
        int size = sizeRaw == null ? DEFAULT_SIZE : sizeRaw;
        if (size < 1 || size > MAX_SIZE) throw new BadRequestException("size must be 1 to " + MAX_SIZE);
        String sort = sortRaw == null || sortRaw.isBlank() ? "num" : sortRaw.strip().toLowerCase(Locale.ROOT);
        if (!SORTS.contains(sort)) throw new BadRequestException("sort must be num, paper or subject");
        if (marks != null && marks != 1 && marks != 1.5 && marks != 2) throw new BadRequestException("marks must be 1, 1.5 or 2");
        if (year != null && (year < 1980 || year > 2100)) throw new BadRequestException("year looks wrong");

        Integer num = null;
        List<String> words = List.of();
        if (q != null && !q.isBlank()) {
            String t = q.strip();
            Matcher m = ITEM.matcher(t);
            if (m.matches()) num = Integer.valueOf(m.group(1) != null ? m.group(1) : m.group(2));
            else if (t.length() > 100) throw new BadRequestException("search words are too long");
            else words = Arrays.stream(t.split("\\s+")).limit(MAX_WORDS)
                .map(w -> "%" + w.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%").toList();
        }
        BankFilters f = new BankFilters(slug(subject, "subject"), slug(chapter, "chapter"), upper(exam, EXAM, "exam"),
            upper(source, SOURCE, "source"), year, marks, oneOf(status, STATUSES, "status"),
            oneOf(origin, ORIGINS, "origin"), num, words);

        List<BankRepository.Row> rows = bank.questions(f, sort, size, page * size);
        List<Integer> ids = rows.stream().map(BankRepository.Row::id).filter(Objects::nonNull).toList();
        Map<Integer, List<BankSource>> sources = new LinkedHashMap<>();
        for (BankRepository.SourceRow s : bank.sources(ids)) {
            sources.computeIfAbsent(s.questionId(), k -> new ArrayList<>())
                .add(new BankSource(s.code(), s.exam(), s.year(), s.qNo(), s.marks(), s.primary()));
        }
        List<BankQuestion> items = rows.stream().map(r -> item(r, r.id() == null
            ? List.of(new BankSource(r.gapSource(), r.gapExam(), r.gapYear(), r.gapQNo(), r.gapMarks(), true))
            : sources.getOrDefault(r.id(), List.of()))).toList();
        int total = rows.isEmpty() ? 0 : rows.get(0).total();
        return new BankPage(total, page, size, sort, items);
    }

    static BankQuestion item(BankRepository.Row r, List<BankSource> sources) {
        return new BankQuestion(r.num(), r.num() == null ? null : "Q" + r.num(), r.status(), r.origin(),
            r.subjectSlug(), r.subjectName(), r.chapterSlug(), r.chapterName(), r.topicSlug(), r.topicName(),
            r.answerType(), r.difficulty(), r.hasFigure(), r.summary(), sources, tags(r, sources), r.why(), r.reason());
    }

    /** Tags made from what the row already says, in a stable order: subject, chapter, topic, papers, marks, kind. */
    static List<String> tags(BankRepository.Row r, List<BankSource> sources) {
        Set<String> tags = new LinkedHashSet<>();
        if (r.subjectName() != null) tags.add(r.subjectName());
        if (r.chapterName() != null) tags.add(r.chapterName());
        if (r.topicName() != null) tags.add(r.topicName());
        for (BankSource s : sources) tags.add(s.exam() + " " + s.year());
        for (BankSource s : sources) if (s.marks() != null) tags.add(marks(s.marks()));
        if (r.answerType() != null) tags.add(r.answerType());
        tags.add("PYQ".equals(r.origin()) ? "Past question" : "Our own");
        if (r.newsYear() != null) tags.add("Old current affairs " + r.newsYear());
        if (r.hasFigure()) tags.add("Figure");
        return List.copyOf(tags);
    }

    static String marks(double m) {
        if (m == 1) return "1 mark";
        return (m == Math.rint(m) ? String.valueOf((long) m) : String.valueOf(m)) + " marks";
    }

    public BankDashboard dashboard() {
        return new BankDashboard(bank.totals(), bank.papers(), bank.subjects(), bank.why(), bank.gateOneMarkGaps());
    }

    public BankFilterOptions filters() {
        Map<String, BankFilterOptions.Subject> subjects = new LinkedHashMap<>();
        Map<String, List<BankFilterOptions.Chapter>> chapters = new LinkedHashMap<>();
        Map<String, String> names = new LinkedHashMap<>();
        for (BankRepository.SubjectChapter c : bank.subjectChapters()) {
            names.putIfAbsent(c.subjectSlug(), c.subjectName());
            List<BankFilterOptions.Chapter> list = chapters.computeIfAbsent(c.subjectSlug(), k -> new ArrayList<>());
            if (c.chapterSlug() != null) list.add(new BankFilterOptions.Chapter(c.chapterSlug(), c.chapterName()));
        }
        names.forEach((slug, name) -> subjects.put(slug, new BankFilterOptions.Subject(slug, name, List.copyOf(chapters.get(slug)))));
        Map<String, List<BankFilterOptions.Paper>> exams = new LinkedHashMap<>();
        for (BankRepository.ExamPaper p : bank.examPapers()) {
            exams.computeIfAbsent(p.exam(), k -> new ArrayList<>()).add(new BankFilterOptions.Paper(p.code(), p.year()));
        }
        return new BankFilterOptions(List.copyOf(subjects.values()),
            exams.entrySet().stream().map(e -> new BankFilterOptions.Exam(e.getKey(), List.copyOf(e.getValue()))).toList());
    }

    private static String slug(String raw, String what) {
        if (raw == null || raw.isBlank()) return null;
        String s = raw.strip().toLowerCase(Locale.ROOT);
        if (!SLUG.matcher(s).matches()) throw new BadRequestException(what + " must be a slug like power-systems");
        return s;
    }

    private static String upper(String raw, Pattern p, String what) {
        if (raw == null || raw.isBlank()) return null;
        String s = raw.strip().toUpperCase(Locale.ROOT);
        if (!p.matcher(s).matches()) throw new BadRequestException(what + " looks wrong: " + raw.strip());
        return s;
    }

    private static String oneOf(String raw, Set<String> allowed, String what) {
        if (raw == null || raw.isBlank()) return null;
        String s = raw.strip().toUpperCase(Locale.ROOT);
        if (!allowed.contains(s)) throw new BadRequestException(what + " must be one of " + String.join(", ", allowed));
        return s;
    }
}
