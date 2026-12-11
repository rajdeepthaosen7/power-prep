"""Concept figures for vectors and electrostatics.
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


def em1():
    o = []
    # sphere
    cx, cy = 110, 130
    o.append(circle(cx, cy, 60, 'stroke="%s" fill="none" stroke-width="1.8" stroke-dasharray="6 4"' % BLUE))
    o.append('<ellipse cx="%d" cy="%d" rx="60" ry="16" %s/>' % (cx, cy, DASH))
    o.append(circle(cx, cy, 5, 'fill="%s" stroke="none"' % RED))
    for a in range(0, 360, 45):
        x1, y1 = pol(cx, cy, 14, a); x2, y2 = pol(cx, cy, 82, a)
        o.append(vec(x1, y1, x2, y2, RED, 1.4, head=6))
    o.append(ctext(cx, 24, "point charge: sphere", BLUE, 13, italic=False))
    o.append(ctext(cx, 232, "E = Q / (4πε₀r²)", "currentColor", 13, italic=False))
    # cylinder
    cx = 330
    o.append('<ellipse cx="%d" cy="70" rx="40" ry="12" stroke="%s" fill="none" stroke-width="1.8" stroke-dasharray="6 4"/>' % (cx, BLUE))
    o.append('<ellipse cx="%d" cy="190" rx="40" ry="12" stroke="%s" fill="none" stroke-width="1.8" stroke-dasharray="6 4"/>' % (cx, BLUE))
    o.append(line(cx - 40, 70, cx - 40, 190, 'stroke="%s" stroke-width="1.8" stroke-dasharray="6 4"' % BLUE))
    o.append(line(cx + 40, 70, cx + 40, 190, 'stroke="%s" stroke-width="1.8" stroke-dasharray="6 4"' % BLUE))
    o.append(line(cx, 45, cx, 215, 'stroke="%s" stroke-width="3"' % RED))
    for y in (95, 130, 165):
        o.append(vec(cx + 4, y, cx + 70, y, RED, 1.4, head=6)); o.append(vec(cx - 4, y, cx - 70, y, RED, 1.4, head=6))
    o.append(ctext(cx, 24, "line charge: cylinder", BLUE, 13, italic=False))
    o.append(ctext(cx, 232, "E = ρL / (2πε₀r)", "currentColor", 13, italic=False))
    # sheet
    cx = 540
    o.append('<polygon points="500,80 560,60 560,190 500,210" stroke="%s" fill="%s" fill-opacity="0.15" stroke-width="1.6"/>' % (RED, RED))
    o.append('<rect x="505" y="118" width="50" height="30" rx="4" stroke="%s" fill="none" stroke-width="1.8" stroke-dasharray="5 3"/>' % BLUE)
    for y in (100, 135, 170):
        o.append(vec(565, y, 620, y, RED, 1.4, head=6)); o.append(vec(495, y, 440, y, RED, 1.4, head=6))
    o.append(ctext(cx, 24, "sheet: small pillbox", BLUE, 13, italic=False))
    o.append(ctext(cx, 232, "E = ρs / (2ε₀), same at any distance", "currentColor", 13, italic=False))
    o.append(ctext(330, 262, "pick a closed surface (dashed) where E is the same everywhere on it; then E × area = charge inside / ε₀", "currentColor", 12, italic=False))
    write("em1-gauss", svg(680, 275, "\n".join(o)))


def em1e():
    o = []
    cx, cy = 170, 150
    for r in (40, 70, 100):
        o.append(circle(cx, cy, r, 'stroke="%s" fill="none" stroke-width="1.4" stroke-dasharray="5 4"' % BLUE))
    o.append(circle(cx, cy, 7, 'fill="%s" stroke="none"' % RED))
    o.append(ctext(cx, cy + 4, "+", "white", 12, italic=False, weight="700"))
    for a in range(0, 360, 30):
        x1, y1 = pol(cx, cy, 12, a); x2, y2 = pol(cx, cy, 125, a)
        o.append(vec(x1, y1, x2, y2, RED, 1.3, head=6))
    o.append(ctext(cx + 104, cy - 58, "V3", BLUE, 12, italic=False))
    o.append(ctext(cx + 70, cy - 34, "V2", BLUE, 12, italic=False))
    o.append(ctext(cx + 38, cy - 14, "V1", BLUE, 12, italic=False))
    o.append(ctext(330, 80, "red: field lines (direction of E)", RED, 13, anchor="start", italic=False))
    o.append(ctext(330, 104, "blue dashed: equipotential surfaces", BLUE, 13, anchor="start", italic=False))
    o.append(ctext(330, 140, "they always cross at right angles", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(330, 164, "moving along an equipotential takes no work", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(330, 188, "E = −grad V: E points towards falling V", "currentColor", 13, anchor="start", italic=False))
    write("em1-equip", svg(640, 300, "\n".join(o)))


FIGS = {"em1-gauss": em1, "em1-equip": em1e}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
