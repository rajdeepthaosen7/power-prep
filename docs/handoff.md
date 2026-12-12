# Session handoff (written 8 Dec 2026, 23:10 IST)

## Update 11 Dec 2026, 22:45 IST (Opus): Dashboard tab live; GATE paper totals are now a checked source of truth
- **Dashboard** (`/dashboard`, API `GET /api/dashboard`, package `dashboard`): GATE papers year by year (1-mark and 2-mark,
  solved / portal / paper), subject coverage (chapters studied/revised, past and own questions solved, GATE 1/2-mark solved,
  accuracy on the latest answer with right guesses shown apart), green heat map of GATE questions solved (subject x year),
  study calendar (Indian date; questions, chapters studied, revisions, minutes; exam days 3 Jan, 27 Jan, 7 Feb marked).
  Owner's rules (11 Dec): one dashboard, no per-exam tabs; matching set = one question (1-mark column); "guessed" right
  answers count in accuracy but are shown apart. Mockup: https://claude.ai/artifact/XkRyFkAmiSp41wh4pXjboB
- **Paper totals**: `content/gate-papers/totals.yml` (40 papers/sets, `basis` per row) -> `build_paper_totals.py` ->
  `R__gate_paper_totals.sql` -> table `gate_paper_total`. View `gate_paper_total_problem` must be empty;
  `PaperTotalsCheckTest` migrates a throwaway Postgres in the deploy workflow and fails the build otherwise.
  Adding a GATE paper = add its row to totals.yml and bump the 40 in the test.
- **Data fixes found on the way** (all live): GATE 2016 questions had the wrong topic (build_papers.py carried `tid` across
  questions: now reset per question); GATE 2007 Q22 -> 2 marks; 2015 S1-Q35 -> 1 mark; 1993 Q6 (16 questions) -> 1 mark
  (examside +1); 1995 Q2.17 -> 1 mark.
- `common.concurrent.ParallelReads` runs independent reads at once (Today and Dashboard). Golden test: 0 differences.

## Update 9 Dec 2026, 21:40 IST (Sonnet): /api/today made faster
- Owner's Server-Timing numbers showed `/api/today` used 17 database trips (about 95 ms each = 1.6 s). Fixed: the per-subject
  "first topic" query is now one query for all subjects, and the independent reads run at the same time (`TodayService`);
  Lambda pool size 2 -> 5. Output checked identical to the old code (user 4 in the e2e DB). Now 8 uses, about 4 trips deep.
- In the header, `db` is the SUM over parallel reads, so it can be larger than `total` on this endpoint.
- Other endpoints may have the same problem (many small queries). Next: check `/api/subjects`, chapter, practice and mock
  endpoints with the Timing tab. Real cure for all: Neon in Sydney (same region as Lambda) or in-memory cache of static content.

## Update 9 Dec 2026, 21:10 IST (session ...kH7TcAprF7pmHmzDFLA41, Sonnet): speed check added
- Every `/api/*` response now has a `Server-Timing` header: `db` (time using the database), `conn` (waiting for a connection),
  `app` (our code), `total`. Code: `common/timing/`. Browser: dev tools, Network, click a request, Timing tab (or `curl -D - URL`).
- Reading it: `total` is time inside the server only. If the page takes much longer than `total`, the rest is the network
  (India to Cloudflare to Sydney) or a Lambda cold start. If `db` is most of `total`, the Sydney-to-Singapore hop to Neon is the cost.
- Moving the Lambda to Singapore is NOT possible on the AWS Free plan (see `deploy/aws/README.md`). Decide after the numbers.

## Update 9 Dec 2026, 10:30 IST (session ...kH7TcAprF7pmHmzDFLA41): Task #72 Round 5 DONE, Task #72 complete
- Round 5: 21 GATE 1-mark questions written (node-mesh, coupled circuits, two-port, distribution, load flow, ELD, HVDC),
  mock `crash-r5-m2`. Left out: GATE 2023 Q32 (figure wiring unclear), and 2025 Q23 from Round 3 (data contradict).
- Next: task 2 below (old-paper 1-mark questions 1992-2006 into the revision mocks, 31 Dec - 2 Jan).

## Update 9 Dec 2026, 09:45 IST (session ...kH7TcAprF7pmHmzDFLA41): the 9 APSC skipped questions DONE
- Written from the APSC 2023 paper scans (this session has them; they are not in the repo): AEGCL Q18, Q51, Q67;
  APDCL Q5, Q13, Q15, Q20; APGCL Q12, Q19. Added to mocks `crash-r2-m4` and `crash-r3-m5`. Generator: `tools/work/t72/apsc.py`.
- Task #72 now open only for Round 5 (other session) and GATE 2025 Q23 (data contradict).

## Update 9 Dec 2026, 08:35 IST (session ...kH7TecR3Q9cjsJmjCFgoX): Task #72 Rounds 3 and 4 DONE
- Round 3: 24 questions, mock `crash-r3-m5`. Round 4: 33 questions in `crash-r4-m4` (19) and `crash-r4-m5` (14, analog).
  Round 4 had no skip list; it was built from the DB (GATE 1-mark questions of Round 4 chapters with no content). Details
  and the few left out (with reasons) are in `content/crash/README.md`. Helpers: `tools/work/t72/` (lib.py, fig.py, addmock.py).
- Tip for crops: render the page with a coordinate grid (100 dpi) before choosing the crop box; eyeballing a 75-dpi page misses.
- Still open in Task #72: GATE 2025 Q23 skipped. (APSC ones done 9 Dec, see the update above.)
- Next: task 2 in the list below (old-paper 1-mark questions into revision mocks), unless Round 5 session needs help.

## Update 9 Dec 2026, 08:15 IST (session ...kH7TecR3Q9cjsJmjCFgoX): taking Round 3 of Task #72
- No push since 8 Dec 23:28 IST and Round 3 was not pushed by its session, so this session (owner said go ahead) now does
  **Round 3**, then Round 4. Round 5 stays with ...Teg44T8VSLXWjX1xXJ. Pull before writing; never duplicate a key.

## Update 8 Dec 2026, 23:55 IST (session ...Teg44T8VSLXWjX1xXJ): Rounds 1 and 2 of Task #72 pushed
- Round 1: 6 questions + Mock `crash-r1-m5`; Round 2: 9 questions + Mock `crash-r2-m4` (deploys green).
- Agreed split: the other session does Rounds 3 and 4. **This session now takes Round 5** (GATE 1-mark questions of the
  Round 5 chapters that are still missing: ELD, HVDC, load flow, node-mesh, two-port, distribution, A/D) and leaves 3-4 alone.
- Both sessions edit `content/crash/rounds.yml` and the generated SQL: after `git pull --rebase`, re-run the build
  scripts instead of hand-merging the generated `R__*.sql` files.

## Update 8 Dec 2026, 23:45 IST: TWO sessions are doing Task #72 at the same time
- Session ...Teg44T8VSLXWjX1xXJ pushed Round 1 first (kept). Session ...kH7Tdg6XJE74tCe3Y24R8 (this note) dropped its own
  copy of Round 1 and now takes **Round 3** (then Round 4). The other session: please do **Round 2** and leave Rounds 3-4.
- Both: pull right before writing, and reuse a key if it already exists (never duplicate).

## Update 8 Dec 2026, 23:30 IST: UNBLOCKED
- Owner chose to keep the public GATE PDFs in the repo: `sources-public/gate-ee/` and `sources-public/gate-ee-old/`.
- Helper scripts and the GATE question text (OCR) are in `tools/work/` (setup in its README). Task #72 can start now.

## Update 8 Dec 2026, 23:15 IST (scheduled run): Task #72 NOT started
- This new session had no GATE PDFs (`/mnt/user-data/uploads/power-prep-git/sources/04_gate_ee/` missing) and no helper
  scripts (`/home/claude/work/` missing: gq.py, gcrop.py, r*_lib.py, qedit.py). No `sources/` or `dump/` in the repo either.
- So no questions were written (rule: do not guess content). Repo is linked at `/home/claude/pp-repo`.
- Next: the owner attaches the GATE EE PDFs (2007-2026, plus old papers) to a session; then do Task #72 as below.

Read this first in a new session, then `CLAUDE.md` and `content/crash/README.md`.

## Done in the previous session
- Old GATE EE papers 1992-2006 are all in `content/gate-papers/<year>.yml` (objective parts). Each file header lists what
  was left out and why. Progress row: `docs/pyq-plan.md` ("3. GATE EE papers"). `DUMP.md` updated.
- Official APSC 2023 answer keys applied (`content/official-keys/*.json`).
- Preview merged into main in power-prep-web (site live).

## Next tasks (in this order)
1. **Task #72: skipped crash figure questions** (~60-70). Lists: `content/crash/README.md` ("Skipped in Round 1",
   "Still skipped after the gap fill", "Skipped in Round 3", Round 4 note). For each: read the question and its figure
   from the GATE PDF, describe the figure in words in the stem (or crop it as a scan SVG, see README), solve with
   Idea / Steps / Trap / Also remember, and add it to the right `questions-crash-<round>.yml` and to `content/crash/rounds.yml`.
   Skip again only if the answer is truly unclear, and say why in the README.
2. **Old-paper 1-mark questions into revision mocks** (31 Dec - 2 Jan): reuse keys `gate<year>-q<n>` from `content/gate-papers/`.
3. Later TODOs: Paper II current affairs (waiting for SPM magazines), APDCL GS PYQs, full 100-question Paper II mocks.

## Workspace (may not exist in a new session)
- Repo: `/home/claude/pp-repo` (main; a push deploys to AWS Lambda via GitHub Actions). Frontend: `/home/claude/power-prep-web`.
- GATE PDFs are **in the repo** (owner's choice, 8 Dec 2026): `sources-public/gate-ee/` (2007-2026) and
  `sources-public/gate-ee-old/` (1992-2006). Public question papers only; personal files never go here.
- Helpers are in the repo, `tools/work/` (see its README for setup): `tools/work/gate/gq.py PAPER/Q` (OCR text of a question, with page), `gcrop.py PAPER PAGE Q` (crop),
  `tools/work/crash/r*_lib.py` (question writers), `tools/work/keys/qedit.py`, `tools/work/kcheck.cjs`.
- Nothing else should be missing now. If something is, ask the owner; do not guess content.

## Check before every push
1. Topic slugs exist in the subject's `chapters.yml`.
2. `python3 content/tools/build_sql.py <subject>`, `build_papers.py`, `build_crash.py`.
3. `node /tmp/kcheck.cjs <files>` (always with file arguments; recreate it if missing: KaTeX check of all `$...$`).
4. `mvn -q package` and the local e2e run if the workspace has it; then commit (attribution lines in CLAUDE.md rules) and push;
   confirm with `gh run list`.

## Owner's standing rules (short)
Simple English. All permissions allowed (commit, push, deploy). No fake data; full solutions with a calculator-free way;
mark answers verified (official key) or unverified. Never upload personal files (application forms, tax receipts,
anything in sources/99_personal_do_not_share). Secrets only via CloudShell, never GitHub; never read DATABASE_URL.
Do not touch Drive folder 1WHcJbfbefutrx1d_lXVxEftltP-DE_nn.

## Talking between sessions
Each session writes what it did and what is next at the top of this file (newest first) and in the README progress file,
then commits. The owner can paste a message from one session into another.
