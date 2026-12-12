"""Concept figures for Power Systems (symmetrical faults).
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




def fig_envelope():
    ts = [i * 0.004 for i in range(1001)]
    def env(t): return 1.0 + 1.6 * math.exp(-t / 0.6) + 2.4 * math.exp(-t / 0.05)
    wave = [(t, env(t) * math.sin(2 * math.pi * 12 * t)) for t in ts]
    a = plot([wave], dashed=[[(t, env(t)) for t in ts]], xmax=4.1, ymin=-5.4, ymax=5.6, w=660, h=300, xlabel="t", ylabel="i", left=50,
             notes=[(0.2, 5.25, "subtransient: first cycles, X″d (largest current)", "start"),
                    (1.2, 2.7, "transient: X′d", "start"), (2.8, 1.5, "steady state: Xd", "start")])
    write("c-ps13-envelope", svg(710, 310, a))


def fig_offset():
    ts = [i * 0.0005 for i in range(201)]
    sym = [(t, math.sin(2 * math.pi * 50 * t - math.pi / 2)) for t in ts]
    asym = [(t, math.sin(2 * math.pi * 50 * t - math.pi / 2) + math.exp(-t / 0.04)) for t in ts]
    a = plot([asym], dashed=[sym, [(t, math.exp(-t / 0.04)) for t in ts]], xmax=0.102, ymin=-1.3, ymax=2.2, w=620, h=280, xlabel="t", ylabel="i", left=50,
             notes=[(0.004, 2.05, "fault at a voltage zero: current starts with a DC offset", "start"),
                    (0.045, 1.55, "peak can reach almost twice the symmetrical peak", "start"),
                    (0.06, -1.15, "dashed: symmetrical part and the decaying DC part", "start")])
    write("c-ps13-offset", svg(670, 290, a))


FIGS = {"c-ps13-envelope": fig_envelope, "c-ps13-offset": fig_offset}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
