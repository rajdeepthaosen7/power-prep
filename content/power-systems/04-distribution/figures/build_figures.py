"""Concept figures for Power Systems Ch 4 (distribution).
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




def fig_schemes():
    o = []
    # radial
    o.append(ctext(150, 20, "Radial: fed from one end", "currentColor", 14, italic=False, weight="600"))
    o.append(f'<rect x="20" y="95" width="40" height="30" {L}/>'); o.append(ctext(40, 110, "SS", "currentColor", 12, italic=False))
    o.append(line(60, 110, 280, 110))
    for x in (110, 170, 230, 280):
        o.append(line(x, 110, x, 150)); o.append(vec(x, 150, x, 170, BLUE, 2))
    o.append(line(170, 110, 170, 60)); o.append(line(170, 60, 240, 60)); o.append(vec(240, 60, 260, 60, BLUE, 2))
    o.append(line(122, 102, 138, 118, f'stroke="{RED}" stroke-width="2.5"')); o.append(line(122, 118, 138, 102, f'stroke="{RED}" stroke-width="2.5"')); o.append(ctext(150, 196, "a fault at the cross cuts off every load beyond it", RED, 12, italic=False)) if False else None; o.append(ctext(205, 196, "a fault here cuts off every load beyond it", RED, 12, italic=False))
    # ring
    cx = 520
    o.append(ctext(cx, 20, "Ring main: each load fed from two sides", "currentColor", 14, italic=False, weight="600"))
    o.append(f'<rect x="{cx-140}" y="55" width="280" height="110" rx="6" {L}/>')
    o.append(f'<rect x="{cx-170}" y="95" width="40" height="30" stroke="currentColor" stroke-width="1.6" fill="white"/>'); o.append(ctext(cx-150, 110, "SS", "currentColor", 12, italic=False))
    for x, y, dx, dy in [(cx-60, 55, 0, -1), (cx+40, 55, 0, -1), (cx+140, 110, 1, 0), (cx+40, 165, 0, 1), (cx-60, 165, 0, 1)]:
        o.append(vec(x, y, x + 22 * dx, y + 22 * dy, BLUE, 2))
    o.append(vec(cx-100, 70, cx-40, 70, GREEN, 1.6)); o.append(vec(cx-100, 150, cx-40, 150, GREEN, 1.6))
    o.append(ctext(cx, 210, "any one section can be lost without losing supply", GREEN, 12, italic=False))
    write("c-ps4-schemes", svg(700, 225, "\n".join(o)))


def fig_one_end():
    o = []
    y = 70
    o.append(f'<rect x="20" y="{y-15}" width="40" height="30" {L}/>'); o.append(ctext(40, y, "A", "currentColor", 13, italic=False))
    o.append(line(60, y, 560, y))
    loads = [(200, "50 A"), (340, "30 A"), (480, "20 A")]
    for x, lab in loads:
        o.append(vec(x, y, x, y + 45, BLUE, 2)); o.append(ctext(x, y + 60, lab, BLUE, 12, italic=False))
    for (x1, x2, cur) in [(60, 200, "100 A"), (200, 340, "50 A"), (340, 480, "20 A")]:
        o.append(ctext((x1 + x2) / 2, y - 18, cur, RED, 12, italic=False))
    o.append(ctext(300, 20, "current in each section = sum of all loads beyond it", RED, 12, italic=False))
    o.append(ctext(300, y + 92, "so the first section carries the most current and has the biggest drop", "currentColor", 12, italic=False))
    write("c-ps4-one-end", svg(600, 180, "\n".join(o)))


def fig_profile():
    xs = [i / 100 for i in range(101)]
    one = [(x, 1 - 0.5 * (2 * x - x * x)) for x in xs]
    both = [(x, 1 - 0.5 * (x - x * x)) for x in xs]
    a = plot([one, both], xmax=1.05, ymin=0.4, ymax=1.05, w=640, h=300, xlabel="distance", ylabel="voltage", left=60,
             xticks=[(0.5, "middle"), (1.0, "far end")], yticks=[(1.0, "V")],
             notes=[(0.35, 0.47, "fed at one end: lowest at the far end", "start"),
                    (0.3, 0.83, "fed at both ends: lowest in the middle, drop only a quarter", "start")])
    write("c-ps4-profile", svg(690, 310, a))


FIGS = {"c-ps4-schemes": fig_schemes, "c-ps4-one-end": fig_one_end, "c-ps4-profile": fig_profile}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
