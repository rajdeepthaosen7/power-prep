import sys, re, subprocess, os, glob
from PIL import Image
# usage: scrop.py PAPER PAGE QNUM [out]
def pimg(paper, page):
    c = glob.glob(f"img/{paper}-{page:02d}.png") + glob.glob(f"img/{paper}-{page}.png") + glob.glob(f"img/{paper}-{page:03d}.png")
    return c[0]
def tsv(img):
    out = f"tsv/{os.path.basename(img)}"
    if not os.path.exists(out + ".tsv"):
        subprocess.run(["tesseract", img, out, "--psm", "4", "tsv"], capture_output=True)
    rows = []
    for l in open(out + ".tsv").read().splitlines()[1:]:
        f = l.split("\t")
        if len(f) == 12 and f[11].strip(): rows.append((int(f[6]), int(f[7]), f[11], int(f[2]), int(f[4])))
    return rows
def find(rows, n, W):
    for i, (x, y, t, b, ln) in enumerate(rows):
        if x < W * 0.2:
            if re.fullmatch(rf"\W{{0,2}}Q\.?\s*{n}\W{{0,2}}", t): return y
            if re.fullmatch(r"\W{0,2}Q\.?\W{0,2}", t) and i + 1 < len(rows) and re.fullmatch(rf"{n}\W{{0,2}}", rows[i+1][2]): return y
        if t.lower().startswith("number") and i + 2 < len(rows):
            nxt = " ".join(r[2] for r in rows[i+1:i+3])
            if re.match(rf"[:;.]?\s*{n}\b", nxt): return y - 10
    return None
paper, page, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
img = pimg(paper, page); im = Image.open(img); W, H = im.size
rows = tsv(img); top = find(rows, n, W)
if top is None: top = 0
end = None
for m in (n + 1, n + 2):
    e = find(rows, m, W)
    if e and e > top + 30: end = e; break
c = im.crop((0, max(0, top - 15), W, (end - 8) if end else H))
if end is None:
    try:
        img2 = pimg(paper, page + 1); im2 = Image.open(img2); r2 = tsv(img2)
        e2 = find(r2, n + 1, im2.width) or find(r2, n + 2, im2.width)
        if e2:
            c2 = im2.crop((0, 0, im2.width, e2 - 8))
            cc = Image.new("RGB", (c.width, c.height + c2.height), "white"); cc.paste(c, (0, 0)); cc.paste(c2, (0, c.height)); c = cc
    except IndexError: pass
c.thumbnail((1000, 1500))
out = sys.argv[4] if len(sys.argv) > 4 else f"crops/{paper}_Q{n}.png"
c.save(out); print(out, top, end, c.size)
