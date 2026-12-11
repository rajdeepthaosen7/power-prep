"""Concept figures for Power Systems (load flow).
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




def fig_bus_types():
    o = []
    pts = {"1": (90, 70), "2": (430, 70), "3": (260, 210)}
    for a, b in [("1", "2"), ("1", "3"), ("2", "3")]:
        o.append(line(*pts[a], *pts[b]))
    for k, (x, y) in pts.items():
        o.append(line(x - 30, y, x + 30, y, 'stroke="currentColor" stroke-width="5"'))
    o.append(circle(40, 70, 18)); o.append(line(58, 70, 60, 70)); o.append(ctext(40, 70, "G", "currentColor", 12, italic=False))
    o.append(circle(480, 70, 18)); o.append(ctext(480, 70, "G", "currentColor", 12, italic=False))
    o.append(vec(260, 210, 260, 245, "currentColor", 2))
    o.append(ctext(90, 30, "slack: |V| and δ = 0 given", RED, 12, italic=False))
    o.append(ctext(90, 106, "finds P and Q (covers the losses)", RED, 11, italic=False))
    o.append(ctext(430, 30, "PV (generator): P and |V| given", BLUE, 12, italic=False))
    o.append(ctext(430, 106, "finds Q and δ", BLUE, 11, italic=False))
    o.append(ctext(330, 232, "PQ (load): P and Q given; finds |V| and δ", GREEN, 12, anchor="start", italic=False))
    write("c-ps9-bus-types", svg(560, 265, "\n".join(o)))


def fig_nr():
    xs = [i / 100 * 3 for i in range(101)]
    f = [(x, 0.35 * x * x - 0.6) for x in xs]
    x0 = 2.6; f0 = 0.35 * x0 * x0 - 0.6; d0 = 0.7 * x0; x1 = x0 - f0 / d0
    tan = [(x, f0 + d0 * (x - x0)) for x in [x1 - 0.05, x0 + 0.2]]
    a = plot([f, tan], xmax=3.1, ymin=-0.8, ymax=2.6, w=600, h=280, xlabel="x", left=50,
             guides=[((x0, 0), (x0, f0))], xticks=[(x0, "x0"), (x1, "x1"), (1.31, "root")],
             notes=[(0.2, 2.3, "Newton–Raphson: follow the tangent to the axis, repeat", "start"),
                    (0.2, 2.0, "each step roughly doubles the correct digits (quadratic)", "start")])
    write("c-ps9-nr", svg(650, 290, a))


FIGS = {"c-ps9-bus-types": fig_bus_types, "c-ps9-nr": fig_nr}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
