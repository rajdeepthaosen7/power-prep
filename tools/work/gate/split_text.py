import re, json, glob, sys
out = {}
def split(name, text, label_sets=None):
    pages = text.split("\f")
    qs = {}; cur = None; setno = 1; seen1 = 0
    for pi, pg in enumerate(pages, 1):
        for line in pg.splitlines():
            m = re.match(r"^\s*Q\.?\s*(\d{1,2})\b[\s.:]*(.*)", line)
            if m:
                n = int(m.group(1))
                if n == 1:
                    seen1 += 1
                key = (seen1, n)
                cur = key; qs[key] = {"page": pi, "text": m.group(2).strip()}
                continue
            if cur: qs[cur]["text"] += "\n" + line.strip()
    return qs
for f in sorted(glob.glob("txt/GATE_EE_20*.txt")):
    name = f.split("/")[-1][:-4]
    t = open(f, errors="ignore").read()
    if len(t.split()) < 2000: continue
    qs = split(name, t)
    blocks = sorted(set(k[0] for k in qs))
    print(name, "blocks:", {b: max(k[1] for k in qs if k[0]==b) for b in blocks})
    out[name] = {f"{b}:{n}": v for (b, n), v in qs.items()}
json.dump(out, open("gate_text_q.json", "w"))
