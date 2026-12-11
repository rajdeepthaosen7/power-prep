"""Concept figures for op-amps.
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


def res(o, x1, y1, x2, y2, lab, dx=0, dy=-16, col="currentColor"):
    o.append(coil_zig(x1, y1, x2, y2, n=4, amp=7))
    o.append(ctext((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, lab, col, 13))


def dot(o, x, y):
    o.append(circle(x, y, 3.5, 'fill="currentColor" stroke="none"'))


def battery(o, x, y1, y2, lab):
    cy = (y1 + y2) / 2
    o.append(line(x, y1, x, cy - 6)); o.append(line(x, cy + 6, x, y2))
    o.append(line(x - 14, cy - 6, x + 14, cy - 6, 'stroke="currentColor" stroke-width="2"'))
    o.append(line(x - 8, cy + 6, x + 8, cy + 6, 'stroke="currentColor" stroke-width="3"'))
    o.append(ctext(x - 20, cy, lab, "currentColor", 12, anchor="end"))


def meter(o, x, y, lab, r=15):
    o.append(circle(x, y, r))
    o.append(ctext(x, y, lab, "currentColor", 13, italic=False))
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
def opamp(o, x, y):
    o.append('<polygon points="%d,%d %d,%d %d,%d" %s/>' % (x, y - 50, x, y + 50, x + 90, y, L))
    o.append(ctext(x + 10, y - 21, "−", "currentColor", 16, italic=False))
    o.append(ctext(x + 10, y + 31, "+", "currentColor", 16, italic=False))


def ad7():
    o = []
    opamp(o, 300, 150)
    o.append(line(80, 125, 160, 125)); res(o, 160, 125, 230, 125, "R1")
    o.append(line(230, 125, 300, 125))
    dot(o, 260, 125)
    o.append(line(260, 125, 260, 60)); o.append(line(260, 60, 320, 60)); res(o, 320, 60, 390, 60, "Rf")
    o.append(line(390, 60, 430, 60)); o.append(line(430, 60, 430, 150))
    o.append(line(390, 150, 480, 150)); dot(o, 430, 150)
    o.append(line(300, 175, 270, 175)); o.append(line(270, 175, 270, 210))
    o.append(line(256, 210, 284, 210)); o.append(line(262, 216, 278, 216)); o.append(line(267, 222, 273, 222))
    o.append(ctext(70, 129, "vin", "currentColor", 14, anchor="end"))
    o.append(ctext(488, 154, "vout", "currentColor", 14, anchor="start"))
    o.append(ctext(250, 145, "0 V", GREEN, 12, anchor="end", italic=False))
    o.append(ctext(300, 262, "the − input sits at 0 V (virtual ground), so the current vin/R1 all flows through Rf", "currentColor", 12, italic=False))
    o.append(ctext(300, 282, "vout = −(Rf / R1) vin; the input resistance seen by the source is just R1", "currentColor", 12, italic=False))
    write("ad7-inv", svg(620, 295, "\n".join(o)))


def ad7i():
    sq = [(0, 1), (0.5, 1), (0.5, -1), (1, -1), (1, 1), (1.5, 1), (1.5, -1), (2, -1)]
    tri = [(0, 0), (0.5, -1), (1, 0), (1.5, -1), (2, 0)]
    g1, X1, Y1 = cplot([(sq, BLUE, False)], xmax=2, ymin=-1.3, ymax=1.3, w=300, h=150, ox=0, oy=30, xlabel="t", label_origin=False)
    g2, X2, Y2 = cplot([(tri, RED, False)], xmax=2, ymin=-1.3, ymax=1.3, w=300, h=150, ox=320, oy=30, xlabel="t", label_origin=False)
    o = [g1, g2]
    o.append(ctext(150, 22, "input: square wave", BLUE, 13, italic=False))
    o.append(ctext(470, 22, "integrator output: triangle", RED, 13, italic=False))
    o.append(ctext(310, 205, "vout = −(1 / RC) ∫ vin dt: a constant input gives a straight ramp, going down while vin is positive", "currentColor", 12, italic=False))
    write("ad7-integ", svg(640, 220, "\n".join(o)))


FIGS = {"ad7-inv": ad7, "ad7-integ": ad7i}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
