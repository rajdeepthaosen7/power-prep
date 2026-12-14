package com.rajdeep.powerprep.updates;

import static com.rajdeep.powerprep.common.concurrent.ParallelReads.await;
import static com.rajdeep.powerprep.common.concurrent.ParallelReads.start;

import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class SiteUpdateService {
    private final SiteUpdateRepository repo;

    public SiteUpdateService(SiteUpdateRepository repo) { this.repo = repo; }

    public SiteUpdates list(long userId) {
        var updates = start(() -> repo.updates(userId));
        var lines = start(repo::lines);
        var links = start(repo::links);
        return assemble(await(updates), await(lines), await(links));
    }

    public SiteUpdates.Unseen unseen(long userId) {
        return new SiteUpdates.Unseen(repo.unseenCount(userId));
    }

    @Transactional
    public SiteUpdates.Unseen markAllSeen(long userId) {
        repo.markAllSeen(userId);
        return new SiteUpdates.Unseen(0);
    }

    /** Puts each update's lines and links under it, keeping the order of every list. */
    static SiteUpdates assemble(List<SiteUpdateRepository.UpdateRow> updates, List<SiteUpdateRepository.LineRow> lines,
                                List<SiteUpdateRepository.LinkRow> links) {
        Map<String, List<String>> textByKey = lines.stream().collect(Collectors.groupingBy(
            SiteUpdateRepository.LineRow::updateKey, Collectors.mapping(SiteUpdateRepository.LineRow::text, Collectors.toList())));
        Map<String, List<SiteUpdates.Link>> linksByKey = links.stream().collect(Collectors.groupingBy(
            SiteUpdateRepository.LinkRow::updateKey,
            Collectors.mapping(l -> new SiteUpdates.Link(l.kind(), l.label(), l.context(), l.href()), Collectors.toList())));
        List<SiteUpdates.Item> items = updates.stream()
            .map(u -> new SiteUpdates.Item(u.key(), u.publishedAt(), u.title(), textByKey.getOrDefault(u.key(), List.of()),
                                           linksByKey.getOrDefault(u.key(), List.of()), u.seen()))
            .toList();
        int unseen = (int) items.stream().filter(i -> !i.seen()).count();
        return new SiteUpdates(unseen, items);
    }
}
