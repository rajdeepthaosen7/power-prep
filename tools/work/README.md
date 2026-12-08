# Work helpers (copied from the session workspace, 8 Dec 2026)

Scripts the content sessions use. They were written for the old workspace paths; in a new session set them up like this:
- `/home/claude/work/gate` -> copy of `tools/work/gate` (`gq.py PAPER/Q` prints the OCR/text of a GATE question with its page,
  from `gate_ocr_q.json` / `gate_text_q.json`; `gcrop.py PAPER PAGE Q` crops it from the PDF).
- `/home/claude/work/crash` -> copy of `tools/work/crash` (`r*_lib.py` write crash questions; `r*_*.py` are the round generators).
- `/home/claude/work/keys/tools/qedit.py` -> `tools/work/keys/qedit.py` (edit block-style question YAML).
- `kcheck.cjs` -> copy to `/tmp/kcheck.cjs` (KaTeX check; always pass file arguments). Needs `npm i katex` nearby.
- `pgup.sh` starts the local Postgres for the e2e check.
The GATE PDFs themselves (`sources/04_gate_ee/GATE_EE_<year>.pdf`) are not in this repo; see docs/handoff.md.
