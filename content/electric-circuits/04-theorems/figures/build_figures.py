"""Concept figures for Electric Circuits Ch 4 (network theorems).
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


def resistor(o, x1, y, x2, lab, below=False):
    """Horizontal zig-zag resistor from x1 to x2 at height y."""
    o.append(coil_zig(x1, y, x2, y, n=4, amp=7))
    o.append(ctext((x1 + x2) / 2, y + (20 if below else -18), lab, "currentColor", 13))


def vsrc(o, x, y1, y2, lab):
    cy = (y1 + y2) / 2
    o.append(line(x, y1, x, cy - 18)); o.append(line(x, cy + 18, x, y2))
    o.append(circle(x, cy, 18))
    o.append(ctext(x, cy - 7, "+", "currentColor", 13, italic=False)); o.append(ctext(x, cy + 8, "−", "currentColor", 13, italic=False))
    o.append(ctext(x - 26, cy, lab, "currentColor", 13, anchor="end"))


def fig_thevenin():
    o = []
    o.append(f'<rect x="30" y="40" width="200" height="150" rx="10" stroke="currentColor" fill="{BLUE}" fill-opacity="0.08" stroke-width="1.6"/>')
    o.append(ctext(130, 100, "any linear circuit", "currentColor", 13, italic=False))
    o.append(ctext(130, 120, "(sources + resistors)", "currentColor", 11, italic=False))
    for y, lab in [(70, "a"), (160, "b")]:
        o.append(line(230, y, 280, y)); o.append(circle(284, y, 4)); o.append(ctext(296, y, lab, "currentColor", 13, anchor="start"))
    o.append(ctext(340, 115, "=", "currentColor", 28, italic=False))
    vsrc(o, 420, 70, 160, "Vth")
    o.append(line(420, 70, 450, 70)); resistor(o, 450, 70, 530, "Rth"); o.append(line(530, 70, 570, 70))
    o.append(line(420, 160, 570, 160))
    for y, lab in [(70, "a"), (160, "b")]:
        o.append(circle(574, y, 4)); o.append(ctext(586, y, lab, "currentColor", 13, anchor="start"))
    o.append(ctext(300, 225, "Vth = open-circuit voltage across a–b", BLUE, 12, italic=False))
    o.append(ctext(300, 245, "Rth = resistance seen from a–b with independent sources killed", BLUE, 12, italic=False))
    o.append(ctext(300, 265, "(voltage source → short, current source → open); also Rth = Voc / Isc", "currentColor", 11, italic=False))
    write("ec4-thevenin", svg(620, 280, "\n".join(o)))


def fig_maxpower():
    o = []
    X = lambda r: 70 + r * 110
    Y = lambda p: 230 - p * 170
    o.append(vec(X(0), Y(0), X(4.4), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(0), X(0), Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(4.4) + 6, Y(0), "RL / Rth", "currentColor", 12, anchor="start")); o.append(ctext(X(0) + 8, Y(1.15), "power in RL (as a fraction of Pmax)", "currentColor", 12, anchor="start"))
    rs = [i * 0.02 for i in range(1, 211)]
    pts = " ".join(f"{X(r):.1f},{Y(4 * r / (1 + r) ** 2):.1f}" for r in rs)
    o.append(f'<polyline points="{pts}" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    eff = " ".join(f"{X(r):.1f},{Y(r / (1 + r)):.1f}" for r in rs)
    o.append(f'<polyline points="{eff}" stroke="{GREEN}" fill="none" stroke-width="1.8" stroke-dasharray="6 4"/>')
    o.append(line(X(1), Y(0), X(1), Y(1), DASH)); o.append(circle(X(1), Y(1), 4, f'fill="{BLUE}" stroke="none"'))
    o.append(ctext(X(1) + 8, Y(1) - 12, "peak when RL = Rth: Pmax = Vth² / (4 Rth)", BLUE, 12, italic=False, anchor="start"))
    o.append(circle(X(1), Y(0.5), 4, f'fill="{GREEN}" stroke="none"'))
    o.append(ctext(X(1) + 10, Y(0.5) + 14, "efficiency only 50 % there", GREEN, 12, italic=False, anchor="start"))
    o.append(ctext(X(3.6), Y(0.8) - 12, "efficiency", GREEN, 11, italic=False))
    for v in (1, 2, 3, 4):
        o.append(line(X(v), Y(0) - 3, X(v), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"')); o.append(ctext(X(v), Y(0) + 14, str(v), "currentColor", 11, italic=False))
    write("ec4-maxpower", svg(620, 260, "\n".join(o)))


FIGS = {"ec4-thevenin": fig_thevenin, "ec4-maxpower": fig_maxpower}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
