"""fig.py PDF PAGE x0 y0 x1 y1 OUT.svg  (coords in pixels of the 100-dpi page render) -> grayscale scan SVG (+ crops/last.png)"""
import sys, subprocess, base64, io, os
from PIL import Image, ImageOps
pdf, page = sys.argv[1], int(sys.argv[2]); x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]; out = sys.argv[7]
tmp = "/tmp/figpg"
subprocess.run(["pdftoppm", "-r", "200", "-f", str(page), "-l", str(page), "-png", "-singlefile", pdf, tmp], check=True)
im = Image.open(tmp + ".png").convert("L"); s = 2.0
c = im.crop((int(x0*s), int(y0*s), int(x1*s), int(y1*s)))
inv = ImageOps.invert(c); bb = inv.point(lambda p: 255 if p > 40 else 0).getbbox()
if bb: c = c.crop((max(0,bb[0]-6), max(0,bb[1]-6), min(c.width,bb[2]+6), min(c.height,bb[3]+6)))
if c.width > 900: c = c.resize((900, int(c.height*900/c.width)), Image.LANCZOS)
b = io.BytesIO(); c.save(b, "PNG", optimize=True); data = base64.b64encode(b.getvalue()).decode()
dw, dh = int(c.width*0.75), int(c.height*0.75)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {dw} {dh}" width="{dw}" height="{dh}" class="scan"><image width="{dw}" height="{dh}" href="data:image/png;base64,{data}"/></svg>\n'
if out != "-":
    os.makedirs(os.path.dirname(out), exist_ok=True); open(out, "w").write(svg)
c.save("/home/claude/work/crops/last.png"); print(out, c.size, len(svg))
