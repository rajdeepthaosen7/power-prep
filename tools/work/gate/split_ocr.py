import re, glob, json, os
out = {}
pat = re.compile(r"^\W{0,3}Q\s*[.,]?\s*(?:No\s*[.,]?\s*)?(\d{1,2})\b[\s.:,]*(.*)")
papers = sorted(set(re.sub(r"-\d+\.ocr\.txt$", "", os.path.basename(f)) for f in glob.glob("txt/*.ocr.txt")))
for paper in papers:
    lines = []
    files = sorted(glob.glob(f"txt/{paper}-*.ocr.txt"), key=lambda f: int(re.search(r"-(\d+)\.ocr", f).group(1)))
    for f in files:
        p = int(re.search(r"-(\d+)\.ocr", f).group(1))
        for l in open(f, errors="ignore").read().splitlines():
            lines.append((p, l))
    cands = [(i, int(m.group(1))) for i, (p, l) in enumerate(lines) if (m := pat.match(l))]
    k = len(cands); best = [1.0]*k; prev = [-1]*k
    for j in range(k):
        for i in range(max(0, j-80), j):
            g = cands[j][1] - cands[i][1]
            if 1 <= g <= 6 and best[i] + 1 - 0.01*(g-1) > best[j]:
                best[j] = best[i] + 1 - 0.01*(g-1); prev[j] = i
    # allow multiple chains (GA + EE sections): take best chain, then best chain in the rest
    starts = {}
    used = set()
    for _ in range(3):
        cand_idx = [x for x in range(k) if x not in used]
        if not cand_idx: break
        j = max(cand_idx, key=lambda x: best[x])
        if best[j] < 5: break
        chain = []
        while j != -1 and j not in used: chain.append(j); used.add(j); j = prev[j]
        for x in chain: starts[cands[x][0]] = cands[x][1]
        # recompute best excluding used
        best = [1.0 if x not in used else -1e9 for x in range(k)]; prev = [-1]*k
        for jj in range(k):
            if jj in used: continue
            for i in range(max(0, jj-80), jj):
                if i in used: continue
                g = cands[jj][1] - cands[i][1]
                if 1 <= g <= 6 and best[i] + 1 - 0.01*(g-1) > best[jj]:
                    best[jj] = best[i] + 1 - 0.01*(g-1); prev[jj] = i
    qs = {}; cur = None; sec = 0; last = 0
    for i, (p, l) in enumerate(lines):
        if i in starts:
            n = starts[i]
            if n < last: sec += 1
            last = n; cur = f"{sec}:{n}"
            qs[cur] = {"page": p, "text": pat.match(l).group(2)}; continue
        if cur: qs[cur]["text"] += "\n" + l.strip()
    out[paper] = qs
    secs = {}
    for kk in qs: s, n = kk.split(":"); secs.setdefault(s, []).append(int(n))
    print(paper, {s: (len(v), max(v)) for s, v in secs.items()})
json.dump(out, open("gate_ocr_q.json", "w"))
