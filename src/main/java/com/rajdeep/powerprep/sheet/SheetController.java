package com.rajdeep.powerprep.sheet;

import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Service;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/**
 * Formula and fact sheets (owner, 21 Dec 2026: "one printable page per subject with the formulas and facts"). Built from
 * the notes themselves, so a sheet is always in step with them: no separate text to keep up. Under /api/office, so
 * signed-in, approved users only.
 */
@RestController
@RequestMapping("/api/office/sheets")
public class SheetController {
    private final SheetService sheets;

    public SheetController(SheetService sheets) { this.sheets = sheets; }

    @GetMapping("/{subject}")
    public FactSheet sheet(@PathVariable String subject) {
        return sheets.sheet(subject);
    }

    @Service
    public static class SheetService {
        /** A ```formula / ```remember / ```watchout fence on its own lines (the note blocks of NoteBlocks.tsx). */
        static final Pattern BOX = Pattern.compile("(?m)^[ \\t]*```(formula|remember|watchout)([^\\n]*)\\n([\\s\\S]*?)\\n[ \\t]*```[ \\t]*$");
        static final Pattern FIG = Pattern.compile("\\]\\(fig:([^)\\s]+)\\)");

        private final JdbcClient jdbc;

        public SheetService(JdbcClient jdbc) { this.jdbc = jdbc; }

        record Section(String chapterSlug, String chapterName, int chapterSort, String topic, String bodyMd) {}

        public FactSheet sheet(String subject) {
            if (subject == null || !subject.matches("[a-z0-9-]{1,80}")) throw new BadRequestException("unknown subject");
            String name = jdbc.sql("SELECT name FROM subject WHERE slug = :s").param("s", subject).query(String.class).optional()
                .orElseThrow(() -> new NotFoundException("subject not found"));
            List<Section> sections = jdbc.sql("""
                    SELECT c.slug AS chapter_slug, c.name AS chapter_name, c.sort_order AS chapter_sort, t.name AS topic, cs.body_md
                    FROM concept_section cs JOIN topic t ON t.id = cs.topic_id JOIN chapter c ON c.id = t.chapter_id
                    JOIN subject s ON s.id = c.subject_id
                    WHERE s.slug = :s AND cs.status = 'PUBLISHED'
                    ORDER BY c.sort_order, c.id, t.sort_order, t.id, cs.sort_order, cs.id""")
                .param("s", subject).query((rs, i) -> new Section(rs.getString(1), rs.getString(2), rs.getInt(3),
                    rs.getString(4), rs.getString(5))).list();
            Map<String, FactSheet.Chapter> chapters = new LinkedHashMap<>();
            Set<String> figKeys = new LinkedHashSet<>();
            for (Section sec : sections) {
                List<FactSheet.Box> boxes = boxes(sec.bodyMd(), sec.topic());
                if (boxes.isEmpty()) continue;
                boxes.forEach(b -> { Matcher f = FIG.matcher(b.body()); while (f.find()) figKeys.add(f.group(1)); });
                chapters.computeIfAbsent(sec.chapterSlug(), k -> new FactSheet.Chapter(sec.chapterSlug(), sec.chapterName(),
                    sec.chapterSort(), new ArrayList<>())).boxes().addAll(boxes);
            }
            Map<String, String> figures = new LinkedHashMap<>();
            if (!figKeys.isEmpty()) jdbc.sql("SELECT storage_key, svg FROM figure WHERE svg IS NOT NULL AND storage_key IN (:keys)")
                .param("keys", figKeys).query(rs -> { figures.put(rs.getString(1), rs.getString(2)); });
            return new FactSheet(subject, name, List.copyOf(chapters.values()), figures);
        }

        /** The formula, remember and watch-out boxes of one note section, in order. */
        static List<FactSheet.Box> boxes(String md, String topic) {
            List<FactSheet.Box> out = new ArrayList<>();
            if (md == null) return out;
            Matcher m = BOX.matcher(md);
            while (m.find()) out.add(new FactSheet.Box(m.group(1), m.group(2).strip(), m.group(3), topic));
            return out;
        }
    }
}
