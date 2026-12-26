package com.rajdeep.powerprep.board;

import com.rajdeep.powerprep.common.web.CurrentUser;
import java.util.List;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PatchMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;

/**
 * The study board, one per signed-in user. Cards are named by their number (#12 is {@code /cards/12}),
 * milestones by their code ({@code /milestones/APGCL}).
 */
@RestController
@RequestMapping("/api/board")
public class BoardController {
    private final BoardService board;

    public BoardController(BoardService board) { this.board = board; }

    @GetMapping
    public BoardView.Board board(CurrentUser user) {
        return board.board(user.requireId());
    }

    /** {@code GET /api/board/for?item=C14}: the cards a chapter, topic, question or mock page links back to. */
    @GetMapping("/for")
    public List<BoardView.ItemCard> cardsFor(@RequestParam String item, CurrentUser user) {
        return board.cardsFor(user.requireId(), item);
    }

    @GetMapping("/cards/{num}")
    public BoardView.CardDetail card(@PathVariable int num, CurrentUser user) {
        return board.card(user.requireId(), num);
    }

    @PostMapping("/cards")
    @ResponseStatus(HttpStatus.CREATED)
    public BoardView.CardDetail create(@RequestBody BoardRequests.NewCard body, CurrentUser user) {
        return board.create(user.requireId(), body);
    }

    @PatchMapping("/cards/{num}")
    public BoardView.CardDetail change(@PathVariable int num, @RequestBody BoardRequests.CardChange body, CurrentUser user) {
        return board.change(user.requireId(), num, body);
    }

    @DeleteMapping("/cards/{num}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void delete(@PathVariable int num, CurrentUser user) {
        board.delete(user.requireId(), num);
    }

    @PostMapping("/cards/{num}/comments")
    @ResponseStatus(HttpStatus.CREATED)
    public BoardView.CardDetail comment(@PathVariable int num, @RequestBody BoardRequests.CommentBody body, CurrentUser user) {
        return board.comment(user.requireId(), num, body);
    }

    /** Ticks or clears one check box in the card's text; other boxes ticked at the same moment are kept. */
    @PatchMapping("/cards/{num}/tasks")
    public BoardView.CardDetail tick(@PathVariable int num, @RequestBody BoardRequests.TaskTick body, CurrentUser user) {
        return board.tick(user.requireId(), num, body);
    }

    @PatchMapping("/comments/{id}/tasks")
    public BoardView.CardDetail tickComment(@PathVariable long id, @RequestBody BoardRequests.TaskTick body, CurrentUser user) {
        return board.tickComment(user.requireId(), id, body);
    }

    @PatchMapping("/comments/{id}")
    public BoardView.CardDetail editComment(@PathVariable long id, @RequestBody BoardRequests.CommentBody body, CurrentUser user) {
        return board.editComment(user.requireId(), id, body);
    }

    @DeleteMapping("/comments/{id}")
    public BoardView.CardDetail deleteComment(@PathVariable long id, CurrentUser user) {
        return board.deleteComment(user.requireId(), id);
    }

    @PostMapping("/cards/{num}/links")
    public BoardView.CardDetail link(@PathVariable int num, @RequestBody BoardRequests.LinkBody body, CurrentUser user) {
        return board.link(user.requireId(), num, body, true);
    }

    /** Removes a link: {@code DELETE /cards/12/links?to=7&kind=BLOCKS}. */
    @DeleteMapping("/cards/{num}/links")
    public BoardView.CardDetail unlink(@PathVariable int num, @RequestParam int to,
                                       @RequestParam(defaultValue = "RELATED") String kind, CurrentUser user) {
        return board.link(user.requireId(), num, new BoardRequests.LinkBody(to, kind), false);
    }

    @PostMapping("/labels")
    @ResponseStatus(HttpStatus.CREATED)
    public BoardView.Label addLabel(@RequestBody BoardRequests.LabelBody body, CurrentUser user) {
        return board.addLabel(user.requireId(), body);
    }

    @PatchMapping("/labels/{id}")
    public BoardView.Label changeLabel(@PathVariable long id, @RequestBody BoardRequests.LabelBody body, CurrentUser user) {
        return board.changeLabel(user.requireId(), id, body);
    }

    @DeleteMapping("/labels/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void deleteLabel(@PathVariable long id, CurrentUser user) {
        board.deleteLabel(user.requireId(), id);
    }

    @PostMapping("/statuses")
    @ResponseStatus(HttpStatus.CREATED)
    public List<BoardView.Status> addStatus(@RequestBody BoardRequests.StatusBody body, CurrentUser user) {
        return board.addStatus(user.requireId(), body);
    }

    /** Returns every status, since a change can reorder them or move the default. */
    @PatchMapping("/statuses/{id}")
    public List<BoardView.Status> changeStatus(@PathVariable long id, @RequestBody BoardRequests.StatusBody body, CurrentUser user) {
        return board.changeStatus(user.requireId(), id, body);
    }

    /** Its cards move to {@code moveTo}, or to its category's default status. */
    @DeleteMapping("/statuses/{id}")
    public List<BoardView.Status> deleteStatus(@PathVariable long id, @RequestParam(required = false) Long moveTo, CurrentUser user) {
        return board.deleteStatus(user.requireId(), id, moveTo);
    }

    @PostMapping("/milestones")
    @ResponseStatus(HttpStatus.CREATED)
    public BoardView.Milestone addMilestone(@RequestBody BoardRequests.MilestoneBody body, CurrentUser user) {
        return board.addMilestone(user.requireId(), body);
    }

    @PatchMapping("/milestones/{code}")
    public BoardView.Milestone changeMilestone(@PathVariable String code, @RequestBody BoardRequests.MilestoneBody body, CurrentUser user) {
        return board.changeMilestone(user.requireId(), code, body);
    }

    @GetMapping("/milestones/{code}")
    public BoardView.MilestoneReport milestone(@PathVariable String code, CurrentUser user) {
        return board.milestoneReport(user.requireId(), code);
    }

    @GetMapping("/iterations")
    public List<BoardView.Week> iterations(CurrentUser user) {
        return board.weeks(user.requireId());
    }

    /** Cards that mention a card or an item: {@code ?target=%2312} or {@code ?target=Q482}. */
    @GetMapping("/mentions")
    public List<BoardView.Mention> mentions(@RequestParam String target, CurrentUser user) {
        return board.mentions(user.requireId(), target);
    }
}
