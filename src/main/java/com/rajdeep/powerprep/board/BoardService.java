package com.rajdeep.powerprep.board;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.ConflictException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import com.rajdeep.powerprep.ref.ItemKind;
import com.rajdeep.powerprep.ref.ItemRef;
import com.rajdeep.powerprep.ref.RefCode;
import com.rajdeep.powerprep.ref.RefService;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.Clock;
import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.Set;
import java.util.regex.Pattern;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * The study board: cards in five states, with priority, weight, weekly iterations, exam milestones, labels,
 * comments, links and history. Each chapter with notes gets its own card, which moves by itself when the chapter is
 * marked studied (to Revising) and when its Mixed mock reaches 85% (to Done).
 */
@Service
public class BoardService {
    private static final Pattern MILESTONE_CODE = Pattern.compile("[A-Za-z0-9_-]{1,24}");
    private static final List<String> COLORS = List.of("gray", "red", "orange", "amber", "green", "teal", "blue", "purple", "pink");
    private static final Pattern HEX_COLOR = Pattern.compile("#[0-9a-f]{6}");
    private static final int MAX_BODY = 20_000;

    private final BoardRepository repo;
    private final RefService refs;
    private final Clock clock;

    public BoardService(BoardRepository repo, RefService refs, Clock clock) {
        this.repo = repo;
        this.refs = refs;
        this.clock = clock;
    }

    LocalDate today() { return LocalDate.now(clock.withZone(BoardRules.INDIA)); }

    // ---- the board ----

    /** The cards a content page links back to (see {@link BoardView.ItemCard}); read only, makes no cards. */
    public List<BoardView.ItemCard> cardsFor(long uid, String item) {
        RefCode code = RefCode.parse(item).orElseThrow(() -> new BadRequestException("item must be like C14, T57, Q482 or M8"));
        return repo.cardsFor(uid, code);
    }

    @Transactional
    public BoardView.Board board(long uid) {
        LocalDate today = today();
        sync(uid, today);
        return new BoardView.Board(today, BoardRules.weekOf(today), repo.cards(uid), repo.labels(uid),
            repo.milestones(uid, today), repo.statuses(uid));
    }

    /** Brings the board up to date: first-open setup, new chapter cards, cards that move by themselves, carry-over. */
    void sync(long uid, LocalDate today) {
        repo.lock(uid);
        LocalDate week = BoardRules.weekOf(today);
        BoardRepository.Pending todo = repo.pending(uid, week);
        if (todo.empty()) {
            for (BoardRules.DefaultMilestone m : BoardRules.DEFAULT_MILESTONES) repo.insertMilestone(uid, m.code(), m.title(), m.due());
            for (List<String> l : BoardRules.DEFAULT_LABELS) repo.insertLabel(uid, l.get(0), l.get(1));
        }
        if (todo.empty() || todo.statuses()) repo.insertDefaultStatuses(uid);
        if (todo.chapters()) repo.addChapterCards(uid, today, nextDue(uid, today));
        if (todo.studied() || todo.chapters()) repo.moveStudiedChapters(uid);
        if (todo.mixed() || todo.chapters()) repo.moveMixedPassed(uid);
        if (todo.mocks()) repo.moveFinishedMocks(uid);
        if (todo.carry()) repo.carryOver(uid, week);
    }

    private LocalDate nextDue(long uid, LocalDate today) {
        return repo.milestoneRows(uid).stream().filter(m -> !m.closed() && !m.dueDate().isBefore(today))
            .map(BoardRepository.MilestoneRow::dueDate).min(LocalDate::compareTo).orElse(null);
    }

    @Transactional
    public BoardView.CardDetail card(long uid, int num) {
        sync(uid, today());
        return detail(uid, num);
    }

    private BoardView.CardDetail detail(long uid, int num) {
        BoardRepository.CardRow row = row(uid, num);
        BoardView.Card card = repo.card(uid, num).orElseThrow();
        List<BoardView.Comment> comments = repo.comments(row.id());
        ItemRef item = row.itemCode() == null ? null
            : RefCode.parse(row.itemCode()).flatMap(c -> refs.many(List.of(c)).stream().findFirst()).orElse(null);
        StringBuilder all = new StringBuilder(row.bodyMd() == null ? "" : row.bodyMd());
        for (BoardView.Comment c : comments) all.append('\n').append(c.body());
        return new BoardView.CardDetail(card, row.bodyMd(), item, repo.blocks(row.id()), repo.blockedBy(row.id()),
            repo.related(row.id()), comments, repo.history(row.id()), repo.mentionsOf(uid, "#" + num, row.id()),
            resolve(uid, all.toString()));
    }

    /** What each reference in the text points to, so the site can draw it as a link. */
    Map<String, BoardView.RefInfo> resolve(long uid, String text) {
        List<MentionParser.Ref> found = MentionParser.parse(text);
        Map<String, BoardView.RefInfo> out = new LinkedHashMap<>();
        if (found.isEmpty()) return out;
        Set<Integer> nums = new LinkedHashSet<>();
        Set<RefCode> codes = new LinkedHashSet<>();
        for (MentionParser.Ref r : found) {
            if (r.kind() == MentionParser.Kind.CARD) nums.add(Integer.parseInt(r.value()));
            if (r.kind() == MentionParser.Kind.ITEM && codes.size() < RefService.MAX_CODES) RefCode.parse(r.value()).ifPresent(codes::add);
        }
        Map<Integer, BoardView.LinkedCard> cards = new HashMap<>();
        repo.cardsByNum(uid, nums).forEach(c -> cards.put(c.num(), c));
        Map<String, ItemRef> items = new HashMap<>();
        refs.many(codes).forEach(i -> items.put(i.code(), i));
        Map<String, BoardRepository.LabelRow> labels = new HashMap<>();
        repo.labelRows(uid).forEach(l -> labels.put(l.name().toLowerCase(), l));
        Map<String, BoardRepository.MilestoneRow> milestones = new HashMap<>();
        repo.milestoneRows(uid).forEach(m -> milestones.put(m.code().toUpperCase(), m));
        for (MentionParser.Ref r : found) {
            BoardView.RefInfo info = switch (r.kind()) {
                case CARD -> {
                    BoardView.LinkedCard c = cards.get(Integer.parseInt(r.value()));
                    yield c == null ? missing("CARD") : new BoardView.RefInfo("CARD", true, c.title(), c.state(), null);
                }
                case ITEM -> {
                    ItemRef i = items.get(r.value());
                    yield i == null ? missing("ITEM") : new BoardView.RefInfo("ITEM", true, i.title(), null, i);
                }
                case LABEL -> {
                    BoardRepository.LabelRow l = labels.get(r.value().toLowerCase());
                    yield l == null ? missing("LABEL") : new BoardView.RefInfo("LABEL", true, l.name(), l.color(), null);
                }
                case MILESTONE -> {
                    BoardRepository.MilestoneRow m = milestones.get(r.value().toUpperCase());
                    yield m == null ? missing("MILESTONE") : new BoardView.RefInfo("MILESTONE", true, m.title(), m.dueDate().toString(), null);
                }
            };
            out.putIfAbsent(r.token(), info);
        }
        return out;
    }

    private static BoardView.RefInfo missing(String kind) { return new BoardView.RefInfo(kind, false, null, null, null); }

    // ---- cards ----

    @Transactional
    public BoardView.CardDetail create(long uid, BoardRequests.NewCard req) {
        if (req == null) throw new BadRequestException("send the new card");
        LocalDate today = today();
        sync(uid, today);
        String title = title(req.title());
        String body = body(req.body());
        BoardRepository.StatusRow status = req.status() != null ? status(uid, req.status())
            : defaultStatus(uid, req.state() == null ? "TODO" : state(req.state()));
        String state = status.category();
        int weight = req.weight() == null ? 1 : weight(req.weight());
        LocalDate iteration = blank(req.iteration()) ? null : BoardRules.weekOf(date(req.iteration(), "iteration"));
        List<BoardRepository.MilestoneRow> mss = milestonesOf(uid, req.milestones(), req.milestone());
        LocalDate examDue = mss.stream().map(BoardRepository.MilestoneRow::dueDate).min(LocalDate::compareTo).orElse(null);
        LocalDate due = blank(req.dueDate()) ? null : date(req.dueDate(), "dueDate");
        Item item = blank(req.item()) ? new Item(null, null) : item(req.item());
        List<BoardRepository.LabelRow> labels = labels(uid, req.labels());
        boolean weak = labels.stream().anyMatch(l -> l.name().equalsIgnoreCase(BoardRules.WEAK));
        String priority = req.priority() != null ? priority(req.priority())
            : BoardRules.startPriority(examDue, nextDue(uid, today), today, weak);
        int num = repo.nextNum(uid);
        long id = repo.insertCard(uid, num, title, body, state, priority, weight, iteration, due, item.code(), item.testId(),
            status.id());
        for (BoardRepository.LabelRow l : labels) repo.setLabel(id, l.id(), true);
        for (BoardRepository.MilestoneRow m : mss) repo.setMilestone(id, m.id(), true);
        repo.event(id, "CREATED", null, status.name(), false, null);
        mentions(uid, id, num, null, body);
        return detail(uid, num);
    }

    @Transactional
    public BoardView.CardDetail change(long uid, int num, BoardRequests.CardChange req) {
        if (req == null) throw new BadRequestException("send what to change");
        LocalDate today = today();
        sync(uid, today);
        BoardRepository.CardRow old = row(uid, num);
        String title = req.title() == null ? old.title() : title(req.title());
        String body = req.body() == null ? old.bodyMd() : body(req.body());
        BoardRepository.StatusRow oldStatus = old.statusId() == null ? null : statusOrNull(uid, old.statusId());
        BoardRepository.StatusRow status = oldStatus;
        if (req.status() != null) status = status(uid, req.status());
        else if (req.state() != null && (oldStatus == null || !oldStatus.category().equals(state(req.state()))))
            status = defaultStatus(uid, state(req.state()));
        if (status == null) status = defaultStatus(uid, old.state());
        String state = status.category();
        String priority = req.priority() == null ? old.priority() : priority(req.priority());
        int weight = req.weight() == null ? old.weight() : weight(req.weight());
        LocalDate iteration = req.iteration() == null ? old.iteration()
            : blank(req.iteration()) ? null : BoardRules.weekOf(date(req.iteration(), "iteration"));
        LocalDate due = req.dueDate() == null ? old.dueDate() : blank(req.dueDate()) ? null : date(req.dueDate(), "dueDate");
        String itemCode = old.itemCode();
        Integer testId = old.testId();
        if (req.item() != null) {
            if (old.chapterId() != null) throw new BadRequestException("a chapter's own card always points to its chapter");
            Item it = blank(req.item()) ? new Item(null, null) : item(req.item());
            itemCode = it.code();
            testId = it.testId();
        }
        repo.updateCard(new BoardRepository.CardRow(old.id(), num, title, body, state, priority, weight, iteration,
            due, itemCode, old.chapterId(), testId, status.id()));

        long id = old.id();
        if (!title.equals(old.title())) repo.event(id, "TITLE", old.title(), title, false, null);
        if (!Objects.equals(body, old.bodyMd())) repo.event(id, "BODY", null, null, false, null);
        if (!Objects.equals(status.id(), old.statusId()))
            repo.event(id, "STATUS", oldStatus == null ? null : oldStatus.name(), status.name(), false, null);
        if (!priority.equals(old.priority())) repo.event(id, "PRIORITY", old.priority(), priority, false, null);
        if (weight != old.weight()) repo.event(id, "WEIGHT", String.valueOf(old.weight()), String.valueOf(weight), false, null);
        if (!Objects.equals(iteration, old.iteration())) repo.event(id, "ITERATION", str(old.iteration()), str(iteration), false, null);
        if (req.milestones() != null || req.milestone() != null) {
            Set<Long> now = new LinkedHashSet<>();
            milestonesOf(uid, req.milestones(), req.milestone()).forEach(m -> now.add(m.id()));
            Set<Long> before = new LinkedHashSet<>(repo.milestoneIdsOf(id));
            Map<Long, String> codes = new HashMap<>();
            repo.milestoneRows(uid).forEach(m -> codes.put(m.id(), m.code()));
            for (Long m : before) if (!now.contains(m)) { repo.setMilestone(id, m, false); repo.event(id, "MILESTONE", codes.get(m), null, false, null); }
            for (Long m : now) if (!before.contains(m)) { repo.setMilestone(id, m, true); repo.event(id, "MILESTONE", null, codes.get(m), false, null); }
        }
        if (!Objects.equals(due, old.dueDate())) repo.event(id, "DUE", str(old.dueDate()), str(due), false, null);
        if (!Objects.equals(itemCode, old.itemCode())) repo.event(id, "ITEM", old.itemCode(), itemCode, false, null);
        if (req.labels() != null) {
            Set<Long> now = new LinkedHashSet<>();
            labels(uid, req.labels()).forEach(l -> now.add(l.id()));
            Set<Long> before = new LinkedHashSet<>(repo.labelIdsOf(id));
            Map<Long, String> names = new HashMap<>();
            repo.labelRows(uid).forEach(l -> names.put(l.id(), l.name()));
            for (Long l : before) if (!now.contains(l)) { repo.setLabel(id, l, false); repo.event(id, "LABEL", names.get(l), null, false, null); }
            for (Long l : now) if (!before.contains(l)) { repo.setLabel(id, l, true); repo.event(id, "LABEL", null, names.get(l), false, null); }
        }
        if (!Objects.equals(body, old.bodyMd())) mentions(uid, id, num, null, body);
        return detail(uid, num);
    }

    @Transactional
    public void delete(long uid, int num) {
        repo.lock(uid);
        BoardRepository.CardRow row = row(uid, num);
        if (row.chapterId() != null) throw new ConflictException("A chapter's own card can't be deleted; move it to Done instead");
        repo.deleteCard(row.id());
    }

    // ---- comments ----

    @Transactional
    public BoardView.CardDetail comment(long uid, int num, BoardRequests.CommentBody req) {
        repo.lock(uid);
        BoardRepository.CardRow row = row(uid, num);
        String body = commentBody(req);
        long cid = repo.insertComment(row.id(), body);
        mentions(uid, row.id(), num, cid, body);
        return detail(uid, num);
    }

    @Transactional
    public BoardView.CardDetail editComment(long uid, long commentId, BoardRequests.CommentBody req) {
        repo.lock(uid);
        long cardId = repo.commentCard(uid, commentId).orElseThrow(() -> new NotFoundException("comment not found"));
        String body = commentBody(req);
        repo.updateComment(commentId, body);
        int num = numOf(uid, cardId);
        mentions(uid, cardId, num, commentId, body);
        return detail(uid, num);
    }

    @Transactional
    public BoardView.CardDetail deleteComment(long uid, long commentId) {
        repo.lock(uid);
        long cardId = repo.commentCard(uid, commentId).orElseThrow(() -> new NotFoundException("comment not found"));
        int num = numOf(uid, cardId);
        repo.deleteComment(commentId);
        return detail(uid, num);
    }

    // ---- check boxes ----

    /** Ticks or clears one check box. The lock and the one-line change keep two quick ticks from undoing each other. */
    @Transactional
    public BoardView.CardDetail tick(long uid, int num, BoardRequests.TaskTick req) {
        repo.lock(uid);
        BoardRepository.CardRow row = row(uid, num);
        String body = ticked(row.bodyMd(), req);
        if (!body.equals(row.bodyMd())) repo.setBody(row.id(), body);
        return detail(uid, num);
    }

    @Transactional
    public BoardView.CardDetail tickComment(long uid, long commentId, BoardRequests.TaskTick req) {
        repo.lock(uid);
        long cardId = repo.commentCard(uid, commentId).orElseThrow(() -> new NotFoundException("comment not found"));
        String old = repo.commentText(commentId);
        String body = ticked(old, req);
        if (!body.equals(old)) repo.setCommentText(commentId, body);
        return detail(uid, numOf(uid, cardId));
    }

    private static String ticked(String text, BoardRequests.TaskTick req) {
        if (req == null || req.line() == null || req.text() == null || req.done() == null)
            throw new BadRequestException("send the check box's line, its text and whether it is ticked");
        return TaskList.set(text, req.line(), req.text(), req.done())
            .orElseThrow(() -> new ConflictException("This text was changed somewhere else, so the tick was not saved. The newest text is shown now; tick it again."));
    }

    /** Saves who mentions whom, and notes "mentioned in #n" on cards that are newly mentioned. */
    private void mentions(long uid, long cardId, int num, Long commentId, String text) {
        List<String> targets = MentionParser.targets(text).stream().filter(t -> !t.equals("#" + num)).toList();
        List<String> added = repo.replaceMentions(uid, cardId, commentId, targets);
        for (String t : added) {
            if (!t.startsWith("#")) continue;
            repo.cardId(uid, Integer.parseInt(t.substring(1)))
                .ifPresent(target -> repo.event(target, "MENTIONED", null, "#" + num, false, commentId == null ? "in the card" : "in a comment"));
        }
    }

    // ---- links ----

    @Transactional
    public BoardView.CardDetail link(long uid, int num, BoardRequests.LinkBody req, boolean add) {
        repo.lock(uid);
        if (req == null || req.to() == null) throw new BadRequestException("say which card to link to");
        if (req.to() == num) throw new BadRequestException("a card can't be linked to itself");
        String kind = req.kind() == null ? "RELATED" : req.kind().trim().toUpperCase();
        long a = row(uid, num).id();
        long b = repo.cardId(uid, req.to()).orElseThrow(() -> new NotFoundException("card #" + req.to() + " was not found"));
        long from, to;
        String stored;
        switch (kind) {
            case "BLOCKS" -> { from = a; to = b; stored = "BLOCKS"; }
            case "BLOCKED_BY" -> { from = b; to = a; stored = "BLOCKS"; }
            case "RELATED" -> { from = Math.min(a, b); to = Math.max(a, b); stored = "RELATED"; }
            default -> throw new BadRequestException("kind must be BLOCKS, BLOCKED_BY or RELATED");
        }
        boolean changed = add ? repo.link(from, to, stored) : repo.unlink(from, to, stored);
        if (changed) {
            String other = "#" + req.to();
            String mine = "#" + num;
            repo.event(a, "LINK", add ? null : kind + " " + other, add ? kind + " " + other : null, false, null);
            String back = switch (kind) { case "BLOCKS" -> "BLOCKED_BY"; case "BLOCKED_BY" -> "BLOCKS"; default -> "RELATED"; };
            repo.event(b, "LINK", add ? null : back + " " + mine, add ? back + " " + mine : null, false, null);
        }
        return detail(uid, num);
    }

    // ---- labels ----

    @Transactional
    public BoardView.Label addLabel(long uid, BoardRequests.LabelBody req) {
        repo.lock(uid);
        if (req == null) throw new BadRequestException("send the label");
        String name = labelName(req.name());
        if (repo.labelNameTaken(uid, name, 0)) throw new ConflictException("you already have a label called " + name);
        long id = repo.insertLabel(uid, name, color(req.color()));
        repo.updateLabel(id, name, color(req.color()), description(req.description()), Boolean.TRUE.equals(req.archived()));
        if (Boolean.TRUE.equals(req.starred()) || req.priority() != null) reorder(uid, id, true, req.priority());
        return label(uid, id);
    }

    @Transactional
    public BoardView.Label changeLabel(long uid, long id, BoardRequests.LabelBody req) {
        repo.lock(uid);
        BoardRepository.LabelRow l = repo.labelRow(uid, id).orElseThrow(() -> new NotFoundException("label not found"));
        String name = req == null || req.name() == null ? l.name() : labelName(req.name());
        String color = req == null || req.color() == null ? l.color() : color(req.color());
        String description = req == null || req.description() == null ? l.description() : description(req.description());
        boolean archived = req == null || req.archived() == null ? l.archived() : req.archived();
        if (repo.labelNameTaken(uid, name, id)) throw new ConflictException("you already have a label called " + name);
        repo.updateLabel(id, name, color, description, archived);
        if (req != null && (req.starred() != null || req.priority() != null)) {
            boolean starred = req.starred() != null ? req.starred() : true;
            reorder(uid, id, starred, req.priority());
        }
        return label(uid, id);
    }

    @Transactional
    public void deleteLabel(long uid, long id) {
        repo.lock(uid);
        repo.labelRow(uid, id).orElseThrow(() -> new NotFoundException("label not found"));
        repo.deleteLabel(id);
        reorder(uid, -1, false, null);
    }

    private BoardView.Label label(long uid, long id) {
        return repo.labels(uid).stream().filter(x -> x.id() == id).findFirst().orElseThrow();
    }

    /**
     * Stars or unstars a label and puts it at {@code place} in the priority order (1 first; null keeps its place,
     * or puts a newly starred label last). The order is kept as 1, 2, 3 ... with no gaps.
     */
    private void reorder(long uid, long id, boolean starred, Integer place) {
        List<Long> order = new ArrayList<>(repo.labelRows(uid).stream().filter(l -> l.priority() != null)
            .map(BoardRepository.LabelRow::id).toList());
        int was = order.indexOf(id);
        if (starred) {
            if (place != null) {
                if (place < 1) throw new BadRequestException("priority starts at 1");
                order.remove(id);
                order.add(Math.min(place - 1, order.size()), id);
            } else if (was < 0) {
                order.add(id);
            }
        } else {
            order.remove(id);
        }
        repo.setLabelPriorities(uid, order);
    }

    // ---- statuses ----

    @Transactional
    public List<BoardView.Status> addStatus(long uid, BoardRequests.StatusBody req) {
        sync(uid, today());
        if (req == null) throw new BadRequestException("send the status");
        String name = statusName(req.name());
        if (repo.statusRows(uid).stream().anyMatch(s -> s.name().equalsIgnoreCase(name)))
            throw new ConflictException("you already have a status called " + name);
        String category = req.category() == null ? "TODO" : state(req.category());
        long id = repo.insertStatus(uid, name, color(req.color()), category, description(req.description()));
        if (req.position() != null) place(uid, id, category, req.position());
        if (Boolean.TRUE.equals(req.makeDefault())) repo.makeDefaultStatus(uid, id, category);
        return repo.statuses(uid);
    }

    @Transactional
    public List<BoardView.Status> changeStatus(long uid, long id, BoardRequests.StatusBody req) {
        sync(uid, today());
        if (req == null) throw new BadRequestException("send what to change");
        BoardRepository.StatusRow s = status(uid, id);
        String name = req.name() == null ? s.name() : statusName(req.name());
        if (repo.statusRows(uid).stream().anyMatch(x -> x.id() != id && x.name().equalsIgnoreCase(name)))
            throw new ConflictException("you already have a status called " + name);
        String category = req.category() == null ? s.category() : state(req.category());
        if (!category.equals(s.category()) && s.isDefault())
            throw new ConflictException(s.name() + " is the default " + BoardRules.categoryName(s.category())
                + " status. Make another status the default first, then move this one.");
        repo.updateStatus(id, name, req.color() == null ? s.color() : color(req.color()), category,
            req.description() == null ? s.description() : description(req.description()));
        if (!category.equals(s.category())) {
            repo.setCategoryOfCards(id, category);
            place(uid, id, category, req.position() == null ? Integer.MAX_VALUE : req.position());
            repo.orderStatuses(repo.statusRows(uid).stream().filter(x -> x.category().equals(s.category()))
                .map(BoardRepository.StatusRow::id).toList());
        } else if (req.position() != null) {
            place(uid, id, category, req.position());
        }
        if (Boolean.TRUE.equals(req.makeDefault())) repo.makeDefaultStatus(uid, id, category);
        return repo.statuses(uid);
    }

    @Transactional
    public List<BoardView.Status> deleteStatus(long uid, long id, Long moveTo) {
        sync(uid, today());
        BoardRepository.StatusRow s = status(uid, id);
        if (s.isDefault())
            throw new ConflictException(s.name() + " is the default " + BoardRules.categoryName(s.category())
                + " status. Make another status the default first, then delete this one.");
        BoardRepository.StatusRow to = moveTo == null ? defaultStatus(uid, s.category()) : status(uid, moveTo);
        if (to.id() == id) throw new BadRequestException("move its cards to another status");
        repo.moveCardsToStatus(id, to.id(), to.category());
        repo.deleteStatus(id);
        List<Long> left = repo.statusRows(uid).stream().filter(x -> x.category().equals(s.category()))
            .map(BoardRepository.StatusRow::id).toList();
        repo.orderStatuses(left);
        return repo.statuses(uid);
    }

    /** Puts a status at {@code position} among its category's statuses (0 first) and numbers them again. */
    private void place(long uid, long id, String category, int position) {
        List<Long> ids = new ArrayList<>(repo.statusRows(uid).stream().filter(x -> x.category().equals(category))
            .map(BoardRepository.StatusRow::id).toList());
        ids.remove(id);
        ids.add(Math.max(0, Math.min(position, ids.size())), id);
        repo.orderStatuses(ids);
    }

    private BoardRepository.StatusRow status(long uid, long id) {
        return Optional.ofNullable(statusOrNull(uid, id)).orElseThrow(() -> new NotFoundException("status not found"));
    }

    private BoardRepository.StatusRow statusOrNull(long uid, long id) {
        return repo.statusRows(uid).stream().filter(s -> s.id() == id).findFirst().orElse(null);
    }

    private BoardRepository.StatusRow defaultStatus(long uid, String category) {
        return repo.statusRows(uid).stream().filter(s -> s.category().equals(category) && s.isDefault()).findFirst()
            .orElseThrow(() -> new ConflictException("no default status for " + BoardRules.categoryName(category)));
    }

    private static String statusName(String n) {
        if (n == null || n.isBlank()) throw new BadRequestException("a status needs a name");
        String s = n.strip();
        if (s.length() > 32 || s.contains("\n")) throw new BadRequestException("a status name is 1 to 32 characters");
        return s;
    }

    // ---- milestones ----

    @Transactional
    public BoardView.Milestone addMilestone(long uid, BoardRequests.MilestoneBody req) {
        repo.lock(uid);
        if (req == null) throw new BadRequestException("send the milestone");
        String code = msCodeText(req.code());
        if (repo.milestoneRows(uid).stream().anyMatch(m -> m.code().equalsIgnoreCase(code)))
            throw new ConflictException("you already have a milestone %" + code);
        repo.insertMilestoneReturning(uid, code, title(req.title()), date(req.dueDate(), "dueDate"));
        return repo.milestone(uid, code, today()).orElseThrow();
    }

    @Transactional
    public BoardView.Milestone changeMilestone(long uid, String code, BoardRequests.MilestoneBody req) {
        repo.lock(uid);
        BoardRepository.MilestoneRow m = milestone(uid, code);
        if (req == null) throw new BadRequestException("send what to change");
        String newCode = req.code() == null ? m.code() : msCodeText(req.code());
        if (!newCode.equalsIgnoreCase(m.code()) && repo.milestoneRows(uid).stream().anyMatch(x -> x.code().equalsIgnoreCase(newCode)))
            throw new ConflictException("you already have a milestone %" + newCode);
        repo.updateMilestone(m.id(), newCode, req.title() == null ? m.title() : title(req.title()),
            req.dueDate() == null ? m.dueDate() : date(req.dueDate(), "dueDate"),
            req.closed() == null ? m.closed() : req.closed());
        return repo.milestone(uid, newCode, today()).orElseThrow();
    }

    @Transactional
    public BoardView.MilestoneReport milestoneReport(long uid, String code) {
        LocalDate today = today();
        sync(uid, today);
        BoardView.Milestone m = repo.milestone(uid, code, today).orElseThrow(() -> new NotFoundException("milestone %" + code + " was not found"));
        int doneLast4 = repo.doneWeightBetween(uid, today.minusDays(27), today.plusDays(1));
        BigDecimal pace = BigDecimal.valueOf(doneLast4).divide(BigDecimal.valueOf(4), 1, RoundingMode.HALF_UP);
        int left = m.weight() - m.doneWeight();
        double weeksLeft = Math.max(0, m.daysLeft()) / 7.0;
        Boolean onTrack = left == 0 ? Boolean.TRUE
            : doneLast4 == 0 ? null
            : pace.doubleValue() * weeksLeft >= left;
        // Points: the day the milestone's first card was made, every Monday after it, today, and the exam day.
        LocalDate first = repo.firstCardDay(m.id());
        LocalDate start = first == null || first.isAfter(today) ? today : first;
        LocalDate end = m.dueDate().isBefore(start) ? start : m.dueDate();
        java.util.TreeSet<LocalDate> days = new java.util.TreeSet<>();
        days.add(start);
        for (LocalDate d = BoardRules.weekOf(start).plusWeeks(1); d.isBefore(end) && days.size() < 104; d = d.plusWeeks(1)) days.add(d);
        if (!today.isAfter(end)) days.add(today);
        days.add(end);
        List<LocalDate> all = new ArrayList<>(days);
        List<Integer> lefts = repo.leftOn(m.id(), all.stream().filter(d -> !d.isAfter(today)).toList());
        int startLeft = lefts.isEmpty() ? left : lefts.get(0);
        long span = Math.max(1, ChronoUnit.DAYS.between(start, end));
        List<BoardView.BurnPoint> burn = new ArrayList<>();
        for (int i = 0; i < all.size(); i++) {
            LocalDate d = all.get(i);
            long gone = Math.min(span, ChronoUnit.DAYS.between(start, d));
            BigDecimal ideal = BigDecimal.valueOf(startLeft).multiply(BigDecimal.valueOf(span - gone))
                .divide(BigDecimal.valueOf(span), 1, RoundingMode.HALF_UP);
            burn.add(new BoardView.BurnPoint(d, i < lefts.size() ? lefts.get(i) : null, ideal));
        }
        return new BoardView.MilestoneReport(m, pace, onTrack, burn);
    }

    // ---- iterations and mentions ----

    @Transactional
    public List<BoardView.Week> weeks(long uid) {
        LocalDate today = today();
        sync(uid, today);
        LocalDate week = BoardRules.weekOf(today);
        LocalDate first = repo.firstDay(uid);
        LocalDate from = first == null ? week : BoardRules.weekOf(first);
        if (from.isBefore(week.minusWeeks(52))) from = week.minusWeeks(52);
        if (from.isAfter(week)) from = week;
        return repo.weeks(uid, from, week.plusWeeks(1), week);
    }

    @Transactional(readOnly = true)
    public List<BoardView.Mention> mentions(long uid, String target) {
        String t = target == null ? "" : target.trim();
        if (t.startsWith("#")) {
            try {
                return repo.mentionsOf(uid, "#" + Integer.parseInt(t.substring(1)), null);
            } catch (NumberFormatException e) {
                throw new BadRequestException("say a card like #12 or an item like Q482");
            }
        }
        RefCode c = RefCode.parse(t).orElseThrow(() -> new BadRequestException("say a card like #12 or an item like Q482"));
        return repo.mentionsOf(uid, c.code(), null);
    }

    // ---- checking what was sent ----

    private record Item(String code, Integer testId) {}

    private Item item(String text) {
        RefCode c = RefCode.parse(text).orElseThrow(() -> new BadRequestException("item must be an item number like C14, T57, Q482 or M8"));
        if (refs.many(List.of(c)).isEmpty()) throw new BadRequestException(c.code() + " was not found");
        Integer testId = c.kind() == ItemKind.MOCK
            ? repo.testIdByNum(c.num()).orElseThrow(() -> new BadRequestException(c.code() + " is not a mock you can take"))
            : null;
        return new Item(c.code(), testId);
    }

    private BoardRepository.CardRow row(long uid, int num) {
        return repo.cardRow(uid, num).orElseThrow(() -> new NotFoundException("card #" + num + " was not found"));
    }

    private int numOf(long uid, long cardId) {
        return repo.numOf(uid, cardId).orElseThrow(() -> new NotFoundException("card not found"));
    }

    private BoardRepository.MilestoneRow milestone(long uid, String code) {
        String c = code.trim().replaceFirst("^%", "");
        return repo.milestoneRows(uid).stream().filter(m -> m.code().equalsIgnoreCase(c)).findFirst()
            .orElseThrow(() -> new NotFoundException("milestone %" + c + " was not found"));
    }

    /** The exams a card should count for: {@code codes} when sent, else the one {@code code} ("" for none). */
    private List<BoardRepository.MilestoneRow> milestonesOf(long uid, List<String> codes, String code) {
        List<String> want = codes != null ? codes : blank(code) ? List.of() : List.of(code);
        List<BoardRepository.MilestoneRow> out = new ArrayList<>();
        for (String c : want) {
            if (blank(c)) continue;
            BoardRepository.MilestoneRow m = milestone(uid, c);
            if (!out.contains(m)) out.add(m);
        }
        return out;
    }

    private List<BoardRepository.LabelRow> labels(long uid, List<String> names) {
        if (names == null || names.isEmpty()) return List.of();
        Map<String, BoardRepository.LabelRow> byName = new HashMap<>();
        repo.labelRows(uid).forEach(l -> byName.put(l.name().toLowerCase(), l));
        List<BoardRepository.LabelRow> out = new ArrayList<>();
        for (String n : names) {
            if (n == null) continue;
            String key = n.trim().replaceFirst("^~", "").replaceAll("^\"|\"$", "").toLowerCase();
            BoardRepository.LabelRow l = Optional.ofNullable(byName.get(key))
                .orElseThrow(() -> new BadRequestException("no label called " + n.trim()));
            if (out.contains(l)) continue;
            // A card keeps one label of each scope (topic::A and topic::B): the one named later wins.
            String scope = BoardRules.scopeOf(l.name());
            if (scope != null) out.removeIf(o -> scope.equals(BoardRules.scopeOf(o.name())));
            out.add(l);
        }
        return out;
    }

    private static String title(String t) {
        if (t == null || t.isBlank()) throw new BadRequestException("a title is needed");
        String s = t.strip();
        if (s.length() > 200) throw new BadRequestException("keep the title to 200 characters");
        return s;
    }

    private static String body(String b) {
        if (b == null || b.isBlank()) return null;
        if (b.length() > MAX_BODY) throw new BadRequestException("keep the text to 20000 characters");
        return b;
    }

    private static String commentBody(BoardRequests.CommentBody req) {
        if (req == null || req.body() == null || req.body().isBlank()) throw new BadRequestException("write the comment first");
        if (req.body().length() > MAX_BODY) throw new BadRequestException("keep the comment to 20000 characters");
        return req.body();
    }

    private static String state(String s) {
        String v = s.trim().toUpperCase().replace(' ', '_');
        if (v.equals("TO_DO")) v = "TODO";
        if (!BoardRules.STATES.contains(v)) throw new BadRequestException("state must be one of " + BoardRules.STATES);
        return v;
    }

    private static String priority(String p) {
        String v = p.trim().toUpperCase();
        if (!BoardRules.PRIORITIES.contains(v)) throw new BadRequestException("priority must be one of " + BoardRules.PRIORITIES);
        return v;
    }

    private static int weight(int w) {
        if (w < 1 || w > 5) throw new BadRequestException("weight must be 1 to 5");
        return w;
    }

    private static String labelName(String n) {
        if (n == null || n.isBlank()) throw new BadRequestException("a label needs a name");
        String s = n.strip().replaceFirst("^~", "");
        if (s.isEmpty() || s.length() > 40 || s.contains("\"") || s.contains("\n")) throw new BadRequestException("a label name is 1 to 40 characters, with no quote marks");
        if (s.startsWith("::") || s.endsWith("::")) throw new BadRequestException("a scoped label is written like topic::Machines");
        return s;
    }

    private static String description(String d) {
        if (d == null || d.isBlank()) return null;
        String s = d.strip();
        if (s.length() > 300) throw new BadRequestException("keep the description to 300 characters");
        return s;
    }

    private static String color(String c) {
        if (c == null || c.isBlank()) return "gray";
        String v = c.trim().toLowerCase();
        if (!COLORS.contains(v) && !HEX_COLOR.matcher(v).matches())
            throw new BadRequestException("colour must be one of " + COLORS + " or a code like #1f75cb");
        return v;
    }

    private static String msCodeText(String c) {
        String v = c == null ? "" : c.trim().replaceFirst("^%", "");
        if (!MILESTONE_CODE.matcher(v).matches()) throw new BadRequestException("a milestone code is 1 to 24 letters, digits, - or _ (like APGCL)");
        return v;
    }

    private static LocalDate date(String s, String field) {
        if (s == null || s.isBlank()) throw new BadRequestException(field + " is needed, like 2027-01-03");
        try {
            return LocalDate.parse(s.trim());
        } catch (DateTimeParseException e) {
            throw new BadRequestException(field + " must be a date like 2027-01-03");
        }
    }

    private static boolean blank(String s) { return s == null || s.isBlank(); }

    private static String str(Object o) { return o == null ? null : o.toString(); }
}
