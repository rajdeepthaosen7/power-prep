"""Concept figures for Electric Circuits Ch 11 (three phase).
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


def fig_star():
    o = []
    cx, cy, r = 200, 150, 100
    cols = {"VR": RED, "VY": ORANGE, "VB": BLUE}
    pts = {}
    for name, ang in [("VR", 90), ("VY", -30), ("VB", 210)]:
        x, y = pol(cx, cy, r, ang)
        pts[name] = (x, y)
        o.append(vec(cx, cy, x, y, cols[name], 2.4, head=9))
        lx, ly = pol(cx, cy, r + 18, ang)
        o.append(ctext(lx, ly, name, cols[name], 13))
    (xr, yr), (xy, yy) = pts["VR"], pts["VY"]
    o.append(vec(xy, yy, xr, yr, GREEN, 2.4, head=9))
    o.append(ctext((xr + xy) / 2 + 26, (yr + yy) / 2 - 4 + 0 * 1, "VRY", GREEN, 13, anchor="start"))
    o.append(ctext(cx - 10, cy + 16, "N", "currentColor", 12))
    o.append(ctext(470, 60, "star (Y) connection", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(470, 86, "line voltage = √3 × phase voltage", GREEN, 13, italic=False))
    o.append(ctext(470, 108, "line voltage leads its phase voltage by 30°", "currentColor", 12, italic=False))
    o.append(ctext(470, 130, "line current = phase current", "currentColor", 12, italic=False))
    o.append(ctext(470, 166, "delta (Δ) connection", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(470, 192, "line current = √3 × phase current", GREEN, 13, italic=False))
    o.append(ctext(470, 214, "line voltage = phase voltage", "currentColor", 12, italic=False))
    o.append(ctext(470, 246, "either way: P = √3 VL IL cos φ", BLUE, 13, italic=False))
    write("ec11-star", svg(680, 290, "\n".join(o)))


FIGS = {"ec11-star": fig_star}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
