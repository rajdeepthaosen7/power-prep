"""Concept figures for Power Systems (economic dispatch).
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




def fig_ic():
    ps = [i * 2 for i in range(101)]
    a = plot([[(p, 2.0 + 0.01 * p) for p in ps], [(p, 1.6 + 0.02 * p) for p in ps]], xmax=205, ymin=1.4, ymax=4.0, w=640, h=300,
             xlabel="P (MW)", ylabel="Rs/MWh", left=60, guides=[((0, 3.2), (200, 3.2)), ((80, 1.4), (80, 3.2)), ((120, 1.4), (120, 3.2))],
             xticks=[(80, "P2 = 80"), (120, "P1 = 120")], yticks=[(3.2, "λ = 3.2")],
             notes=[(150, 3.45, "unit 1: 2.0 + 0.01P (flatter)", "start"), (8, 3.75, "unit 2: 1.6 + 0.02P (steeper)", "start"),
                    (70, 1.55, "one horizontal λ line: each unit runs where it cuts its IC line", "start")])
    write("c-ps10-ic", svg(700, 310, a))


FIGS = {"c-ps10-ic": fig_ic}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, cline, curve,  # noqa: E402,F811
                    dot, lines, note, path, poly, polygon, rbox, tbox)
from figkit import circle as fcircle  # noqa: E402
from figkit import vec as fvec  # noqa: E402

save = write

# Cost curve and its slope (incremental cost)
g = []
X, Y, P = axes(80, 50, 380, 200, 0, 200, 0, 700, "output P (MW)", "fuel cost C (per hour)")
g += P
C = lambda p: 100 + 2 * p + 0.005 * p * p  # noqa: E731
g.append(poly(curve(C, 0, 200, X, Y), BLUE, 2.4))
for p0, col in [(50, GREEN), (150, RED)]:
    s = 2 + 0.01 * p0
    g.append(cline(X(p0 - 35), Y(C(p0) - 35 * s), X(p0 + 35), Y(C(p0) + 35 * s), col, 2))
    g.append(dot(X(p0), Y(C(p0)), 4, col))
    g.append(cline(X(p0), Y(C(p0)), X(p0), Y(0), GRAY, 0.8, "3 3"))
g.append(note(X(50) + 6, Y(C(50)) - 22, "slope 2.5 at 50 MW", 12, color=GREEN, anchor="end", weight="bold"))
g.append(note(X(150) - 10, Y(C(150)) - 10, "slope 3.5 at 150 MW", 12, color=RED, anchor="end", weight="bold"))
g.append(note(X(0) + 8, Y(100) + 16, "no-load cost", 11, color=GRAY, anchor="start"))
g.append(note(270, 296, "incremental cost = slope = cost of the next MW; it rises as the unit is pushed", 12, color=PURPLE))
save("c-ps10-cost", svg(540, 310, *g))

# Total cost against the split: minimum at equal IC
g = []
X, Y, P = axes(80, 55, 380, 190, 60, 180, 500, 560, "P₁ (MW), with P₂ = 200 − P₁", "total cost per hour")
g += P
T = lambda p: 2 * p + 0.005 * p * p + 1.6 * (200 - p) + 0.01 * (200 - p) ** 2  # noqa: E731
g.append(poly(curve(T, 60, 180, X, Y), BLUE, 2.4))
for p, lab, col in [(100, "100 / 100: 510", ORANGE), (120, "120 / 80: 504", GREEN), (140, "140 / 60: 510", ORANGE)]:
    g.append(dot(X(p), Y(T(p)), 4.5, col))
    g.append(note(X(p), Y(T(p)) + (20 if p == 120 else -12), lab, 12, color=col, weight="bold"))
for p in (60, 100, 120, 140, 180):
    g.append(note(X(p), Y(500) + 16, str(p), 11, color=GRAY))
g.append(lines(270, 290, ["at 100 / 100 the ICs are 3.0 and 3.6: move load to unit 1",
                          "at 120 / 80 both ICs are 3.2: no move helps, the cost is least"], 12, color=PURPLE))
save("c-ps10-total", svg(540, 320, *g))

# A load rise: the flatter IC line takes more
g = []
X, Y, P = axes(80, 50, 380, 200, 0, 160, 1.5, 4.5, "P (MW)", "incremental cost λ")
g += P
g.append(poly(curve(lambda p: 2.0 + 0.01 * p, 0, 160, X, Y), BLUE, 2.4))
g.append(poly(curve(lambda p: 1.6 + 0.02 * p, 0, 145, X, Y), RED, 2.4))
g.append(note(X(160), Y(3.78), "unit 1 (flat)", 12, color=BLUE, anchor="end", weight="bold"))
g.append(note(X(100), Y(4.2), "unit 2 (steep)", 12, color=RED, anchor="end", weight="bold"))
for lam, col in [(3.2, GRAY), (3.4, GREEN)]:
    g.append(cline(X(0), Y(lam), X(160), Y(lam), col, 1.4, "5 4"))
    g.append(note(X(0) - 6, Y(lam) + 4, f"λ {lam}", 11, color=col, anchor="end"))
for p, lam in [(80, 3.2), (90, 3.4), (120, 3.2), (140, 3.4)]:
    g.append(dot(X(p), Y(lam), 4))
    g.append(cline(X(p), Y(lam), X(p), Y(1.5), GRAY, 0.8, "3 3"))
    g.append(note(X(p), Y(1.5) + 16, str(p), 11, color=GRAY))
g.append(lines(270, 296, ["slopes: unit 1 0.01, unit 2 0.02. Load 200 → 230 MW: λ rises 3.2 → 3.4",
                          "unit 1 takes +20 MW, unit 2 only +10 MW"], 12, color=GREEN))
save("c-ps10-share", svg(540, 330, *g))

# Penalty factor: a far plant must make more to deliver 1 MW
g = []
g.append(tbox(30, 60, 150, 110, ["plant 1", "next to the load"], BLUE, fill=BLUE))
g.append(tbox(30, 170, 150, 220, ["plant 2", "far away"], RED, fill=RED))
g.append(tbox(390, 110, 510, 160, ["load"], GREEN, fill=GREEN))
g.append(fvec(150, 85, 388, 128, BLUE, 2.2))
g.append(fvec(150, 195, 388, 142, RED, 2.2, dash=True))
g.append(note(270, 70, "1 MW made → about 1 MW delivered", 12, color=BLUE, weight="bold"))
g.append(note(270, 205, "1.15 MW made → 1 MW delivered", 12, color=RED, weight="bold"))
g.append(note(270, 222, "(0.15 MW lost on the way)", 11, color=RED))
g.append(lines(270, 262, ["cost of a delivered MW = IC × L,  L = 1 / (1 − ∂P_L/∂P)",
                          "plant 2 is 'penalised' and runs less than equal IC would give"], 12, color=PURPLE))
save("c-ps10-penalty", svg(540, 290, *g))

# Unit commitment over an example day
g = []
X, Y, P = axes(80, 55, 400, 190, 0, 24, 0, 900, "hour of the day", "MW")
g += P
load = [(0, 330), (4, 300), (6, 360), (9, 560), (12, 600), (15, 560), (18, 720), (20, 740), (22, 520), (24, 340)]
steps = [(0, 6, 400, "A"), (6, 17, 650, "A + B"), (17, 22, 800, "A + B + C"), (22, 24, 650, "A + B")]
for a, b, cap, lab in steps:
    g.append(rbox(X(a), Y(cap), X(b), Y(0), GREEN, fill=GREEN, op=0.10, width=0.8))
    g.append(note((X(a) + X(b)) / 2, Y(cap) - 6, lab, 11, color=GREEN, weight="bold"))
g.append(poly([(X(h), Y(v)) for h, v in load], RED, 2.4))
for h in (0, 6, 12, 18, 24):
    g.append(note(X(h), Y(0) + 16, str(h), 11, color=GRAY))
g.append(note(X(14), Y(540) + 24, "load", 12, color=RED, weight="bold"))
g.append(lines(280, 290, ["green: capacity switched on (an example day; A 400, B 250, C 150 MW)",
                          "the gap above the load is spinning reserve"], 12, color=GRAY))
save("c-ps10-uc", svg(560, 320, *g))
