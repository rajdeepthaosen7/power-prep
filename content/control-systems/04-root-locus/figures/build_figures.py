"""Concept figures for Control Systems Ch 4 (root locus).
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


import numpy as np


def cross(o, px, py, col="currentColor"):
    o.append(line(px - 6, py - 6, px + 6, py + 6, f'stroke="{col}" stroke-width="2"')); o.append(line(px - 6, py + 6, px + 6, py - 6, f'stroke="{col}" stroke-width="2"'))


def branches(den, kmax, n=1500):
    """Track the closed-loop roots of den(s) + K = 0 as K rises; return one list of points per branch."""
    ks = np.concatenate([np.linspace(0, 1, n // 3) ** 3 * kmax * 0.05, np.linspace(kmax * 0.05, kmax, n)])
    prev = np.sort_complex(np.roots(den))
    out = [[r] for r in prev]
    for k in ks[1:]:
        p = list(den); p[-1] += k
        r = list(np.roots(p))
        cur = []
        for q in prev:
            j = min(range(len(r)), key=lambda i: abs(r[i] - q))
            cur.append(r.pop(j))
        for b, q in zip(out, cur):
            b.append(q)
        prev = cur
    return out


def axes(o, X, Y, xmin, xmax, ymin, ymax, ticks):
    o.append(vec(X(xmin), Y(0), X(xmax), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(ymin), X(0), Y(ymax), "currentColor", 1.2, head=7))
    o.append(ctext(X(xmax) + 6, Y(0), "σ", "currentColor", 13, anchor="start")); o.append(ctext(X(0) + 8, Y(ymax) + 4, "jω", "currentColor", 13, anchor="start"))
    for v in ticks:
        o.append(line(X(v), Y(0) - 3, X(v), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"'))
        o.append(ctext(X(v), Y(0) + 14, f"{v:g}".replace("-", "−"), "currentColor", 11, italic=False))


def draw(o, X, Y, bs):
    for b in bs:
        pts = " ".join(f"{X(z.real):.1f},{Y(z.imag):.1f}" for z in b)
        o.append(f'<polyline points="{pts}" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')


def fig_simple():
    o = []
    X = lambda x: 300 + x * 110
    Y = lambda y: 170 - y * 60
    axes(o, X, Y, -2.6, 1.0, -2.6, 2.6, [-2, -1])
    draw(o, X, Y, branches([1, 2, 0], 8))
    cross(o, X(0), Y(0)); cross(o, X(-2), Y(0))
    o.append(circle(X(-1), Y(0), 4, f'fill="{RED}" stroke="none"'))
    o.append(ctext(X(-1) + 8, Y(0) + 26, "breakaway at s = −1 (K = 1)", RED, 11, italic=False, anchor="start"))
    o.append(ctext(X(-1) - 8, Y(2.3), "K grows ↑", BLUE, 11, italic=False, anchor="end"))
    o.append(ctext(X(-1) - 8, Y(-2.3), "K grows ↓", BLUE, 11, italic=False, anchor="end"))
    o.append(ctext(X(-2), Y(0) - 16, "pole", "currentColor", 11, italic=False))
    o.append(ctext(X(0) - 22, Y(0) - 16, "pole", "currentColor", 11, italic=False))
    o.append(ctext(470, 40, "G(s)H(s) = K / (s(s + 2))", "currentColor", 13, italic=False, anchor="start"))
    o.append(ctext(470, 62, "stable for every K > 0,", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(470, 78, "but more K gives more overshoot", "currentColor", 11, italic=False, anchor="start"))
    write("ct4-simple", svg(680, 340, "\n".join(o)))


def fig_third():
    o = []
    X = lambda x: 360 + x * 95
    Y = lambda y: 190 - y * 52
    axes(o, X, Y, -3.4, 1.6, -3.2, 3.2, [-3, -2, -1, 1])
    bs = branches([1, 3, 2, 0], 40)
    bs = [[z for z in b if abs(z.imag) < 3.1 and z.real > -3.3] for b in bs]
    draw(o, X, Y, bs)
    for p in (0, -1, -2):
        cross(o, X(p), Y(0))
    # asymptotes from the centroid -1 at ±60° and 180°
    for ang in (60, -60):
        a = math.radians(ang)
        o.append(line(X(-1), Y(0), X(-1 + 3.4 * math.cos(a)), Y(3.4 * math.sin(a)), f'stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="6 4"'))
    o.append(circle(X(-1), Y(0), 4, f'fill="{ORANGE}" stroke="none"'))
    o.append(ctext(X(-1) - 10, Y(0) + 30, "centroid −1", ORANGE, 11, italic=False, anchor="end"))
    o.append(ctext(X(-0.5) - 4, Y(1.25), "asymptote 60°", ORANGE, 11, italic=False, anchor="end"))
    bx = -1 + 1 / math.sqrt(3)
    o.append(circle(X(bx), Y(0), 4, f'fill="{RED}" stroke="none"'))
    o.append(line(X(bx), Y(0), X(-1.25), Y(0.5), f'stroke="{RED}" stroke-width="1"'))
    o.append(ctext(X(-1.3), Y(0.55), "breakaway −0.42", RED, 11, italic=False, anchor="end"))
    w = math.sqrt(2)
    for s_ in (1, -1):
        o.append(circle(X(0), Y(s_ * w), 4, f'fill="{GREEN}" stroke="none"'))
    o.append(ctext(X(0) + 10, Y(w) - 2, "crosses at ±j1.41 when K = 6", GREEN, 11, italic=False, anchor="start"))
    o.append(ctext(30, 30, "G(s)H(s) = K / (s(s + 1)(s + 2))", "currentColor", 13, italic=False, anchor="start"))
    o.append(ctext(30, 52, "stable only for 0 < K < 6", "currentColor", 11, italic=False, anchor="start"))
    write("ct4-third", svg(680, 380, "\n".join(o)))


FIGS = {"ct4-simple": fig_simple, "ct4-third": fig_third}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
