"""Figures for Power Systems, Chapter 3 (underground cables).
Run: python3 build_figures.py   (writes the .svg files next to this script)
Hand-made SVG with svgkit helpers.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, plot, svg, text  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
W = 'stroke="currentColor" stroke-width="1.4"'


def save(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, dashed=False):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {W}{da}/>'


def circ(cx, cy, r, fill="none", dashed=False, width=1.4):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="currentColor" stroke-width="{width}"{da}/>'


def cap(x1, y1, x2, y2, label, lx, ly, gap=5, plate=14):
    """capacitor between two points: plates at the middle, perpendicular to the line."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    g = [line(x1, y1, mx - ux * gap / 2, my - uy * gap / 2), line(mx + ux * gap / 2, my + uy * gap / 2, x2, y2)]
    for s in (-1, 1):
        cx, cy = mx + s * ux * gap / 2, my + s * uy * gap / 2
        g.append(f'<line x1="{cx - px * plate / 2:.1f}" y1="{cy - py * plate / 2:.1f}" x2="{cx + px * plate / 2:.1f}" '
                 f'y2="{cy + py * plate / 2:.1f}" stroke="currentColor" stroke-width="2.2"/>')
    g.append(text(lx, ly, label, size=12, italic=True))
    return "\n".join(g)


# ---------- layers of a single-core cable ----------
g = []
cx, cy = 140, 140
radii = [(118, "serving"), (104, "armouring"), (90, "bedding"), (76, "metallic sheath"), (66, "insulation"), (26, "core")]
for r, _ in radii:
    g.append(circ(cx, cy, r))
g.append(circ(cx, cy, 26, fill="currentColor").replace('fill="currentColor"', 'fill="currentColor" fill-opacity="0.25"'))
for k in range(12):          # armour wires
    a = 2 * math.pi * k / 12
    g.append(circ(cx + 97 * math.cos(a), cy + 97 * math.sin(a), 6))
labels = [(111, "serving (jute)", -0.95), (97, "armouring (steel wires)", -0.78), (83, "bedding (jute + compound)", -0.55),
          (71, "metallic sheath (lead / aluminium)", -0.33), (46, "insulation (paper / PVC / XLPE)", -0.05),
          (12, "core (Cu / Al)", 0.3)]
for k, (r, s_, a) in enumerate(labels):   # each leader starts in the middle of its own layer
    x0, y0 = cx + r * math.cos(a), cy + r * math.sin(a)
    y1 = 20 + k * 46
    g.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2" fill="currentColor"/>')
    g.append(line(x0, y0, 292, y1))
    g.append(line(292, y1, 300, y1))
    g.append(text(304, y1 + 4, s_, size=12, anchor="start"))
save("c-ps3-layers", svg(520, 290, *g))

# ---------- stress inside a single-core cable: g = V / (x ln(R/r)) ----------
r_, R_ = 1.0, 2.718
xs = [r_ + (R_ - r_) * k / 60 for k in range(61)]
pts = [(x, 1 / x) for x in xs]
g = [plot([pts], xmax=3.0, ymin=0, ymax=1.2, w=300, h=150, xlabel="x", ylabel="g",
          xticks=[(1.0, "r"), (2.718, "R")], yticks=[(1.0, "gmax"), (1 / 2.718, "gmin")])]
save("c-ps3-stress", svg(380, 210, *g))


# ---------- three-core cable: core-to-core Cc and core-to-sheath Cs ----------
def three_core(name, cc, cs):
    g = []
    cx, cy, R = 150, 130, 110
    g.append(circ(cx, cy, R, width=2))
    g.append(text(cx + 82, cy + 108, "sheath (earthed)", size=12, anchor="start"))
    pos = {"R": (cx, cy - 48), "Y": (cx + 46, cy + 30), "B": (cx - 46, cy + 30)}
    for k, (x, y) in pos.items():
        g.append(circ(x, y, 14))
        g.append(text(x, y + 4, k, size=13))
    pairs = [("R", "Y"), ("Y", "B"), ("B", "R")]
    gx, gy = cx, cy + 4                       # centre of the triangle of cores
    for a, b in pairs:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ox, oy = mx - gx, my - gy; o = math.hypot(ox, oy); ox, oy = ox / o, oy / o
        g.append(cap(x1 + ux * 14, y1 + uy * 14, x2 - ux * 14, y2 - uy * 14, cc, mx + ox * 20, my + oy * 20 + 4))
    for k, (x, y) in pos.items():
        dx, dy = x - cx, y - cy; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        g.append(cap(x + ux * 14, y + uy * 14, cx + ux * R, cy + uy * R, cs, x + ux * 38 + uy * 16, y + uy * 38 - ux * 16))
    save(name, svg(330, 260, *g))


three_core("c-ps3-three-core", "Cc", "Cs")
three_core("q-gate2010-q43", "C1", "C2")


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, circle, cline, curve,  # noqa: E402
                    dot, ground, lines, note, path, poly, polygon, rbox, resistor_h, resistor_v, tbox, vec)

# Leakage flows radially; one thin ring of insulation at radius x
g = []
cx, cy = 130, 130
g.append(circle(cx, cy, 100, GRAY, fill=GRAY, op=0.25, width=3))
g.append(circle(cx, cy, 100, ORANGE, fill=ORANGE, op=0.18))
g.append(circle(cx, cy, 64, TEAL, width=2.2))
g.append(circle(cx, cy, 72, TEAL, width=2.2))
g.append(circle(cx, cy, 34, CC, fill=GRAY, op=0.7))
for k in range(8):
    a = k * math.pi / 4 + 0.2
    g.append(vec(cx + 38 * math.cos(a), cy + 38 * math.sin(a), cx + 96 * math.cos(a), cy + 96 * math.sin(a), RED, 1.5, head=7))
g.append(note(cx, cy + 4, "core", 11, weight="bold"))
g.append(lines(250, 40, ["sheath (earthed) at R", "core radius r"], 11, anchor="start"))
g.append(note(250, 92, "thin ring at radius x,", 11, color=TEAL, anchor="start", weight="bold"))
g.append(note(250, 107, "thickness dx", 11, color=TEAL, anchor="start"))
g.append(lines(250, 140, ["path length dx", "path area 2πx·l"], 11, anchor="start"))
g.append(note(250, 182, "dR = ρ dx / (2πx l)", 12, color=TEAL, anchor="start", weight="bold"))
g.append(note(250, 214, "leakage goes outwards", 11, color=RED, anchor="start"))
g.append(note(250, 229, "in every direction", 11, color=RED, anchor="start"))
save("c-ps3-leak-rings", svg(420, 260, *g))

# Two cables end to end: conductors in series, insulation in parallel
g = []
y0, yg = 50, 150
g.append(cline(20, y0, 60, y0))
g.append(resistor_h(60, 130, y0, BLUE))
g.append(cline(130, y0, 210, y0))
g.append(resistor_h(210, 280, y0, BLUE))
g.append(cline(280, y0, 330, y0))
g.append(note(95, y0 - 14, "Rc1", 12, color=BLUE))
g.append(note(245, y0 - 14, "Rc2", 12, color=BLUE))
for x, lab in ((150, "Ri1"), (300, "Ri2")):
    g.append(dot(x, y0, 3))
    g.append(cline(x, y0, x, y0 + 25))
    g.append(resistor_v(x, y0 + 25, y0 + 75, RED))
    g.append(cline(x, y0 + 75, x, yg))
    g.append(note(x + 12, y0 + 54, lab, 12, color=RED, anchor="start"))
g.append(cline(20, yg, 330, yg, GRAY, 3))
g.append(note(175, yg + 20, "sheath (earth)", 11))
g.append(note(175, 14, "current goes along the core: resistances add", 11, color=BLUE))
g.append(note(175, yg + 40, "leakage goes down through each cable side by side: parallel", 11, color=RED))
save("c-ps3-ins-parallel", svg(350, 200, *g))

# A void: air in series with paper takes a higher field and breaks down first
g = []
g.append(rbox(40, 40, 300, 150, ORANGE, fill=ORANGE, op=0.25))
g.append(path("M 140 95 C 140 75 200 75 200 95 C 200 115 140 115 140 95 Z", BLUE, 1.6, fill=BLUE, op=0.15))
g.append(note(170, 128, "air void", 11, color=BLUE, weight="bold"))
g.append(cline(40, 30, 300, 30, CC, 3))
g.append(cline(40, 160, 300, 160, GRAY, 3))
g.append(note(170, 22, "core side", 11))
g.append(note(170, 178, "sheath side", 11))
for x in (70, 100, 240, 270):
    g.append(vec(x, 44, x, 146, GRAY, 1.2, head=6))
for x in (158, 170, 182):
    g.append(vec(x, 80, x, 110, RED, 2.2, head=7))
g.append(note(85, 160 - 30, "paper: εr ≈ 3.5", 10, anchor="middle"))
g.append(lines(320, 60, ["same flux density D", "in paper and void,", "and E = D / ε,"], 11, anchor="start"))
g.append(lines(320, 120, ["so E in the air", "is εr ≈ 3.5 times", "E in the paper"], 11, anchor="start", color=RED))
save("c-ps3-void", svg(470, 195, *g))

# Belted cable: field has a part along the paper layers; screened: purely radial
g = []
cx, cy = 110, 120
g.append(circle(cx, cy, 90, GRAY, width=3))
g.append(circle(cx, cy, 70, ORANGE, dash="4 3"))
for k, lab in enumerate("RYB"):
    a = -math.pi / 2 + k * 2 * math.pi / 3
    x, y = cx + 34 * math.cos(a), cy + 34 * math.sin(a)
    g.append(circle(x, y, 16, CC, fill=GRAY, op=0.6))
    g.append(note(x, y + 4, lab, 11, weight="bold"))
g.append(path(f"M {cx + 14} {cy - 34} Q {cx + 72} {cy - 30} {cx + 40} {cy + 6}", RED, 2.2, dash="5 3"))
g.append(note(cx, 228, "belted: field partly along the", 11))
g.append(note(cx, 243, "paper layers (tangential)", 11, color=RED))
cx2 = 330
g.append(circle(cx2, cy, 90, GRAY, width=3))
for k, lab in enumerate("RYB"):
    a = -math.pi / 2 + k * 2 * math.pi / 3
    x, y = cx2 + 40 * math.cos(a), cy + 40 * math.sin(a)
    g.append(circle(x, y, 26, TEAL, width=2))
    g.append(circle(x, y, 14, CC, fill=GRAY, op=0.6))
    g.append(note(x, y + 4, lab, 11, weight="bold"))
    for j in range(6):
        b = j * math.pi / 3
        g.append(cline(x + 15 * math.cos(b), y + 15 * math.sin(b), x + 25 * math.cos(b), y + 25 * math.sin(b), RED, 1.2))
g.append(note(cx2, 228, "screened (H-type): each core in an", 11))
g.append(note(cx2, 243, "earthed screen, field purely radial", 11, color=TEAL))
save("c-ps3-belted-screened", svg(440, 255, *g))

# Most economical size: overall radius R = r e^(a/r) is smallest at r = a
X, Y, P = axes(55, 25, 290, 170, 0.3, 3, 0, 9, "core radius r (in units of V / gmax)", "sheath radius R")
g = list(P)
g.append(poly(curve(lambda r: r * math.exp(1 / r), 0.38, 3, X, Y), BLUE, 2.4))
g.append(dot(X(1), Y(math.e), 4, RED))
g.append(cline(X(1), Y(math.e), X(1), Y(0), GRAY, 1, "4 3"))
g.append(note(X(1), Y(0) + 15, "r = V / gmax", 11))
g.append(note(X(1) + 8, Y(math.e) + 20, "smallest: R = e·r", 11, color=RED, anchor="start"))
g.append(lines(X(0.45), Y(8.3), ["thin core: huge stress,", "needs thick insulation"], 10, anchor="start"))
g.append(lines(X(2.2), Y(6.5), ["fat core: the core", "itself is too big"], 10, anchor="start"))
save("c-ps3-econ-size", svg(390, 250, *g))

# Stress across the insulation: ungraded against two-layer capacitance graded
X, Y, P = axes(55, 25, 300, 160, 1, 3, 0, 1.1, "distance x from the centre", "stress g")
g = list(P)
g.append(poly(curve(lambda x: 1 / x, 1, 3, X, Y), GRAY, 2.2, dash="6 4"))
g.append(poly(curve(lambda x: 1 / x, 1, 1.6, X, Y), RED, 2.6))
g.append(cline(X(1.6), Y(1 / 1.6), X(1.6), Y(1), RED, 2.2))
g.append(poly(curve(lambda x: 1.6 / x, 1.6, 3, X, Y), RED, 2.6))
g.append(cline(X(1.6), Y(0), X(1.6), Y(1.05), GRAY, 1, "2 3"))
g.append(note(X(1.3), Y(1.06), "layer ε1", 11, color=RED))
g.append(note(X(2.3), Y(1.06), "layer ε2 (smaller)", 11, color=RED))
g.append(note(X(1.0), Y(0) + 15, "r", 12, italic=True))
g.append(note(X(1.6), Y(0) + 15, "r1", 12, italic=True))
g.append(note(X(2.55), Y(0.33) + 16, "ungraded", 11, color=GRAY))
g.append(lines(X(3.05), Y(0.92), ["graded: same peak,", "more area under it"], 11, anchor="end", color=RED))
save("c-ps3-grading-stress", svg(400, 240, *g))

# Intersheath grading: metal sheaths held at set voltages
g = []
cx, cy = 120, 120
for rr, col, lab in ((100, GRAY, "0 (sheath)"), (76, TEAL, "V/3"), (52, TEAL, "2V/3")):
    g.append(circle(cx, cy, rr, col, width=2.4 if col == TEAL else 3))
g.append(circle(cx, cy, 100, ORANGE, fill=ORANGE, op=0.15, width=0.1))
g.append(circle(cx, cy, 28, CC, fill=GRAY, op=0.7))
g.append(note(cx, cy + 4, "V", 13, weight="bold"))
for rr, lab, col in ((100, "sheath: 0", GRAY), (76, "intersheath 1: V/3", TEAL), (52, "intersheath 2: 2V/3", TEAL), (28, "core: V", CC)):
    g.append(cline(cx + rr * 0.71, cy - rr * 0.71, 250, cy - rr * 0.71 - 6, col, 1, "3 3"))
    g.append(note(254, cy - rr * 0.71 - 2, lab, 11, anchor="start", color=col))
g.append(lines(cx, 245, ["each layer carries only V/3, so its stress", "starts again from a lower value"], 11))
save("c-ps3-intersheath", svg(400, 275, *g))

# Three-core: delta of Cc becomes a star of 3Cc, in parallel with Cs
g = []
tri = [(80, 40), (150, 160), (10, 160)]
g.append(polygon(tri, BLUE, fill=None))
for (x1, y1), (x2, y2) in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
    g.append(note((x1 + x2) / 2 + (12 if x1 != x2 else 0), (y1 + y2) / 2 + (16 if y1 == y2 else 0), "Cc", 11, color=BLUE))
for (x, y), lab in zip(tri, "RYB"):
    g.append(dot(x, y, 4))
g.append(note(80, 30, "R", 12, weight="bold"))
g.append(note(160, 172, "Y", 12, weight="bold"))
g.append(note(0, 172, "B", 12, weight="bold"))
g.append(note(80, 200, "delta of Cc between cores", 11, color=BLUE))
g.append(vec(175, 110, 230, 110, CC, 2))
g.append(note(203, 98, "same as", 11))
s0 = (330, 120)
for (dx, dy), lab in (((0, -80), "R"), ((70, 45), "Y"), ((-70, 45), "B")):
    g.append(cline(s0[0], s0[1], s0[0] + dx, s0[1] + dy, BLUE))
    g.append(dot(s0[0] + dx, s0[1] + dy, 4))
    g.append(note(s0[0] + dx * 0.5 + 14, s0[1] + dy * 0.5, "3Cc", 11, color=BLUE, anchor="start"))
    g.append(note(s0[0] + dx * 1.15, s0[1] + dy * 1.15 + 4, lab, 12, weight="bold"))
g.append(dot(s0[0], s0[1], 4, RED))
g.append(note(s0[0] - 8, s0[1] - 6, "neutral", 10, color=RED, anchor="end"))
g.append(note(330, 200, "star of 3Cc, beside Cs to the sheath:", 11, color=BLUE))
g.append(note(330, 216, "CN = Cs + 3Cc", 12, color=RED, weight="bold"))
g = ['<g transform="translate(20,0)">'] + g + ['</g>']
save("c-ps3-delta-star", svg(470, 230, *g))

# The two tests for Cs and Cc
g = []
for k, (title, joined) in enumerate((("test 1: all three cores joined", (0, 1, 2)), ("test 2: two cores joined to the sheath", (1, 2)))):
    ox = 20 + k * 250
    cx, cy = ox + 100, 110
    g.append(circle(cx, cy, 70, GRAY, width=3))
    pos = [(cx, cy - 32), (cx + 30, cy + 20), (cx - 30, cy + 20)]
    for j, (x, y) in enumerate(pos):
        g.append(circle(x, y, 14, CC, fill=GRAY, op=0.6))
        g.append(note(x, y + 4, str(j + 1), 10))
    if k == 0:
        for (x, y) in pos:
            u = math.hypot(x - cx, y - cy)
            g.append(cline(x - 14 * (x - cx) / u, y - 14 * (y - cy) / u, cx, cy, RED, 2))
        g.append(dot(cx, cy, 4, RED))
        g.append(note(cx, 200, "core group to sheath: Cc shorted,", 11))
        g.append(note(cx, 216, "C1 = 3Cs", 12, color=RED, weight="bold"))
    else:
        for (x, y) in pos[1:]:
            u = math.hypot(x - cx, y - cy)
            ex, ey = cx + 70 * (x - cx) / u, cy + 70 * (y - cy) / u
            g.append(cline(x + 14 * (x - cx) / u, y + 14 * (y - cy) / u, ex, ey, RED, 2))
            g.append(dot(ex, ey, 4, RED))
        g.append(note(cx, 200, "core 1 to sheath sees Cs + 2Cc:", 11))
        g.append(note(cx, 216, "C2 = Cs + 2Cc", 12, color=RED, weight="bold"))
    g.append(note(cx, 22, title, 11, weight="bold"))
save("c-ps3-tests", svg(470, 230, *g))

# Loss angle: the current leads V by a little less than 90 degrees
g = []
ox, oy = 60, 200
g.append(vec(ox, oy, ox + 250, oy, CC, 2.2))
g.append(note(ox + 255, oy + 4, "V", 13, anchor="start", weight="bold"))
ang = math.radians(78)
L = 170
ex, ey = ox + L * math.cos(ang), oy - L * math.sin(ang)
g.append(vec(ox, oy, ex, ey, RED, 2.4))
g.append(note(ex + 8, ey, "I (total)", 12, color=RED, anchor="start"))
g.append(vec(ox, oy, ox, ey, BLUE, 1.8))
g.append(note(ox - 8, (oy + ey) / 2, "Ic = ωCV", 11, color=BLUE, anchor="end"))
g.append(vec(ox, ey, ex, ey, ORANGE, 1.8, head=6))
g.append(note((ox + ex) / 2, ey - 8, "Ir", 11, color=ORANGE))
g.append(cline(ex, ey, ex, oy, GRAY, 1, "3 3"))
g.append(path(f"M {ox} {oy - 70} A 70 70 0 0 1 {ox + 70 * math.cos(ang):.1f} {oy - 70 * math.sin(ang):.1f}", CC, 1.2))
g.append(note(ox + 22, oy - 80, "δ", 13, weight="bold"))
g.append(lines(220, 60, ["perfect insulator: I at 90°", "real one: a small Ir in step", "with V wastes power", "P = V·Ir = V·Ic·tan δ"], 11, anchor="start"))
save("c-ps3-loss-angle", svg(420, 225, *g))

# Cross-bonding: each sheath runs past all three phases in turn
g = []
ys = [50, 100, 150]
xs = [30, 150, 270, 390]
for y, lab in zip(ys, "ABC"):
    g.append(cline(xs[0], y, xs[-1], y, CC, 3))
    g.append(note(14, y + 4, lab, 12, weight="bold"))
for i in range(3):
    for j, y in enumerate(ys):
        g.append(cline(xs[i] + 8, y - 10, xs[i + 1] - 8, y - 10, BLUE, 1.6, "5 3"))
for i in (1, 2):
    x = xs[i]
    for j in range(3):
        y_from = ys[j] - 10
        y_to = ys[(j + 1) % 3] - 10
        g.append(cline(x - 8, y_from, x + 8, y_to, RED, 1.4))
    g.append(note(x, 175, "joint: sheaths", 10, color=RED))
    g.append(note(x, 188, "swapped round", 10, color=RED))
g.append(note(210, 18, "sheaths (dashed) of three single-core cables", 11, color=BLUE))
g.append(lines(210, 210, ["each sheath path meets the voltage of A, B and C in turn:", "the three induced voltages add up to about zero"], 11))
save("c-ps3-cross-bond", svg(420, 240, *g))

# Heat path: thermal resistances in series, like Ohm's law
g = []
g.append(tbox(10, 40, 90, 80, ["core", "I²R watts"], RED, fill=RED, size=11))
x = 90
for lab in ("insulation", "sheath + serving", "soil"):
    g.append(resistor_h(x, x + 70, 60, ORANGE))
    g.append(note(x + 35, 45, lab, 10, color=ORANGE))
    x += 70
    g.append(cline(x, 60, x + 15, 60))
    x += 15
g.append(tbox(x, 40, x + 80, 80, ["ground", "θ ambient"], BLUE, fill=BLUE, size=11))
g.append(vec(30, 110, x + 60, 110, RED, 1.6))
g.append(note((30 + x + 60) / 2, 128, "heat flows like current: temperature rise = heat × thermal resistance", 11))
save("c-ps3-heat-path", svg(x + 100, 140, *g))
