"""Concept figures for dc-dc converters.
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
def pe4():
    D = 0.4
    v = []
    for k in range(3):
        v += [(k, 0), (k, 1), (k + D, 1), (k + D, 0)]
    v.append((3, 0))
    i = []
    for k in range(3):
        i += [(k, 0.7), (k + D, 1.3)]
    i.append((3, 0.7))
    g1, X1, Y1 = cplot([(v, BLUE, False)], xmax=3.2, ymin=0, ymax=1.3, w=520, h=130, ox=10, oy=10, xlabel="t", label_origin=False,
                       xticks=[(D, "DT"), (1, "T")], yticks=[(1, "Vs")], guides=[((0, D), (3, D))])
    g2, X2, Y2 = cplot([(i, RED, False)], xmax=3.2, ymin=0, ymax=1.5, w=520, h=130, ox=10, oy=140, xlabel="t", label_origin=False,
                       yticks=[(1.0, "Io")], guides=[((0, 1.0), (3, 1.0))])
    o = [g1, g2]
    o.append(ctext(X1(3.05), Y1(0.5), "average = D·Vs", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X2(3.05), Y2(1.2), "inductor current", RED, 12, anchor="start", italic=False))
    o.append(ctext(X2(3.05), Y2(1.2) + 15, "ripples around Io", RED, 12, anchor="start", italic=False))
    o.append(ctext(300, 292, "buck chopper: switch on for DT, off for the rest of T, so Vo = D·Vs", "currentColor", 12, italic=False))
    write("pe4-buck", svg(660, 305, "\n".join(o)))


def pe4g():
    ds = rng(0, 0.9, 180)
    g, X, Y = cplot([([(d, d) for d in ds], BLUE, False),
                     ([(d, 1 / (1 - d)) for d in ds if 1 / (1 - d) <= 5], RED, False),
                     ([(d, d / (1 - d)) for d in ds if d / (1 - d) <= 5], GREEN, False)],
                    xmax=1, ymin=0, ymax=5, w=420, h=260, ox=10, oy=10, xlabel="duty D", ylabel="Vo / Vs", label_origin=True,
                    xticks=[(0.5, "0.5"), (1, "1")], yticks=[(1, "1")], guides=[((0, 1), (1, 1)), ((0.5, 0), (0.5, 2))])
    o = [g]
    o.append(ctext(440, 60, "boost: 1 / (1 − D)", RED, 13, anchor="start", italic=False))
    o.append(ctext(440, 84, "buck-boost: D / (1 − D)", GREEN, 13, anchor="start", italic=False))
    o.append(ctext(440, 108, "(output reversed)", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(440, 132, "buck: D", BLUE, 13, anchor="start", italic=False))
    o.append(ctext(440, 172, "at D = 0.5 the buck-boost", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(440, 188, "gives Vo = Vs", "currentColor", 12, anchor="start", italic=False))
    write("pe4-gain", svg(640, 280, "\n".join(o)))


FIGS = {"pe4-buck": pe4, "pe4-gain": pe4g}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
