"""Concept figures for conductors, dielectrics and capacitance.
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


def em2():
    o = []
    cx, yq, yg = 200, 80, 160
    o.append('<rect x="60" y="%d" width="280" height="90" fill="currentColor" opacity="0.07"/>' % yg)
    o.append(line(60, yg, 340, yg, 'stroke="currentColor" stroke-width="2.4"'))
    o.append(ctext(70, yg + 20, "grounded plane (V = 0)", "currentColor", 12, anchor="start", italic=False))
    o.append(circle(cx, yq, 8, 'fill="%s" stroke="none"' % RED))
    o.append(ctext(cx + 14, yq - 8, "+Q at height h", RED, 13, anchor="start", italic=False))
    o.append(circle(cx, 2 * yg - yq, 8, 'fill="none" stroke="%s" stroke-width="2" stroke-dasharray="3 2"' % BLUE))
    o.append(ctext(cx + 14, 2 * yg - yq + 4, "image −Q at depth h", BLUE, 13, anchor="start", italic=False))
    for dx in (-90, -45, 45, 90):
        o.append('<path d="M %d %d Q %d %d %d %d" stroke="%s" fill="none" stroke-width="1.4"/>' % (cx, yq + 8, cx + dx * 0.55, yq + 30, cx + dx, yg, RED))
    o.append(vec(cx, yq + 8, cx, yg - 2, RED, 1.4, head=6))
    o.append(line(cx, yg, cx, 2 * yg - yq - 10, DASH))
    o.append(ctext(400, 70, "the plane can be removed and", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(400, 90, "replaced by an equal and opposite", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(400, 110, "charge at the mirror point", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(400, 140, "the field above the plane is", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(400, 160, "unchanged; below it is zero", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(400, 190, "force on Q = Q² / (4πε₀(2h)²)", RED, 13, anchor="start", italic=False))
    write("em2-images", svg(700, 260, "\n".join(o)))


FIGS = {"em2-images": em2}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
