import sys, re, subprocess, os
from PIL import Image
SRC = (__import__("os").environ.get("GATE_PDF_DIR") or "/home/claude/pp-repo/sources-public/gate-ee")
# usage: gcrop.py PAPER PAGE QNUM [out]
def words(pdf, page):
    x = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-bbox", pdf, "-"], capture_output=True, text=True).stdout
    pw = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', x)
    W, H = float(pw.group(1)), float(pw.group(2))
    ws = [(float(a), float(b), float(c), float(d), t) for a, b, c, d, t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', x)]
    return W, H, ws
def qtop(ws, n):
    for i, (x0, y0, x1, y1, t) in enumerate(ws):
        if x0 < 120 and (re.fullmatch(rf"Q\.?{n}\.?", t) or (t in ("Q.", "Q") and i+1 < len(ws) and re.fullmatch(rf"{n}\.?", ws[i+1][4]))):
            return y0
    return None
paper, page, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
pdf = f"{SRC}/{paper}.pdf"
W, H, ws = words(pdf, page)
top = qtop(ws, n)
end = None
if top is not None:
    e = qtop(ws, n + 1)
    end = e if e and e > top else None
pages = [page]
img = f"/tmp/pg_{paper}_{page}"
subprocess.run(["pdftoppm", "-r", "150", "-f", str(page), "-l", str(page), "-png", "-singlefile", pdf, img])
im = Image.open(img + ".png"); s = im.width / W
y0 = (top - 8) * s if top is not None else 0
y1 = end * s - 4 if end else im.height
c = im.crop((0, int(max(0, y0)), im.width, int(y1)))
if end is None and top is not None:  # spill to next page top
    W2, H2, ws2 = words(pdf, page + 1)
    e2 = qtop(ws2, n + 1)
    subprocess.run(["pdftoppm", "-r", "150", "-f", str(page+1), "-l", str(page+1), "-png", "-singlefile", pdf, img + "b"])
    im2 = Image.open(img + "b.png")
    if e2:
        c2 = im2.crop((0, 0, im2.width, int(e2 * s) - 4))
        cc = Image.new("RGB", (c.width, c.height + c2.height), "white"); cc.paste(c, (0, 0)); cc.paste(c2, (0, c.height)); c = cc
c.thumbnail((1000, 1600))
out = sys.argv[4] if len(sys.argv) > 4 else f"crops/{paper}_Q{n}.png"
c.save(out); print(out, top, end, c.size)
