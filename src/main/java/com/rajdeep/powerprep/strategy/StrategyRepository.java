package com.rajdeep.powerprep.strategy;

import java.util.Collection;
import java.util.List;

public interface StrategyRepository {

    /** Written questions of a source, per subject; part is the chapter's part (set for GS chapters only). */
    record SourceRow(String source, String subject, String subjectName, String part, int questions) {}

    /** Written questions of a subject and part, by origin (PYQ or PRACTICE). */
    record AreaRow(String subject, String subjectName, String part, int pyq, int practice) {}

    /** Every written question of the given sources, counted per source, subject and part (a question counts once). */
    List<SourceRow> bySource(Collection<String> sources);

    /** Every written question of the portal, counted per subject and part. */
    List<AreaRow> areas();
}
