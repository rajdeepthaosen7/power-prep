"""Concept figures for Electric Circuits Ch 8 (AC power).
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


def fig_power():
    o = []
    x0, y0, P, Qv = 80, 210, 260, 150
    o.append(f'<polygon points="{x0},{y0} {x0 + P},{y0} {x0 + P},{y0 - Qv}" stroke="currentColor" fill="{GREEN}" fill-opacity="0.08" stroke-width="2"/>')
    o.append(ctext(x0 + P / 2, y0 + 18, "P = VI cos φ (W): real work done", "currentColor", 12, italic=False))
    o.append(ctext(x0 + P + 10, y0 - Qv / 2 - 10, "Q = VI sin φ (VAR)", "currentColor", 12, italic=False, anchor="start"))
    o.append(ctext(x0 + P + 10, y0 - Qv / 2 + 8, "goes back and forth", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(x0 + P / 2 - 24, y0 - Qv / 2 - 22, "S = VI (VA)", BLUE, 13, italic=False, anchor="end"))
    a = math.atan2(Qv, P)
    o.append(f'<path d="M{x0 + 50},{y0} A50,50 0 0,0 {x0 + 50 * math.cos(a):.1f},{y0 - 50 * math.sin(a):.1f}" {L}/>')
    o.append(ctext(x0 + 60, y0 - 14, "φ", "currentColor", 14, anchor="start"))
    o.append(ctext(560, 70, "S² = P² + Q²", "currentColor", 13, italic=False))
    o.append(ctext(560, 94, "power factor = cos φ = P / S", "currentColor", 12, italic=False))
    o.append(ctext(560, 118, "inductive load: Q > 0 (lagging)", "currentColor", 12, italic=False))
    o.append(ctext(560, 142, "a capacitor supplies Q and", "currentColor", 12, italic=False))
    o.append(ctext(560, 160, "shrinks the triangle's height", "currentColor", 12, italic=False))
    write("ec8-power", svg(680, 240, "\n".join(o)))


FIGS = {"ec8-power": fig_power}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
