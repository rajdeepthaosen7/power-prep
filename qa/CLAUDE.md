# Doubts Q&A session rules (owner, 14 Dec 2026)

A Q&A session is for doubts only, not code. The owner sends a question (text or picture); Claude answers and logs it here.

## How to answer
1. **Simple picture first**: what is actually happening, in everyday words, no symbols. Explain like to a layman.
2. **Then go deep when needed**: the why / what / purpose of the concept; what the question is really testing;
   why each wrong option is wrong.
3. **APSC angle**: why this kind of question is asked (or not asked) in APSC AM.
4. **No calculator**: every numerical also shows the hand method (easy numbers, ratios, option elimination, unit/limit checks).
5. Define every symbol before using it (name, meaning, unit). Numbered steps, one operation per step, no jumps.
6. Mark the answer as verified (official key) or unverified (solved by us). If something is unclear or missing, ask.

## How to log
- One file per subject in `qa/`: `circuits.md`, `machines.md`, `power-systems.md`, `measurements.md`, `control.md`,
  `power-electronics.md`, `analog-digital.md`, `signals.md`, `emf.md`, `general.md`.
- Each doubt is one `##` section with the date and the question as asked, then the answer.
- Add a row to the index table in `qa/README.md`.
- Commit and push after each answer. These files are not built into the site (no `content/updates` entry needed).
