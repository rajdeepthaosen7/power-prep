"""Helpers to write crash-course questions as content YAML (same format as the chapter question files)."""
import yaml, os

ROOT = "/home/claude/pp-repo/content"
OUT = {}  # (subject, chapter_dir) -> list


class Lit(str):
    pass


def _lit(dumper, data):
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style="|")


yaml.add_representer(Lit, _lit)


def Q(where, key, topic, sources, stem, opts, ans, sol, nature="THEORY", diff=1, status="UNVERIFIED",
      nat=None, typ=None, asked=None):
    """opts: 4 strings; ans: 'A'..'D'. sources: list of (code, q, marks). asked: list of 'Asked before' strings."""
    assert len(opts) == 4 and ans in "ABCD", key
    srcs = []
    for i, (code, q, m) in enumerate(sources):
        s = {"code": code, "q": str(q), "marks": m}
        if i == 0:
            s["primary"] = True
        srcs.append(s)
    body = sol.strip()
    if asked:
        body += "\n\n" + "\n".join(f"**Asked before (APSC):** {a}" for a in asked)
    item = {
        "key": key, "topic": topic, "sources": srcs,
        "type": typ or ("NAT" if nat else "MCQ"), "nature": nature, "difficulty": diff, "status": status,
        "stem": Lit(stem.strip() + "\n"),
    }
    if nat:
        item["nat"] = {"min": nat[0], "max": nat[1]}
    item["options"] = [dict(label=l, md=o, **({"correct": True} if l == ans else {})) for l, o in zip("ABCD", opts)]
    item["solution"] = Lit(body + "\n")
    OUT.setdefault(where, []).append(item)
    return key


def write():
    for (subject, d), items in OUT.items():
        path = os.path.join(ROOT, subject, d)
        os.makedirs(path, exist_ok=True)
        f = os.path.join(path, "questions-crash-1.yml")
        with open(f, "w", encoding="utf-8") as fh:
            fh.write("# Crash course Round 1 (Dec 2026): GATE EE 1-mark questions and APSC one-liners of this chapter.\n")
            fh.write("# Solutions: Idea / Steps / Trap / Also remember. Edit here and re-run content/tools/build_sql.py.\n")
            yaml.dump(items, fh, allow_unicode=True, sort_keys=False, width=1000)
        print(f, len(items))


DROP = {"gate-2000-1-25", "gate-2014-s2-11", "gate-2004-3", "gate-2016-s2-15", "gate-2016-s1-24", "gate-2016-s1-3", "gate-2016-s2-4", "gate-2016-s2-2", "gate-2016-s1-14"}
# questions already written in other chapters that belong in Round 1 mocks
EXISTING = {"gate-2000-1-25": "control-systems", "gate-2014-s2-q11": "electric-circuits", "apgcl-2023-100": "electromagnetic-fields"}


def prune():
    for k in list(OUT):
        OUT[k] = [it for it in OUT[k] if it["key"] not in DROP]
