"""Concept figures for Power Systems (load frequency control).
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




def fig_droop():
    a = plot([[(p, 50 - 2 * p) for p in (0, 1.0)]], xmax=1.1, xmin=0, ymin=47.5, ymax=50.6, w=600, h=280, xlabel="output (pu)", ylabel="f (Hz)", left=60,
             xticks=[(1.0, "full load")], yticks=[(50, "50"), (48, "48")], guides=[((1.0, 47.5), (1.0, 48))],
             notes=[(0.4, 49.85, "4 % droop: frequency falls 2 Hz from no load to full load", "start"),
                    (0.45, 49.55, "R = Δf / ΔP; a smaller R means a stiffer unit that takes more load", "start")])
    write("c-ps11-droop", svg(650, 290, a))


def fig_response():
    ts = [i * 0.2 for i in range(101)]
    prim = [(t, -0.6 * (1 - math.exp(-t / 1.2)) - 0.5 * math.exp(-t / 1.2) * math.sin(t * 1.4)) for t in ts]
    sec = [(t, p if t < 6 else p * math.exp(-(t - 6) / 3)) for t, p in prim]
    a = plot([sec], dashed=[prim], xmax=20.5, ymin=-1.1, ymax=0.4, w=640, h=280, xlabel="t", ylabel="Δf", left=50,
             notes=[(7.5, -0.78, "primary only (dashed): settles with a steady error", "start"),
                    (9.5, 0.22, "with secondary (integral) control: back to zero", "start")])
    write("c-ps11-response", svg(690, 290, a))


FIGS = {"c-ps11-droop": fig_droop, "c-ps11-response": fig_response}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
