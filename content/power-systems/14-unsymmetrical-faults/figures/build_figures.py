"""Concept figures for Power Systems (unsymmetrical faults).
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




def fig_sequences():
    o = []
    def star(cx, cy, angs, cols, labs, title, r=60):
        o.append(ctext(cx, 22, title, "currentColor", 13, italic=False, weight="600"))
        for a, c, lb in zip(angs, cols, labs):
            x, y = pol(cx, cy, r, a)
            o.append(vec(cx, cy, x, y, c, 2.2))
            lx, ly = pol(cx, cy, r + 16, a)
            o.append(ctext(lx, ly, lb, c, 12))
    star(110, 120, [90, -30, 210], [RED, GREEN, BLUE], ["a1", "b1", "c1"], "Positive: a-b-c")
    star(330, 120, [90, 210, -30], [RED, GREEN, BLUE], ["a2", "b2", "c2"], "Negative: a-c-b")
    o.append(ctext(550, 22, "Zero: all in phase", "currentColor", 13, italic=False, weight="600"))
    for k, (c, lb) in enumerate(zip([RED, GREEN, BLUE], ["a0", "b0", "c0"])):
        x = 530 + k * 20
        o.append(vec(x, 160, x, 100, c, 2.2)); o.append(ctext(x, 88, lb, c, 12))
    o.append(ctext(330, 215, "any unbalanced set = positive + negative + zero sequence sets", "currentColor", 12, italic=False))
    write("c-ps14-sequences", svg(660, 230, "\n".join(o)))


def fig_lg():
    o = []
    def net(y, name, z, col):
        o.append(f'<rect x="120" y="{y}" width="200" height="44" rx="6" stroke="{col}" fill="{col}" fill-opacity="0.1" stroke-width="1.6"/>')
        o.append(ctext(220, y + 22, f"{name} network ({z})", col, 12, italic=False))
    net(30, "positive", "Z1, source E", RED); net(110, "negative", "Z2", GREEN); net(190, "zero", "Z0", BLUE)
    o.append(line(320, 52, 380, 52)); o.append(line(380, 52, 380, 132)); o.append(line(320, 132, 380, 132))
    o.append(line(380, 132, 380, 212)); o.append(line(320, 212, 380, 212))
    o.append(line(120, 52, 80, 52)); o.append(line(80, 52, 80, 212)); o.append(line(80, 212, 120, 212))
    o.append(f'<rect x="66" y="120" width="28" height="26" stroke="currentColor" fill="white" stroke-width="1.6"/>'); o.append(ctext(60, 133, "3Zf", "currentColor", 12, anchor="end", italic=False))
    o.append(ctext(395, 132, "all three in series:", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(395, 152, "Ia1 = Ia2 = Ia0 = E / (Z1 + Z2 + Z0 + 3Zf)", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(395, 172, "fault current If = 3 Ia0", "currentColor", 12, anchor="start", italic=False, weight="600"))
    o.append(ctext(395, 210, "(one loop: positive → negative → zero → 3Zf)", "currentColor", 11, anchor="start", italic=False))
    write("c-ps14-lg", svg(700, 260, "\n".join(o)))


FIGS = {"c-ps14-sequences": fig_sequences, "c-ps14-lg": fig_lg}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
