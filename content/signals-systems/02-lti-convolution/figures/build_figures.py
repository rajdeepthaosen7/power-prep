"""Concept figures for LTI systems and convolution.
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
def ss2():
    kw = dict(ymin=-0.2, ymax=1.4, w=200, h=150, oy=30, xlabel="t", label_origin=True)
    g1, X1, Y1 = cplot([([(-0.5, 0), (0, 0), (0, 1), (1, 1), (1, 0), (1.6, 0)], BLUE, False)], xmin=-0.5, xmax=1.6, ox=0, xticks=[(1, "1")], **kw)
    g2, X2, Y2 = cplot([([(-0.5, 0), (0, 0), (0, 1), (1, 1), (1, 0), (1.6, 0)], GREEN, False)], xmin=-0.5, xmax=1.6, ox=215, xticks=[(1, "1")], **kw)
    g3, X3, Y3 = cplot([([(-0.3, 0), (0, 0), (1, 1), (2, 0), (2.4, 0)], RED, False)], xmin=-0.3, xmax=2.4, ox=440, xticks=[(1, "1"), (2, "2")], yticks=[(1, "1")], **kw)
    o = [g1, g2, g3]
    o.append(ctext(100, 22, "x(t): pulse of width 1", BLUE, 12, italic=False))
    o.append(ctext(315, 22, "h(t): pulse of width 1", GREEN, 12, italic=False))
    o.append(ctext(540, 22, "y(t) = x(t) * h(t): triangle", RED, 12, italic=False))
    o.append(ctext(207, 105, "*", "currentColor", 22, italic=False))
    o.append(ctext(428, 105, "=", "currentColor", 22, italic=False))
    o.append(ctext(330, 205, "flip one pulse, slide it across the other, and add up the overlap: the area grows, peaks, then shrinks", "currentColor", 12, italic=False))
    o.append(ctext(330, 223, "width of the result = sum of the widths; area of the result = product of the areas", "currentColor", 12, italic=False))
    write("ss2-conv", svg(680, 235, "\n".join(o)))


def ss2p():
    o = []
    cx, cy = 170, 150
    o.append(vec(cx - 140, cy, cx + 140, cy, "currentColor", 1.3, head=8))
    o.append(vec(cx, cy + 110, cx, cy - 115, "currentColor", 1.3, head=8))
    o.append(ctext(cx + 146, cy + 4, "σ", "currentColor", 14, anchor="start"))
    o.append(ctext(cx + 8, cy - 112, "jω", "currentColor", 14, anchor="start"))
    o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" opacity="0.10"/>' % (cx - 140, cy - 110, 140, 220, GREEN))
    o.append(ctext(cx - 70, cy + 128, "stable side", GREEN, 12, italic=False))
    o.append(ctext(cx + 70, cy + 128, "unstable side", RED, 12, italic=False))
    pts = [(-80, 0, GREEN, "decays"), (-60, -60, GREEN, "decaying wobble"), (-60, 60, GREEN, ""), (0, -70, ORANGE, "steady wobble"), (0, 70, ORANGE, ""), (70, 0, RED, "grows")]
    for dx, dy, c, lab in pts:
        x, y = cx + dx, cy + dy
        o.append(line(x - 6, y - 6, x + 6, y + 6, 'stroke="%s" stroke-width="2.4"' % c))
        o.append(line(x - 6, y + 6, x + 6, y - 6, 'stroke="%s" stroke-width="2.4"' % c))
        o.append(ctext(x, y - 12, lab, c, 12, italic=False))
    o.append(ctext(330, 60, "poles of H(s), for a causal system:", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(330, 86, "all poles in the left half → BIBO stable", GREEN, 13, anchor="start", italic=False))
    o.append(ctext(330, 110, "simple poles on the jω axis → marginal", ORANGE, 13, anchor="start", italic=False))
    o.append(ctext(330, 128, "(a bounded input at that frequency", ORANGE, 12, anchor="start", italic=False))
    o.append(ctext(330, 144, "gives an unbounded output)", ORANGE, 12, anchor="start", italic=False))
    o.append(ctext(330, 170, "any pole in the right half → unstable", RED, 13, anchor="start", italic=False))
    o.append(ctext(330, 200, "complex poles always come in mirror pairs", "currentColor", 12, anchor="start", italic=False))
    write("ss2-poles", svg(640, 292, "\n".join(o)))


FIGS = {"ss2-conv": ss2, "ss2-poles": ss2p}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
