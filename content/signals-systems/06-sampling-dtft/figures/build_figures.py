"""Concept figures for sampling and DTFT.
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
L = 'stroke="currentColor" fill="none" stroke-width="1.6"'
DASH = 'stroke="currentColor" fill="none" stroke-width="1.2" stroke-dasharray="5 4"'
BLUE = "#2f6bff"
RED = "#e5484d"
GREEN = "#1f9d55"
PURPLE = "#8e4ec6"
ORANGE = "#d9822b"


def write(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, attrs=L):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {attrs}/>'


def circle(cx, cy, r, attrs=L):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" {attrs}/>'


def vec(x1, y1, x2, y2, color="currentColor", width=2.2, dash=False, head=9):
    d = ' stroke-dasharray="6 4"' if dash else ""
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    px, py = -math.sin(ang) * head * 0.45, math.cos(ang) * head * 0.45
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')


def ctext(x, y, s, color, size=13, anchor="middle", italic=True, weight=None):
    st = ' font-style="italic"' if italic else ""
    wt = f' font-weight="{weight}"' if weight else ""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{st}{wt}>{s}</text>')


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def coil_zig(x1, y1, x2, y2, n=5, amp=6):
    """A winding drawn as a small zig-zag along a straight line."""
    pts = [(x1, y1)]
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    m = 2 * n
    for i in range(1, m):
        t = i / m
        s = amp if i % 2 else -amp
        pts.append((x1 + dx * t + px * s, y1 + dy * t + py * s))
    pts.append((x2, y2))
    return '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" stroke="currentColor" fill="none" stroke-width="1.6"/>'


def cplot(cser, **kw):
    """plot() axes plus coloured series. cser: [(points, colour, dashed?)]"""
    g = plot([], **kw)
    xmin = kw.get("xmin", 0.0); xmax = kw["xmax"]; ymin = kw["ymin"]; ymax = kw["ymax"]
    w = kw.get("w", 240); h = kw.get("h", 130); ox = kw.get("ox", 0); oy = kw.get("oy", 0)
    Lm = kw.get("left", 40); Rm = 26 + 7.5 * len(kw.get("xlabel", "t") or ""); T, B = 18, 26
    pw, ph = w - Lm - Rm, h - T - B
    X = lambda x: ox + Lm + (x - xmin) / (xmax - xmin) * pw
    Y = lambda y: oy + T + (ymax - y) / (ymax - ymin) * ph
    out = [g]
    for pts, col, d in cser:
        p = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
        extra = ' stroke-dasharray="5 4" opacity="0.8"' if d else ""
        out.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{1.3 if d else 2.2}" stroke-linejoin="round"{extra}/>')
    return "\n".join(out), X, Y


def rng(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


PI = math.pi
def tri_s(c, fm, col):
    return ([(c - fm, 0), (c, 1), (c + fm, 0)], col, False)


def ss6():
    fm = 1
    a = [tri_s(k * 3, fm, BLUE if k == 0 else GREEN) for k in (-1, 0, 1)]
    g1, X1, Y1 = cplot(a, xmin=-4.5, xmax=4.5, ymin=0, ymax=1.3, w=320, h=150, ox=0, oy=30, xlabel="f", label_origin=False,
                       xticks=[(0, "0"), (3, "fs"), (-3, "−fs")])
    b = [tri_s(k * 1.6, fm, BLUE if k == 0 else RED) for k in (-2, -1, 0, 1, 2)]
    g2, X2, Y2 = cplot(b, xmin=-4.5, xmax=4.5, ymin=0, ymax=1.3, w=320, h=150, ox=340, oy=30, xlabel="f", label_origin=False,
                       xticks=[(0, "0"), (1.6, "fs"), (-1.6, "−fs")])
    o = [g1, g2]
    o.append(ctext(160, 22, "fs > 2fm: copies stay apart", GREEN, 13, italic=False))
    o.append(ctext(500, 22, "fs < 2fm: copies overlap (aliasing)", RED, 13, italic=False))
    o.append(ctext(330, 205, "sampling repeats the spectrum at every multiple of fs; a low-pass filter", "currentColor", 12, italic=False))
    o.append(ctext(330, 223, "gets the original back only if the copies don't overlap. Nyquist rate = 2 fm", "currentColor", 12, italic=False))
    write("ss6-alias", svg(680, 235, "\n".join(o)))


FIGS = {"ss6-alias": ss6}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
