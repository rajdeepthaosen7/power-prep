"""Concept figures for Electric Circuits Ch 9 (coupled circuits).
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


def coil(o, x, y, n=4, r=10):
    d = f"M{x},{y}"
    for i in range(n):
        d += f" a{r},{r} 0 0,1 {2 * r},0"
    o.append(f'<path d="{d}" {L}/>')
    return x + 2 * r * n


def pair(o, x0, y, aid):
    o.append(line(x0 - 30, y, x0, y))
    e = coil(o, x0, y)
    o.append(line(e, y, e + 40, y))
    e2 = coil(o, e + 40, y)
    o.append(line(e2, y, e2 + 30, y))
    o.append(circle(x0 + 6, y - 18, 3.5, 'fill="currentColor" stroke="none"'))
    if aid:
        o.append(circle(e + 46, y - 18, 3.5, 'fill="currentColor" stroke="none"'))
    else:
        o.append(circle(e2 - 6, y - 18, 3.5, 'fill="currentColor" stroke="none"'))
    o.append(vec(x0 - 30, y + 14, x0 - 4, y + 14, RED, 1.6, head=6)); o.append(ctext(x0 - 30, y + 26, "i", RED, 12, anchor="start"))
    o.append(ctext(x0 + 40, y + 22, "L1", "currentColor", 12)); o.append(ctext(e + 80, y + 22, "L2", "currentColor", 12))


def fig_dots():
    o = []
    pair(o, 60, 80, True)
    o.append(ctext(160, 125, "current enters both dotted ends: fluxes add", GREEN, 12, italic=False))
    o.append(ctext(160, 145, "L = L1 + L2 + 2M (series aiding)", GREEN, 13, italic=False))
    pair(o, 400, 80, False)
    o.append(ctext(500, 125, "enters one dot, leaves the other: fluxes oppose", RED, 12, italic=False))
    o.append(ctext(500, 145, "L = L1 + L2 − 2M (series opposing)", RED, 13, italic=False))
    o.append(ctext(330, 190, "M = k√(L1 L2), 0 ≤ k ≤ 1. Measure both: M = (L_aid − L_opp) / 4", "currentColor", 12, italic=False))
    write("ec9-dots", svg(680, 205, "\n".join(o)))


FIGS = {"ec9-dots": fig_dots}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
