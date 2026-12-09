"""Append crash figure questions (Task #72) to existing questions-crash-<round>.yml files."""
import yaml, os, re, glob
ROOT = "/home/claude/pp-repo/content"
class Lit(str): pass
yaml.add_representer(Lit, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style="|"))
OUT = {}
def all_keys():
    ks = set()
    for f in glob.glob(ROOT + "/**/*.yml", recursive=True):
        for m in re.finditer(r"^\s*-?\s*key:\s*['\"]?([\w.-]+)", open(f, encoding="utf-8").read(), re.M): ks.add(m.group(1))
    return ks
def topics(subject):
    d = yaml.safe_load(open(f"{ROOT}/{subject}/chapters.yml")); out = set()
    def walk(x):
        if isinstance(x, dict):
            if "slug" in x and "name" in x: out.add(x["slug"])
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(d); return out
def Q(where, rnd, key, topic, sources, stem, opts, ans, sol, nature="THEORY", diff=1, status="UNVERIFIED", nat=None):
    assert len(opts) == 4 and ans in "ABCD", key
    assert status in ("UNVERIFIED", "OFFICIAL_KEY", "REVIEWED", "TWO_SOURCES"), status
    srcs = []
    for i, (code, q, m) in enumerate(sources):
        s = {"code": code, "q": str(q), "marks": m}
        if i == 0: s["primary"] = True
        srcs.append(s)
    item = {"key": key, "topic": topic, "sources": srcs, "type": "NAT" if nat else "MCQ", "nature": nature, "difficulty": diff,
            "status": status, "stem": Lit(stem.strip() + "\n")}
    if nat: item["nat"] = {"min": nat[0], "max": nat[1]}
    item["options"] = [dict(label=l, md=o, **({"correct": True} if l == ans else {})) for l, o in zip("ABCD", opts)]
    item["solution"] = Lit(sol.strip() + "\n")
    OUT.setdefault((where, rnd), []).append(item); return key
def write(dry=False):
    ks = all_keys(); done = []
    for (where, rnd), items in OUT.items():
        subject = where.split("/")[0]; tp = topics(subject)
        f = f"{ROOT}/{where}/questions-crash-{rnd}.yml"
        assert os.path.exists(f), f
        for it in items:
            assert it["topic"] in tp, (it["key"], it["topic"])
            for fk in re.findall(r"\(fig:([a-z0-9-]+)\)", it["stem"] + it["solution"]):
                assert os.path.exists(f"{ROOT}/{where}/figures/{fk}.svg"), fk
        new = [it for it in items if it["key"] not in ks]
        skip = [it["key"] for it in items if it["key"] in ks]
        if skip: print("ALREADY THERE, not added:", skip)
        if not dry and new:
            txt = open(f, encoding="utf-8").read().rstrip("\n") + "\n"
            if "Task #72" not in txt: txt += "# Task #72 (Dec 2026): figure questions skipped earlier, now written.\n"
            txt += yaml.dump(new, allow_unicode=True, sort_keys=False, width=1000)
            open(f, "w", encoding="utf-8").write(txt)
        print(f, "+", len(new)); done += [it["key"] for it in new]
    return done
