"""Concept figures for Power Systems (stability).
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




def fig_swing():
    ts = [i * 0.03 for i in range(101)]
    stable = [(t, 30 + 40 * math.exp(-t / 2.5) * math.sin(4 * t)) for t in ts]
    unstable = [(t, 30 + 40 * math.sin(4 * min(t, 0.39)) + (0 if t < 0.39 else 400 * (t - 0.39) ** 2)) for t in ts]
    a = plot([stable, unstable], xmax=3.1, ymin=0, ymax=230, w=620, h=280, xlabel="t (s)", ylabel="δ", left=55,
             yticks=[(30, "δ0"), (180, "180°")],
             notes=[(1.2, 75, "stable: δ swings and settles", "start"), (1.0, 165, "unstable: δ keeps growing (loses step)", "start")])
    write("c-ps12-swing", svg(670, 290, a))


def fig_eac():
    o = []
    ox, oy, sx, sy = 60, 300, 2.4, 200
    def X(d): return ox + d * sx
    def Y(p): return oy - p * sy
    o.append(vec(ox, oy, X(190), oy, "currentColor", 1.2, head=7)); o.append(vec(ox, oy, ox, Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(190) + 8, oy, "δ", "currentColor", 13, anchor="start")); o.append(ctext(ox - 6, Y(1.12), "P", "currentColor", 13, anchor="end"))
    pts = " ".join(f"{X(d):.1f},{Y(math.sin(math.radians(d))):.1f}" for d in range(0, 181, 3))
    o.append(f'<polyline points="{pts}" stroke="currentColor" fill="none" stroke-width="2"/>')
    p0, p1 = 0.4, 0.7
    d0 = math.degrees(math.asin(p0)); d1 = math.degrees(math.asin(p1)); dm = 180 - d1
    # A1 area between p1 line and curve from d0 to d1
    a1 = [(X(d0), Y(p1))] + [(X(d), Y(math.sin(math.radians(d)))) for d in [d0 + (d1 - d0) * k / 20 for k in range(21)]]
    o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in a1) + f'" fill="{RED}" fill-opacity="0.3" stroke="none"/>')
    dmax = 98.0
    a2 = [(X(d), Y(math.sin(math.radians(d)))) for d in [d1 + (dmax - d1) * k / 20 for k in range(21)]] + [(X(dmax), Y(p1))]
    o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in a2) + f'" fill="{GREEN}" fill-opacity="0.3" stroke="none"/>')
    o.append(line(ox, Y(p0), X(180), Y(p0), DASH)); o.append(line(ox, Y(p1), X(180), Y(p1), f'stroke="{BLUE}" stroke-width="1.8"'))
    o.append(ctext(X(182), Y(p0), "old Pm", "currentColor", 12, anchor="start", italic=False)); o.append(ctext(X(182), Y(p1), "new Pm", BLUE, 12, anchor="start", italic=False))
    o.append(ctext((X(d0) + X(d1)) / 2 - 4, Y(p1) + 14, "A1", RED, 14, weight="600")); o.append(ctext(X(80), Y(p1) - 18, "A2", GREEN, 14, weight="600"))
    for d, lab in [(d0, "δ0"), (d1, "δ1"), (dmax, "δmax"), (dm, "δ critical")]:
        o.append(line(X(d), oy, X(d), oy + 6)); o.append(ctext(X(d), oy + 18, lab, "currentColor", 11))
    o.append(ctext(430, 30, "A1: rotor speeds up (Pm > Pe)", RED, 12, italic=False))
    o.append(ctext(430, 50, "A2: rotor slows down (Pe > Pm)", GREEN, 12, italic=False))
    o.append(ctext(430, 70, "stable if A2 can grow as large as A1 before δ critical", "currentColor", 12, italic=False))
    write("c-ps12-eac", svg(640, 340, "\n".join(o)))


FIGS = {"c-ps12-swing": fig_swing, "c-ps12-eac": fig_eac}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
