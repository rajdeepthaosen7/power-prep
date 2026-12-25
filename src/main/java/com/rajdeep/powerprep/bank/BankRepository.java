package com.rajdeep.powerprep.bank;

import java.util.Collection;
import java.util.List;

public interface BankRepository {

    /** One row of the list, before its sources are added. {@code gapSource}/{@code gapQNo}: set on MISSING rows. */
    record Row(Integer id, Integer num, String status, String origin, String subjectSlug, String subjectName,
               String chapterSlug, String chapterName, String topicSlug, String topicName, String answerType,
               Integer difficulty, boolean hasFigure, String summary, String gapSource, String gapExam,
               Integer gapYear, String gapQNo, Double gapMarks, String why, String reason, Integer newsYear, int total) {}

    /** A source row of a question, with the question's id. */
    record SourceRow(int questionId, String code, String exam, int year, String qNo, Double marks, boolean primary) {}

    /** A chapter of a subject, for the filters. */
    record SubjectChapter(String subjectSlug, String subjectName, String chapterSlug, String chapterName) {}

    /** A paper of an exam, for the filters. */
    record ExamPaper(String exam, String code, int year) {}

    List<Row> questions(BankFilters f, String sort, int limit, int offset);

    List<SourceRow> sources(Collection<Integer> questionIds);

    BankDashboard.Totals totals();

    List<BankDashboard.Paper> papers();

    List<BankDashboard.Subject> subjects();

    List<BankDashboard.WhyCount> why();

    List<BankDashboard.Gap> gateOneMarkGaps();

    List<SubjectChapter> subjectChapters();

    List<ExamPaper> examPapers();
}
