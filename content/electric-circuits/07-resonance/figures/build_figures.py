"""Concept figures for Electric Circuits Ch 7 (resonance).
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


def fig_curve():
    o = []
    X = lambda w: 100 + w * 250
    Y = lambda y: 230 - y * 180
    o.append(vec(X(0), Y(0), X(2.2), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(0), X(0), Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(2.2) + 6, Y(0), "ω", "currentColor", 13, anchor="start")); o.append(ctext(X(0) + 8, Y(1.15), "current I", "currentColor", 13, anchor="start"))
    Q = 4.0
    f = lambda w: 1 / math.sqrt(1 + Q * Q * (w - 1 / w) ** 2)
    ws = [0.02 + i * 0.01 for i in range(214)]
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Y(f(w)):.1f}" for w in ws) + f'" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    w1 = (-1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2; w2 = w1 + 1 / Q
    o.append(line(X(1), Y(0), X(1), Y(1), DASH)); o.append(line(X(0), Y(1), X(1), Y(1), DASH))
    o.append(line(X(0), Y(0.707), X(w2), Y(0.707), DASH))
    for w in (w1, w2):
        o.append(line(X(w), Y(0), X(w), Y(0.707), DASH))
    o.append(ctext(X(0) - 6, Y(1), "Imax = V/R", "currentColor", 11, italic=False, anchor="end"))
    o.append(ctext(X(0) - 6, Y(0.707), "0.707 Imax", "currentColor", 11, italic=False, anchor="end"))
    o.append(ctext(X(1), Y(0) + 14, "ω0", "currentColor", 12)); o.append(ctext(X(w1) - 4, Y(0) + 14, "ω1", "currentColor", 12, anchor="end")); o.append(ctext(X(w2) + 4, Y(0) + 14, "ω2", "currentColor", 12, anchor="start"))
    o.append(vec(X(w1), Y(0.5), X(w2), Y(0.5), RED, 1.4, head=6)); o.append(vec(X(w2), Y(0.5), X(w1), Y(0.5), RED, 1.4, head=6))
    o.append(ctext(X(1.3), Y(0.6), "bandwidth = ω2 − ω1 = ω0 / Q", RED, 12, italic=False, anchor="start"))
    o.append(ctext(X(1.35), Y(1) - 4, "ω0 = 1/√(LC): XL = XC, Z = R (smallest)", BLUE, 12, italic=False, anchor="start"))
    o.append(ctext(X(1.35), Y(0.85), "ω1 and ω2 are the half-power points", "currentColor", 11, italic=False, anchor="start"))
    write("ec7-curve", svg(700, 260, "\n".join(o)))


FIGS = {"ec7-curve": fig_curve}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
