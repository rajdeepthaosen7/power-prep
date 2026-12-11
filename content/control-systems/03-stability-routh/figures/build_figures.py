"""Concept figures for Control Systems Ch 3 (stability and Routh).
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


def cross(o, px, py, col="currentColor"):
    o.append(line(px - 6, py - 6, px + 6, py + 6, f'stroke="{col}" stroke-width="2"')); o.append(line(px - 6, py + 6, px + 6, py - 6, f'stroke="{col}" stroke-width="2"'))


def fig_regions():
    o = []
    ox, oy = 320, 170
    o.append(f'<rect x="30" y="20" width="{ox - 30}" height="300" fill="{GREEN}" fill-opacity="0.08" stroke="none"/>')
    o.append(f'<rect x="{ox}" y="20" width="{610 - ox}" height="300" fill="{RED}" fill-opacity="0.08" stroke="none"/>')
    o.append(vec(30, oy, 610, oy, "currentColor", 1.2, head=7)); o.append(vec(ox, 320, ox, 20, "currentColor", 1.2, head=7))
    o.append(line(ox, 25, ox, 315, f'stroke="{ORANGE}" stroke-width="4" stroke-opacity="0.5"'))
    o.append(ctext(616, oy, "σ", "currentColor", 13, anchor="start")); o.append(ctext(ox + 8, 26, "jω", "currentColor", 13, anchor="start"))
    o.append(ctext(150, 40, "all poles here: STABLE", GREEN, 13, italic=False, weight="bold"))
    o.append(ctext(470, 40, "any pole here: UNSTABLE", RED, 13, italic=False, weight="bold"))
    for px, py in [(110, oy), (200, 110), (200, 230), (250, oy)]:
        cross(o, px, py, GREEN)
    for px, py in [(540, oy), (480, 125), (480, 215)]:
        cross(o, px, py, RED)
    cross(o, ox, 100, ORANGE); cross(o, ox, 240, ORANGE)
    o.append(ctext(ox + 12, 92, "simple poles on the jω axis:", ORANGE, 11, italic=False, anchor="start"))
    o.append(ctext(ox + 12, 108, "MARGINALLY stable (steady oscillation)", ORANGE, 11, italic=False, anchor="start"))
    o.append(circle(ox, oy, 9, f'stroke="{RED}" fill="none" stroke-width="1.6"'))
    o.append(ctext(ox + 14, oy + 20, "a repeated pole on the axis (like 1/s²): UNSTABLE", RED, 11, italic=False, anchor="start"))
    o.append(ctext(ox - 10, 300, "the jω axis is the border", ORANGE, 11, italic=False, anchor="end"))
    write("ct3-regions", svg(640, 330, "\n".join(o)))


def fig_routh():
    o = []
    rows = [("s³", ["1", "2"]), ("s²", ["1", "8"]), ("s¹", ["(1·2 − 1·8)/1 = −6", "0"]), ("s⁰", ["8", ""])]
    x0, y0, rh = 60, 70, 40
    o.append(ctext(320, 25, "Routh array for s³ + s² + 2s + 8 = 0", "currentColor", 14, italic=False, weight="bold"))
    o.append(line(x0 + 40, y0 - 20, x0 + 40, y0 + rh * 4 - 20, 'stroke="currentColor" stroke-width="1.2"'))
    o.append(f'<rect x="{x0 + 48}" y="{y0 - 18}" width="200" height="{rh * 4 - 4}" fill="{BLUE}" fill-opacity="0.08" stroke="{BLUE}" stroke-width="1.2"/>')
    for i, (p, vals) in enumerate(rows):
        y = y0 + i * rh
        o.append(ctext(x0 + 20, y, p, "currentColor", 14))
        o.append(ctext(x0 + 148, y, vals[0], RED if vals[0].endswith("−6") else "currentColor", 14, italic=False))
        o.append(ctext(x0 + 310, y, vals[1], "currentColor", 14, italic=False))
    o.append(ctext(x0 + 148, y0 + rh * 4 + 4, "first column", BLUE, 12, italic=False))
    o.append(vec(x0 + 400, y0 + rh + 8, x0 + 400, y0 + rh * 2 - 8, RED, 1.6, head=7))
    o.append(vec(x0 + 400, y0 + rh * 2 + 8, x0 + 400, y0 + rh * 3 - 8, RED, 1.6, head=7))
    o.append(ctext(x0 + 412, y0 + rh * 1.5, "+ to −  (1st change)", RED, 12, italic=False, anchor="start"))
    o.append(ctext(x0 + 412, y0 + rh * 2.5, "− to +  (2nd change)", RED, 12, italic=False, anchor="start"))
    o.append(ctext(320, y0 + rh * 4 + 34, "2 sign changes in the first column → 2 roots in the right half → unstable", "currentColor", 13, italic=False))
    write("ct3-routh", svg(640, 285, "\n".join(o)))


FIGS = {"ct3-regions": fig_regions, "ct3-routh": fig_routh}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
