"""Concept figures for inverters.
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
def pe5():
    d = 1 / 3
    q = [(0, 0), (0.5 - d, 0), (0.5 - d, 1), (0.5 + d, 1), (0.5 + d, 0), (1.5 - d, 0), (1.5 - d, -1), (1.5 + d, -1), (1.5 + d, 0), (2, 0)]
    f = [(x, 4 / PI * math.sin(PI * d) * math.sin(PI * x)) for x in rng(0, 2)]
    g, X, Y = cplot([(f, "currentColor", True), (q, BLUE, False)], xmax=2, ymin=-1.3, ymax=1.4, w=560, h=220, ox=10, oy=10,
                    xlabel="ωt", label_origin=False, xticks=[(1, "π"), (2, "2π")], yticks=[(1, "Vdc")])
    o = [g]
    o.append(vec(X(0.5 - d), Y(1.2), X(0.5 + d), Y(1.2), ORANGE, 1.4, head=7))
    o.append(ctext(X(0.5), Y(1.2) - 6, "pulse width 2d", ORANGE, 12, italic=False))
    o.append(ctext(300, 252, "quasi-square (single-pulse) output; dashed: its fundamental", "currentColor", 12, italic=False))
    o.append(ctext(300, 270, "Vrms = Vdc √(2d / π); making 2d = 120° removes the third harmonic", "currentColor", 12, italic=False))
    write("pe5-quasi", svg(620, 282, "\n".join(o)))


def pe5s():
    lv = [1/3, 2/3, 1/3, -1/3, -2/3, -1/3]
    pts = []
    for k, v in enumerate(lv):
        pts += [(k / 3, v), ((k + 1) / 3, v)]
    g, X, Y = cplot([(pts, PURPLE, False)], xmax=2, ymin=-0.9, ymax=0.9, w=560, h=200, ox=10, oy=10, xlabel="ωt",
                    label_origin=False, xticks=[(1 / 3, "60°"), (1, "180°"), (2, "360°")],
                    yticks=[(1 / 3, "Vdc/3"), (2 / 3, "2Vdc/3")], left=70)
    o = [g]
    o.append(ctext(300, 232, "180° mode: phase (line-to-neutral) voltage is a six-step wave", "currentColor", 12, italic=False))
    o.append(ctext(300, 250, "line voltage: 120° blocks of height Vdc; each switch conducts 180°, three switches on at a time", "currentColor", 12, italic=False))
    write("pe5-six", svg(640, 262, "\n".join(o)))


FIGS = {"pe5-quasi": pe5, "pe5-six": pe5s}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
