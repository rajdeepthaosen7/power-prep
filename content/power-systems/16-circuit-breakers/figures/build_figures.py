"""Concept figures for Power Systems (circuit breakers).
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




def fig_restrike():
    ts = [i * 0.004 for i in range(301)]
    arc = [(t, 0.12 * math.sin(2 * math.pi * t)) for t in ts if t < 0.5]
    rest = [(t, math.cos(2 * math.pi * t) * -1 * (1 - math.exp(-(t - 0.5) / 0.01) * math.cos(60 * (t - 0.5)))) for t in ts if t >= 0.5]
    supply = [(t, -math.cos(2 * math.pi * t)) for t in ts]
    a = plot([arc, rest], dashed=[supply], xmax=1.22, ymin=-1.3, ymax=2.2, w=640, h=290, xlabel="t", ylabel="v", left=50,
             xticks=[(0.5, "current zero")],
             notes=[(0.56, 2.0, "restriking voltage: oscillates about the recovery voltage", "start"),
                    (0.56, 1.7, "its steepest rise is the RRRV (kV/µs)", "start")])
    write("c-ps16-restrike", svg(690, 300, a))


def fig_making():
    ts = [i * 0.0005 for i in range(201)]
    a = plot([[(t, math.exp(-t / 0.045) - math.cos(2 * math.pi * 50 * t)) for t in ts]],
             dashed=[[(t, 1.0) for t in ts], [(t, -math.cos(2 * math.pi * 50 * t)) for t in ts]],
             xmax=0.102, ymin=-1.3, ymax=2.1, w=620, h=280, xlabel="t", ylabel="i", left=55, yticks=[(1.0, "√2 I"), (1.8, "1.8√2 I")],
             guides=[((0, 1.8), (0.02, 1.8))],
             notes=[(0.03, 1.95, "first peak ≈ 1.8 × √2 = 2.55 × rms breaking current", "start"),
                    (0.04, -1.15, "so making capacity = 2.55 × breaking capacity", "start")])
    write("c-ps16-making", svg(670, 290, a))


FIGS = {"c-ps16-restrike": fig_restrike, "c-ps16-making": fig_making}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
