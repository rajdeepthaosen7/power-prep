"""Concept figures for Power Systems (HVDC and FACTS).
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




def fig_hvdc():
    o = []
    y = 90
    o.append(circle(40, y, 20)); o.append(ctext(40, y, "~", "currentColor", 16, italic=False)); o.append(ctext(40, y + 38, "AC grid 1", "currentColor", 11, italic=False))
    o.append(line(60, y, 110, y))
    for cx in (120, 136):
        o.append(circle(cx, y, 14))
    o.append(line(150, y, 180, y))
    o.append(f'<rect x="180" y="{y - 30}" width="90" height="60" rx="6" stroke="{RED}" fill="{RED}" fill-opacity="0.12" stroke-width="1.6"/>')
    o.append(ctext(225, y - 6, "rectifier", RED, 12, italic=False)); o.append(ctext(225, y + 12, "AC → DC", RED, 11, italic=False))
    o.append(line(270, y - 18, 470, y - 18, 'stroke="currentColor" stroke-width="2.4"')); o.append(line(270, y + 18, 470, y + 18, 'stroke="currentColor" stroke-width="2.4"'))
    o.append(ctext(370, y - 32, "+ DC line", "currentColor", 12, italic=False)); o.append(ctext(370, y + 34, "− (bipolar link)", "currentColor", 12, italic=False))
    o.append(vec(330, y, 410, y, GREEN, 2)); o.append(ctext(370, y + 2 - 14 + 14, "", GREEN, 1))
    o.append(f'<rect x="470" y="{y - 30}" width="90" height="60" rx="6" stroke="{BLUE}" fill="{BLUE}" fill-opacity="0.12" stroke-width="1.6"/>')
    o.append(ctext(515, y - 6, "inverter", BLUE, 12, italic=False)); o.append(ctext(515, y + 12, "DC → AC", BLUE, 11, italic=False))
    o.append(line(560, y, 590, y))
    for cx in (600, 616):
        o.append(circle(cx, y, 14))
    o.append(line(630, y, 680, y)); o.append(circle(700, y, 20)); o.append(ctext(700, y, "~", "currentColor", 16, italic=False)); o.append(ctext(700, y + 38, "AC grid 2", "currentColor", 11, italic=False))
    o.append(ctext(370, 160, "only the long-distance link is DC; generation and use stay AC", "currentColor", 12, italic=False))
    o.append(ctext(370, 180, "converters need reactive power and filters; no charging current, no stability limit on the DC line", "currentColor", 12, italic=False))
    write("c-ps17-hvdc", svg(740, 195, "\n".join(o)))


FIGS = {"c-ps17-hvdc": fig_hvdc}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
