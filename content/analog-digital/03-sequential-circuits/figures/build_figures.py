"""Concept figures for sequential circuits.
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


def ad3():
    o = []
    x0, u, h = 110, 60, 26
    # events: clock falls at k + 0.5; Q0 toggles there; Q1 toggles when Q0 falls; Q2 when Q1 falls
    q = [0, 0, 0]
    edges = [[], [], []]
    for k in range(8):
        t = k + 0.5
        i = 0
        while i < 3:
            q[i] ^= 1
            edges[i].append((t, q[i]))
            if q[i] == 1:
                break
            i += 1

    def draw(y, ev, col, lab, end=8.2):
        pts, v, t0 = [], 0, 0.0
        for t, nv in ev:
            yy = y + (0 if v else h)
            pts += [(x0 + t0 * u, yy), (x0 + t * u, yy)]
            v, t0 = nv, t
        yy = y + (0 if v else h)
        pts += [(x0 + t0 * u, yy), (x0 + end * u, yy)]
        o.append('<polyline points="%s" stroke="%s" fill="none" stroke-width="2"/>' % (" ".join("%.0f,%.0f" % p for p in pts), col))
        o.append(ctext(x0 - 12, y + h / 2 + 4, lab, col, 13, anchor="end"))

    clk = []
    for k in range(9):
        clk += [(k, 1), (k + 0.5, 0)]
    draw(40, [e for e in clk if e[0] <= 8.2][0:], "currentColor", "clock")
    draw(100, edges[0], BLUE, "Q0")
    draw(160, edges[1], GREEN, "Q1")
    draw(220, edges[2], RED, "Q2")
    for k in range(8):
        o.append(ctext(x0 + (k + 1) * u, 282, str((k + 1) % 8), "currentColor", 13, italic=False))
    o.append(ctext(x0 + 0.25 * u, 282, "0", "currentColor", 13, italic=False))
    o.append(ctext(x0 - 12, 282, "count", "currentColor", 12, anchor="end", italic=False))
    o.append(ctext(360, 312, "3-bit ripple counter: each flip-flop toggles when the one before it falls, so each halves the frequency", "currentColor", 12, italic=False))
    write("ad3-ripple", svg(720, 325, "\n".join(o)))


FIGS = {"ad3-ripple": ad3}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
