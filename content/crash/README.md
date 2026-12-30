# Crash course (Dec 2026 → exam 3 Jan 2027)

Owner's plan (5 Dec 2026): mocks only, every mock mixes all 9 subjects, round by round.
Read this file first in a new session; it is the progress file (saves quota).

## What goes in
- Every GATE EE **1-mark** question of the round's chapters (1992–2026; 1-mark = 2007–09 Q1–20, 2010–21 Q1–25,
  2022+ Q11–35, 1995–2002 Q1.x, 2003–05 Q1–30, 2006 Q1–20).
- APSC one-liners of those chapters: APSC 2023 AM papers (all), plus JM, AE/JE PHE, UTO, Forest, EI/PED papers.
- No GATE 2-mark questions (kept for a later separate list). No calculator-heavy items.
- Solution format: **Idea / Steps / Trap / Also remember**, short. "Asked before (APSC)" lines for repeats.
- Scanned figures: crop from the PDF page (`/home/claude/work/crash/figs/crop.py`), wrapped as SVG (`class="scan"`).

## Where it lives
- Questions: `content/<subject>/<NN-chapter>/questions-crash-<round>.yml` (chapter gets `dir:` in chapters.yml; questions
  use the chapter's legacy topic slugs). When the chapter is written properly later, keep the same keys.
- **Full notes (owner, 7 Dec 2026):** the short crash notes were too compressed to learn from. Every crash chapter now
  gets FULL Lakhmir Singh notes (same standard as CLAUDE.md "Writing concept notes"), with the quick-revision boxes kept
  inside. Round 1 chapters are rewritten first (Power Systems and Machines first); later rounds write full notes with the
  questions. Until a chapter is rewritten, its topics are named "(quick notes)".
  Full rewrite progress (Round 1): PS6 line performance DONE 7 Dec (5 topics); DC machines DONE 7 Dec (7 topics); Control time response DONE 7 Dec (5 topics); Circuits theorems DONE 7 Dec (5 topics); Measurements DONE 7 Dec (4 topics); PE converters DONE 7 Dec (5 topics); Op-amps (5), Laplace (5), EMF magnetostatics (4) DONE 7 Dec.
  ALL Round 1 chapters have full notes; no "(quick notes)" topics remain. The Study page has a "Revision only"
  switch that shows just the definition / formula / remember / watch-out boxes.
- **Concept notes (owner chose this, 5 Dec 2026):** every round also writes chapter notes in `<chapter>/notes/` covering
  every concept its questions use (Lakhmir Singh style, note blocks, worked examples one step per line). Each chapter gets
  new `topics:` in chapters.yml (slug prefix like `ps6-`, `em2-`), and the crash questions are tagged to them, so the
  solution shows "Read it in Study". Old legacy topics stay (they hold the 2-mark questions) and list after the new ones.
  Round 1 mapping script: `/home/claude/work/crash/r1_topics.py`. Notes and topics are part of "done" for a round.
- A question already written elsewhere (chapter files or `gate-papers/`) is **reused by key**, never duplicated.
- Mocks: `content/crash/rounds.yml` → `python3 content/tools/build_crash.py` → `R__content_zzz_crash.sql`
  (kind MOCK, code `crash-r<round>-m<n>`, +1.5 / −0.375, APSC pace). API `/api/crash`, page `/crash`.
- Generator scripts (data in Python): `/home/claude/work/crash/r1_*.py` with `r1_lib.py`.

## Rounds
| Round | Chapters | Questions | Status |
|---|---|---|---|
| 1 | PS line performance, DC machines, Laplace, time response, power & energy meas., op-amps, controlled rectifiers, network theorems, magnetostatics | 173 in 4 mocks | Done 5 Dec 2026; notes (24 topics) done 5 Dec |
| 2 | PS faults (sym + unsym), single-phase transformer, Fourier series/transform, Routh + root locus, bridges & potentiometers, combinational circuits, choppers & inverters, transients, time-varying fields | 98 in 3 mocks (91 new + 7 GATE 2016 reused); full notes, 33 topics | Done 7 Dec 2026 |
| 3 | PS protection & breakers, 3-phase transformers, induction motor + control, LTI/convolution, frequency response, instrument transformers & CRO/digital, sequential circuits, diode rectifiers, sinusoidal steady state & resonance, conductors/capacitance | 127 in 4 mocks; full notes, 34 topics | Done 7 Dec 2026 |
| 4 | PS line parameters, power flow & compensation, per-unit, stability; AC windings, synchronous generator & grid; sampling/DTFT, z-transform; compensators, state space; transducers; diodes, transistors; AC controllers & SVC, drives; AC power, three-phase | 94 in 3 mocks; full notes, 35 topics | Done 7 Dec 2026 |
| 6 (Revision) | Old GATE EE 1992-2006 1-mark questions (all subjects) and the new 8085 chapter | 241 in 6 mocks (231 from `content/gate-papers/`, 10 from 8085); 8085 notes, 4 topics + summary | Done 12 Dec 2026 |
| 5+ | Remaining chapters, then full mixed papers | | |

Skipped in Round 1 (figure unclear or answer not sure; add later): GATE 2011 Q12, GATE 2012 Q5, GATE 2015 S1-Q22,
GATE 2015 S2-Q24, GATE 2020 Q3, GATE 2000 Q1.3, GATE 2002 Q1.7, GATE 2003 Q4, GATE 2005 Q1.
(8 Dec 2026: GATE 1992-2006 are now all in `content/gate-papers/<year>.yml`, scans included. 12 Dec 2026: all their
1-mark questions that were in no mock (231) are in Round 6, `crash-r6-m1` to `crash-r6-m6`, about 40 each, every subject
mixed in each mock; the 10 one-mark 8085 questions are spread over the same mocks.)

Round 2 (7 Dec 2026): generators `/home/claude/work/crash/r2_ps.py`, `r2_em.py`, `r2_rest.py` (lib `r2_lib.py`, chapter wiring
`add_ch.py`), source finder `/home/claude/work/r2/kw.py` + `g.py`. Leftover old-topic questions are moved by
`content/crash/study-retag.yml` (applied by build_crash.py on every deploy).
Gap fill 7 Dec: 17 of these were rewritten as text (`r2_gaps.py`) and added to the mocks. Still skipped (figure in the options or answer unclear): GATE 2010 Q5, 2010 Q6, 2010 Q20, 2011 Q4, 2011 Q22, 2014 S1-Q15, S1-Q16,
S1-Q18, S2-Q7, 2015 S1-Q18, S2-Q28, 2017-1 Q16, Q24, 2020 Q22, 2022 Q11, Q19, Q31, 2023 Q23, Q29, 2024 Q14, 2025 Q29 (MSQ),
Q34, 2026 Q19; GATE 2007 Q8, 2009 Q18 (text missing); APSC AEGCL Q67, APDCL Q5, Q13, Q20, APGCL Q19 (OCR unclear).
Still skipped after the gap fill: GATE 2010 Q20, 2014 S1-Q16 (transformer symbols in options), 2017-1 Q16 (ambiguous), 2022 Q11 (two options fit), 2023 Q23, Q29, 2025 Q29 (MSQ), 2011 Q12, 2012 Q5, 2015 S2-Q24.

Round 3 (7 Dec 2026): generators `r3_ps_em.py`, `r3_sig_ct.py`, `r3_me_ad.py`, `r3_rest.py` (lib `r3_lib.py`, writes questions-crash-3.yml).
Skipped in Round 3 (figure needed or answer unclear): GATE 2010 Q15, 2011 Q23, 2012 Q20, 2013 Q3, 2014 S1-Q7, S1-Q9, S2-Q9, S3-Q12, S3-Q20, 2015 S1-Q30, S1-Q34, S2-Q35, 2017-2 Q12, 2023 Q20, Q27 (MSQ), Q31, 2025 Q23, 2026 Q29, Q34; GATE 2007 Q3, Q9, Q17, 2008 Q12, 2009 Q19; APSC AEGCL Q18, Q51, APGCL Q12, Q95, APDCL Q15.

Round 4 (7 Dec 2026): generators `r4_ps.py`, `r4_em.py`, `r4_sc.py`, `r4_ad.py`, `r4_pe_ec.py` (lib `r4_lib.py`). Many Round 4 GATE questions need figures (rectifier/BJT circuits, torque-speed plots) and were skipped.
Task #72 (skipped figure questions): Rounds 1 and 2 done 8 Dec (mocks `crash-r1-m5`, `crash-r2-m4`).
Round 3 done 9 Dec: 24 written (all GATE ones listed above except 2025 Q23, plus APGCL Q95 = GATE 2011 Q40), mock `crash-r3-m5`.
  Skipped again: GATE 2025 Q23 (the data contradict: a stable G(s) cannot encircle −1 anticlockwise, Z = −1; no official key here);
  APSC AEGCL Q18, Q51, APGCL Q12, APDCL Q15 (written 9 Dec from the APSC scans, see below). Helpers: `tools/work/t72/`.
Round 4 batch A done 9 Dec: 19 written (machines, drives, PS, circuits, signals, control), mock `crash-r4-m4`. Round 4 had no skip list;
  the list was made from the DB: GATE 1-mark questions of the Round 4 chapters with no content yet (38). Left out on purpose:
  GATE 2020 Q12 (AC controller with a capacitive load, answer not clear), 2023 Q33 and 2021 Q19 (need a calculator).
Round 4 batch B done 9 Dec: 14 analog questions written, mock `crash-r4-m5`. Left out: GATE 2014 S1-Q23 (needs $h_{ie}$, not given),
  2021 Q23 (calculator work). Task #72 GATE part is now complete for Rounds 1-4. Still open: APSC skipped questions
  GATE 2025 Q23 (data contradict).
- 9 Dec 2026: the 9 skipped APSC questions (AEGCL Q18, Q51, Q67; APDCL Q5, Q13, Q15, Q20; APGCL Q12, Q19) are written
  from the APSC 2023 scans (`tools/work/t72/apsc.py`; figures cropped as scans and described in words). Round 2 ones are
  added to `crash-r2-m4`, Round 3 ones to `crash-r3-m5`. All agree with the official key; APGCL Q19 is REVIEWED (its options
  B and C are also periodic; noted in the solution).
Round 5 done 9 Dec (session ...kH7TcAprF7pmHmzDFLA41): 21 written, mock `crash-r5-m2` (`tools/work/t72/r5.py`). The list was made
  from the DB like Round 4 (GATE 1-mark questions of the Round 5 chapters with no content: 22). Left out: GATE 2023 Q32 (the
  crossing wires in the figure could not be traced with certainty). 2023 Q28 (an MSQ) is turned into 'which CAN be true'.
  **Task #72 is complete** apart from GATE 2025 Q23 and 2023 Q32.
Not yet in any round (basics chapters, high value for APSC one-liners): generation & economics, overhead lines & insulators, cables & grounding, magnetic basics, circuit elements & basic laws, digital basics, control basics, signals basics, vectors & electrostatics, measurement basics, power devices.

| 5 | PS distribution, load flow, economic dispatch, LFC, HVDC; Circuits node-mesh, coupled circuits, two-port; AD logic families & converters | 33 in 1 mock; full notes, 15 topics | Done 7 Dec 2026 |

Round 5 (7 Dec 2026): generators `r5_ps.py`, `r5_rest.py` (lib `r5_lib.py`). All syllabus chapters now have full notes. Next: revision mocks mixing all rounds (31 Dec - 2 Jan).

Round 6 / Revision (12 Dec 2026): old GATE 1-mark questions plus the new 8085 chapter (`content/8085-microprocessor/`:
full notes in 4 topics + summary, 28 PYQs: GATE 1992-2023 and APGCL 2023 Q83, Q84). The mocks were dealt subject by
subject so each has about the same mix; seed 20261231. APGCL Q84 is REVIEWED (APSC's provisional key says D; XRA A sets
the zero flag, as GATE 1995 Q1.20 also has it). Left out: GATE 2004 Q70 (as printed, no option fits).
The full 100-question APSC-style revision papers (TODO list) are still to be made; these mocks can feed them.

## Easy linked mocks (31 Dec 2026 to 2 Jan 2027)
`crash-week-easy-1` to `-8` (one story each), `crash-week-easy-p2-1` to `-3` (Paper II only), `crash-week-easy-timed`: round 61 of `rounds.yml`, where the
rules are. A mock there may have `parts` (named groups, shown as a tag on each question) in place of `questions`, and `minutes` for a fixed time.
Shown on the web page `/plan`, saved on `/offline` (`offline/OfflinePackService`). "Easy mistakes" of a day: `POST /api/office/studied-mock/easy-mistakes`.
