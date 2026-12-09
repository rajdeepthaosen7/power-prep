"""addmock.py ROUND CODE TITLE key1 key2 ... : append a mock to that round in rounds.yml (text insert, keeps comments)."""
import sys, re
F = "/home/claude/pp-repo/content/crash/rounds.yml"
rnd, code, title, keys = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4:]
t = open(F, encoding="utf-8").read()
assert code not in t, "mock exists"
assert len(keys) == len(set(keys))
for k in keys:
    if re.search(r"^    - " + re.escape(k) + r"$", t, re.M): print("note: already in another mock:", k)
start = t.index(f"\n- round: {rnd}\n")
m = re.search(r"\n(#[^\n]*\n)*- round: ", t[start + 5:])
end = start + 5 + m.start() if m else len(t)
block = (f"  - code: {code}\n    title: '{title}'\n"
         "    description: All subjects mixed. Figure questions skipped earlier (Task #72), now written with the figure in words or as a scan.\n"
         "    questions:\n" + "".join(f"    - {k}\n" for k in keys))
head = t[:end].rstrip("\n") + "\n" + block
t = head + ("\n" + t[end:].lstrip("\n") if m else "")
open(F, "w", encoding="utf-8").write(t); print("added", code, len(keys))
