"""Concept figures for diodes.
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
def ad5():
    xs = rng(0, 2, 300)
    sup = [(x, math.sin(PI * x)) for x in xs]
    kw = dict(xmax=2, ymin=-1.2, ymax=2.2, w=220, h=190, oy=30, xlabel="t", label_origin=False)
    g1, X1, Y1 = cplot([(sup, BLUE, False)], ox=0, yticks=[(1, "Vm")], **kw)
    g2, X2, Y2 = cplot([(sup, "currentColor", True), ([(x, min(math.sin(PI * x), 0.5)) for x in xs], RED, False)], ox=220,
                       yticks=[(0.5, "V_B")], **kw)
    g3, X3, Y3 = cplot([(sup, "currentColor", True), ([(x, math.sin(PI * x) + 1) for x in xs], GREEN, False)], ox=440,
                       yticks=[(2, "2Vm")], **kw)
    o = [g1, g2, g3]
    o.append(ctext(110, 22, "input", BLUE, 13, italic=False))
    o.append(ctext(330, 22, "clipper: top cut at V_B", RED, 13, italic=False))
    o.append(ctext(550, 22, "clamper: whole wave lifted", GREEN, 13, italic=False))
    o.append(ctext(330, 245, "a clipper removes part of the wave; a clamper keeps the shape and shifts the dc level", "currentColor", 12, italic=False))
    write("ad5-clip", svg(680, 258, "\n".join(o)))


def ad5z():
    g, X, Y = cplot([([(0, 0), (0.6, 0.05), (0.72, 0.5), (0.8, 3.0)], BLUE, False),
                     ([(0, 0), (-4.6, -0.05), (-5, -0.3), (-5.15, -3.0)], RED, False)],
                    xmin=-7, xmax=2, ymin=-3.4, ymax=3.4, w=520, h=300, ox=20, oy=10, xlabel="V", ylabel="I", label_origin=False)
    o = [g, line(X(-7), Y(0), X(0), Y(0), 'stroke="currentColor" stroke-width="1.2"')]
    o.append(ctext(X(0.85) + 6, Y(2.2), "forward: about 0.7 V", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(-5), Y(0) - 12, "−Vz", RED, 13, italic=False))
    o.append(ctext(X(-5.1) - 8, Y(-0.4), "knee: I_ZK", RED, 12, anchor="end", italic=False))
    o.append(ctext(X(-5.15) - 8, Y(-2.8), "I_Zmax (power limit)", RED, 12, anchor="end", italic=False))
    o.append(ctext(X(-5.1) + 10, Y(-1.6), "voltage stays near Vz", RED, 12, anchor="start", italic=False))
    o.append(ctext(X(-5.1) + 10, Y(-1.6) + 15, "while current changes a lot", RED, 12, anchor="start", italic=False))
    write("ad5-zener", svg(620, 320, "\n".join(o)))


FIGS = {"ad5-clip": ad5, "ad5-zener": ad5z}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
