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


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, cline, curve,  # noqa: E402,F811
                    dot, ground, lines, note, path, poly, polygon, rbox, tbox)
from figkit import circle as fcircle  # noqa: E402
from figkit import vec as fvec  # noqa: E402

save = write

# KCL at a bus builds one row of Y-bus
g = []
B1, B2, B3 = (110, 80), (430, 80), (270, 200)
for (a, b), lab, pos in [((B1, B2), "1-2: j0.1 → y = −j10", (270, 66)),
                         ((B1, B3), "1-3: j0.2 → −j5", (150, 160)),
                         ((B2, B3), "2-3: j0.25 → −j4", (395, 160))]:
    g.append(cline(a[0], a[1], b[0], b[1], CC, 2))
    g.append(note(pos[0], pos[1], lab, 12, color=BLUE))
for (x, y), n in [(B1, "1"), (B2, "2"), (B3, "3")]:
    g.append(dot(x, y, 6))
    g.append(note(x, y - 12, "bus " + n, 12, weight="bold") if y < 150 else note(x - 14, y + 20, "bus " + n, 12, weight="bold", anchor="end"))
g.append(fvec(40, 80, 104, 80, RED, 2))
g.append(note(52, 70, "I₁", 13, color=RED, weight="bold"))
g.append(fvec(500, 80, 436, 80, RED, 2))
g.append(note(490, 70, "I₂", 13, color=RED, weight="bold"))
g.append(fvec(270, 260, 270, 206, RED, 2))
g.append(note(285, 250, "I₃", 13, color=RED, weight="bold", anchor="start"))
g.append(cline(110, 86, 110, 115, GRAY, 1.6, "4 3"))
g.append(ground(110, 118, GRAY))
g.append(note(60, 138, "half charging", 11, color=GRAY))
g.append(note(60, 152, "j0.02 to ground", 11, color=GRAY))
g.append(lines(270, 290, ["KCL at bus 1: I₁ = y₁₂(V₁ − V₂) + y₁₃(V₁ − V₃) + y_sh V₁",
                          "= (y₁₂ + y₁₃ + y_sh) V₁ − y₁₂ V₂ − y₁₃ V₃   →   row 1 of Y-bus"], 12, color=GREEN))
save("c-ps9-kcl", svg(540, 320, *g))

# Sparsity pattern of a 10-bus Y-bus
g = []
N = 10
br = [(i, (i + 1) % N) for i in range(N)] + [(0, 5), (2, 7)]
nz = {(i, i) for i in range(N)} | {(a, b) for a, b in br} | {(b, a) for a, b in br}
x0, y0, c = 40, 40, 22
for i in range(N):
    g.append(note(x0 + c * i + c / 2, y0 - 8, str(i + 1), 10, color=GRAY))
    g.append(note(x0 - 10, y0 + c * i + c / 2 + 4, str(i + 1), 10, color=GRAY))
    for k in range(N):
        on = (i, k) in nz
        col = BLUE if i == k else GREEN
        g.append(rbox(x0 + c * k, y0 + c * i, x0 + c * (k + 1), y0 + c * (i + 1),
                      col if on else GRAY, fill=col if on else None, op=0.55 if on else 0, width=0.6))
g.append(lines(390, 70, ["10 buses, 12 branches"], 13, weight="bold"))
g.append(lines(390, 100, ["blue: 10 diagonal entries", "green: 2 × 12 = 24 off-diagonal", "white: zero"], 12, gap=18))
g.append(lines(390, 170, ["non-zero = N + 2b", "= 10 + 24 = 34 of 100"], 12, color=GREEN, gap=18))
g.append(lines(390, 220, ["a real 1000-bus grid:", "about 0.4 % non-zero"], 12, color=PURPLE, gap=18))
save("c-ps9-sparse", svg(540, 275, *g))

# Why a slack bus: losses are unknown until solved
g = []
X, Y, P = axes(80, 60, 330, 190, 0, 3, 0, 520, "", "MW")
g += P
w = 0.7
def bar(xc, lo, hi, col, lab):
    g.append(rbox(X(xc - w / 2), Y(hi), X(xc + w / 2), Y(lo), col, fill=col, op=0.35))
    g.append(note(X(xc), (Y(hi) + Y(lo)) / 2 + 4, lab, 11, color=col, weight="bold"))
bar(0.9, 0, 300, BLUE, "PV gens 300")
bar(0.9, 300, 492, ORANGE, "slack 192")
bar(2.1, 0, 480, GREEN, "loads 480")
bar(2.1, 480, 492, RED, "")
g.append(note(X(2.1) + 70, Y(486) + 4, "losses 12", 11, color=RED, weight="bold"))
g.append(note(X(0.9), Y(0) + 20, "supply", 12))
g.append(note(X(2.1), Y(0) + 20, "demand", 12))
g.append(note(270, 24, "the losses are known only after the solution, so one bus must be left free to cover them", 12))
save("c-ps9-slack", svg(560, 295, *g))

# Convergence: correct digits per iteration, GS against NR (2-bus example)
g = []
X, Y, P = axes(70, 50, 380, 200, 0, 8.5, 0, 15, "iteration", "correct digits")
g += P
gs = [1.68, 2.51, 3.33, 4.14, 4.96, 5.77, 6.59, 7.40]
nr = [1.82, 3.60, 7.14, 14.19]
for k in range(1, 9):
    g.append(note(X(k), Y(0) + 16, str(k), 11, color=GRAY))
for v in (5, 10, 15):
    g.append(note(X(0) - 8, Y(v) + 4, str(v), 11, color=GRAY, anchor="end"))
    g.append(cline(X(0), Y(v), X(8.5), Y(v), GRAY, 0.5, "2 4"))
g.append(poly([(X(0), Y(0))] + [(X(i + 1), Y(v)) for i, v in enumerate(gs)], BLUE, 2.2))
g.append(poly([(X(0), Y(0))] + [(X(i + 1), Y(v)) for i, v in enumerate(nr)], RED, 2.2))
for i, v in enumerate(gs):
    g.append(dot(X(i + 1), Y(v), 3.5, BLUE))
for i, v in enumerate(nr):
    g.append(dot(X(i + 1), Y(v), 3.5, RED))
g.append(note(X(4) + 10, Y(14.2) + 4, "Newton–Raphson: digits double each step", 12, color=RED, anchor="start", weight="bold"))
g.append(note(X(8.4), Y(2.4), "Gauss–Seidel: about one digit more each step", 12, color=BLUE, anchor="end", weight="bold"))
save("c-ps9-converge", svg(540, 300, *g))

# Jacobian blocks and the decoupled version
g = []
def block(x, y, faded):
    s = 60
    for (i, k), lab in {(0, 0): "J₁", (0, 1): "J₂", (1, 0): "J₃", (1, 1): "J₄"}.items():
        weak = faded and lab in ("J₂", "J₃")
        col = GRAY if weak else (BLUE if lab in ("J₁",) else GREEN if lab == "J₄" else ORANGE)
        g.append(rbox(x + s * k, y + s * i, x + s * (k + 1), y + s * (i + 1), col, fill=col, op=0.08 if weak else 0.3))
        g.append(note(x + s * k + s / 2, y + s * i + s / 2 + 5, "≈ 0" if weak else lab, 14, color=col, weight="bold"))
block(60, 60, False)
g.append(lines(120, 205, ["full Newton–Raphson Jacobian", "rebuilt every iteration"], 12, gap=16))
g.append(fvec(205, 120, 320, 120, CC, 2))
g.append(lines(262, 76, ["X much bigger", "than R, small", "angles"], 11, color=PURPLE, gap=13))
block(340, 60, True)
g.append(lines(400, 205, ["fast decoupled: two small,", "nearly constant matrices"], 12, gap=16))
g.append(lines(270, 250, ["our 2-bus example at flat start: J = [4  0 ; 0  4]", "J₂ and J₃ are exactly zero there"], 12, color=GREEN, gap=16))
save("c-ps9-jacobian", svg(540, 280, *g))

# DC load flow on the 3-bus network
g = []
for (a, b), lab, pos, col in [((B1, B2), "1.109", (270, 66), BLUE),
                              ((B1, B3), "0.691", (165, 155), BLUE),
                              ((B2, B3), "0.109", (370, 155), BLUE)]:
    g.append(cline(a[0], a[1], b[0], b[1], CC, 2))
    g.append(note(pos[0], pos[1], lab + " pu", 12, color=col, weight="bold"))
g.append(fvec(230, 80, 290, 80, BLUE, 2))
g.append(fvec(180, 132, 200, 145, BLUE, 2))
g.append(fvec(360, 132, 340, 145, BLUE, 2))
for (x, y), lab in [(B1, "bus 1 (slack), δ = 0"), (B2, "bus 2, δ = −6.35°"), (B3, "bus 3, δ = −7.92°")]:
    g.append(dot(x, y, 6))
    g.append(note(x, y - 14, lab, 12, weight="bold") if y < 150 else note(x - 14, y + 20, lab, 12, weight="bold", anchor="end"))
g.append(fvec(40, 80, 104, 80, GREEN, 2))
g.append(note(50, 100, "gen 1.8", 12, color=GREEN, anchor="start"))
g.append(fvec(436, 80, 500, 80, RED, 2))
g.append(note(500, 100, "load 1.0", 12, color=RED, anchor="end"))
g.append(fvec(270, 206, 270, 255, RED, 2))
g.append(note(282, 250, "load 0.8", 12, color=RED, anchor="start"))
g.append(note(270, 290, "power runs from the larger angle to the smaller: P = (δ_i − δ_k) / X", 12, color=GREEN))
save("c-ps9-dcflow", svg(540, 305, *g))
