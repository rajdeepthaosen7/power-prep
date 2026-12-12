"""Concept figures for Measurements Ch 2 (bridges and potentiometers).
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


def fig_wheatstone():
    o = []
    A, B, C, D = (300, 40), (180, 150), (300, 260), (420, 150)
    res(o, A[0], A[1], B[0], B[1], "P", dx=-20, dy=-10)
    res(o, A[0], A[1], D[0], D[1], "Q", dx=20, dy=-10)
    res(o, B[0], B[1], C[0], C[1], "R", dx=-20, dy=10)
    res(o, D[0], D[1], C[0], C[1], "S (unknown)", dx=48, dy=10)
    o.append(line(B[0], B[1], 285, B[1])); o.append(line(315, D[1], D[0], D[1]))
    meter(o, 300, 150, "G")
    for p in (A, B, C, D):
        dot(o, *p)
    o.append(line(A[0], A[1], A[0], 20)); o.append(line(A[0], 20, 80, 20)); o.append(line(80, 20, 80, 120))
    battery(o, 80, 120, 180, "E")
    o.append(line(80, 180, 80, 280)); o.append(line(80, 280, C[0], 280)); o.append(line(C[0], 280, C[0], C[1]))
    o.append(ctext(560, 90, "balanced when G reads zero:", "currentColor", 12, italic=False))
    o.append(ctext(560, 116, "P / Q = R / S", BLUE, 15, italic=False, weight="bold"))
    o.append(ctext(560, 140, "so S = R Q / P", BLUE, 13, italic=False))
    o.append(ctext(560, 176, "a null method: the answer does", "currentColor", 11, italic=False))
    o.append(ctext(560, 194, "not depend on the galvanometer's", "currentColor", 11, italic=False))
    o.append(ctext(560, 212, "accuracy, only on its sensitivity", "currentColor", 11, italic=False))
    write("me2-wheatstone", svg(680, 295, "\n".join(o)))


def hcell(o, x, y, lab):
    o.append(line(x - 6, y - 14, x - 6, y + 14, 'stroke="currentColor" stroke-width="2"'))
    o.append(line(x + 6, y - 8, x + 6, y + 8, 'stroke="currentColor" stroke-width="3"'))
    o.append(ctext(x, y + 30, lab, BLUE, 12, italic=False))


def fig_pot():
    o = []
    X0 = 140
    o.append(line(X0, 60, 220, 60)); res(o, 220, 60, 300, 60, "rheostat"); o.append(line(300, 60, 640, 60)); o.append(line(640, 60, 640, 150))
    battery(o, X0, 60, 120, "driver cell"); o.append(line(X0, 120, X0, 150))
    o.append(line(X0, 150, 640, 150, f'stroke="{ORANGE}" stroke-width="5"'))
    o.append(ctext(300, 175, "uniform slide wire: volts per cm is fixed", ORANGE, 12, italic=False))
    dot(o, X0, 150)
    o.append(line(X0, 150, X0, 240)); o.append(line(X0, 240, 244, 240)); hcell(o, 250, 240, "unknown emf Ex"); o.append(line(256, 240, 345, 240))
    meter(o, 360, 240, "G"); o.append(line(375, 240, 460, 240)); o.append(line(460, 240, 460, 158))
    o.append(f'<polygon points="460,152 454,164 466,164" fill="{RED}"/>')
    o.append(ctext(472, 200, "jockey: slide until G reads zero", RED, 12, italic=False, anchor="start"))
    o.append(ctext(472, 220, "Ex = (volts per cm) × length", RED, 12, italic=False, anchor="start"))
    o.append(ctext(472, 240, "no current drawn from Ex at balance", "currentColor", 11, italic=False, anchor="start"))
    write("me2-pot", svg(700, 290, "\n".join(o)))


FIGS = {"me2-wheatstone": fig_wheatstone, "me2-pot": fig_pot}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
