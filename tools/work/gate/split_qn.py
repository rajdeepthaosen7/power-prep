import re, glob, json, os
d = json.load(open("gate_ocr_q.json"))
pat = re.compile(r"Question\s*Number\s*[:;.]?\s*(\d{1,2})", re.I)
for paper in ["GATE_EE_2015", "GATE_EE_2017_Set-1", "GATE_EE_2017_Set-2", "GATE_EE_2020", "GATE_EE_2021"]:
    files = sorted(glob.glob(f"txt/{paper}-*.ocr.txt"), key=lambda f: int(re.search(r"-(\d+)\.ocr", f).group(1)))
    if not files: continue
    qs = {}; cur = None; sec = 0; last = 0
    for f in files:
        p = int(re.search(r"-(\d+)\.ocr", f).group(1))
        for l in open(f, errors="ignore").read().splitlines():
            m = pat.search(l)
            if m:
                n = int(m.group(1))
                if n < last - 5: sec += 1
                last = n; cur = f"{sec}:{n}"; qs[cur] = {"page": p, "text": ""}; continue
            if cur: qs[cur]["text"] += "\n" + l.strip()
    if len(qs) > 10:
        d[paper] = qs
        secs = {}
        for kk in qs: s, n = kk.split(":"); secs.setdefault(s, []).append(int(n))
        print(paper, {s: (len(v), max(v)) for s, v in secs.items()})
json.dump(d, open("gate_ocr_q.json", "w"))
