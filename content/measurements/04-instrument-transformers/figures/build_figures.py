"""Concept figures for Measurements Ch 4 (instrument transformers).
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


def fig_ct():
    o = []
    o.append(line(40, 60, 620, 60, f'stroke="{RED}" stroke-width="3"'))
    o.append(ctext(40, 22, "line carrying large current (primary: 1 turn)", RED, 12, italic=False, anchor="start"))
    o.append(f'<ellipse cx="300" cy="60" rx="28" ry="40" stroke="currentColor" fill="none" stroke-width="5" stroke-opacity="0.6"/>')
    o.append(ctext(336, 36, "core", "currentColor", 11, italic=False, anchor="start"))
    o.append(coil_zig(285, 102, 315, 102, n=5, amp=6))
    o.append(line(285, 102, 250, 102)); o.append(line(250, 102, 250, 180)); o.append(line(315, 102, 350, 102)); o.append(line(350, 102, 350, 180))
    o.append(line(250, 180, 285, 180)); o.append(line(315, 180, 350, 180)); meter(o, 300, 180, "A")
    o.append(ctext(300, 215, "secondary: many turns, 5 A or 1 A full scale", BLUE, 12, italic=False))
    o.append(ctext(470, 130, "never open the secondary", RED, 13, italic=False, weight="bold", anchor="start"))
    o.append(ctext(470, 150, "while primary current flows:", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(470, 168, "no back mmf → core saturates,", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(470, 186, "dangerously high voltage appears", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(320, 250, "a CT is a step-up transformer in voltage, step-down in current; its secondary works almost short-circuited", "currentColor", 11, italic=False))
    write("me4-ct", svg(660, 265, "\n".join(o)))


FIGS = {"me4-ct": fig_ct}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
