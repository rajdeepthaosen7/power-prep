"""Concept figures for Control Systems Ch 7 (state space).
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


BOX = 'stroke="currentColor" fill="none" stroke-width="1.6"'


def block(o, x, y, w, h, lab):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" {BOX}/>')
    o.append(ctext(x + w / 2, y + h / 2, lab, "currentColor", 15))


def summer(o, cx, cy):
    o.append(circle(cx, cy, 13))
    o.append(line(cx - 9, cy - 9, cx + 9, cy + 9, 'stroke="currentColor" stroke-width="1.2"'))
    o.append(line(cx - 9, cy + 9, cx + 9, cy - 9, 'stroke="currentColor" stroke-width="1.2"'))


def fig_state():
    o = []
    y = 130
    o.append(ctext(30, y - 14, "u", "currentColor", 15))
    o.append(vec(20, y, 90, y, "currentColor", 1.6, head=8))
    block(o, 90, y - 22, 60, 44, "B")
    o.append(vec(150, y, 207, y, "currentColor", 1.6, head=8))
    summer(o, 220, y)
    o.append(vec(233, y, 290, y, "currentColor", 1.6, head=8)); o.append(ctext(262, y - 14, "ẋ", "currentColor", 15))
    block(o, 290, y - 22, 60, 44, "∫")
    o.append(vec(350, y, 450, y, "currentColor", 1.6, head=8)); o.append(ctext(400, y - 14, "x", "currentColor", 15))
    block(o, 450, y - 22, 60, 44, "C")
    o.append(vec(510, y, 567, y, "currentColor", 1.6, head=8))
    summer(o, 580, y)
    o.append(vec(593, y, 650, y, "currentColor", 1.6, head=8)); o.append(ctext(640, y - 14, "y", "currentColor", 15))
    # A feedback
    o.append(circle(400, y, 3, 'fill="currentColor" stroke="none"'))
    o.append(line(400, y, 400, 220, L)); o.append(line(400, 220, 350, 220, L))
    block(o, 290, 198, 60, 44, "A")
    o.append(line(290, 220, 220, 220, L)); o.append(vec(220, 220, 220, y + 13, "currentColor", 1.6, head=8))
    # D feed-through
    o.append(circle(60, y, 3, 'fill="currentColor" stroke="none"'))
    o.append(line(60, y, 60, 45, L)); o.append(line(60, 45, 290, 45, L))
    block(o, 290, 23, 60, 44, "D")
    o.append(line(350, 45, 580, 45, L)); o.append(vec(580, 45, 580, y - 13, "currentColor", 1.6, head=8))
    o.append(ctext(330, 278, "ẋ = Ax + Bu says how the state changes; y = Cx + Du says what we measure", "currentColor", 13, italic=False))
    o.append(ctext(330, 300, "the loop through A holds the system's own dynamics: its eigenvalues are the poles", BLUE, 12, italic=False))
    write("ct7-state", svg(680, 315, "\n".join(o)))


FIGS = {"ct7-state": fig_state}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
