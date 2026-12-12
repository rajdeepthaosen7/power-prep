"""Concept figures for aptitude and arithmetic.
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


def train(o, x, y, col, lab, right=True):
    o.append('<rect x="%d" y="%d" width="120" height="30" rx="6" stroke="%s" fill="%s" fill-opacity="0.12" stroke-width="1.8"/>' % (x, y, col, col))
    o.append(ctext(x + 60, y + 20, lab, col, 13, italic=False))
    if right:
        o.append(vec(x + 125, y + 15, x + 175, y + 15, col, 2, head=8))
    else:
        o.append(vec(x - 5, y + 15, x - 55, y + 15, col, 2, head=8))


def gs4():
    o = []
    o.append(ctext(20, 30, "same direction: relative speed = 60 − 40 = 20 km/h", "currentColor", 13, anchor="start", italic=False, weight="600"))
    train(o, 40, 50, BLUE, "A: 60 km/h")
    train(o, 260, 50, RED, "B: 40 km/h")
    o.append(line(20, 85, 640, 85, DASH))
    o.append(ctext(20, 135, "opposite directions: relative speed = 60 + 40 = 100 km/h", "currentColor", 13, anchor="start", italic=False, weight="600"))
    train(o, 40, 155, BLUE, "A: 60 km/h")
    train(o, 380, 155, RED, "B: 40 km/h", right=False)
    o.append(line(20, 190, 640, 190, DASH))
    o.append(ctext(330, 225, "time to cross each other = (sum of the two lengths) ÷ relative speed", "currentColor", 12, italic=False))
    o.append(ctext(330, 243, "km/h × 5/18 = m/s", "currentColor", 12, italic=False))
    write("gs4-relspeed", svg(660, 255, "\n".join(o)))


FIGS = {"gs4-relspeed": gs4}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
