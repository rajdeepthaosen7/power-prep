"""Concept figures for Power Systems (per unit).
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




def fig_zones():
    o = []
    y = 80
    o.append(circle(50, y, 22)); o.append(ctext(50, y, "G", "currentColor", 14, italic=False))
    o.append(line(72, y, 110, y))
    for cx in (130, 150):
        o.append(circle(cx, y, 18))
    o.append(line(168, y, 330, y))
    for cx in (350, 370):
        o.append(circle(cx, y, 18))
    o.append(line(388, y, 450, y)); o.append(vec(450, y, 450, y + 30, "currentColor", 2)); o.append(ctext(470, y + 30, "load", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(140, y - 34, "T1 11/132 kV", "currentColor", 12, italic=False)); o.append(ctext(360, y - 34, "T2 132/33 kV", "currentColor", 12, italic=False))
    o.append(ctext(250, y - 14, "line", "currentColor", 12, italic=False))
    for x1, x2, lab, col in [(15, 138, "zone 1: base 11 kV", RED), (142, 358, "zone 2: base 132 kV", BLUE), (362, 520, "zone 3: base 33 kV", GREEN)]:
        o.append(f'<rect x="{x1}" y="{y + 50}" width="{x2 - x1}" height="26" rx="4" stroke="{col}" fill="{col}" fill-opacity="0.12" stroke-width="1.4"/>')
        o.append(ctext((x1 + x2) / 2, y + 63, lab, col, 12, italic=False))
    o.append(ctext(268, y + 105, "one MVA base everywhere; the kV base changes by each transformer's ratio", "currentColor", 12, italic=False))
    write("c-ps8-zones", svg(540, 200, "\n".join(o)))


FIGS = {"c-ps8-zones": fig_zones}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
