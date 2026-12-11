"""Concept figures for Measurements Ch 3 (power and energy).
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


def fig_conn():
    o = []
    o.append(ctext(40, 80, "supply", "currentColor", 12, italic=False, anchor="start"))
    o.append(line(90, 100, 180, 100))
    o.append(line(180, 100, 280, 100, f'stroke="{RED}" stroke-width="5"'))
    o.append(ctext(230, 82, "current coil (CC)", RED, 12, italic=False))
    o.append(ctext(230, 120, "in SERIES: few thick turns", RED, 11, italic=False))
    o.append(line(280, 100, 520, 100))
    dot(o, 330, 100)
    o.append(line(330, 100, 330, 150)); res(o, 330, 150, 330, 210, "", dy=0)
    o.append(ctext(345, 180, "pressure coil (PC) + series R", BLUE, 12, italic=False, anchor="start"))
    o.append(ctext(345, 198, "across the load: high resistance", BLUE, 11, italic=False, anchor="start"))
    o.append(line(330, 210, 330, 260)); dot(o, 330, 260)
    o.append(f'<rect x="520" y="90" width="70" height="180" rx="6" stroke="currentColor" fill="{GREEN}" fill-opacity="0.08" stroke-width="1.6"/>')
    o.append(ctext(555, 180, "load", "currentColor", 13, italic=False))
    o.append(line(90, 260, 520, 260))
    o.append(ctext(320, 300, "reading = average of (current in CC) × (voltage across PC) = V I cos φ", "currentColor", 12, italic=False))
    write("me3-wattmeter", svg(640, 315, "\n".join(o)))


def fig_twowatt():
    o = []
    X = lambda d: 120 + d * 5.0
    Y = lambda y: 160 - y * 110
    o.append(vec(X(0), Y(0), X(95), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(-0.6), X(0), Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(95) + 6, Y(0), "φ (deg)", "currentColor", 12, anchor="start"))
    o.append(ctext(X(0) + 8, Y(1.15), "reading / (VL IL)", "currentColor", 12, anchor="start"))
    ds = range(0, 91)
    w1 = [(d, math.cos(math.radians(30 - d))) for d in ds]
    w2 = [(d, math.cos(math.radians(30 + d))) for d in ds]
    o.append('<polyline points="' + " ".join(f"{X(d):.1f},{Y(v):.1f}" for d, v in w1) + f'" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    o.append('<polyline points="' + " ".join(f"{X(d):.1f},{Y(v):.1f}" for d, v in w2) + f'" stroke="{RED}" fill="none" stroke-width="2.4"/>')
    for d, lab in [(0, "0 (upf)"), (60, "60 (pf 0.5)"), (90, "90 (pf 0)")]:
        o.append(line(X(d), Y(0) - 3, X(d), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"')); o.append(ctext(X(d), Y(0) + 14, lab, "currentColor", 11, italic=False))
    o.append(circle(X(0), Y(0.866), 4, f'fill="{GREEN}" stroke="none"'))
    o.append(ctext(X(0) - 8, Y(0.866), "upf: W1 = W2", GREEN, 11, italic=False, anchor="end"))
    o.append(circle(X(60), Y(0), 4, f'fill="{GREEN}" stroke="none"'))
    o.append(ctext(X(60) + 8, Y(0) - 14, "W2 = 0", GREEN, 11, italic=False, anchor="start"))
    o.append(ctext(X(75), Y(-0.45), "W2 reads negative", RED, 11, italic=False))
    o.append(ctext(X(46), Y(1.02), "W1 = VL IL cos(30° − φ)", BLUE, 12, italic=False, anchor="start"))
    o.append(ctext(X(4), Y(0.15), "W2 = VL IL cos(30° + φ)", RED, 12, italic=False, anchor="start"))
    write("me3-twowatt", svg(680, 260, "\n".join(o)))


FIGS = {"me3-wattmeter": fig_conn, "me3-twowatt": fig_twowatt}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
