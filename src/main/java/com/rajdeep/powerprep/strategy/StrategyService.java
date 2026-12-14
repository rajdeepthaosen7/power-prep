package com.rajdeep.powerprep.strategy;

import com.rajdeep.powerprep.dashboard.Scope;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import org.springframework.stereotype.Service;

/**
 * Live counts for the Strategy page: the APSC 2023 papers of the three power exams (Paper I and Paper II each) and
 * every written question per Paper I subject and Paper II part.
 */
@Service
public class StrategyService {
    /** The exams the Strategy page covers, in page order. Paper I is "EXAM-2023", Paper II (GS) is "EXAMGS-2023". */
    static final List<String> EXAMS = List.of("APGCL", "AEGCL", "APDCL");
    static final int YEAR = 2023;

    private final StrategyRepository repo;

    public StrategyService(StrategyRepository repo) { this.repo = repo; }

    public StrategyCoverage coverage() {
        List<String> sources = new ArrayList<>();
        for (String exam : EXAMS) {
            sources.add(paper1Source(exam));
            sources.add(paper2Source(exam));
        }
        return assemble(repo.bySource(sources), repo.areas());
    }

    static String paper1Source(String exam) { return exam + "-" + YEAR; }

    static String paper2Source(String exam) { return exam + "GS-" + YEAR; }

    /** GS rows are keyed by their part; everything else by subject. A GS chapter with no part counts as "Other". */
    private static boolean isGs(String subject) { return Scope.GS_SLUG.equals(subject); }

    private static String gsPart(String part) { return part == null || part.isBlank() ? "Other" : part; }

    static StrategyCoverage assemble(List<StrategyRepository.SourceRow> bySource, List<StrategyRepository.AreaRow> areaRows) {
        List<StrategyCoverage.Paper> papers = new ArrayList<>();
        for (String exam : EXAMS) {
            papers.add(paper(exam, 1, paper1Source(exam), bySource));
            papers.add(paper(exam, 2, paper2Source(exam), bySource));
        }

        Map<String, int[]> counts = new LinkedHashMap<>();
        Map<String, String> names = new LinkedHashMap<>();
        Map<String, Integer> paperOf = new LinkedHashMap<>();
        for (var r : areaRows) {
            boolean gs = isGs(r.subject());
            String key = gs ? gsPart(r.part()) : r.subject();
            names.putIfAbsent(key, gs ? key : r.subjectName());
            paperOf.putIfAbsent(key, gs ? 2 : 1);
            int[] c = counts.computeIfAbsent(key, k -> new int[2]);
            c[0] += r.pyq();
            c[1] += r.practice();
        }
        List<StrategyCoverage.Area> areas = new ArrayList<>();
        counts.forEach((key, c) -> areas.add(new StrategyCoverage.Area(key, names.get(key), paperOf.get(key),
            c[0] + c[1], c[0], c[1])));
        areas.sort(Comparator.comparingInt(StrategyCoverage.Area::paper).thenComparing(StrategyCoverage.Area::name));
        return new StrategyCoverage(papers, areas);
    }

    private static StrategyCoverage.Paper paper(String exam, int paper, String source, List<StrategyRepository.SourceRow> rows) {
        Map<String, StrategyCoverage.Section> sections = new LinkedHashMap<>();
        int total = 0;
        for (var r : rows) {
            if (!Objects.equals(r.source(), source)) continue;
            boolean gs = isGs(r.subject());
            String key = gs ? gsPart(r.part()) : r.subject();
            String name = gs ? key : r.subjectName();
            sections.merge(key, new StrategyCoverage.Section(key, name, r.questions()),
                (a, b) -> new StrategyCoverage.Section(a.key(), a.name(), a.inPortal() + b.inPortal()));
            total += r.questions();
        }
        List<StrategyCoverage.Section> list = new ArrayList<>(sections.values());
        list.sort(Comparator.comparingInt(StrategyCoverage.Section::inPortal).reversed().thenComparing(StrategyCoverage.Section::name));
        return new StrategyCoverage.Paper(exam, paper, source, total, list);
    }
}
