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
