package com.rajdeep.powerprep.today;

import com.rajdeep.powerprep.revision.ProgressView;
import com.rajdeep.powerprep.revision.RevisionSchedule;
import com.rajdeep.powerprep.revision.RevisionService;
import com.rajdeep.powerprep.common.timing.RequestTiming;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.function.Supplier;
import org.springframework.stereotype.Service;

/** The daily loop of the prep strategy, as one screen. */
@Service
public class TodayService {
    /** A chapter is done when its mixed mock reaches this score. */
    static final int MOCK_TARGET_PCT = 85;
    static final int UPCOMING_REVISIONS = 3;

    /**
     * The database is far from the server (about 100 ms a trip), so the independent reads run at the same time
     * instead of one after the other. The pool on Lambda allows 5 connections (application-lambda.properties).
     */
    private static final ExecutorService READS = Executors.newCachedThreadPool(r -> {
        Thread t = new Thread(r, "today-read");
        t.setDaemon(true);
        return t;
    });

    private final TodayRepository today;
    private final RevisionService revision;
    private final RevisionSchedule schedule;

    public TodayService(TodayRepository today, RevisionService revision, RevisionSchedule schedule) {
        this.today = today;
        this.revision = revision;
        this.schedule = schedule;
    }

    public TodayPlan plan(long userId) {
        revision.markFullyAttemptedChapters(userId);   // writes first: the reads below must see it

        var tracks = async(() -> tracks(userId));
        var studied = async(() -> today.studiedChapters(userId));
        var mocksRaw = async(() -> today.mixedMocksOfStudiedChapters(userId));
        var mistakes = async(() -> today.mistakeCounts(userId));
        var activity = async(() -> today.activity(userId));

        List<TodayPlan.Revision> due = new ArrayList<>(), upcoming = new ArrayList<>();
        for (RevisionRow r : await(studied)) {
            ProgressView v = schedule.view(r.progress());
            if (v.nextRound() == null) continue;
            TodayPlan.Revision rev = new TodayPlan.Revision(v, r.chapterId(), r.chapterSlug(), r.chapterName(), r.chapterSort(),
                r.subjectSlug(), r.subjectName(), r.summaryTopic(), r.openMistakes());
            (Boolean.TRUE.equals(v.isDue()) ? due : upcoming).add(rev);
        }
        upcoming.sort(Comparator.comparing(r -> r.progress().dueAt()));

        List<TodayPlan.MockToRetake> mocks = await(mocksRaw).stream()
            .filter(m -> m.bestPct() == null || m.bestPct().doubleValue() < MOCK_TARGET_PCT).toList();

        return new TodayPlan(await(tracks), due, upcoming.subList(0, Math.min(UPCOMING_REVISIONS, upcoming.size())),
            await(mistakes), mocks, MOCK_TARGET_PCT, await(activity));
    }

    private static <T> CompletableFuture<T> async(Supplier<T> work) {
        return CompletableFuture.supplyAsync(RequestTiming.carry(work), READS);
    }

    /** Waits for a read; a failure is thrown as the original exception, as if it had run on this thread. */
    private static <T> T await(CompletableFuture<T> f) {
        try {
            return f.join();
        } catch (CompletionException e) {
            if (e.getCause() instanceof RuntimeException re) throw re;
            throw e;
        }
    }

    /** One row per subject that has notes: its first chapter not yet studied, or "all studied". */
    private List<TodayPlan.Track> tracks(long userId) {
        List<TrackChapter> chapters = today.chaptersWithNotes(userId);
        Map<String, Integer> chaptersReady = new LinkedHashMap<>();
        Map<String, TrackChapter> firstInSubject = new LinkedHashMap<>(), nextToStudy = new LinkedHashMap<>();
        for (TrackChapter c : chapters) {
            chaptersReady.merge(c.subjectSlug(), 1, Integer::sum);
            firstInSubject.putIfAbsent(c.subjectSlug(), c);
            if (!c.studied()) nextToStudy.putIfAbsent(c.subjectSlug(), c);
        }
        var topics = today.firstUnattemptedTopics(nextToStudy.values().stream().map(TrackChapter::id).toList(), userId);
        return firstInSubject.values().stream().map(first -> {
            int ready = chaptersReady.get(first.subjectSlug());
            TrackChapter next = nextToStudy.get(first.subjectSlug());
            return next == null ? TodayPlan.Track.finished(first, ready)
                : TodayPlan.Track.nextChapter(next, topics.get(next.id()), ready);
        }).toList();
    }
}
