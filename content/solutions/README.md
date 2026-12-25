# Full solutions

`<content key>.md` holds the **full solution** of one question. `build_sql.py` and `build_papers.py` use it in place of the short
`solution` of the question file, so it shows everywhere the solution shows (mock result, Study, Mistakes, prepare mode).
A question without a file here keeps its short solution. Key, options and saved answers are never touched.

Why (owner, 25 Dec 2026, during a mock): "I have found many questions which I used to know but don't remember the formula and
exact concept. So I want you to have a thorough solution of each question ... explain the concept on the analysis itself."

## Shape of a full solution
1. **Answer** in the first line (letter and value).
2. `### The idea`: the concept from its start, in simple English. What happens physically and why. Every symbol is defined.
3. Where the formula comes from, then the formula in a ```formula box.
4. `### This question, step by step`: numbered, one operation per step, by hand (no calculator).
5. `### Why not the others`: for each wrong option, how one lands on it. Name the main trap.
6. A ```remember box: one or two lines to keep.
7. **Asked before (APSC)** when it was.

The reader should not have to leave the page. No "see question 44": a solution also shows on its own.
Say plainly when a key is disputed (gate-2013-55, gate-2019-37).

## Pictures
`figures/sol-<key with dots as dashes>.svg` (a second one ends in `-2`). The prefix `sol-` matters: these pictures are left out of a
running test and do not count as "a question with a figure" when a mock is picked. A lesson picture is **copied** under a new
`sol-` name, because a figure row belongs to one owner (using the lesson's own key would take it away from the lesson).
New ones are drawn by `figures/build_figures.py`.

After a change run `python3 content/tools/build_sql.py <subject>` or `python3 content/tools/build_papers.py`.
