"""New figures of the full solutions, second part (from 26 Dec 2026: every question gets a full solution).

Run: python3 content/solutions/figures/build_figures_2.py
Helpers come from build_figures.py's own toolbox (figkit); each figure is sol-<key with dots as dashes>.svg.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from figkit import *  # noqa: E402,F403
from figkit import BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL  # noqa: E402

pi = math.pi
write = writer(HERE)


def fig(name, w, h, *parts):
    def flat(p):
        return [q for x in p for q in flat(x)] if isinstance(p, (list, tuple)) else [p]
    write("sol-" + name, svg(w, h, *flat(parts)))


def T(x, y, s, c=CC, size=13, a="middle", w=None, i=False):
    return ctext(x, y, s, c, size, a, i, w)


def tick(x, y, s, below=True, c=CC):
    return cline(x, y - 3, x, y + 3, c, 1.2) + T(x, y + (15 if below else -13), s, c, 12)


def hatch(pts, c, op=0.16):
    return polygon(pts, "none", c, op, 0)


def cross(x, y, c=RED, r=6):
    return cline(x - r, y - r, x + r, y + r, c, 2.4) + cline(x - r, y + r, x + r, y - r, c, 2.4)


def arc(cx, cy, r, a0, a1, c=CC, width=1.6):
    """Angles in degrees, anticlockwise positive (y up)."""
    return poly([pol(cx, cy, r, a0 + (a1 - a0) * k / 40) for k in range(41)], c, width)


def pol(cx, cy, r, deg):
    return cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))


def wire(*pts, c=CC, width=1.6):
    return poly(list(pts), c, width)


def box(x, y, w, h, s, c=BLUE, size=13):
    """A block with centre (x, y)."""
    return tbox(x - w / 2, y - h / 2, x + w / 2, y + h / 2, s if isinstance(s, list) else [s], c, c, size)


def summer(x, y, c=CC):
    return circle(x, y, 10, c)


def bow(x1, y, x2, h, s, c, up=True):
    """A curved branch from (x1, y) to (x2, y), arrow in the middle, label beside it."""
    k = -h if up else h
    m = (x1 + x2) / 2
    d = 1 if x2 > x1 else -1
    return [path(f"M {x1} {y} Q {m} {y + 2 * k} {x2} {y}", c, 2), vec(m - 6 * d, y + k, m + 7 * d, y + k, c, 2),
            T(m, y + k + (-13 if up else 15), s, c, 14, w="bold")]


def branch(x1, x2, y, s, c=CC):
    m = (x1 + x2) / 2
    return [cline(x1, y, x2, y, c, 2), vec(m - 6, y, m + 8, y, c, 2), T(m, y - 14, s, c, 14, w="bold")]


def plot(name, w, h, box_, rng, xl, yl, *parts):
    """axes box (ox, oy, w, h), range (xmin, xmax, ymin, ymax); parts: functions of (X, Y)."""
    X, Y, ax = axes(*box_, *rng, xl, yl)
    fig(name, w, h, ax, [p(X, Y) for p in parts])


def ln(f, a, b, c=BLUE, width=2.6, dash=None, n=160):
    return lambda X, Y: poly(curve(f, a, b, X, Y, n), c, width, dash)


def pl(pts, c=BLUE, width=2.6, dash=None):
    return lambda X, Y: poly([(X(a), Y(b)) for a, b in pts], c, width, dash)


def tx(x, y, s, c=CC, a="middle", size=13, w=None, dx=0, dy=0):
    return lambda X, Y: T(X(x) + dx, Y(y) + dy, s, c, size, a, w)


def tk(x, s, c=CC, base=0):
    """A mark on the x-axis; base: the lowest y of the plot, where the axis is drawn."""
    return lambda X, Y: tick(X(x), Y(base), s, True, c)


def pt(x, y, c=RED, r=4.5):
    return lambda X, Y: dot(X(x), Y(y), r, c)


def area(pts, c, op=0.16):
    return lambda X, Y: hatch([(X(a), Y(b)) for a, b in pts], c, op)


# ---------------- first part: likely mock questions ----------------
xs = [30, 100, 180, 280, 350]
nodes = lambda xx, y: [dot(x, y, 4.5) for x in xx]
fig("gate-2020-13", 400, 250, nodes(xs, 80), branch(30, 100, 80, "1"), branch(100, 180, 80, "a"), branch(180, 280, 80, "d", RED),
    branch(280, 350, 80, "1"), bow(280, 80, 180, 28, "c", RED), bow(280, 80, 100, 32, "e", GRAY, False), T(186, 95, "n2", CC, 12), T(292, 95, "n3", CC, 12), T(92, 95, "n1", CC, 12),
    T(200, 145, "the red part becomes one branch", RED, 13), nodes([30, 100, 280, 350], 190), branch(30, 100, 190, "1"),
    branch(100, 280, 190, "a × d/(1 − cd)", RED), branch(280, 350, 190, "1"), bow(280, 190, 100, 26, "e", GRAY, False))

plot("gate-2025-22", 420, 215, (45, 25, 320, 140), (0, 8, 0, 3.3), "t (s)", "output", ln(lambda t: 3 * (1 - math.exp(-t / 2)), 0, 8),
     pl([(0, 3), (8, 3)], GRAY, 1.3, "5 4"), tx(8, 3, "3", a="start", dx=4), pl([(0, 1.9), (2, 1.9), (2, 0)], RED, 1.6, "5 4"),
     tx(0, 1.9, "1.9", RED, "end", dx=-5), tk(2, "2", RED), pt(2, 1.9), pt(0.6, 0.78, BLUE), pt(1.6, 1.65, BLUE), pt(2.6, 2.18, BLUE),
     tx(2.2, 1.55, "63.2% of the way", RED, "start"))

w = lambda u: 10 ** u
ph = lambda u: math.degrees(math.atan(w(u) / .1) + math.atan(w(u) / 100) - math.atan(w(u)) - math.atan(w(u) / 10))
plot("gate-2017-2-7", 440, 235, (45, 25, 340, 150), (-2.5, 3.5, -62, 62), "", "phase", area([(-1, 0), (-1, 60), (0, 60), (0, 0)], GREEN, .13),
     area([(1, 0), (1, -60), (2, -60), (2, 0)], RED, .13), ln(ph, -2.5, 3.5), *[(lambda X, Y, a=a, s=s, c=c: [dot(X(a), Y(0), 4, c), T(X(a), Y(-62) + 14, s, c, 12)]) for a, s, c in
     [(-1, "0.1 zero", GREEN), (0, "1 pole", RED), (1, "10 pole", RED), (2, "100 zero", GREEN)]], tx(-.5, 64, "lead", GREEN, w="bold"), tx(1.5, -46, "lag", RED, w="bold", dy=12))

plot("gate-2007-14", 430, 190, (45, 30, 330, 100), (0, 720, 0, 1.2), "", "thyristor current",
     *[area([(a, 0), (a, 1), (a + 120, 1), (a + 120, 0)], BLUE) for a in (60, 420)],
     pl([(0, 0), (60, 0), (60, 1), (180, 1), (180, 0), (420, 0), (420, 1), (540, 1), (540, 0), (700, 0)]), tx(0, 1, "I_d", a="end", dx=-6),
     tx(120, .5, "120°", BLUE, w="bold"), tx(300, .5, "off for 240°", GRAY), tx(360, -.42, "one third of the time on", CC))

sq = [(0, 0), (0, 1), (180, 1), (180, -1), (360, -1), (360, 0)]
plot("gate-2017-2-13", 420, 230, (70, 25, 290, 160), (0, 360, -1.45, 1.45), "", "", pl(sq, GRAY, 2.2), ln(lambda t: 4 / pi * math.sin(math.radians(t)), 0, 360),
     tx(0, 1, "Vdc/2", GRAY, "end", dx=-6), tx(0, -1, "−Vdc/2", GRAY, "end", dx=-6), tx(90, 1.42, "peak 2Vdc/π", BLUE, w="bold"),
     tx(270, -.75, "fundamental", BLUE), tx(185, .75, "pole voltage", GRAY, "start"))

plot("aephe-2024-59", 410, 205, (45, 25, 310, 130), (0, 6, 0, 3), "t", "x", ln(lambda t: 2.5 - 5 * math.exp(-t) + 2.5 * math.exp(-2 * t), 0, 6),
     pl([(0, 2.5), (6, 2.5)], GREEN, 1.4, "5 4"), tx(0, 2.5, "2.5", GREEN, "end", dx=-5), tx(4.6, 2.0, "flat: speed 0, acceleration 0", CC, dy=8))

fig("gate1996-q1-1", 420, 150, vec(20, 60, 78, 60), T(40, 46, "R"), summer(90, 60), T(74, 48, "+"), T(100, 80, "−"), vec(100, 60, 160, 60), box(200, 60, 80, 44, "G(s)", BLUE, 15),
    vec(240, 60, 380, 60), T(395, 60, "C"), wire((310, 60), (310, 115), (90, 115)), vec(90, 115, 90, 71), T(200, 136, "measured from R to C we get T, the closed loop", CC, 13))

mag = lambda x: abs(4 - x * x) / math.sqrt((1 + x * x) * (16 + x * x))
plot("gate2005-q6", 410, 205, (45, 25, 310, 130), (0, 8, 0, 1.1), "ω (rad/s)", "|T|", ln(mag, 0, 8, n=400), pt(2, 0), tk(2, "2", RED),
     tx(2.5, .14, "zero here: nothing comes out", RED, "start"), tk(4, "4"), tk(6, "6"))

fig("gate2006-q56", 380, 235, wire((40, 105), (40, 25), (260, 25)), wire((40, 135), (40, 210), (260, 210)), T(18, 120, "V"), cline(28, 113, 52, 113, CC, 2.4), cline(33, 125, 47, 125, CC, 2.4),
    wire((40, 105), (40, 113)), wire((40, 125), (40, 135)), [[resistor_v(x, 25, 117), resistor_v(x, 117, 210), dot(x, 117)] for x in (150, 260)],
    cline(150, 117, 190, 117), circle(205, 117, 14), T(205, 117, "G"), cline(219, 117, 260, 117), T(132, 72, "R1", BLUE, 14, "end", "bold"), T(132, 164, "R3", RED, 14, "end", "bold"),
    T(278, 72, "R2", RED, 14, "start", "bold"), T(278, 164, "R4", BLUE, 14, "start", "bold"), T(205, 226, "opposite arms have the same colour", CC, 12))

x, y = 60, 160
v, i = pol(x, y, 150, 60), pol(x, y, 120, 30)
fig("gate-2013-8", 400, 200, cline(x - 20, y, x + 240, y, GRAY, 1.2, "4 3"), vec(x, y, *v, BLUE, 2.6), T(v[0] + 8, v[1], "V at 60°", BLUE, 14, "start", "bold"),
    vec(x, y, *i, RED, 2.6), T(i[0] + 8, i[1], "I into the load at 30°", RED, 14, "start", "bold"), arc(x, y, 52, 30, 60, PURPLE, 2), T(*pol(x, y, 74, 45), "30°", PURPLE, 13, w="bold"),
    vec(x, y, *pol(x, y, 48, -150), GRAY, 1.8, True), T(x - 40, y + 32, "given", GRAY, 12), T(230, 185, "current behind voltage: an R-L load", CC, 13))

steps = [(k, k) for k in range(6)]
st = [p for k in range(6) for p in ((k, k), (k + 1, k))]
plot("gate1993-q6-8", 420, 220, (60, 25, 290, 140), (0, 6, 0, 6), "input voltage", "code", ln(lambda t: t, 0, 6, GRAY, 1.2, "4 3"), pl(st, BLUE, 2.6),
     pl([(3, 0), (3, 3)], RED, 1.4, "4 3"), pl([(4, 0), (4, 4)], RED, 1.4, "4 3"), tx(3.5, 0, "1 step", RED, dy=15), tx(3.5, 0, "4.9 mV", RED, dy=31),
     tx(4.3, 1.6, "ripple must fit in one step", CC, "start", 12))

cx, cy, r = 150, 115, 70
fig("apdcl-2023-60", 400, 235, hatch([pol(cx, cy, r, a) for a in range(0, 360, 6)], GREEN, .12), circle(cx, cy, r, GREEN), vec(cx - 95, cy, cx + 150, cy, CC, 1.2, head=7), vec(cx, cy + 95, cx, cy - 95, CC, 1.2, head=7),
    cross(cx + 35, cy - 35, GREEN), cross(cx + 35, cy + 35, GREEN), T(cx + 62, cy - 68, "both inside: a₂ = 0.5", GREEN, 13, "start", "bold"), cross(cx + 105, cy, RED), cross(cx - 35, cy, RED), T(cx + 105, cy - 17, "1.5", RED, 13, w="bold"),
    T(cx - 35, cy - 16, "−0.5", RED, 13), T(cx + 82, cy + 22, "outside: unstable", RED, 13, "start"), T(cx + 82, cy + 40, "(a₂ = −0.75)", RED, 12, "start"), T(cx, 222, "green area: stable", GREEN, 12))


# ---------------- questions that went wrong or were skipped ----------------
def loop_src(x, y, up=True, c=CC):
    """Current source: circle with an arrow."""
    return [circle(x, y, 17, c), vec(x, y + 10, x, y - 10, c, 2) if up else vec(x, y - 10, x, y + 10, c, 2)]


def battery(x, y, plus_top=True, c=CC):
    """Voltage source: circle with + and −."""
    return [circle(x, y, 17, c), T(x, y - 8, "+" if plus_top else "−", c, 14, w="bold"), T(x, y + 8, "−" if plus_top else "+", c, 14, w="bold")]


fig("aegcl-2023-62", 430, 205, poly([(110, 20), (110, 180), (330, 100), (110, 20)], GRAY, 1.6), T(40, 55, "+ in"), T(40, 145, "− in"), wire((62, 55), (150, 55)), wire((62, 145), (150, 145)),
    resistor_v(150, 55, 145, BLUE), T(162, 100, "R_i: MΩ", BLUE, 13, "start", "bold"), battery(245, 122), cline(245, 139, 245, 150), T(245, 162, "source", CC, 11),
    wire((245, 105), (245, 85), (262, 85)), resistor_h(262, 312, 85, RED), wire((312, 85), (390, 85)), T(287, 58, "R_o: few Ω", RED, 13, "start", "bold"), T(400, 85, "out", CC, 13, "start"), T(200, 196, "takes almost nothing in, holds its voltage out", CC, 12))

fig("gate-2020-35", 460, 150, vec(20, 60, 68, 60), T(36, 46, "R"), summer(80, 60), T(64, 48, "+"), T(92, 80, "−"), vec(90, 60, 140, 60), box(180, 60, 80, 42, "1/(s + 1)"), vec(220, 60, 265, 60),
    box(300, 60, 70, 42, "1/s²"), vec(335, 60, 440, 60), T(450, 60, "Y"), wire((400, 60), (400, 115), (275, 115)), box(235, 115, 80, 42, "20/(s + 20)", ORANGE), wire((195, 115), (80, 115)), vec(80, 115, 80, 71),
    T(180, 24, "pole 1", GRAY, 12), T(300, 24, "poles 2 and 3", GRAY, 12), T(330, 134, "pole 4", ORANGE, 12))

plot("gate-2008-76", 420, 215, (45, 25, 310, 135), (0, 9, 0, 4.6), "t (µs)", "i (mA)", area([(0, 0), (2, 4), (2, 0)], BLUE, .22), area([(2, 0), (2, 4), (5, 2), (5, 0)], GREEN, .22),
     pl([(0, 0), (2, 4), (8, 0)]), pl([(5, 0), (5, 2)], RED, 1.6, "4 3"), tx(1.4, 1.1, "4 nC", BLUE, w="bold"), tx(3.4, 1.4, "9 nC", GREEN, w="bold"), tk(2, "2"), tk(5, "5", RED), tk(8, "8"), tx(5, 2, "2 mA", RED, "start", dx=6, dy=-8), tx(2, 4.2, "4 mA", dx=26))

fig("gate-1999-capacitance-by", 400, 215, dot(70, 40, 5), dot(330, 40, 5), dot(200, 180, 5), T(50, 40, "B", CC, 15, w="bold"), T(350, 40, "Y", CC, 15, w="bold"), T(200, 202, "G (ground and R)", CC, 13),
    cline(70, 40, 192, 40), cap_h(200, 40, RED), cline(208, 40, 330, 40), T(200, 18, "C_C", RED, 14, w="bold"),
    cline(70, 40, 200, 180, BLUE, 2.2), cline(330, 40, 200, 180, BLUE, 2.2), T(112, 122, "C_C + C_S", BLUE, 14, "end", "bold"), T(290, 122, "C_C + C_S", BLUE, 14, "start", "bold"))

plot("gate-2003-inductor-energy", 420, 205, (45, 25, 310, 125), (0, 4.6, 0, 7), "t (s)", "i (A)", area([(0, 0), (2, 6), (2, 0)], ORANGE, .2), area([(2, 0), (2, 6), (4, 6), (4, 0)], RED, .16), pl([(0, 0), (2, 6), (4, 6)]),
     tx(1.35, 1.6, "24 J", ORANGE, w="bold"), tx(3, 3, "heat 72 J", RED, w="bold"), tx(4.05, 6, "stored 36 J", GREEN, "start", 12, "bold"), tk(2, "2"), tk(4, "4"), tx(0, 6, "6", a="end", dx=-6))

fig("gate-2016-s2-23", 400, 215, wire((80, 83), (80, 40), (170, 40)), resistor_h(170, 240, 40, BLUE), wire((240, 40), (320, 40), (320, 93)), battery(80, 100), T(48, 100, "10 V"), wire((80, 117), (80, 175), (320, 175), (320, 127)), loop_src(320, 110), T(350, 110, "5 A"),
    vec(300, 58, 262, 58, RED, 2), T(280, 74, "5 A", RED, 12), T(205, 20, "2 Ω: 10 V", BLUE, 13), T(88, 24, "10 V", GREEN, 14, w="bold"), T(330, 24, "20 V", GREEN, 14, w="bold"), dot(80, 40, 4, GREEN), dot(320, 40, 4, GREEN), T(200, 193, "0 V", GREEN, 13))

plot("aegcl-2023-83", 420, 205, (45, 25, 310, 125), (0, 2.4, 0, 1.2), "t (ms)", "", pl([(0, 0), (2, 1)]), pl([(0, .55), (2, .55)], GREEN, 2.2), pl([(0, 0), (2, .82)], RED, 2.4, "6 4"),
     tx(2.02, 1, "i: up to 10 A", BLUE, "start", 12), tx(2.02, .55, "v = 15 V", GREEN, "start", 12), tx(2.02, .8, "p: up to 150 W", RED, "start", 12), tk(1, "1"), tk(2, "2"))

fig("gate-2008-23", 400, 215, wire((80, 93), (80, 40), (170, 40)), resistor_h(170, 240, 40, BLUE), wire((240, 40), (320, 40), (320, 93)), loop_src(80, 110), T(48, 110, "1 A"), wire((80, 127), (80, 175), (320, 175), (320, 127)), battery(320, 110, False), T(352, 110, "5 V"),
    T(62, 38, "a", RED, 16, w="bold"), T(62, 178, "b", RED, 16, w="bold"), dot(80, 40, 4, RED), dot(80, 175, 4, RED), T(205, 20, "2 Ω", BLUE, 13), vec(180, 62, 230, 62, CC, 1.8), T(205, 80, "falls 2 V", BLUE, 13), T(296, 110, "rises 5 V", GREEN, 13, "end"), T(200, 200, "from a to b: 2 − 5 = −3 V", CC, 13))

tri = lambda t: -1 + 2 * (t % 2) if (t % 2) < 1 else 3 - 2 * (t % 2)
rows = []
for k, (lab, f, c) in enumerate([("v and i_R", tri, BLUE), ("i_C", lambda t: 2 if (t % 2) < 1 else -2, GREEN), ("sum", None, RED)]):
    y0 = 40 + 75 * k
    XX = lambda t: 80 + 75 * t
    YY = lambda v, y0=y0: y0 - v * 9
    rows += [cline(80, y0, 390, y0, GRAY, 1), T(70, y0, lab, c, 13, "end", "bold")]
    pts = []
    for n in range(4):
        up = n % 2 == 0
        a, b = (-1, 1) if up else (1, -1)
        s = 2 if up else -2
        va, vb = {0: (a, b), 1: (s, s), 2: (a + s, b + s)}[k]
        pts += [(XX(n), YY(va)), (XX(n + 1), YY(vb))]
    rows.append(poly(pts, c, 2.4))
fig("gate-1999-rc-triangular", 410, 235, rows)

plot("apgcl-2023-2", 420, 195, (45, 25, 300, 120), (0, 5, 0, 1.2), "t", "v_C", ln(lambda t: 1 - math.exp(-t / 1.4), 0, 5, GRAY, 2), ln(lambda t: 1 - math.exp(-t / .45), 0, 5, BLUE, 2.2), pl([(0, 0), (0, 1), (5, 1)], RED, 3),
     tx(1.5, 1.12, "R = 0: jumps at once", RED, "start"), tx(1.15, .8, "small R", BLUE, "start"), tx(1.9, .6, "large R", GRAY, "start"))

plot("gate-2025-18", 420, 200, (60, 25, 290, 125), (-1300, 1000, -.4, 2.1), "V_XY (V)", "I_XY (A)", pl([(-1300, -.3), (1000, 2)]), pt(0, 1), pt(-1000, 0), tx(0, 1, "1 A", RED, "end", dx=-8, dy=-8), tx(-1000, 0, "−1000 V", RED, dy=-14), tx(560, 1.2, "rises: more voltage,", BLUE, "start", 12, dx=-10), tx(560, 1.2, "more current", BLUE, "start", 12, dx=-10, dy=16))

fig("gate-2007-18", 430, 225, cline(90, 30, 340, 30), cline(90, 190, 340, 190), [[tbox(x - 22, 55, x + 22, 85, [a], c, c, 13), tbox(x - 22, 135, x + 22, 165, [b], c2, c2, 13), cline(x, 30, x, 55), cline(x, 85, x, 135), cline(x, 165, x, 190)] for x, a, b, c, c2 in ((90, "SCR 1", "D1", RED, RED), (190, "SCR 2", "D2", GRAY, GRAY))],
    tbox(320, 80, 360, 140, ["load", "(coil)"], BLUE, BLUE, 12), cline(340, 30, 340, 80), cline(340, 140, 340, 190), vec(230, 22, 290, 22, RED, 2.2), vec(290, 200, 230, 200, RED, 2.2), vec(70, 125, 70, 95, RED, 2.2), T(215, 215, "the red loop free-wheels through SCR 1, so it stays on", RED, 12), dot(90, 110), dot(190, 110), T(140, 110, "ac", CC, 12))


# ---------------- general studies: directions ----------------
def compass(x, y, r, names, c=CC, bold=()):
    out = [circle(x, y, r, GRAY, width=1.2)]
    for k, n in enumerate(names):
        a = 90 - 45 * k
        out += [cline(*pol(x, y, r - 5, a), *pol(x, y, r, a), GRAY, 1.4), T(*pol(x, y, r + 15, a), n, RED if n in bold else c, 13, w="bold" if n in bold else None)]
    return out


def walk(pts, c=BLUE):
    """Arrows through the points; first point = start (green), last = end (red), dashed line between them."""
    return [[vec(*pts[k], *pts[k + 1], c, 2.4) for k in range(len(pts) - 1)], cline(*pts[0], *pts[-1], RED, 2, "6 4"), dot(*pts[0], 5, GREEN), dot(*pts[-1], 5, RED)]


D8 = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
x, y = 200, 110
fig("aegcl-gs-2023-19", 400, 220, compass(x, y, 68, D8, bold=("NW", "E", "N", "SE")), arc(x, y, 44, 90, -40, BLUE, 2.4), vec(*pol(x, y, 44, -36), *pol(x, y, 44, -46), BLUE, 2.4), arc(x, y, 30, 135, 5, ORANGE, 2.4), vec(*pol(x, y, 30, 9), *pol(x, y, 30, -3), ORANGE, 2.4),
    T(385, 150, "N → SE: 3 steps", BLUE, 13, "end"), T(15, 30, "NW → E: 3 steps", ORANGE, 13, "start"))
p = [(110, 130), (290, 130), (290, 170), (230, 170), (230, 18)]
fig("aegcl-gs-2023-21", 400, 205, walk(p), T(110, 146, "start", GREEN, 13), T(200, 119, "90 East", BLUE, 12), T(298, 150, "20 South", BLUE, 12, "start"), T(260, 184, "30 West", BLUE, 12), T(240, 60, "100 North", BLUE, 12, "start"), T(150, 62, "100 m", RED, 14, "end", "bold"), T(230, 8, "", RED), T(20, 190, "60 east, 80 north", CC, 12, "start"))
p = [(240, 35), (240, 155), (180, 155), (180, 65)]
fig("aegcl-gs-2023-17", 400, 190, walk(p), T(252, 32, "start", GREEN, 13, "start"), T(250, 95, "20 South", BLUE, 12, "start"), T(210, 171, "10 West", BLUE, 12), T(170, 115, "15 North", BLUE, 12, "end"), T(170, 62, "end: 10 west, 5 south", RED, 12, "end"))
k = 34
O = (170, 150)
N, P, M = (O[0] + .707 * k, O[1] + .707 * k), (O[0], O[1] + 2 * k), (O[0] + .707 * k, O[1] + .707 * k - 4 * k)
fig("gate2015-s2-q10", 400, 245, cline(*O, *N, BLUE, 2), cline(*O, *P, BLUE, 2), cline(*N, *M, BLUE, 2), cline(*P, *M, RED, 2, "6 4"), [dot(*a, 4.5) for a in (O, N, P, M)], T(O[0] - 14, O[1], "O", w="bold"), T(N[0] + 14, N[1] + 4, "N", w="bold"), T(P[0] - 14, P[1], "P", w="bold"), T(M[0] + 14, M[1], "M", w="bold"),
    T(N[0] + 10, 100, "4 km north", BLUE, 12, "start"), T(P[0] - 12, P[1] - 30, "2 km south", BLUE, 12, "end"), T(N[0] + 28, N[1] + 6, "1 km south-east of O", BLUE, 12, "start"), T(P[0] + 30, P[1] + 4, "MP = 5.34 km", RED, 13, "start", "bold"))


# ---------------- general studies: pictures ----------------
fig("apgcl-gs-2023-54", 420, 170, tbox(15, 55, 115, 115, ["one event", "(your first exam)"], CC, None, 12), vec(115, 70, 165, 45, CC, 1.8), vec(115, 100, 165, 125, CC, 1.8),
    tbox(170, 18, 285, 68, ["Hippocampus", "the facts"], BLUE, BLUE, 13), tbox(170, 102, 285, 152, ["Amygdala", "the feeling"], RED, RED, 13), T(295, 43, "date, hall, paper", BLUE, 13, "start"), T(295, 127, "beating heart, fear", RED, 13, "start"))
cx, cy = 200, 115
ring = [("boss", 90), ("colleagues", 0), ("juniors", -90), ("customers", 180)]
fig("aegcl-gs-2023-43", 400, 230, circle(cx, cy, 78, GRAY, dash="5 4"), circle(cx, cy, 24, BLUE, BLUE), T(cx, cy, "you", BLUE, 14, w="bold"),
    [vec(*pol(cx, cy, 60, a), *pol(cx, cy, 30, a), RED, 2.2) for _, a in ring], T(cx, 22, "boss", CC, 13), T(cx + 88, cy, "colleagues", CC, 13, "start"), T(cx, 210, "juniors", CC, 13), T(cx - 88, cy, "customers", CC, 13, "end"), T(385, 215, "full circle = 360°", RED, 13, "end"))
fig("apdcl-gs-2023-24", 400, 205, polygon([(200, 80), (245, 100), (230, 135), (175, 130), (165, 100)], RED, RED, .2, 2), T(203, 108, "Assam", RED, 14, w="bold"),
    tbox(15, 80, 110, 130, ["Indian", "(west)"], BLUE, BLUE, 13), vec(110, 107, 160, 110, BLUE, 2.4), tbox(280, 20, 385, 70, ["Indo-Chinese", "(north-east)"], GREEN, GREEN, 13), vec(285, 65, 242, 92, GREEN, 2.4),
    tbox(280, 140, 385, 190, ["Indo-Malayan", "(south-east)"], ORANGE, ORANGE, 13), vec(280, 158, 236, 132, ORANGE, 2.4), T(110, 185, "three regions meet here", CC, 13))
fig("eiped-2024-1", 420, 175, [tbox(12, y - 22, 172, y + 22, [a], c, c, 13) for y, a, c in ((32, "institutions and people", BLUE), (87, "research", GREEN), (142, "innovation, start-ups", ORANGE))],
    vec(172, 32, 262, 74, BLUE, 2.4), vec(172, 87, 262, 87, GREEN, 2.4), vec(172, 142, 262, 100, ORANGE, 2.4), tbox(266, 58, 406, 116, ["Vigyan Dhara", "2024"], PURPLE, PURPLE, 15))


# ---------------- likely mock questions, part 2 ----------------
gates = [("AND", 0), ("OR", 0), ("NAND", 1), ("NOR", 1), ("EX-OR", 0), ("EX-NOR", 1)]
fig("gate-2001-1-20", 430, 130, [[tbox(10 + 70 * k, 40, 70 + 70 * k, 80, [n], GREEN if v else GRAY, GREEN if v else GRAY, 12), T(40 + 70 * k, 22, "0  0", CC, 13), T(40 + 70 * k, 102, str(v), GREEN if v else GRAY, 18, w="bold")] for k, (n, v) in enumerate(gates)], T(215, 122, "", CC))

X = lambda v: 390 + v * 33
zero = lambda v: circle(X(v), 60, 7, BLUE)
fig("gate-2025-29", 430, 125, cline(20, 60, 415, 60, GRAY, 1.4), cline(X(-2), 60, X(0), 60, GREEN, 5), cline(X(-7), 60, X(-5), 60, GREEN, 5), zero(0), zero(-2), cross(X(-5), 60), cross(X(-7), 60),
    [T(X(v), 84, "−%d" % -v if v else "0", CC, 12) for v in (0, -2, -5, -7)], [[dot(X(v), 60, 4.5, c), T(X(v), 38, "−%d" % -v, c, 13, w="bold")] for v, c in ((-1, GREEN), (-4, RED), (-6, GREEN), (-10, RED))], T(215, 112, "green: on the locus (odd number to the right)", GREEN, 13))

fig("gate-2012-49", 420, 185, cline(40, 30, 300, 30), cline(40, 155, 300, 155), T(28, 92, "300 V", CC, 13), cline(40, 30, 40, 78), cline(40, 106, 40, 155), wire((170, 30), (170, 38)), wire((230, 30), (230, 38)), resistor_v(170, 38, 88, BLUE), resistor_v(230, 38, 88, BLUE), wire((170, 88), (170, 95), (230, 95), (230, 88)), wire((200, 95), (200, 102)), resistor_v(200, 102, 150, RED), wire((200, 150), (200, 155)),
    T(152, 62, "R", BLUE, 14), T(248, 62, "R", BLUE, 14), T(220, 127, "R", RED, 14), T(310, 62, "100 V", BLUE, 13, "start"), T(310, 127, "200 V", RED, 13, "start"), T(360, 92, "", CC), T(210, 176, "total: R/2 + R = 1.5R = 30 Ω", CC, 13))

fig("gate-2020-9", 440, 120, tbox(8, 35, 128, 85, ["Economic dispatch", "cheapest sharing"], BLUE, BLUE, 12), vec(128, 60, 170, 60, CC, 2), tbox(174, 25, 284, 95, ["hydro 400 MW", "coal 450 MW", "gas 150 MW"], GREEN, GREEN, 12), vec(284, 60, 326, 60, CC, 2), tbox(330, 35, 432, 85, ["Load flow", "P at PV buses"], ORANGE, ORANGE, 12))

cells = [("2000H", "LDA", BLUE), ("2001H", "00", BLUE), ("2002H", "50", BLUE), ("2003H", "next", GREEN)]
fig("gate-2003-20", 400, 170, [[tbox(150, 15 + 35 * k, 240, 50 + 35 * k, [b], c, c, 13, r=0), T(140, 32 + 35 * k, a, CC, 13, "end")] for k, (a, b, c) in enumerate(cells)], vec(310, 137, 246, 137, RED, 2.6), T(316, 137, "PC", RED, 16, "start", "bold"), T(255, 66, "being executed", BLUE, 13, "start"))

plot("gate2005-q8", 420, 200, (60, 20, 300, 140), (-2, 2.2, -200, -70), "", "phase", ln(lambda u: -180 + math.degrees(math.atan(10 ** u)), -2, 2.2), pl([(-2, -180), (2.2, -180)], RED, 1.8, "6 4"), pl([(-2, -90), (2.2, -90)], GRAY, 1.2, "4 4"),
     tx(-2, -180, "−180°", RED, "end", dx=-6), tx(-2, -90, "−90°", GRAY, "end", dx=-6), tx(1.15, -190, "danger line, never met", RED), lambda X, Y: T(X(2.2), Y(-200) + 14, "frequency (log)", CC, 12, "end"))

cx, cy = 200, 100
pts = [(cx + 55 * math.sin(2 * t), cy - 78 * math.sin(t)) for t in [2 * pi * k / 160 for k in range(161)]]
fig("gate2005-q64", 400, 205, poly(pts, BLUE, 2.8), cline(120, cy - 78, 280, cy - 78, RED, 1.4, "5 4"), cline(cx + 55, 10, cx + 55, 190, GREEN, 1.4, "5 4"), dot(cx, cy - 78, 5, RED), dot(cx + 55, cy - 78 * math.sin(pi / 4), 5, GREEN), dot(cx + 55, cy + 78 * math.sin(pi / 4), 5, GREEN),
    T(112, cy - 78, "top: 1 touch", RED, 13, "end"), T(265, cy, "side: 2 touches", GREEN, 13, "start"), T(200, 198, "", CC))

fig("gate-2010-5", 440, 190, T(105, 14, "before", GRAY, 13, w="bold"), wire((30, 78), (30, 35), (60, 35)), resistor_h(60, 105, 35), wire((105, 35), (185, 35)), battery(30, 95), T(82, 52, "1 Ω", CC, 12), wire((30, 112), (30, 155), (185, 155)), wire((130, 35), (130, 88)), cap_v(130, 93, BLUE), wire((130, 98), (130, 155)), wire((185, 35), (185, 60)), resistor_v(185, 60, 125), wire((185, 125), (185, 155)),
    T(112, 93, "4 V", BLUE, 13, "end", "bold"), T(200, 92, "4 Ω", CC, 12, "start"), T(16, 72, "5 V", CC, 12), T(340, 14, "just after", GRAY, 13, w="bold"), wire((290, 88), (290, 35), (380, 35), (380, 60)), cap_v(290, 93, BLUE), wire((290, 98), (290, 155), (380, 155), (380, 125)), resistor_v(380, 60, 125), T(272, 93, "4 V", BLUE, 13, "end", "bold"), T(395, 92, "4 Ω", CC, 12, "start"), vec(310, 26, 360, 26, RED, 2.4), T(335, 52, "1 A", RED, 14, w="bold"), T(220, 180, "", CC))

fig("gate-2026-26", 400, 185, vec(60, 150, 276, 150, BLUE, 3), vec(276, 150, 276, 15, RED, 3), vec(60, 150, 274, 17, PURPLE, 2.6), T(168, 168, "12 at 50 Hz: works", BLUE, 13, w="bold"), T(286, 74, "9 at 150 Hz:", RED, 12, "start"), T(286, 92, "only heats", RED, 12, "start"), T(150, 72, "total 15", PURPLE, 14, "end", "bold"))

plot("gate2003-q23", 410, 200, (45, 25, 300, 125), (0, 3, 0, 3.3), "t (s)", "", ln(lambda t: 2 * math.exp(-2 * t), 0, 3, BLUE), ln(lambda t: 3 * math.exp(-t), 0, 3, RED), pl([(1, 0), (1, 1.1)], GRAY, 1.3, "4 3"), pt(1, .271, BLUE), pt(1, 1.104, RED), tx(1, 1.104, "1.10", RED, "start", dx=8, dy=-8), tx(1, .271, "0.271", BLUE, "start", dx=8, dy=-9), tx(0, 2, "2", BLUE, "end", dx=-6), tx(0, 3, "3", RED, "end", dx=-6), tk(1, "1"), tk(2, "2"))

hump = lambda t: max(0.0, 1 - abs(t) / 1.6)
plot("aegcl-2023-2", 420, 185, (25, 25, 360, 100), (-9.4, 9.4, 0, 1.25), "ω", "", *[ln(lambda t, m=m: hump(t - 2 * pi * m), 2 * pi * m - 1.6, 2 * pi * m + 1.6, BLUE if m == 0 else GRAY) for m in (-1, 0, 1)], tk(-2 * pi, "−2π"), tk(-pi, "−π"), tk(0, "0"), tk(pi, "π"), tk(2 * pi, "2π"), tx(pi, .75, "again after 2π", RED, dy=0))

fig("gate1996-q1-39", 430, 140, vec(10, 60, 110, 60, RED, 2.6), T(55, 44, "2000 A", RED, 14, w="bold"), box(150, 60, 76, 46, ["CT", "400/5"], BLUE, 13), vec(190, 60, 270, 60, RED, 2.2), T(230, 44, "25 A", RED, 14, w="bold"), box(320, 60, 92, 46, ["relay", "wakes at 2.5 A"], ORANGE, 12), T(215, 115, "25 ÷ 2.5 = 10 times the wake-up current", CC, 13))

fig("gate1992-q3-3", 430, 150, box(65, 45, 100, 40, "Governor", BLUE), vec(116, 45, 150, 45), box(200, 45, 90, 40, ["steam valve"], GRAY, 12), vec(246, 45, 280, 45), T(290, 45, "P and frequency", BLUE, 13, "start"), box(65, 110, 100, 40, "Exciter", RED), vec(116, 110, 150, 110), box(200, 110, 90, 40, ["rotor magnet"], GRAY, 12), vec(246, 110, 280, 110), T(290, 110, "V and reactive Q", RED, 13, "start"))

fig("gate2014-s2-q42", 420, 145, circle(60, 55, 12, BLUE, BLUE), circle(360, 55, 12, BLUE, BLUE), cline(72, 55, 128, 55), cap_h(135, 55, RED), cline(140, 55, 280, 55), cap_h(285, 55, RED), cline(290, 55, 348, 55), dot(210, 55, 4, GREEN), cline(210, 55, 210, 82, GREEN), ground(210, 82, GREEN), T(135, 28, "8.4 nF", RED, 14, w="bold"), T(285, 28, "8.4 nF", RED, 14, w="bold"), T(60, 84, "wire 1", CC, 12), T(360, 84, "wire 2", CC, 12), T(210, 125, "two in series: 4.2 nF from wire to wire", CC, 13))

plot("apdcl-2023-62", 420, 175, (45, 30, 320, 85), (-.5, 5.6, 0, 1.2), "n", "", *[(lambda X, Y, k=k: [vec(X(k), Y(0), X(k), Y(1), BLUE, 2.6), T(X(k) + (12 if k == 0 else 0), Y(1) - 14, ["1", "z⁻¹", "z⁻²", "z⁻³", "z⁻⁴"][k], RED, 14), T(X(k), Y(0) + 15, str(k), CC, 12)]) for k in range(5)], tx(5.2, .6, "...", CC, size=18))

fig("gate2003-q8", 420, 165, circle(50, 80, 26, BLUE, BLUE), T(50, 80, "G", BLUE, 17, w="bold"), cline(76, 80, 320, 80), vec(110, 64, 180, 64, GREEN, 3), T(145, 46, "only P", GREEN, 14, w="bold"), wire((230, 80), (230, 108)), cap_v(230, 113, RED), wire((230, 118), (230, 135)), ground(230, 135), box(355, 80, 70, 50, ["load", "R and L"], ORANGE, 13), vec(248, 100, 310, 100, RED, 2.4), T(282, 116, "Q", RED, 14, w="bold"), T(120, 135, "capacitor feeds the coil", RED, 12))

plot("gate-2007-25", 410, 195, (45, 25, 300, 125), (0, 4, 0, 1.2), "r", "E", pl([(0, 0), (1, 1)]), ln(lambda t: 1 / t ** 2, 1, 4, BLUE), pl([(1, 0), (1, 1)], GRAY, 1.3, "4 3"), area([(0, 0), (1, 0), (1, 1.12), (0, 1.12)], ORANGE, .14), tk(1, "R"), tx(.5, 1.18, "inside", ORANGE, w="bold"), tx(1.9, .55, "outside: 1/r²", BLUE, "start"), tx(.42, .62, "like r", BLUE, "end"))

plot("aephe-2024-76", 420, 185, (45, 25, 300, 105), (0, 4.2, 0, 2.4), "", "v (V)", *[area([(k, 0), (k, 2), (k + 1, 2), (k + 1, 0)], BLUE) for k in (0, 2)], pl([(0, 2), (1, 2), (1, 0), (2, 0), (2, 2), (3, 2), (3, 0), (4.1, 0)]), pl([(0, 1.414), (4.1, 1.414)], GREEN, 1.8, "6 4"), pl([(0, 1), (4.1, 1)], RED, 1.6, "3 3"),
     tx(4.15, 1.414, "r.m.s. 1.41", GREEN, "start"), tx(4.15, 1, "average 1", RED, "start"), tx(0, 2, "2", a="end", dx=-6), tk(1, "T/2"), tk(2, "T"), tk(3, "3T/2"))


# ---------------- likely mock questions, part 3 ----------------


def rect(x, y, w_, h_, c=None, fill="none", op=.14):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="2" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="1.8"/>' % (x, y, w_, h_, fill, op, c or "none")


dash = lambda x1, y1, x2, y2, c=GRAY: cline(x1, y1, x2, y2, c, 1.6, "5 4")
plot("gate2006-q11", 420, 190, (50, 20, 320, 125), (0, 6, 0, 3), "", "difference", area([(0, .5), (1.5, .5), (6, 2.6), (6, 3), (0, 3)], RED), pl([(0, .5), (1.5, .5), (6, 2.6)], RED, 2.8), tx(2, 2.1, "TRIP", RED, w="bold", size=16), tx(4.4, .8, "do not trip", GREEN, w="bold", size=14), lambda X, Y: T(X(6), Y(0) + 18, "through current (restraining)", CC, 12, "end"))
plot("gate-2017-1-11", 410, 195, (45, 20, 290, 130), (0, 2, 0, 8), "K", "", area([(1, 0), (1, 8), (2, 8), (2, 0)], GREEN, .14), ln(lambda k: k * k + 2 * k, 0, 2), pl([(0, 3), (2, 3)], RED, 2), pt(1, 3, ORANGE), tk(1, "1"), tk(2, "2"), tx(2, 7.4, "K(K + 2)", BLUE, "start", dx=8), tx(2, 3, "3", RED, "start", dx=8), tx(1.35, .9, "stable", GREEN, w="bold"), tx(.5, 5.4, "unstable", RED, w="bold"))
fig("gate-2015-s1-22", 420, 205, cline(60, 95, 330, 95, BLUE, 3), vec(260, 95, 215, 95, BLUE, 3), cline(60, 165, 330, 165, BLUE, 3), vec(260, 165, 215, 165, BLUE, 3), T(290, 82, "I", BLUE, 15), T(290, 152, "I", BLUE, 15), dot(140, 60, 5, RED), dash(140, 60, 140, 95), T(132, 78, "L/2", CC, 13, "end"), dash(165, 60, 165, 165), T(173, 130, "3L/2", CC, 13, "start"), dash(140, 60, 165, 60), T(140, 36, "both fields go into the page", RED, 14, w="bold"), T(340, 95, "y = L/2", CC, 12, "start"), T(340, 165, "y = −L/2", CC, 12, "start"))
plot("gate-2025-47", 420, 200, (45, 20, 320, 140), (0, 2 * pi, -1.1, 2.3), "", "", area([(t * pi / 40, math.sin(t * pi / 40)) for t in range(41)], ORANGE), ln(math.sin, 0, 2 * pi, ORANGE), ln(lambda t: 1 - math.cos(t), 0, 2 * pi, BLUE), pt(pi, 2, RED), pl([(pi, 0), (pi, 2)], GRAY, 1.3, "4 3"), tx(pi, 0, "180°", dx=-20, dy=14, size=12), tx(2 * pi, 0, "360°", dy=14, size=12), tx(pi, 2, "peak = 2Vm/ωL", RED, "start", dx=10, dy=-6), tx(1.57, .45, "voltage +", ORANGE), tx(5.1, 1.3, "current", BLUE, "start"))
sur = lambda n: plot(n, 420, 200, (50, 20, 300, 130), (0, 800, 0, 10), "", "surge size", pl([(30, 3.6), (800, 4.4)], ORANGE, 2.6), pl([(0, 0), (800, 9.6)], BLUE, 2.8), pt(333, 4, RED), pl([(400, 0), (400, 4.8)], GRAY, 1.3, "4 3"), tk(400, "400 kV"), tk(200, "220"), tx(800, 9.4, "switching", BLUE, "start", dx=6), tx(800, 4.4, "lightning", ORANGE, "start", dx=6), lambda X, Y: T(X(800), Y(0) + 16, "line voltage", CC, 12, "end"))
sur("gate1995-q1-13"); sur("gate2005-q19")
fig("forest-2025-q30", 420, 165, T(110, 18, "full pitch", GREEN, 14, w="bold"), vec(20, 100, 108, 100, BLUE, 3), vec(112, 100, 200, 100, RED, 3), T(64, 84, "E", BLUE, 14), T(156, 84, "E", RED, 14), T(110, 128, "sum = 2E, factor 1", CC, 13), T(320, 18, "short pitch", ORANGE, 14, w="bold"), vec(240, 118, 322, 90, BLUE, 3), vec(322, 90, 400, 52, RED, 3), dash(240, 118, 400, 52, GREEN), T(270, 92, "E", BLUE, 14), T(350, 62, "E", RED, 14), T(335, 128, "sum a little less than 2E", CC, 13))
plot("gate2000-q2-25", 420, 195, (45, 20, 320, 130), (-.7, 2.3, 0, 62), "", "lead", ln(lambda u: math.degrees(math.atan(10 ** u / 2) - math.atan(10 ** u / 20)), -.7, 2.3), pl([(.801, 0), (.801, 54.9)], RED, 1.6, "5 4"), pt(.801, 54.9, RED), tk(math.log10(2), "2"), tk(.801, "6.3"), tk(math.log10(20), "20"), tx(.95, 57, "55°", RED, "start", w="bold", size=15), lambda X, Y: T(X(2.3), Y(0) + 16, "ω (log)", CC, 12, "end"))
fig("gate-2013-16", 430, 150, wire((20, 75), (80, 75)), dot(80, 75, 4), cline(80, 75, 118, 42, BLUE, 3), dot(122, 40, 4), dot(122, 110, 4), wire((122, 40), (250, 40)), wire((122, 110), (250, 110)), dot(250, 40, 4), dot(250, 110, 4), cline(292, 75, 254, 108, RED, 3), dot(292, 75, 4), wire((292, 75), (340, 75)), circle(356, 75, 16, GRAY, GRAY), T(356, 75, "×", GRAY, 20), wire((372, 75), (410, 75)), T(80, 100, "below", BLUE, 13), T(300, 100, "above", RED, 13), T(356, 106, "off", GRAY, 13), T(215, 138, "move either one: the path closes and the lamp lights", CC, 12))
vil = [(60, 45), (130, 25), (205, 50), (285, 28), (355, 55), (90, 115), (185, 125), (290, 115)]
fig("gate-2018-7", 420, 175, [cline(*vil[a], *vil[b], GREEN, 3) for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7)]], [cline(*vil[a], *vil[b], RED, 1.8, "6 4") for a, b in [(1, 5), (2, 6), (3, 7), (4, 7), (2, 5)]], [dot(x, y, 6, BLUE) for x, y in vil], T(110, 158, "7 tree branches", GREEN, 13, w="bold"), T(300, 158, "5 extra = 5 loops", RED, 13, w="bold"))
sq = [(3 * k / 40, (3 * k * 3 / 40) ** 2) for k in range(41)]
plot("eiped-2024-35", 420, 195, (45, 25, 310, 125), (0, 6.2, 0, 92), "t (s)", "i²", area([(0, 0)] + sq + [(3, 0)], BLUE), area([(3, 0)] + [(3 + a, b) for a, b in sq] + [(6, 0)], BLUE), pl(sq + [(3, 0)] + [(3 + a, b) for a, b in sq] + [(6, 0)]), pl([(0, 27), (6.2, 27)], RED, 2, "6 4"), tx(6.25, 27, "mean 27", RED, "start", w="bold"), tx(0, 81, "81", a="end", dx=-6), tk(3, "3"), tk(6, "6"))
plot("apdcl-2023-65", 420, 185, (45, 20, 300, 120), (0, 8.3, 0, 56), "t (s)", "i (A)", area([(0, 0), (0, 25), (4, 25), (4, 0)], GREEN), pl([(0, 0), (4, 50), (4, 0), (8, 50), (8, 0)]), pl([(0, 25), (8.3, 25)], GREEN, 2.2, "6 4"), tx(0, 50, "50", a="end", dx=-6), tx(8.35, 25, "25 A flat", GREEN, "start", w="bold"), tk(4, "4"), tk(8, "8"))
fig("gate-2009-7", 420, 185, [cline(210, 18, 120, 90, CC, 2.4), T(150, 44, "1k", CC, 13, "end")], [cline(210, 18, 300, 90, CC, 2.4), T(272, 44, "1k", CC, 13, "start"), cline(120, 90, 210, 162, CC, 2.4), T(150, 138, "1k", CC, 13, "end"), cline(300, 90, 210, 162, CC, 2.4), T(272, 138, "1k", CC, 13, "start")], cline(120, 90, 300, 90, RED, 2.2, "6 4"), T(210, 76, "2k: no current", RED, 13, w="bold"), dot(120, 90, 6, BLUE), dot(300, 90, 6, BLUE), T(108, 90, "half of V", BLUE, 14, "end", "bold"), T(312, 90, "half of V", BLUE, 14, "start", "bold"), dot(210, 18, 4), dot(210, 162, 4), T(226, 14, "V", CC, 14, "start"), T(226, 168, "0", CC, 14, "start"))
fig("forest-2025-78", 420, 200, vec(110, 100, 315, 100, GRAY, 1.4), vec(210, 190, 210, 10, GRAY, 1.4), circle(210, 100, 70, BLUE, BLUE), [dot(210 + 70 * math.cos(2 * pi * k / 8), 100 - 70 * math.sin(2 * pi * k / 8), 5.5, RED) for k in range(8)], T(292, 86, "k = 0", RED, 13, "start"), T(270, 42, "k = 1", RED, 13, "start"), T(120, 185, "z-plane", CC, 13), T(240, 122, "radius 1", BLUE, 12))
plates = lambda x, w, c: [rect(x - w / 2, 50, w, 7, c, c), rect(x - w / 2, 96, w, 7, c, c), [T(x - w / 2 + 12 + 20 * k, 40, "+", RED, 15) for k in range(int(w // 20))], [T(x - w / 2 + 12 + 20 * k, 116, "−", BLUE, 15) for k in range(int(w // 20))]]
fig("gate1999-q1-1", 420, 150, plates(90, 80, BLUE), plates(300, 160, BLUE), vec(90, 60, 90, 76, GREEN, 2.4), vec(90, 93, 90, 78, GREEN, 2.4), [[vec(x, 60, x, 76, GREEN, 2.4), vec(x, 93, x, 78, GREEN, 2.4)] for x in (260, 340)], T(90, 138, "area A: pull F", CC, 13), T(300, 138, "area 2A: pull 2F", CC, 13))
plot("gate1999-q2-2", 420, 185, (45, 20, 300, 140), (0, 4, -1.3, 1.4), "t", "", area([(0, 0), (0, 1), (2, 1), (2, 0)], GREEN), pl([(0, 0), (0, 1), (4, 1)], BLUE), pl([(2, 0), (2, -1), (4, -1)], RED), tx(3, 1, "step up at 0", BLUE, dy=-13), tx(3, -1, "step down at T", RED, dy=14), tx(1, .5, "pulse", GREEN, w="bold", size=15), tx(2, 0, "T", dx=-10, dy=13), tx(3.4, 0, "sum: 0", CC, dy=-12))
fig("gate-2022-19", 430, 130, cline(20, 65, 410, 65, GRAY, 1.4), cline(320, 15, 320, 108, GRAY, 1.4), rect(321, 25, 90, 78, None, RED), cross(365, 65), cross(95, 65), vec(357, 52, 325, 52, BLUE, 2.4), vec(312, 52, 245, 52, GREEN, 2.4), vec(105, 52, 160, 52, GREEN, 2.4), T(365, 88, "+1", RED, 14, w="bold"), T(95, 88, "−5", GREEN, 14, w="bold"), T(230, 88, "−2", CC, 12), dot(230, 65, 3), T(320, 120, "k = 5 here", BLUE, 13), T(366, 18, "unstable", RED, 12), T(170, 18, "stable", GREEN, 13))
plot("gate-2007-44", 420, 195, (45, 25, 320, 130), (0, 2 * pi, -90, 92), "", "", area([(t, 81.3 * math.sin(t)) for t in [.148 + k * (pi - .296) / 40 for k in range(41)]], GREEN), ln(lambda t: 81.3 * math.sin(t), 0, 2 * pi), pl([(0, 12), (2 * pi, 12)], RED, 2, "6 4"), tx(2 * pi, 12, "12 V", RED, "start", dx=6), tx(1.57, 45, "charging", GREEN, w="bold", size=14), tx(1.57, 81, "81 V", BLUE, dy=-10), tx(pi, 0, "180°", dx=-20, dy=14, size=12))
fig("gate2000-q1-7", 420, 150, rect(60, 18, 300, 34, RED, RED), T(210, 35, "one pole of the field, moving to the right", RED, 13), [[circle(80 + 43 * k, 85, 13, BLUE, BLUE), T(80 + 43 * k, 85, str(k + 1), BLUE, 13, w="bold")] for k in range(7)], T(210, 122, "bar 1 peaks first, then 2, then 3 ...: 7 different phases", CC, 13), vec(364, 35, 405, 35, RED, 2.4))
nd = [(70, 40), (210, 25), (350, 45), (120, 120), (290, 120)]
fig("gate2016-s2-q24", 420, 170, [cline(*nd[a], *nd[b], GREEN, 3) for a, b in [(0, 1), (1, 2), (0, 3), (2, 4)]], [cline(*nd[a], *nd[b], RED, 1.8, "6 4") for a, b in [(1, 3), (1, 4), (3, 4)]], [dot(x, y, 6, BLUE) for x, y in nd], T(110, 155, "4 tree branches: KCL", GREEN, 13, w="bold"), T(310, 155, "3 extra: KVL", RED, 13, w="bold"))
plot("gate2005-q47", 410, 195, (45, 20, 300, 135), (0, 6, 0, 9), "t", "f(t)", ln(lambda t: 3 + math.exp(-t) * (2 * math.cos(t) + 15 * math.sin(t)), 0, 6), pl([(0, 3), (6, 3)], GREEN, 1.8, "6 4"), pt(0, 5, RED), tx(0, 5, "5", RED, "end", dx=-9), tx(0, 3, "3", GREEN, "end", dx=-9), tx(5, 3, "settles at 3", GREEN, dy=-14))
fig("gate2009-q32", 420, 130, circle(70, 62, 42, BLUE, BLUE), circle(70, 62, 9, CC), T(70, 40, "3000 rpm", BLUE, 12), T(70, 118, "1357 MJ", BLUE, 14, w="bold"), vec(122, 62, 205, 62, RED, 3), T(163, 44, "556 MVA", RED, 14, w="bold"), box(255, 62, 84, 46, "load", ORANGE, 15), T(310, 62, "lasts 2.44 s", GREEN, 16, "start", "bold"))
fig("gate-2005-5", 420, 170, dot(110, 78, 7, RED), [vec(110 + 14 * math.cos(a), 78 + 14 * math.sin(a), 110 + 55 * math.cos(a), 78 + 55 * math.sin(a), RED, 2.4) for a in [k * pi / 4 for k in range(8)]], T(110, 155, "tap: lines start here", RED, 13), [[circle(310, 78, r, BLUE), vec(310 + 2, 78 - r, 310 + 8, 78 - r, BLUE, 2.4), vec(310 - 2, 78 + r, 310 - 8, 78 + r, BLUE, 2.4)] for r in (20, 38, 56)], T(310, 155, "whirl: no start, no end", BLUE, 13))
plot("uto-2025-19", 420, 180, (40, 20, 310, 130), (0, 2 * pi, -1.15, 1.15), "", "", ln(lambda t: math.sin(2 * t), 0, 2 * pi, GRAY), ln(lambda t: .354 * math.sin(2 * t - pi / 4), 0, 2 * pi, BLUE), pl([(pi / 4, 0), (pi / 4, 1)], GRAY, 1.2, "3 3"), pl([(3 * pi / 8, 0), (3 * pi / 8, .354)], BLUE, 1.2, "3 3"), tx(pi / 4, 1, "in: 1", CC, "start", dx=12), tx(3 * pi / 8, .354, "out: 0.35", BLUE, "start", dx=14, dy=-8), tx(6.35, -.5, "45° late", BLUE, "start"))
def mirror(n, l1, l2):
    fig(n, 430, 160, [[vec(o - 95, 75, o + 98, 75, GRAY, 1.3), dash(o, 12, o, 128, ORANGE), poly([(o + x, 75 - 42 * f(x / 90 * 1.5 * pi)) for x in range(-90, 91, 3)], c, 2.8), T(o, 148, l, c, 13, w="bold")] for o, f, c, l in ((108, math.cos, BLUE, l1), (322, math.sin, RED, l2))], T(108 + 26, 18, "mirror", ORANGE, 11, "start"))
mirror("apdcl-2023-63", "cosine: same in the mirror", "sine: turned over"); mirror("aegcl-2023-3", "even: cosine terms", "odd: sine terms")
plot("gate2004-q5", 420, 195, (50, 20, 300, 130), (0, 1.1, 0, 760), "", "loss (W)", pl([(0, 300), (1.1, 300)], ORANGE, 2.6), ln(lambda x: 600 * x * x, 0, 1.1, BLUE), pl([(.707, 0), (.707, 300)], GRAY, 1.3, "4 3"), pt(.707, 300, RED), tk(.707, "70.7%"), tk(1, "100%"), tx(1.1, 300, "iron 300", ORANGE, "start", dx=6), tx(1.1, 715, "copper", BLUE, "start", dx=6), tx(.45, 380, "equal: best", RED, w="bold"))
plot("apdcl-2023-64", 420, 185, (45, 25, 310, 110), (0, 170, 0, 11), "f (Hz)", "size", *[(lambda X, Y, f=f, a=a, c=c: [vec(X(f), Y(0), X(f), Y(a), c, 3.2), T(X(f), Y(0) + 15, str(f), c, 13, w="bold"), T(X(f) + 12, Y(a), str(a), c, 12, "start")]) for f, a, c in ((25, 3, BLUE), (50, 1, BLUE), (150, 10, RED))], tx(100, 8, "highest: take × 2", RED))
rungs = [("TRAP", RED, "cannot be switched off"), ("RST 7.5", BLUE, "A"), ("RST 6.5", BLUE, "B"), ("RST 5.5", BLUE, "C"), ("INTR", GRAY, "last")]
fig("gate-1993-6-9", 380, 190, [[tbox(110, 8 + 35 * k, 210, 38 + 35 * k, [n], c, c, 13), T(222, 23 + 35 * k, t, c, 13, "start", "bold")] for k, (n, c, t) in enumerate(rungs)], vec(80, 178, 80, 12, GREEN, 2.6), T(70, 95, "priority", GREEN, 13, "end"))
fig("apdcl-2023-66", 420, 160, vec(20, 85, 180, 85, GRAY, 1.4), vec(130, 145, 130, 12, GRAY, 1.4), cross(70, 85), T(70, 106, "−2", RED, 14, w="bold"), T(160, 22, "s-plane", CC, 12), vec(192, 85, 232, 85, GREEN, 3), vec(260, 130, 410, 130, GRAY, 1.4), vec(260, 130, 260, 12, GRAY, 1.4), poly([(260 + 1.4 * k, 130 - 95 * math.exp(-k / 25)) for k in range(100)], BLUE, 2.8), T(252, 35, "1", BLUE, 13, "end"), T(312, 62, "e⁻²ᵗ", BLUE, 17, "start"), T(402, 146, "t", CC, 13))


# ---------------- likely mock questions, part 4 ----------------
rows4 = [("TRAP", "0024H", RED), ("RST 7.5", "003CH", BLUE), ("RST 3", "0018H", BLUE), ("INTR", "?  the device must tell", ORANGE)]
fig("gate-2000-1-4", 400, 165, [[tbox(30, 8 + 38 * k, 125, 38 + 38 * k, [n], c, c, 13), vec(130, 23 + 38 * k, 195, 23 + 38 * k, c, 2.4), T(205, 23 + 38 * k, a, c, 15, "start", "bold")] for k, (n, a, c) in enumerate(rows4)])
fig("forest-2025-80", 430, 150, vec(12, 110, 128, 110, GRAY, 1.3), poly([(40, 110), (40, 50), (95, 110)], BLUE, 2.8), T(65, 130, "x(t)", BLUE, 14), T(140, 80, "*", CC, 24), vec(152, 110, 262, 110, GRAY, 1.3), poly([(178, 110), (233, 50), (233, 110)], RED, 2.8), T(205, 130, "x(−t)", RED, 14), T(278, 80, "=", CC, 20), vec(292, 110, 425, 110, GRAY, 1.3),
    poly([(357 + s * 55 * u, 110 - 78 * (1 - 1.5 * u + .5 * u ** 3)) for s, us in ((-1, [1 - k / 30 for k in range(31)]), (1, [k / 30 for k in range(31)])) for u in us], GREEN, 2.8), dash(357, 20, 357, 116), T(357, 130, "same on both sides", GREEN, 13))
plot("aephe-2024-41", 420, 180, (50, 20, 300, 135), (0, 4, -1.3, 1.4), "t", "", area([(0, 0), (0, 1), (2, 1), (2, 0)], GREEN), pl([(0, 0), (0, 1), (4, 1)], BLUE), pl([(2, 0), (2, -1), (4, -1)], RED), tx(3.1, 1, "step up at 0", BLUE, dy=-13), tx(3.1, -1, "step down at t₀", RED, dy=14), tx(1, .5, "area A", GREEN, w="bold", size=15), tx(2, 0, "t₀", dx=-12, dy=13), tx(0, 1, "A/t₀", BLUE, "end", dx=-6))
at = [(60, 40), (130, 95), (190, 35), (255, 100), (320, 45), (370, 100)]
fig("gate1999-q1-4", 420, 160, [circle(x, y, 13, GRAY, GRAY) for x, y in at], [T(x, y, "+", GRAY, 15) for x, y in at], poly([(20, 70), (48, 58), (75, 90), (112, 82), (140, 50), (176, 55), (205, 85), (240, 80), (270, 50), (305, 62), (335, 92), (395, 68)], BLUE, 2.6), dot(395, 68, 6, BLUE), T(395, 50, "e⁻", BLUE, 14), vec(60, 135, 340, 135, GREEN, 2.6), T(200, 151, "slow drift: speed ÷ field = mobility", GREEN, 13))
def rays(n, inner, l1, l2, r1=24):
    fig(n, 400, 215, dcircle(200, 105, 88), circle(200, 105, r1, BLUE, BLUE), T(200, 105, inner, BLUE, 14, w="bold"), [vec(200 + (r1 + 2) * math.cos(a), 105 + (r1 + 2) * math.sin(a), 200 + 100 * math.cos(a), 105 + 100 * math.sin(a), RED, 2) for a in [k * pi / 4 + pi / 8 for k in range(8)]], T(305, 60, l1, GRAY, 13, "start"), T(305, 105, l2, RED, 13, "start"))
dcircle = lambda x, y, r: '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="1.8" stroke-dasharray="6 4"/>' % (x, y, r, GRAY)
rays("gate-2014-s3-q7", "Q", "sphere R", "8 lines, always")
rays("gate-2015-s1-q14", "", "sphere R", "same outflow", 8)
fig("gate2005-q17", 420, 145, T(110, 15, "base 500 MVA", CC, 13, w="bold"), T(320, 15, "base 100 MVA", CC, 13, w="bold"), T(110, 52, "M = 20", BLUE, 17), vec(160, 52, 262, 52, BLUE, 2.4), T(212, 38, "× 5", BLUE, 13), T(320, 52, "100", BLUE, 24, w="bold"), T(110, 100, "X = 2", RED, 17), vec(160, 100, 262, 100, RED, 2.4), T(212, 86, "÷ 5", RED, 13), T(320, 100, "0.4", RED, 15, w="bold"), T(212, 132, "MVA below: grows.  MVA on top: shrinks.", CC, 12))
st = [("before", "Z = 1", "S = 0", GRAY), ("clock edge", "Z takes S", "", ORANGE), ("after", "Z = 0", "S = 1", GREEN)]
fig("gate-2024-25", 420, 120, [[tbox(10 + 143 * k, 32, 122 + 143 * k, 98, [a, b] if b else [a], c, c, 15), T(66 + 143 * k, 18, n, c, 13, w="bold")] for k, (n, a, b, c) in enumerate(st)], vec(124, 65, 150, 65), vec(267, 65, 293, 65))
plot("aegcl-2023-100", 420, 165, (40, 20, 330, 105), (0, 5, 0, 1.4), "t", "", pl([(0, 0), (0, 1), (5, 1)], GRAY, 2, "6 4"), pl([(0, 0), (2, 0), (2, 1), (5, 1)], BLUE, 3), lambda X, Y: vec(X(.1), Y(.5), X(1.9), Y(.5), RED, 2.4), tx(1, .5, "later by τ", RED, dy=-13), tk(2, "τ"), tx(3.5, 1, "u(t − τ)", BLUE, dy=-14, size=15))
fig("gate1993-q6-18", 420, 140, vec(40, 35, 370, 35, RED, 3), T(200, 20, "field on the rotor: 1500 forward", RED, 13), vec(370, 75, 53, 75, BLUE, 3), T(200, 60, "rotor itself: 1440 backward", BLUE, 13), vec(40, 112, 68, 112, GREEN, 4), T(80, 112, "seen from the stator: only 60 rpm = slip speed", GREEN, 13, "start", "bold"))
def tr(x, y, k, c):
    return [rect(x, y, 40 * k, 40 * k, c, c, .2), rect(x + 11 * k, y + 9 * k, 18 * k, 22 * k, ORANGE, ORANGE, .35)]
fig("gate1992-q1-17", 420, 145, tr(35, 58, 1, BLUE), T(55, 118, "1 kVA", BLUE, 14, w="bold"), vec(95, 78, 135, 78), T(115, 62, "× 2", CC, 13), tr(150, 30, 2, BLUE), T(190, 130, "16 kVA", BLUE, 15, w="bold"), T(255, 45, "core area × 4", RED, 14, "start"), T(255, 70, "copper area × 4", ORANGE, 14, "start"), T(255, 98, "kVA: 4 × 4 = 16", GREEN, 15, "start", "bold"))
fig("gate-1999-1-2", 420, 170, [[circle(x, 85, r, c) for r in (28, 50)] for x, c in ((130, BLUE), (290, RED))], [[circle(x, 85, 9, c, c), dot(x, 85, 3, c)] for x, c in ((130, BLUE), (290, RED))], vec(203, 85, 203, 35, BLUE, 3), vec(217, 85, 217, 135, RED, 3), T(210, 18, "up", BLUE, 13), T(210, 150, "down", RED, 13), T(60, 85, "I", BLUE, 15), T(360, 85, "I", RED, 15))
fig("gate2006-q36", 420, 165, cline(40, 80, 390, 80, GRAY, 1.6, "6 4"), T(20, 80, "200 V", CC, 12), rect(100, 45, 60, 90, BLUE, BLUE), T(130, 32, "E = 204", BLUE, 14, w="bold"), T(130, 152, "generator", BLUE, 13), rect(260, 112, 60, 23, RED, RED), rect(260, 112, 60, 23, RED, RED), T(290, 98, "E = 196", RED, 14, w="bold"), T(290, 152, "motor", RED, 13), T(178, 62, "+4", GREEN, 14, "start", "bold"), T(338, 98, "−4", GREEN, 14, "start", "bold"))
fig("gate-2010-21", 420, 180, poly([(210, 30), (210, 100), (275, 65), (210, 30)], BLUE, 2.4), T(222, 48, "+", CC, 15), T(222, 83, "−", CC, 15), wire((120, 48), (210, 48)), T(112, 48, "2 V", RED, 15, "end", "bold"), wire((275, 65), (370, 65)), T(378, 65, "6 V", GREEN, 16, "start", "bold"), wire((210, 83), (180, 83), (180, 140), (215, 140)), resistor_h(215, 280, 140), wire((280, 140), (320, 140), (320, 65)), wire((180, 140), (150, 140)), resistor_h(90, 150, 140), wire((90, 140), (70, 140), (70, 150)), ground(70, 150), T(120, 122, "R: 2 V", CC, 13), T(248, 122, "2R: 4 V", CC, 13), dot(180, 140, 4, RED), T(180, 160, "2 V", RED, 14, w="bold"))
plot("gate1999-q1-6", 410, 190, (45, 20, 290, 130), (.4, .85, 0, 11), "V", "I", ln(lambda v: math.exp((v - .7) / .035) * 5, .4, .727, BLUE), ln(lambda v: math.exp((v - .6) / .04) * 5, .4, .63, RED), pl([(.4, 5), (.78, 5)], GRAY, 1.4, "5 4"), pt(.7, 5, BLUE), pt(.6, 5, RED), tk(.6, "0.60"), tk(.7, "0.70"), tx(.735, 9.5, "25 °C", BLUE, "start"), tx(.57, 9.5, "75 °C", RED, "end"), tx(.79, 5, "same I", CC, "start"))
fig("gate2004-q16", 420, 190, wire((40, 60), (40, 25), (90, 25)), battery(40, 82), T(66, 82, "10 V", CC, 13, "start"), wire((40, 104), (40, 165), (380, 165)), resistor_h(90, 170, 25), T(130, 45, "2.2 kΩ", CC, 12), wire((170, 25), (380, 25)), wire((230, 25), (230, 40)), resistor_v(230, 40, 85, RED), T(246, 62, "0.1 kΩ: 0.2 V", RED, 13, "start"), wire((230, 85), (230, 98)), battery(230, 115), T(256, 115, "3.3 V", BLUE, 13, "start"), wire((230, 135), (230, 165)), wire((380, 25), (380, 60)), resistor_v(380, 60, 125), wire((380, 125), (380, 165)), T(364, 140, "R₁: 3.5 V", CC, 13, "end"), vec(216, 45, 216, 80, GREEN, 2.4), T(208, 62, "2 mA", GREEN, 13, "end", "bold"))
fig("gate2016-s1-q10", 420, 130, cline(30, 40, 390, 40, CC, 2), [cline(30 + 15 * k, 32, 30 + 15 * k, 48, GRAY, 1.2) for k in range(25)], T(30, 18, "−40 °C", BLUE, 13), T(390, 18, "55 °C", RED, 13), T(210, 18, "950 steps of 0.1 °C", CC, 14, w="bold"), T(110, 90, "9 bits: 512, too few", RED, 14), T(310, 90, "10 bits: 1024, enough", GREEN, 14, w="bold"))
plot("gate2016-s2-q49", 400, 190, (60, 20, 280, 150), (-2, 3, -1.6, 2), "x₁", "x₂", pl([(-1.8, -.9), (3, 1.5)], BLUE, 1.6, "6 4"), pl([(-1, 1.4), (1.2, -1.6)], RED, 1.6, "6 4"), lambda X, Y: [vec(X(2.6), Y(1.3), X(1.3), Y(.65), BLUE, 3.4), dot(X(2.6), Y(1.3), 6, ORANGE)], tx(2.6, 1.3, "start: x(0) = α", ORANGE, "end", dx=-10, dy=-12), tx(3, 1.5, "line of α", BLUE, "start", dx=4), tx(-1, 1.4, "line of β", RED, "end", dx=-2, dy=-8))
fig("gate-2017-2-2", 400, 185, circle(200, 92, 62, GRAY, GRAY), [T(200 + 72 * math.cos(a), 92 + 72 * math.sin(a), "−", BLUE, 20, w="bold") for a in [k * pi / 7 for k in range(14)]], T(200, 84, "inside:", CC, 13), T(200, 102, "no field", CC, 13))
fig("gate-2014-s1-14", 420, 165, circle(95, 82, 68, GRAY, GRAY), circle(95, 82, 26, ORANGE, ORANGE), T(95, 82, "+", RED, 20), T(95, 38, "insulation", CC, 12), [T(95 + 74 * math.cos(a), 82 + 74 * math.sin(a), "−", BLUE, 16) for a in [k * pi / 4 for k in range(8)]], T(200, 45, "high εr", RED, 15, "start", "bold"), T(200, 75, "bigger capacitance", CC, 14, "start"), T(200, 100, "more charging current", CC, 14, "start"), T(200, 125, "more heat in the insulation", CC, 14, "start"))
fig("gate-2002-1-5", 420, 175, circle(200, 88, 66, BLUE, BLUE), [[dot(x, y, 5, RED), vec(x, y, x + 20 * math.cos(a), y + 20 * math.sin(a), RED, 2)] for x, y, a in ((175, 70, -2.4), (222, 74, -.6), (205, 112, 1.4), (178, 105, 2.7))], [vec(200 + 70 * math.cos(a), 88 + 70 * math.sin(a), 200 + 96 * math.cos(a), 88 + 96 * math.sin(a), GREEN, 2.6) for a in [k * pi / 4 + pi / 8 for k in range(8)]], T(305, 60, "out: the flux", GREEN, 13, "start"), T(100, 88, "taps inside", RED, 13, "end"))
fig("gate1993-q6-13", 420, 165, '<ellipse cx="200" cy="100" rx="110" ry="38" fill="%s" fill-opacity=".14" stroke="%s" stroke-width="2.6"/>' % (BLUE, BLUE), [vec(x, 122, x, 28, RED, 2.4) for x in (130, 165, 200, 235, 270)], vec(196, 138, 212, 138, BLUE, 3), T(200, 154, "walk with A", BLUE, 13), T(290, 36, "flux of B", RED, 14, "start", "bold"))
fig("gate2003-q82", 420, 170, vec(40, 135, 260, 135, BLUE, 3), vec(260, 135, 260, 25, RED, 3), vec(40, 135, 258, 27, PURPLE, 2.8), T(150, 153, "secondary: 500 AT", BLUE, 13), T(270, 82, "magnetising: 250 AT", RED, 13, "start"), T(130, 66, "primary: 559 AT", PURPLE, 14, "end", "bold"))
fig("gate2026-q40", 430, 190, vec(15, 110, 180, 110, GRAY, 1.3), vec(95, 180, 95, 15, GRAY, 1.3), rect(16, 60, 158, 118, None, GREEN), cline(16, 60, 174, 60, BLUE, 2.8), T(178, 124, "R", CC, 12), T(106, 14, "X", CC, 12), T(140, 48, "X = 1", BLUE, 13), T(50, 150, "works", GREEN, 13, w="bold"), vec(190, 95, 235, 95, ORANGE, 2.6), T(212, 80, "1/Z", ORANGE, 13), rect(255, 22, 160, 156, None, GREEN), circle(335, 125, 38, RED, RED), vec(250, 87, 424, 87, GRAY, 1.3), vec(335, 180, 335, 15, GRAY, 1.3), T(424, 101, "G", CC, 12), T(346, 14, "B", CC, 12), T(335, 130, "no trip", RED, 12), T(292, 45, "works", GREEN, 13, w="bold"))


# ---------------- likely mock questions, part 5 ----------------
sat = lambda u: 1.5 * math.tanh(u) + .03 * u
plot("gate2000-q1-9", 420, 190, (50, 20, 310, 125), (0, 5, 0, 1.9), "magnetising current", "flux", ln(sat, 0, 5), area([(3, 0), (3, sat(3)), (4.4, sat(4.4)), (4.4, 0)], ORANGE, .2), pl([(0, sat(3)), (3, sat(3))], RED, 1.4, "5 4"), pl([(0, sat(4.4)), (4.4, sat(4.4))], RED, 1.4, "5 4"), tx(3.7, .6, "input swings", ORANGE), tx(1.6, 1.78, "flux hardly moves", RED), tx(1.25, .75, "knee", CC, "start"))
def coil(x, y, n, c, h=26, dx=12):
    return poly([(x + dx * k / 12 + 5 * math.sin(2 * pi * k / 12), y - h / 2 * math.cos(2 * pi * k / 12)) for k in range(12 * n + 1)], c, 2.4)
fig("gate1994-q4-4", 420, 140, coil(40, 60, 4, BLUE), coil(200, 60, 8, BLUE), vec(20, 60, 112, 60, RED, 2.4), vec(180, 60, 320, 60, RED, 5), T(66, 105, "N turns", BLUE, 14), T(66, 125, "L", CC, 15, w="bold"), T(250, 105, "2N turns: flux × 2, catchers × 2", BLUE, 13), T(250, 125, "4L", CC, 16, w="bold"))
fig("gate1993-q6-1", 420, 150, T(105, 18, "battery 5 V", ORANGE, 14, w="bold"), wire((20, 60), (80, 60)), cap_h(85, 60, BLUE), wire((90, 60), (185, 60)), vec(28, 40, 62, 40, RED, 2.4), cross(85, 40), T(105, 100, "capacitor full:", CC, 13), T(105, 118, "current 0", RED, 14, w="bold"), T(320, 18, "10 sin t", BLUE, 14, w="bold"), vec(255, 120, 325, 120, GREEN, 3), vec(325, 120, 325, 50, RED, 3), vec(255, 120, 323, 52, PURPLE, 2.6), T(290, 136, "R = 1", GREEN, 13), T(334, 85, "2 − 1 = 1", RED, 13, "start"), T(275, 78, "√2, 45°", PURPLE, 13, "end"))
fig("apgcl-2023-5", 400, 175, vec(110, 140, 220, 140, ORANGE, 3), vec(220, 140, 220, 18, BLUE, 3), vec(110, 140, 218, 20, PURPLE, 2.8), T(165, 158, "dc: 10", ORANGE, 14, w="bold"), T(230, 80, "ac: 20/√2 = 14.14", BLUE, 14, "start", "bold"), T(150, 72, "17.32", PURPLE, 15, "end", "bold"))
humps = lambda t: max(math.cos(t * pi / 180 - k * pi / 3) for k in range(-1, 8))
plot("jmapgcl-2023-87", 420, 170, (45, 20, 330, 105), (0, 360, 0, 1.15), "", "output", ln(humps, 0, 360, BLUE, 2.8, None, 361), tx(180, .5, "1   2   3   4   5   6", RED, size=17, w="bold"), tk(0, "0"), tk(360, "20 ms"), tx(180, .22, "6 × 50 = 300 Hz", CC))
fig("apgcl-2023-46", 420, 145, tbox(12, 20, 112, 80, ["1 slack", "0 unknown"], GRAY, GRAY, 13), tbox(140, 20, 260, 80, ["9 PV", "angle: 1 each"], BLUE, BLUE, 13), tbox(288, 20, 412, 80, ["90 PQ", "|V| and angle: 2 each"], ORANGE, ORANGE, 12), T(62, 102, "0", GRAY, 16, w="bold"), T(200, 102, "9", BLUE, 16, w="bold"), T(350, 102, "180", ORANGE, 16, w="bold"), T(210, 130, "together 189", CC, 15, w="bold"))
fig("gate1992-q1-9", 420, 135, poly([(150, 20), (150, 110), (240, 65), (150, 20)], BLUE, 2.4), T(180, 65, "× 100 000", BLUE, 12), T(162, 40, "+", CC, 14), T(162, 90, "−", CC, 14), wire((100, 40), (150, 40)), wire((100, 90), (150, 90)), wire((240, 65), (300, 65)), T(310, 65, "5 V", GREEN, 17, "start", "bold"), vec(105, 58, 105, 44, RED, 2), vec(105, 72, 105, 86, RED, 2), T(92, 65, "0.05 mV", RED, 14, "end", "bold"))
def sw(o, soft):
    v = [(o, 40), (o + 60, 40), (o + 100, 110), (o + 170, 110)] if not soft else [(o, 40), (o + 30, 40), (o + 65, 110), (o + 170, 110)]
    i = [(o, 110), (o + 60, 110), (o + 100, 40), (o + 170, 40)] if not soft else [(o, 110), (o + 85, 110), (o + 125, 40), (o + 170, 40)]
    return [poly(v, BLUE, 2.6), poly(i, RED, 2.6), [] if soft else '<polygon points="%s" fill="%s" fill-opacity=".35"/>' % (" ".join("%d,%d" % p for p in [(o + 60, 110), (o + 80, 75), (o + 100, 110)]), ORANGE)]
fig("gate1999-q1-23", 420, 155, sw(20, 0), sw(230, 1), T(105, 16, "hard: overlap = heat", ORANGE, 13, w="bold"), T(315, 16, "soft: no overlap", GREEN, 13, w="bold"), T(30, 30, "v", BLUE, 14), T(185, 30, "i", RED, 14), T(238, 30, "v", BLUE, 14), T(395, 30, "i", RED, 14), T(210, 140, "one switching moment", CC, 12))
plot("gate2016-s2-q4", 410, 185, (45, 20, 300, 125), (0, 24, 0, 15), "t", "y", ln(lambda t: 54 * (math.exp(-t / 6) - math.exp(-t / 3)), 0, 24), pt(0, 0, GREEN), tx(1, 1.4, "starts at 0", GREEN, "start", dx=16), tx(9, 13, "54(e^(−t/6) − e^(−t/3))", BLUE, "start", dy=-4))
fig("gate-2001-1-23", 420, 150, rect(10, 30, 130, 85, BLUE, BLUE), T(75, 62, "control", BLUE, 14, w="bold"), T(75, 84, "5 V, chips", BLUE, 13), poly([(145, 72), (152, 72), (152, 52), (166, 52), (166, 72), (173, 72)], RED, 2.4), coil(190, 72, 1, CC, 40), cline(208, 40, 208, 105, GRAY, 2), cline(214, 40, 214, 105, GRAY, 2), coil(224, 72, 1, CC, 40), poly([(243, 72), (250, 72), (250, 52), (264, 52), (264, 72), (271, 72)], RED, 2.4), rect(280, 30, 130, 85, ORANGE, ORANGE), T(345, 62, "thyristor", ORANGE, 14, w="bold"), T(345, 84, "400 V or more", ORANGE, 13), T(210, 132, "no wire across, only the field", CC, 13))
fig("gate-1998-1-25", 420, 130, rect(40, 25, 330, 28, GREEN, GREEN), T(205, 39, "tc: reverse voltage given by the circuit", GREEN, 13, w="bold"), rect(40, 65, 200, 28, RED, RED), T(140, 79, "tq: needed by the SCR", RED, 13, w="bold"), rect(240, 65, 130, 28, GRAY, "none"), T(305, 79, "safety margin", CC, 13), vec(40, 112, 385, 112, GRAY, 1.4), T(395, 112, "t", CC, 13, "start"))
fig("gate1997-q1-23", 420, 125, circle(70, 62, 42, BLUE, BLUE), T(70, 55, "400", BLUE, 19, w="bold"), T(70, 75, "MJ", BLUE, 14), vec(122, 62, 205, 62, RED, 3), T(163, 44, "100 MVA", RED, 14, w="bold"), box(255, 62, 84, 46, "load", ORANGE, 15), T(312, 62, "lasts 4 s", GREEN, 16, "start", "bold"))
eta = lambda x: x / (x + .0068 + .0136 * x * x) * 100
plot("gate-1998-1-8", 420, 190, (50, 20, 310, 125), (0, 1.3, 95.5, 98.5), "load", "efficiency", ln(eta, .165, 1.3), pl([(0, 98), (1.3, 98)], GRAY, 1.4, "5 4"), pt(.5, 98, RED), pt(1, 98, RED), pt(.707, eta(.707), GREEN), pl([(.707, 95.5), (.707, eta(.707))], GREEN, 1.3, "4 3"), tk(.5, "50%", base=95.5), tk(.707, "71%", base=95.5), tk(1, "100%", base=95.5), tx(.707, eta(.707), "top: losses equal", GREEN, dy=-14), tx(0, 98, "98", a="end", dx=-6))
fig("apgcl-2023-33", 420, 150, T(110, 18, "main wave: turned by 36°", BLUE, 13, w="bold"), vec(20, 100, 105, 100, BLUE, 3), vec(105, 100, 105 + 85 * math.cos(math.radians(36)), 100 - 85 * math.sin(math.radians(36)), BLUE, 3), dash(20, 100, 174, 50, GREEN), T(110, 128, "sum: 95% of 2E", GREEN, 13), T(325, 18, "5th: turned by 180°", RED, 13, w="bold"), vec(270, 82, 375, 82, RED, 3), vec(375, 98, 270, 98, RED, 3), T(325, 128, "sum: 0", GREEN, 14, w="bold"))
def nand(x, y, c=BLUE):
    return ['<path d="M%s %s h18 a16 16 0 0 1 0 32 h-18 z" fill="%s" fill-opacity=".12" stroke="%s" stroke-width="2"/>' % (x, y - 16, c, c), circle(x + 38, y, 4, c)]
fig("gate-2009-13", 420, 145, nand(80, 45), wire((30, 45), (62, 45), (62, 37), (80, 37)), wire((62, 45), (62, 53), (80, 53)), wire((122, 45), (170, 45)), T(20, 45, "A", CC, 14), T(180, 45, "NOT A", RED, 15, "start", "bold"), nand(80, 105), wire((30, 97), (80, 97)), wire((30, 113), (80, 113)), wire((122, 105), (150, 105), (150, 97), (170, 97)), wire((150, 105), (150, 113), (170, 113)), nand(170, 105), wire((212, 105), (250, 105)), T(20, 97, "A", CC, 14), T(20, 113, "B", CC, 14), T(258, 105, "A AND B", RED, 15, "start", "bold"))
sq6 = [(k / 40, 36 * (k / 40) ** 2) for k in range(41)]
plot("apgcl-2023-10", 420, 185, (45, 25, 300, 115), (0, 2.05, 0, 42), "", "i²", area([(0, 0)] + sq6 + [(1, 0)], BLUE), area([(1, 0), (1, 36), (2, 36), (2, 0)], ORANGE), pl(sq6 + [(2, 36), (2, 0)]), pl([(0, 24), (2.05, 24)], GREEN, 2, "6 4"), tx(2.05, 24, "mean 24", GREEN, "start", dx=6, w="bold"), tx(.62, 5, "mean 12", BLUE), tx(1.5, 12, "36", ORANGE, size=15, w="bold"), tk(1, "T/2"), tk(2, "T"), tx(0, 36, "36", a="end", dx=-6))
fig("gate1992-q1-18", 420, 185, vec(150, 155, 360, 155, GREEN, 3.4), T(290, 173, "resultant flux (fixed by the grid)", GREEN, 13), vec(150, 155, 330, 45, BLUE, 3.4), T(338, 38, "rotor mmf", BLUE, 14, "start", "bold"), arc(150, 155, 70, 0, 31, RED, 2.4), T(236, 132, "δ", RED, 18, w="bold"), dash(330, 45, 360, 155, ORANGE), T(354, 90, "stator", ORANGE, 12, "start"))
r5 = math.sqrt(5)
fig("apgcl-2023-58", 420, 200, vec(40, 100, 330, 100, GRAY, 1.3), vec(270, 192, 270, 8, GRAY, 1.3), poly([(270 + 32 * r5 * math.cos(math.radians(a)), 100 - 32 * r5 * math.sin(math.radians(a))) for a in range(117, 244)], BLUE, 2.8), cline(50, 100, 270, 100, BLUE, 2.8), cross(238, 36), cross(238, 164), circle(270, 100, 6, GREEN), dot(270 - 32 * r5, 100, 6, RED), T(186, 120, "−√5", RED, 15, "end", "bold"), T(228, 24, "−1 + j2", CC, 12, "end"), T(228, 178, "−1 − j2", CC, 12, "end"), T(284, 86, "zero", GREEN, 12, "start"))
plot("jmapgcl-2023-96", 400, 185, (55, 20, 280, 125), (0, 1400, 0, 140), "speed (r.p.m.)", "E (V)", pl([(0, 0), (1350, 135)]), pl([(1000, 0), (1000, 100), (0, 100)], GRAY, 1.3, "4 3"), pl([(1200, 0), (1200, 120), (0, 120)], RED, 1.3, "4 3"), pt(1000, 100, BLUE), pt(1200, 120, RED), tk(1000, "1000"), tk(1200, "1200"), tx(0, 100, "100", a="end", dx=-6), tx(0, 120, "120", RED, "end", dx=-6))
vals = [[1, 0, 0, 1], [1, 1, 1, 1]]
fig("gate2016-s2-q1", 380, 170, [[T(135 + 55 * c, 22, h, CC, 13) for c, h in enumerate(("00", "01", "11", "10"))], [T(90, 55 + 50 * r, "A = %d" % r, CC, 13, "end") for r in (0, 1)]], [[rect(110 + 55 * c, 32 + 50 * r, 50, 45, GRAY), T(135 + 55 * c, 55 + 50 * r, str(vals[r][c]), CC, 17, w="bold")] for r in (0, 1) for c in range(4)], '<rect x="104" y="80" width="228" height="50" rx="14" fill="none" stroke="%s" stroke-width="2.8"/>' % BLUE, T(340, 105, "A", BLUE, 17, "start", "bold"), ['<rect x="%s" y="27" width="50" height="110" rx="14" fill="none" stroke="%s" stroke-width="2.8" stroke-dasharray="7 4"/>' % (x, RED) for x in (110, 275)], T(218, 156, "outer columns together: C = 0", RED, 13, w="bold"))
def star(o, y, r, order, c, w_=2.8):
    return [[vec(o, y, o + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a)), c, w_), T(o + (r + 11) * math.cos(math.radians(a)), y - (r + 11) * math.sin(math.radians(a)), n, c, 13)] for a, n in zip((90, -30, 210), order)]
fig("gate1996-q1-21", 420, 165, vec(65, 85, 65, 22, CC, 2.8), vec(65, 85, 128, 108, CC, 2.8), vec(65, 85, 26, 118, CC, 2.8), T(65, 12, "unbalanced", CC, 12), T(150, 80, "=", CC, 20), star(220, 80, 46, "RYB", BLUE), T(285, 80, "+", CC, 20), star(350, 80, 22, "RBY", RED, 2.4), T(220, 145, "forward: drives", BLUE, 13, w="bold"), T(350, 145, "backward: heats", RED, 13, w="bold"))
def opf(o, t, capt, c, low):
    fb = [wire((o + 40, 95), (o + 40, 30), (o + 60, 30))]
    return [T(o + 95, 14, t, c, 13, w="bold"), poly([(o + 75, 62), (o + 75, 118), (o + 130, 90), (o + 75, 62)], BLUE, 2.2), wire((o, 80), (o + 75, 80)), wire((o + 40, 80), (o + 40, 38), (o + 60, 38)), wire((o + 110, 38), (o + 150, 38), (o + 150, 90)), wire((o + 130, 90), (o + 170, 90)), [resistor_h(o + 60, o + 110, 38), T(o + 85, 56, "R₂", CC, 12)] if low else cline(o + 60, 38, o + 110, 38, RED, 3.4), T(o + 95, 140, capt, c, 13)]
fig("gate2016-s2-q2", 420, 155, opf(15, "slow signal", "passes: gain R₂/R₁", GREEN, 1), opf(225, "fast signal", "C is a wire: gain 0", RED, 0))
def astab():
    v, t, out, cap_ = 1, 0, [], []
    vc = -.5
    for k in range(4):
        for j in range(25):
            u = j / 24 * math.log(3)
            cap_.append((t + u, v + (vc - v) * math.exp(-u)))
        out += [(t, v), (t + math.log(3), v)]
        t += math.log(3); vc = .5 * v; v = -v
    return out, cap_
o_, c_ = astab()
plot("gate2001-q2-19", 420, 195, (55, 20, 310, 150), (0, 4.6, -1.25, 1.25), "", "", pl(o_, GRAY, 2), pl(c_, BLUE, 2.8), pl([(0, .5), (4.5, .5)], RED, 1.2, "5 4"), pl([(0, -.5), (4.5, -.5)], RED, 1.2, "5 4"), tx(0, .5, "V/2", RED, "end", dx=-6), tx(0, -.5, "−V/2", RED, "end", dx=-6), tx(0, 1, "V", GRAY, "end", dx=-6), lambda X, Y: [vec(X(0) + 3, Y(-1.15), X(2 * math.log(3)), Y(-1.15), GREEN, 2.2), T(X(math.log(3)) - 30, Y(-1.15) - 11, "T", GREEN, 14, w="bold")])
plot("gate2005-q29", 420, 185, (50, 20, 320, 115), (0, 240, 0, 1.2), "", "", *[ln(lambda t, k=k: max(0, math.cos((t - 60 * k) * pi / 180)), 0, 240, GRAY, 1.3) for k in range(5)], ln(humps, 0, 240, BLUE, 3.2, None, 241), pl([(0, 1), (240, 1)], RED, 1.4, "5 4"), tx(0, 1, "566 V", RED, "end", dx=-4), tx(120, .45, "load sees the highest line voltage", BLUE), tx(120, 1.13, "400√2", RED, w="bold"))
fig("gate-2018-14", 420, 150, nand(90, 40), nand(90, 110), wire((40, 32), (90, 32)), wire((40, 48), (90, 48)), wire((40, 102), (90, 102)), wire((40, 118), (90, 118)), [T(30, y, n, CC, 14) for y, n in ((32, "A"), (48, "B"), (102, "C"), (118, "D"))], wire((132, 40), (190, 40), (190, 67), (230, 67)), wire((132, 110), (190, 110), (190, 83), (230, 83)), nand(230, 75, RED), wire((272, 75), (310, 75)), T(320, 75, "AB + CD", RED, 16, "start", "bold"), T(142, 24, "NOT(AB)", BLUE, 12, "start"), T(142, 128, "NOT(CD)", BLUE, 12, "start"))
plot("gate-2013-15", 400, 190, (55, 20, 270, 140), (-.3, 1.4, -20, 45), "", "dB", pl([(-.3, 44), (1.3, -20)]), pt(0, 32, RED), pt(1, -8, RED), pl([(0, 32), (1, 32), (1, -8)], GRAY, 1.4, "5 4"), tx(1, 14, "−40 dB", RED, "start", dx=8, w="bold"), tx(0, 32, "32", RED, "end", dx=-10, dy=8), tx(1, -8, "−8", RED, "end", dx=-10, dy=6), tx(.5, 32, "one decade", CC, dy=-11), tx(0, 0, "1", dx=-9, dy=13, size=12), tx(1.13, 0, "10", dy=-10, size=12))
fig("jmaegcl-2023-38", 420, 120, vec(15, 60, 135, 60, BLUE, 1.8), T(75, 40, "5.25 A", BLUE, 14), T(75, 82, "11 kV", CC, 13), circle(170, 60, 30, BLUE), circle(206, 60, 30, RED), T(188, 108, "100 kVA", CC, 13, w="bold"), vec(242, 60, 400, 60, RED, 6), T(315, 36, "131 A", RED, 17, w="bold"), T(315, 84, "440 V", CC, 13))
def em(o, capon, c, t1, t2):
    return [T(o + 75, 14, t1, c, 13, w="bold"), wire((o + 60, 25), (o + 60, 50)), dot(o + 60, 50, 4), wire((o + 60, 50), (o + 60, 58)), resistor_v(o + 60, 58, 108), wire((o + 60, 108), (o + 60, 122)), ground(o + 60, 122), T(o + 44, 82, "RE", CC, 13, "end"), [wire((o + 60, 50), (o + 115, 50), (o + 115, 78)), cap_v(o + 115, 83, BLUE), wire((o + 115, 88), (o + 115, 116), (o + 60, 116)), vec(o + 66, 40, o + 110, 40, GREEN, 2.6), vec(o + 130, 58, o + 130, 104, GREEN, 2.6)] if capon else vec(o + 76, 56, o + 76, 112, RED, 3), T(o + 75, 152, t2, c, 13)]
fig("gate2001-q1-18", 420, 165, em(20, 1, GREEN, "with the capacitor", "signal goes round RE: big gain"), em(230, 0, RED, "without", "signal through RE: small gain"))


# ---------------- likely mock questions, part 6 ----------------
fig("gate-2011-24", 400, 120, T(30, 60, "X", BLUE, 17, w="bold"), wire((44, 60), (70, 60), (70, 35), (240, 35)), wire((70, 60), (70, 85), (110, 85)), poly([(110, 70), (110, 100), (138, 85), (110, 70)], RED, 2.2), circle(143, 85, 4, RED), wire((148, 85), (240, 85)), T(190, 22, "X", BLUE, 14), T(190, 102, "not X", RED, 14), box(280, 60, 80, 72, ["different?", "always"], GREEN, 13), wire((320, 60), (350, 60)), T(362, 60, "1", GREEN, 20, w="bold"))
plot("apgcl-2023-12", 420, 190, (45, 20, 300, 135), (0, 7.3, 0, 5), "n", "aⁿ", *[(lambda X, Y, a=a, c=c, o=o: [[[cline(X(k) + o, Y(0), X(k) + o, Y(a ** k), c, 2.4), dot(X(k) + o, Y(a ** k), 3, c)] for k in range(7)]]) for a, c, o in ((.6, GREEN, -6), (1, ORANGE, 0), (1.3, RED, 6))], tx(6.3, 4.6, "1.3 grows", RED, "start", dx=12), tx(6.3, 1.15, "1 stays", ORANGE, "start", dx=12), tx(6.3, .3, "0.6 dies", GREEN, "start", dx=12))
def cyc():
    out, sgn = [], 1
    for k in range(361):
        th = k * 2
        want = math.sin(math.radians(k))
        v = max(abs(math.sin(math.radians(k * 8))) * (.35 + .65 * abs(want)), 0) * (1 if want >= 0 else -1)
        out.append((k, v))
    return out
plot("gate1994-q4-18", 420, 175, (30, 15, 360, 145), (0, 360, -1.15, 1.15), "", "", pl(cyc(), BLUE, 2), ln(lambda t: math.sin(math.radians(t)) * .98, 0, 360, RED, 2.8), tx(90, 1.07, "slow wave wanted", RED, "start", dx=30), tx(270, .55, "pieces of the fast 50 Hz wave", BLUE))
fig("gate-2014-s2-9", 380, 165, vec(110, 135, 230, 135, BLUE, 3), vec(230, 135, 230, 45, RED, 3), vec(110, 135, 228, 47, PURPLE, 2.8), T(170, 153, "4", BLUE, 15, w="bold"), T(243, 90, "j3", RED, 15, "start", "bold"), T(160, 80, "5", PURPLE, 17, "end", "bold"))
fig("jmapgcl-2023-47", 420, 130, rect(20, 42, 90, 34, RED, RED), T(42, 59, "S", RED, 16, w="bold"), T(92, 59, "N", RED, 16, w="bold"), vec(118, 59, 172, 59, GREEN, 3.4), coil(190, 59, 6, BLUE, 62), T(146, 40, "faster", GREEN, 13), T(226, 14, "more turns", BLUE, 13), T(65, 94, "stronger", RED, 13), T(345, 59, "more volts", ORANGE, 15, w="bold"))
fig("gate-2011-48", 420, 160, *[[rect(150, 18 + 34 * k, 18 * v, 22, c, c, .3), T(140, 29 + 34 * k, n, c, 13, "end"), T(158 + 18 * v, 29 + 34 * k, t, c, 13, "start", "bold")] for k, (n, v, t, c) in enumerate((("50 Hz", 10, "10 A: works", GREEN), ("150 Hz", 5, "5 A: only heat", RED), ("250 Hz", 2, "2 A: only heat", RED)))], rect(150, 122, 18 * 11.36, 22, PURPLE, PURPLE, .3), T(140, 133, "together", PURPLE, 13, "end"), T(160 + 18 * 11.36, 133, "11.36 A", PURPLE, 13, "start", "bold"))
def rx(o, cx_, cy_, r, c, t):
    return [vec(o - 88, 95, o + 92, 95, GRAY, 1.3), vec(o, 180, o, 14, GRAY, 1.3), circle(cx_, cy_, r, c, c), T(o + 90, 109, "R", CC, 12), T(o + 12, 14, "X", CC, 12), T(o, 192, t, c, 13, w="bold"), dot(o + 26, 58, 5, GREEN), T(o + 34, 52, "front", GREEN, 12, "start"), dot(o - 26, 132, 5, ORANGE), T(o - 34, 140, "behind", ORANGE, 12, "end")]
fig("gate-2004-15", 430, 202, rx(105, 105, 95, 58, BLUE, "impedance: sees both"), rx(320, 344, 61, 41.6, RED, "mho: only the front"))
plot("gate1992-q1-10", 420, 190, (50, 20, 320, 120), (0, 6, 0, 1.25), "", "gain", ln(lambda u: 1 / math.sqrt(1 + 10 ** (2 * (1.5 - u))) / math.sqrt(1 + 10 ** (2 * (u - 4.5))), 0, 6), area([(0, 0), (0, 1.1), (1.5, 1.1), (1.5, 0)], ORANGE), area([(4.5, 0), (4.5, 1.1), (6, 1.1), (6, 0)], RED), tk(1.5, "fL"), tk(4.5, "fH"), tx(.75, 1.18, "coupling, bypass", ORANGE, size=12, dx=8), tx(5.25, 1.18, "inside the BJT", RED, size=12), lambda X, Y: T(X(3), Y(0) + 34, "frequency (log)", CC, 12))
fig("gate-2012-8", 400, 200, '<path d="M200 12 a88 88 0 1 0 .1 0 z M200 80 a20 20 0 1 1 -.1 0 z" fill="%s" fill-opacity=".2" fill-rule="evenodd"/>' % GREEN, circle(200, 100, 88, RED), circle(200, 100, 20, BLUE), dcircle(200, 100, 13), vec(95, 100, 312, 100, GRAY, 1.2), vec(200, 195, 200, 5, GRAY, 1.2), T(296, 114, "3", RED, 15, "start", "bold"), T(224, 114, "½", BLUE, 15, "start", "bold"), T(200, 52, "ROC", GREEN, 16, w="bold"))
fig("gate1994-q1-9", 420, 150, T(20, 40, "ac", BLUE, 16, "start", "bold"), circle(75, 40, 20, BLUE, BLUE), circle(365, 40, 20, BLUE, BLUE), cline(95, 40, 345, 40, BLUE, 2.4), T(220, 24, "must turn in step, angle δ, reactance X", BLUE, 13), T(20, 108, "dc", RED, 16, "start", "bold"), circle(75, 108, 20, RED, RED), circle(365, 108, 20, RED, RED), box(128, 108, 44, 34, "~/=", GRAY, 14), box(312, 108, 44, 34, "=/~", GRAY, 14), cline(95, 108, 106, 108), cline(334, 108, 345, 108), cline(150, 108, 290, 108, RED, 3), T(220, 92, "free, set by control", RED, 13))
def npn(x, y, c, flip=1):
    return [cline(x, y - 18, x, y + 18, c, 3), cline(x, y - 7, x + 24 * flip, y - 26, c, 2.2), vec(x, y + 7, x + 24 * flip, y + 26, c, 2.2)]
fig("gate1998-q1-22", 420, 175, npn(170, 95, BLUE, -1), npn(250, 95, RED, 1), wire((170, 95), (250, 95)), wire((146, 121), (146, 150), (274, 150), (274, 121)), ground(210, 150), wire((146, 69), (146, 52)), resistor_v(146, 10, 52), wire((146, 60), (210, 60), (210, 95)), dot(146, 60, 3.5), dot(210, 95, 3.5), wire((274, 69), (274, 20)), T(128, 32, "R", CC, 14, "end"), vec(126, 60, 126, 92, BLUE, 2.4), T(118, 78, "I₁", BLUE, 15, "end"), vec(296, 25, 296, 62, RED, 2.4), T(306, 44, "I₂ = I₁", RED, 15, "start", "bold"), T(345, 98, "same VBE", CC, 13))
fig("gate2016-s1-q7", 400, 175, vec(120, 150, 200, 150, BLUE, 3), vec(200, 150, 200, 12, RED, 3), vec(120, 150, 198, 14, PURPLE, 2.8), arc(120, 150, 28, 0, 60, GREEN, 2.2), T(158, 134, "60°", GREEN, 14, w="bold"), T(160, 166, "1", BLUE, 15), T(211, 82, "ω = √3", RED, 15, "start", "bold"), T(280, 130, "3 × 60° = 180°", CC, 14, "start"))
plot("gate-2017-1-6", 410, 185, (60, 20, 290, 130), (0, 8, -190, 20), "", "phase", ln(lambda w_: -2 * math.degrees(math.atan(w_)), 0, 8), pl([(0, -180), (8, -180)], RED, 1.6, "6 4"), pt(0, 0, GREEN), tx(0, -180, "−180°", RED, "end", dx=-6), tx(0, 0, "0", GREEN, "end", dx=-10), pt(1, -90, ORANGE), tx(1, -90, "ω = 1: −90°", ORANGE, "start", dx=10), tx(8, 0, "ω", dy=14))
fig("gate2005-q27", 420, 145, poly([(30 + 14 * (k // 2 + k % 2), 120 - 8 * (k // 2)) for k in range(25)], BLUE, 2.4), T(118, 132, "one step: 14 mV", CC, 13), dash(30, 24, 210, 24), T(218, 24, "3.5 V", RED, 15, "start", "bold"), T(300, 72, "3500 ÷ 14 = 250 steps", CC, 14), T(300, 98, "8 bits = 256 steps", GREEN, 15, w="bold"))
plot("aephe-2024-69", 420, 190, (30, 10, 200, 75), (0, 360, -1.1, 1.1), "", "", ln(lambda t: math.sin(math.radians(t)), 0, 360, RED), lambda X, Y: [T(X(360) + 14, Y(0) - 12, "slip rings: ac", RED, 14, "start", "bold"), vec(X(0), 165, X(360) + 14, 165, GRAY, 1.3), poly([(X(t), 165 - 48 * abs(math.sin(math.radians(t)))) for t in range(0, 361, 4)], GREEN, 2.8), T(X(360) + 14, 145, "commutator: dc", GREEN, 14, "start", "bold")])
fig("gate2002-q1-17", 420, 190, circle(200, 45, 15, BLUE, BLUE), cline(30, 165, 390, 165, CC, 3), rect(30, 166, 360, 12, None, GRAY, .3), [['<path d="M%.1f %.1f Q%.1f %.1f %.1f 163" fill="none" stroke="%s" stroke-width="1.8"/>' % (200 + 15 * math.sin(a), 45 + 15 * math.cos(a), 200 + 15 * math.sin(a) + b, 45 + 15 * math.cos(a) + 40, xx, RED)] for a, b, xx in ((-1.9, -75, 60), (-1.2, -55, 100), (-.7, -32, 138), (-.33, -14, 170), (0, 0, 200), (.33, 14, 230), (.7, 32, 262), (1.2, 55, 300), (1.9, 75, 340))], vec(290, 40, 222, 60, ORANGE, 2.4), T(330, 26, "crowded: strongest", ORANGE, 13))
fig("jephe-2025-2", 420, 130, rect(40, 25, 160, 26, BLUE, BLUE, .25), rect(200, 25, 160, 26, RED, RED, .25), T(120, 38, "σ₁, length l", BLUE, 14), T(280, 38, "σ₂, length l", RED, 14), T(200, 68, "=", CC, 20), rect(40, 85, 320, 26, GREEN, GREEN, .25), T(200, 98, "σ, length 2l", GREEN, 14, w="bold"))
fig("jephe-2025-57", 420, 165, [[cline(60, 20 + 20 * k, 320, 20 + 20 * k, CC, 1.6), [circle(85 + 28 * j, 20 + 20 * k, 7, BLUE, BLUE) for j in range(9) if j != 5], T(225, 20 + 20 * k, "...", CC, 14)] for k in range(6)], cline(60, 20, 60, 120), cline(320, 20, 320, 120), T(190, 145, "one row: 50 conductors × 5 V = 250 V", RED, 14, w="bold"), T(332, 70, "6 rows", GREEN, 14, "start", "bold"))
blk = [(0, 0), (30, 0), (30, 1), (150, 1), (150, 0), (210, 0), (210, -1), (330, -1), (330, 0), (360, 0)]
plot("gate-2008-62", 420, 185, (45, 15, 300, 150), (0, 360, -1.3, 1.3), "", "", pl(blk, BLUE, 2.8), ln(lambda t: 1.103 * math.sin(math.radians(t)), 0, 360, RED, 2.4, "6 4"), tx(0, 1, "10 A", BLUE, "end", dx=-6), tx(362, .85, "sine part:", RED, "start"), tx(362, .6, "7.8 A rms", RED, "start"), tx(90, .5, "120°", BLUE, w="bold"))
fig("gate1994-q1-7", 420, 130, rect(30, 30, 240, 26, BLUE, "none"), rect(30, 30, 180, 26, BLUE, BLUE, .35), T(282, 43, "200 kVA: carries 150", BLUE, 13, "start"), rect(30, 78, 120, 26, RED, "none"), rect(30, 78, 90, 26, RED, RED, .35), T(162, 91, "100 kVA: carries 75", RED, 13, "start"), T(120, 43, "75%", BLUE, 14, w="bold"), T(75, 91, "75%", RED, 14, w="bold"))
plot("gate1994-q4-3", 400, 185, (50, 20, 290, 125), (-4, 4, 0, 1.25), "", "", pl([(-1.3, 1), (1.3, 1)], BLUE, 3.2), ln(lambda r: 1.3 / r, 1.3, 4), ln(lambda r: -1.3 / r, -4, -1.3), area([(-1.3, 0), (-1.3, 1), (1.3, 1), (1.3, 0)], ORANGE), tx(.65, 1, "V everywhere", BLUE, dy=-13, w="bold"), tx(-.65, .45, "hollow", ORANGE), tx(2.9, .7, "outside", CC, "start", dx=-12), tk(-1.3, "wall"), tk(1.3, "wall"))
fig("gate1995-q2-19", 400, 150, poly([(150, 35), (150, 115), (235, 75), (150, 35)], BLUE, 2.4), T(164, 55, "+", CC, 15), T(164, 95, "−", CC, 15), wire((80, 55), (150, 55)), wire((235, 75), (320, 75)), wire((280, 75), (280, 135), (115, 135), (115, 95), (150, 95)), dot(280, 75, 4), T(330, 75, "V₀", RED, 17, "start", "bold"), T(100, 40, "V₀", RED, 15, w="bold"), T(100, 95, "V₀", RED, 15, w="bold"))
plot("gate-2026-29", 400, 180, (50, 20, 280, 120), (-2, 2, -12, 45), "", "dB", pl([(-2, 40), (0, 0), (2, 0)], BLUE, 3.2), pt(0, 0, RED), tx(-1.1, 27, "integrator: −20", BLUE, "start", dx=6), tx(1, 0, "zero: flat, gain 1", GREEN, dy=-14), tx(0, 0, "ω₀", RED, dx=14, dy=15))
fig("eiped-2024-58", 430, 150, cline(20, 100, 240, 100, CC, 2.4), cline(240, 100, 415, 100, ORANGE, 8), T(110, 122, "line 400 Ω", CC, 13), T(325, 124, "cable 40 Ω", ORANGE, 13), rect(30, 30, 80, 70, BLUE, BLUE), vec(114, 45, 160, 45, BLUE, 2.6), T(70, 18, "100 kV comes", BLUE, 13), rect(270, 87, 70, 13, GREEN, GREEN, .4), vec(345, 86, 390, 86, GREEN, 2.6), T(325, 68, "18.18 kV goes in", GREEN, 13, w="bold"), dot(240, 100, 5, RED), T(210, 142, "81.8 kV is thrown back", RED, 13))
fig("gate2001-q1-24", 420, 150, box(75, 60, 110, 56, ["converter 1", "α₁ = 60°"], BLUE, 13), box(345, 60, 110, 56, ["converter 2", "α₂ = 120°"], RED, 13), circle(210, 60, 26, GREEN, GREEN), T(210, 60, "M", GREEN, 17, w="bold"), cline(130, 60, 184, 60), cline(236, 60, 290, 60), T(75, 108, "cos = +0.5", BLUE, 14), T(345, 108, "cos = −0.5", RED, 14), T(210, 132, "60° + 120° = 180°", CC, 15, w="bold"))
plot("apdcl-2023-18", 420, 175, (30, 15, 310, 140), (0, 400, -1.1, 1.1), "", "", ln(lambda t: math.sin(math.radians(t)), 0, 400, GRAY, 1.6, "5 4"), ln(lambda t: math.sin(math.radians(t)), 40, 180, BLUE, 3.2), pl([(40, 0), (40, .643)], BLUE, 3.2), area([(40, 0)] + [(t, math.sin(math.radians(t))) for t in range(40, 181, 4)], BLUE), pt(180, 0, RED), tx(180, 0, "current zero: off", RED, "start", dx=8, dy=-12, w="bold"), tx(110, .4, "conducting", BLUE), tx(40, 0, "gate pulse", GREEN, dy=14, dx=6))
plot("aegcl-2023-76", 420, 175, (50, 20, 290, 115), (0, 360, 0, 1.15), "", "", area([(t, abs(math.sin(math.radians(t)))) for t in range(0, 361, 5)], BLUE), ln(lambda t: abs(math.sin(math.radians(t))), 0, 360), pl([(0, 2 / pi), (360, 2 / pi)], RED, 2.4, "6 4"), tx(360, 2 / pi, "207 V", RED, "start", dx=6, w="bold", size=15), tx(0, 1, "325", BLUE, "end", dx=-6), tk(180, "180°"), tk(360, "360°"))
fig("gate1999-q1-17", 420, 150, T(20, 38, "ac", BLUE, 15, "start", "bold"), wire((55, 38), (80, 38)), resistor_h(80, 130, 38), wire((130, 38), (150, 38)), [arc(158 + 14 * k, 38, 7, 0, 180, BLUE, 2.2) for k in range(5)], wire((221, 38), (380, 38)), wire((290, 38), (290, 50)), cap_v(290, 55, BLUE), wire((290, 60), (290, 70)), ground(290, 70), T(105, 18, "R", CC, 13), T(186, 18, "L", BLUE, 13), T(306, 56, "C", BLUE, 13, "start"), T(20, 118, "dc", RED, 15, "start", "bold"), wire((55, 118), (80, 118)), resistor_h(80, 130, 118), cline(130, 118, 380, 118, RED, 3), T(105, 98, "R", CC, 13), T(250, 138, "only R is left", RED, 14, w="bold"))
plot("gate-2022-17", 420, 195, (60, 20, 280, 140), (-2, 2, -190, 100), "", "phase", ln(lambda u: -math.degrees(math.atan(10 ** u)), -2, 2, BLUE, 2.2, "6 4"), ln(lambda u: -2 * math.degrees(math.atan(10 ** u)), -2, 2, RED, 3), ln(lambda u: math.degrees(math.atan(10 ** u)), -2, 2, GRAY, 1.8, "3 3"), tx(2, -90, "pole", BLUE, "start", dx=6), tx(2, -178, "with RHP zero", RED, "start", dx=6, size=12), tx(2, 88, "LHP zero", GRAY, "start", dx=6), tx(-2, -180, "−180°", RED, "end", dx=-4), tx(-2, 0, "0", a="end", dx=-6))
fig("gate2004-q77", 400, 165, vec(110, 140, 220, 140, BLUE, 3), vec(220, 140, 220, 32, RED, 3), vec(110, 140, 218, 34, PURPLE, 2.8), arc(110, 140, 32, 0, 45, GREEN, 2.2), T(156, 124, "45°", GREEN, 14, w="bold"), T(165, 156, "1", BLUE, 15), T(231, 86, "aω = 1", RED, 15, "start", "bold"), T(150, 78, "√2", PURPLE, 16, "end", "bold"))
fig("gate2016-s1-q6", 400, 165, vec(60, 145, 60, 30, RED, 3), T(60, 16, "j2: 90°", RED, 14), vec(150, 145, 262, 33, BLUE, 3), dash(150, 145, 262, 145), arc(150, 145, 30, 0, 45, GREEN, 2), T(196, 130, "45°", GREEN, 13), T(270, 40, "2 + j2: 45°", BLUE, 14, "start"), T(330, 110, "90° − 45°", CC, 14), T(330, 130, "= +45°", GREEN, 16, w="bold"))
fig("uto-2025-12", 400, 175, dot(200, 88, 7, ORANGE), vec(70, 88, 190, 88, BLUE, 2.8), vec(200, 20, 200, 78, BLUE, 2.8), vec(210, 88, 330, 88, RED, 2.8), vec(200, 98, 200, 158, GREEN, 3.2), T(125, 72, "2 + j5 in", BLUE, 14), T(212, 38, "2 in", BLUE, 14, "start"), T(275, 72, "3 + j4 out", RED, 14), T(212, 138, "I = 1 + j1 out", GREEN, 15, "start", "bold"))
plot("jmaegcl-2023-36", 400, 185, (60, 20, 270, 125), (0, 1.15, 195, 250), "load", "V", ln(lambda x: 240 - 14 * x - 6 * x * x, 0, 1.1), pl([(0, 240), (1.1, 240)], GRAY, 1.5, "5 4"), pt(0, 240, GREEN), pt(1, 220, RED), pl([(1, 195), (1, 220)], GRAY, 1.3, "4 3"), tk(1, "full load", base=195), tx(0, 240, "240", GREEN, "end", dx=-9), tx(1, 220, "220", RED, "start", dx=10), lambda X, Y: [vec(X(.94), Y(239), X(.94), Y(222), ORANGE, 2.2), T(X(.94) - 8, Y(231), "20 V", ORANGE, 13, "end")])
fig("uto-2025-99", 420, 150, T(105, 16, "shunt", GREEN, 14, w="bold"), box(105, 60, 120, 40, ["field across", "the battery"], GREEN, 12), T(105, 105, "current turns back:", CC, 12), T(105, 126, "field keeps its way, safe", GREEN, 13, w="bold"), T(315, 16, "series", RED, 14, w="bold"), box(315, 60, 120, 40, ["field in the", "main current"], RED, 12), T(315, 105, "current turns back:", CC, 12), T(315, 126, "field turns too: danger", RED, 13, w="bold"))
fig("jmaegcl-2023-42", 420, 165, rect(40, 25, 120, 100, BLUE, BLUE), rect(70, 52, 60, 46, BLUE, "none"), rect(34, 55, 42, 40, ORANGE, ORANGE, .4), rect(124, 55, 42, 40, RED, RED, .4), T(100, 145, "closed iron: little leaks", BLUE, 13), circle(310, 75, 58, BLUE, BLUE), circle(310, 75, 40, ORANGE), circle(310, 75, 33, RED, RED), T(310, 75, "rotor", RED, 13), vec(395, 30, 351, 62, ORANGE, 2.2), T(398, 20, "air gap", ORANGE, 13, "end"), T(310, 151, "much more leaks", BLUE, 13))
fig("gate1996-q1-28", 420, 140, box(105, 60, 180, 70, ["SCR, GTO, triac, BJT", "a current flows in"], RED, 13), box(315, 60, 180, 70, ["MOSFET, IGBT", "a voltage is enough"], GREEN, 13), T(105, 14, "current", RED, 15, w="bold"), T(315, 14, "voltage", GREEN, 15, w="bold"), T(315, 118, "glass layer under the gate", CC, 13))


# ---------------- part 5: likely electrical, items 236 to 275 ----------------
plot("gate2001-q2-15", 420, 180, (45, 20, 300, 120), (0, 2.4, 0, 2.15), "", "h(t)", area([(0, 0)] + [(k / 20, (2 + k / 20) * math.exp(-3 * k / 20)) for k in range(49)] + [(2.4, 0)], BLUE), ln(lambda t: (2 + t) * math.exp(-3 * t), 0, 2.4), tx(.25, 1.75, "answer to one sharp kick", BLUE, "start"), tx(.6, 1.05, "h(t) = (2 + t) e^(−3t)", CC, "start", 14), tx(2.4, 0, "t", dy=14))
plot("gate2005-q20", 420, 200, (50, 20, 290, 140), (0, 10, 0, 10), "", "cost", pl([(0, 1.5), (10, 9.5)], RED, 2.8), pl([(0, 4), (10, 7.2)], BLUE, 2.8), pt(5.2, 5.66, GREEN), pl([(5.2, 0), (5.2, 5.66)], GRAY, 1.3, "4 3"), tx(10, 9.5, "ac", RED, "start", 14, "bold", dx=6), tx(10, 7.2, "dc", BLUE, "start", 14, "bold", dx=6), tx(.2, 6.3, "starts higher:", BLUE, "start", 12), tx(.2, 5.5, "two converters", BLUE, "start", 12), tk(5.2, "break-even"), tx(8, 0, "distance", dy=15))
fig("gate-2013-13", 430, 170, T(30, 60, "input", BLUE, 13), vec(50, 60, 92, 60), summer(103, 60), T(103, 60, "−", RED, 16), vec(113, 60, 160, 60), box(205, 60, 90, 44, "A₀", BLUE, 16), vec(250, 60, 390, 60), T(405, 60, "v", CC, 14), box(205, 130, 70, 32, "k", RED, 15), wire((330, 60), (330, 130)), vec(330, 130, 240, 130, RED), wire((170, 130), (103, 130)), vec(103, 130, 103, 71, RED), T(103, 26, "in series: Z in ↑", GREEN, 13, w="bold"), T(345, 98, "taps voltage:", GREEN, 13, "start", "bold"), T(345, 115, "Z out ↓", GREEN, 13, "start", "bold"))
fig("gate-2009-12", 430, 185, poly([(130, 25), (130, 95), (205, 60), (130, 25)], BLUE, 2.4), T(143, 42, "+", CC, 15), T(143, 80, "−", CC, 15), wire((40, 42), (130, 42)), T(28, 42, "v", CC, 14), wire((205, 60), (330, 60)), T(342, 60, "v₀", CC, 14, "start"), dot(280, 60, 4), resistor_v(280, 60, 112), resistor_v(280, 112, 165), ground(280, 165), T(296, 88, "2 k", CC, 12, "start"), T(296, 140, "1 k", CC, 12, "start"), dot(280, 112, 4), wire((280, 112), (100, 112), (100, 80), (130, 80)), T(190, 127, "returns a voltage", GREEN, 13), T(335, 105, "taps the", RED, 13, "start"), T(335, 122, "voltage", RED, 13, "start"))
fig("gate-2018-10", 400, 220, cline(40, 120, 330, 120, CC, 3), T(338, 120, "z = 0", CC, 13, "start"), circle(180, 40, 12, RED, RED), T(180, 40, "+", CC, 15), T(200, 40, "+1 nC at 0.2", RED, 13, "start"), circle(180, 200, 12, BLUE), T(180, 200, "−", CC, 15), T(200, 200, "image −1 nC at −0.2", BLUE, 13, "start"), dot(180, 80, 5, GREEN), T(196, 74, "point at 0.1", GREEN, 13, "start"), vec(164, 82, 164, 116, RED, 3), vec(150, 82, 150, 98, BLUE, 3), T(142, 90, "both down", CC, 13, "end"))
plot("gate1996-q1-22", 420, 200, (45, 20, 300, 130), (0, 1, 0, 1.1), "speed", "torque", *[ln(lambda n, k=k: k * 2 / ((1.0001 - n) / .2 + .2 / (1.0001 - n)), 0, 1, c) for k, c in ((1, BLUE), (.81, RED))], tx(.8, 1, "100% V: peak 1", BLUE, dy=-9), tx(.45, .35, "90% V: peak 0.81", RED, dy=8))
plot("apdcl-2023-19", 430, 190, (30, 20, 330, 145), (20, 190, -.15, 1.15), "", "", *[ln(lambda t, d=d: math.sin(math.radians(t - d)), a, b, c, 2.2, "5 4") for d, a, b, c in ((-30, 20, 150, BLUE), (60, 60, 190, RED))], pl([(20, math.sin(math.radians(50)))] + [(t, math.sin(math.radians(t + 30))) for t in range(20, 121, 4)] + [(t, .5 * (math.sin(math.radians(t + 30)) + math.sin(math.radians(t - 60)))) for t in range(120, 146, 2)] + [(t, math.sin(math.radians(t - 60))) for t in range(146, 191, 4)], GREEN, 3.4), area([(120, -.1), (120, 1.1), (145, 1.1), (145, -.1)], ORANGE), tx(132, 1.12, "overlap", ORANGE, w="bold", dy=-8), tx(50, .75, "phase R", BLUE), tx(184, .62, "phase Y", RED), tx(150, .52, "half way between", GREEN, "start", 12, dy=14, dx=0))
fig("gate-2011-49", 420, 165, *[[T(110, 30 + 34 * k, n, c, 14, "end", "bold"), rect(125, 18 + 34 * k, v, 24, c, c, .3), T(135 + v, 30 + 34 * k, t, c, 13, "start")] for k, (n, v, t, c) in enumerate((("50 Hz: 10 A", 130, "voltage is here: 500 W", GREEN), ("150 Hz: 5 A", 65, "no voltage: 0 W", RED), ("250 Hz: 2 A", 26, "no voltage: 0 W", RED)))], T(210, 140, "power needs voltage and current of the same frequency", CC, 13))
plot("aephe-2024-51", 420, 175, (50, 20, 290, 120), (0, 3, 0, 240), "", "V", pl([(0, 218), (.5, 218), (.5, 0), (1, 0), (1, 218), (1.5, 218), (1.5, 0), (2, 0), (2, 218), (2.5, 218), (2.5, 0), (3, 0)], BLUE, 2.8), pl([(0, 109), (3, 109)], GREEN, 2.2, "6 4"), tx(3, 109, "109", GREEN, "start", 14, "bold", dx=6), tx(0, 218, "218", BLUE, "end", dx=-6), tk(1, "1 ms"), tk(2, "2 ms"))
fig("gate2015-s1-q64", 430, 160, [[T(22, 45 + 0, "X", CC, 15), vec(34, 45, 72, 45), summer(83, 45), T(83, 45, "−", RED, 15), vec(93, 45, 130, 45), T(112, 30, "E", GREEN, 15, w="bold"), box(200, 25, 60, 30, "G₁", BLUE, 14), box(200, 68, 60, 30, "G₂", BLUE, 14), wire((130, 45), (145, 45)), wire((145, 25), (145, 68)), wire((145, 25), (170, 25)), wire((145, 68), (170, 68)), wire((230, 25), (270, 25)), wire((230, 68), (270, 68)), wire((270, 25), (270, 34)), wire((270, 68), (270, 56)), summer(270, 45), vec(280, 45, 380, 45), T(395, 45, "Y", CC, 15)]], box(200, 122, 60, 30, "H", RED, 14), wire((330, 45), (330, 122)), vec(330, 122, 230, 122, RED), wire((170, 122), (83, 122)), vec(83, 122, 83, 56, RED))
fig("jmaegcl-2023-43", 420, 175, [cline(110, 80, *pol(110, 80, 55, a), BLUE, 4) for a in (90, 210, 330)], dot(110, 80, 5), [[dash(*pol(110, 80, 55, a), 250, y)] for a, y in ((90, 25), (330, 100), (210, 140))], [rect(250, y - 9, 30, 18, ORANGE, ORANGE, .35) for y in (25, 100, 140)], [[wire((280, y), (310, y)), resistor_h(310, 370, y)] for y in (25, 100, 140)], wire((370, 25), (390, 25), (390, 140), (370, 140)), wire((370, 100), (390, 100)), T(265, 62, "slip rings", ORANGE, 13), T(340, 162, "extra resistance", CC, 13), T(110, 160, "rotor winding in star", BLUE, 13, w="bold"))
fig("uto-2025-26", 420, 160, [[rect(40 + 26 * k, 25, 12, 100, None, GRAY, .5) for k in range(6)], cline(72, 25, 72, 125, RED, 5), T(110, 145, "bar straight: locks", RED, 13, w="bold")], [[rect(240 + 26 * k, 25, 12, 100, None, GRAY, .5) for k in range(6)], cline(292, 25, 318, 125, GREEN, 5), T(310, 145, "bar slanted: smooth", GREEN, 13, w="bold")], T(110, 12, "stator teeth and slots", GRAY, 12), T(310, 12, "one slot pitch across", GRAY, 12))
fig("gate1994-q1-2", 420, 170, wire((40, 25), (160, 25)), wire((40, 145), (160, 145)), resistor_v(100, 25, 75), T(84, 50, "R", CC, 14, "end"), wire((100, 75), (100, 96)), wire((100, 124), (100, 145)), coil(76, 110, 4, BLUE, 26), T(66, 110, "L", BLUE, 14, "end"), wire((160, 25), (160, 80)), cap_v(160, 85, BLUE), wire((160, 90), (160, 145)), T(178, 85, "C", BLUE, 14, "start"), vec(130, 45, 130, 128, RED, 2.6), T(210, 50, "the current goes round inside,", RED, 13, "start"), T(210, 70, "the source gives very little", RED, 13, "start"), T(210, 105, "R of the coil: 10 Ω", CC, 13, "start"), T(210, 125, "seen from outside: 1000 Ω", GREEN, 13, "start", "bold"))
plot("apgcl-2023-54", 420, 180, (45, 20, 300, 125), (0, 1.2, 0, 1.6), "", "", ln(lambda t: 1 - math.exp(-3 * t) * (math.cos(9.54 * t) + .3145 * math.sin(9.54 * t)), 0, 1.2, GRAY, 1.8, "5 4"), ln(lambda t: 1 - math.exp(-10 * t) * (1 + 10 * t), 0, 1.2, GREEN, 3.2), ln(lambda t: 1 - (1.0774 * math.exp(-2.68 * t) - .0774 * math.exp(-37.3 * t)), 0, 1.2, ORANGE, 1.8, "5 4"), tx(.36, 1.45, "ζ = 0.3 swings", GRAY, "start"), tx(1.2, 1, "ζ = 1", GREEN, "start", 14, "bold", dx=6), tx(.62, .66, "ζ = 2 slow", ORANGE, "start", dy=8), tk(.5, "0.5 s"), tk(1, "1 s"))
fig("apgcl-2023-95", 400, 160, rect(60, 40, 230, 12, None, RED, .7), rect(60, 100, 230, 12, None, BLUE, .7), rect(60, 52, 230, 48, None, ORANGE, .18), [vec(85 + 36 * k, 54, 85 + 36 * k, 98, GRAY, 1.8) for k in range(6)], T(175, 26, "+ + + + + + + +", RED, 14), T(175, 128, "− − − − − − − −", BLUE, 14), T(302, 76, "E at most 50 kV/cm", ORANGE, 13, "start") if False else T(175, 148, "E can go up to 50 kV/cm, then the plastic breaks", CC, 13), T(302, 46, "Q = εEA", RED, 14, "start", "bold"))
fig("gate1993-q6-2", 420, 185, wire((40, 60), (40, 30), (70, 30)), resistor_h(70, 130, 30), T(100, 13, "10 Ω", CC, 13), wire((130, 30), (290, 30)), wire((40, 100), (40, 160), (290, 160)), circle(40, 80, 19), T(40, 80, "~", CC, 18), cline(190, 30, 190, 160, GREEN, 4), T(178, 80, "4 H and 1 F", GREEN, 13, "end"), T(178, 98, "at 0.5 rad/s: a wire", GREEN, 13, "end", "bold"), wire((290, 30), (290, 90)), cap_v(290, 95, BLUE), wire((290, 100), (290, 160)), T(310, 90, "1 F: gets", BLUE, 13, "start"), T(310, 107, "no voltage", BLUE, 13, "start"))
fig("gate1993-q6-23", 420, 130, rect(30, 45, 80, 40, RED, RED, .4), T(70, 65, "90 °C", RED, 14, w="bold"), T(70, 104, "body", CC, 13), wire((110, 65), (170, 65)), resistor_h(170, 250, 65), wire((250, 65), (310, 65)), T(210, 42, "thermal resistance", ORANGE, 13), rect(310, 45, 80, 40, BLUE, BLUE, .3), T(350, 65, "40 °C", BLUE, 14, w="bold"), T(350, 104, "air", CC, 13), vec(185, 92, 240, 92, RED, 3), T(212, 112, "heat 25 W", RED, 13))
fig("gate2004-q8", 420, 165, vec(110, 30, 330, 30, CC, 2.6), T(340, 30, "V", CC, 14, "start"), vec(110, 30, 230, 120, BLUE, 2.8), T(150, 92, "main winding", BLUE, 13, "end"), vec(230, 120, 262, 60, GREEN, 2.8), T(256, 105, "capacitor winding", GREEN, 13, "start"), vec(110, 30, 260, 59, RED, 3), T(275, 58, "total: nearly in step with V", RED, 13, "start") if False else T(230, 148, "total (red) comes close to V: high power factor", RED, 13))
fig("gate2006-q12", 430, 150, circle(45, 60, 20, GRAY), T(45, 60, "ac", CC, 13), cline(65, 60, 110, 60), box(140, 60, 56, 44, "~/=", BLUE, 15), cline(168, 60, 262, 60, RED, 3.4), T(215, 44, "dc line", RED, 13), box(290, 60, 56, 44, "=/~", BLUE, 15), cline(318, 60, 365, 60), circle(385, 60, 20, GRAY), T(385, 60, "ac", CC, 13), vec(70, 90, 112, 90, ORANGE, 3.4), T(91, 110, "Q in", ORANGE, 14, w="bold"), vec(362, 90, 320, 90, ORANGE, 3.4), T(341, 110, "Q in", ORANGE, 14, w="bold"), T(215, 135, "real power goes →, reactive power goes into both", CC, 13))
plot("gate2009-q27", 400, 180, (50, 20, 270, 120), (0, 5, 0, 1), "", "", ln(lambda t: .75 * (1 - math.exp(-1.5 * t) * (math.cos(2.398 * t) + .6255 * math.sin(2.398 * t))), 0, 5), pl([(0, .75), (5, .75)], RED, 1.6, "5 4"), tx(0, .75, "0.75", RED, "end", dx=-6, w="bold"), tx(3.4, .5, "read only the end value", CC), tx(5, 0, "t", dy=14))
fig("uto-2025-93", 420, 120, coil(110, 55, 9, BLUE, 60, 13), rect(95, 38, 145, 34, None, GRAY, .3), vec(70, 90, 105, 90, RED, 2.6), T(60, 90, "0.1 A", RED, 14, "end"), T(170, 108, "2000 turns", BLUE, 13), T(270, 45, "each turn gives 0.1", CC, 13, "start"), T(270, 68, "all together: 200", GREEN, 14, "start", "bold"))
plot("gate2007-q80", 410, 185, (50, 20, 280, 130), (0, 1.3, 0, 1.3), "", "", ln(lambda t: 1 - math.exp(-5 * t) * (math.cos(8.66 * t) + .577 * math.sin(8.66 * t)), 0, 1.3), pl([(0, 1), (1.3, 1)], GRAY, 1.5, "5 4"), pt(.363, 1.163), tx(.363, 1.163, "16% too high", RED, "start", 14, "bold", dx=12, dy=-6), tx(0, 1, "wanted", GRAY, "end", 12, dx=-4), tk(.363, "0.36 ms", RED))
fig("jmaegcl-2023-54", 420, 165, *[[circle(60, 32 + 50 * k, 18, BLUE), T(60, 32 + 50 * k, "~", CC, 17), cline(78, 32 + 50 * k, 150, 32 + 50 * k), rect(150, 16 + 50 * k, 110, 32, c, c, .2), T(205, 32 + 50 * k, n, c, 13), T(280, 32 + 50 * k, t, c, 14, "start", "bold")] for k, (n, t, c) in enumerate((("heaters", "pf 1", GREEN), ("motors", "pf 0.8 lagging", RED), ("capacitors", "leading", BLUE)))])
w3 = lambda a: [(t, max(math.sin(math.radians((t % 120) + (30 + a if t % 120 < 0 else 0))), 0)) for t in range(0, 361, 3)]
def semi(al):
    ph = lambda t, k: math.sin(math.radians(t - 120 * k))
    out = []
    for t in range(0, 361, 2):
        # upper group fires al after the natural point (30 deg), lower group are diodes: most negative phase
        u = int(((t - 30 - al) % 360) // 120)
        out.append((t, max(ph(t, u) - min(ph(t, k) for k in range(3)), 0)))
    return out
fig("eiped-2024-70", 430, 185, *[[T(30, 24 + 88 * j, n, c, 13, "start", "bold"), cline(30, 84 + 88 * j, 400, 84 + 88 * j, GRAY, 1.2), poly([(30 + t * 370 / 360, 84 + 88 * j - 27 * v) for t, v in semi(al)], c, 2.6)] for j, (al, n, c) in enumerate(((30, "α = 30°: six pieces in a cycle", BLUE), (90, "α = 90°: three humps, with gaps", RED)))])
fig("gate-2004-32", 430, 185, wire((60, 70), (60, 30), (120, 30)), wire((60, 104), (60, 160), (360, 160)), battery(60, 87), T(35, 87, "E", RED, 16, "end", "bold"), dot(120, 30, 4), T(120, 14, "P", CC, 14), resistor_h(130, 200, 30), wire((120, 30), (130, 30)), T(165, 50, "6 Ω", CC, 13), vec(140, 12, 190, 12, BLUE, 2.4), T(202, 12, "2 A", BLUE, 13, "start"), wire((200, 30), (290, 30)), dot(240, 30, 5, GREEN), T(240, 14, "18 V", GREEN, 14, w="bold") if False else T(252, 16, "18 V", GREEN, 14, "start", "bold"), wire((240, 30), (240, 50)), resistor_v(240, 50, 120), wire((240, 120), (240, 160)), T(224, 85, "6 Ω", CC, 13, "end"), vec(258, 60, 258, 112, RED, 2.6), T(266, 86, "3 A", RED, 13, "start"), resistor_h(290, 350, 30), T(320, 50, "10 Ω", CC, 13), wire((350, 30), (360, 30), (360, 70)), loop_src(360, 87), wire((360, 104), (360, 160)), T(385, 87, "1 A", BLUE, 13, "start"))
plot("gate-2012-11", 420, 165, (30, 20, 330, 110), (0, 450, -1.15, 1.15), "", "", ln(lambda t: math.sin(math.radians(t)), 0, 450), ln(lambda t: math.cos(math.radians(t)), 0, 450, RED), pl([(0, 1), (0, 1.12), (90, 1.12), (90, 1)], GREEN, 1.8), tx(45, 1.15, "90°", GREEN, dy=-8, w="bold"), tx(150, .68, "sine", BLUE, "start"), tx(240, .45, "cosine", RED, "end", dx=60, dy=-22))
plot("jephe-2025-58", 420, 185, (50, 20, 290, 130), (0, 1.05, 0, 2.3), "", "torque", pl([(0, 1.5), (1, 0)], BLUE, 2.8), pl([(0, .3), (1.05, .3)], GREEN, 1.8, "6 4"), pl([(0, 1.9), (1.05, 1.9)], RED, 1.8, "6 4"), area([(0, .3), (0, 1.5), (.8, .3)], GREEN), tx(.27, .72, "left over: speeds up", GREEN, size=12), tx(1.05, .3, "light load", GREEN, "start", dx=6), tx(1.05, 1.9, "heavy load", RED, "start", dx=6), tx(.5, 2.08, "motor cannot reach it: stands still", RED, size=12, dy=-6), tx(.9, 0, "speed", dy=15), tx(0, 1.5, "motor", BLUE, "end", dx=-6))
fig("gate1995-q1-7", 420, 185, vec(210, 110, 390, 110, GREEN, 3.4), T(300, 128, "travels along +x", GREEN, 13), vec(210, 110, 210, 22, RED, 3.2), T(198, 28, "E along y", RED, 14, "end", "bold"), vec(210, 110, 148, 165, BLUE, 3.2), T(138, 160, "H along z", BLUE, 14, "end", "bold"), arc(210, 110, 40, 92, 220, PURPLE, 2), T(150, 86, "E → H", PURPLE, 13, "end"), T(60, 105, "", CC))
fig("jephe-2025-54", 420, 150, *[[arc(o, 180, 150, 60, 120, GRAY, 5), arc(o, 180, 150 - g, 60, 120, BLUE, 5), T(o, 12, t, c, 13, w="bold"), T(o, 140, u, c, 13)] for o, g, t, u, c in ((110, 14, "small gap, about 1 mm", "little field current", GREEN), (310, 46, "wide gap", "much field current", RED))])
fig("jmapgcl-2023-56", 430, 160, T(20, 66, "230 V", BLUE, 14, "start", "bold"), wire((70, 26), (105, 26)), wire((70, 106), (105, 106)), [cline(105, 26 + 8 * k, 140, 26 + 8 * k, BLUE, 2.2) for k in range(11)], rect(118, 14, 60, 104, GRAY, GRAY, .25), [cline(160, 45 + 20 * k, 195, 45 + 20 * k, RED, 7) for k in range(3)], wire((195, 45), (330, 45), (330, 58)), wire((195, 85), (240, 85), (240, 118), (390, 118)), rect(300, 110, 90, 10, None, GRAY, .8), vec(330, 58, 330, 88, CC, 3), circle(330, 100, 9, ORANGE, ORANGE), T(350, 92, "arc", ORANGE, 14, "start", "bold"), T(290, 26, "about 25 V, 200 A", RED, 14, w="bold"), T(85, 142, "many thin turns", BLUE, 13), T(210, 142, "few thick turns", RED, 13))
plot("forest-2025-10", 420, 175, (30, 20, 330, 120), (0, 360, -1.35, 1.35), "", "", ln(lambda t: math.sin(math.radians(t)), 0, 360, BLUE, 2.4), ln(lambda t: .35 * math.sin(math.radians(t)) + .95 * math.sin(math.radians(t)) ** 9, 0, 360, RED, 2.8), tx(90, 1.3, "current: peaky", RED, "start", dx=16, w="bold"), tx(165, .72, "flux: smooth", BLUE, "start", dx=6), tx(100, -.7, "same cycle length: still f", CC))
fig("aegcl-2023-21", 420, 175, *[[vec(o, 40, o + 55, 40, GREEN, 2.8), vec(o, 40, o, 40 + d, BLUE, 2.8), vec(o, 40, o + 54, 40 + d, RED, 3), dash(o + 55, 40, o + 55, 40 + d), dash(o, 40 + d, o + 55, 40 + d), T(o + 28, 24, "losses", GREEN, 12), T(o - 8, 44 + d / 2, "makes flux", BLUE, 12, "end"), T(o + 63, yy, t, RED, 13, "start", "bold"), T(o + 28, 162, n, CC, 14, w="bold")] for o, d, t, n, yy in ((90, 68, "nearer to V", "B: small gap", 56), (290, 104, "far from V", "A: big gap", 92))])
fig("jmaegcl-2023-52", 420, 175, [cline(110, 88, *pol(110, 88, 62, a), BLUE, 4) for a in (90, 210, 330)], dot(110, 88, 5), wire((110, 88), (30, 88)), ground(30, 88), T(38, 75, "earth", CC, 12), dash(*pol(110, 88, 66, 90), *pol(110, 88, 66, 330), RED), T(172, 50, "11 kV", RED, 14, "start", "bold"), T(100, 55, "6.35", BLUE, 13, "end"), poly([(320, 26), (374, 119), (266, 119), (320, 26)], GRAY, 3.4), arc(320, 90, 17, -40, 250, ORANGE, 2.4), T(320, 90, "3f", ORANGE, 12), T(320, 145, "delta: 11 kV on each winding,", GRAY, 13), T(320, 161, "3rd harmonic goes round", ORANGE, 13), T(110, 150, "star: less insulation", BLUE, 13, w="bold"))
fig("jephe-2025-63", 420, 160, *[[circle(o, 70, 40, GRAY), coil(o - 24, 70, 4, BLUE, 30), wire((o - 24, 55), (o - 24, 20), (o - 10, 20)), wire((o + 24, 55), (o + 24, 20), (o + 10, 20)), x, T(o, 132, t, c, 13, w="bold"), T(o, 149, u, c, 12)] for o, x, t, u, c in ((110, poly([(100, 20), (107, 13), (111, 26), (120, 20)], RED, 2.6), "open: thousands of volts", "insulation breaks", RED), (310, resistor_h(290, 330, 20), "closed through a resistor", "safe, and helps to start", GREEN))])
fig("gate-2015-s2-19", 420, 190, rect(30, 95, 330, 80, None, BLUE, .14), rect(30, 12, 330, 83, None, ORANGE, .16), cline(30, 95, 360, 95, CC, 2), T(370, 135, "ε = 2", BLUE, 14, "start"), T(370, 55, "ε = 5", ORANGE, 14, "start"), vec(120, 170, 180, 95, BLUE, 3), vec(180, 95, 240, 65, ORANGE, 3), dash(180, 172, 180, 20), vec(60, 170, 60, 100, RED, 2.6), T(70, 140, "4", RED, 15, "start", "bold"), vec(60, 90, 60, 62, RED, 2.6), T(70, 76, "1.6", RED, 15, "start", "bold"), T(150, 185, "", CC), T(278, 40, "along the wall: the same", GREEN, 13), T(290, 150, "across: 2 × 4 = 5 × 1.6", RED, 13))
fig("apgcl-2023-93", 420, 145, rect(40, 40, 130, 8, None, RED, .8), rect(40, 80, 130, 8, None, BLUE, .8), T(105, 64, "0.1 mm of air", CC, 13), T(105, 24, "100 mm²", RED, 13), T(105, 106, "100 V", BLUE, 13), vec(185, 64, 225, 64), T(240, 40, "C = 8.85 pF", BLUE, 14, "start", "bold"), T(240, 64, "½ × 8.85 p × 10 000", CC, 14, "start"), T(240, 88, "= 44.25 nJ", GREEN, 15, "start", "bold"))


# ---------------- part 6: likely electrical, items 276 to 315 ----------------
plot("apdcl-2023-24", 420, 180, (45, 20, 280, 125), (0, 10, 0, 34), "", "V", ln(lambda t: 24 + 5 * math.sin(t * 1.3) + 1.5 * math.sin(t * 3.1), 0, 10, RED), pl([(0, 12), (10, 12)], GREEN, 3.2), tx(10, 24, "input: moves", RED, "start", dx=8), tx(10, 12, "output: 12 V", GREEN, "start", dx=8, w="bold"), tx(5, 3.6, "D follows: input up, D down", CC))
fig("gate2006-q62", 430, 185, rect(150, 15, 80, 155, BLUE, BLUE, .12), [[wire((110, 35 + 32 * k), (150, 35 + 32 * k)), T(100, 35 + 32 * k, a, RED, 14, "end", "bold"), T(166, 35 + 32 * k, b, BLUE, 12, "start"), T(250, 35 + 32 * k, c, CC, 13, "start")] for k, (a, b, c) in enumerate((("A", "I₀ (00)", "only A = 1: 100 = 4"), ("NOT A", "I₁ (01)", "only A = 0: 001 = 1"), ("1", "I₂ (10)", "always: 010, 110 = 2, 6"), ("0", "I₃ (11)", "never")))], T(190, 158, "select: B C", BLUE, 12))
def mach(x, y, t, u, c):
    return [rect(x - 58, y - 30, 116, 60, c, c, .2), T(x, y - 8, t, c, 14, w="bold"), T(x, y + 12, u, c, 13)]
fig("jephe-2025-64", 420, 135, mach(100, 60, "motor", "50 Hz, 10 poles", BLUE), mach(320, 60, "alternator", "60 Hz, ? poles", RED), rect(158, 55, 104, 10, None, GRAY, .8), T(210, 40, "600 r.p.m.", GREEN, 14, w="bold"), T(210, 118, "one shaft, so one speed for both", CC, 13))
fig("forest-2025-33", 430, 130, cline(30, 65, 400, 65, CC, 2), [[cline(30 + (n - 1300) * 1.75, 58, 30 + (n - 1300) * 1.75, 72, c, 3), T(30 + (n - 1300) * 1.75, y1, str(n), c, 13, w="bold"), T(30 + (n - 1300) * 1.75, y2, s, c, 12)] for n, s, c, y1, y2 in ((1320, "12%", RED, 45, 88), (1400, "6.7%", RED, 45, 88), (1470, "2%", GREEN, 45, 88), (1485, "1%", ORANGE, 28, 105), (1500, "0", GRAY, 45, 88))], T(130, 118, "slip: too much, hot and wasteful", RED, 12), T(330, 12, "good", GREEN, 13, w="bold"))
fig("apgcl-2023-36", 430, 165, *[[[vec(o, 40 + 36 * k, o + 95, 40 + 36 * k, c, 3) if not (j == 0 and k) else cline(o, 40 + 36 * k, o + 95, 40 + 36 * k, c, 1.8, "5 3") for k in range(3)], T(o + 48, 18, t, c, 13, w="bold"), T(o + 48, 143, u, CC, 13)] for j, (o, t, u, c) in enumerate(((60, "positive: one against two", "neighbours against: 0.4 − 0.1", BLUE), (275, "zero: all three together", "neighbours help: 0.4 + 0.1 + 0.1", RED)))])
fig("gate1992-q1-8", 430, 180, npn(150, 75, BLUE), wire((70, 75), (150, 75)), vec(70, 75, 110, 75), T(60, 75, "v in", CC, 14, "end"), wire((174, 49), (174, 15)), wire((174, 101), (174, 108)), resistor_v(174, 108, 155), ground(174, 155), T(190, 132, "RE", CC, 14, "start"), vec(205, 60, 205, 118, RED, 3), T(214, 88, "output current I", RED, 13, "start"), T(235, 122, "makes the voltage I × RE", GREEN, 13, "start"), T(235, 140, "in series against v in", GREEN, 13, "start"))
fig("jmapgcl-2023-93", 420, 160, *[[rect(110, 14 + 34 * k, n / 13, 20, c, c, .35), T(100, 24 + 34 * k, "%d poles" % p, c, 13, "end", "bold"), T(118 + n / 13, 24 + 34 * k, str(n), c, 13, "start", "bold")] for k, (p, n, c) in enumerate(((2, 3000, GRAY), (4, 1500, GREEN), (6, 1000, GRAY), (8, 750, GRAY)))], dash(110 + 1440 / 13, 8, 110 + 1440 / 13, 142, RED), T(110 + 1440 / 13, 152, "1440", RED, 13, w="bold"))
fig("jmaegcl-2023-46", 400, 150, [circle(110, 72, 56, GRAY)], [[T(110 + 40 * math.cos(math.radians(a)), 72 - 40 * math.sin(math.radians(a)), n, c, 17, w="bold")] for a, n, c in ((90, "N", RED), (0, "S", BLUE), (270, "N", RED), (180, "S", BLUE))], T(110, 142, "2 pairs = 4 poles", CC, 13, w="bold"), T(200, 45, "field: 1500", BLUE, 14, "start"), T(200, 72, "stays behind 4%: 60", RED, 14, "start"), T(200, 99, "rotor: 1440", GREEN, 15, "start", "bold"))
fig("apdcl-2023-68", 420, 175, circle(150, 88, 72, GRAY), circle(150, 88, 50, GRAY), vec(150, 88, *pol(150, 88, 70, 75), RED, 3.4), vec(150, 88, *pol(150, 88, 48, 35), BLUE, 3.4), arc(150, 88, 30, 35, 75, GREEN, 2.6), T(*pol(150, 88, 40, 52), "δ", GREEN, 16, w="bold"), T(240, 30, "field of the stator: in front", RED, 13, "start") if False else T(182, 12, "stator field: in front", RED, 13, "start"), T(232, 62, "rotor: a little behind", BLUE, 13, "start"), T(232, 100, "more load: δ grows", GREEN, 13, "start"), T(232, 120, "beyond 90°: out of step", CC, 13, "start"))
plot("apgcl-2023-17", 420, 170, (40, 20, 320, 110), (-.4, 7, 0, 2.5), "", "", *[(lambda X, Y, n=n, v=v, c=c: [vec(X(n), Y(0), X(n), Y(v), c, 3.2), T(X(n), Y(v) - 11, str(v), c, 13, w="bold")]) for n, v, c in ((0, 1, BLUE), (1, 2, BLUE), (2, 1, BLUE), (4, 1, RED), (5, 2, RED), (6, 1, RED))], *[tk(n, str(n)) for n in range(7)], pt(3, 0, GREEN), tx(3, .45, "0", GREEN, size=15, w="bold"), tx(1, 2.5, "x", BLUE, size=15, dx=22), tx(5, 2.5, "y: 4 steps later", RED, dx=30, dy=-6))
fig("gate2003-q13", 430, 165, circle(35, 60, 17, GRAY), T(35, 60, "ac", CC, 12), cline(52, 60, 100, 60), box(130, 60, 56, 44, "~/=", BLUE, 15), cline(158, 60, 185, 60, RED, 3), coil(185, 60, 3, RED, 26, 13), cline(228, 60, 300, 60, RED, 3), box(330, 60, 56, 44, "=/~", BLUE, 15), cline(358, 60, 395, 60), circle(412, 60, 17, GRAY), T(412, 60, "ac", CC, 12), T(210, 28, "P: smooths the dc", RED, 13, w="bold"), wire((76, 60), (76, 98)), cap_v(76, 103, GREEN), wire((76, 108), (76, 125)), ground(76, 125), T(95, 108, "R: gives reactive power", GREEN, 13, "start", "bold"))
fig("jephe-2025-70", 420, 150, *[[rect(110, 20 + 55 * k, w_, 26, c, c, .3), T(100, 33 + 55 * k, n, c, 13, "end", "bold"), T(122 + w_, 33 + 55 * k, t, c, 13, "start")] for k, (n, w_, t, c) in enumerate((("200 kVA", 180, "carries 2 parts", BLUE), ("100 kVA", 90, "carries 1 part", RED)))], T(210, 130, "same p.u. impedance: both are equally full", GREEN, 14, w="bold"))
fig("gate2001-q1-19", 420, 175, *[[T(150, 25 + 36 * k, n, c, 13, "end", "bold"), rect(160, 14 + 36 * k, w_, 22, c, c, .35), T(168 + w_, 25 + 36 * k, t, c, 13, "start")] for k, (n, w_, t, c) in enumerate((("flash", 6, "1 step", GREEN), ("successive approx.", 26, "8 steps", BLUE), ("counting", 100, "up to 256 steps", ORANGE), ("integrating", 165, "up to 512", RED)))], T(210, 165, "clock steps for 8 bits", CC, 12))
fig("eiped-2024-54", 430, 130, T(20, 45, "u", CC, 15), vec(30, 45, 62, 45), summer(73, 45), T(73, 45, "−", RED, 15), vec(83, 45, 118, 45), box(160, 45, 84, 42, "3/(s + 15)", BLUE, 14), vec(202, 45, 232, 45), box(272, 45, 80, 42, "15/(s + 1)", BLUE, 14), vec(312, 45, 390, 45), T(404, 45, "y", CC, 15), wire((345, 45), (345, 108), (73, 108)), vec(73, 108, 73, 56, RED), T(210, 96, "all of y comes back: H = 1", RED, 13))
fig("gate-2012-16", 420, 140, T(20, 40, "R = 4", RED, 15, "start", "bold"), resistor_h(90, 170, 40), vec(130, 26, 130, 6, RED, 2.2), vec(150, 26, 150, 6, RED, 2.2), T(195, 40, "power becomes heat: 50 W", RED, 13, "start"), T(20, 100, "X = −3", BLUE, 15, "start", "bold"), wire((90, 100), (125, 100)), cap_h(130, 100, BLUE), wire((135, 100), (170, 100)), T(195, 92, "takes and gives back,", BLUE, 13, "start"), T(195, 110, "on average 0 W", BLUE, 13, "start"))
fig("jmaegcl-2023-45", 420, 145, *[[T(95, 35 + 60 * k, n, c, 13, "end", "bold"), poly([(110 + x, 35 + 60 * k - 18 * math.sin(2 * pi * f * x / 280)) for x in range(0, 281, 1)], c, 2.2), T(400, 35 + 60 * k, "", c)] for k, (n, f, c) in enumerate((("stator 50 Hz", 20, BLUE), ("rotor 2.5 Hz", 1, RED)))], T(215, 132, "stator swings 20 times, rotor swings once", CC, 13))
plot("uto-2025-78", 420, 180, (50, 20, 280, 125), (0, 1.7, 0, 1.25), "", "speed", pl([(0, 1), (1.5, 1), (1.5, 0)], GREEN, 3.2), pl([(0, .99), (1, .93), (1.5, .86)], RED, 2.4, "6 4"), tx(.6, 1.12, "synchronous: always Ns", GREEN, w="bold"), tx(.7, .78, "induction: sinks a little", RED), tx(1.5, .45, "falls out", GREEN, "start", dx=6), tx(1.5, 0, "load", dy=15), tx(0, 1, "Ns", a="end", dx=-6))
def dcm(o, f, a, t, c, d):
    p = ("N", "S") if f > 0 else ("S", "N")
    return [rect(o - 62, 38, 22, 54, RED if f > 0 else BLUE, RED if f > 0 else BLUE, .3), rect(o + 40, 38, 22, 54, BLUE if f > 0 else RED, BLUE if f > 0 else RED, .3), T(o - 51, 65, p[0], CC, 14, w="bold"), T(o + 51, 65, p[1], CC, 14, w="bold"), circle(o, 65, 32, GRAY), T(o - 18, 65, "•" if a > 0 else "×", CC, 20), T(o + 18, 65, "×" if a > 0 else "•", CC, 20), arc(o, 65, 40, 50, 130, c, 3), vec(*(pol(o, 65, 40, 125) if d > 0 else pol(o, 65, 40, 55)), *(pol(o, 65, 40, 138) if d > 0 else pol(o, 65, 40, 42)), c, 3), T(o, 118, t, c, 13, w="bold")]
fig("jephe-2025-61", 430, 135, dcm(75, 1, 1, "before", GRAY, -1), dcm(215, 1, -1, "armature turned", GREEN, 1), dcm(355, -1, -1, "both turned", RED, -1))
fig("apdcl-2023-67", 420, 130, circle(80, 62, 44, BLUE), T(80, 62, "10 turns/s", BLUE, 13, w="bold"), arc(80, 62, 52, 20, 150, GREEN, 3), T(150, 40, "each turn: 2π radians", CC, 13, "start"), T(150, 62, "each second: 20π radians", CC, 13, "start"), T(150, 90, "50/π × 20π = 1000 W", GREEN, 15, "start", "bold"))


# ---------------- part 7: likely electrical, items 316 to 357 ----------------
fig("uto-2025-74", 420, 150, *[[circle(o, 68, 48, GRAY), [T(o + 34 * math.cos(math.radians(a)), 68 - 34 * math.sin(math.radians(a)), "N" if k % 2 == 0 else "S", RED if k % 2 == 0 else BLUE, 16, w="bold") for k, a in enumerate(range(90, 450, 360 // p))], T(o, 134, t, c, 13, w="bold")] for o, p, t, c in ((110, 2, "2 poles: 3000 r.p.m.", GREEN), (310, 4, "4 poles: 1500 r.p.m.", GRAY))])
plot("gate2003-q16", 420, 185, (40, 20, 300, 130), (-3, 3, 0, 4), "", "", ln(lambda v: .16 * (2 - v) ** 2 if v < 2 else 0, -3, 3, BLUE, 3), pl([(0, 0), (0, 3.9)], GRAY, 1.3), pt(0, .64, RED), tx(0, .64, "at 0 V already on", RED, "start", dx=10, dy=-22), pt(2, 0, GREEN), tx(2, .3, "+2 V: off", GREEN, "start", dx=14, dy=-8), tx(-2.4, 2.2, "minus: more", BLUE, "end", dx=56, dy=30), tk(-2, "−2"), tk(0, "0"), tk(2, "+2"), tx(3, 0, "VGS", dx=34))
P_ = {"L": (90, 60), "M": (200, 60), "R": (310, 60), "B": (200, 150)}
def ge(a, b, n, c, d=None, dx=0, dy=-12):
    (x1, y1), (x2, y2) = P_[a], P_[b]
    return [cline(x1, y1, x2, y2, c, 3.2 if c == BLUE else 2, None if c == BLUE else "6 4"), T((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, n, c, 15, w="bold")]
fig("uto-2025-5", 420, 170, ge("L", "M", "b", BLUE), ge("L", "B", "a", BLUE, dx=-14, dy=6), ge("R", "B", "e", BLUE, dx=14, dy=6), ge("M", "R", "c", RED), ge("M", "B", "d", RED, dx=12, dy=0), '<path d="M90 60 Q200 -20 310 60" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 4"/>' % RED, T(200, 10, "f", RED, 15, w="bold"), [dot(x, y, 5) for x, y in P_.values()], T(345, 100, "tree: a b e", BLUE, 13, "start") if False else T(20, 120, "tree: a, b, e", BLUE, 13, "start"), T(290, 140, "links: c, d, f", RED, 13, "start"))
plot("jephe-2025-60", 420, 180, (55, 20, 270, 125), (0, 1.1, 0, 5), "", "speed", ln(lambda p: min(1 / p, 5.2), .2, 1.1), pt(1, 1, GREEN), tx(1, 1, "normal", GREEN, dy=-14), pt(.21, 4.76), tx(.21, 4.76, "field open: races", RED, "start", dx=12, w="bold"), tx(1.1, 0, "flux", dx=32), tk(1, "full"))
fig("gate1998-q2-4", 420, 130, rect(30, 25, 90, 36, BLUE, BLUE, .3), T(75, 43, "R", BLUE, 16, w="bold"), T(75, 78, "length l, area A", CC, 13), vec(135, 43, 165, 43), rect(180, 34, 180, 18, RED, RED, .3), T(270, 43, "4R", RED, 14, w="bold"), T(270, 78, "length 2l, area A/2", CC, 13), T(210, 112, "twice as long and half as thick: 2 × 2 = 4", GREEN, 13, w="bold"))
fig("gate1999-q1-3", 420, 140, dot(60, 60, 7, GRAY), [vec(60 + 12 * math.cos(a), 60 + 12 * math.sin(a), 60 + 34 * math.cos(a), 60 + 34 * math.sin(a), GRAY, 1.6) for a in [k * pi / 3 for k in range(6)]], T(60, 122, "at rest: field stays", GRAY, 13), circle(230, 38, 9, RED, RED), T(230, 38, "+", CC, 13), circle(230, 82, 9, BLUE, BLUE), T(230, 82, "−", CC, 13), vec(212, 72, 212, 48, GREEN, 2.4), vec(212, 48, 212, 74, GREEN, 2.4), [arc(230, 60, r, -40, 40, ORANGE, 2.4) for r in (40, 60, 80)], T(300, 126, "to and fro: waves run off", ORANGE, 13, w="bold"))
fig("gate2000-q2-6", 420, 195, npn(180, 95, BLUE), wire((130, 95), (180, 95)), wire((130, 95), (130, 110)), ground(130, 110), T(118, 88, "0 V", GREEN, 14, "end", "bold"), wire((204, 69), (204, 62)), resistor_v(204, 20, 62), T(190, 40, "5 k", CC, 13, "end"), T(214, 14, "+5 V", RED, 13, "start"), wire((204, 121), (204, 130)), resistor_v(204, 130, 172), T(190, 152, "10 k", CC, 13, "end"), T(214, 180, "−10 V", BLUE, 13, "start"), T(222, 118, "−0.7 V", GREEN, 14, "start", "bold"), vec(300, 125, 300, 172, RED, 2.6), T(310, 148, "9.3 V over 10 k", RED, 13, "start"), T(310, 166, "= 0.93 mA", RED, 13, "start"))
fig("gate2016-s1-q11", 420, 140, rect(120, 20, 60, 90, BLUE, BLUE, .15), wire((85, 42), (120, 42)), wire((85, 88), (120, 88)), T(75, 42, "NOT A", RED, 14, "end", "bold"), T(75, 88, "A", GREEN, 14, "end", "bold"), T(132, 42, "0", CC, 13), T(132, 88, "1", CC, 13), wire((150, 110), (150, 128)), T(162, 124, "B", BLUE, 14, "start"), vec(180, 65, 220, 65), T(232, 65, "F", CC, 15), T(265, 42, "B = 0: 1 if A = 0", RED, 13, "start"), T(265, 88, "B = 1: 1 if A = 1", GREEN, 13, "start"), T(265, 120, "so: 1 if equal", CC, 13, "start", "bold"))
plot("gate-2020-14", 420, 170, (30, 15, 300, 140), (0, 720, -2.7, 2.7), "", "", ln(lambda t: math.sin(math.radians(t)), 0, 720), ln(lambda t: -2.44 * math.sin(math.radians(t)), 0, 720, RED), tx(720, .3, "in: 1", BLUE, "start", dx=8, dy=-10), tx(720, -1.2, "out: 2.44,", RED, "start", dx=8), tx(720, -1.8, "upside down", RED, "start", dx=8))
def bars2(name, ttl, rows, h=150):
    fig(name, 420, h, *[[T(120, 28 + 34 * k, n, c, 13, "end", "bold"), rect(130, 17 + 34 * k, w_, 22, c, c, .35), T(140 + w_, 28 + 34 * k, t, c, 13, "start")] for k, (n, w_, t, c) in enumerate(rows)], T(210, h - 14, ttl, CC, 13))
bars2("aegcl-2023-16", "half the current: a quarter of the copper loss", (("full: copper", 180, "1000 W", RED), ("full: iron", 90, "500 W", BLUE), ("half: copper", 45, "250 W", RED), ("half: iron", 90, "500 W", BLUE)), 180)
bars2("aephe-2024-65", "a third of the current: a ninth of the copper loss", (("full: copper", 180, "600 W", RED), ("full: iron", 120, "400 W", BLUE), ("third: copper", 20, "66.7 W", RED), ("third: iron", 120, "400 W", BLUE)), 180)
bars2("gate2004-q6", "how much torque each one can stand", (("holding", 155, "at rest, current on", GREEN), ("pull-out", 125, "while running", BLUE), ("pull-in", 95, "when starting", ORANGE), ("detent", 25, "current off", GRAY)), 180)
bars2("aegcl-2023-17", "the smaller reactance takes the larger share", (("600 kVA", 145, "484.5 kVA (81% full)", BLUE), ("350 kVA", 95, "315.5 kVA (90% full)", RED)), 110)
plot("gate1999-q2-7", 420, 180, (45, 20, 290, 125), (-2, 2, -14, 42), "", "dB", pl([(-2, 0), (0, 0), (2, 40)], BLUE, 3.2), pl([(-.7, -14), (0, 0)], RED, 1.8, "5 4"), pt(0, 0, GREEN), tx(-1.2, 0, "the 1 rules: flat", BLUE, dy=-13), tx(1, 20, "jf/f₁ rules", BLUE, "end", dx=-10), tx(0, 0, "f₁", GREEN, dx=14, dy=16), tx(-.75, -9, "jf/f₁ alone", RED, "end", dx=-4))
kc = ("00", "01", "11", "10")
kv = {(0, 0): 0, (0, 1): 1, (0, 3): 0, (0, 2): 1, (1, 0): 0, (1, 1): 1, (1, 3): 1, (1, 2): 1}
fig("gate2003-q66", 420, 150, T(70, 20, "YZ", CC, 13), [T(125 + 50 * k, 20, s, CC, 13) for k, s in enumerate(kc)], [[T(78, 52 + 40 * r_, "X = %d" % r_, CC, 13), [[rect(100 + 50 * k, 32 + 40 * r_, 50, 40, GRAY), T(125 + 50 * k, 52 + 40 * r_, str(kv[(r_, int(s, 2))]), CC, 16)] for k, s in enumerate(kc)]] for r_ in (0, 1)], rect(155, 36, 40, 72, BLUE, BLUE, .18), rect(255, 36, 40, 72, GREEN, GREEN, .18), rect(152, 79, 97, 27, RED, RED, .16), T(320, 45, "NOT Y · Z", BLUE, 14, "start", "bold"), T(320, 72, "Y · NOT Z", GREEN, 14, "start", "bold"), T(320, 99, "X · Z", RED, 14, "start", "bold"), T(200, 134, "three pairs, three terms", CC, 13))
plot("gate2004-q76", 420, 165, (30, 15, 300, 120), (0, 450, -1.15, 1.15), "", "", ln(lambda t: math.sin(math.radians(t)), 0, 450), ln(lambda t: .707 * math.sin(math.radians(t + 45)), 0, 450, RED, 3), pl([(45, .707), (45, 1.1)], RED, 1.3, "4 3"), pl([(90, 1), (90, 1.1)], BLUE, 1.3, "4 3"), tx(67, 1.12, "45° earlier", GREEN, dy=-6, dx=10), tx(450, .95, "in", BLUE, "start", dx=8), tx(450, .55, "out", RED, "start", dx=8, w="bold"))
sqw = lambda per, hi, n, off=0: [(0, 0)] + [p for k in range(n) for p in ((off + k * per, 0), (off + k * per, hi), (off + k * per + per / 2, hi), (off + k * per + per / 2, 0))]
plot("gate-2002-1-10", 420, 165, (70, 10, 290, 140), (0, 8.3, 0, 3.6), "", "", lambda X, Y: [poly([(X(a), Y(2.2 + b)) for a, b in sqw(1, 1, 8)], BLUE, 2.4), poly([(X(a), Y(b)) for a, b in sqw(2, 1.1, 4)] + [(X(8), Y(0))], RED, 3), [dash(X(k), Y(3.3), X(k), Y(0)) for k in range(0, 8)], T(62, Y(2.7), "clock 10", BLUE, 13, "end"), T(62, Y(.55), "Q: 5", RED, 13, "end", "bold")])
fig("gate2011-q44", 430, 180, [[cline(x, 25, x, 75, CC, 4), T(x, 13, n, CC, 14, w="bold")] for x, n in ((90, "1"), (215, "2"), (340, "3"))], box(152, 50, 66, 28, "−j5", BLUE, 14), cline(92, 50, 119, 50), cline(185, 50, 213, 50), box(278, 50, 72, 28, "+j12.5", ORANGE, 14), cline(217, 50, 242, 50), cline(314, 50, 338, 50), [[wire((x, 75), (x, 95)), box(x, 109, 60, 28, "−j10", GREEN, 14), wire((x, 123), (x, 138)), ground(x, 138)] for x in (90, 340)], T(215, 115, "all turned into", CC, 13), T(215, 132, "admittances", CC, 13))


# ---------------- part 8: likely electrical, items 358 to 399 ----------------
fig("jephe-2025-67", 430, 120, cline(25, 60, 410, 60, CC, 2), [[cline(x, 52, x, 68, CC, 2), T(x, 84, s, CC, 13, w="bold")] for x, s in ((130, "s = 2"), (240, "s = 1"), (330, "s = 0"))], rect(130, 40, 110, 18, None, RED, .3), rect(240, 40, 90, 18, None, GREEN, .3), rect(330, 40, 80, 18, None, BLUE, .3), T(185, 26, "brake", RED, 14, w="bold"), T(285, 26, "motor", GREEN, 14, w="bold"), T(372, 26, "generator", BLUE, 14, w="bold"), T(130, 104, "backwards", GRAY, 12), T(240, 104, "standing", GRAY, 12), T(330, 104, "Ns", GRAY, 12), T(385, 104, "faster", GRAY, 12))
fig("gate1992-q1-14", 420, 150, cline(120, 12, 120, 130, CC, 2), [[cline(112, 12 + 118 / 8 * k, 128, 12 + 118 / 8 * k, CC, 1.6)] for k in range(1, 8)], [T(140, 12 + 118 / 8 * k, "", CC) for k in range(1, 8)], [vec(200, 12 + 118 / 8 * k, 134, 12 + 118 / 8 * k, BLUE, 1.6) for k in range(1, 8)], T(60, 70, "8 steps", CC, 14, w="bold"), T(212, 50, "7 fences between them", BLUE, 14, "start", "bold"), T(212, 76, "3 bits: 8 − 1 = 7", CC, 13, "start"), T(212, 100, "8 bits: 256 − 1 = 255", GREEN, 14, "start", "bold"))
fig("apdcl-2023-58", 420, 130, [[poly([(o - 70, 95), (o - 45 * m, 95), (o - 45 * m, 95), (o + 0 * m, 35), (o + 45 * m, 95), (o + 70, 95)] if False else [(o - 80, 95), (o - 50, 95), (o + (30 if m > 0 else -30), 35), (o + (30 if m > 0 else -30), 95), (o + 80, 95)] if m > 0 else [(o - 80, 95), (o - 30, 95), (o - 30, 35), (o + 50, 95), (o + 80, 95)], c, 2.8), dash(o, 22, o, 104), T(o, 118, t, c, 13, w="bold")] for o, m, t, c in ((105, 1, "f(t)", BLUE), (315, -1, "transformed twice: f(−t)", RED))], T(210, 60, "→", CC, 20))
fig("gate1994-q1-19", 420, 150, *[[T(120, 25 + 34 * k, n, c, 13, "end", "bold"), rect(130, 14 + 34 * k, w_, 22, c, c, .35), T(138 + w_, 25 + 34 * k, t, c, 13, "start")] for k, (n, w_, t, c) in enumerate((("thyristor", 35, "below 1 kHz", RED), ("BJT", 80, "about 10 kHz", ORANGE), ("IGBT", 110, "about 20 kHz", BLUE), ("MOSFET", 185, "100 kHz, more", GREEN)))])
fig("gate1995-q2-5", 420, 160, T(20, 80, "e₁", RED, 16, "start", "bold"), wire((45, 30), (70, 30)), coil(70, 30, 4, BLUE, 26), T(98, 58, "sL", BLUE, 13), wire((124, 30), (150, 30)), resistor_h(150, 210, 30), T(180, 58, "R", CC, 13), wire((210, 30), (330, 30)), wire((45, 135), (330, 135)), wire((270, 30), (270, 77)), cap_v(270, 82, GREEN), wire((270, 87), (270, 135)), T(252, 82, "1/sC", GREEN, 13, "end"), T(345, 80, "e₀", RED, 16, "start", "bold"), T(345, 104, "over C", GREEN, 13, "start"))
plot("gate2026-q42", 420, 175, (30, 15, 310, 130), (0, 360, -1.1, 1.1), "", "", ln(lambda t: math.sin(math.radians(t)), 0, 360, BLUE, 1.8), area([(t, math.sin(math.radians(t)) * math.sin(math.radians(t - 40))) for t in range(0, 181, 5)] + [(180, 0)], GREEN, .3), ln(lambda t: math.sin(math.radians(t)) * math.sin(math.radians(t - 40)), 0, 360, GREEN, 3), pl([(180, -1), (180, 1)], GRAY, 1.3, "4 3"), tx(90, 1, "v", BLUE, dy=-9), tx(262, .95, "p = vi: repeats", GREEN, w="bold", dy=-8), tx(180, -1, "half a cycle of v", CC, dy=14))
fig("gate-2022-12", 420, 140, T(35, 62, "gate", BLUE, 14, "start", "bold"), wire((80, 62), (132, 62)), cline(132, 42, 132, 82, BLUE, 3), cline(142, 38, 142, 86, CC, 3), wire((142, 44), (175, 44), (175, 12)), wire((142, 80), (175, 80), (175, 100)), resistor_v(175, 100, 128) if False else wire((175, 100), (175, 128)), T(105, 46, "0 A", RED, 14, w="bold"), vec(195, 40, 195, 95, GREEN, 3.4), T(206, 68, "output current", GREEN, 13, "start"), T(290, 100, "something ÷ 0 = ∞", RED, 14, w="bold"), T(136, 108, "gap", GRAY, 12))
fig("gate-2004-9", 420, 165, *[[circle(o, 75, 45, GRAY), [T(o + 58 * math.cos(math.radians(a)), 75 - 58 * math.sin(math.radians(a)), n, CC, 16, w="bold") for a, n in zip((90, -30, 210), nm)], arc(o, 75, 28, 150, 20, c, 3) if d > 0 else arc(o, 75, 28, 30, 160, c, 3), vec(*(pol(o, 75, 28, 30) if d > 0 else pol(o, 75, 28, 150)), *(pol(o, 75, 28, 8) if d > 0 else pol(o, 75, 28, 172)), c, 3), T(o, 152, t, c, 13, w="bold")] for o, nm, d, t, c in ((105, "ABC", 1, "A B C = B C A = C A B", BLUE), (315, "ACB", -1, "A C B: other way", RED))])
fig("gate-2004-28", 430, 165, [coil(40, 38 + 0 * k, 1, BLUE) for k in ()], wire((60, 25), (60, 140)), T(48, 52, "50 V", BLUE, 13, "end"), T(48, 112, "50 V", BLUE, 13, "end"), dot(60, 82, 4), wire((60, 25), (180, 25)), wire((60, 140), (180, 140)), [[poly([(180, y - 9), (180, y + 9), (198, y), (180, y - 9)], c, 2.2), cline(198, y - 9, 198, y + 9, c, 2.4)] for y, c in ((25, GREEN), (140, RED))], wire((198, 25), (300, 25), (300, 140), (198, 140)), wire((60, 82), (240, 82)), resistor_h(240, 290, 82), wire((290, 82), (300, 82)), T(190, 46, "D1 on: like a wire", GREEN, 13), T(190, 118, "D2 off: feels both halves", RED, 13), T(315, 70, "50√2 + 50√2", RED, 14, "start", "bold"), T(315, 92, "= 100√2 V", RED, 14, "start", "bold"))
plot("gate2006-q50", 420, 170, (40, 20, 330, 115), (-2, 7, 0, 2.3), "", "", *[(lambda X, Y, n=n, v=v, c=c: vec(X(n), Y(0), X(n), Y(v), c, 3)) for n, v, c in [(-1, 1.25, RED)] + [(k, 2 * .8 ** k, BLUE) for k in range(7)]], *[tk(n, str(n).replace("-", "−")) for n in range(-1, 7)], tx(-1, 1.25, "too early", RED, dy=-12), tx(3.5, 1.8, "all upwards, and dying out", BLUE, "start", dx=-30))
plot("gate-2019-16", 420, 185, (50, 20, 290, 130), (0, 6, 0, 1.15), "", "current", pl([(0, 0)] + [(k / 20, 1 - (1 - k / 60) ** 2) for k in range(61)] + [(6, 1)], BLUE, 3), area([(3, 0), (3, 1.1), (6, 1.1), (6, 0)], GREEN), pl([(3, 0), (3, 1.1)], GRAY, 1.4, "4 3"), tx(1.7, .3, "tap still opening", CC, size=12), tx(4.5, .6, "saturation", GREEN, w="bold"), tk(3, "VGS − VTH"), tx(6, 0, "VDS", dx=34))
fig("apdcl-2023-42", 420, 175, wire((60, 62), (60, 25), (320, 25), (320, 62)), wire((60, 96), (60, 150), (320, 150), (320, 96)), loop_src(60, 79), T(36, 79, "5 A", BLUE, 14, "end"), battery(320, 79), T(344, 79, "8 V", RED, 14, "start", "bold"), wire((190, 25), (190, 35)), resistor_v(190, 35, 80), battery(190, 103), wire((190, 80), (190, 86)), wire((190, 120), (190, 150)), T(208, 58, "5 Ω", CC, 13, "start"), T(214, 103, "5 V", CC, 13, "start"), dot(190, 25, 5, GREEN), T(190, 11, "8 V", GREEN, 14, w="bold"), vec(172, 40, 172, 78, GREEN, 2.4), T(164, 58, "0.6 A", GREEN, 13, "end"), vec(100, 14, 150, 14, BLUE, 2.4), T(92, 14, "5 A", BLUE, 13, "end"), vec(235, 38, 290, 38, RED, 2.6), T(278, 52, "4.4 A left", RED, 13))
plot("jephe-2025-18", 420, 180, (50, 15, 300, 130), (0, 11, 0, 112), "", "power %", ln(lambda x: 400 * x / (1 + x) ** 2, 0, 11), pt(1, 100, GREEN), tx(1, 100, "equal: 100%", GREEN, "start", dx=12, w="bold"), pt(10, 33), tx(10, 33, "10 times: 33%", RED, "end", dx=8, dy=-28, w="bold"), tk(1, "1"), tk(5, "5"), tk(10, "10"), tx(5.5, 0, "load ÷ source resistance", dy=30))
fig("gate-2017-s1-4", 420, 170, rect(150, 60, 120, 50, GRAY, GRAY, .35), T(210, 85, "iron", CC, 13), [['<path d="M20 %s C 90 %s 110 %s 150 %s L270 %s C310 %s 330 %s 400 %s" fill="none" stroke="%s" stroke-width="2"/>' % (y, y, yi, yi, yi, yi, y, y, BLUE)] for y, yi in ((12, 64), (40, 72), (130, 98), (158, 106))], cline(20, 85, 190, 85, BLUE, 2), cline(230, 85, 400, 85, BLUE, 2), T(55, 72, "evenly", BLUE, 12), T(210, 128, "crowded near the axis", RED, 13, w="bold"))
fig("gate-2015-s1-20", 420, 150, rect(30, 50, 50, 50, BLUE, BLUE, .3), T(55, 115, "width 1", BLUE, 12), T(100, 80, "*", CC, 24), rect(120, 50, 50, 50, RED, RED, .3), T(145, 115, "width 1", RED, 12), T(195, 75, "=", CC, 20), poly([(220, 100), (290, 50), (360, 100)], GREEN, 3), hatch([(220, 100), (290, 50), (360, 100)], GREEN), dash(290, 50, 290, 100), T(290, 36, "1", GREEN, 16, w="bold"), T(220, 115, "0", CC, 13), T(290, 115, "1", CC, 13), T(360, 115, "2", CC, 13), T(290, 138, "full overlap at t = 1", GREEN, 13))
fig("gate-2026-16", 400, 175, vec(120, 110, 220, 110, BLUE, 3), T(232, 110, "v = 5 (x)", BLUE, 14, "start"), vec(105, 110, 105, 75, ORANGE, 3), T(95, 84, "E: 4", ORANGE, 14, "end", "bold"), vec(125, 100, 125, 15, RED, 3.4), T(136, 40, "magnetic part: 30", RED, 14, "start", "bold"), circle(120, 118, 7, CC), circle(60, 140, 11, PURPLE), cross(60, 140, PURPLE, 7), T(78, 140, "B into the page (−z)", PURPLE, 13, "start"), T(250, 66, "both upwards (y)", GREEN, 14, "start", "bold"))
fig("forest-2025-62", 420, 120, rect(60, 25, 90, 56, BLUE, BLUE, .2), T(105, 53, "breaker", BLUE, 14, w="bold"), T(105, 98, "every day: 1200 A", GREEN, 13), vec(170, 53, 230, 53, RED, 4), T(245, 40, "in a fault it must break", RED, 13, "start"), T(245, 62, "2000 MVA ÷ (√3 × 33 kV)", CC, 13, "start"), T(245, 86, "= 35 000 A", RED, 15, "start", "bold"))
fig("gate1999-q1-12", 420, 185, vec(120, 100, 260, 100, GREEN, 3.2), T(270, 100, "R: 100 V, the whole source", GREEN, 13, "start") if False else T(270, 100, "R: all 100 V", GREEN, 14, "start", "bold"), vec(120, 100, 120, 14, BLUE, 3.2), T(108, 30, "L: 200 V", BLUE, 14, "end", "bold"), vec(120, 100, 120, 178, RED, 3.2) if False else vec(120, 100, 120, 184, RED, 3.2), T(108, 170, "C: 200 V", RED, 14, "end", "bold"), T(150, 40, "up and down cancel", CC, 13, "start"))
fig("gate2002-q2-17", 420, 145, T(30, 40, "u", RED, 17, w="bold"), vec(42, 40, 100, 40, RED, 3), box(150, 40, 96, 40, "x₁: grows, 2", BLUE, 13), box(150, 110, 96, 40, "x₂: grows, 5", ORANGE, 13), vec(150, 90, 150, 62, CC, 2.6), T(162, 76, "3", CC, 13, "start"), cross(70, 110, RED, 9), dash(42, 48, 98, 104, RED), T(225, 40, "the input reaches x₁", BLUE, 13, "start"), T(225, 110, "no way from u to x₂", RED, 13, "start", "bold"))
fig("gate2006-q23", 420, 130, *[[cline(30, y, 400, y, GRAY, 1.3), T(18, y - 12, n, c, 15, w="bold"), [dot(215 + 24 * k, y, 6, c) for k in ks]] for y, n, c, ks in ((35, "x", BLUE, (0, -2, -4, -6)), (85, "y₂", RED, (1, 3, 5, 7)))], [T(215 + 24 * k, 112, str(k).replace("-", "−"), CC, 12) for k in range(-7, 8)], T(320, 20, "nothing here", GRAY, 12), T(120, 70, "nothing here", GRAY, 12))


# ---------------- part 9: our practice questions of the Paper II week ----------------
def train(x, y, n, c=BLUE, w=34):
    return [[rect(x + k * (w + 4), y, w, 22, c, c, .3), circle(x + k * (w + 4) + 8, y + 26, 4, c), circle(x + k * (w + 4) + w - 8, y + 26, 4, c)] for k in range(n)]


def cube(x, y, n, s, c=CC, paint=()):
    """n x n x n cube: front face at (x, y) with small side s; paint = {(face, i, j): colour}, face F, T or R."""
    d = s * .45
    P = {"F": lambda a, b: (x + a * s, y + b * s), "T": lambda a, b: (x + a * s + (n - b) * d, y - (n - b) * d), "R": lambda a, b: (x + n * s + a * d, y + b * s - a * d)}
    out = []
    for f in "FTR":
        for i in range(n):
            for j in range(n):
                q = [P[f](i, j), P[f](i + 1, j), P[f](i + 1, j + 1), P[f](i, j + 1)]
                k = dict(paint).get((f, i, j))
                out.append(polygon(q, c, k, .5, 1.2))
    return out


fig("gsa-p-003", 420, 165, T(20, 28, "begins", CC, 13, "start", "bold"), train(80, 18, 4), T(20, 108, "ends", CC, 13, "start", "bold"), train(236, 98, 4), cline(232, 8, 232, 134, RED, 3), T(232, 150, "pole", RED, 14, w="bold"), vec(310, 74, 380, 74, GREEN, 2.6), T(300, 74, "15 m/s", GREEN, 13, "end"), T(80, 66, "engine at the pole", CC, 12, "start"), T(224, 122, "last coach leaves it", CC, 12, "end"))
fig("gsr-p-025", 400, 215, vec(90, 180, 90, 45, BLUE, 3), T(80, 112, "6 km", BLUE, 15, "end", "bold"), vec(90, 45, 270, 45, GREEN, 3), T(180, 30, "8 km", GREEN, 15, w="bold"), dash(90, 180, 270, 45, RED), T(196, 128, "10 km", RED, 16, "start", "bold"), wire((90, 58), (103, 58), (103, 45)), dot(90, 180, 5), T(90, 199, "start", CC, 13), dot(270, 45, 5), T(282, 45, "he is here", CC, 13, "start"), vec(355, 185, 355, 145, CC, 2), T(355, 134, "N", CC, 14, w="bold"))
fig("gsr-p-026", 400, 185, vec(90, 140, 290, 140, BLUE, 3), T(190, 158, "5 km east", BLUE, 14, w="bold"), vec(290, 140, 290, 45, GREEN, 3), T(300, 92, "3 km north", GREEN, 14, "start", "bold"), vec(290, 45, 96, 45, ORANGE, 3), T(190, 30, "5 km west", ORANGE, 14, w="bold"), dash(90, 140, 90, 45, RED), T(80, 92, "3 km", RED, 15, "end", "bold"), dot(90, 140, 5), T(90, 158, "start", CC, 13), dot(90, 45, 5), T(80, 32, "she is here", CC, 13), vec(375, 175, 375, 140, CC, 2), T(375, 129, "N", CC, 14, w="bold"))
fig("gsr-p-031", 400, 205, box(200, 28, 120, 32, "mother", GRAY, 14), cline(200, 44, 200, 68), cline(105, 68, 295, 68), cline(105, 68, 105, 86), cline(295, 68, 295, 86), box(105, 102, 120, 32, "Meena speaks", PURPLE, 14), box(295, 102, 150, 32, "only son = brother", BLUE, 14), cline(295, 118, 295, 156), box(295, 172, 120, 32, "the boy", GREEN, 14), dash(132, 120, 230, 170, RED), T(165, 160, "nephew", RED, 15, "end", "bold"))
fig("gsa-p-012", 430, 150, cline(40, 70, 390, 70, CC, 2), dot(40, 70, 5), dot(390, 70, 5), vec(40, 50, 180, 50, BLUE, 4), T(110, 34, "40 km/h: 120 km", BLUE, 13, w="bold"), vec(390, 50, 180, 50, GREEN, 4), T(285, 34, "60 km/h: 180 km", GREEN, 13, w="bold"), dot(180, 70, 6, RED), T(180, 90, "they meet after 3 h", RED, 13, w="bold"), vec(210, 125, 40, 125, CC, 1.4), vec(210, 125, 390, 125, CC, 1.4), T(215, 112, "300 km", CC, 14, w="bold"))
fig("gsst-p-014", 430, 215, circle(125, 108, 98, ORANGE, ORANGE, .10, 1.2, "4 4"), circle(125, 108, 70, RED, RED, .15, 1.6), circle(125, 108, 62, "#eab308", "#facc15", .55, 2.4), circle(125, 108, 24, RED, RED, .4, 1.6), T(125, 108, "core", CC, 13), *[[cline(xa, ya, 262, yb, CC, 1), T(268, yb, s, c, 14, "start", "bold"), T(268, yb + 17, t, CC, 12, "start")] for xa, ya, yb, s, t, c in ((190, 36, 28, "corona", "only in a total eclipse", ORANGE), (191, 82, 82, "chromosphere", "thin red ring", RED), (180, 125, 136, "photosphere", "the light we see", "#ca8a04"))])
fig("gsr-p-037", 430, 205, cube(40, 75, 4, 25, CC, {("F", i, j): BLUE for i in range(4) for j in range(4)} | {("T", i, j): BLUE for i in range(4) for j in range(4)} | {("R", i, j): BLUE for i in range(4) for j in range(4)}), T(110, 193, "4 along each edge", CC, 13), vec(215, 110, 265, 110, RED, 3), T(240, 92, "peel", RED, 13), cube(300, 98, 2, 25), T(335, 182, "2 × 2 × 2 = 8", GREEN, 15, w="bold"), T(335, 58, "no paint inside", CC, 13))
fig("gsr-p-040", 400, 185, cube(120, 62, 3, 32, CC, {("F", 0, 0): RED, ("F", 2, 0): RED, ("F", 0, 2): RED, ("F", 2, 2): RED, ("T", 0, 0): RED, ("T", 2, 0): RED, ("T", 0, 2): RED, ("T", 2, 2): RED, ("R", 0, 0): RED, ("R", 2, 0): RED, ("R", 0, 2): RED, ("R", 2, 2): RED}), T(285, 80, "7 corners seen", RED, 14, "start", "bold"), T(285, 102, "+ 1 hidden behind", CC, 13, "start"), T(285, 128, "= 8", RED, 17, "start", "bold"))
fig("gsr-p-052", 440, 185, circle(200, 92, 84, GREEN, GREEN, .12, 2), circle(200, 106, 58, BLUE, BLUE, .16, 2), circle(200, 122, 30, RED, RED, .3, 2), T(200, 24, "tables", GREEN, 15, w="bold"), T(200, 66, "books", BLUE, 15, w="bold"), T(200, 122, "pens", RED, 15, w="bold"), vec(330, 122, 236, 122, CC, 1.6), T(336, 114, "these tables", CC, 13, "start") , T(336, 130, "are pens", CC, 13, "start"))
fig("gsa-p-034", 430, 150, *[[T(92, 30 + 40 * k, n, CC, 14, "end", "bold"), [rect(104 + 26 * j, 18 + 40 * k, 22, 24, c, c, .4) for j, c in enumerate(cs)], T(112 + 26 * len(cs), 30 + 40 * k, t, CC, 13, "start")] for k, (n, cs, t) in enumerate((("A", [BLUE] * 3, "a day: 30 ÷ 3 = 10 days"), ("B", [ORANGE] * 2, "a day: 30 ÷ 2 = 15 days"), ("together", [BLUE] * 3 + [ORANGE] * 2, "a day: 30 ÷ 5 = 6 days")))])


# ---------------- part 10: the rest of electrical mock 2 ----------------
bars2("gate-1999-1-25", "at half voltage: the same torque, but not the same line current", (("both: torque", 45, "a quarter", BLUE), ("auto: line", 45, "a quarter", GREEN), ("series: line", 90, "a half", RED)), 150)
fig("jmapgcl-2023-68", 440, 165, *[[circle(o, 80, 24, PURPLE, PURPLE, .12, 3), vec(o - 75, 70, o + 75, 70, RED, 2.6), vec(o + 75, 90, o - 75, 90, BLUE, 2.6), T(o - 50, 56, "40 A out", RED, 13), T(o - 50, 107, b, BLUE, 13), T(o, 24, t, c, 14, w="bold"), T(o, 145, r, c, 14, w="bold")] for o, b, t, r, c in ((110, "40 A back", "overload", "difference 0: quiet", GRAY), (330, "39.95 A back", "leak through a person", "0.05 A is lost: trips", GREEN))])
plot("gate-2011-9", 420, 185, (50, 20, 290, 125), (0, 5, 0, 11.5), "", "", pl([(0, 0), (0, 10), (1, 10), (1, 0), (5, 0)], BLUE, 2.8), ln(lambda t: 9 * (1 - math.exp(-3 * t)) if t < 1 else 9 * (1 - math.exp(-3)) * math.exp(-3 * (t - 1)), 0, 5, RED, 2.8), tx(1, 10, "input: a pulse", BLUE, "start", dx=10), tx(1.35, 4, "output dies away", RED, "start", dx=8), tk(1, "1 s"), tx(4.2, 0, "both zero: error 0", GREEN, w="bold", dy=-14))
fig("gate-2011-21", 400, 185, rect(30, 20, 190, 130, None, GREEN, .12), rect(220, 20, 140, 130, None, RED, .10), cline(30, 85, 370, 85, CC, 1.6), cline(220, 15, 220, 158, CC, 1.6), cross(120, 85, BLUE, 8), cross(170 - 100, 85, BLUE, 8), circle(270, 85, 8, RED, None, .1, 2.6), T(120, 108, "−2", CC, 13), T(70, 108, "−3", CC, 13), T(270, 108, "+1", CC, 13), T(95, 60, "poles: safe", BLUE, 14, w="bold"), T(290, 60, "zero: right side", RED, 14, w="bold"), T(120, 170, "dies away", GREEN, 13), T(290, 170, "would grow, if a pole", RED, 13))
fig("forest-2025-14", 430, 140, dot(30, 60), wire((30, 60), (75, 60)), circle(100, 60, 25, BLUE, BLUE, .12, 2.2), T(100, 60, "10 Ω", BLUE, 14, w="bold"), wire((125, 60), (190, 60)), resistor_h(190, 330, 60, RED), T(260, 38, "9990 Ω", RED, 15, w="bold"), wire((330, 60), (400, 60)), dot(400, 60), vec(135, 42, 178, 42, GREEN, 2.4), T(156, 28, "10 mA", GREEN, 13), T(100, 104, "0.1 V", BLUE, 14, w="bold"), T(260, 104, "99.9 V", RED, 14, w="bold"), T(215, 128, "together 100 V", CC, 13))
plot("gate-1998-1-24", 420, 185, (60, 15, 270, 130), (0, 10, 0, 3.4), "current", "on-state volts", ln(lambda i: .33 * i, 0, 9.5, BLUE, 3), ln(lambda i: 1 + .09 * i, .05, 9.5, RED, 3), tx(9.5, 3.1, "MOSFET", BLUE, "start", dx=8, w="bold"), tx(9.5, 1.85, "IGBT, SCR", RED, "start", dx=8, w="bold"), tx(0, 1, "1 V", RED, "end", dx=-8), tx(2.6, .35, "starts from zero", BLUE, "start", dx=14))
fig("aephe-2024-63", 420, 165, box(95, 45, 130, 40, "machine: E = 240 V", GREEN, 13), box(330, 95, 130, 40, "mains: 220 V", BLUE, 13), wire((160, 45), (185, 45)), resistor_h(185, 245, 45), T(215, 24, "0.2 Ω", CC, 13), vec(245, 45, 300, 72, RED, 3.2), T(290, 45, "100 A", RED, 14, "start", "bold"), T(215, 72, "falls by 20 V", RED, 13), T(210, 145, "higher gives, lower takes", CC, 14))
fig("apgcl-2023-50", 440, 185, *[[cline(o, 28, o, 160, GRAY, 5), cline(o - 38, 28, o + 38, 28, GRAY, 4)] for o in (110, 330)], [rect(76, 32 + 9 * k, 16, 6, BLUE, BLUE, .5) for k in range(5)], wire((14, 86), (84, 78), (206, 88), c=RED, width=2.6), T(150, 62, "hangs: weight", BLUE, 13, "start") if False else T(110, 176, "straight: suspension", BLUE, 14, w="bold"), [rect(296 - 13 * k, 40, 7, 16, GREEN, GREEN, .5) for k in range(5)], cline(304, 48, 328, 48, CC, 2), wire((240, 48), (222, 52), c=RED, width=2.6), vec(286, 78, 236, 78, RED, 3), T(262, 96, "full pull", RED, 13), T(330, 176, "dead end: strain", GREEN, 14, w="bold"))
fig("gate-2021-11", 430, 165, vec(20, 50, 78, 50, CC, 2.2), T(30, 34, "R", CC, 15, w="bold"), summer(90, 50), T(76, 38, "+", CC, 13), T(104, 72, "−", RED, 16), vec(101, 50, 185, 50, RED, 3), T(140, 32, "E", RED, 17, w="bold"), box(215, 50, 58, 34, "G", BLUE, 15), vec(245, 50, 390, 50, CC, 2.2), T(345, 32, "C = G E", BLUE, 14, w="bold"), wire((345, 50), (345, 125), (246, 125)), box(215, 125, 58, 34, "H", ORANGE, 15), wire((185, 125), (90, 125), (90, 75)), vec(90, 90, 90, 61, CC, 2.2), T(130, 143, "G H E", ORANGE, 14, w="bold"))


# ---------------- part 11: what the exam week mocks can still ask ----------------
fig("gate2017-s1-q58", 420, 200, rect(160, 55, 100, 90, GRAY, GRAY, .15), T(210, 100, "table", GRAY, 13), T(210, 165, "Murali", RED, 15, w="bold"), T(210, 36, "Srinivas", RED, 15, w="bold"), T(120, 100, "Rahul", BLUE, 15, w="bold"), T(300, 100, "Arul", BLUE, 15, w="bold"), dash(210, 48, 210, 150, RED), vec(190, 178, 128, 118, CC, 1.6), T(112, 158, "his left", CC, 12), vec(296, 84, 244, 42, CC, 1.6), T(310, 60, "Arul's right", CC, 12, "start"))
fig("gate2022-q2", 430, 150, *[[T(20, y, n, c, 16, "start", "bold"), cline(45, y, 395, y, GRAY, 1.2)] for y, n, c in ((40, "P", BLUE), (100, "Q", RED))], rect(45, 31, 98, 18, None, GRAY, .35), T(94, 20, "140 before", CC, 12), rect(143, 31, 252, 18, None, BLUE, .4), T(270, 20, "360 m", BLUE, 14, w="bold"), rect(45, 91, 336, 18, None, RED, .4), T(213, 124, "480 m in the same time", RED, 14, w="bold"), cline(395, 20, 395, 118, CC, 2.4), T(395, 136, "500 m", CC, 13), T(368, 76, "20 m", GREEN, 15, w="bold"))
fig("gate-2003-11", 420, 178, circle(95, 80, 12, RED, RED, .3, 2.2), [vec(*pol(95, 80, 14, a), *pol(95, 80, 48, a), RED, 1.6) for a in range(0, 360, 30)], T(95, 152, "one thin: field crowded", RED, 13, w="bold"), [circle(295 + dx, 80 + dy, 9, BLUE, BLUE, .3, 2.2) for dx in (-24, 24) for dy in (-24, 24)], circle(295, 80, 40, GREEN, None, .1, 1.6, "5 4"), [vec(*pol(295, 80, 43, a), *pol(295, 80, 66, a), BLUE, 1.6) for a in range(0, 360, 30)], T(295, 162, "bundle: like one fat one", BLUE, 13, w="bold"))
