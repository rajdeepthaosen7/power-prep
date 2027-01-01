# Power Prep - project rules

Electrical Engineering prep hub for the APSC power-sector exams (APGCL / APDCL / AEGCL Assistant Manager, Electrical).
The owner uses this as his main exam prep tool. It is serious work: **no placeholders, no fake data.**
If anything is missing (a source file, an answer key, a syllabus item), ask the owner instead of guessing.

## APSC exam format (owner's rules)
- APSC asks **MCQ only** (no NAT, no MSQ). NAT questions from GATE are kept for practice only.
- **No calculator** in the APSC exam. Every analysis must also show the calculator-free way: easy numbers,
  approximation, ratios, option elimination, unit/limit checks. Notes should teach these mental-math shortcuts.
- Practice questions written by us must be MCQ with numbers that can be worked by hand.

## Mock tests (Tests tab, owner's rules)
- **Always study the APSC papers first** (`sources/03_apsc_papers`, OCR in the workspace) before setting a mock: copy their
  style (4 options, short stems, easy hand numbers, some "None of the above", textbook theory one-liners, GATE questions turned into MCQ).
- APSC format: 100 Q in 2 h (72 s per question), +1 / −0.25 (Paper I: 1.5 marks, same 25 % negative). Mocks use +1 / −0.25.
- Mock time is per question (build_sql.py `mock_minutes`, see content/analysis/README.md "Test timing"): one-liner 0.5 min;
  1-mark numerical 1.05 (APSC) / 1.8 (GATE); 2-mark 2.09 / 3.6. PYQ mock = GATE pace, Mixed = APSC pace, Fresh = the middle.
  Every test can also be taken as REVISION (no timer).
- **What the portal must cover (owner, 5 Dec 2026):** APSC has no calculator, so (1) every GATE EE 1-mark question of the
  syllabus; (2) GATE 2-mark questions only when they are doable by hand in about 2 minutes (clean numbers, no long
  arithmetic); (3) the one-liners likely to come, taken from APSC PYQs of all exams (AM, normal engineering service, JE, etc.)
  and from web search. A 2-mark GATE question that needs a calculator stays out of the mocks (it may stay in Study, marked so).
- **A mock holds past questions only (owner, 25 Dec 2026: "APSC dont ask new question, so generated question are okay for
  understand concepts but for mock and marks perspective, I think only PYQs must be there").** This is for every exam mock: Paper I
  and Paper II, full and half, made on press (package `studiedmock`), and everything on the week plan. When past questions run
  short they come back on other days (new and wrong ones first, never twice in one mock, also not as a copy under another number: `SameQuestions`); never fill with ours, use fewer and say so.
  The electrical mock is 80 new, 10 weak (wrong, guessed or left blank in a mock) and 10 right before, oldest first, each at
  least a day old; the half one 40, 5 and 5 (owner, 25 Dec 2026). New ones fill in when there are too few (`ApgclMockPicker`).
  Our own questions are for practice sets, and the page marks them as ours. Current affairs is practice only. The chapter mocks
  below (Fresh, Mixed) and the older `gs-model-*` papers stay as practice.
- **Old current affairs** (owner, 26 Dec 2026: "is this not an old current affairs? is it relevant? if not please mind it with a tag"):
  a past question about the news of one year gets `news: {year: 2023, over: true}` in its question file (year of the event, checked
  at a source). `over: true` = only news of that year (a rescue operation, one year's award): tagged, and left out of the mocks made on
  press. `over: false` = the fact lasts (a "first in India", a scheme still running, a language's status): tagged, and may still come.
  No mark for what is still in the news now, or for plain science and history. Real papers and practice sets keep every question.
  The tag shows in Study, prepare mode, the retest list, the bank and after a mock, never during one.
- **Linked questions stay together** (owner, 28 Dec 2026: "the second question from that linked question is only given in mock"; "please make
  sure this dont happpen in future"). Questions that share one statement, data or figure (GATE 2003 to 2013: "Common Data", "Linked Answer"; also a
  passage with blanks) are one set in `content/linked.yml` (-> `python3 content/tools/build_linked.py` -> `R__content_zzzz_linked.sql`, table
  `question_linked`, V30). (1) A new linked question goes in only with all its parts and a line there; the build and `LinkedCheckTest` stop otherwise.
  (2) Every part has the whole statement, its data and its figure in its own stem (a figure belongs to one question: copy the file as `<key>-s.svg`),
  never "see the previous question", and never the answer of an earlier part. (3) Everything the portal puts together takes all parts, side by side and
  in order, or none: a picker asks `SameQuestions.partsOf(id)` (empty = leave it out) and counts every part as a question; other sets go through
  `LinkedQuestions`. A new kind of mock needs the same call. A set of mistakes keeps only the parts that went wrong, side by side.
- **Papers kept unseen** (owner, 28 Dec 2026: GATE 2025 and 2026 "should remain untouched until then"): table `sealed_paper` (`R__sealed_papers.sql`) holds the
  GATE years (2022 and 2024 too, from 4 January 2027), from which day each is kept and the day it opens again; view `sealed_question` lists their questions (not those an APSC paper asked too) and empties by
  itself. Everything the portal puts together by itself must leave them out: `q.id NOT IN (SELECT question_id FROM sealed_question)`
  (mocks, Office, subject and chapter sets, mistakes). Whole papers, a year range picked by hand and the chapters keep them. The ready-made
  chapter and crash mocks are cleaned by `afterMigrateApplied__sealed_papers.sql` at a release and by `SealedPapers.CLEAN_TEST` when one is started. A new kind of mock needs the same line.
- **Growing GATE mocks** (owner, 28 Dec 2026): six whole GATE papers for January, past questions of 2010 to 2021 only (2022 is taken whole on 26 January, 31 Dec 2026). Each takes the next chapters of every subject (29 Dec 2026); the old ones get 0, 10, then 20 marks, wrong questions first, and only those can come twice.
  Inside a chapter the questions are spread over its topics (31 Dec 2026).
  The chapters come base first, by what GATE asks and not by the order of the books, and each of the 26 ideas GATE repeats
  (`studiedmock/RepeatedIdea`) comes at least once (1 Jan 2027). The same chapter list is in `src/gatePlan.ts` of power-prep-web
  (`studiedmock/GrowingMock` = the parts, `GrowingMockPicker` = the mix; days on the web page `/gate`). `GET /api/pyq/tracker` = every
  GATE past question with the user's latest answer, shown on `/gate/pyqs`.
- **GATE mode of a chapter** (owner, 1 Jan 2027: "GATE mode on each chapter", "emphasising on GATE's preference"): a view on the notes that exist, not new notes.
  In a note, `<!-- gate: skip -->` under a heading leaves that part out of GATE mode only (no GATE paper since 1992 asked it; never a part that
  a question or the lesson's summary box needs), and `<!-- paper: 2022 -->` above a worked example says it is a question of that paper. Worked examples
  and years of the papers kept unseen are taken out by the page. Marks, repeated ideas and the order of questions: `src/gateChapters.ts` of
  power-prep-web (done: the chapters of growing mocks 1 to 6). `exam:` markers are for the APSC view and stay as they are.
- **Three mocks per chapter**: PYQ only, fresh only (our questions), mixed (about half each). Defined in `<chapter>/mocks.yml`.
- **Question count follows coverage**, never a fixed number: every concept of the chapter at least once.
- Our questions live in `<chapter>/practice-*.yml` (no sources, origin PRACTICE). They are shown only inside tests, never in Study or PYQ.
  NAT PYQs get 4 `options` so tests can ask them as MCQ (Study still asks them as NAT).
- Subject-wise mock: only after **all** chapters of that subject are ready.

## Crash course (from 5 Dec 2026; exam 3 Jan 2027): the current priority
Mocks only, all 9 subjects mixed, round by round. Progress file and rules: `content/crash/README.md` (read it first).

## Prep strategy (owner's rule: every build decision must serve this)
Full doc: https://claude.ai/artifact/BjEpYbj8eGATVTrSGrfNmJ
- Target 80+/100 in APSC AM (100 MCQs, 2 h, no calculator, -0.25). Skip no subject.
- Subject order: Circuits, Machines, Power Systems, Measurements, Control, Power Electronics, Analog & Digital, Signals, EMF.
- Two tracks (from 26 Nov 2026): Circuits = main track; Power Systems in parallel. PS order: first the chapters that need no AC theory
  (generation & economics, insulators, cables & grounding, line parameters, protection & breakers, HVDC); AC-heavy PS chapters
  (per unit, line performance, power flow, compensation, load flow, ELD, LFC, stability, faults) after Circuits phasors and 3-phase.
  Build alternately (one Circuits chapter, one PS chapter) and keep both at least a week ahead.
- Chapter loop: notes + one-page short note -> PYQs (attempt first) -> mistake log -> 3 mocks (PYQ, Fresh, Mixed) -> revision after 1, 7, 21 days.
  A chapter is done at 85%+ on its Mixed mock.
- Phases: learn (~16 weeks), test (subject + full mocks), sharpen (short notes + mistake log + full mocks).
- Content stays at least one week ahead of the owner's study. Full notes for heavy subjects (Power Systems, Machines, Circuits, Control);
  shorter exam-focused notes for light ones (EMF, Measurements). Every chapter keeps its 3 mocks.
- The owner's time goes to studying, not building: build only what the loop needs, keep it simple.

## Where APSC questions come from (Analysis 1-to-1, 27 Nov 2026)
Doc: https://claude.ai/artifact/6okvjysxivqE27LCp5rjZz. Data: `content/analysis/apsc-2023-sources.csv` (one row per question,
with `gate_marks`) and `content/analysis/chapter-map.csv` (every question placed in a portal chapter, with `in_portal`).
Patterns and best practices: `content/analysis/README.md`.
- APGCL 2023: 74 of 100 are word-for-word GATE EE (43 of them from GATE 1992-2006). APDCL and AEGCL 2023: only 10 each are
  word-for-word GATE EE; 41 more (between them) are JE/AE/PSU, ESE or GATE EC PYQs (GATE EC for Signals and Control); most of
  the rest are one-line facts in question-bank wording. Traced: APGCL 95, APDCL 67, AEGCL 72 of 100.
- APSC takes GATE 1-mark and 2-mark questions alike (51 vs 47 of the 101 copied), never the old 5-mark descriptive ones.
  So chapters include 2-mark GATE PYQs too, with a calculator-free way.
- When writing a chapter: start from its rows in `chapter-map.csv`. Every APSC 2023 question in it goes in. Its earlier
  source goes in as an extra `sources` entry when it is GATE EE or ESE EE (e.g. APGCL 2023 Q36 + GATE 2005); for other exams
  (ESE E&T, JE/AE/PSU, GATE EC) add an "**Asked before:**" line in the solution, because build_sql.py only knows GATE/ESE EE
  titles. Write any traced GATE EE PYQ that is not in the portal yet. Then set `in_portal` in the map.
- Coupled-coil questions APDCL Q43 and AEGCL Q84 live in Circuits Ch1; Ch9 (coupled circuits) links to them, no copies.
- PYQ mock: draw on all GATE EE years, old ones (1991-2006) included. Fresh mock: APDCL/AEGCL style (one-line facts and
  hand-worked textbook numericals). Mixed mock: about half each, as before.
- Every chapter keeps a fact list (one-line facts: uses, definitions, "which bridge measures what") in its notes or short note.
- GATE EE 1991-2006 is not in the dump yet (only examside.com question lists were used): see DUMP.md.

## GATE PYQ plan (27 Nov 2026)
Plan and progress: `docs/pyq-plan.md`. Every GATE EE question 1992-2026 goes in once, tagged to chapter and topic, and shows both
under its topic (Study) and in year / subject / chapter tests (Tests). Prepare and test mode; APSC style turns NAT and MSQ into
single-answer MCQ. Self-mark (knew / guessed / didn't know) feeds the retest list (Mistakes). Papers are loaded one at a time,
most APSC 2023 copies first. Second source: GATE EC (Signals, Control, Analog & Digital, Maths only).
Backend (phase 1) is in: package `pyq` (papers, sets, start), `mocktest` modes/styles (`TestMode`, `TestStyle`, `AskedQuestion`,
`TestScore.gate`), `attempt.SelfMark`, `mistakes.RetestRule`; API list in `docs/pyq-plan.md`. A paper is "ready" only as far as
its questions are written (status READY with a stem). Since 24 Dec 2026 every paper 1992-2026 is written, General Aptitude
included (lessons `gs-*`; numbered `GA1`-`GA10` where the paper numbers them apart); gaps and reasons are in `content/bank/bank.yml`.

## Portal features (Nov 2026)
- Today (`/today`, home): next chapter per track, revisions due, open mistakes, mixed mocks below 85 %. API `/api/today`.
- Mistake log (`/mistakes`): two levels, worked out from the answers, no job and no list to keep (owner, 27 Dec 2026: "2 buckets ... clear
  level 1, it stays in level 2, then cleared"). Wrong, marked GUESSED / DONT_KNOW, or left blank in a timed test handed in with an answer =
  Level 1; right and sure = Level 2, open from the next day (India); right and sure again = cleared; a bad answer = Level 1 again
  (RetestRule, view `mistake_state` V27; `retest_state` is the old one, not used). A blank in a set made of mistakes (fix, wrong, level) changes
  nothing. Order: last two electrical mocks, then APSC papers. The mock picker does not use this view. One-tap reason in
  `mistake_note` (asked only for wrong answers). Re-attempts use mode REVISION; our practice questions can be re-attempted once the user has seen them in a mock.
- Going over a finished mock (`/tests/result/:id`, owner 27 and 28 Dec 2026): "Revisited" tick = tries after the mock (table `attempt`) plus "marked as
  read" (`test_revisit`); the Reattempt switch saves a REVISION try outside the test (`POST /api/test-attempts/{id}/reattempts`), so the
  score, the mock report and the log never change; tags "Easy, left out" (blank and difficulty 1, the count used in the mock log) and
  "Not studied" (his own, `question_not_studied`, per question).
- Mock report (`/mock-report`, owner 25 Dec 2026: "a dashboard for you, not for me"): every mock and every try of the signed-in user as
  plain lines, for Claude to read when he asks about mocks. API `GET /api/mock-report` (package `mockreport`). The mocks made on
  press (full and half, Paper I and Paper II) are added by hand to the count (`MockReportService.mocks`). Only tries with half the questions answered count (`TryKind`).
  A new kind of mock needs a `MockGroup`.
- Mock log (owner, 25 Dec 2026: "it need not be for users but for your easy access"): one entry for each reviewed mock, near the top of `/mock-report`, admins only.
  API `GET /api/admin/mock-log` (package `mockreport`), table `mock_log`. **This repo is public: never put an entry, a score or a remark of
  his in a file here.** An entry is one row, written straight into the database, so it needs no PR, no release and no What's new entry.
  Its text is `- **Label:** text` lines; writing the same `test_attempt_id` again replaces the entry (`ON CONFLICT (test_attempt_id) DO UPDATE`).
  The owner reads the same entries on `/mentor`: the lines `Result`, `Showed`, `Suggested` and `To check next time` come first there, and
  `Suggested` / `To check next time` of the newest entry are cut at each `;` into points at the top. So keep those labels and put one advice between two `;`.
- Activity and Mentor (owner, 30 and 28 Dec 2026): `/activity` = day squares and every answer of a day (`GET /api/activity`, `/api/activity/{day}`,
  package `dashboard`; Indian days from midnight); `/mentor` = next step, both scores, chapters, reviews (`GET /api/mentor/chapters`, package `mentor`:
  first answers of the last 30 days). `knownScore` in the mock report is the score without guesses, the same rule as `guessView.ts` in power-prep-web: change both.
- Reported questions (`/reports`, owner 25 Dec 2026: "a report button that will collect such questions, with optional comments"): "Report a
  problem" is under every question, also in a running test (it never touches the attempt). When he says questions are broken, read this page
  first: one entry per question with its key, stored text and options, where it was reported from and his comments. After a fix is live, press
  "Mark as fixed" there. Reported again after a fix = open again, old reports kept. Package `questionreport`, table `question_report`,
  API `/api/question-reports`; admin sees everyone's reports, others their own.
- The i button on a mock question (owner, 25 Dec 2026) shows where it was asked, never the marks there: `StartedTest.Question.sources`,
  cut down by `SourceView.paperOnly()`. A running test must never carry a topic, solution or answer status.
- "Add comment" on a mock question (owner, 25 Dec 2026: "a comment for you to know my knowledge"): what he knew, like which options were out,
  also on a blank question. Kept in the browser with the answers, sent with the submit, table `test_comment`. Read it on `/mock-report`
  ("Comments written during mocks") before any analysis of a mock. It is not a report of a broken question.
- "Experiment" in a timed test (owner, 28 Dec 2026: "Which I'll toggle when my attempt is complete based on my knowledge and then i
  start eliminations and somewhere pure guess"): a switch under Submit. The answers at that moment are the knowledge part; each later one
  counts as options cut unless "Pure guess" is pressed. All of them are saved as GUESSED, so a lucky one never counts as known. The browser
  keeps it with the answers (power-prep-web `src/experiment.ts`); on submit it goes to table `test_experiment` (V29). The result shows
  what each part added (`ExperimentSplit`; an answer changed later stays as first given in the knowledge part), `/mock-report` the counts.
- Mocks made on press (package `studiedmock`, `/api/office/studied-mock`): `apgcl` = Paper I, electrical only (100 or 50), `gs` = Paper II in four
  equal parts (`GsMix`, 100 or 50), `mistakes` = what was wrong or blank in one test. Electrical and GS are separate mocks (owner, 25 Dec 2026).
- Spaced revision: `chapter_progress` (studied, then revisions after 1, 7, 21 days). A chapter is marked studied automatically when all
  its written PYQs are attempted, or by the "I have finished this chapter" button.
- Syllabus tab: `content/syllabus/apgcl-am-2026.yml` -> `python3 content/tools/build_syllabus.py` -> `R__syllabus.sql`.
  Paper I = official APSC text (No.8 PSC/CON/Exam-13/2026-2027), i.e. GATE EE without maths; 8085 kept because APGCL 2023 asked it.
  Every topic must map to an item; an item may name its own `subject` when it is taught elsewhere (R.M.S. line).
  APGCL also has Paper II (General Studies & General English, 100 MCQ, APSC No.25PSC/CON/Exam-13/2026-2027): not covered yet.
- One-page summary: `/study/<subject>/c/<chapter>/print` prints the `*-chapter-summary` topic.

## Writing order (owner, 27 Nov 2026: holistic learning)
- Chapter 1 of every subject first: Electrical Machines, Signals, Control, Measurements, Power Electronics, Analog & Digital,
  EMF (in that order; Circuits and Power Systems Ch1 already done). Then Circuits Ch3-6 (prerequisites for the AC chapters).
- A Chapter 1 must need no other subject (no phasors). Year-by-year GATE paper work is paused; chapters fill the papers.
- Power Systems chapters were reordered on 27 Nov 2026 (content/power-systems/chapters.yml has the reasons). Slugs unchanged.

## Writing concept notes (Study tab)
- Write like the best teacher. Style: Lakhmir Singh (S. Chand) - very clear, detailed, conceptual, simple English.
- Teaching must be **integral, gradual and complete**:
  1. Start from basics of the topic, build each idea step by step (definitions -> physical meaning -> laws -> derivations -> formulas -> special cases -> common traps).
  2. Use small worked examples after each idea, easy to hard.
  3. Only after the concept is complete, move to the source questions. Never jump straight into explaining one question.
- Every solved question: show the full reasoning, not just the final formula. Link it back to the concept section it uses.
- Worked numericals (owner, 26 Nov 2026: "so abstract, took me 1 hour"): start from a small table or a plain-words picture of what
  happens, then the formula. Every example is numbered steps, one operation per step, every multiplication/division shown
  (no "⇒" jumps), followed by a quick sense check. Prefer the physical route (e.g. "ohms per °C first") over pure algebra;
  show the textbook algebra afterwards as a second way.
- Owner, 27 Nov 2026: "no jump steps in example numericals"; "not just GATE questions, we have other sources as well";
  "use various colour, it helps"; "calculations in canvas or on a different layer". So: colour-coded note blocks and a
  separate rough-work panel for every worked numerical (format: "Note blocks" below; owner picked option B, 27 Nov 2026).
- **Note blocks** (rendered by power-prep-web `components/NoteBlocks.tsx`; also work in question solutions):
  fenced ```definition (blue), ```formula (purple), ```remember (green), ```watchout (red), each a box with a word label.
  ```example <title> = worked example: question text, then `:::given ...`, `:::find ...`, `:::step <words>` followed by one
  rough-work line per line (hidden behind "Show working"; "Show all rough work" is remembered), `:::answer ...` (each line a
  paragraph, put the sense check here). Every example also has `:::idea <text>` before the first step (the picture and why this
  way) and `:::remember <one line>` last (owner, 25 Dec 2026: explain examples like the mock analysis), and
  `:::more <text>` just before `:::remember` (box "Look closer", owner, 31 Dec 2026: write the examples in full): about 100 to 150
  words with a picture or a second way, **Wrong turns** with their wrong numbers, one thing changed, and where it is met. One operation per rough-work line, no jumps. Maths colours: `\given{}` blue,
  `\find{}` orange, `\fx{}` purple, `\ans{}` green. Colours keep these meanings everywhere; labels carry the meaning too.
- Never use a symbol before defining it (name, meaning in plain words, unit, one small number example). Owner, 26 Nov 2026:
  "you use J but never mention J as current density".
- **Full solutions** (owner, 25 Dec 2026: "thorough solution of each question ... explain the concept on the analysis itself, not short
  but thorough"): `content/solutions/<key>.md` replaces the short `solution` of a question. Shape, pictures (`sol-` prefix) and build:
  `content/solutions/README.md`. Mock questions, above all the wrong ones, get one after each mock.
- Goal: the reader can solve every probable question from the source pools: GATE EE 1-mark (+ easy 2-mark), GATE EC (Signals/Digital/Analog), ESE EE prelims, J.B. Gupta-type objective banks, and APSC 2023 PYQs.
- Answers: mark each as verified (official key) or unverified (solved by us) until confirmed.
- Textbook/bank questions are rewritten with new values (public portal). Exam PYQs keep original wording.

## Backend design (owner, 26 Nov 2026: "follow LLD and SOLID")
- Package by feature under `com.rajdeep.powerprep`: catalog, study, practice, mocktest, mistakes, revision, today, syllabus, auth.
  Shared: `question` (QuestionBank: options, sources, figures, review; `grading` strategy), `attempt` (AttemptRecorder), `common`
  (ApiException family + GlobalExceptionHandler, CurrentUser argument, `Rows.of(Record.class)` row mapper), `config`.
- Every feature: Controller (HTTP only) -> Service (rules, @Transactional) -> Repository **interface** + `Jdbc...Repository`
  (SQL with JdbcClient, named parameters). Responses are Java records; never return `Map<String, Object>`.
- Rules live in small classes with unit tests: AnswerGrader per answer type (MCQ/MSQ/NAT, add a type = add a class),
  TestScore (+1/-0.25), RevisionSchedule (1/7/21 days, injected Clock), PivotDimension (whitelisted SQL), enums for every
  status/action/reason. Throw NotFound/BadRequest/Conflict/UnauthorizedException; the message is shown to the user.
- Any change to an endpoint: run `tools/golden/golden.py` with the old and the new jar (fresh copy of a snapshot DB,
  90 scripted calls incl. writes) and `cmp.py`; only intended differences may show. `mvn package` runs the unit tests.

## What's new log (owner, 14 Dec 2026)
- Every PR that changes the live site adds one entry file in `content/updates/` and rebuilds `R__site_updates.sql` with
  `python3 content/tools/build_updates.py`. Format and rules: `content/updates/README.md`. A PR check enforces it.
- Write the entry for the owner: plain, simple English, what he will see, with links to the changed chapters/lessons.
- The site shows it on `/updates` (bell in the top bar with the unseen count). API: `GET /api/updates`,
  `GET /api/updates/unseen`, `POST /api/updates/seen` (package `updates`).

## Content and data
- All questions, solutions, notes and tags live in Postgres, served by the Java API. The frontend only displays.
- Content is added through versioned files in the repo: `content/<subject>/chapters.yml`, chapter folders with
  `notes/*.md`, `questions-*.yml` and `figures/*.svg` (drawn with `content/tools/svgkit.py` + schemdraw).
  `python3 content/tools/build_sql.py <subject>` generates the repeatable migration `R__content_<subject>.sql`.
- Study flow: the API sends a question's correct answer and analysis only after the signed-in user has attempted it.
- Hierarchy: subject -> chapter -> topic, linked to the official syllabus. One question can have many sources (e.g. APGCL 2023 Q36 and GATE 2005).
- Source material ("dump"): Google Drive folder `dump` (always) and a gitignored `dump/` folder in this repo (when on PC).
  Keep a list of what is dumped and what is still to be processed: `DUMP.md`. The owner's open items live in `TODO.md`.
- Question bank (owner, 14 Dec 2026: "one bucket with question IDs, tags and sources"): `content/bank/bank.yml` says
  where our copy of each paper is kept and, for every question of a paper that is not written, why
  (`python3 content/tools/build_bank.py` -> `R__content_zzzzz_bank.sql`; tables `bank_paper`, `bank_gap`). A gap whose
  question is written (status READY) is ignored, so writing a question updates the bank by itself; deleting the gap
  row is tidy but not required. API: `GET /api/bank/questions` (filters subject, chapter,
  exam, source, year, marks, status WRITTEN/LISTED/MISSING, origin, q = words or Q482), `/api/bank/dashboard`,
  `/api/bank/filters` (package `bank`). To find a question in the background, query these (or the DB) by tag/ID
  instead of reading PDFs again.

## Infra
- Backend: Spring Boot 4.2 (Java 21, Flyway 12), Postgres on Neon (Singapore). It ran on Render (free, Docker) until the owner deleted the Render service on 27 Nov 2026; power-api.rajdeepthaosen.com is gone with it.
- Since 26 Nov 2026 the live API is AWS Lambda in Sydney (SnapStart, Function URL https://bxi3fbizgkqn4ab5l7cexysxzi0kgihd.lambda-url.ap-southeast-2.on.aws, cost kill switch): see deploy/aws/README.md. Lambda is now the only backend. (While Render still ran, it migrated the same Neon DB on every push and a Lambda deploy could fail with "Number of retries exceeded while attempting to acquire PostgreSQL advisory lock"; if that message ever shows again, something else is migrating the DB: re-run the deploy with `gh run rerun <id>` after a few minutes.) Secrets are changed only in CloudShell (Parameter Store, then `bash setup.sh`), never in GitHub. Lambda-only code lives in src/lambda/java (Maven profile `lambda`); keep the Lambda adapter out of the main build (it replaces Tomcat; the plain jar is what the golden test and local runs use).
- Frontend: repo power-prep-web on Cloudflare, site at https://power.rajdeepthaosen.com. Its Worker (worker/index.js) passes /api/* to the Lambda Function URL, so the API is https://power.rajdeepthaosen.com/api/... (same origin, no CORS preflight).
- Health check must not touch the DB (keeps Neon able to sleep).

## Users
- Sign-in with Google only. The ADMIN_EMAIL account is ADMIN + APPROVED automatically.
- Everyone else starts as USER + PENDING; the owner approves, rejects or disables them in the admin section. No email notifications.
- The API issues its own 30-day token; roles and status are read from the DB on every request.
- API env (Lambda, from SSM `/power-prep/*` via deploy/aws/setup.sh): DATABASE_URL, DB_USER, DB_PASSWORD, GOOGLE_CLIENT_ID, ADMIN_EMAIL, JWT_SECRET, CONTENT_REQUIRES_APPROVAL.
- Progress is tracked per account.

## Doubts Q&A
Doubt-clearing sessions (no code) follow `qa/CLAUDE.md` and log every answer in `qa/`.
