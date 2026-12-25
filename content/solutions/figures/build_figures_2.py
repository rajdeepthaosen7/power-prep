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


def tk(x, s, c=CC):
    return lambda X, Y: tick(X(x), Y(0), s, True, c)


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
