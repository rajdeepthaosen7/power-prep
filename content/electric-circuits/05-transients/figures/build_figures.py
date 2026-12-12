"""Concept figures for Electric Circuits Ch 5 (transients).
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


def fig_rc():
    o = []
    X = lambda t: 60 + t * 105
    Y = lambda y: 210 - y * 160
    o.append(vec(X(0), Y(0), X(5.3), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(0), X(0), Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(5.3) + 6, Y(0), "t", "currentColor", 13, anchor="start"))
    ts = [i * 0.03 for i in range(168)]
    o.append('<polyline points="' + " ".join(f"{X(t):.1f},{Y(1 - math.exp(-t)):.1f}" for t in ts) + f'" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    o.append('<polyline points="' + " ".join(f"{X(t):.1f},{Y(math.exp(-t)):.1f}" for t in ts) + f'" stroke="{RED}" fill="none" stroke-width="2.4"/>')
    o.append(line(X(0), Y(1), X(5), Y(1), DASH))
    for t, lab in [(1, "τ"), (2, "2τ"), (3, "3τ"), (4, "4τ"), (5, "5τ")]:
        o.append(line(X(t), Y(0) - 3, X(t), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"')); o.append(ctext(X(t), Y(0) + 14, lab, "currentColor", 12))
    o.append(line(X(1), Y(0), X(1), Y(0.632), DASH)); o.append(circle(X(1), Y(0.632), 4, f'fill="{BLUE}" stroke="none"')); o.append(circle(X(1), Y(0.368), 4, f'fill="{RED}" stroke="none"'))
    o.append(ctext(X(1) + 8, Y(0.53), "63.2 % charged", BLUE, 11, italic=False, anchor="start"))
    o.append(ctext(X(1) + 8, Y(0.368) + 4, "current down to 36.8 %", RED, 11, italic=False, anchor="start"))
    o.append(ctext(X(3.3), Y(1) - 14, "capacitor voltage vC = V(1 − e^(−t/τ))", BLUE, 12, italic=False))
    o.append(ctext(X(3.3), Y(0.18), "current i = (V/R) e^(−t/τ)", RED, 12, italic=False))
    o.append(ctext(X(0) - 6, Y(1), "1", "currentColor", 12, italic=False, anchor="end"))
    o.append(ctext(330, 260, "τ = RC (for RL: τ = L/R). After about 5τ the transient is over.", "currentColor", 12, italic=False))
    write("ec5-rc", svg(640, 275, "\n".join(o)))


def fig_lc():
    o = []
    hdr = ["element", "at t = 0+ (just after switching)", "at t = ∞ (DC steady state)"]
    xs = [70, 270, 490]
    for x, h in zip(xs, hdr):
        o.append(ctext(x, 24, h, "currentColor", 12, italic=False, weight="bold"))
    o.append(line(20, 38, 620, 38, 'stroke="currentColor" stroke-width="1"'))
    rows = [("C (uncharged)", "short circuit", "open circuit"), ("C (charged to V0)", "voltage source V0", "open circuit"),
            ("L (no current)", "open circuit", "short circuit"), ("L (carrying I0)", "current source I0", "short circuit")]
    for i, (a, b, c) in enumerate(rows):
        y = 64 + i * 30
        o.append(ctext(xs[0], y, a, "currentColor", 12, italic=False))
        o.append(ctext(xs[1], y, b, BLUE, 12, italic=False))
        o.append(ctext(xs[2], y, c, GREEN, 12, italic=False))
    o.append(line(20, 182, 620, 182, 'stroke="currentColor" stroke-width="1"'))
    o.append(ctext(320, 204, "why: capacitor voltage and inductor current cannot jump", "currentColor", 12, italic=False))
    write("ec5-lc", svg(640, 220, "\n".join(o)))


FIGS = {"ec5-rc": fig_rc, "ec5-lc": fig_lc}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
