"""Figures for the GATE questions in the chapter question banks (SVG), drawn from the original papers.
Run: python3 build_banks.py [key ...]  (writes each SVG into its chapter's figures/ folder).
Sources: the official GATE EE papers (2009 to 2026) and the GATE solved-paper copies (2003 to 2005).
Lines and text use currentColor, so each figure works in light and dark mode."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import (ln, poly, path, dot, odot, coil, label, zig, bumps, gnd, arrowto, box, diode, battery_v,  # noqa: E402,F401
                     battery_h, csrc, vsrc, nmos, opamp, switch, scr, cap_h, cap_v, npn, and_right, or_right)

CONTENT = os.path.normpath(os.path.join(HERE, "..", ".."))
CH = {}      # figure key -> chapter folder (relative to content/)
FIGS = {}    # figure key -> function


def fig(key, chapter):
    def deco(fn):
        CH[key], FIGS[key] = chapter, fn
        return fn
    return deco


LINKED = {"q-gate2011-54", "q-gate2013-48"}  # two linked questions use it; a figure belongs to one question, so a copy "-s" is written


def save(key, d):
    out = os.path.join(CONTENT, CH[key], "figures")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, key + ".svg"), "w") as f:
        f.write(d)
    if key in LINKED:
        with open(os.path.join(out, key + "-s.svg"), "w") as f:
            f.write(d)


def circ(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>'


def dcsrc(x, y, r=14, plus_top=True):
    """DC voltage source: a circle with + and - inside."""
    a, b = ("+", "−") if plus_top else ("−", "+")
    return circ(x, y, r) + label(x, y - r * 0.42, a, size=12) + label(x, y + r * 0.5, b, size=12)


def diamond(x, y, r=16, kind="v", up=True):
    """Dependent source: a diamond with + and - (kind v) or an arrow (kind i) inside."""
    g = [poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], close=True, w=1.6)]
    if kind == "v":
        g += [label(x, y - r * 0.4, "+" if up else "−", size=11), label(x, y + r * 0.55, "−" if up else "+", size=11)]
    else:
        g += [arrowto(x, y + r * 0.55, x, y - r * 0.6, size=5) if up else arrowto(x, y - r * 0.55, x, y + r * 0.6, size=5)]
    return "\n".join(g)


def diamond_h(x, y, r=16, right=True):
    """Dependent current source on a horizontal wire, arrow pointing right (or left)."""
    g = [poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], close=True, w=1.6)]
    g += [arrowto(x - r * 0.55, y, x + r * 0.6, y, size=5) if right else arrowto(x + r * 0.55, y, x - r * 0.6, y, size=5)]
    return "\n".join(g)


def nand(x, cy, h=34):
    return and_right(x, cy, h=h, bubble=True)


# ---------------------------------------------------------------- GATE 2018
@fig("q-gate2018-4", "power-electronics/01-power-devices")
def g2018_4():
    """Thyristor, triac, GTO and MOSFET, each with the dc current I drawn entering at the bottom terminal."""
    g = []
    def cur(x, y):
        return arrowto(x, y + 26, x, y + 4, size=6) + label(x - 9, y + 18, "I", italic=True, anchor="end", size=12)
    # thyristor
    x = 60
    g += [ln(x, 20, x, 35), scr(x, 35, x, 75, gate_side=1), ln(x - 13, 67, x - 26, 67), ln(x, 75, x, 95), label(x + 8, 22, "A", anchor="start"),
          label(x + 10, 80, "K", anchor="start"), label(x - 30, 67, "G", anchor="end"), cur(x, 95), label(x, 150, "Thyristor", size=12)]
    # triac
    x = 175
    s = 9
    g += [ln(x, 20, x, 38), ln(x - 16, 38, x + 16, 38, w=1.8), ln(x - 16, 62, x + 16, 62, w=1.8),
          poly([(x - 16, 38), (x - 2, 38), (x - 9, 62)], close=True, w=1.5), poly([(x + 2, 62), (x + 16, 62), (x + 9, 38)], close=True, w=1.5),
          ln(x, 62, x, 95), ln(x - 9, 62, x - 22, 74), ln(x - 22, 74, x - 30, 74), label(x - 34, 78, "G", anchor="end"),
          label(x + 8, 22, "MT_1", anchor="start"), label(x + 10, 82, "MT_2", anchor="start"), cur(x, 95), label(x, 150, "Triac", size=12)]
    # GTO
    x = 290
    g += [ln(x, 20, x, 35), scr(x, 35, x, 75, gate_side=1), ln(x, 75, x, 95), label(x + 8, 22, "A", anchor="start"),
          ln(x - 13, 67, x - 26, 67), label(x + 10, 80, "K", anchor="start"), label(x - 30, 67, "G", anchor="end"),
          ln(x - 22, 62, x - 16, 72, w=1.4), ln(x - 22, 72, x - 16, 62, w=1.4), cur(x, 95), label(x, 150, "GTO", size=12)]
    # MOSFET
    a, p = nmos(410, 55)
    xs = p["s"][0]
    g += [a, ln(xs, 29, xs, 20), label(xs + 8, 22, "D", anchor="start"), ln(xs, 81, xs, 95), label(xs + 8, 88, "S", anchor="start"),
          label(p["g"][0] - 6, 55, "G", anchor="end"), cur(xs, 95), label(415, 150, "MOSFET", size=12)]
    save("q-gate2018-4", svg(470, 165, *g))


@fig("q-gate2018-14", "analog-digital/01-digital-basics")
def g2018_14():
    """NAND(A, B) and NAND(C, D) feed a third NAND gate whose output is Y."""
    g = [nand(60, 40), nand(60, 120), nand(170, 80)]
    for yy, s in [(30, "A"), (50, "B"), (110, "C"), (130, "D")]:
        g += [ln(30, yy, 60, yy), label(24, yy, s, anchor="end")]
    g += [ln(104, 40, 135, 40), ln(135, 40, 135, 70), ln(135, 70, 170, 70), ln(104, 120, 135, 120), ln(135, 120, 135, 90),
          ln(135, 90, 170, 90), ln(214, 80, 245, 80), label(252, 80, "Y", anchor="start")]
    save("q-gate2018-14", svg(275, 160, *g))


@fig("q-gate2018-19", "electric-circuits/10-two-port")
def g2018_19():
    """Port 1 + through 1 ohm (current I1) to node X; 1 ohm from X to the bottom wire; 1 ohm from X to port 2 +;
    a current source 2 I1 across that last 1 ohm, pushing current from X towards port 2."""
    yt, yb, xx = 110, 200, 170
    g = [dot(50, yt), dot(50, yb), label(40, yt, "+", anchor="end"), label(40, yb, "−", anchor="end"), label(38, 155, "V_1", anchor="end"),
         ln(50, yt, 80, yt), zig(80, yt, 140, yt), ln(140, yt, xx, yt), label(110, yt - 18, "1 Ω"), arrowto(100, yt + 16, 124, yt + 16),
         label(112, yt + 32, "I_1", italic=True), dot(xx, yt), zig(xx, yt, xx, yb), label(xx + 12, 155, "1 Ω", anchor="start"),
         ln(xx, yt, 200, yt), zig(200, yt, 260, yt), label(230, yt - 18, "1 Ω"), ln(260, yt, 290, yt), dot(290, yt),
         label(300, yt, "+", anchor="start"), label(302, 155, "V_2", anchor="start"), dot(290, yb), label(300, yb, "−", anchor="start"),
         ln(50, yb, 290, yb), dot(xx, yb),
         ln(185, yt, 185, 60), ln(185, 60, 212, 60), diamond_h(230, 60), ln(248, 60, 275, 60), ln(275, 60, 275, yt), dot(185, yt), dot(275, yt),
         label(230, 30, "2I_1", italic=True)]
    save("q-gate2018-19", svg(340, 220, *g))


@fig("q-gate2018-42", "engineering-maths/04-vector-calculus")
def g2018_42():
    """The arc C of the circle x^2 + y^2 = 9 from (3, 0) to (0, 3), traced anticlockwise."""
    ox, oy, r = 60, 190, 135
    g = [arrowto(40, oy, 260, oy), arrowto(ox, oy + 15, ox, 20), label(265, oy + 4, "x", italic=True, anchor="start"),
         label(ox + 10, 24, "y", italic=True, anchor="start"),
         path(f"M {ox + r} {oy} A {r} {r} 0 0 0 {ox} {oy - r}", w=2), label(ox + r, oy + 18, "(3, 0)", size=12),
         label(ox - 6, oy - r, "(0, 3)", anchor="end", size=12)]
    a = math.radians(55)
    px, py = ox + r * math.cos(a), oy - r * math.sin(a)
    tx, ty = -math.sin(a), -math.cos(a)
    g += [arrowto(px - tx * 8, py - ty * 8, px + tx * 2, py + ty * 2, size=8), label(px + 16, py - 8, "C", italic=True, anchor="start")]
    save("q-gate2018-42", svg(290, 215, *g))


def inv(x, y, w=24, h=20):
    """NOT gate pointing right with its input at (x, y); output at x + w + 8."""
    return poly([(x, y - h / 2), (x, y + h / 2), (x + w, y)], close=True, w=1.6) + odot(x + w + 4, y, 4)


def xor_box(cx, cy, w=56, h=44):
    return box(cx, cy, w, h, w_=1.6) + label(cx, cy, "XOR", size=12)


def term(x, y, s, side="left"):
    return odot(x, y) + label(x - 8 if side == "left" else x + 8, y, s, anchor="end" if side == "left" else "start")


# ---------------------------------------------------------------- electric circuits
@fig("q-gate2008-1", "electric-circuits/03-node-mesh")
def g2008_1():
    """Inductor across the top; two resistors along a middle line with node M between them; a voltage source on the
    left side, a capacitor from M down to the bottom wire and a current source on the right side."""
    l, r, t, m, b, mx = 50, 290, 40, 110, 200, 170
    g = [ln(l, t, 120, t), bumps(120, t, 220, n=4), ln(220, t, r, t), label(170, t - 18, "L", italic=True),
         ln(l, t, l, 140), dcsrc(l, 155), ln(l, 169, l, b), ln(l, m, 75, m), zig(75, m, 145, m), ln(145, m, mx, m), dot(l, m),
         label(110, m - 17, "R", italic=True), dot(mx, m), label(mx, m - 14, "M", size=12), ln(mx, m, 195, m), zig(195, m, 265, m),
         ln(265, m, r, m), label(230, m - 17, "R", italic=True), dot(r, m), cap_v(mx, m, b), label(mx + 16, 155, "C", italic=True, anchor="start"),
         ln(r, t, r, 140), csrc(r, 155), ln(r, 169, r, b), ln(l, b, r, b), dot(mx, b), dot(l, t), dot(r, t)]
    save("q-gate2008-1", svg(330, 220, *g))


@fig("q-gate2019-19", "electric-circuits/03-node-mesh")
def g2019_19():
    """20 V source feeds node X through 2 ohm (current I towards X); 2 A source up into X; 3 ohm from X to a 5I source."""
    t, b = 50, 200
    g = [ln(50, t, 50, 110), battery_v(50, 110, 140), ln(50, 140, 50, b), label(36, 125, "20 V", anchor="end"),
         ln(50, t, 80, t), zig(80, t, 150, t), label(115, t - 18, "2 Ω"), ln(150, t, 190, t), arrowto(60, t + 14, 84, t + 14, size=6),
         label(72, t + 28, "I", italic=True), dot(190, t), ln(190, t, 190, 110), csrc(190, 125, up=True), ln(190, 139, 190, b),
         label(208, 125, "2 A", anchor="start"), ln(190, t, 230, t), zig(230, t, 300, t), label(265, t - 18, "3 Ω"), ln(300, t, 340, t),
         ln(340, t, 340, 109), diamond(340, 125), ln(340, 141, 340, b), label(362, 125, "5I", italic=True, anchor="start"),
         ln(50, b, 340, b), dot(190, b)]
    save("q-gate2019-19", svg(400, 220, *g))


@fig("q-gate2021-16", "electric-circuits/03-node-mesh")
def g2021_16():
    """6 V source - 1 ohm - node Vx; 4 ohm Vx to ground; 2 ohm Vx to Vy; 2 A source up into Vy; 3 ohm Vy to the source beta Vx."""
    t, b = 60, 210
    g = [ln(40, t, 40, 120), battery_v(40, 120, 150), ln(40, 150, 40, b), label(26, 135, "6 V", anchor="end"),
         ln(40, t, 65, t), zig(65, t, 125, t), label(95, t - 18, "1 Ω"), ln(125, t, 150, t), dot(150, t), label(150, t - 16, "V_x", italic=True),
         zig(150, t, 150, b), label(162, 135, "4 Ω", anchor="start"), ln(150, t, 180, t), zig(180, t, 240, t), label(210, t - 18, "2 Ω"),
         ln(240, t, 270, t), dot(270, t), label(270, t - 16, "V_y", italic=True), ln(270, t, 270, 120), csrc(270, 135, up=True),
         ln(270, 149, 270, b), label(288, 135, "2 A", anchor="start"), ln(270, t, 300, t), zig(300, t, 360, t), label(330, t - 18, "3 Ω"),
         ln(360, t, 390, t), ln(390, t, 390, 119), diamond(390, 135), ln(390, 151, 390, b), label(412, 135, "βV_x", italic=True, anchor="start"),
         ln(40, b, 390, b), dot(150, b), dot(270, b), gnd(215, b)]
    save("q-gate2021-16", svg(460, 240, *g))


@fig("q-gate2017-2-21", "electric-circuits/10-two-port")
def g2017_2_21():
    """Bridged T: 1 - 4 ohm - N - 2 ohm - 2, 2 ohm from N to the common wire, and 2 ohm from 1 straight across to 2."""
    t, m, b = 40, 110, 210
    g = [ln(80, m, 80, t), ln(80, t, 145, t), zig(145, t, 215, t), ln(215, t, 280, t), ln(280, t, 280, m), label(180, t - 18, "2 Ω"),
         term(50, m, "1"), ln(53, m, 80, m), dot(80, m), ln(80, m, 100, m), zig(100, m, 160, m), ln(160, m, 180, m), label(130, m + 20, "4 Ω"),
         dot(180, m), ln(180, m, 200, m), zig(200, m, 260, m), ln(260, m, 280, m), label(230, m + 20, "2 Ω"), dot(280, m),
         ln(280, m, 307, m), term(310, m, "2", side="right"), zig(180, m, 180, b), label(194, 160, "2 Ω", anchor="start"),
         term(50, b, "1′"), ln(53, b, 307, b), dot(180, b), term(310, b, "2′", side="right")]
    save("q-gate2017-2-21", svg(345, 230, *g))


@fig("q-gate2020-25", "analog-digital/06-transistors-amplifiers")
def g2020_25():
    """MOS stack: gate metal, silicon dioxide, silicon and the body contact, all inside a dashed box."""
    x, w = 70, 200
    g = [box(x + w / 2, 40, w, 20), label(x + w / 2, 40, "GATE", size=12), box(x + w / 2, 70, w, 40), label(x + w / 2, 70, "Silicon Dioxide", size=12),
         box(x + w / 2, 140, w, 100), label(x + w / 2, 140, "Si", size=14), box(x + w / 2, 205, w, 30), label(x + w / 2, 205, "BODY", size=12),
         box(x + w / 2, 122, w + 40, 222, w_=1.4, dash=True)]
    save("q-gate2020-25", svg(340, 245, *g))


# ---------------------------------------------------------------- digital
def _or_option(key, a, b, nots):
    g = []
    for yy, s in [(40, a), (80, b)]:
        g += [label(22, yy, s, italic=True, anchor="end")]
        if nots:
            g += [ln(28, yy, 50, yy), inv(50, yy), ln(82, yy, 104, yy)]
        else:
            g += [ln(28, yy, 104, yy)]
        g += [ln(104, yy, 104, 60 + (yy - 60) * 0.25), ln(104, 60 + (yy - 60) * 0.25, 124, 60 + (yy - 60) * 0.25)]
    g += [or_right(120, 60), ln(160, 60, 185, 60), label(192, 60, "f", italic=True, anchor="start")]
    save(key, svg(210, 100, *g))


for _k, _a, _b, _n in [("a", "u", "w", True), ("b", "u", "w", False), ("c", "v", "x", True), ("d", "v", "x", False)]:
    fig("q-gate2025-37-" + _k, "analog-digital/01-digital-basics")(lambda k=_k, a=_a, b=_b, n=_n: _or_option("q-gate2025-37-" + k, a, b, n))


@fig("q-gate2017-2-10", "analog-digital/01-digital-basics")
def g2017_2_10():
    """NAND(P, NOT Q) and NAND(Q, R) feed a 3-input NAND together with Q itself; its output is Z."""
    g = [label(22, 40, "P", italic=True, anchor="end"), ln(28, 40, 150, 40), label(22, 100, "Q", italic=True, anchor="end"),
         ln(28, 100, 60, 100), dot(60, 100), ln(60, 100, 60, 60), ln(60, 60, 80, 60), inv(80, 60), ln(112, 60, 150, 60),
         nand(150, 50, h=40), ln(60, 100, 230, 100), ln(60, 100, 60, 140), dot(60, 140), ln(60, 140, 150, 140),
         label(22, 160, "R", italic=True, anchor="end"), ln(28, 160, 150, 160), nand(150, 150, h=40),
         ln(194, 50, 210, 50), ln(210, 50, 210, 88), ln(210, 88, 230, 88), ln(194, 150, 210, 150), ln(210, 150, 210, 112), ln(210, 112, 230, 112),
         nand(230, 100, h=44), ln(274, 100, 300, 100), label(307, 100, "Z", italic=True, anchor="start")]
    save("q-gate2017-2-10", svg(325, 180, *g))


@fig("q-gate2014-s3-q21", "analog-digital/01-digital-basics")
def g2014_s3_q21():
    """Two states. Q = 0 stays on 11/0 and goes to Q = 1 on 0X/1 or 10/1; Q = 1 stays on 0X/1 or 10/1 and goes back on 11/0."""
    r = 32
    g = [circ(90, 110, r), label(90, 110, "Q = 0", size=12), circ(290, 110, r), label(290, 110, "Q = 1", size=12),
         path("M 74 82 C 50 20, 130 20, 106 82"), arrowto(112, 70, 106, 82, size=7), label(90, 22, "11/0", size=12),
         path("M 274 82 C 250 20, 330 20, 306 82"), arrowto(312, 70, 306, 82, size=7), label(290, 14, "0X/1, 10/1", size=12),
         path("M 120 98 Q 190 70 260 98"), arrowto(250, 94, 260, 98, size=7), label(190, 66, "0X/1, 10/1", size=12),
         path("M 260 122 Q 190 150 120 122"), arrowto(130, 126, 120, 122, size=7), label(190, 156, "11/0", size=12)]
    save("q-gate2014-s3-q21", svg(380, 175, *g))


@fig("q-gate2011-24", "analog-digital/01-digital-basics")
def g2011_24():
    """X goes straight into one XOR input and through a NOT gate into the other; the XOR output is Y."""
    g = [label(22, 50, "X", italic=True, anchor="end"), ln(28, 50, 50, 50), dot(50, 50), ln(50, 50, 50, 30), ln(50, 30, 154, 30),
         ln(50, 50, 50, 90), ln(50, 90, 80, 90), inv(80, 90), ln(112, 90, 140, 90), ln(140, 90, 140, 50), ln(140, 50, 154, 50),
         or_right(150, 40, xor=True), ln(190, 40, 215, 40), label(222, 40, "Y", italic=True, anchor="start")]
    save("q-gate2011-24", svg(240, 110, *g))


@fig("q-gate2007-22", "analog-digital/01-digital-basics")
def g2007_22():
    """A XOR B and C XOR D feed a third XOR whose output is Y."""
    g = [xor_box(90, 50), xor_box(90, 140), xor_box(210, 95)]
    for yy, s in [(38, "A"), (62, "B"), (128, "C"), (152, "D")]:
        g += [ln(30, yy, 62, yy), label(24, yy, s, italic=True, anchor="end")]
    g += [ln(118, 50, 150, 50), ln(150, 50, 150, 83), ln(150, 83, 182, 83), ln(118, 140, 150, 140), ln(150, 140, 150, 107),
          ln(150, 107, 182, 107), ln(238, 95, 268, 95), label(275, 95, "Y", italic=True, anchor="start")]
    save("q-gate2007-22", svg(295, 180, *g))


@fig("q-gate2019-36", "analog-digital/01-digital-basics")
def g2019_36():
    """AND(NOT X, Y) and AND(X, NOT Y) feed an OR gate whose output is Z."""
    g = [label(22, 30, "X", italic=True, anchor="end"), ln(28, 30, 60, 30), dot(40, 30), inv(60, 30), ln(92, 30, 150, 30),
         label(22, 70, "Y", italic=True, anchor="end"), ln(28, 70, 150, 70), dot(55, 70),
         ln(40, 30, 40, 130), ln(40, 130, 150, 130), ln(55, 70, 55, 170), ln(55, 170, 90, 170), inv(90, 170), ln(122, 170, 150, 170),
         and_right(150, 50, h=56), and_right(150, 150, h=56), ln(186, 50, 210, 50), ln(210, 50, 210, 90), ln(210, 90, 234, 90),
         ln(186, 150, 210, 150), ln(210, 150, 210, 110), ln(210, 110, 234, 110), or_right(230, 100), ln(270, 100, 295, 100),
         label(302, 100, "Z", italic=True, anchor="start")]
    save("q-gate2019-36", svg(320, 195, *g))


@fig("q-gate2026-45", "analog-digital/01-digital-basics")
def g2026_45():
    """NOR(x, y, z); NOT y; AND(NOT y, x) and AND(NOT y, z) into an OR; a last AND of the NOR and OR outputs gives OUT."""
    g = []
    for s, yy in [("x", 30), ("y", 60), ("z", 90)]:
        g += [label(16, yy, s, italic=True, anchor="end"), ln(22, yy, 194, yy)]
    g += [or_right(190, 60, h=76, bubble=True),
          dot(40, 30), ln(40, 30, 40, 119), ln(40, 119, 200, 119),
          dot(60, 60), ln(60, 60, 60, 163), ln(60, 163, 80, 163), inv(80, 163), ln(112, 163, 140, 163), dot(140, 163),
          ln(140, 163, 140, 137), ln(140, 137, 200, 137), ln(140, 163, 140, 189), ln(140, 189, 200, 189),
          dot(50, 90), ln(50, 90, 50, 207), ln(50, 207, 200, 207),
          and_right(200, 128), and_right(200, 198),
          ln(236, 128, 255, 128), ln(255, 128, 255, 154), ln(255, 154, 274, 154),
          ln(236, 198, 255, 198), ln(255, 198, 255, 172), ln(255, 172, 274, 172), or_right(270, 163),
          ln(238, 60, 330, 60), ln(330, 60, 330, 100), ln(330, 100, 360, 100),
          ln(310, 163, 340, 163), ln(340, 163, 340, 118), ln(340, 118, 360, 118), and_right(360, 109),
          ln(396, 109, 420, 109), label(426, 109, "OUT", anchor="start", size=12)]
    save("q-gate2026-45", svg(470, 228, *g))


def frac(cx, cy, num, den, size=13):
    w = max(len(num), len(den)) * size * 0.55
    return label(cx, cy - 10, num, size=size) + ln(cx - w / 2, cy, cx + w / 2, cy, w=1.2) + label(cx, cy + 11, den, size=size)


def axes(ox, oy, x0, x1, y0, y1, xl="x", yl="y"):
    """Arrowed axes through (ox, oy); x from x0 to x1, y from y0 (bottom) to y1 (top), in pixels."""
    return (arrowto(x0, oy, x1, oy, size=7) + arrowto(ox, y0, ox, y1, size=7) + label(x1 + 6, oy + 2, xl, italic=True, anchor="start") +
            label(ox + 8, y1 + 4, yl, italic=True, anchor="start"))


def sumj(x, y, r=12):
    return circ(x, y, r) + ln(x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7, w=1.2) + ln(x - r * 0.7, y + r * 0.7, x + r * 0.7, y - r * 0.7, w=1.2)


# ---------------------------------------------------------------- machines, control, measurements
@fig("q-gate2026-22", "electrical-machines/09-synchronous-machines-grid")
def g2026_22():
    """Single-line diagram: a synchronous generator feeds an infinite bus; P = 50 MW flows to the bus; the stator current is I_s."""
    y = 80
    g = [vsrc(60, y, r=22), ln(82, y, 300, y), ln(108, y + 8, 116, y - 8, w=1.3), ln(114, y + 8, 122, y - 8, w=1.3), ln(120, y + 8, 128, y - 8, w=1.3),
         ln(300, 35, 300, 125, w=4), label(300, 145, "Infinite bus", size=12), arrowto(150, y - 22, 240, y - 22, size=7),
         label(195, y - 38, "P = 50 MW", size=12), arrowto(150, y + 20, 210, y + 20, size=7), label(225, y + 22, "Ī_s", italic=True, anchor="start")]
    save("q-gate2026-22", svg(360, 160, *g))


@fig("q-gate2007-8", "control-systems/03-stability-routh")
def g2007_8():
    """u1 into summer 1 (+); block (s - 1)/(s + 2) down into summer 2 (+); u2 into summer 2 (+); summer 2 output goes back
    through 1/(s - 1) to summer 1 (-)."""
    y1, y2 = 50, 140
    g = [label(4, y1, "u_1", italic=True, anchor="start"), arrowto(28, y1, 68, y1), sumj(80, y1), label(60, y1 - 12, "+", size=12),
         arrowto(92, y1, 135, y1), box(180, y1, 90, 46), frac(180, y1, "s − 1", "s + 2"), ln(225, y1, 280, y1), arrowto(280, y1, 280, y2 - 12),
         label(290, y2 - 22, "+", size=12, anchor="start"), sumj(280, y2), arrowto(350, y2, 292, y2), label(356, y2, "u_2", italic=True, anchor="start"),
         label(300, y2 + 14, "+", size=12, anchor="start"), arrowto(268, y2, 225, y2), box(180, y2, 90, 46), frac(180, y2, "1", "s − 1"),
         ln(135, y2, 80, y2), arrowto(80, y2, 80, y1 + 12), label(90, y1 + 24, "−", size=13, anchor="start")]
    save("q-gate2007-8", svg(390, 175, *g))


@fig("q-gate2026-29", "control-systems/05-frequency-response")
def g2026_29():
    """Asymptotic Bode magnitude: a -20 dB/decade line meets 0 dB at w0 and then stays flat at 0 dB."""
    ox, oy, w0 = 60, 150, 210
    g = [arrowto(ox, oy, 360, oy, size=7), arrowto(ox, 200, ox, 25, size=7), label(366, oy + 2, "ω", italic=True, anchor="start"),
         label(ox, 15, "|G(jω)| (dB)", size=12), label(ox - 8, oy, "0 dB", anchor="end", size=12),
         ln(ox + 10, oy - 110, w0, oy, w=2.4), ln(w0, oy, 345, oy, w=2.4), ln(w0, oy - 4, w0, oy + 4), label(w0, oy + 18, "ω_0", italic=True),
         label(160, 62, "−20 dB/decade", anchor="start", size=12)]
    save("q-gate2026-29", svg(390, 215, *g))


@fig("q-gate2009-2", "measurements/01-measurement-basics")
def g2009_2():
    """Input -> G1 -> G2 -> 1/G3 -> Output."""
    y = 40
    g = [label(10, y, "Input", anchor="start", size=12), arrowto(52, y, 80, y), box(110, y, 60, 40), label(110, y, "G_1", italic=True),
         arrowto(140, y, 170, y), box(200, y, 60, 40), label(200, y, "G_2", italic=True), arrowto(230, y, 260, y), box(290, y, 60, 40),
         frac(290, y, "1", "G_3"), arrowto(320, y, 350, y), label(356, y, "Output", anchor="start", size=12)]
    save("q-gate2009-2", svg(410, 80, *g))


# ---------------------------------------------------------------- engineering maths
@fig("q-gate2017-1-28", "engineering-maths/05-complex-variables")
def g2017_1_28():
    """The straight line C from (0, 0) to (1, i)."""
    ox, oy, u = 50, 180, 140
    g = [axes(ox, oy, 30, 240, 200, 20), ln(ox, oy, ox + u, oy - u, w=2), ln(ox + u, oy, ox + u, oy - u, dash=True),
         ln(ox, oy - u, ox + u, oy - u, dash=True), label(ox + u, oy + 16, "1"), label(ox - 8, oy - u, "i", italic=True, anchor="end"),
         label(ox - 6, oy + 14, "(0, 0)", anchor="end", size=12), label(ox + u + 6, oy - u - 12, "(1, i)", anchor="start", size=12),
         arrowto(ox + u * 0.45, oy - u * 0.45, ox + u * 0.6, oy - u * 0.6, size=8), label(ox + u * 0.45 - 12, oy - u * 0.6, "C", italic=True)]
    save("q-gate2017-1-28", svg(270, 215, *g))


def _unit(key, r, ang, name, pointer=False):
    ox, oy, R = 110, 110, 70
    a = math.radians(ang)
    px, py = ox + R * r * math.cos(a), oy - R * r * math.sin(a)
    g = [arrowto(20, oy, 205, oy, size=7), arrowto(ox, 205, ox, 15, size=7), label(210, oy + 2, "Re", anchor="start", size=12),
         label(ox + 8, 18, "Im", anchor="start", size=12), circ(ox, oy, R), dot(px, py, 3.5), label(px + 8, py - 10, name, italic=True, anchor="start")]
    if pointer:
        b = math.radians(-45)
        cx, cy = ox + R * math.cos(b), oy - R * math.sin(b)
        g += [ln(cx, cy, cx + 30, cy + 30, w=1.1), label(cx + 32, cy + 40, "Unit circle", anchor="start", size=12)]
    save(key, svg(260 if pointer else 240, 220, *g))


fig("q-gate2011-14", "engineering-maths/05-complex-variables")(lambda: _unit("q-gate2011-14", 0.6, 40, "z", pointer=True))
for _k, _r, _a in [("a", 0.6, -40), ("b", 1.4, -140), ("c", 0.6, 140), ("d", 1.4, -40)]:
    fig("q-gate2011-14-" + _k, "engineering-maths/05-complex-variables")(lambda k=_k, r=_r, a=_a: _unit("q-gate2011-14-" + k, r, a, "y"))


@fig("q-gate2023-62", "engineering-maths/02-calculus")
def g2023_62():
    """The cardioid r = 1 + cos(theta): its point at the origin, reaching x = 2 on the right."""
    ox, oy, u = 60, 130, 70
    pts = []
    for i in range(0, 361, 3):
        t = math.radians(i)
        r = 1 + math.cos(t)
        pts.append((ox + u * r * math.cos(t), oy - u * r * math.sin(t)))
    g = [axes(ox, oy, 20, 210, 245, 15), poly(pts, w=2), label(ox + 2 * u + 4, oy + 14, "2", anchor="start"), label(ox - 6, oy + 14, "O", anchor="end")]
    save("q-gate2023-62", svg(240, 255, *g))


@fig("q-gate2017-1-17", "engineering-maths/02-calculus")
def g2017_1_17():
    """Region R between x = 1 and x = 5, above the x-axis and below y = 2x (from (1, 2) to (5, 10))."""
    ox, oy, sx, sy = 50, 230, 40, 20
    X = lambda v: ox + v * sx
    Y = lambda v: oy - v * sy
    g = [axes(ox, oy, 30, 290, 245, 10), poly([(X(1), Y(0)), (X(1), Y(2)), (X(5), Y(10)), (X(5), Y(0))], w=2),
         ln(ox, Y(2), X(1), Y(2), dash=True), ln(ox, Y(10), X(5), Y(10), dash=True), label(X(1), oy + 15, "1"), label(X(5), oy + 15, "5"),
         label(ox - 8, Y(2), "2", anchor="end"), label(ox - 8, Y(10), "10", anchor="end"), label(X(3.4), Y(3), "R", italic=True, size=15)]
    save("q-gate2017-1-17", svg(310, 255, *g))


@fig("q-gate2020-44", "engineering-maths/04-vector-calculus")
def g2020_44():
    """The parabola y = x^2 from (-1, 1) through the origin to (2, 4), traced in that direction."""
    ox, oy, sx, sy = 110, 200, 60, 40
    X = lambda v: ox + v * sx
    Y = lambda v: oy - v * sy
    pts = [(X(-1 + i * 0.05), Y((-1 + i * 0.05) ** 2)) for i in range(61)]
    g = [axes(ox, oy, 30, 270, 215, 15), poly(pts, w=2), dot(X(-1), Y(1)), dot(X(2), Y(4)),
         ln(X(-1), oy, X(-1), Y(1), dash=True), ln(X(2), oy, X(2), Y(4), dash=True), ln(ox, Y(4), X(2), Y(4), dash=True),
         label(X(-1) - 6, Y(1) - 12, "(−1, 1)", anchor="end", size=12), label(X(2) + 6, Y(4) - 4, "(2, 4)", anchor="start", size=12),
         label(X(-1), oy + 15, "−1"), label(X(2), oy + 15, "2"), label(ox - 8, Y(4), "4", anchor="end"), ln(X(-1), Y(1), ox, Y(1), dash=True),
         label(ox + 8, Y(1), "1", anchor="start")]
    for v in (-0.55, 1.35):
        d = 0.08
        g += [arrowto(X(v - d), Y((v - d) ** 2), X(v + d), Y((v + d) ** 2), size=8)]
    g += [label(X(1.35) - 16, Y(1.35 ** 2) - 6, "C", italic=True, anchor="end")]
    save("q-gate2020-44", svg(300, 230, *g))


@fig("q-gate2023-24", "engineering-maths/01-linear-algebra")
def g2023_24():
    """Vector u from the origin to (4, 3) and vector v from the origin to (5, 0)."""
    ox, oy, s = 40, 170, 40
    X = lambda v: ox + v * s
    Y = lambda v: oy - v * s
    g = [axes(ox, oy, 25, 270, 190, 20), arrowto(ox, oy, X(4), Y(3), w=2, size=9), arrowto(ox, oy + 0.5, X(5), oy + 0.5, w=2.4, size=9),
         ln(X(4), oy, X(4), Y(3), dash=True), ln(ox, Y(3), X(4), Y(3), dash=True), label(X(2) - 8, Y(1.5) - 10, "u", italic=True, anchor="end"),
         label(X(2.5), oy + 16, "v", italic=True), label(X(4) + 8, Y(3) - 8, "(4, 3)", anchor="start", size=12),
         label(X(5) + 4, oy - 14, "(5, 0)", anchor="start", size=12)]
    save("q-gate2023-24", svg(300, 205, *g))



def hatch(x1, y1, x2, y2, dx, dy, step=8):
    """Short slanted hatch strokes along the line (x1, y1)-(x2, y2), each going (dx, dy) from it."""
    L = math.hypot(x2 - x1, y2 - y1)
    n = int(L // step)
    return "\n".join(ln(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n, x1 + (x2 - x1) * i / n + dx, y1 + (y2 - y1) * i / n + dy, w=1.1)
                     for i in range(n + 1))


def zbox(cx, cy, w=36, h=14, vertical=False):
    return box(cx, cy, h if vertical else w, w if vertical else h, w_=1.5)


def xfmr(x1, x2, y0, y1, turns=4):
    """Two facing coils (primary at x1 bulging right, secondary at x2 bulging left) with a two-line core between."""
    m = (x1 + x2) / 2
    return coil(x1, y0, y1, turns, side=1) + coil(x2, y0, y1, turns, side=-1) + ln(m - 2, y0 + 2, m - 2, y1 - 2, w=1.3) + ln(m + 2, y0 + 2, m + 2, y1 - 2, w=1.3)


# ---------------------------------------------------------------- 2015 coupled circuits
@fig("q-gate2015-s2-30", "electric-circuits/09-coupled-circuits")
def g2015_s2_30():
    """Input; C = 10 uF in series with the primary of a 1 : b ideal transformer; its secondary feeds L = 1 mH in series with
    the primary of a 1 : a ideal transformer, whose secondary is loaded by R = 2.5 ohm."""
    t, b = 50, 140
    g = [arrowto(10, t, 34, t, size=7), label(22, t - 26, "Z_in", italic=True), ln(34, t, 50, t), cap_h(50, 100, t), label(75, t - 22, "C = 10 μF", size=12),
         ln(100, t, 130, t), ln(130, t, 130, 60), xfmr(130, 162, 60, 130), ln(130, 130, 130, b), ln(10, b, 130, b),
         ln(162, 60, 162, t), ln(162, t, 190, t), bumps(190, t, 250, n=4), label(220, t - 22, "L = 1 mH", size=12), ln(250, t, 280, t),
         ln(280, t, 280, 60), xfmr(280, 312, 60, 130), ln(280, 130, 280, b), ln(162, 130, 162, b), ln(162, b, 280, b),
         ln(312, 60, 312, t), ln(312, t, 360, t), zig(360, t, 360, b), ln(312, 130, 312, b), ln(312, b, 360, b),
         label(372, 95, "R = 2.5 Ω", anchor="start", size=12), label(146, b + 18, "1 : b", size=12), label(296, b + 18, "1 : a", size=12)]
    save("q-gate2015-s2-30", svg(440, 170, *g))


# ---------------------------------------------------------------- power systems
@fig("q-gate2024-19", "power-systems/04-distribution")
def g2024_19():
    """Ring of four buses: source bus at the top; b1 to the left bus, b2 to the right bus, b3 left to bottom, b4 right to bottom;
    each load bus draws I."""
    g = [vsrc(200, 28, r=14), ln(200, 42, 200, 62), ln(170, 62, 230, 62, w=4),
         ln(60, 150, 120, 150, w=4), ln(280, 150, 340, 150, w=4), ln(170, 238, 230, 238, w=4),
         ln(185, 62, 105, 150), ln(215, 62, 295, 150), ln(105, 150, 185, 238), ln(295, 150, 215, 238),
         label(130, 95, "b_1", italic=True), label(270, 95, "b_2", italic=True), label(130, 205, "b_3", italic=True), label(270, 205, "b_4", italic=True),
         arrowto(75, 150, 75, 185, size=7), label(68, 180, "I", italic=True, anchor="end"), arrowto(325, 150, 325, 185, size=7),
         label(333, 180, "I", italic=True, anchor="start"), arrowto(200, 238, 200, 272, size=7), label(208, 266, "I", italic=True, anchor="start")]
    save("q-gate2024-19", svg(400, 285, *g))


@fig("q-gate2010-14", "power-systems/17-hvdc-facts")
def g2010_14():
    """HVDC link: AC system A, rectifier (dc terminals A over B), top line A - L - R - I - L - C, inverter (C over D), AC system B."""
    t, b = 70, 150
    def thy(cx, cy):
        return scr(cx - 14, cy, cx + 14, cy, size=10)
    g = [box(45, 110, 70, 60), label(45, 100, "AC", size=12), label(45, 118, "System A", size=11), ln(80, 110, 130, 110),
         box(160, 110, 60, 90), thy(160, 110), label(160, 170, "Rectifier", size=12), ln(190, t, 230, t), ln(190, b, 470, b),
         dot(205, t), dot(205, b), label(205, t - 14, "A"), label(205, b + 14, "B"), arrowto(218, b - 8, 218, t + 8, size=7), label(224, 110, "V_AB", italic=True, anchor="start", size=12),
         bumps(240, t, 280, n=3), ln(230, t, 240, t), ln(280, t, 290, t), zig(290, t, 340, t), ln(340, t, 400, t), arrowto(350, t - 12, 380, t - 12, size=6),
         label(365, t - 25, "I", italic=True), bumps(400, t, 440, n=3), ln(440, t, 470, t), dot(455, t), dot(455, b), label(455, t - 14, "C"), label(455, b + 14, "D"),
         arrowto(442, b - 8, 442, t + 8, size=7), label(436, 110, "V_CD", italic=True, anchor="end", size=12), label(265, t - 22, "L", italic=True),
         label(315, t - 22, "R", italic=True), label(420, t - 22, "L", italic=True),
         box(500, 110, 60, 90), scr(514, 110, 486, 110, size=10), label(500, 170, "Inverter", size=12), ln(530, 110, 580, 110), box(615, 110, 70, 60),
         label(615, 100, "AC", size=12), label(615, 118, "System B", size=11), arrowto(250, 22, 420, 22, size=8), label(335, 10, "Power Flow", size=12)]
    save("q-gate2010-14", svg(665, 190, *g))


@fig("q-gate2010-20", "power-systems/14-unsymmetrical-faults")
def g2010_20():
    """Three-phase transformer: primary R, Y, B in star with the star point not earthed; secondary r, y, b in delta."""
    cx, cy = 90, 110
    g = []
    for ang, name in [(90, "R"), (210, "Y"), (330, "B")]:
        a = math.radians(ang)
        x0, y0 = cx + 12 * math.cos(a), cy - 12 * math.sin(a)
        x1, y1 = cx + 70 * math.cos(a), cy - 70 * math.sin(a)
        g += [ln(cx, cy, x0, y0), zig(x0, y0, x1, y1, n=6, amp=6, lead=0.05), odot(x1 + 6 * math.cos(a), y1 - 6 * math.sin(a)),
              label(x1 + 20 * math.cos(a), y1 - 20 * math.sin(a), name)]
    g += [dot(cx, cy), label(cx, cy + 34, "N (not earthed)", size=11)]
    px, py = 300, 110
    pts = [(px + 70 * math.cos(math.radians(a)), py - 70 * math.sin(math.radians(a))) for a in (90, 210, 330)]
    for i in range(3):
        (xa, ya), (xb, yb) = pts[i], pts[(i + 1) % 3]
        g += [zig(xa, ya, xb, yb, n=8, amp=6, lead=0.15)]
    for (x, y), name in zip(pts, ["r", "y", "b"]):
        g += [dot(x, y), label(x + (12 if x >= px else -12), y - 10, name, anchor="start" if x >= px else "end")]
    g += [label(cx, 215, "Primary: star", size=12), label(px, 215, "Secondary: delta", size=12)]
    save("q-gate2010-20", svg(400, 230, *g))


def _zero_seq(key):
    """Zero-sequence option: terminals R (left) and r (right) over the reference bus G, with Z0 joined as the option says."""
    y, gy = 40, 120
    g = [odot(30, y), label(20, y, "R", anchor="end"), odot(270, y), label(280, y, "r", anchor="start"), ln(30, gy, 270, gy, w=3),
         label(150, gy + 18, "G", size=12)]
    if key.endswith("-a"):
        g += [ln(34, y, 120, y), zbox(150, y, w=60), label(150, y - 18, "Z_0", italic=True), ln(180, y, 266, y)]
    elif key.endswith("-b"):
        g += [ln(34, y, 120, y), zbox(150, y, w=60), label(150, y - 18, "Z_0", italic=True), ln(180, y, 200, y), odot(203, y)]
    elif key.endswith("-c"):
        g += [ln(34, y, 120, y), zbox(150, y, w=60), label(150, y - 18, "Z_0", italic=True), ln(180, y, 200, y), ln(200, y, 200, gy), dot(200, gy)]
    else:
        g += [ln(266, y, 180, y), zbox(150, y, w=60), label(150, y - 18, "Z_0", italic=True), ln(120, y, 100, y), ln(100, y, 100, gy), dot(100, gy)]
    save(key, svg(300, 145, *g))


for _k in "abcd":
    fig("q-gate2010-20-" + _k, "power-systems/14-unsymmetrical-faults")(lambda k=_k: _zero_seq("q-gate2010-20-" + k))


@fig("q-gate2010-42", "power-systems/02-overhead-lines")
def g2010_42():
    """Earthed cross-arm at the top and tower on the left; two 5C discs in series from the cross-arm down to the conductor,
    a capacitance C from the link between them to the tower; e2 across the upper disc, e1 across the lower."""
    sx = 200
    g = [ln(50, 30, 260, 30, w=2.5), hatch(50, 30, 260, 30, 8, -8), ln(50, 30, 50, 260, w=2.5), hatch(50, 40, 50, 260, -8, 8),
         label(155, 12, "Cross-arm", size=11), label(32, 270, "Tower", size=11),
         cap_v(sx, 30, 120), label(sx - 16, 75, "5C", anchor="end"), dot(sx, 120), label(sx + 10, 128, "Link", anchor="start", size=11),
         cap_v(sx, 120, 210), label(sx - 16, 165, "5C", anchor="end"), ln(sx, 210, sx, 225), box(sx, 235, 30, 20), label(sx, 262, "Conductor", size=11),
         cap_h(50, sx, 120), label(125, 100, "C"),
         arrowto(240, 112, 240, 40, size=7), label(248, 76, "e_2", italic=True, anchor="start"),
         arrowto(240, 202, 240, 128, size=7), label(248, 165, "e_1", italic=True, anchor="start")]
    save("q-gate2010-42", svg(290, 280, *g))


@fig("q-gate2017-1-10", "power-systems/09-load-flow")
def g2017_1_10():
    """Bus-1 (generator) to Bus-2 through jq; Bus-1 to Bus-3 through jr; Bus-2 to Bus-3 through jp; loads at Bus-2 and Bus-3."""
    g = [vsrc(30, 75, r=16), ln(46, 75, 80, 75), ln(80, 40, 80, 110, w=4), label(80, 28, "Bus-1", size=12),
         ln(300, 40, 300, 110, w=4), label(300, 28, "Bus-2", size=12), ln(80, 55, 300, 55), label(190, 42, "jq", italic=True),
         ln(300, 100, 330, 100), arrowto(330, 100, 330, 140, size=7),
         ln(150, 220, 230, 220, w=4), label(140, 222, "Bus-3", size=12, anchor="end"),
         ln(80, 95, 165, 220), label(112, 165, "jr", italic=True, anchor="end"), ln(300, 95, 215, 220), label(268, 165, "jp", italic=True, anchor="start"),
         ln(205, 220, 205, 235), arrowto(205, 235, 205, 262, size=7)]
    save("q-gate2017-1-10", svg(370, 275, *g))


@fig("q-gate2017-2-15", "power-systems/09-load-flow")
def g2017_2_15():
    """Bus 1 - series impedance Z - ideal phase-shifting transformer 1 : alpha (dashed box) - Bus 2; common lower wire earthed."""
    t, b = 70, 170
    g = [label(30, t - 14, "Bus 1", anchor="start", size=12), ln(20, t, 90, t), zbox(115, t, w=50, h=16), label(115, t - 20, "Z", italic=True),
         ln(140, t, 200, t), ln(200, t, 200, 85), xfmr(200, 232, 85, 155), ln(200, 155, 200, b), ln(232, 85, 232, t), ln(232, t, 320, t),
         label(310, t - 14, "Bus 2", anchor="end", size=12), ln(232, 155, 232, b), ln(20, b, 200, b), ln(232, b, 320, b),
         box(216, 118, 70, 100, dash=True), label(216, 80, "1 : α", italic=True, size=12), label(216, 34, "Ideal", size=12), label(216, 50, "transformer", size=12),
         ln(185, b, 185, 182), ln(185, 182, 247, 182), ln(247, 182, 247, b), gnd(216, 182)]
    g = [x for x in g if x != ln(200, 155, 200, b) and x != ln(232, 155, 232, b)]
    g += [ln(200, 155, 200, b), ln(232, 155, 232, b)]
    save("q-gate2017-2-15", svg(340, 210, *g))


def _ic_panel(ox, oy, w, h, pmax, cmin, cmax, p1, c1, p2, c2, title, caption, solid=True):
    """One incremental-cost panel with axes, the line from (p1, c1) to (p2, c2) and dashed guides."""
    X = lambda p: ox + p / pmax * w
    Y = lambda c: oy - (c - cmin) / (cmax - cmin) * h
    return [arrowto(ox, oy, ox + w + 20, oy, size=6), arrowto(ox, oy, ox, oy - h - 30, size=6), label(ox + w + 26, oy, "P", italic=True, anchor="start"),
            label(ox + 6, oy - h - 34, title, anchor="start", size=11), ln(X(p1), Y(c1), X(p2), Y(c2), w=2),
            ln(ox, Y(c1), X(p1), Y(c1), dash=True), ln(ox, Y(c2), X(p2), Y(c2), dash=True), ln(X(p1), oy, X(p1), Y(c1), dash=True),
            ln(X(p2), oy, X(p2), Y(c2), dash=True), label(ox - 5, Y(c1), str(c1), anchor="end", size=11), label(ox - 5, Y(c2), str(c2), anchor="end", size=11),
            label(X(p1), oy + 13, f"{p1} MW", size=11), label(X(p2), oy + 13, f"{p2} MW", size=11), label(ox + w / 2, oy + 32, caption, size=12)]


@fig("q-gate2007-4", "power-systems/10-economic-dispatch")
def g2007_4():
    """Incremental cost (Rs/MWhr) against P. Generator A: 450 at 200 MW (minimum) to 600 at 450 MW (maximum).
    Generator B: 650 at 150 MW (minimum) to 800 at 400 MW (maximum)."""
    g = _ic_panel(45, 190, 190, 120, 520, 300, 820, 200, 450, 450, 600, "Incremental cost Rs/MWhr", "Generator A")
    g += _ic_panel(330, 190, 190, 120, 520, 300, 820, 150, 650, 400, 800, "Incremental cost Rs/MWhr", "Generator B")
    save("q-gate2007-4", svg(580, 235, *g))


@fig("q-gate2012-21", "power-systems/10-economic-dispatch")
def g2012_21():
    """G1 at bus 1 feeds bus 2 through a line; G2 at bus 2; the load P_D = 40 MW is at bus 2."""
    g = [vsrc(40, 80, r=18), ln(58, 80, 110, 80), ln(110, 40, 110, 120, w=4), label(110, 28, "Bus 1", size=12), arrowto(64, 100, 100, 100, size=6),
         label(82, 114, "P_G1", italic=True, size=12), label(40, 112, "G_1", size=12), ln(110, 60, 290, 60), ln(290, 40, 290, 120, w=4),
         label(290, 28, "Bus 2", size=12), ln(290, 80, 342, 80), vsrc(360, 80, r=18), arrowto(336, 100, 300, 100, size=6),
         label(318, 114, "P_G2", italic=True, size=12), label(360, 112, "G_2", size=12), ln(290, 110, 250, 110), arrowto(250, 110, 250, 150, size=7),
         label(250, 166, "P_D = 40 MW", size=12)]
    save("q-gate2012-21", svg(400, 180, *g))


@fig("q-gate2024-34", "power-systems/10-economic-dispatch")
def g2024_34():
    """Incremental cost (Rs/MWh) against power (MW), 0 to 160 MW. Gen A: 8000 at 0 to 11200 at 160 (solid).
    Gen B: 6000 at 0 to 12400 at 160 (dashed). They cross at 100 MW, 10000 Rs/MWh."""
    ox, oy, w, h = 80, 210, 320, 180
    X = lambda p: ox + p / 160 * w
    Y = lambda c: oy - (c - 5000) / 8000 * h
    g = []
    for p in range(0, 161, 20):
        g += [f'<line x1="{X(p):.1f}" y1="{oy}" x2="{X(p):.1f}" y2="{Y(13000):.1f}" stroke="currentColor" stroke-width="0.6" opacity="0.35"/>',
              label(X(p), oy + 13, str(p), size=11)]
    for c in range(5000, 13001, 1000):
        g += [f'<line x1="{ox}" y1="{Y(c):.1f}" x2="{X(160):.1f}" y2="{Y(c):.1f}" stroke="currentColor" stroke-width="0.6" opacity="0.35"/>',
              label(ox - 5, Y(c), str(c), anchor="end", size=11)]
    g += [ln(ox, oy, X(160), oy, w=1.4), ln(ox, oy, ox, Y(13000), w=1.4), ln(X(0), Y(8000), X(160), Y(11200), w=2.2),
          ln(X(0), Y(6000), X(160), Y(12400), w=2.2, dash=True), label(X(150), Y(10600) + 18, "Gen A", size=12),
          label(X(140), Y(12000) - 12, "Gen B", size=12, anchor="end"), label(ox + w / 2, oy + 32, "Power (MW)", size=12),
          f'<text x="16" y="{oy - h / 2:.1f}" font-size="12" text-anchor="middle" fill="currentColor" transform="rotate(-90 16 {oy - h / 2:.1f})">Incremental cost (Rs/MWh)</text>']
    save("q-gate2024-34", svg(420, 255, *g))


# ---------------------------------------------------------------- power electronics
def igbt(x, y):
    """IGBT with a vertical gate plate at x, collector up, emitter down, gate lead to the left. Returns (svg, pins)."""
    g = [ln(x, y - 13, x, y + 13, w=2.2), ln(x - 6, y - 10, x - 6, y + 10, w=1.6), ln(x - 6, y, x - 22, y), ln(x, y - 6, x + 16, y - 16),
         ln(x + 16, y - 16, x + 16, y - 28), arrowto(x, y + 6, x + 16, y + 16, size=6), ln(x + 16, y + 16, x + 16, y + 28)]
    return "\n".join(g), {"c": (x + 16, y - 28), "e": (x + 16, y + 28), "g": (x - 22, y)}


def mosfet_bd(x, y):
    """n-MOSFET with its body diode (anode at the source). Returns (svg, pins d, s)."""
    a, p = nmos(x, y)
    dx = p["d"][0]
    return a + ln(dx, y - 20, dx + 22, y - 20) + diode(dx + 22, y + 20, dx + 22, y - 20, size=9) + ln(dx, y + 20, dx + 22, y + 20), p


@fig("q-gate2014-s1-q25", "power-electronics/01-power-devices")
def g2014_s1_q25():
    """Four switches between terminals a (top) and b (bottom): (i) IGBT with an anti-parallel diode; (ii) IGBT with a series
    diode pointing the same way; (iii) thyristor; (iv) thyristor with an anti-parallel diode."""
    g = []
    def ends(x, s):
        return [odot(x, 20), label(x + 9, 20, "a", anchor="start", italic=True), odot(x, 190), label(x + 9, 190, "b", anchor="start", italic=True),
                label(x, 214, s, size=12)]
    a, p = igbt(54, 105)
    cx = p["c"][0]
    g += [a, ln(cx, 24, cx, 77), ln(cx, 133, cx, 186), ln(cx, 60, cx + 28, 60), diode(cx + 28, 150, cx + 28, 60, size=9), ln(cx, 150, cx + 28, 150)] + ends(cx, "(i)")
    a, p = igbt(164, 85)
    cx = p["c"][0]
    g += [a, ln(cx, 24, cx, 57), diode(cx, 113, cx, 186, size=10)] + ends(cx, "(ii)")
    x = 270
    g += [scr(x, 24, x, 186, size=11), ln(x - 14, 120, x - 26, 120)] + ends(x, "(iii)")
    g = [s for s in g if s != ln(x - 14, 120, x - 26, 120)]
    x = 370
    g += [scr(x, 24, x, 186, size=11), ln(x, 60, x + 30, 60), diode(x + 30, 150, x + 30, 60, size=9), ln(x, 150, x + 30, 150)] + ends(x, "(iv)")
    save("q-gate2014-s1-q25", svg(430, 225, *g))


@fig("q-gate2014-s2-q55", "power-electronics/01-power-devices")
def g2014_s2_q55():
    """100 V dc source; the SCR on the top wire; then 500 ohm in series with 200 mH down the middle, and R on the far right."""
    t, b = 40, 220
    g = [ln(40, t, 40, 115), battery_v(40, 115, 145), ln(40, 145, 40, b), label(54, 130, "100 V", anchor="start"), ln(40, t, 80, t),
         scr(80, t, 150, t, size=12, gate_side=-1), label(115, t + 24, "SCR", size=12), ln(150, t, 300, t), dot(210, t),
         zig(210, t, 210, 120), label(222, 85, "500 Ω", anchor="start"), coil(210, 130, 200, turns=4, side=1), ln(210, 120, 210, 130),
         ln(210, 200, 210, b), label(228, 165, "200 mH", anchor="start"), zig(300, t, 300, b), label(312, 130, "R", italic=True, anchor="start"),
         ln(40, b, 300, b), dot(210, b)]
    save("q-gate2014-s2-q55", svg(345, 240, *g))


@fig("q-gate2013-44", "power-electronics/01-power-devices")
def g2013_44():
    """15 V dc source, thyristor T and inductor L on the top wire, capacitor C down the right side."""
    t, b = 40, 170
    g = [ln(40, t, 40, 90), battery_v(40, 90, 120), ln(40, 120, 40, b), label(26, 105, "15 V", anchor="end"), ln(40, t, 70, t),
         scr(70, t, 130, t, size=12, gate_side=-1), label(100, t + 24, "T", italic=True), ln(130, t, 160, t), bumps(160, t, 230, n=4),
         label(195, t - 18, "L", italic=True), ln(230, t, 260, t), cap_v(260, t, b), label(276, 105, "C", italic=True, anchor="start"), ln(40, b, 260, b)]
    save("q-gate2013-44", svg(300, 190, *g))


@fig("q-gate2007-74", "power-electronics/01-power-devices")
def g2007_74():
    """+10 V feeds the pulse transformer primary (with a resistor and diode across it), switched by a transistor driven by pulses.
    The secondary feeds the gate through a series diode, a diode across, R and a capacitor; the SCR is in series with 1 ohm,
    L and the 200 V dc supply."""
    g = [ln(40, 90, 100, 90), arrowto(70, 90, 70, 66, size=6), label(70, 56, "+10 V", size=12),
         ln(40, 90, 40, 100), zig(40, 100, 40, 140), diode(40, 180, 40, 142, size=9), ln(40, 180, 40, 190),
         ln(100, 90, 100, 100), coil(100, 100, 180, turns=4, side=1), ln(100, 180, 100, 190), ln(40, 190, 100, 190), dot(100, 190)]
    a, p = npn(84, 218)
    g += [a, gnd(100, 246), path("M 12 228 L 12 208 L 22 208 L 22 228 L 32 228 L 32 208 L 42 208 L 42 228 L 52 228", w=1.4), ln(52, 218, 64, 218)]
    g += [coil(132, 100, 180, turns=4, side=-1), ln(114, 102, 114, 178, w=1.3), ln(118, 102, 118, 178, w=1.3), label(116, 205, "PT", size=11),
          ln(132, 100, 132, 90), diode(132, 90, 200, 90, size=10), ln(200, 90, 210, 90), dot(210, 90), ln(210, 90, 210, 100),
          diode(210, 190, 210, 100, size=9), zig(210, 90, 270, 90), label(240, 72, "R", italic=True), ln(270, 90, 280, 90), dot(280, 90),
          cap_v(280, 90, 190), ln(132, 180, 132, 190), ln(132, 190, 480, 190), dot(210, 190), dot(280, 190),
          scr(320, 48, 320, 108, size=10, gate_side=1), ln(280, 90, 307, 90), ln(320, 108, 320, 190), dot(320, 190), label(332, 72, "SCR", anchor="start", size=11),
          ln(320, 48, 320, 30), ln(320, 30, 340, 30), zig(340, 30, 390, 30), label(365, 14, "1 Ω"), ln(390, 30, 400, 30), bumps(400, 30, 450, n=4),
          label(425, 12, "L", italic=True), ln(450, 30, 480, 30), ln(480, 30, 480, 95), battery_v(480, 95, 125), ln(480, 125, 480, 190),
          label(496, 110, "200 V", anchor="start")]
    save("q-gate2007-74", svg(545, 260, *g))


@fig("q-gate2010-24", "power-electronics/01-power-devices")
def g2010_24():
    """Composite switch: from the + terminal, a BJT (base at the bottom), then current I, then a diode to the - terminal."""
    y = 50
    g = [odot(20, y), label(20, y - 16, "+"), ln(24, y, 62, y), ln(62, y, 74, y + 14), ln(74, y + 14 - 0, 74, y + 14)]
    g = [odot(20, y), label(20, y - 16, "+"), ln(24, y, 70, y), ln(70, y, 82, y + 16), ln(80, y + 16, 108, y + 16, w=2.2),
         arrowto(106, y + 16, 118, y, size=6), ln(118, y, 150, y), ln(94, y + 16, 94, y + 38), label(94, y + 50, "base", size=10),
         arrowto(150, y - 14, 178, y - 14, size=6), label(164, y - 28, "I", italic=True), ln(150, y, 170, y), diode(170, y, 230, y, size=12),
         ln(230, y, 266, y), odot(270, y), label(270, y - 16, "−"), label(145, 12, "V", italic=True)]
    save("q-gate2010-24", svg(295, 110, *g))


def _iv(key, segs):
    """I-V option: axes with thick lines on the given half-axes: 'V+', 'V-', 'I+', 'I-'."""
    ox, oy, L = 90, 80, 60
    g = [arrowto(ox - L - 10, oy, ox + L + 10, oy, size=6), arrowto(ox, oy + L + 5, ox, oy - L - 10, size=6),
         label(ox + L + 16, oy, "V", italic=True, anchor="start"), label(ox + 8, oy - L - 12, "I", italic=True, anchor="start")]
    ends = {"V+": (ox + L, oy), "V-": (ox - L, oy), "I+": (ox, oy - L), "I-": (ox, oy + L)}
    for s in segs:
        g += [ln(ox, oy, *ends[s], w=5)]
    save(key, svg(180, 160, *g))


for _k, _s in [("a", ["I+", "I-"]), ("b", ["V+", "I-"]), ("c", ["V+", "V-", "I+"]), ("d", ["I+", "I-", "V+"])]:
    fig("q-gate2010-24-" + _k, "power-electronics/01-power-devices")(lambda k=_k, s=_s: _iv("q-gate2010-24-" + k, s))


def _sw_option(key):
    """Switch for the current source inverter, between terminal A (top) and B (bottom)."""
    a, p = mosfet_bd(60, 120)
    dx = p["d"][0]
    g = [odot(dx, 20), label(dx - 10, 20, "A", anchor="end"), odot(dx, 200), label(dx - 10, 200, "B", anchor="end"), a, ln(dx, p["s"][1], dx, 196)]
    k = key[-1]
    if k == "a":
        g += [diode(dx, 24, dx, 94, size=10)]
    elif k == "b":
        g += [diode(dx, 94, dx, 24, size=10)]
    else:
        g += [ln(dx, 24, dx, 94)]
    if k == "d":
        g += [ln(dx, 50, dx - 50, 50), diode(dx - 50, 50, dx - 50, 170, size=10), ln(dx - 50, 170, dx, 170), dot(dx, 50), dot(dx, 170)]
    save(key, svg(140, 215, *g))


for _k in "abcd":
    fig("q-gate2011-13-" + _k, "power-electronics/01-power-devices")(lambda k=_k: _sw_option("q-gate2011-13-" + k))


@fig("q-gate2011-13", "power-electronics/01-power-devices")
def g2011_13():
    """Current source inverter: dc link current Id through an inductor; legs S1/S4, S3/S6, S5/S2 (each switch from A to B);
    three capacitors across the motor lines; induction motor I.M."""
    t, b = 40, 240
    g = [ln(10, t, 30, t), bumps(30, t, 80, n=4), ln(80, t, 300, t), arrowto(30, t - 16, 66, t - 16, size=6), label(48, t - 28, "I_d", italic=True),
         ln(10, b, 300, b)]
    taps = [116, 140, 164]
    for i, (x, top, bot) in enumerate([(140, "S_1", "S_4"), (220, "S_3", "S_6"), (300, "S_5", "S_2")]):
        g += [ln(x, t, x, 70), box(x, 90, 26, 40), label(x + 18, 90, top, anchor="start", size=12), ln(x, 110, x, 170), box(x, 190, 26, 40),
              label(x + 18, 190, bot, anchor="start", size=12), ln(x, 210, x, b), dot(x, taps[i]), ln(x, taps[i], 445, taps[i]), dot(x, t), dot(x, b)]
    g += [label(122, 70, "A", anchor="end", size=11), label(122, 110, "B", anchor="end", size=11), label(122, 170, "A", anchor="end", size=11),
          label(122, 210, "B", anchor="end", size=11)]
    # three capacitors in delta across the lines, right of the S5/S2 leg
    g += [dot(360, 116), dot(360, 140), cap_v(360, 116, 140), dot(385, 140), dot(385, 164), cap_v(385, 140, 164),
          dot(410, 116), ln(410, 116, 410, 133), path("M410 133 A7 7 0 0 1 410 147"), cap_v(410, 147, 164), dot(410, 164)]
    g += [circ(485, 140, 38), label(485, 140, "I.M.", size=12)]
    g = [x.replace('x2="445.0"', 'x2="447.0"') for x in g]
    save("q-gate2011-13", svg(535, 255, *g))


@fig("q-gate2026-27", "power-electronics/01-power-devices")
def g2026_27():
    """Diode forward characteristic: zero current up to 1.0 V, then a straight line to 50 A at 1.8 V."""
    ox, oy, sx, sy = 60, 190, 120, 3
    X = lambda v: ox + v * sx
    Y = lambda i: oy - i * sy
    g = [arrowto(ox, oy, X(2.2), oy, size=7), arrowto(ox, oy, ox, Y(58), size=7), label(X(2.2) + 6, oy, "V (V)", anchor="start", size=12),
         label(ox, Y(58) - 10, "I (A)", size=12), ln(ox, oy, X(1.0), oy, w=2.4), ln(X(1.0), oy, X(1.8), Y(50), w=2.4),
         ln(X(1.8), oy, X(1.8), Y(50), dash=True), ln(ox, Y(50), X(1.8), Y(50), dash=True), label(X(1.0), oy + 14, "1.0", size=12),
         label(X(1.8), oy + 14, "1.8", size=12), label(ox - 6, Y(50), "50", anchor="end", size=12), label(ox - 6, oy + 12, "0", anchor="end", size=12)]
    save("q-gate2026-27", svg(400, 225, *g))


def _xmark(x, y, s=5):
    return ln(x - s, y - s, x + s, y + s, w=1.6) + ln(x - s, y + s, x + s, y - s, w=1.6)


def _bigdot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="5" fill="currentColor"/>'


@fig("q-gate2009-3", "power-electronics/01-power-devices")
def g2009_3():
    """Vs in series with an unknown element (a to b) and a 10 kilo-ohm resistor; graphs of Vs and of the current."""
    t, b = 40, 150
    g = [circ(50, 95, 16), label(50, 95, "Vs", size=11), ln(50, t, 50, 79), ln(50, 111, 50, b), ln(50, t, 140, t),
         odot(140, t), label(140, t - 14, "a", italic=True), box(180, t, 60, 22), label(180, t, "?", size=13), odot(220, t),
         label(220, t - 14, "b", italic=True), ln(144, t, 150, t), ln(210, t, 216, t), ln(224, t, 300, t), zig(300, t, 300, b),
         label(312, 95, "R = 10 kΩ", anchor="start", size=12), ln(50, b, 300, b)]
    # left graph: Vs (volts) against time (ms)
    ox, oy, sx, sy = 60, 290, 0.5, 5
    X = lambda ms: ox + ms * sx
    g += [arrowto(ox, oy, X(430), oy, size=6), arrowto(ox, oy + 80, ox, oy - 85, size=6), label(ox, oy - 95, "Vs (V)", size=12),
          label(X(430) + 4, oy - 10, "t (ms)", anchor="end", size=11),
          poly([(X(0), oy), (X(100), oy), (X(100), oy - 10 * sy), (X(200), oy - 10 * sy), (X(200), oy + 10 * sy), (X(300), oy + 10 * sy),
                (X(300), oy), (X(400), oy)], w=2.2),
          label(ox - 6, oy - 10 * sy, "10", anchor="end", size=11), label(ox - 6, oy + 10 * sy, "−10", anchor="end", size=11)]
    for ms in (100, 200, 300):
        g += [label(X(ms) + (8 if ms == 200 else 0), oy + 16, str(ms), size=10)]
    # right graph: current (mA) against time (ms)
    ox, sy = 330, 50
    X = lambda ms: ox + ms * sx
    curve = " ".join(f"L {X(200 + k * 3):.1f} {oy + 1.2 * sy * math.exp(-k * 0.45):.1f}" for k in range(1, 14))
    g += [arrowto(ox, oy, X(430), oy, size=6), arrowto(ox, oy + 80, ox, oy - 85, size=6), label(ox, oy - 95, "i (mA)", size=12),
          label(X(430) + 4, oy - 10, "t (ms)", anchor="end", size=11),
          poly([(X(0), oy), (X(100), oy), (X(100), oy - 1 * sy), (X(200), oy - 1 * sy), (X(200), oy + 1.2 * sy)], w=2.2),
          path(f"M {X(200)} {oy + 1.2 * sy} {curve} L {X(400)} {oy}", w=2.2),
          label(ox - 6, oy - sy, "1", anchor="end", size=11), label(ox - 6, oy + 1.2 * sy, "−1.2", anchor="end", size=11)]
    for ms in (100, 200, 300):
        g += [label(X(ms) + (10 if ms == 200 else 0), oy - 8 if ms == 200 else oy + 16, str(ms), size=10)]
    save("q-gate2009-3", svg(560, 390, *g))


@fig("q-gate2009-46", "power-electronics/01-power-devices")
def g2009_46():
    """Top row: (A) diode, (B) thyristor, (C) transistor, (D) transistor with an anti-parallel diode; + at the top, current
    flows down. Bottom row: i-v planes (I) to (IV) with large dots at the steady operating points."""
    g = []
    for x, s in [(60, "(A)"), (180, "(B)"), (300, "(C)"), (420, "(D)")]:
        g += [label(x - 30, 30, s, size=12), label(x - 14, 22, "+", size=12), label(x - 14, 142, "−", size=12),
              arrowto(x + (74 if x == 420 else 44), 40, x + (74 if x == 420 else 44), 120, size=6)]
    g += [ln(60, 20, 60, 60), diode(60, 60, 60, 100, size=11), ln(60, 100, 60, 140)]
    g += [ln(180, 20, 180, 60), scr(180, 60, 180, 100, size=11), ln(180, 100, 180, 140)]
    a, p = npn(284, 80)
    g += [a, ln(p["c"][0], 20, p["c"][0], p["c"][1]), ln(p["e"][0], p["e"][1], p["e"][0], 140)]
    a, p = npn(404, 80)
    cx = p["c"][0]
    g += [a, ln(cx, 20, cx, p["c"][1]), ln(cx, p["e"][1], cx, 140), ln(cx, 40, cx + 26, 40), diode(cx + 26, 120, cx + 26, 40, size=9),
          ln(cx, 120, cx + 26, 120), dot(cx, 40), dot(cx, 120)]
    ox, oy, L = [60, 180, 300, 420], 250, 45
    pts = {"(I)": ["i+", "v+"], "(II)": ["i+", "v+", "i-"], "(III)": ["i+", "v+", "v-"], "(IV)": ["i+", "v-"]}
    for x, (nm, ps) in zip(ox, pts.items()):
        g += [arrowto(x - L, oy, x + L + 8, oy, size=6), arrowto(x, oy + L, x, oy - L - 8, size=6), label(x + 6, oy - L - 8, "i", italic=True, anchor="start", size=12),
              label(x + L + 8, oy + 14, "v", italic=True, size=12), label(x + 24, oy - 30, nm, size=11)]
        for q in ps:
            d = {"i+": (x, oy - 32), "i-": (x, oy + 32), "v+": (x + 32, oy), "v-": (x - 32, oy)}[q]
            g += [_bigdot(*d)]
    save("q-gate2009-46", svg(510, 310, *g))


@fig("q-gate2010-55", "power-electronics/01-power-devices")
def g2010_55():
    """100 V source and a thyristor carrying 5 A into a 20 ohm load. Across the thyristor: a switch (closed at t = 0), L = 1 mH
    and C = 10 uF charged to 100 V with its + plate on the thyristor's cathode side."""
    t, m, b = 50, 160, 240
    g = [ln(40, m, 40, 180), battery_v(40, 180, 220), ln(40, 220, 40, b), label(26, 200, "100 V", anchor="end", size=12),
         ln(40, m, 120, m), dot(120, m), scr(120, m, 260, m, size=12), dot(260, m), ln(260, m, 330, m), zig(330, m, 330, b),
         label(342, 200, "20 Ω", anchor="start", size=12), ln(40, b, 330, b), arrowto(165, m + 24, 215, m + 24, size=6), label(190, m + 40, "5 A", size=12),
         ln(120, m, 120, 130), odot(120, 126), switch(120, 126, 120, 84), odot(120, 84), label(108, 105, "t = 0", anchor="end", size=11),
         ln(120, 80, 120, t), ln(120, t, 150, t), bumps(150, t, 230, n=4), label(190, t - 16, "L = 1 mH", size=12),
         arrowto(170, t + 14, 210, t + 14, size=5), label(190, t + 26, "i", italic=True, size=12), ln(230, t, 260, t),
         cap_v(260, t, m), label(276, 98, "C = 10 μF", anchor="start", size=12), label(250, 92, "−", anchor="end", size=13),
         label(250, 120, "+", anchor="end", size=13), label(276, 118, "100 V", anchor="start", size=12)]
    save("q-gate2010-55", svg(440, 260, '<g transform="translate(40,0)">', *g, "</g>"))


@fig("q-gate2023-55", "power-electronics/01-power-devices")
def g2023_55():
    """100 V dc source; thyristor T (anode at the top) in series with a 4 ohm resistor; C = 1 uF in series with L = 4 uH
    connected across T."""
    t, k, b = 40, 150, 230
    g = [ln(40, t, 110, t), dot(110, t), ln(40, t, 40, 110), battery_v(40, 110, 150), ln(40, 150, 40, b), label(26, 130, "100 V", anchor="end", size=12),
         scr(110, t, 110, k, size=12, gate_side=-1), label(92, 95, "T", italic=True, anchor="end"), dot(110, k), zig(110, k, 110, b),
         label(122, 190, "4 Ω", anchor="start", size=12), ln(40, b, 110, b), cap_h(110, 210, t), label(160, t - 18, "C = 1 μF", size=12),
         ln(210, t, 210, 60), coil(210, 60, 130, turns=4, side=1), ln(210, 130, 210, k), ln(210, k, 110, k),
         label(226, 95, "L = 4 μH", anchor="start", size=12)]
    save("q-gate2023-55", svg(340, 250, '<g transform="translate(40,0)">', *g, "</g>"))


@fig("q-gate2023-26", "power-electronics/01-power-devices")
def g2023_26():
    """Four options between P (top) and Q (bottom); in each the IGBT conducts from P to Q and has a diode across it pointing
    from Q to P. (B) adds a series diode pointing from Q to P; (C) a series diode pointing from P to Q; (D) a series diode
    from P to Q plus a diode across the whole pair pointing from Q to P."""
    g = []
    for i, s in enumerate("ABCD"):
        a, p = igbt(40 + i * 120, 80)
        cx = p["c"][0]
        g += [a, odot(cx, 16), label(cx - 10, 16, "P", anchor="end", size=12), ln(cx, 20, cx, p["c"][1]), ln(cx, 62, cx + 26, 62),
              diode(cx + 26, 100, cx + 26, 62, size=9), ln(cx, 100, cx + 26, 100), dot(cx, 62), dot(cx, 100),
              odot(cx, 200), label(cx - 10, 200, "Q", anchor="end", size=12), label(cx, 224, f"({s})", size=12)]
        e = p["e"][1]
        if s == "A":
            g += [ln(cx, e, cx, 196)]
        elif s == "B":
            g += [ln(cx, e, cx, 120), diode(cx, 170, cx, 120, size=10), ln(cx, 170, cx, 196)]
        else:
            g += [ln(cx, e, cx, 120), diode(cx, 120, cx, 170, size=10), ln(cx, 170, cx, 196)]
        if s == "D":
            g += [ln(cx, 36, cx + 52, 36), diode(cx + 52, 184, cx + 52, 36, size=9), ln(cx, 184, cx + 52, 184), dot(cx, 36), dot(cx, 184)]
    save("q-gate2023-26", svg(510, 235, *g))


@fig("q-gate2003-28", "power-electronics/01-power-devices")
def g2003_28():
    """MOSFET with its body diode; V_DS across drain and source, I_S out of the source. Below, four V_DS-I_S planes with
    crosses: A at +I, +V and -V; B at +I, -I and +V; C at +I, -I and -V; D at +V and -V."""
    a, p = mosfet_bd(110, 70)
    dx = p["d"][0]
    g = [a, ln(dx, 14, dx, p["d"][1]), ln(dx, p["s"][1], dx, 126), arrowto(dx + 8, 108, dx + 8, 124, size=5), label(dx + 14, 120, "I_S", anchor="start", size=11),
         label(dx - 8, 14, "D", anchor="end", size=11), label(dx - 8, 112, "S", anchor="end", size=11), label(p["g"][0] - 4, 70, "G", anchor="end", size=11),
         arrowto(dx + 60, 120, dx + 60, 20, size=5), label(dx + 66, 70, "V_DS", anchor="start", size=11)]
    planes = {"Fig. A": ["i+", "v+", "v-"], "Fig. B": ["i+", "i-", "v+"], "Fig. C": ["i+", "i-", "v-"], "Fig. D": ["v+", "v-"]}
    oy, L = 220, 45
    for x, (nm, ps) in zip([60, 180, 300, 420], planes.items()):
        g += [arrowto(x - L, oy, x + L + 8, oy, size=6), arrowto(x, oy + L, x, oy - L - 8, size=6), label(x + 6, oy - L - 8, "I_S", anchor="start", size=11),
              label(x + L + 8, oy + 14, "V_DS", size=10), label(x, oy + L + 18, nm, size=11)]
        for q in ps:
            g += [_xmark(*{"i+": (x, oy - 32), "i-": (x, oy + 32), "v+": (x + 32, oy), "v-": (x - 32, oy)}[q])]
    save("q-gate2003-28", svg(490, 290, *g))


@fig("q-gate1995-2-25", "power-electronics/01-power-devices")
def g1995_2_25():
    """Battery E feeds a load through two parallel branches: thyristor x with 0.06 ohm, and thyristor y with 0.05 ohm
    (y carries 120 A)."""
    g = [ln(40, 40, 40, 150), battery_v(40, 150, 190), ln(40, 190, 40, 230), label(26, 170, "E", italic=True, anchor="end"),
         ln(40, 40, 80, 40), scr(80, 40, 150, 40, size=11), label(115, 62, "x", italic=True), ln(150, 40, 190, 40), zig(190, 40, 250, 40),
         label(220, 22, "0.06 Ω", size=12), ln(250, 40, 300, 40), dot(40, 100), ln(40, 100, 80, 100), scr(80, 100, 150, 100, size=11),
         label(115, 122, "y", italic=True), ln(150, 100, 190, 100), zig(190, 100, 250, 100), label(220, 82, "0.05 Ω", size=12),
         ln(250, 100, 300, 100), arrowto(200, 120, 245, 120, size=5), label(222, 136, "120 A", size=12), dot(300, 100),
         ln(300, 40, 300, 160), box(300, 180, 56, 40), label(300, 180, "LOAD", size=11), ln(300, 200, 300, 230), ln(40, 230, 300, 230)]
    save("q-gate1995-2-25", svg(350, 250, *g))


@fig("q-gate2020-20", "power-electronics/01-power-devices")
def g2020_20():
    """Double-pulse test circuit (IGBT on top, the diode D with L_par in series below it, R_load and L_load across the diode
    branch) and the diode current at turn-off: steady I, then falling through zero at point 2 to a negative peak at point 3,
    then back to zero at point 4. Point 1 is where the fall starts."""
    ox, oy = 50, 170
    g = [arrowto(ox, oy, 420, oy, size=6), arrowto(ox, 300, ox, 30, size=6), label(415, oy + 16, "Time", anchor="end", size=11),
         label(ox + 8, 34, "Diode current", anchor="start", size=11), poly([(10, 70), (ox, 70), (150, oy), (200, 270), (330, oy)], w=2.2),
         label(ox + 8, 84, "1", size=12), label(150, oy + 16, "2", size=12), label(200, 288, "3", size=12), label(330, oy - 10, "4", size=12)]
    # circuit, to the right of the graph
    x0, top, bot = 470, 40, 260
    a, p = igbt(x0 + 64, 85)
    cx = p["c"][0]
    g += [ln(x0, top, cx, top), ln(x0, top, x0, 130), circ(x0, 150, 16), label(x0, 144, "+", size=11), label(x0, 160, "−", size=11),
          ln(x0, 166, x0, bot), label(x0 + 20, 200, "V_source", anchor="start", size=11), a, ln(cx, top, cx, p["c"][1]), label(cx + 8, 50, "IGBT", anchor="start", size=11),
          ln(cx, p["e"][1], cx, 130), dot(cx, 130), coil(cx, 140, 190, turns=3, side=1), ln(cx, 130, cx, 140), label(cx + 14, 165, "L_par", anchor="start", size=11),
          ln(cx, 190, cx, 205), diode(cx, 240, cx, 205, size=10), label(cx - 14, 222, "D", anchor="end", size=11), ln(cx, 240, cx, bot), ln(x0, bot, 650, bot),
          ln(cx, 130, 650, 130), zig(650, 130, 650, 180), label(662, 155, "R_load", anchor="start", size=11), coil(650, 190, 240, turns=3, side=1),
          ln(650, 180, 650, 190), ln(650, 240, 650, bot), label(662, 215, "L_load", anchor="start", size=11)]
    save("q-gate2020-20", svg(720, 300, *g))


@fig("q-gate2026-28", "power-electronics/01-power-devices")
def g2026_28():
    """(a) V_DC feeds an inductor L into the drain of a MOSFET (with body diode); a resistor R_f in series with a diode D is
    across L (D conducts upward, from the drain node to V_DC). Gate driven by v_g through R_g. (b) v_ds after turn-off at t1:
    three overshoots above V_DC, tallest with R_f = R_1, then R_3, lowest with R_2, all settling to V_DC."""
    top, dn = 30, 150
    g = [label(92, top - 10, "V_DC", anchor="start", size=12), ln(100, top, 100, 60), coil(100, 60, 130, turns=4, side=-1), label(84, 95, "L", italic=True, anchor="end"),
         ln(100, 130, 100, dn), ln(100, 40, 150, 40), zig(150, 40, 150, 85), label(162, 62, "R_f", anchor="start", size=12), diode(150, 135, 150, 90, size=10),
         ln(150, 85, 150, 90), label(162, 112, "D", anchor="start", size=12), ln(150, 135, 150, dn), ln(100, dn, 150, dn), dot(100, 40), dot(100, dn)]
    a, p = mosfet_bd(84, 192)
    g += [a, ln(p["d"][0], dn, p["d"][0], p["d"][1]), gnd(p["s"][0], p["s"][1]), zig(20, 192, p["g"][0], 192), label(4, 178, "v_g", anchor="start", size=12),
          label(40, 210, "R_g", size=11), label(140, 170, "+", size=12), label(150, 195, "v_ds", anchor="start", size=12), label(140, 222, "−", size=12),
          label(100, 262, "(a)", size=12)]
    ox, oy, base = 250, 230, 150
    g += [arrowto(ox, oy, 600, oy, size=6), arrowto(ox, oy, ox, 20, size=6), label(ox + 6, 22, "v_ds", anchor="start", size=12), label(600, oy + 16, "t", italic=True, size=12),
          label(594, base - 8, "V_DC", anchor="start", size=11), ln(ox, base, 590, base, dash=True), label(ox - 4, oy + 10, "0", anchor="end", size=11),
          label(300, oy + 16, "t₀", size=11), label(330, oy + 16, "t₁", size=11), ln(300, oy, 300, oy - 6), ln(330, oy, 330, base - 110)]
    for peak, tau, nm, ly in [(110, 18, "R_f = R_1", 40), (75, 30, "R_f = R_3", 62), (40, 55, "R_f = R_2", 92)]:
        pts = " ".join(f"L {330 + k * 4:.1f} {base - peak * math.exp(-k * 4 / tau):.1f}" for k in range(1, 65))
        g += [path(f"M 330 {base - peak} {pts}", w=1.6), arrowto(470, ly, 340 + 10, base - peak * 0.85 + 4, size=4), label(474, ly, "with " + nm, anchor="start", size=11)]
    g += [label(420, 262, "(b)", size=12)]
    save("q-gate2026-28", svg(650, 275, *g))


@fig("q-gate2003-38", "electromagnetic-fields/01-vectors-electrostatics")
def g2003_38():
    """+1 nC charge; Q 20 mm away up and to the right; P 40 mm away to the right."""
    cx, cy = 70, 110
    g = [circ(cx, cy, 7), label(cx - 12, cy, "+1 nC", anchor="end", size=12),
         ln(cx + 7, cy, 230, cy), dot(230, cy), label(240, cy, "P", anchor="start", italic=True),
         label(150, cy + 16, "40 mm", size=12),
         ln(cx + 6, cy - 4, 160, cy - 55), dot(160, cy - 55), label(168, cy - 62, "Q", anchor="start", italic=True),
         label(105, cy - 44, "20 mm", size=12)]
    save("q-gate2003-38", svg(270, 140, *g))


@fig("q-gate2003-27", "power-electronics/01-power-devices")
def g2003_27():
    """Thyristor as four layers, top to bottom P, N, P, N; anode A on top, cathode K at the bottom, gate G on the
    lower P layer; junctions J3 (top), J2 (middle), J1 (bottom) marked on the right."""
    x, w, h, top = 110, 44, 30, 40
    g = [odot(x, top - 22), label(x + 10, top - 26, "A", anchor="start"), ln(x, top - 18, x, top)]
    for i, layer in enumerate("PNPN"):
        y = top + i * h
        g += [box(x, y + h / 2, w, h), label(x, y + h / 2, layer, size=13)]
    b = top + 4 * h
    g += [ln(x, b, x, b + 18), odot(x, b + 22), label(x + 10, b + 26, "K", anchor="start")]
    gy = top + 2.5 * h
    g += [ln(x - w / 2, gy, x - 70, gy), odot(x - 73, gy), label(x - 73, gy - 12, "G")]
    for j, name in [(1, "J3"), (2, "J2"), (3, "J1")]:
        y = top + j * h
        g += [arrowto(x + w / 2 + 36, y, x + w / 2 + 2, y, size=6), label(x + w / 2 + 42, y, name, anchor="start", size=12)]
    save("q-gate2003-27", svg(230, b + 40, *g))


@fig("q-gate2004-29", "power-electronics/01-power-devices")
def g2004_29():
    """Gate circuit: V_b = 12 plus or minus 4 V, a switch and R to the gate; the thyristor's anode goes through the
    LOAD to a 100 V supply; the cathode, V_b and the 100 V supply share the bottom wire."""
    b, y, sx = 200, 102, 230
    g = [battery_v(40, 125, 175, plus_top=True), ln(40, 175, 40, b), ln(40, 125, 40, y), label(24, 150, "V_b", anchor="end", italic=True),
         ln(40, y, 70, y), switch(70, y, 100, y), label(40, 70, "V_b = 12 ± 4 V", anchor="start", size=12),
         ln(103, y, 120, y), zig(120, y, 180, y), label(150, y - 16, "R", italic=True), ln(180, y, 217, y),
         scr(sx, 75, sx, 105), ln(sx, 75, sx, 40), ln(sx, 40, 270, 40), box(300, 40, 60, 24), label(300, 40, "LOAD", size=12),
         ln(330, 40, 350, 40), ln(350, 40, 350, 120), battery_v(350, 120, 160, plus_top=True), label(366, 140, "100 V", anchor="start", size=12),
         ln(350, 160, 350, b), ln(sx, 105, sx, b), ln(40, b, 350, b), dot(sx, b)]
    save("q-gate2004-29", svg(420, 225, *g))


@fig("q-gate2004-85", "power-electronics/01-power-devices")
def g2004_85():
    """MOSFET current: 10 A from 0 to pi, zero from pi to 2 pi, 10 A again from 2 pi to 3 pi."""
    ox, oy, u, hh = 50, 120, 60, 60
    X = lambda k: ox + k * u
    g = [arrowto(ox - 10, oy, X(4) + 10, oy, size=7), label(X(4) + 16, oy, "ωt", anchor="start", italic=True),
         arrowto(ox, oy + 20, ox, oy - hh - 25, size=7), label(ox + 8, oy - hh - 26, "i (A)", anchor="start", size=12),
         poly([(X(0), oy - hh), (X(1), oy - hh), (X(1), oy)], w=2.2), poly([(X(2), oy), (X(2), oy - hh), (X(3), oy - hh), (X(3), oy)], w=2.2),
         label(ox - 6, oy - hh, "10", anchor="end", size=12), label(ox - 6, oy + 13, "0", anchor="end", size=12),
         label(X(1), oy + 16, "π", size=13), label(X(2), oy + 16, "2π", size=13), label(X(3), oy + 16, "3π", size=13)]
    save("q-gate2004-85", svg(330, 155, *g))


@fig("q-gate2005-67", "power-systems/03-cables")
def g2005_67():
    """1000 V between the positive core (left terminal) and the negative core (right terminal); 4 Mohm from the
    positive core to earth, 6 Mohm from earth to the negative core; the voltmeter V between the positive core and earth."""
    l, r, t, m, e = 40, 340, 40, 95, 150
    g = [odot(l, t), odot(r, t), label(l, t - 14, "+"), label(r, t - 14, "−"),
         arrowto(l + 50, t, l + 6, t, size=6), arrowto(r - 50, t, r - 6, t, size=6), label((l + r) / 2, t, "1000 V", size=13),
         ln(l, t + 4, l, e), ln(l, m, 90, m), zig(90, m, 160, m), label(125, m - 18, "4 MΩ", size=12), ln(160, m, 190, m),
         dot(190, m), ln(190, m, 230, m), zig(230, m, 300, m), label(265, m - 18, "6 MΩ", size=12), ln(300, m, r, m), ln(r, m, r, t + 4),
         ln(l, e, 101, e), circ(115, e, 14), label(115, e, "V", size=13), ln(129, e, 190, e), ln(190, m, 190, e + 4), gnd(190, e + 4)]
    g[4:6] = [ln(l + 4, t, (l + r) / 2 - 32, t), arrowto(l + 40, t, l + 5, t, size=6), ln((l + r) / 2 + 32, t, r - 4, t), arrowto(r - 40, t, r - 5, t, size=6)]
    save("q-gate2005-67", svg(380, 185, *g))



# ---------------------------------------------------------------- Power Electronics Chapter 2: diode rectifiers
PE2 = "power-electronics/02-diode-rectifiers"


def hcsrc(x, y, r=14, right=True):
    """Current source on a horizontal wire: circle with a horizontal arrow."""
    a = arrowto(x - r * 0.6, y, x + r * 0.65, y) if right else arrowto(x + r * 0.6, y, x - r * 0.65, y)
    return circ(x, y, r) + a


def _diode_l_loop(src_label, l_label, dlabel="D"):
    t, b = 40, 170
    return [ln(60, t, 60, 89), vsrc(60, 105, r=16), ln(60, 121, 60, b), label(38 - 7.0 * len(src_label), 105, src_label, anchor="start"),
            ln(60, t, 120, t), diode(120, t, 190, t, size=11), label(155, t - 20, dlabel, italic=True), ln(190, t, 250, t),
            ln(250, t, 250, 65), coil(250, 65, 145, turns=4, side=1), ln(250, 145, 250, b), label(272, 105, l_label, anchor="start"),
            ln(60, b, 250, b)]


@fig("q-gate2007-59", PE2)
def g2007_59():
    """AC source, a diode D on the top wire and a pure inductance L down the right side."""
    save("q-gate2007-59", svg(340, 190, *_diode_l_loop("AC", "Pure L")))


@fig("q-gate2009-43", PE2)
def g2009_43():
    """v_s = 10 sin 100 pi t feeding an ideal diode D in series with L = (0.1/pi) H."""
    g = _diode_l_loop("v_s = 10 sin 100πt", "L = (0.1/π) H")
    g += [label(128, 24, "+", size=12), label(184, 24, "−", size=12)]
    save("q-gate2009-43", svg(500, 190, '<g transform="translate(110,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2014-s3-54", PE2)
def g2014_s3_54():
    """v_s with + at the top; switch S (closed at t = 2.5 ms) and a diode on the top wire; ideal inductor L down the right, current i_L."""
    t, b = 50, 180
    g = [ln(60, t, 60, 99), vsrc(60, 115, r=16), ln(60, 131, 60, b), label(36, 115, "v_s", anchor="end", italic=True),
         label(72, 92, "+", size=12), label(72, 140, "−", size=12),
         ln(60, t, 100, t), switch(100, t, 150, t), label(125, t - 34, "t = 2.5 ms", size=12), label(125, t + 18, "S", italic=True),
         ln(150, t, 180, t), diode(180, t, 240, t, size=11), ln(240, t, 300, t),
         ln(300, t, 300, 75), coil(300, 75, 155, turns=4, side=1), ln(300, 155, 300, b), label(322, 115, "L", italic=True, anchor="start"),
         arrowto(270, t + 14, 292, t + 14, size=5), label(262, t + 14, "i_L", anchor="end", italic=True), ln(60, b, 300, b)]
    save("q-gate2014-s3-54", svg(350, 200, *g))


@fig("q-gate2026-61", PE2)
def g2026_61():
    """v_s = 100 sin(2 pi 50 t); diode D on the top wire; R = 10 ohm and then Vdc = 50 V (+ at the top) down the right side."""
    t, b = 40, 200
    g = [ln(60, t, 60, 104), vsrc(60, 120, r=16), ln(60, 136, 60, b), label(-108, 120, "v_s = 100 sin(2π50t)", anchor="start"),
         ln(60, t, 130, t), diode(130, t, 200, t, size=11), label(165, t - 20, "D", italic=True), ln(200, t, 270, t),
         zig(270, t, 270, 115), label(290, 80, "R = 10 Ω", anchor="start"), dcsrc(270, 150, r=15), ln(270, 115, 270, 135), ln(270, 165, 270, b),
         label(292, 150, "V_dc = 50 V", anchor="start"), ln(60, b, 270, b)]
    save("q-gate2026-61", svg(540, 220, '<g transform="translate(140,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2017-2-48", PE2)
def g2017_2_48():
    """Source 100 sin(100 pi t) V, ideal diode on the top wire, 10 ohm resistor down the right side."""
    t, b = 40, 160
    g = [ln(60, t, 60, 84), vsrc(60, 100, r=16), ln(60, 116, 60, b), label(36, 100, "100 sin(100πt) V", anchor="end"),
         ln(60, t, 120, t), diode(120, t, 190, t, size=11), ln(190, t, 250, t), zig(250, t, 250, b), label(266, 100, "10 Ω", anchor="start"),
         ln(60, b, 250, b)]
    save("q-gate2017-2-48", svg(430, 180, '<g transform="translate(120,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2017-1-53", PE2)
def g2017_1_53():
    """220 V, 50 Hz source; L_s = 10 mH in the top lead to the D1/D4 leg; the bottom lead hops over that leg to the D3/D2 leg.
    D1, D3 point up to the top rail; D4, D2 point up from the bottom rail. Load: constant current I_o = 14 A (arrow down)."""
    top, bot, ya, yb = 40, 260, 100, 215
    x1, x2, xl = 250, 320, 420
    g = [ln(x1, top, xl, top), ln(x1, bot, xl, bot), dot(x2, top), dot(x2, bot),
         diode(x1, ya, x1, top, size=11), diode(x1, bot, x1, ya, size=11), diode(x2, yb, x2, top, size=11), diode(x2, bot, x2, yb, size=11),
         label(x1 - 30, 70, "D_1", anchor="start"), label(x2 + 14, 80, "D_3", anchor="start"),
         label(x1 - 30, 240, "D_4", anchor="start"), label(x2 + 14, 225, "D_2", anchor="start"),
         dot(x1, ya), dot(x2, yb),
         ln(70, ya, 70, 141), vsrc(70, 157, r=16), ln(70, 173, 70, yb), label(46, 150, "220 V,", anchor="end"), label(46, 168, "50 Hz", anchor="end"),
         ln(70, ya, 120, ya), bumps(120, ya, 190, n=4), ln(190, ya, x1, ya), label(120, ya - 22, "L_s = 10 mH", anchor="start"),
         ln(70, yb, x1 - 8, yb), path(f"M {x1 - 8} {yb} A 8 8 0 0 1 {x1 + 8} {yb}", w=1.5), ln(x1 + 8, yb, x2, yb),
         ln(xl, top, xl, 134), csrc(xl, 150, r=16, up=False), ln(xl, 166, xl, bot), label(xl + 24, 150, "I_o = 14 A", anchor="start")]
    save("q-gate2017-1-53", svg(530, 280, *g))


@fig("q-gate2023-44", PE2)
def g2023_44():
    """Bottom rail common. 10 V cell (+ top) on the left; 4 A dc source (arrow right) to node X; D2 from X to node Y; 20 V cell
    (+ top) from Y down; 2 A dc source (arrow right) from Y to node Z; switch S from Z down; D3 from Z to the 40 V cell (+ top).
    D1 on a wire above, from X to Z."""
    m, b, top = 130, 220, 60
    g = [ln(40, m, 40, 160), battery_v(40, 160, 190), ln(40, 190, 40, b), label(56, 175, "10 V", anchor="start"),
         ln(40, m, 76, m), hcsrc(90, m), ln(104, m, 150, m), label(90, m - 28, "4 A, DC", size=12), dot(150, m),
         diode(150, m, 210, m, size=10), label(180, m + 22, "D_2", size=12), ln(210, m, 230, m), dot(230, m),
         ln(230, m, 230, 160), battery_v(230, 160, 190), ln(230, 190, 230, b), label(246, 175, "20 V", anchor="start"),
         ln(230, m, 266, m), hcsrc(280, m), ln(294, m, 340, m), label(280, m - 28, "2 A, DC", size=12), dot(340, m),
         ln(340, m, 340, 150), switch(340, 150, 340, 200), ln(340, 200, 340, b), label(326, 175, "S", italic=True, anchor="end"),
         diode(340, m, 410, m, size=10), label(375, m - 22, "D_3", size=12), ln(410, m, 430, m),
         ln(430, m, 430, 160), battery_v(430, 160, 190), ln(430, 190, 430, b), label(446, 175, "40 V", anchor="start"),
         ln(150, m, 150, top), ln(150, top, 215, top), diode(215, top, 275, top, size=10), label(245, top - 22, "D_1", size=12),
         ln(275, top, 340, top), ln(340, top, 340, m), dot(340, b), dot(230, b), ln(40, b, 430, b)]
    save("q-gate2023-44", svg(490, 240, *g))


# ---------------------------------------------------------------- Power Electronics Chapter 4: dc-dc converters (choppers)
PE4 = "power-electronics/04-dc-dc-converters"


def _lab(x, y, s, size=13, anchor="middle", italic=False):
    """label(), but a centred label with a subscript is centred by hand (some renderers misplace the subscript otherwise)."""
    if anchor in ("middle", "end") and "_" in s:
        x, anchor = x - (0.27 if anchor == "middle" else 0.56) * size * len(s.replace("_", "")), "start"
    return label(x, y, s, size=size, anchor=anchor, italic=italic)


def _rot(s, deg, cx, cy):
    return f'<g transform="rotate({deg} {cx} {cy})">{s}</g>'


def _hsw_mos(cx, y):
    """n-MOSFET lying on a horizontal wire: drain on the left at (cx - 26, y), source on the right at (cx + 26, y), gate below."""
    a, _ = nmos(cx - 16, y)
    return _rot(a, -90, cx, y)


def _hsw_npn(cx, y):
    """npn transistor lying on a horizontal wire: collector on the left (cx - 28, y), emitter on the right (cx + 28, y), base below."""
    a, _ = npn(cx - 16, y)
    return _rot(a, -90, cx, y)


def _hop_v(x, y1, y2, yc, r=6):
    """Vertical wire from y1 down to y2 that hops (a small half circle to the right) over a horizontal wire at yc."""
    return ln(x, y1, x, yc - r) + path(f"M {x} {yc - r} A {r} {r} 0 0 1 {x} {yc + r}", w=1.5) + ln(x, yc + r, x, y2)


def _cur(x1, y1, x2, y2, s=None, lx=None, ly=None, anchor="middle"):
    """A short current arrow beside a wire, with an optional label."""
    g = arrowto(x1, y1, x2, y2, size=6)
    if s:
        x = lx if lx is not None else (x1 + x2) / 2
        if anchor == "middle":  # centre by hand: a subscript inside a centred label is placed badly by some renderers
            x, anchor = x - 3.2 * len(s.replace("_", "")), "start"
        g += _lab(x, ly if ly is not None else min(y1, y2) - 12, s, size=12, anchor=anchor, italic=True)
    return g


def _vbatt(x, y1, y2, txt=None, plus_top=True, left=True, signs=True):
    """Vertical battery from y1 to y2 with a label to the left (or right) and + / − marks."""
    m = (y1 + y2) / 2
    g = [battery_v(x, y1, y2, plus_top)]
    if signs:
        g += [_lab(x + 20, m - 12, "+" if plus_top else "−", size=12), _lab(x + 20, m + 14, "−" if plus_top else "+", size=12)]
    if txt:
        g += [_lab(x - 22, m, txt, anchor="end") if left else _lab(x + 32, m, txt, anchor="start")]
    return "\n".join(g)


def _axes(ox, oy, w, h, xl="t", yl=""):
    g = [arrowto(ox, oy, ox + w, oy, size=7), arrowto(ox, oy + 6, ox, oy - h, size=7),
         _lab(ox + w + 6, oy, xl, size=12, anchor="start", italic=True)]
    if yl:
        g.append(_lab(ox + 6, oy - h - 4, yl, size=12, anchor="start", italic=True))
    return g


@fig("q-gate2007-60", PE4)
def g2007_60():
    """230 V; Th_M on the top wire; a diode from the Th_M anode node down to a middle node; Th_Aux from the middle node to
    the Th_M cathode side; 10 uF and 25.28 uH in series from below the middle node across to the same right side;
    freewheeling diode and LOAD."""
    t, b = 50, 250
    g = [_vbatt(50, 135, 165, "230 V"), ln(50, t, 50, 135), ln(50, 165, 50, b),
         ln(50, t, 130, t), dot(130, t), scr(130, t, 250, t, size=12), _lab(190, t - 26, "Th_M", italic=True), ln(250, t, 300, t), dot(300, t),
         diode(130, t, 130, 120, size=11), dot(130, 120), scr(130, 120, 250, 120, size=12), _lab(190, 98, "Th_Aux", italic=True),
         ln(250, 120, 300, 120), dot(300, 120), ln(300, t, 300, 185),
         ln(130, 120, 130, 185), cap_h(130, 180, 185), bumps(195, 185, 255, n=4), ln(180, 185, 195, 185), ln(255, 185, 300, 185),
         _lab(155, 210, "10 μF", size=12), _lab(228, 210, "25.28 μH", size=12),
         ln(300, t, 440, t), dot(370, t), diode(370, b, 370, t, size=12), dot(370, b),
         ln(440, t, 440, 110), box(440, 150, 26, 80), ln(440, 190, 440, b), _lab(470, 150, "LOAD", anchor="start"),
         ln(50, b, 440, b)]
    save("q-gate2007-60", svg(550, 270, '<g transform="translate(20,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2008-63", PE4)
def g2008_63():
    """Boost: 20 V battery, I_L = 4 A through L on the top wire, switch S from the node to the bottom rail, diode D (current
    I_D) to the output, a capacitor (V_o) and the load."""
    t, b = 50, 200
    g = [_vbatt(60, 110, 140, "20 V"), ln(60, t, 60, 110), ln(60, 140, 60, b),
         ln(60, t, 130, t), bumps(130, t, 200, n=4), _lab(165, t - 22, "L", italic=True), _cur(80, t + 14, 115, t + 14, "I_L = 4 A", 98, t - 14),
         ln(200, t, 240, t), dot(240, t), ln(240, t, 240, 100), switch(240, 100, 240, 150), ln(240, 150, 240, b), _lab(262, 125, "'S'", anchor="start"),
         _cur(262, t + 14, 297, t + 14, "I_D", 280, t - 14), ln(240, t, 310, t), diode(310, t, 360, t, size=12), _lab(335, t - 22, "D", italic=True),
         ln(360, t, 470, t), dot(400, t), cap_v(400, t, b), arrowto(375, 150, 375, 95, size=6), _lab(372, 165, "V_o", anchor="end", italic=True),
         ln(470, t, 470, 85), box(470, 125, 24, 80), ln(470, 165, 470, b), _lab(492, 125, "Load", anchor="start"),
         dot(400, b), dot(240, b), ln(60, b, 470, b)]
    save("q-gate2008-63", svg(540, 220, *g))


@fig("q-gate2009-45", PE4)
def g2009_45():
    """+100 V rail; T_M from the rail down to node X; L1 from the rail to X; C1 (- on the rail side, + at node N); T_A from N
    to X; D1 from X back to N; L0 from X to the load; D0 freewheeling; C0 and 8 ohm."""
    t, m, b = 40, 160, 280
    g = [odot(40, t), odot(40, b), _lab(56, t + 16, "+", size=13), _lab(56, b - 16, "−", size=13), _lab(40, m, "100 V", anchor="start"),
         ln(44, t, 300, t), dot(120, t), ln(120, t, 120, 100), dot(120, 100), ln(120, 100, 120, m),
         scr(300, t, 300, 130, size=13, gate_side=-1), _lab(322, 82, "T_M", anchor="start", italic=True), ln(300, 130, 300, 215),
         ln(120, 100, 170, 100), bumps(170, 100, 240, n=4), ln(240, 100, 300, 100), dot(300, 100), _lab(205, 78, "L_1", italic=True),
         cap_h(120, 180, m), _lab(140, m - 26, "C_1", italic=True), _lab(160, m - 16, "+", size=12), _lab(132, m + 18, "−", size=12),
         dot(180, m), scr(180, m, 300, m, size=12), _lab(240, m - 24, "T_A", italic=True), dot(300, m),
         ln(180, m, 180, 215), diode(300, 215, 180, 215, size=12), _lab(240, 240, "D_1", italic=True),
         ln(300, m, 420, m), bumps(420, m, 490, n=4), _lab(455, m - 22, "L_0", italic=True), ln(490, m, 570, m),
         dot(370, m), diode(370, b, 370, m, size=12), _lab(388, 220, "D_0", anchor="start", italic=True), dot(370, b),
         dot(510, m), cap_v(510, m, b), _lab(528, 228, "C_0", anchor="start", italic=True), dot(510, b),
         zig(570, m, 570, b), _lab(586, 210, "8 Ω", anchor="start"), ln(44, b, 570, b)]
    save("q-gate2009-45", svg(630, 300, *g))


@fig("q-gate2010-23", PE4)
def g2010_23():
    """V_IN battery; throw A to its + side; throw B to the bottom wire; pole P to an inductor L and a resistor (V_OUT, + at the top)."""
    t, b = 50, 180
    g = [_vbatt(60, 100, 130, "V_IN", signs=False), ln(60, t, 60, 100), ln(60, 130, 60, b), ln(60, t, 166, t), odot(170, t),
         _lab(170, t - 18, "A"), odot(220, 64), _lab(226, 46, "P"), ln(217, 62, 173, t + 2),
         odot(170, 92), _lab(176, 112, "B", anchor="start"), ln(166, 92, 145, 92), ln(145, 92, 145, b),
         ln(224, 64, 270, 64), bumps(270, 64, 340, n=4), _lab(305, 42, "L"), ln(340, 64, 420, 64), zig(420, 64, 420, b),
         _lab(440, 100, "+", size=13), _lab(436, 125, "V_OUT", anchor="start"), _lab(440, 152, "−", size=13), ln(60, b, 420, b)]
    save("q-gate2010-23", svg(520, 200, *g))


def _vc_chopper(key, V, C, L, extra_labels=(), motor=False):
    """Voltage-commutated chopper of GATE 2011 Q36 and GATE 2006 Q84-85: M on the top wire; C from the + rail down to node N;
    A from N to the M cathode side; L in series with a diode (pointing back towards L) from that side to N; freewheeling diode."""
    t, n, k, b = 50, 125, 205, 280
    g = [odot(40, t), odot(40, b), _lab(26, t, "+", size=14), _lab(26, b, "−", size=14),
         arrowto(40, 120, 40, t + 8, size=6), arrowto(40, 190, 40, b - 8, size=6), _lab(40, 155, V),
         ln(44, t, 150, t), dot(150, t), scr(150, t, 260, t, size=12), _lab(205, t - 26, "M"), ln(260, t, 320, t), dot(320, t),
         cap_v(150, t, n), _lab(132, 88, C, anchor="end"), dot(150, n), scr(150, n, 260, n, size=12), _lab(205, n - 26, "A"),
         ln(260, n, 320, n), dot(320, n), ln(320, t, 320, k), ln(150, n, 150, k), bumps(160, k, 225, n=4), ln(150, k, 160, k),
         _lab(192, k + 22, L, size=12), ln(225, k, 250, k), diode(320, k, 250, k, size=12)]
    g += list(extra_labels)
    if not motor:
        g += [ln(320, t, 470, t), dot(400, t), diode(400, b, 400, t, size=12), dot(400, b),
              ln(470, t, 470, 115), box(470, 165, 28, 100), ln(470, 215, 470, b), _lab(500, 165, "LOAD", anchor="start"),
              ln(44, b, 470, b)]
        w = 570
    else:
        g += [ln(320, t, 380, t), dot(380, t), diode(380, b, 380, t, size=12), dot(380, b), ln(380, t, 420, t), bumps(420, t, 480, n=4),
              ln(480, t, 500, t), ln(500, t, 500, 140), arrowto(512, 75, 512, 105, size=6), _lab(522, 90, "i_L", anchor="start", italic=True),
              circ(500, 165, 20), box(500, 140, 12, 6), box(500, 190, 12, 6), ln(500, 193, 500, b), ln(44, b, 500, b)]
        w = 560
    save(key, svg(w, 300, *g))


@fig("q-gate2011-36", PE4)
def g2011_36():
    _vc_chopper("q-gate2011-36", "200 V", "0.1 μF", "1 mH",
                [_cur(268, 66, 298, 66, "i_M", 283, 66 + 16), _cur(268, 141, 298, 141, "i_A", 283, 141 + 16),
                 _cur(420, 62, 450, 62, "i_L = 10 A", 435, 36)])


@fig("q-gate2006-85", PE4)
def g2006_85():
    _vc_chopper("q-gate2006-85", "V = 250 V", "1 μF", "2 mH", motor=True)


@fig("pe4-vccircuit", PE4)
def pe4_vccircuit():
    """Lesson figure for notes/05-thyristor-choppers.md: the same voltage-commutated chopper with letters only."""
    _vc_chopper("pe4-vccircuit", "V_s", "C", "L")


def _buck(key, src, sw="switch", extra=(), w=520, Llab="L", D="", cap="C", load="R", out=True, h=210):
    """Step-down chopper drawn the usual way: source, switch on the top wire, freewheeling diode, L, C and the load."""
    t, b = 50, h - 20
    m = (t + b) / 2
    g = [ln(60, t, 60, m - 15), ln(60, m + 15, 60, b)]
    g += [_vbatt(60, m - 15, m + 15, src)] if src else []
    if sw == "switch":
        g += [ln(60, t, 120, t), switch(120, t, 170, t), _lab(145, t - 28, "S", italic=True), ln(173, t, 210, t)]
    elif sw == "mos":
        g += [ln(60, t, 112, t), _hsw_mos(138, t), ln(164, t, 210, t), _lab(138, t - 26, "S", italic=True)]
    elif sw == "npn":
        g += [ln(60, t, 110, t), _hsw_npn(138, t), ln(166, t, 210, t), _lab(138, t - 26, "S", italic=True)]
    g += [dot(210, t), diode(210, b, 210, t, size=12), dot(210, b), _lab(226, m, D, anchor="start", italic=True),
          ln(210, t, 250, t), bumps(250, t, 320, n=4), _lab(285, t - 22, Llab, italic=len(Llab) == 1), ln(320, t, 440, t),
          dot(360, t), cap_v(360, t, b), _lab(380, m, cap, anchor="start", italic=True), dot(360, b)]
    if load == "R":
        g += [zig(440, t, 440, b), _lab(456, m, "R", anchor="start", italic=True)]
    elif load == "box":
        g += [ln(440, t, 440, m - 35), box(440, m, 24, 70), ln(440, m + 35, 440, b), _lab(460, m, "Load", anchor="start")]
    g += [ln(60, b, 440, b)] + list(extra)
    save(key, svg(w, h, *g))


@fig("q-gate2012-35", PE4)
def g2012_35():
    """24 V (+ at the top), switch S, diode D, L, capacitor C (ripple current delta i_c), load R (current I_0), output v_0."""
    _buck("q-gate2012-35", "24 V", D="D", extra=[_cur(80, 36, 110, 36), _cur(372, 70, 372, 100, "Δi_c", 384, 85, "start"),
                                                  _cur(452, 62, 452, 92, "I_0", 462, 70, "start"),
                                                  _lab(490, 62, "+", size=13), _lab(490, 115, "v_0", italic=True), _lab(490, 168, "−", size=13)],
          w=530)


@fig("q-gate2014-s1-54", PE4)
def g2014_s1_54():
    """Figure (i): 100 V, switch S, diode (voltage v_D, + at the top), 1 mH, C and a load. Figure (ii): v_D is 100 V from 0 to 0.05 ms,
    0 from 0.05 to 0.1 ms, and repeats with period 0.1 ms."""
    t, b = 40, 160
    g = [_vbatt(60, 85, 115, "100 V"), ln(60, t, 60, 85), ln(60, 115, 60, b), ln(60, t, 120, t), switch(120, t, 170, t),
         _lab(145, t - 26, "S", italic=True), ln(173, t, 210, t), dot(210, t), diode(210, b, 210, t, size=12), dot(210, b),
         _lab(196, 70, "+", size=12), _lab(188, 100, "v_D", anchor="end", italic=True), _lab(196, 132, "−", size=12),
         ln(210, t, 260, t), bumps(260, t, 330, n=4), _lab(295, t - 20, "1 mH"), ln(330, t, 440, t), dot(370, t), cap_v(370, t, b),
         _lab(388, 100, "C", anchor="start", italic=True), dot(370, b), ln(440, t, 440, 75), box(440, 100, 20, 50), ln(440, 125, 440, b),
         _lab(456, 100, "Load", anchor="start"), ln(60, b, 440, b), _lab(250, 185, "Figure (i)")]
    ox, oy, sx = 70, 340, 1800
    g += _axes(ox, oy, 400, 130, "t (ms)", "v_D")
    pts = [(0, 100), (0.05, 100), (0.05, 0), (0.1, 0), (0.1, 100), (0.15, 100), (0.15, 0), (0.2, 0), (0.2, 100), (0.21, 100)]
    g += [poly([(ox + a * sx, oy - v) for a, v in pts], w=2.4), _lab(ox - 6, oy - 100, "100 V", size=12, anchor="end"),
          _lab(ox - 6, oy + 12, "0", size=12, anchor="end")]
    g += [_lab(ox + a * sx, oy + 16, s, size=12) for a, s in [(0.05, "0.05"), (0.1, "0.1"), (0.15, "0.15"), (0.2, "0.2")]]
    g += [_lab(250, 385, "Figure (ii)")]
    save("q-gate2014-s1-54", svg(520, 400, *g))


@fig("q-gate2015-s1-18", PE4)
def g2015_s1_18():
    """20 V source, MOSFET S on the top wire, diode, L, C, and a 3 ohm resistor in series with a 5 V battery (+ at the top)."""
    t, b = 50, 210
    g = [ln(60, t, 60, 114), dcsrc(60, 130, r=16), ln(60, 146, 60, b), _lab(36, 130, "20 V", anchor="end"),
         ln(60, t, 112, t), _hsw_mos(138, t), ln(164, t, 210, t), _lab(138, t - 28, "S", italic=True),
         dot(210, t), diode(210, b, 210, t, size=12), dot(210, b), ln(210, t, 250, t), bumps(250, t, 320, n=4), _lab(285, t - 22, "L", italic=True),
         ln(320, t, 430, t), dot(360, t), cap_v(360, t, b), _lab(380, 130, "C", anchor="start", italic=True), dot(360, b),
         zig(430, t, 430, 125), _lab(446, 88, "3 Ω", anchor="start"), _vbatt(430, 150, 180, "5 V", left=False, signs=False),
         _lab(416, 143, "+", size=12), ln(430, 125, 430, 150), ln(430, 180, 430, b), ln(60, b, 430, b)]
    save("q-gate2015-s1-18", svg(520, 230, *g))


@fig("q-gate2015-s1-41", PE4)
def g2015_s1_41():
    """10 V and 5 V sources (+ at the top), common bottom. S1 (a transistor) and a series diode connect the 10 V source to node X;
    S2 and a series diode connect the 5 V source to X. From X: an inductor L to the output, capacitor C, load R_L (V_o)."""
    t, u, b = 40, 110, 250
    g = [ln(50, t, 50, 154), dcsrc(50, 170, r=16), ln(50, 186, 50, b), _lab(26, 170, "10 V", anchor="end"),
         ln(130, u, 130, 154), dcsrc(130, 170, r=16), ln(130, 186, 130, b), _lab(154, 170, "5 V", anchor="start"),
         ln(50, t, 202, t), _hsw_npn(230, t), _lab(230, t - 24, "S1"), ln(258, t, 290, t), diode(290, t, 340, t, size=12), ln(340, t, 400, t),
         ln(130, u, 262, u), _hsw_npn(290, u), _lab(290, u - 24, "S2"), ln(318, u, 340, u), diode(340, u, 380, u, size=12), ln(380, u, 400, u),
         dot(400, t), ln(400, t, 400, u), ln(400, t, 440, t), bumps(440, t, 500, n=4), _lab(470, t - 20, "L", italic=True), ln(500, t, 600, t),
         dot(540, t), cap_v(540, t, b), _lab(524, 150, "C", anchor="end", italic=True), dot(540, b), zig(600, t, 600, b),
         _lab(616, 150, "R_L", anchor="start", italic=True), _lab(650, 120, "+", size=13), _lab(650, 150, "V_o", italic=True),
         _lab(650, 180, "−", size=13), dot(130, b), ln(50, b, 600, b)]
    save("q-gate2015-s1-41", svg(710, 270, '<g transform="translate(20,0)">' + "\n".join(g) + "</g>"))


def _boost(key, src, sw="switch", extra=(), w=520, Llab="L", D="D", cap="C", load="R", h=210, srcbatt=True, swlab="S", rlab="R", dx=0):
    """Step-up chopper: source, L on the top wire, switch from the node to the bottom rail, diode, C and the load."""
    t, b = 50, h - 20
    m = (t + b) / 2
    if srcbatt:
        g = [_vbatt(60, m - 15, m + 15, src), ln(60, t, 60, m - 15), ln(60, m + 15, 60, b)]
    else:
        g = [ln(60, t, 60, m - 16), dcsrc(60, m, r=16), ln(60, m + 16, 60, b), _lab(36, m, src, anchor="end")]
    g += [ln(60, t, 120, t), bumps(120, t, 190, n=4), _lab(155, t - 22, Llab, italic=len(Llab) == 1), ln(190, t, 240, t), dot(240, t)]
    if sw == "switch":
        g += [ln(240, t, 240, m - 25), switch(240, m - 25, 240, m + 25), ln(240, m + 25, 240, b), _lab(260, m, swlab, anchor="start", italic=True)]
    elif sw == "mos":
        a, p = nmos(224, m)
        g += [a, ln(240, t, 240, m - 26), ln(240, m + 26, 240, b), _lab(258, m + 4, swlab, anchor="start", italic=True)]
    elif sw == "mosbd":
        a, p = mosfet_bd(224, m)
        g += [a, ln(240, t, 240, m - 26), ln(240, m + 26, 240, b), _lab(205, m - 14, swlab, anchor="end", italic=True)]
    elif sw == "npn":
        a, p = npn(224, m)
        g += [a, ln(240, t, 240, m - 28), ln(240, m + 28, 240, b), _lab(258, m - 10, swlab, anchor="start", italic=True)]
    g += [ln(240, t, 290, t), diode(290, t, 340, t, size=12), _lab(315, t - 22, D, italic=True), ln(340, t, 450, t),
          dot(380, t), cap_v(380, t, b), _lab(398, m, cap, anchor="start", italic=True), dot(380, b), dot(240, b)]
    if load == "R":
        g += [zig(450, t, 450, b), _lab(466, m, rlab, anchor="start", italic=rlab in ("R", "R_L"))]
    elif load == "box":
        g += [ln(450, t, 450, m - 35), box(450, m, 24, 70), ln(450, m + 35, 450, b), _lab(470, m, "Load", anchor="start")]
    g += [ln(60, b, 450, b)] + list(extra)
    save(key, svg(w + dx, h, '<g transform="translate(%d,0)">' % dx + "\n".join(g) + "</g>"))


@fig("q-gate2013-48", PE4)
def g2013_48():
    """Boost: 12 V source, 100 uH on the top wire, MOSFET Q to the bottom rail, a diode, 470 uF and 20 ohm."""
    _boost("q-gate2013-48", "12 V", sw="mos", Llab="100 μH", D="", cap="470 μF", load="R", srcbatt=False, swlab="Q", rlab="20 Ω", w=540)


@fig("q-gate2015-s1-42", PE4)
def g2015_s1_42():
    """Boost: V_dc battery, L (voltage V_L marked with an arrow to the left), switch SW (duty delta) to the bottom, diode D,
    capacitor C (V_C), load R_L."""
    _boost("q-gate2015-s1-42", "V_dc", sw="switch", swlab="SW, δ", D="D", load="R", Llab="",
           extra=[_lab(155, 72, "L", italic=True), arrowto(185, 22, 125, 22, size=6), _lab(155, 10, "V_L", size=12, italic=True),
                  arrowto(410, 150, 410, 95, size=6), _lab(416, 160, "V_C", size=12, anchor="start", italic=True),
                  ], rlab="R_L", w=540)


@fig("q-gate2015-s2-41", PE4)
def g2015_s2_41():
    """Buck: 60 V (+ at the top), switch S, i_L, diode, 5 mH, capacitor at 36 V (+ at the top), V_o, variable resistor R."""
    t = 50
    _buck("q-gate2015-s2-41", "60 V", Llab="5 mH", cap="", load="R",
          extra=[_cur(224, 64, 248, 64, "i_L", 236, 80), _lab(346, 92, "+", size=12), _lab(344, 120, "36 V", anchor="end"),
                 arrowto(400, 150, 400, 95, size=6), _lab(408, 122, "V_o", anchor="start", size=12, italic=True),
                 arrowto(425, 165, 462, 70, size=7)], w=520)


@fig("q-gate2015-s2-42", PE4)
def g2015_s2_42():
    """Left: boost converter (V_in, L with V_L marked + on the left, diode, MOSFET S to the bottom, C, R, output V_o).
    Right: V_L is +15 V for the first part of the period T_s and -45 V for the rest."""
    t, b = 50, 190
    a, p = nmos(204, 120)
    g = [ln(50, t, 50, 104), dcsrc(50, 120, r=16), ln(50, 136, 50, b), _lab(26, 120, "V_in", anchor="end", italic=True),
         ln(50, t, 90, t), bumps(90, t, 150, n=4), _lab(120, t + 18, "L", italic=True), _lab(86, 26, "+", size=12),
         _lab(120, 22, "V_L", italic=True), _lab(156, 26, "−", size=12), ln(150, t, 220, t), dot(220, t), a,
         ln(220, t, 220, 94), ln(220, 146, 220, b), _lab(238, 124, "S", anchor="start", italic=True),
         diode(220, t, 280, t, size=11), ln(280, t, 360, t), _lab(300, t - 20, "V_o", italic=True), dot(310, t), cap_v(310, t, b),
         _lab(296, 128, "C", anchor="end", italic=True), _lab(324, 104, "+", size=12), dot(310, b), zig(360, t, 360, b),
         _lab(374, 120, "R", anchor="start", italic=True), ln(50, b, 360, b)]
    ox, oy = 440, 120
    g += [arrowto(ox, oy + 80, ox, oy - 80, size=7), _lab(ox + 8, oy - 80, "V_L", size=12, anchor="start", italic=True),
          ln(ox, oy, ox + 230, oy, w=1.0, dash=True), arrowto(ox + 230, oy, ox + 240, oy, size=6), _lab(ox + 246, oy, "t", size=12, anchor="start", italic=True)]
    g += [poly([(ox + 10, oy - 30), (ox + 130, oy - 30), (ox + 130, oy + 60), (ox + 170, oy + 60), (ox + 170, oy - 30), (ox + 210, oy - 30)], w=2.2),
          _lab(ox + 70, oy - 44, "15 V", size=12), _lab(ox + 150, oy + 78, "− 45 V", size=12),
          arrowto(ox + 90, oy + 28, ox + 10, oy + 28, size=5), arrowto(ox + 90, oy + 28, ox + 170, oy + 28, size=5), _lab(ox + 70, oy + 42, "T_s", size=12, italic=True)]
    save("q-gate2015-s2-42", svg(700, 210, *g))


def _buckboost(key, src, sw="switch", extra=(), w=520, Llab="L", cap="C", h=210, srcbatt=False, swlab="S", vo=True, caplab_side="left"):
    """Buck-boost: source, switch on the top wire, L from the switch node to the bottom rail, a diode from the output node
    pointing back towards the switch node, C and R. The output is + at the bottom."""
    t, b = 50, h - 20
    m = (t + b) / 2
    if srcbatt:
        g = [_vbatt(60, m - 15, m + 15, src), ln(60, t, 60, m - 15), ln(60, m + 15, 60, b)]
    else:
        g = [ln(60, t, 60, m - 16), dcsrc(60, m, r=16), ln(60, m + 16, 60, b), _lab(36, m, src, anchor="end")]
    if sw == "switch":
        g += [ln(60, t, 120, t), switch(120, t, 170, t), _lab(145, t - 28, swlab, italic=True), ln(173, t, 220, t)]
    elif sw == "npn":
        g += [ln(60, t, 110, t), _hsw_npn(138, t), ln(166, t, 220, t), _lab(138, t - 26, swlab, italic=True)]
    g += [dot(220, t), coil(220, t + 30, b - 30, turns=4, side=1), ln(220, t, 220, t + 30), ln(220, b - 30, 220, b), dot(220, b),
          _lab(240, m, Llab, anchor="start"), diode(330, t, 260, t, size=12), ln(220, t, 260, t), ln(330, t, 440, t),
          dot(360, t), cap_v(360, t, b), dot(360, b), zig(440, t, 440, b), ln(60, b, 440, b)]
    g += list(extra)
    save(key, svg(w, h, *g))


@fig("q-gate2017-1-38", PE4)
def g2017_1_38():
    _buckboost("q-gate2017-1-38", "V_DC", swlab="S_1",
               extra=[_lab(376, 120, "C", anchor="start", italic=True), _lab(456, 120, "R", anchor="start", italic=True),
                      _lab(490, 92, "−", size=14), _lab(490, 120, "V_O"), _lab(490, 150, "+", size=14)])


@fig("q-gate2017-2-50", PE4)
def g2017_2_50():
    _buckboost("q-gate2017-2-50", "50 V", Llab="0.6 mH", srcbatt=True,
               extra=[_lab(374, 88, "−", size=13), _lab(378, 120, "75 V", anchor="start"), _lab(374, 152, "+", size=13),
                      _lab(456, 120, "5 Ω", anchor="start")])


@fig("q-gate2021-54", PE4)
def g2021_54():
    _buckboost("q-gate2021-54", "20 V", sw="npn", swlab="Q", Llab="1 mH",
               extra=[_cur(72, 36, 102, 36, "I_in", 87, 22), _lab(346, 120, "100 μF", anchor="end"), _lab(456, 120, "10 Ω", anchor="start"),
                      arrowto(452, 70, 452, 40, size=6), _lab(462, 40, "I_o", anchor="start", italic=True)], w=520)


@fig("q-gate2018-50", PE4)
def g2018_50():
    """Two buck converters in parallel from 100 V: S1 (current i_S1) feeds diode and L to the output node; S2 feeds its own
    diode and L to the same node; capacitor C and 1 ohm load. Right: S1 is on from 0 to 0.5 ms, S2 from 0.5 to 1 ms, repeating."""
    t, m, u, b = 40, 120, 190, 250
    g = [ln(50, t, 50, 64), dcsrc(50, 80, r=16), ln(50, 96, 50, m), _lab(26, 80, "100 V", anchor="end"),
         ln(50, t, 130, t), switch(130, t, 180, t), _lab(155, t + 18, "S1"), _cur(140, t - 18, 170, t - 18, "i_S1", 155, t - 30),
         ln(183, t, 210, t), dot(210, t), diode(210, m, 210, t, size=11), dot(210, m), ln(210, t, 240, t), bumps(240, t, 300, n=4),
         _lab(270, t + 18, "L", italic=True), ln(300, t, 420, t), dot(350, t), cap_v(350, t, m), _lab(336, 80, "C", anchor="end", italic=True),
         dot(350, m), zig(420, t, 420, m), _lab(436, 80, "1 Ω", anchor="start"), ln(50, m, 420, m),
         dot(100, t), _hop_v(100, t, u, m), ln(100, u, 130, u), switch(130, u, 180, u), _lab(155, u + 18, "S2"), ln(183, u, 210, u),
         dot(210, u), diode(210, b, 210, u, size=11), ln(210, u, 240, u), bumps(240, u, 300, n=4), _lab(270, u + 18, "L", italic=True),
         ln(300, u, 390, u), _hop_v(390, t, u, m), dot(390, t),
         dot(30, m), ln(30, m, 50, m), ln(30, m, 30, b), ln(30, b, 210, b)]
    ox = 520
    g += [_lab(ox + 80, 20, "Switch control signals", size=12)]
    for name, y0, ons in [("S1", 100, [(0, 0.5), (1.0, 1.5)]), ("S2", 190, [(0.5, 1.0), (1.5, 2.0)])]:
        sx = 120
        pts = [(ox, y0)]
        for a, c in ons:
            pts += [(ox + a * sx, y0), (ox + a * sx, y0 - 40), (ox + c * sx, y0 - 40), (ox + c * sx, y0)]
        pts.append((ox + 2.1 * sx, y0))
        g += [poly(pts, w=2.0), _lab(ox - 10, y0 - 20, name, size=12, anchor="end"), arrowto(ox + 2.1 * sx, y0, ox + 2.25 * sx, y0, size=6),
              _lab(ox + 2.3 * sx, y0, "t", size=12, anchor="start", italic=True)]
    g += [ln(ox, 40, ox, 200, w=1.0, dash=True), _lab(ox, 214, "0", size=12), _lab(ox + 60, 214, "0.5 ms", size=12),
          _lab(ox + 120, 214, "1 ms", size=12), ln(ox + 60, 200, ox + 60, 206, w=1.0), ln(ox + 120, 200, ox + 120, 206, w=1.0)]
    save("q-gate2018-50", svg(850, 270, '<g transform="translate(30,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2018-53", PE4)
def g2018_53():
    """B1 = 50 V (+ at the top), i_L through L = 5 mH on the top wire, switch S from the node to the bottom, diode D to
    B2 = 150 V (+ at the top)."""
    t, b = 50, 190
    g = [_vbatt(60, 105, 135, "50 V"), _lab(96, 120, "B1", anchor="start"), ln(60, t, 60, 105), ln(60, 135, 60, b),
         ln(60, t, 130, t), bumps(130, t, 200, n=4), _lab(165, t - 22, "L = 5 mH"), _cur(84, t - 14, 112, t - 14, "i_L", 98, t - 26),
         ln(200, t, 250, t), dot(250, t), ln(250, t, 250, 95), switch(250, 95, 250, 145), ln(250, 145, 250, b),
         _lab(270, 120, "S", anchor="start", italic=True), dot(250, b), diode(250, t, 330, t, size=12), _lab(290, t - 22, "D", italic=True),
         ln(330, t, 380, t), _vbatt(380, 105, 135, "150 V", left=False), _lab(344, 120, "B2", anchor="end"), ln(380, t, 380, 105), ln(380, 135, 380, b),
         ln(60, b, 380, b)]
    save("q-gate2018-53", svg(480, 210, *g))


@fig("q-gate2020-50", PE4)
def g2020_50():
    """50 V source (+ at the top) on the left. Top wire to node T. A 10 mH inductor from T down to node B. Diode D on the top
    wire with its cathode at T, its anode at the - (top) side of a 50 V battery whose + side (bottom) goes to B. MOSFET Q from B to the
    bottom wire (the source's - side)."""
    t, k, b = 50, 160, 290
    a, p = nmos(204, 215)
    g = [_vbatt(60, 150, 180, "50 V"), ln(60, t, 60, 150), ln(60, 180, 60, b), ln(60, t, 220, t), dot(220, t),
         ln(220, t, 220, 70), coil(220, 70, 140, turns=4, side=1), ln(220, 140, 220, k), _lab(240, 105, "10 mH", anchor="start"),
         diode(330, t, 240, t, size=12), ln(220, t, 240, t), _lab(285, t - 22, "D"), ln(330, t, 380, t), ln(380, t, 380, 90),
         _vbatt(380, 90, 120, "50 V", plus_top=False, left=False), ln(380, 120, 380, k), ln(220, k, 380, k), dot(220, k),
         a, ln(220, k, 220, 189), ln(220, 241, 220, b), _lab(240, 222, "Q", anchor="start", italic=True), ln(60, b, 220, b)]
    save("q-gate2020-50", svg(470, 310, *g))


@fig("q-gate2021-53", PE4)
def g2021_53():
    """Boost: 15 V source, 1 mH on the top wire, transistor Q (pulsed base) to the bottom, a diode, 100 uF and 10 ohm. An arrow
    marks R_in, the resistance seen by the source."""
    _boost("q-gate2021-53", "15V", sw="npn", Llab="1 mH", D="", cap="100 μF", load="R", srcbatt=False, swlab="Q",
           rlab="10 Ω", extra=[ln(95, 270, 95, 140), arrowto(95, 140, 125, 140, size=6),
                  _lab(95, 274, "R_in", italic=True)], h=280, w=540)


@fig("q-gate2022-61", PE4)
def g2022_61():
    """Inductor current against time (us): rises from 12 A to 16 A in 20 us, then falls back to 12 A in the next 30 us, and repeats."""
    ox, oy, sx, sy = 60, 190, 6.0, 18.0
    Y = lambda i: oy - (i - 8) * sy
    g = _axes(ox, oy, 420, 175, "Time (μs)", "Inductor current (A)")
    pts = [(-5, 12.7), (0, 12), (20, 16), (50, 12), (55, 12.7)]
    g += [poly([(ox + 40 + a * sx, Y(i)) for a, i in pts], w=2.4),
          ln(ox, Y(16), ox + 40 + 20 * sx, Y(16), w=1.0, dash=True), ln(ox, Y(12), ox + 40, Y(12), w=1.0, dash=True),
          _lab(ox - 8, Y(16), "16", size=12, anchor="end"), _lab(ox - 8, Y(12), "12", size=12, anchor="end")]
    for a in (0, 20, 50):
        g.append(ln(ox + 40 + a * sx, Y(12) if a != 20 else Y(16), ox + 40 + a * sx, oy + 22, w=1.0, dash=True))
    x0, x1, x2 = ox + 40, ox + 40 + 20 * sx, ox + 40 + 50 * sx
    g += [arrowto((x0 + x1) / 2, oy + 16, x0, oy + 16, size=5), arrowto((x0 + x1) / 2, oy + 16, x1, oy + 16, size=5),
          _lab((x0 + x1) / 2, oy + 30, "20", size=12), arrowto((x1 + x2) / 2, oy + 16, x1, oy + 16, size=5),
          arrowto((x1 + x2) / 2, oy + 16, x2, oy + 16, size=5), _lab((x1 + x2) / 2, oy + 30, "30", size=12)]
    save("q-gate2022-61", svg(600, 240, *g))


@fig("q-gate2024-35", PE4)
def g2024_35():
    """50 V (+ at the top). Th_M on the top wire to the load node. A 10 uF capacitor (+ at the top) from the load node down to
    node N. From N, a diode (pointing left) and an inductor L back to the left vertical, which is the + side of the supply.
    Th_A from that left vertical to N. Freewheeling diode and a constant current load I_L = 10 A."""
    t, n, a2, b = 50, 125, 180, 250
    g = [_vbatt(60, 140, 170, "50 V"), ln(60, t, 60, 140), ln(60, 170, 60, b), ln(60, t, 140, t), dot(140, t),
         scr(140, t, 290, t, size=13), _lab(215, t - 26, "Th_M", italic=True), ln(290, t, 470, t), dot(340, t),
         cap_v(340, t, n), _lab(326, 70, "+", size=12), _lab(326, 100, "−", size=12), _lab(358, 88, "10 μF", anchor="start"), dot(340, n),
         ln(140, t, 140, a2), dot(140, n), ln(140, n, 170, n), bumps(170, n, 230, n=4), _lab(200, n - 22, "L", italic=True),
         ln(230, n, 260, n), diode(320, n, 260, n, size=12), ln(320, n, 340, n), ln(340, n, 340, a2),
         scr(140, a2, 340, a2, size=13), _lab(240, a2 + 26, "Th_A", italic=True),
         dot(400, t), diode(400, b, 400, t, size=13), dot(400, b), _cur(430, t - 14, 456, t - 14, "I_L = 10 A", 470, t - 30),
         ln(470, t, 470, 110), box(470, 150, 24, 80), ln(470, 190, 470, b), _lab(490, 130, "Constant", anchor="start"),
         _lab(490, 150, "Current", anchor="start"), _lab(490, 170, "Load", anchor="start"), ln(60, b, 470, b)]
    save("q-gate2024-35", svg(570, 270, *g))


@fig("q-gate2024-64", PE4)
def g2024_64():
    """Boost: V_i = 20 V battery, L = 2 mH (current I_i), switch S to the bottom, diode, capacitor V_o = 40 V (+ at the top),
    10 ohm load (current I_o)."""
    _boost("q-gate2024-64", "V_i = 20 V", sw="switch", Llab="L = 2 mH", D="", cap="", load="R",
           extra=[_cur(70, 64, 100, 64, "I_i", 85, 80), _lab(366, 105, "V_o = 40 V", anchor="end"), _lab(392, 98, "+", size=12),
                  _cur(404, 36, 430, 36, "I_o", 417, 24)], rlab="10 Ω", w=530, dx=50)


@fig("q-gate2025-34", PE4)
def g2025_34():
    """Current source I (arrow up) on the left; a power MOSFET with its body diode across the middle; a diode on the top wire
    (pointing right) to a battery V (+ at the top) on the right."""
    t, b = 50, 210
    a, p = mosfet_bd(204, 130)
    g = [ln(60, t, 60, 112), csrc(60, 130, r=18), ln(60, 148, 60, b), _lab(32, 130, "I", size=16, anchor="end"),
         ln(60, t, 300, t), dot(220, t), a, ln(220, t, 220, 104), ln(220, 156, 220, b), dot(220, b),
         ln(220, t, 280, t), diode(280, t, 340, t, size=13), ln(340, t, 380, t), ln(380, t, 380, 115),
         _vbatt(380, 115, 145, None, signs=False), _lab(400, 106, "+", size=14), _lab(400, 150, "V", size=16, anchor="start"),
         ln(380, 145, 380, b), ln(60, b, 380, b)]
    g = [x for x in g if x]
    save("q-gate2025-34", svg(450, 230, *g))


@fig("q-gate2025-60", PE4)
def g2025_60():
    """Capacitor current (A) against time (us): -0.1 at 0, rising in a straight line through 0 at 15 us to +0.1 at 30 us, then
    falling through 0 at 40 us to -0.1 at 50 us."""
    ox, oy, sx, sy = 70, 120, 7.0, 700.0
    Y = lambda i: oy - i * sy
    g = [arrowto(ox, oy + 90, ox, oy - 100, size=7), _lab(ox + 8, oy - 104, "Capacitor current (A)", size=12, anchor="start"),
         arrowto(ox, oy, ox + 420, oy, size=7), _lab(ox + 426, oy, "time (μs)", size=12, anchor="start")]
    pts = [(-3, -0.08), (0, -0.1), (30, 0.1), (50, -0.1), (53, -0.08)]
    g += [poly([(ox + 20 + a * sx, Y(i)) for a, i in pts], w=2.4), ln(ox, Y(0.1), ox + 20 + 30 * sx, Y(0.1), w=1.0, dash=True),
          ln(ox + 20 + 50 * sx, Y(-0.1), ox + 20 + 50 * sx, oy - 14, w=1.0, dash=True),
          _lab(ox - 8, Y(0.1), "0.1", size=12, anchor="end"), _lab(ox - 8, oy, "0", size=12, anchor="end"),
          _lab(ox - 8, Y(-0.1), "−0.1", size=12, anchor="end")]
    g += [_lab(ox + 20 + a * sx, oy - 14, s, size=12) for a, s in [(15, "15"), (40, "40"), (50, "50")]]
    save("q-gate2025-60", svg(560, 220, *g))


@fig("q-gate2026-48", PE4)
def g2026_48():
    """Left: boost with V_dc, i_L through L, diode D, MOSFET S (with body diode) to the bottom, C and R. Right: i_L rises from 0 to
    6 A in 10 us, falls to 0 at 20 us, rises to 6 A at 30 us, falls to 0 at 40 us, and so on."""
    t, b = 50, 190
    a, p = mosfet_bd(204, 120)
    g = [ln(50, t, 50, 104), dcsrc(50, 120, r=16), ln(50, 136, 50, b), _lab(26, 120, "V_dc", anchor="end", italic=True),
         _cur(66, 34, 96, 34, "i_L", 81, 20), ln(50, t, 110, t), bumps(110, t, 170, n=4), _lab(140, t - 20, "L", italic=True),
         ln(170, t, 220, t), dot(220, t), a, ln(220, t, 220, 94), ln(220, 146, 220, b), _lab(192, 106, "S", anchor="end", italic=True),
         dot(220, b), diode(220, t, 280, t, size=11), _lab(250, t - 20, "D", italic=True), ln(280, t, 360, t),
         dot(310, t), cap_v(310, t, b), _lab(326, 120, "C", anchor="start", italic=True), dot(310, b), zig(360, t, 360, b),
         _lab(376, 120, "R", anchor="start", italic=True), ln(50, b, 360, b), _lab(200, 218, "R = 10 Ω,  C = 500 μF")]
    ox, oy, sx, sy = 470, 190, 6.0, 22.0
    g += [arrowto(ox, oy, ox + 290, oy, size=7), arrowto(ox, oy, ox, oy - 170, size=7), _lab(ox + 8, oy - 170, "i_L (A)", size=12, anchor="start"),
          _lab(ox + 296, oy, "t (μs)", size=12, anchor="start")]
    pts = [(0, 0), (10, 6), (20, 0), (30, 6), (40, 0), (44, 2.4)]
    g += [poly([(ox + a * sx, oy - i * sy) for a, i in pts], w=2.4), ln(ox, oy - 6 * sy, ox + 260, oy - 6 * sy, w=1.0, dash=True),
          _lab(ox - 8, oy - 6 * sy, "6", size=12, anchor="end")]
    g += [_lab(ox + a * sx, oy + 16, str(a), size=12) for a in (0, 10, 20, 30, 40)]
    save("q-gate2026-48", svg(800, 240, *g))


@fig("q-gate2002-2-22", PE4)
def g2002_2_22():
    """Buck: V1 battery (+ at the top), transistor S on the top wire, freewheeling diode, L (current i_L), capacitor C (+ at
    the top), resistor R and the output V_o (+ at the top)."""
    _buck("q-gate2002-2-22", "V_1", sw="npn", cap="C", load="R",
          extra=[_cur(268, 66, 300, 66, "i_L", 284, 82), _lab(374, 72, "+", size=12), arrowto(490, 160, 490, 70, size=6),
                 _lab(490, 58, "+", size=13), _lab(500, 115, "V_o", anchor="start", italic=True), _lab(490, 176, "−", size=13)], w=540)
# ---------------------------------------------------------------- Power Electronics Chapter 3: controlled rectifiers
PE3 = "power-electronics/03-controlled-rectifiers"


def _dev(kind, x1, y1, x2, y2):
    return scr(x1, y1, x2, y2, size=11) if kind == "T" else diode(x1, y1, x2, y2, size=11)


def _bridge(kinds, x1=230, x2=310, top=50, bot=250, ya=150, yb=150, names=None, src_x=80, src_label=None, plus=True, hop=True):
    """Single-phase bridge. kinds = (left top, left bottom, right top, right bottom), "T" thyristor or "D" diode, all
    conducting up to the top rail. The source sits on the left between the two leg midpoints; its lower lead hops over the
    left leg to reach the right leg."""
    lt, lb, rt, rb = kinds
    g = [ln(x1, top, x2, top), ln(x1, bot, x2, bot), dot(x1, ya), dot(x2, yb),
         _dev(lt, x1, ya, x1, top), _dev(lb, x1, bot, x1, ya), _dev(rt, x2, yb, x2, top), _dev(rb, x2, bot, x2, yb)]
    if names:
        a, b, c, d = names
        g += [label(x1 - 16, (top + ya) / 2, a, anchor="end"), label(x1 - 16, (ya + bot) / 2, b, anchor="end"),
              label(x2 + 16, (top + yb) / 2, c, anchor="start"), label(x2 + 16, (yb + bot) / 2, d, anchor="start")]
    yl = ya - 40 if hop else ya
    m = (yl + bot - 30) / 2
    g += [ln(src_x, ya, x1, ya), ln(src_x, ya, src_x, m - 16), vsrc(src_x, m, r=16), ln(src_x, m + 16, src_x, bot - 30)]
    yh = bot - 30
    g += [ln(src_x, yh, x1 - 8, yh), path(f"M {x1 - 8} {yh} A 8 8 0 0 1 {x1 + 8} {yh}", w=1.5), ln(x1 + 8, yh, x2, yh),
          ln(x2, yh, x2, yb)] if yh != yb else []
    if plus:
        g += [label(src_x + 14, m - 26, "+", size=12)]
    if src_label:
        g += [label(src_x - 24, m, src_label, anchor="end")]
    return g, m


def _rl_right(x, top, bot, rl="R", ll="L"):
    m = (top + bot) / 2
    return [ln(x, top, x, top + 15), zig(x, top + 15, x, m - 5), coil(x, m + 5, bot - 15, turns=4, side=1),
            ln(x, m - 5, x, m + 5), ln(x, bot - 15, x, bot), label(x + 16, (top + m) / 2, rl, anchor="start"),
            label(x + 20, (m + bot) / 2, ll, anchor="start")]


@fig("q-gate2008-56", PE3)
def g2008_56():
    """Half-controlled bridge: SCRs on top (common cathode), diodes below; source between the leg midpoints; R-L load with vo."""
    g, m = _bridge("TDTD", ya=150, yb=200, src_label="v_s")
    g += [ln(310, 50, 420, 50), ln(310, 250, 420, 250)] + _rl_right(420, 50, 250, "R", "L")
    g += [arrowto(375, 230, 375, 70, size=6), arrowto(375, 70, 375, 230, size=6), label(362, 150, "v_o", anchor="end", italic=True)]
    save("q-gate2008-56", svg(480, 270, *g))


@fig("q-gate2022-59", PE3)
def g2022_59():
    """Semi-converter: two thyristors on top, two diodes below; source + at the top; R over L on the right, Idc downwards."""
    g, m = _bridge("TDTD", ya=150, yb=200)
    g += [ln(310, 50, 420, 50), ln(310, 250, 420, 250)] + _rl_right(420, 50, 250, "R", "L")
    g += [arrowto(390, 120, 390, 165, size=6), label(384, 142, "I_dc", anchor="end", italic=True)]
    save("q-gate2022-59", svg(470, 270, *g))


@fig("q-gate2003-86", PE3)
def g2003_86():
    """Half-controlled bridge (thyristors on top, diodes below) fed from Vac, alpha = 30 deg; constant current source Idc as the load."""
    g, m = _bridge("TDTD", ya=150, yb=200, src_label="V_ac", plus=False)
    g += [label(150, 30, "α = 30°"), ln(310, 50, 420, 50), ln(310, 250, 420, 250), ln(420, 50, 420, 134), csrc(420, 150, r=16, up=False),
          ln(420, 166, 420, 250), label(444, 150, "I_dc", anchor="start", italic=True),
          arrowto(370, 235, 370, 65, size=6), label(360, 150, "V_dc", anchor="end", italic=True)]
    save("q-gate2003-86", svg(490, 270, *g))


@fig("q-gate2006-69", PE3)
def g2006_69():
    """Single-phase bridge of four SCRs (SCR1, SCR2 on top, SCR3, SCR4 below) fed from 230 V, 50 Hz; a 200 V battery
    (+ at the top) in series with its internal resistance across the output."""
    g, m = _bridge("TTTT", ya=150, yb=200, names=("SCR_1", "SCR_3", "SCR_2", "SCR_4"), src_label="230 V, 50 Hz", plus=False)
    x = 440
    g += [ln(310, 50, x, 50), ln(310, 250, x, 250), ln(x, 50, x, 110), battery_v(x, 110, 140), ln(x, 140, x, 160),
          zig(x, 160, x, 230), ln(x, 230, x, 250), label(x + 20, 125, "200 V", anchor="start"),
          label(x + 20, 195, "internal resistance", anchor="start", size=12)]
    save("q-gate2006-69", svg(620, 270, '<g transform="translate(20,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2014-s2-53", PE3)
def g2014_s2_53():
    """Single-phase bridge of four thyristors fed from vs (current is); the output goes through an inductor to the Load."""
    g, m = _bridge("TTTT", ya=150, yb=200, src_label="v_s")
    g += [arrowto(120, 150, 150, 150, size=6), label(135, 136, "i_s", italic=True),
          ln(310, 50, 340, 50), bumps(340, 50, 410, n=4), ln(410, 50, 440, 50), ln(440, 50, 440, 120), box(440, 150, 28, 60),
          label(462, 150, "Load", anchor="start"), ln(440, 180, 440, 250), ln(310, 250, 440, 250)]
    save("q-gate2014-s2-53", svg(510, 270, *g))


@fig("q-gate2015-s2-43", PE3)
def g2015_s2_43():
    """Bridge: T1 top left, D3 top right, D4 bottom left, D2 bottom right, all pointing up; Vs (+ at the left) between the leg
    midpoints, drawn in the middle; R across the rails with Vo (+ at the top)."""
    x1, x2, top, bot, y = 100, 260, 40, 240, 140
    g = [ln(x1, top, x2, top), ln(x1, bot, x2, bot), dot(x1, y), dot(x2, y),
         scr(x1, y, x1, top, size=11), diode(x1, bot, x1, y, size=11), diode(x2, y, x2, top, size=11), diode(x2, bot, x2, y, size=11),
         label(x1 - 16, 90, "T_1", anchor="end"), label(x1 - 16, 190, "D_4", anchor="end"),
         label(x2 + 14, 90, "D_3", anchor="start"), label(x2 + 14, 190, "D_2", anchor="start"),
         ln(x1, y, 164, y), vsrc(180, y, r=16), ln(196, y, x2, y), label(180, y - 28, "V_s"), label(150, y - 12, "+", size=12),
         ln(x2, top, 360, top), ln(x2, bot, 360, bot), zig(360, top, 360, bot), label(376, 140, "R", anchor="start"),
         label(400, 60, "+", size=13), label(400, 140, "V_o", anchor="start"), label(400, 220, "−", size=13)]
    save("q-gate2015-s2-43", svg(450, 260, *g))


@fig("q-gate2023-58", PE3)
def g2023_58():
    """Left leg T1 over T2, right leg D1 over T3, all pointing up; Vin = 100 sin(100 pi t) V (+ to the left leg); a 10 A
    current source (arrow down) from the top rail to the bottom rail; VO with + at the top."""
    g, m = _bridge("TTDT", ya=150, yb=200, names=("T_1", "T_2", "D_1", "T_3"), src_label="V_in = 100 sin(100πt) V")
    x = 420
    g += [ln(310, 50, x, 50), ln(310, 250, x, 250), ln(x, 50, x, 134), csrc(x, 150, r=16, up=False), ln(x, 166, x, 250),
          label(x - 22, 150, "10 A", anchor="end"), label(x + 40, 62, "+", size=13), label(x + 40, 150, "V_O", anchor="start"),
          label(x + 40, 238, "−", size=13)]
    save("q-gate2023-58", svg(670, 270, '<g transform="translate(180,0)">' + "\n".join(g) + "</g>"))


def _conv_box(cx, cy, w=60, h=110):
    return [box(cx, cy, w, h), scr(cx, cy + 22, cx, cy - 22, size=12)]


@fig("q-gate2018-49", PE3)
def g2018_49():
    """Vm sin(wt) source feeding a rectifier box; its output Vo (+ at the top) feeds 2 ohm, 10 mH and an 80 V battery in series."""
    top, bot, bx = 50, 230, 210
    g = [ln(70, 100, 70, 124), vsrc(70, 140, r=16), ln(70, 156, 70, 180), ln(70, 100, bx - 30, 100), ln(70, 180, bx - 30, 180),
         label(46, 140, "V_m sin(ωt)", anchor="end")] + _conv_box(bx, 140, 60, 180)
    x = 330
    g += [ln(bx + 30, top, x, top), ln(bx + 30, bot, x, bot), zig(x, top, x, 105), label(x + 16, 78, "2 Ω", anchor="start"),
          coil(x, 110, 160, turns=4, side=1), ln(x, 105, x, 110), label(x + 20, 135, "10 mH", anchor="start"),
          ln(x, 160, x, 180), battery_v(x, 180, 210), ln(x, 210, x, bot), label(x + 20, 195, "80 V battery", anchor="start"),
          label(280, 62, "+", size=13), label(280, 140, "V_o"), label(280, 218, "−", size=13)]
    save("q-gate2018-49", svg(560, 250, '<g transform="translate(60,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2025-48", PE3)
def g2025_48():
    """Star-connected three-phase source (three sine sources joined at a neutral) feeding a converter box; its output Vo
    (+ at the top) feeds 1 ohm, 100 mH and a 500 V battery in series."""
    bx, top, bot = 250, 50, 230
    n = (90, 160)
    g = [dot(*n)]
    ends = [(90, 90), (40, 200), (140, 200)]
    for (ex, ey) in ends:
        mx, my = (n[0] + ex) / 2, (n[1] + ey) / 2
        g += [ln(n[0], n[1], ex, ey)]
    g = [dot(*n), ln(90, 160, 90, 128), vsrc(90, 112, r=14), ln(90, 98, 90, 80),
         ln(90, 160, 66, 178), vsrc(54, 187, r=14), ln(42, 196, 30, 205),
         ln(90, 160, 114, 178), vsrc(126, 187, r=14), ln(138, 196, 150, 205)]
    g += [ln(90, 80, bx - 30, 80), ln(30, 205, 30, 230), ln(30, 230, 170, 230), ln(170, 230, 170, 140), ln(170, 140, bx - 30, 140),
          ln(150, 205, 160, 205), ln(160, 205, 160, 190), ln(160, 190, bx - 30, 190)]
    g = [s for s in g if s != ln(30, 230, 170, 230) and s != ln(170, 230, 170, 140) and s != ln(170, 140, bx - 30, 140)]
    g += [ln(30, 205, 30, 250), ln(30, 250, 175, 250), ln(175, 250, 175, 140), ln(175, 140, bx - 30, 140)]
    g += _conv_box(bx, 140, 60, 180)
    x = 380
    g += [ln(bx + 30, top, x, top), ln(bx + 30, bot, x, bot), zig(x, top, x, 105), label(x + 16, 78, "1 Ω", anchor="start"),
          coil(x, 110, 160, turns=4, side=1), ln(x, 105, x, 110), label(x + 20, 135, "100 mH", anchor="start"),
          ln(x, 160, x, 180), battery_v(x, 180, 210), ln(x, 210, x, bot), label(x + 20, 195, "500 V", anchor="start"),
          label(325, 62, "+", size=13), label(325, 140, "V_o"), label(325, 218, "−", size=13)]
    save("q-gate2025-48", svg(470, 270, *g))


@fig("q-gate2014-s1-53", PE3)
def g2014_s1_53():
    """Source 325 sin(314t) V (+ at the top); thyristor in the top wire; a diode across the load (cathode at the top); the Load."""
    t, b = 50, 200
    g = [ln(60, t, 60, 109), vsrc(60, 125, r=16), ln(60, 141, 60, b), label(36, 125, "325 sin(314t) V", anchor="end"),
         label(74, 100, "+", size=12), label(74, 152, "−", size=12),
         ln(60, t, 110, t), scr(110, t, 180, t, size=12, gate_side=-1), ln(180, t, 330, t), dot(240, t), dot(240, b),
         diode(240, b, 240, t, size=12), ln(330, t, 330, 95), box(330, 125, 28, 60), label(352, 125, "Load", anchor="start"),
         ln(330, 155, 330, b), ln(60, b, 330, b)]
    save("q-gate2014-s1-53", svg(530, 220, '<g transform="translate(130,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate1992-2-12", PE3)
def g1992_2_12():
    """e(t) = sqrt2 * 200 sin 314t (+ at the top); thyristor in the top wire; free-wheeling diode from the bottom wire up to the
    thyristor's cathode; then 0.2 ohm, a large L and a 20 V battery (+ at the top) in series; current i."""
    t, b = 50, 230
    g = [ln(60, t, 60, 124), vsrc(60, 140, r=16), ln(60, 156, 60, b), label(36, 140, "e(t) = √2·200 sin 314t", anchor="end"),
         label(74, 115, "+", size=12), label(74, 167, "−", size=12),
         ln(60, t, 100, t), scr(100, t, 170, t, size=12, gate_side=-1), ln(170, t, 210, t), dot(210, t), dot(210, b),
         diode(210, b, 210, t, size=12), ln(210, t, 250, t), zig(250, t, 330, t), label(290, t - 22, "0.2 Ω"),
         arrowto(232, t + 14, 248, t + 14, size=5), label(226, t + 14, "i", anchor="end", italic=True),
         ln(330, t, 360, t), ln(360, t, 360, 75), coil(360, 75, 145, turns=4, side=1), label(382, 110, "L", anchor="start", italic=True),
         ln(360, 145, 360, 170), battery_v(360, 170, 200), ln(360, 200, 360, b), label(382, 185, "20 V", anchor="start"),
         ln(60, b, 360, b)]
    save("q-gate1992-2-12", svg(600, 250, '<g transform="translate(190,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2011-54", PE3)
def g2011_54():
    """AC source, three-phase lines (///), a three-phase transformer, three-phase lines, a converter box with a thyristor; on its
    dc side the filter choke (inductor and resistor) in the top wire and the battery."""
    y = 110
    g = [vsrc(50, y, r=24), ln(74, y, 130, y), ln(96, y + 8, 106, y - 8), ln(101, y + 8, 111, y - 8), ln(106, y + 8, 116, y - 8),
         coil(140, 70, 150, turns=5, side=-1), coil(160, 70, 150, turns=5, side=1), ln(146, 66, 146, 154, w=1.2), ln(154, 66, 154, 154, w=1.2),
         ln(130, y, 140, y), ln(160, y, 220, y), ln(181, y + 8, 191, y - 8), ln(186, y + 8, 196, y - 8), ln(191, y + 8, 201, y - 8),
         box(255, y, 70, 80), scr(255, y + 22, 255, y - 22, size=12),
         ln(290, 80, 330, 80), bumps(330, 80, 390, n=4), zig(390, 80, 440, 80), ln(440, 80, 470, 80), label(400, 52, "Filter choke"),
         ln(470, 80, 470, 98), box(470, 112, 14, 28), ln(470, 126, 470, 145), ln(290, 145, 470, 145),
         label(486, 112, "Battery", anchor="start"), label(150, 172, "400 V/400 V")]
    save("q-gate2011-54", svg(560, 190, *g))


@fig("q-gate2014-s3-53", PE3)
def g2014_s3_53():
    """Lines R, Y, B (current IR in R) into the star primary of a 1:K transformer; delta secondary into a three-phase thyristor
    bridge (box); constant current Io into an R-L load."""
    ys = [60, 100, 140]
    g = []
    for yy, nm in zip(ys, ["R", "Y", "B"]):
        g += [label(30, yy, nm, anchor="end"), ln(36, yy, 120, yy)]
    g += [arrowto(60, 46, 90, 46, size=5), label(75, 32, "I_R", italic=True),
          box(175, 100, 110, 110, dash=True), label(175, 30, "1:K")]
    # star symbol
    cx, cy = 150, 100
    g += [ln(120, 60, cx, cy), ln(120, 100, cx, cy), ln(120, 140, cx, cy), dot(cx, cy), label(cx, cy + 34, "star", size=11)]
    # delta symbol
    g += [poly([(190, 75), (220, 125), (160 + 50, 75)], close=False), poly([(188, 125), (222, 125), (205, 72)], close=True),
          label(205, 140, "delta", size=11)]
    g = [s for s in g if s != poly([(190, 75), (220, 125), (160 + 50, 75)], close=False)]
    for yy in ys:
        g += [ln(230, yy, 300, yy)]
    g += [box(330, 100, 60, 110), scr(330, 122, 330, 78, size=12), ln(360, 60, 440, 60), ln(360, 140, 440, 140),
          arrowto(395, 48, 425, 48, size=5), label(410, 34, "I_o", italic=True)] + _rl_right(440, 60, 140, "R", "L")
    save("q-gate2014-s3-53", svg(500, 170, *g))


def _axes3(ox, oy, w, h, lab):
    return [arrowto(ox, oy, ox + w, oy, size=5), arrowto(ox, oy + h, ox, oy - h, size=5), label(ox - 30, oy - h + 6, lab),
            label(ox + w + 6, oy, "ωt", anchor="start", italic=True)]


@fig("q-gate1995-3-5", PE3)
def g1995_3_5():
    """Five output waveforms (a) to (e) for the matching question, drawn from the paper."""
    import math
    g = []
    W, H = 300, 40          # pi = 120 px
    def X(ox, th):
        return ox + th / math.pi * 120
    # (a) stepped phase voltage
    ox, oy = 60, 70
    g += _axes3(ox, oy, W, H, "(a)")
    lv = [1, 2, 1, -1, -2, -1]
    pts = []
    for k, v in enumerate(lv):
        pts += [(X(ox, k * math.pi / 3), oy - v * 15), (X(ox, (k + 1) * math.pi / 3), oy - v * 15)]
    g += [poly(pts, w=2), label(ox - 6, oy - 15, "E/3", anchor="end", size=11), label(ox - 6, oy - 30, "2E/3", anchor="end", size=11),
          label(X(ox, math.pi), oy + 14, "π", size=11), label(X(ox, 2 * math.pi), oy + 14, "2π", size=11)]
    # (b) quasi-square line voltage
    ox, oy = 460, 70
    g += _axes3(ox, oy, W, H, "(b)")
    p = [(0, 1), (2 / 3, 1), (2 / 3, 0), (1, 0), (1, -1), (5 / 3, -1), (5 / 3, 0), (2, 0)]
    pts = [(ox + a * 120, oy - v * 28) for a, v in p]
    g += [poly([(ox, oy)] + pts, w=2), label(ox - 6, oy - 28, "E", anchor="end", size=11), label(ox - 6, oy + 28, "−E", anchor="end", size=11),
          label(ox + 80, oy + 14, "2π/3", size=11), label(ox + 200, oy - 14, "5π/3", size=11)]
    # (c) full converter
    ox, oy = 60, 190
    g += _axes3(ox, oy, W, H, "(c)")
    a = math.pi / 3
    pts = []
    for i in range(0, 241):
        th = i / 240 * 2 * math.pi
        v = -math.sin(th) if th < a else (math.sin(th) if th < math.pi + a else -math.sin(th))
        pts.append((X(ox, th), oy - v * 32))
    g += [poly(pts, w=2), label(X(ox, a), oy + 14, "α", size=11), label(X(ox, math.pi + a), oy + 14, "π+α", size=11),
          label(ox - 6, oy - 32, "E_m", anchor="end", size=11)]
    # (d) six-pulse
    ox, oy = 460, 190
    g += _axes3(ox, oy, W, H, "(d)")
    pts = []
    for i in range(0, 241):
        th = i / 240 * 2 * math.pi
        ph = (th % (math.pi / 3)) - math.pi / 6
        pts.append((X(ox, th), oy - 34 * math.cos(ph)))
    g += [poly(pts, w=2), label(ox - 6, oy - 34, "V_m", anchor="end", size=11)]
    # (e) voltage-commutated chopper
    ox, oy = 260, 300
    g += _axes3(ox, oy, W, H, "(e)")
    pts = [(ox, oy - 15)]
    for k in range(3):
        s = ox + k * 100
        pts += [(s, oy - 15), (s + 50, oy - 15), (s + 62, oy - 30), (s + 66, oy), (s + 100, oy), (s + 100, oy - 15)]
    g += [poly(pts[:-1], w=2), label(ox - 6, oy - 15, "E", anchor="end", size=11), label(ox - 6, oy - 30, "2E", anchor="end", size=11),
          label(ox + 100, oy + 14, "T", size=11), label(ox + 200, oy + 14, "2T", size=11)]
    save("q-gate1995-3-5", svg(840, 350, *g))


# ---------------------------------------------------------------- Power Electronics Chapter 5: inverters
PE5 = "power-electronics/05-inverters"


def _c5_cell(x, yt, yb, name=None, kind="igbt", diode_=True, name_left=True):
    """One inverter switch between (x, yt) and (x, yb): an IGBT (or MOSFET, or a plain switch) with an anti-parallel
    diode drawn to its right (anode at the bottom, so it conducts upward, back to the + rail)."""
    m = (yt + yb) / 2
    g = []
    if kind == "igbt":
        a, _ = igbt(x - 16, m)
        g += [a, ln(x, yt, x, m - 28), ln(x, m + 28, x, yb)]
    elif kind == "mos":
        a, _ = nmos(x - 16, m)
        g += [a, ln(x, yt, x, m - 26), ln(x, m + 26, x, yb)]
    elif kind == "npn":
        a, _ = npn(x - 16, m)
        g += [a, ln(x, yt, x, m - 28), ln(x, m + 28, x, yb)]
    else:  # a plain switch: a blade that has opened to the right, with an arrow head
        g += [ln(x, yt, x, m - 16), ln(x, m + 16, x, yb), arrowto(x, m - 16, x + 14, m + 12, size=6)]
    if diode_:
        g += [ln(x, m - 22, x + 26, m - 22), diode(x + 26, m + 22, x + 26, m - 22, size=10), ln(x + 26, m + 22, x, m + 22),
              dot(x, m - 22), dot(x, m + 22)]
    if name:
        if name_left:
            g.append(_lab(x - (44 if kind in ("igbt", "mos", "npn") else 12), m, name, size=12, anchor="end", italic=True))
        else:
            g.append(_lab(x + (34 if diode_ else 18), m, name, size=12, anchor="start", italic=True))
    return "\n".join(g)


def _c5_bridge(ox, t, b, xl, xr, names, kind="igbt", diode_=True, src=None, name_left=True):
    """Single-phase full bridge: dc source at x = ox (from t to b), legs at xl and xr.
    names = (upper-left, lower-left, upper-right, lower-right). Returns (svg list, y of the leg midpoints)."""
    m = (t + b) / 2
    g = [ln(ox, t, xr, t), ln(ox, b, xr, b)]
    if src:
        g += [_vbatt(ox, m - 15, m + 15, src), ln(ox, t, ox, m - 15), ln(ox, m + 15, ox, b)]
    for x, (up, lo) in ((xl, names[:2]), (xr, names[2:])):
        g += [_c5_cell(x, t, m, up, kind, diode_, name_left), _c5_cell(x, m, b, lo, kind, diode_, name_left), dot(x, m), dot(x, t), dot(x, b)]
    return g, m


def _c5_wave(ox, oy, sx, sy, pts, w=2.2):
    """A waveform: pts in (x, y) data units, x scaled by sx from ox and y by sy up from oy."""
    return poly([(ox + a * sx, oy - v * sy) for a, v in pts], w=w)


def _c5_tick(x, y, s, below=True, size=11):
    return ln(x, y - 3, x, y + 3, w=1.2) + _lab(x, y + (13 if below else -11), s, size=size)


def _c5_steps(levels, x0=0.0):
    """[(width, level), ...] -> polyline points of a stepped wave starting at x0."""
    pts, x = [], x0
    for wdt, v in levels:
        pts += [(x, v), (x + wdt, v)]
        x += wdt
    return pts


def _c5_hline(x1, x2, y, hops=(), r=5):
    """Horizontal wire from x1 to x2 that hops (a small half circle upward) over the vertical wires at the given x."""
    g, x = [], x1
    for h in sorted(hops):
        g += [ln(x, y, h - r, y), path(f"M {h - r} {y} A {r} {r} 0 0 1 {h + r} {y}", w=1.5)]
        x = h + r
    g.append(ln(x, y, x2, y))
    return "\n".join(g)


def _c5_star(xs, m, nx=520, rlab=("R", "R", "R"), gap=30, rl=70):
    """Wires from the three leg midpoints (xs, all at height m) to a star load: three horizontal resistors whose right
    ends meet on a vertical bar at x = nx (the star point). Leg 3 feeds the top resistor, leg 2 the middle, leg 1 the
    bottom one. Returns (svg list, heights of the three resistors)."""
    x1, x2, x3 = xs
    xa = nx - rl
    ht, hm, hb = m - 40, m + 8, m + 60
    g = [ln(x1, m, x1 + gap, m), ln(x1 + gap, m, x1 + gap, m + 16), _c5_hline(x1 + gap, xa - 20, m + 16, (x2, x3)),
         ln(xa - 20, m + 16, xa - 20, hb), ln(xa - 20, hb, xa, hb),
         ln(x2, m, x2 + gap, m), ln(x2 + gap, m, x2 + gap, hm), _c5_hline(x2 + gap, xa, hm, (x3,)),
         ln(x3, m, xa - 40, m), ln(xa - 40, m, xa - 40, ht), ln(xa - 40, ht, xa, ht)]
    for k, (h, lab) in enumerate(zip((ht, hm, hb), rlab)):
        g += [zig(xa, h, nx, h), _lab((xa + nx) / 2, h - 15 if k == 0 else h + 16, lab, size=12)]
    g += [ln(nx, ht, nx, hb), dot(nx, hm), dot(nx, ht), dot(nx, hb)]
    return g, (ht, hm, hb)


@fig("q-gate2012-48", PE5)
def g2012_48():
    """Three-phase bridge of six switches S1 S3 S5 (top) and S4 S6 S2 (bottom), source Vd (+ at the top); the three leg
    midpoints feed a balanced star of R = 20 ohm per phase; vph marked across one resistor."""
    t, b = 40, 230
    xs = [140, 220, 300]
    g, m = _c5_3ph(60, t, b, xs, kind="sw", diode_=False)
    g += [_vbatt(60, m - 15, m + 15, "V_d"), ln(60, t, 60, m - 15), ln(60, m + 15, 60, b)]
    for x, up, lo in zip(xs, ("S_1", "S_3", "S_5"), ("S_4", "S_6", "S_2")):
        g += [_lab(x - 8, (t + m) / 2, up, size=12, anchor="end", italic=True), _lab(x - 8, (m + b) / 2, lo, size=12, anchor="end", italic=True)]
    nx = 520
    st, (ht, hm, hb) = _c5_star(xs, m, nx, ("R = 20 Ω", "R", "R"))
    g += st + [arrowto(nx - 50, ht + 14, nx - 20, ht + 14, size=5), _lab(nx - 35, ht + 27, "v_ph", size=12, italic=True),
               box(462, m + 10, 140, 150, dash=True), _lab(462, b + 22, "3-phase balanced load", size=12), _lab(200, b + 22, "3-phase inverter", size=12)]
    save("q-gate2012-48", svg(560, 265, *g))


@fig("q-gate2013-54", PE5)
def g2013_54():
    """Full bridge: Vdc source; Q1 with D1 (upper left), Q4 with D4 (lower left), Q3 with D3 (upper right), Q2 with D2
    (lower right). From the left midpoint a wire goes right to a series L and R; the R returns to the right midpoint.
    vo is + at the left midpoint; io flows from the left midpoint through L."""
    t, b = 40, 220
    g, m = _c5_bridge(50, t, b, 150, 280, ("Q_1", "Q_4", "Q_3", "Q_2"), "igbt", True, None)
    g += [circ(50, m, 16), _lab(50, m - 6, "+", size=12), _lab(50, m + 8, "−", size=12), ln(50, t, 50, m - 16), ln(50, m + 16, 50, b),
          _lab(28, m, "V_dc", anchor="end", italic=True),
          _lab(190, 72, "D_1", size=12, anchor="start"), _lab(320, 72, "D_3", size=12, anchor="start"),
          _lab(190, 166, "D_4", size=12, anchor="start"), _lab(320, 166, "D_2", size=12, anchor="start")]
    yl, yr = 118, 144
    g += [dot(150, yl), _c5_hline(150, 370, yl, (280,)), dot(280, yr), ln(280, yr, 460, yr),
          ln(370, yl, 370, 70), ln(370, 70, 380, 70), bumps(380, 70, 430, n=4), _lab(405, 52, "L", italic=True), ln(430, 70, 460, 70),
          zig(460, 70, 460, yr), _lab(472, 108, "R", italic=True, anchor="start"), _cur(384, 86, 420, 86, "i_o", 402, 98),
          _lab(352, yl - 10, "+", size=13), _lab(352, yr + 12, "−", size=13), _lab(395, 131, "v_o", italic=True, size=12)]
    save("q-gate2013-54", svg(510, 240, *g))

@fig("q-gate2014-s1-55", PE5)
def g2014_s1_55():
    """One period: +100 V from 0 to alpha, -100 V from alpha to 180 - alpha, +100 V from 180 - alpha to 180,
    -100 V from 180 to 180 + alpha, +100 V from 180 + alpha to 360 - alpha, -100 V from 360 - alpha to 360."""
    ox, oy, sx, sy = 50, 110, 1.4, 0.6
    a = 70
    lv = [(a, 100), (180 - 2 * a, -100), (a, 100), (a, -100), (180 - 2 * a, 100), (a, -100)]
    pts = [(0, 0)] + _c5_steps(lv) + [(360, 0)]
    g = [ln(ox, oy, ox + 380 * sx, oy, w=1.2), arrowto(ox + 360 * sx, oy, ox + 384 * sx, oy, size=7), ln(ox, oy - 80, ox, oy + 80, w=1.2),
         _c5_wave(ox, oy, sx, sy, pts), _lab(ox + 390 * sx, oy, "ωt (degree)", size=12, anchor="start")]
    for x, s in [(0, "0"), (a, "α"), (180 - a, "180−α"), (180, "180"), (180 + a, "180+α"), (360 - a, "360−α"), (360, "360")]:
        g.append(_c5_tick(ox + x * sx, oy, s, below=True))
    g += [_lab(ox + a / 2 * sx, oy - 100 * sy - 12, "100 V", size=12), _lab(ox + 90 * sx, oy + 100 * sy + 14, "−100 V", size=12),
          _lab(ox + (180 - a / 2) * sx, oy - 100 * sy - 12, "100 V", size=12), _lab(ox + 270 * sx, oy - 100 * sy - 12, "100 V", size=12),
          _lab(ox + (180 + a / 2) * sx, oy + 100 * sy + 14, "−100 V", size=12), _lab(ox + (360 - a / 2) * sx, oy + 100 * sy + 14, "−100 V", size=12)]
    save("q-gate2014-s1-55", svg(660, 200, *g))


@fig("q-gate2014-s3-55", PE5)
def g2014_s3_55():
    """VDC with two equal capacitors C in series (midpoint O); leg S1 (top) / S3 (bottom) with midpoint A, leg S2 (top) /
    S4 (bottom) with midpoint B; each switch has an anti-parallel diode; the load is between A and B with iL from A to B.
    Gate pulses: S1, S4 from theta to pi - theta; S2, S3 from pi + theta to 2 pi - theta."""
    t, b = 30, 210
    m = (t + b) / 2
    g = [ln(30, t, 370, t), ln(30, b, 370, b), _vbatt(30, m - 15, m + 15, "V_DC", signs=False), ln(30, t, 30, m - 15), ln(30, m + 15, 30, b),
         dot(90, t), dot(90, b), cap_v(90, t, m - 8), cap_v(90, m + 8, b), ln(90, m - 8, 90, m + 8), dot(90, m), _lab(80, m, "O", anchor="end", size=12),
         _lab(104, m - 40, "C", italic=True, anchor="start", size=12), _lab(104, m + 44, "C", italic=True, anchor="start", size=12)]
    for x, up, lo in ((180, "S_1", "S_3"), (340, "S_2", "S_4")):
        g += [_c5_cell(x, t, m, up, "sw", True), _c5_cell(x, m, b, lo, "sw", True), dot(x, m), dot(x, t), dot(x, b)]
    g += [_lab(172, m + 2, "A", anchor="end", size=12), _lab(350, m + 2, "B", anchor="start", size=12),
          ln(180, m, 235, m), box(260, m, 50, 22), _lab(260, m, "Load", size=11), ln(285, m, 340, m), _cur(190, m + 10, 222, m + 10), _lab(228, m + 13, "i_L", size=12, anchor="start", italic=True)]
    # gate pulse graphs
    ox, sx = 470, 50
    for y0, a1, a2, nm in ((80, 0.3, math.pi - 0.3, "S_1, S_4"), (180, math.pi + 0.3, 2 * math.pi - 0.3, "S_2, S_3")):
        g += [ln(ox, y0, ox + 2 * math.pi * sx + 20, y0, w=1.2), ln(ox, y0 + 12, ox, y0 - 50, w=1.2), _lab(ox - 6, y0 - 15, nm, size=12, anchor="end"),
              poly([(ox + a1 * sx, y0), (ox + a1 * sx, y0 - 26), (ox + a2 * sx, y0 - 26), (ox + a2 * sx, y0)], w=2)]
        g += [ln(ox + math.pi * sx, y0 - 40, ox + math.pi * sx, y0 + 4, dash=True), ln(ox + 2 * math.pi * sx, y0 - 40, ox + 2 * math.pi * sx, y0 + 4, dash=True)]
    g += [_lab(ox + 0.3 * 50, 94, "θ", size=11), _lab(ox + (math.pi - 0.3) * 50, 94, "π−θ", size=11), _lab(ox + math.pi * 50 + 8, 94, "π", size=11),
          _lab(ox + 2 * math.pi * 50, 94, "2π", size=11), _lab(ox + (math.pi + 0.3) * 50, 194, "π+θ", size=11),
          _lab(ox + (2 * math.pi - 0.3) * 50, 194, "2π−θ", size=11)]
    save("q-gate2014-s3-55", svg(850, 225, '<g transform="translate(30,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2015-s1-43", PE5)
def g2015_s1_43():
    """Vin (dc source) feeds a box 'Full-bridge VSI'; its output VR goes through a series L to a capacitor C in parallel with
    R; Vo is across R."""
    t, b = 50, 130
    g = [circ(50, 90, 14), _lab(50, 84, "+", size=11), _lab(50, 97, "−", size=11), ln(50, t, 50, 76), ln(50, 104, 50, b), _lab(30, 90, "V_in", anchor="end", italic=True),
         ln(50, t, 110, t), ln(50, b, 110, b), box(150, 90, 80, 90), _lab(150, 80, "Full-bridge", size=12), _lab(150, 100, "VSI", size=12),
         ln(190, t, 240, t), ln(190, b, 360, b), _lab(205, 68, "+", size=12), _lab(206, 90, "V_R", italic=True, anchor="start", size=12), _lab(205, 114, "−", size=12),
         bumps(240, t, 290, n=4), _lab(265, t - 20, "L", italic=True), ln(290, t, 360, t), dot(310, t), dot(310, b), cap_v(310, t, b),
         _lab(296, 90, "C", italic=True, anchor="end"), zig(360, t, 360, b), _lab(348, 90, "R", italic=True, anchor="end"),
         _lab(378, 68, "+", size=12), _lab(380, 90, "V_o", italic=True, anchor="start", size=12), _lab(378, 114, "−", size=12)]
    save("q-gate2015-s1-43", svg(420, 150, *g))


@fig("q-gate2017-2-39", PE5)
def g2017_2_39():
    """Two sources VDC in series (each + at the top); their midpoint connects through R and L to the midpoint of switch
    S1 (top) and switch S2 (bottom), which sit between the outer ends of the two sources."""
    g = [circ(60, 80, 16), _lab(60, 72, "+", size=11), _lab(60, 90, "−", size=11), circ(60, 200, 16), _lab(60, 192, "+", size=11), _lab(60, 210, "−", size=11),
         _lab(36, 80, "V_DC", anchor="end", italic=True), _lab(36, 200, "V_DC", anchor="end", italic=True),
         ln(60, 20, 60, 64), ln(60, 96, 60, 184), ln(60, 216, 60, 260), ln(60, 20, 260, 20), ln(60, 260, 260, 260),
         ln(260, 20, 260, 60), arrowto(260, 60, 278, 90, size=6), ln(260, 100, 260, 180), dot(260, 140), _lab(272, 50, "S_1", anchor="start", italic=True),
         arrowto(260, 180, 278, 210, size=6), ln(260, 220, 260, 260), _lab(272, 232, "S_2", anchor="start", italic=True),
         dot(60, 140), ln(60, 140, 120, 140), zig(120, 140, 170, 140), _lab(145, 124, "R", italic=True), bumps(180, 140, 230, n=4),
         ln(170, 140, 180, 140), _lab(205, 122, "L", italic=True), ln(230, 140, 260, 140)]
    save("q-gate2017-2-39", svg(320, 275, *g))


@fig("q-gate2022-58", PE5)
def g2022_58():
    """v(t): a square wave, positive from 0 to 0.5T, negative from 0.5T to T, positive again after T."""
    ox, oy, sx = 60, 90, 300
    g = [ln(ox - 20, oy, ox + 1.25 * sx, oy, w=1.2), arrowto(ox + 1.2 * sx, oy, ox + 1.28 * sx, oy, size=7), arrowto(ox, oy + 60, ox, oy - 75, size=7),
         poly([(ox - 20, oy + 40), (ox, oy + 40), (ox, oy - 40), (ox + 0.5 * sx, oy - 40), (ox + 0.5 * sx, oy + 40), (ox + sx, oy + 40), (ox + sx, oy - 40),
               (ox + 1.12 * sx, oy - 40)], w=2.2),
         _lab(ox - 6, oy + 12, "0", anchor="end", size=12), _lab(ox + 0.5 * sx - 18, oy + 14, "0.5T", size=12), _lab(ox + sx - 14, oy + 14, "T", size=12),
         _lab(ox + 1.3 * sx, oy, "t (sec)", anchor="start", size=12), _lab(ox - 8, oy - 76, "v(t)", anchor="end", italic=True, size=12)]
    save("q-gate2022-58", svg(520, 160, *g))


@fig("q-gate2026-47", PE5)
def g2026_47():
    """Full bridge of four MOSFETs with anti-parallel diodes: S1 (upper left), S4 (lower left), S3 (upper right), S2 (lower
    right); Vdc on the left; an inductor L between the two leg midpoints, iL leaving the left midpoint. Right: iL is a
    triangle between -5 A and +5 A: -5 at t = 0, +5 at 10 us, -5 at 20 us, +5 at 30 us, -5 at 40 us."""
    t, b = 30, 200
    g, m = _c5_bridge(50, t, b, 140, 250, ("S_1", "S_4", "S_3", "S_2"), "mos", True, None)
    g += [circ(50, m, 16), _lab(50, m - 6, "+", size=12), _lab(50, m + 8, "−", size=12), ln(50, t, 50, m - 16), ln(50, m + 16, 50, b),
          _lab(28, m, "V_dc", anchor="end", italic=True)]
    yl, yr = 106, 126
    g += [dot(140, yl), _c5_hline(140, 320, yl, (250,)), ln(320, yl, 320, 40), ln(320, 40, 380, 40), ln(380, 40, 380, 60),
          coil(380, 60, 120, turns=4, side=1), ln(380, 120, 380, 150), ln(380, 150, 340, 150), ln(340, 150, 340, yr), ln(340, yr, 250, yr), dot(250, yr),
          _lab(398, 90, "L", italic=True, anchor="start"), _cur(330, 28, 366, 28, "i_L", 348, 16)]
    ox, oy, sx, sy = 470, 115, 5.2, 9
    g += [ln(ox, oy, ox + 46 * sx, oy, w=1.2), arrowto(ox + 44 * sx, oy, ox + 47 * sx, oy, size=7), arrowto(ox, oy + 60, ox, oy - 70, size=7),
          _c5_wave(ox, oy, sx, sy, [(0, -5), (10, 5), (20, -5), (30, 5), (40, -5), (44, -3)], w=2),
          ln(ox, oy - 5 * sy, ox + 42 * sx, oy - 5 * sy, dash=True), ln(ox, oy + 5 * sy, ox + 42 * sx, oy + 5 * sy, dash=True),
          _lab(ox - 6, oy - 5 * sy, "5", anchor="end", size=12), _lab(ox - 6, oy + 5 * sy, "−5", anchor="end", size=12), _lab(ox - 6, oy, "0", anchor="end", size=12),
          _lab(ox + 10 * sx, oy + 14, "10", size=11), _lab(ox + 20 * sx, oy - 12, "20", size=11), _lab(ox + 30 * sx, oy + 14, "30", size=11),
          _lab(ox + 40 * sx, oy - 12, "40", size=11), _lab(ox + 48 * sx, oy, "t (μs)", anchor="start", size=12), _lab(ox + 8, oy - 72, "i_L (A)", anchor="start", italic=True, size=12)]
    save("q-gate2026-47", svg(760, 220, *g))

@fig("q-gate2008-59", PE5)
def g2008_59():
    """Full bridge of four switches, each with an anti-parallel diode, fed by a 200 V dc source; a 0.1 H inductor between
    the two leg midpoints, current io from left to right."""
    t, b = 30, 200
    g, m = _c5_bridge(50, t, b, 160, 300, (None, None, None, None), "sw", True, "200 V")
    g += [ln(160, m, 190, m), bumps(195, m, 255, n=5), ln(190, m, 195, m), ln(255, m, 300, m), _lab(225, m - 22, "0.1 H", size=12),
          _cur(198, m + 16, 232, m + 16, "i_o", 215, m + 30)]
    save("q-gate2008-59", svg(400, 220, '<g transform="translate(30,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2009-44", PE5)
def g2009_44():
    """Current source inverter: a 10 A current source on the right feeds the top rail. Left leg: T1 (top), then node P,
    diode D1 down to the load node X, diode D4 down to node Q, T4 to the bottom rail. Right leg: T3, node P', D3 to load
    node Y, D2 to node Q', T2 to the bottom rail. A 0.1 uF capacitor between P and P' (+ at P'); a 0.1 uF capacitor between
    Q and Q' (+ at Q'); a 10 ohm load between X and Y."""
    t, b = 30, 290
    xl, xr = 90, 290
    yP, yX, yQ = 90, 160, 230
    g = [ln(xl, t, 380, t), ln(xl, b, 380, b), csrc(380, 160, 16, up=True), ln(380, t, 380, 144), ln(380, 176, 380, b), _lab(402, 160, "10 A", anchor="start")]
    for x, top, d_up, d_lo, bot in ((xl, "T_1", "D_1", "D_4", "T_4"), (xr, "T_3", "D_3", "D_2", "T_2")):
        g += [scr(x, t, x, yP - 10, size=12), ln(x, yP - 10, x, yP), dot(x, yP), diode(x, yP, x, yX, size=12), dot(x, yX),
              diode(x, yX, x, yQ, size=12), dot(x, yQ), scr(x, yQ + 10, x, b, size=12), ln(x, yQ, x, yQ + 10),
              _lab(x - 20, (t + yP) / 2, top, anchor="end", italic=True, size=12), _lab(x - 20, (yP + yX) / 2, d_up, anchor="end", italic=True, size=12),
              _lab(x - 20, (yX + yQ) / 2, d_lo, anchor="end", italic=True, size=12), _lab(x - 20, (yQ + b) / 2, bot, anchor="end", italic=True, size=12)]
    g += [cap_h(xl, xr, yP), _lab(190, yP - 22, "0.1 μF", size=12), _lab(204, yP + 18, "+", size=12),
          cap_h(xl, xr, yQ), _lab(190, yQ + 22, "0.1 μF", size=12), _lab(176, yQ - 16, "−", size=12), _lab(204, yQ - 16, "+", size=12),
          ln(xl, yX, 160, yX), box(190, yX, 60, 22), _lab(190, yX, "10 Ω", size=12), ln(220, yX, xr, yX)]
    save("q-gate2009-44", svg(460, 310, *g))


@fig("q-gate2021-55", PE5)
def g2021_55():
    """Left: a 325 V battery feeds a full bridge of four switches; the load resistor is between the leg midpoints a and b.
    Right: v_ab is 0 up to theta, +325 V from theta to pi - theta (centred on pi/2), 0 to pi + theta, -325 V from
    pi + theta to 2 pi - theta, then 0."""
    t, b = 30, 200
    g, m = _c5_bridge(60, t, b, 150, 230, (None, None, None, None), "sw", False, "325V")
    ya, yb = 105, 128
    g += [dot(150, ya), _lab(142, ya - 2, "a", size=12, anchor="end"), _c5_hline(150, 280, ya, (230,)), ln(280, ya, 280, 50), ln(280, 50, 310, 50),
          ln(310, 50, 310, 80), box(310, 105, 14, 50), ln(310, 130, 310, 175), ln(310, 175, 260, 175), ln(260, 175, 260, yb), ln(260, yb, 230, yb),
          dot(230, yb), _lab(222, yb + 12, "b", size=12, anchor="end")]
    ox, oy, sx, sy = 400, 115, 42, 0.17
    th = 0.45
    pts = [(0, 0), (th, 0), (th, 325), (math.pi - th, 325), (math.pi - th, 0), (math.pi + th, 0), (math.pi + th, -325), (2 * math.pi - th, -325),
           (2 * math.pi - th, 0), (2 * math.pi, 0)]
    g += [ln(ox - 10, oy, ox + 2 * math.pi * sx + 30, oy, w=1.2), arrowto(ox + 2 * math.pi * sx + 20, oy, ox + 2 * math.pi * sx + 34, oy, size=7),
          arrowto(ox, oy + 75, ox, oy - 80, size=7), _c5_wave(ox, oy, sx, sy, pts),
          ln(ox, oy - 325 * sy, ox + th * sx, oy - 325 * sy, dash=True), ln(ox, oy + 325 * sy, ox + (math.pi + th) * sx, oy + 325 * sy, dash=True),
          ln(ox + math.pi / 2 * sx, oy - 75, ox + math.pi / 2 * sx, oy + 5, dash=True), ln(ox + math.pi * sx, oy - 75, ox + math.pi * sx, oy + 5, dash=True),
          _lab(ox - 4, oy - 325 * sy, "325V", anchor="end", size=11), _lab(ox - 4, oy + 325 * sy, "−325V", anchor="end", size=11), _lab(ox - 4, oy - 8, "0", anchor="end", size=11),
          _lab(ox + th * sx, oy + 14, "θ", size=12), _lab(ox + math.pi / 2 * sx, oy + 16, "π/2", size=11), _lab(ox + math.pi * sx + 6, oy - 10, "π", size=12),
          _lab(ox + 2 * math.pi * sx, oy - 10, "2π", size=12), _lab(ox + 2 * math.pi * sx + 40, oy, "ωt", anchor="start", italic=True, size=12),
          _lab(ox + 8, oy - 82, "v_ab", anchor="start", italic=True, size=12)]
    save("q-gate2021-55", svg(740, 220, *g))

@fig("q-gate2002-2-23", PE5)
def g2002_2_23():
    """Fig. 2.23 (a): dc source Vs (+ at the top) feeding two legs of transistors with anti-parallel diodes; leg midpoints
    1 and 2 give pole voltages v1 and v2 measured from the negative rail 0. Fig. 2.23 (b): v10 is Vs from 0 to pi, 0 from
    pi to 2 pi, and so on; v20 is the same wave delayed by phi."""
    t, b = 30, 200
    g, m = _c5_bridge(40, t, b, 130, 250, (None, None, None, None), "npn", True, "V_s")
    g += [odot(178, m), ln(130, m, 174, m), _lab(178, m - 14, "1", size=12),
          odot(298, m), ln(250, m, 294, m), _lab(298, m - 14, "2", size=12),
          _lab(190, b + 14, "0", size=12), dot(190, b)]
    ox, sx, sy = 400, 34, 46
    ph = 0.7
    for y0, d, nm in ((80, 0.0, "v_10"), (190, ph, "v_20")):
        pts = [(0, 0)] if d else []
        pts += [(d, 0), (d, 1), (d + math.pi, 1), (d + math.pi, 0), (d + 2 * math.pi, 0), (d + 2 * math.pi, 1), (d + 3 * math.pi, 1), (d + 3 * math.pi, 0)]
        g += [ln(ox, y0, ox + 3.6 * math.pi * sx, y0, w=1.2), arrowto(ox + 3.5 * math.pi * sx, y0, ox + 3.65 * math.pi * sx, y0, size=7),
              ln(ox, y0 + 10, ox, y0 - 62, w=1.2), _c5_wave(ox, y0, sx, sy, [p for p in pts if p[0] <= 3.4 * math.pi]),
              _lab(ox - 6, y0 - sy, "V_s", anchor="end", size=11), _lab(ox - 6, y0 - 10, nm, anchor="end", size=11, italic=True),
              _lab(ox + 3.7 * math.pi * sx, y0, "θ", anchor="start", italic=True, size=12)]
    g += [_lab(ox + 6, 94, "0", size=11), _lab(ox + math.pi * sx, 94, "π", size=11), _lab(ox + 2 * math.pi * sx, 94, "2π", size=11),
          ln(ox + ph * sx, 196, ox + ph * sx, 30, dash=True), ln(ox, 205, ox + ph * sx, 205, w=1.2), _lab(ox + ph * sx / 2, 218, "Tφ", size=11),
          ln(ox + 2 * math.pi * sx, 84, ox + 2 * math.pi * sx, 190, dash=True)]
    save("q-gate2002-2-23", svg(860, 230, *g))


@fig("q-gate2017-1-24", PE5)
def g2017_1_24():
    """Full bridge of four switches S1 (upper left), S4 (lower left), S3 (upper right), S2 (lower right) fed by 220 V;
    a LOAD between the two leg midpoints, with v_o(t) + on the left."""
    t, b = 30, 200
    g, m = _c5_bridge(50, t, b, 150, 290, ("S_1", "S_4", "S_3", "S_2"), "sw", False, None, name_left=True)
    g += [circ(50, m, 16), _lab(50, m - 6, "+", size=12), _lab(50, m + 8, "−", size=12), ln(50, t, 50, m - 16), ln(50, m + 16, 50, b),
          _lab(28, m, "220 V", anchor="end"), ln(150, m, 185, m), box(220, m, 70, 26), _lab(220, m, "LOAD", size=12), ln(255, m, 290, m),
          _lab(175, m + 26, "+", size=13), _lab(220, m + 28, "v_o(t)", italic=True, size=12), _lab(265, m + 26, "−", size=13)]
    save("q-gate2017-1-24", svg(370, 220, '<g transform="translate(30,0)">' + "\n".join(g) + "</g>"))


def _c5_3ph(ox, t, b, xs, names=None, kind="igbt", diode_=True):
    m = (t + b) / 2
    g = [ln(ox, t, xs[-1], t), ln(ox, b, xs[-1], b)]
    for i, x in enumerate(xs):
        up, lo = (names[i] if names else (None, None))
        g += [_c5_cell(x, t, m, up, kind, diode_), _c5_cell(x, m, b, lo, kind, diode_), dot(x, m), dot(x, t), dot(x, b)]
    return g, m


@fig("q-gate2017-1-25", PE5)
def g2017_1_25():
    """Three-phase bridge of six IGBTs with anti-parallel diodes fed by a 600 V dc source; the three leg midpoints feed a
    star of three 20 ohm resistors."""
    t, b = 30, 230
    xs = [120, 220, 320]
    g, m = _c5_3ph(40, t, b, xs)
    g += [circ(40, m, 16), _lab(40, m - 6, "+", size=12), _lab(40, m + 8, "−", size=12), ln(40, t, 40, m - 16), ln(40, m + 16, 40, b),
          _lab(18, m, "600 V", anchor="end")]
    st, _ = _c5_star(xs, m, 530, ("20 Ω", "20 Ω", "20 Ω"), gap=34)
    g += st
    save("q-gate2017-1-25", svg(590, 250, '<g transform="translate(30,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2020-22", PE5)
def g2020_22():
    """v(t) over two cycles: +100 V from sigma to pi - sigma (centred on pi/2), -100 V from pi + sigma to 2 pi - sigma
    (centred on 3 pi/2), and the same again from 2 pi to 4 pi; zero for sigma on each side of every zero crossing."""
    ox, oy, sx, sy = 70, 112, 50, 0.55
    sg = 0.45
    P = math.pi
    pts = [(0, 0)]
    for k in range(2):
        b = 2 * P * k
        pts += [(b + sg, 0), (b + sg, 100), (b + P - sg, 100), (b + P - sg, 0), (b + P + sg, 0), (b + P + sg, -100), (b + 2 * P - sg, -100), (b + 2 * P - sg, 0)]
    pts.append((4 * P, 0))
    g = [ln(ox - 10, oy, ox + 4 * P * sx + 20, oy, w=1.2), arrowto(ox + 4 * P * sx + 10, oy, ox + 4 * P * sx + 26, oy, size=7),
         arrowto(ox, oy + 80, ox, oy - 80, size=7), _c5_wave(ox, oy, sx, sy, pts),
         _lab(ox - 6, oy - 100 * sy, "100 V", anchor="end", size=11), _lab(ox - 6, oy + 100 * sy, "−100 V", anchor="end", size=11),
         _lab(ox - 6, oy + 2, "0", anchor="end", size=11), _lab(ox + 4 * P * sx + 30, oy, "ωt", anchor="start", italic=True, size=12),
         _lab(ox + 8, oy - 96, "v(t)", anchor="start", italic=True, size=12)]
    for x, s_ in [(P / 2, "π/2"), (P, "π"), (1.5 * P, "3π/2"), (2 * P, "2π"), (2.5 * P, "5π/2"), (3 * P, "3π"), (3.5 * P, "7π/2"), (4 * P, "4π")]:
        below = s_ in ("π/2", "5π/2")
        g.append(_lab(ox + x * sx, oy + (14 if below else -12) if s_ not in ("π", "2π", "3π", "4π") else oy + (14 if s_ in ("π", "3π") else -12), s_, size=11))
    for z in (0, P, 2 * P, 3 * P, 4 * P):
        for side in ((1,) if z == 0 else (-1,) if z == 4 * P else (-1, 1)):
            x = ox + (z + side * sg) * sx
            g += [ln(x, oy - 70, x, oy + 70, dash=True), _lab(ox + (z + side * sg / 2) * sx, oy - 76, "σ", size=12)]
    save("q-gate2020-22", svg(760, 205, *g))


@fig("pe5-hb-ckt", PE5)
def pe5_hb_ckt():
    """Lesson figure: the half-bridge inverter. Two equal sources Vdc/2 in series (midpoint O); switch S1 with diode D1
    from the + rail to A, switch S2 with diode D2 from A to the - rail; the load is between A and O."""
    t, b = 30, 230
    m = (t + b) / 2
    g = [ln(60, t, 220, t), ln(60, b, 220, b), _vbatt(60, 65, 95, "V_dc / 2"), ln(60, t, 60, 65), ln(60, 95, 60, m),
         _vbatt(60, 165, 195, "V_dc / 2"), ln(60, m, 60, 165), ln(60, 195, 60, b), dot(60, m), _lab(48, m, "O", size=12, anchor="end"),
         _c5_cell(220, t, m, "S_1", "igbt", True), _c5_cell(220, m, b, "S_2", "igbt", True), dot(220, m), dot(220, t), dot(220, b),
         _lab(256, 80, "D_1", size=12, anchor="start"), _lab(256, 180, "D_2", size=12, anchor="start"),
         ln(220, m, 300, m), ln(300, m, 300, 100), box(330, 100, 50, 22) if False else "", ln(300, 100, 420, 100), box(420, m, 30, 60),
         ln(420, 100, 420, m - 30), ln(420, m + 30, 420, 165), ln(420, 165, 120, 165) if False else "",
         _lab(442, m, "load", size=12, anchor="start"), dot(220, m), _lab(232, m + 14, "A", size=12, anchor="start")]
    # return wire from the load back to O, drawn below the bridge
    g += [ln(420, m + 30, 420, 250), ln(420, 250, 30, 250), ln(30, 250, 30, m), ln(30, m, 60, m)]
    g = [x for x in g if x]
    g += [_lab(60, 272, "S_1 on: v_AO = +V_dc /2", size=12, anchor="start"), _lab(270, 272, "S_2 on: v_AO = −V_dc /2", size=12, anchor="start")]
    save("pe5-hb-ckt", svg(540, 285, '<g transform="translate(40,0)">' + "\n".join(g) + "</g>"))


@fig("pe5-fb-ckt", PE5)
def pe5_fb_ckt():
    """Lesson figure: the full-bridge inverter. S1 (upper left), S4 (lower left), S3 (upper right), S2 (lower right), each
    with an anti-parallel diode of the same number; the load is between the leg midpoints A and B."""
    t, b = 30, 230
    g, m = _c5_bridge(60, t, b, 170, 330, ("S_1", "S_4", "S_3", "S_2"), "igbt", True, "V_dc")
    g += [_lab(206, 80, "D_1", size=12, anchor="start"), _lab(366, 80, "D_3", size=12, anchor="start"),
          _lab(206, 180, "D_4", size=12, anchor="start"), _lab(366, 180, "D_2", size=12, anchor="start"),
          _lab(162, m + 14, "A", size=12, anchor="end"), _lab(340, m + 14, "B", size=12, anchor="start"),
          ln(170, m, 220, m), box(250, m, 60, 24), _lab(250, m, "load", size=12), ln(280, m, 330, m),
          _lab(205, m - 14, "+", size=13), _lab(250, m - 22, "v_AB", size=12, italic=True), _lab(295, m - 14, "−", size=13),
          _lab(40, 262, "S_1 and S_2 on: v_AB = +V_dc", size=12, anchor="start"), _lab(250, 262, "S_3 and S_4 on: v_AB = −V_dc", size=12, anchor="start")]
    save("pe5-fb-ckt", svg(470, 280, '<g transform="translate(40,0)">' + "\n".join(g) + "</g>"))


@fig("pe5-3ph-ckt", PE5)
def pe5_3ph_ckt():
    """Lesson figure: the three-phase bridge inverter. Legs a, b, c: S1/S4, S3/S6, S5/S2; a star load with neutral N;
    the dc midpoint O drawn with two half sources."""
    t, b = 30, 230
    xs = [150, 260, 370]
    g, m = _c5_3ph(60, t, b, xs, names=[("S_1", "S_4"), ("S_3", "S_6"), ("S_5", "S_2")])
    g += [_vbatt(60, 65, 95, "V_dc / 2"), ln(60, t, 60, 65), ln(60, 95, 60, m), _vbatt(60, 165, 195, "V_dc / 2"), ln(60, m, 60, 165),
          ln(60, 195, 60, b), dot(60, m), _lab(48, m, "O", size=12, anchor="end")]
    for x, nm in zip(xs, "abc"):
        g.append(_lab(x + 6, m - 10, nm, size=12, anchor="start", italic=True))
    st, (ht, hm, hb) = _c5_star(xs, m, 600, ("R (phase c)", "R (phase b)", "R (phase a)"), gap=34, rl=90)
    g += st + [_lab(612, hm, "N", size=12, anchor="start")]
    g += [_lab(20, 262, "each leg's midpoint is a pole: its upper switch on gives +V_dc /2 from O, its lower switch on gives −V_dc /2", size=12, anchor="start")]
    save("pe5-3ph-ckt", svg(720, 280, '<g transform="translate(40,0)">' + "\n".join(g) + "</g>"))


@fig("pe5-csi-ckt", PE5)
def pe5_csi_ckt():
    """Lesson figure: the capacitor-commutated (auto-sequential) current source inverter. A dc source with a large series
    inductor Ld makes a steady current Id. Thyristors T1, T3 (top) and T4, T2 (bottom); isolating diodes D1, D3, D4, D2;
    commutating capacitors C1 (between the top thyristors' cathodes) and C2 (between the bottom thyristors' anodes);
    the load between X and Y."""
    t, b = 30, 290
    xl, xr = 170, 370
    yP, yX, yQ = 90, 160, 230
    g = [_vbatt(40, 145, 175, "V_dc"), ln(40, t, 40, 145), ln(40, 175, 40, b), ln(40, t, 60, t), bumps(60, t, 120, n=4), _lab(90, t - 20, "L_d (large)", size=12),
         ln(120, t, xr, t), ln(40, b, xr, b), _cur(66, t + 16, 110, t + 16, "I_d", 88, t + 30)]
    for x, top, d_up, d_lo, bot in ((xl, "T_1", "D_1", "D_4", "T_4"), (xr, "T_3", "D_3", "D_2", "T_2")):
        side = -1 if x == xl else 1
        anc = "end" if x == xl else "start"
        g += [scr(x, t, x, yP - 10, size=12), ln(x, yP - 10, x, yP), dot(x, yP), diode(x, yP, x, yX, size=12), dot(x, yX),
              diode(x, yX, x, yQ, size=12), dot(x, yQ), scr(x, yQ + 10, x, b, size=12), ln(x, yQ, x, yQ + 10),
              _lab(x + side * 20, (t + yP) / 2, top, anchor=anc, italic=True, size=12), _lab(x + side * 20, (yP + yX) / 2, d_up, anchor=anc, italic=True, size=12),
              _lab(x + side * 20, (yX + yQ) / 2, d_lo, anchor=anc, italic=True, size=12), _lab(x + side * 20, (yQ + b) / 2, bot, anchor=anc, italic=True, size=12)]
    g += [cap_h(xl, xr, yP), _lab(270, yP - 22, "C_1", size=12, italic=True), cap_h(xl, xr, yQ), _lab(270, yQ + 22, "C_2", size=12, italic=True),
          ln(xl, yX, 240, yX), box(270, yX, 60, 22), _lab(270, yX, "load", size=12), ln(300, yX, xr, yX),
          _lab(xl - 4, yX + 14, "X", size=12, anchor="end"), _lab(xr + 4, yX + 14, "Y", size=12, anchor="start")]
    save("pe5-csi-ckt", svg(460, 305, '<g transform="translate(20,0)">' + "\n".join(g) + "</g>"))


@fig("pe5-ups", PE5)
def pe5_ups():
    """Lesson figure: an on-line UPS. AC mains -> rectifier (charger) -> dc link with the battery -> inverter -> load;
    a static bypass switch joins the mains to the load directly."""
    y = 110
    g = [box(80, y, 100, 50), _lab(80, y, "AC mains", size=12), arrowto(130, y, 180, y, size=7),
         box(240, y, 120, 50), _lab(240, y - 8, "rectifier", size=12), _lab(240, y + 10, "(charger)", size=12), arrowto(300, y, 350, y, size=7),
         dot(365, y), ln(350, y, 380, y), ln(365, y, 365, 170), battery_v(365, 170, 200), ln(365, 200, 365, 215), _lab(390, 188, "battery", size=12, anchor="start"),
         arrowto(380, y, 420, y, size=7), box(480, y, 120, 50), _lab(480, y, "inverter", size=12), arrowto(540, y, 590, y, size=7),
         box(640, y, 100, 50), _lab(640, y, "load", size=12),
         ln(80, y - 25, 80, 30), ln(80, 30, 290, 30), ln(430, 30, 640, 30), arrowto(640, 30, 640, y - 25, size=7), box(360, 30, 140, 24), gnd(365, 215), _lab(360, 30, "static bypass switch", size=11),
         _lab(360, 245, "mains present: rectifier feeds the inverter and charges the battery; mains fail: the battery feeds the inverter", size=12),
         _lab(360, 263, "with no break, because the inverter was already running", size=12)]
    g = [x.replace('<rect x="290.0" y="18.0"', '<rect x="290.0" y="18.0"') for x in g]
    save("pe5-ups", svg(720, 280, *g))



# ---------------------------------------------------------------- Power Electronics Chapter 6: ac voltage controllers, cycloconverters, SVC
PE6 = "power-electronics/06-ac-controllers-svc"


def _c6_pair(x1, x2, y, names=("T_1", "T_2"), gap=18, lab=True):
    """Two thyristors in anti-parallel on a horizontal wire from x1 to x2: the upper one conducts to the right (T1),
    the lower one to the left (T2). Returns svg strings."""
    m1, m2 = x1 + 22, x2 - 22
    g = [ln(x1, y, m1, y), ln(m2, y, x2, y), ln(m1, y - gap, m1, y + gap), ln(m2, y - gap, m2, y + gap), dot(m1, y), dot(m2, y),
         scr(m1, y - gap, m2, y - gap, size=11, gate_side=-1), scr(m2, y + gap, m1, y + gap, size=11, gate_side=-1)]
    if lab and names:
        c = (x1 + x2) / 2
        g += [_lab(c, y - gap - 22, names[0], size=12, italic=True), _lab(c, y + gap + 24, names[1], size=12, italic=True)]
    return g


def _c6_vpair(x, y1, y2, names=None, gap=16):
    """Two thyristors in anti-parallel on a vertical wire from y1 (top) to y2: the left one conducts down, the right one up."""
    m1, m2 = y1 + 18, y2 - 18
    g = [ln(x, y1, x, m1), ln(x, m2, x, y2), ln(x - gap, m1, x + gap, m1), ln(x - gap, m2, x + gap, m2), dot(x, m1), dot(x, m2),
         scr(x - gap, m1, x - gap, m2, size=10, gate_side=1), scr(x + gap, m2, x + gap, m1, size=10, gate_side=1)]
    if names:
        g += [_lab(x - gap - 14, (m1 + m2) / 2, names[0], size=12, anchor="end", italic=True),
              _lab(x + gap + 14, (m1 + m2) / 2, names[1], size=12, anchor="start", italic=True)]
    return g


def _c6_triac(x1, x2, y, name="TRIAC"):
    """A TRIAC on a horizontal wire from x1 to x2: two opposite triangles between two bars, gate lead below."""
    c = (x1 + x2) / 2
    a, b = c - 11, c + 11
    g = [ln(x1, y, a, y), ln(b, y, x2, y), ln(a, y - 18, a, y + 18), ln(b, y - 18, b, y + 18),
         poly([(a, y - 16), (b, y - 8), (a, y)], close=True, w=1.5), poly([(b, y), (a, y + 8), (b, y + 16)], close=True, w=1.5),
         ln(b, y + 16, b + 12, y + 30), _lab(b + 14, y + 34, "G", size=11, anchor="start")]
    if name:
        g.append(_lab(c, y - 30, name, size=12))
    return g


def _c6_vo(x, y1, y2, s="v_o", left=True):
    """Output voltage arrow (double headed) beside a load, with its name."""
    return [arrowto(x, (y1 + y2) / 2 + 4, x, y1, size=6), _lab(x - 8 if left else x + 8, (y1 + y2) / 2 + 14, s, size=12,
                                                                   anchor="end" if left else "start", italic=True),
            _lab(x, y1 - 8, "+", size=12), _lab(x, y2 + 10, "−", size=12)]


@fig("q-gate2008-17", PE6)
def g2008_17():
    """GATE 2008 Q17: vs, anti-parallel thyristors in the top wire, load 50 ohm in series with j50 ohm, vo across the load."""
    t, b, xs, xl = 50, 210, 60, 330
    g = [vsrc(xs, 130), ln(xs, t, xs, 116), ln(xs, 144, xs, b), _lab(xs - 20, 130, "v_s", italic=True, anchor="end"),
         _lab(xs - 6, 106, "+", size=11, anchor="end"), _lab(xs - 6, 158, "−", size=11, anchor="end")]
    g += _c6_pair(xs, xl, t, names=None)
    g += [ln(xl, t, xl, 80), zig(xl, 80, xl, 122), coil(xl, 132, 180, turns=4, side=1), ln(xl, 122, xl, 132), ln(xl, 180, xl, b),
          ln(xs, b, xl, b), _lab(xl + 22, 101, "50 Ω", size=12, anchor="start"), _lab(xl + 22, 156, "j50 Ω", size=12, anchor="start")]
    g += [arrowto(290, 190, 290, 72, size=6), _lab(282, 132, "v_o", size=12, italic=True, anchor="end")]
    save("q-gate2008-17", svg(420, 230, *g))


@fig("q-gate2020-12", PE6)
def g2020_12():
    """GATE 2020 Q12: 200 V 50 Hz source (+ at top), T1/T2 anti-parallel in the top wire, load 10 at -60 degrees ohm."""
    t, b, xs, xl = 60, 220, 90, 380
    g = [vsrc(xs, 140), ln(xs, t, xs, 126), ln(xs, 154, xs, b), _lab(xs - 20, 132, "200 V", size=12, anchor="end"),
         _lab(xs - 20, 150, "50 Hz", size=12, anchor="end"), _lab(xs + 10, 116, "+", size=11, anchor="start"), _lab(xs + 10, 166, "−", size=11, anchor="start")]
    g += _c6_pair(170, 290, t, names=("T_1", "T_2"))
    g += [ln(xs, t, 170, t), ln(290, t, xl, t), ln(xl, t, xl, 115), '<rect x="%d" y="115" width="14" height="50" fill="currentColor"/>' % (xl - 7),
          ln(xl, 165, xl, b), ln(xs, b, xl, b), _lab(xl + 16, 140, "10∠−60° Ω", size=12, anchor="start")]
    save("q-gate2020-12", svg(500, 240, *g))


@fig("q-gate2004-86", "gate-papers")
def g2004_86():
    """GATE 2004 Q86: source 230 root2 sin wt, a triac fired at alpha = pi/4 in each half cycle, load R = 10 ohm."""
    t, b, xs, xl = 50, 200, 80, 330
    g = [vsrc(xs, 125), ln(xs, t, xs, 111), ln(xs, 139, xs, b), _lab(xs - 20, 125, "230√2 sin ωt", size=12, anchor="end")]
    g += [ln(xs, t, 160, t)] + _c6_triac(160, 230, t, name="α = π/4") + [ln(230, t, xl, t)]
    g += [ln(xl, t, xl, 95), zig(xl, 95, xl, 155), ln(xl, 155, xl, b), ln(xs, b, xl, b), _lab(xl + 16, 125, "R = 10 Ω", size=12, anchor="start")]
    save("q-gate2004-86", svg(500, 220, '<g transform="translate(60,0)">' + "\n".join(g) + "</g>"))


@fig("pe6-ckt", PE6)
def pe6_ckt():
    """Lesson figure: (a) supply, anti-parallel T1 / T2, load; (b) the same with one TRIAC."""
    def panel(ox, triac):
        t, b, xs, xl = 50, 210, ox + 40, ox + 280
        g = [vsrc(xs, 130), ln(xs, t, xs, 116), ln(xs, 144, xs, b), _lab(xs - 18, 130, "v_s", italic=True, anchor="end")]
        if triac:
            g += [ln(xs, t, xs + 75, t)] + _c6_triac(xs + 75, xs + 145, t, name="TRIAC") + [ln(xs + 145, t, xl, t)]
        else:
            g += [ln(xs, t, xs + 60, t)] + _c6_pair(xs + 60, xs + 160, t) + [ln(xs + 160, t, xl, t)]
        g += [ln(xl, t, xl, 105), box(xl, 130, 26, 50), ln(xl, 155, xl, b), ln(xs, b, xl, b), _lab(xl + 18, 130, "load", size=12, anchor="start"),
              arrowto(xl - 40, 112, xl - 40, 150, size=6) if False else "", arrowto(xl - 70, t, xl - 40, t, size=7), _lab(xl - 55, t + 14, "i_o", size=12, italic=True),
              arrowto(xl - 34, 165, xl - 34, 95, size=6), _lab(xl - 40, 140, "v_o", size=12, italic=True, anchor="end")]
        return [x for x in g if x]
    g = panel(0, False) + panel(360, True)
    g += [_lab(170, 245, "(a) two SCRs in anti-parallel: T_1 for +, T_2 for −", size=12), _lab(530, 245, "(b) one TRIAC does both", size=12)]
    save("pe6-ckt", svg(720, 260, '<g transform="translate(20,0)">' + "\n".join(g) + "</g>"))


@fig("pe6-3ph", PE6)
def pe6_3ph():
    """Lesson figure: three-phase, three-wire ac voltage controller: an anti-parallel pair in each line, star load, no neutral."""
    ys = (50, 130, 210)
    g = []
    for y, ph, (n1, n2) in zip(ys, "abc", (("T_1", "T_4"), ("T_3", "T_6"), ("T_5", "T_2"))):
        g += [odot(40, y), _lab(30, y, ph, size=13, italic=True, anchor="end"), ln(43, y, 120, y)]
        g += _c6_pair(120, 230, y, names=None)
        g += [_lab(163, y - 28, n1, size=11, italic=True, anchor="end"), _lab(192, y + 32, n2, size=11, italic=True, anchor="start"), ln(230, y, 300, y)]
    # star load: three resistors from each line to a star point at (420, 130)
    sx, sy = 430, 130
    g += [zig(300, 50, sx, sy - 6, n=5), zig(300, 130, sx - 8, sy, n=5), zig(300, 210, sx, sy + 6, n=5), dot(sx, sy),
          _lab(sx + 10, sy, "n (not connected)", size=12, anchor="start"), _lab(360, 40, "R", size=12, italic=True), _lab(360, 120, "R", size=12, italic=True),
          _lab(360, 225, "R", size=12, italic=True)]
    g += [_lab(250, 262, "current goes out in one line and back in another: two thyristors conduct together", size=12)]
    save("pe6-3ph", svg(620, 280, '<g transform="translate(30,0)">' + "\n".join(g) + "</g>"))


@fig("pe6-cyclo-ckt", PE6)
def pe6_cyclo_ckt():
    """Lesson figure: single-phase midpoint cycloconverter: centre-tapped secondary; P group T1, T2 towards the load,
    N group T3, T4 away from it; the load between the thyristor node X and the centre tap O."""
    g = [vsrc(40, 140), ln(40, 60, 40, 126), ln(40, 154, 40, 220), ln(40, 60, 90, 60), ln(40, 220, 90, 220),
         coil(100, 60, 220, turns=6, side=1), ln(90, 60, 100, 60), ln(90, 220, 100, 220),
         ln(122, 50, 122, 230, w=1.2), ln(127, 50, 127, 230, w=1.2),
         coil(150, 60, 220, turns=6, side=-1), _lab(20, 140, "v_s", italic=True, anchor="end"), _lab(70, 40, "50 Hz", size=12)]
    A, B, O = (150, 60), (150, 220), (150, 140)
    g += [ln(150, 60, 220, 60), ln(150, 220, 220, 220), ln(150, 140, 200, 140), dot(150, 140), _lab(162, 152, "O", size=12, anchor="start")]
    # P group (to the right, conducting towards node X at x = 420) and N group (conducting away)
    X = 420
    g += [ln(220, 30, 220, 90), ln(220, 190, 220, 250), dot(220, 60), dot(220, 220),
          scr(220, 30, 330, 30, size=11, gate_side=-1), scr(330, 90, 220, 90, size=11, gate_side=1),
          scr(220, 190, 330, 190, size=11, gate_side=-1), scr(330, 250, 220, 250, size=11, gate_side=1),
          ln(330, 30, X, 30), ln(330, 190, 360, 190), ln(360, 190, 360, 30), ln(330, 90, 380, 90), ln(330, 250, 380, 250), ln(380, 250, 380, 90),
          dot(360, 30), dot(380, 90), ln(380, 90, X, 90), ln(X, 30, X, 90), dot(X, 60), ln(X, 30, X, 90),
          _lab(236, 16, "T_1 (P)", size=12, italic=True, anchor="start"), _lab(275, 112, "T_3 (N)", size=12, italic=True),
          _lab(236, 176, "T_2 (P)", size=12, italic=True, anchor="start"), _lab(275, 272, "T_4 (N)", size=12, italic=True)]
    g += [ln(X, 60, 470, 60), ln(470, 60, 470, 115), box(470, 140, 26, 50), ln(470, 165, 470, 300), ln(470, 300, 200, 300), ln(200, 300, 200, 140),
          _lab(490, 140, "load", size=12, anchor="start"), _lab(X + 8, 48, "X", size=12, anchor="start")]
    g += [_lab(300, 325, "P group (T_1, T_2) pushes current into the load: + output; N group (T_3, T_4) pulls it back: − output", size=12)]
    save("pe6-cyclo-ckt", svg(620, 340, '<g transform="translate(30,0)">' + "\n".join(g) + "</g>"))


def _c6_branch(x, top, bot, kind):
    """One SVC branch from the bus (top) to the return (bot): 'tcr' = thyristor pair + reactor; 'tsc' = pair + small
    reactor + capacitor; 'fc' = a capacitor."""
    g = []
    if kind == "fc":
        g += [ln(x, top, x, 120), cap_v(x, 120, 140), ln(x, 140, x, bot)]
    elif kind == "tcr":
        g += _c6_vpair(x, top, top + 80) + [coil(x, top + 90, top + 150, turns=4, side=1), ln(x, top + 80, x, top + 90), ln(x, top + 150, x, bot)]
    else:
        g += _c6_vpair(x, top, top + 80) + [coil(x, top + 85, top + 115, turns=2, side=1), ln(x, top + 80, x, top + 85),
                                         ln(x, top + 115, x, top + 130), cap_v(x, top + 130, top + 146), ln(x, top + 146, x, bot)]
    return g


@fig("pe6-tsc", PE6)
def pe6_tsc():
    """Lesson figure: one TSC branch (thyristor pair, small series reactor, capacitor) across the bus."""
    top, bot = 40, 230
    g = [ln(40, top, 300, top), ln(40, bot, 300, bot), _lab(30, top, "bus", size=12, anchor="end"), _lab(30, bot, "return", size=12, anchor="end"), dot(170, top), dot(170, bot)]
    g += _c6_branch(170, top, bot, "tsc")
    g += [_lab(206, 80, "thyristor pair", size=12, anchor="start"), _lab(196, 140, "small reactor", size=12, anchor="start"), _lab(196, 178, "C", size=12, anchor="start", italic=True)]
    g += [_lab(170, 258, "on only at a voltage peak when v_bus = v_C; off at a current zero", size=12)]
    save("pe6-tsc", svg(420, 270, '<g transform="translate(50,0)">' + "\n".join(g) + "</g>"))


@fig("pe6-svc-types", PE6)
def pe6_svc_types():
    """Lesson figure: (a) FC-TCR; (b) TSC-TCR (two TSC branches and one TCR)."""
    top, bot = 40, 230
    g = [ln(20, top, 260, top), ln(20, bot, 260, bot)]
    g += _c6_branch(80, top, bot, "fc") + _c6_branch(190, top, bot, "tcr") + [dot(80, top), dot(80, bot), dot(190, top), dot(190, bot)]
    g += [_lab(100, 130, "C", size=12, italic=True, anchor="start"), _lab(212, 195, "L", size=12, italic=True, anchor="start"),
          _lab(140, 260, "(a) FC-TCR: fixed C, TCR", size=12)]
    ox = 330
    g += [ln(ox, top, ox + 360, top), ln(ox, bot, ox + 360, bot)]
    for x in (ox + 60, ox + 170):
        g += _c6_branch(x, top, bot, "tsc") + [dot(x, top), dot(x, bot)]
    g += _c6_branch(ox + 290, top, bot, "tcr") + [dot(ox + 290, top), dot(ox + 290, bot)]
    g += [_lab(ox + 115, 205, "TSC", size=12), _lab(ox + 225, 205, "TSC", size=12), _lab(ox + 330, 205, "TCR", size=12),
          _lab(ox + 180, 260, "(b) TSC-TCR: switched C steps, one TCR trims", size=12)]
    save("pe6-svc-types", svg(720, 275, *g))


# ---------------------------------------------------------------- Power Electronics Chapter 7: electric drives
PE7 = "power-electronics/07-drives"


def _c7_arm(x, y1, y2, plus_top=True, lab=True, emf="E"):
    """Motor armature on a vertical wire from y1 (top) to y2: La (coil), Ra (zig-zag), back emf E (a dc source circle)."""
    h = y2 - y1
    a, b, c, d = y1 + 0.08 * h, y1 + 0.32 * h, y1 + 0.38 * h, y1 + 0.6 * h
    ey = y1 + 0.8 * h
    g = [ln(x, y1, x, a), coil(x, a, b, turns=4, side=1), ln(x, b, x, c), zig(x, c, x, d), ln(x, d, x, ey - 14),
         dcsrc(x, ey, 14, plus_top=plus_top), ln(x, ey + 14, x, y2)]
    if lab:
        g += [_lab(x + 18, (a + b) / 2, "L_a", size=12, anchor="start", italic=True),
              _lab(x + 18, (c + d) / 2, "R_a", size=12, anchor="start", italic=True),
              _lab(x + 20, ey, emf, size=12, anchor="start", italic=True)]
    return g


def _c7_hop(x, y, r=6):
    """A horizontal wire hopping over a vertical wire at x."""
    return path(f"M {x - r} {y} A {r} {r} 0 0 1 {x + r} {y}", w=1.5)


def _c7_bridge(xs, x1, x2, top, bot, src_lab="v_s", names=("T_1", "T_4", "T_3", "T_2"), src=True):
    """Single-phase thyristor bridge: legs at x1 and x2 between the top (+) and bottom (-) rails; the ac source at xs
    feeds the left mid node (yL) and, hopping over the left leg, the right mid node (yR)."""
    yL, yR = top + 0.38 * (bot - top), top + 0.62 * (bot - top)
    g = [ln(x1, top, x2, top), ln(x1, bot, x2, bot),
         scr(x1, yL, x1, top, size=11, gate_side=-1), scr(x1, bot, x1, yL, size=11, gate_side=-1),
         scr(x2, yR, x2, top, size=11, gate_side=1), scr(x2, bot, x2, yR, size=11, gate_side=1), dot(x1, yL), dot(x2, yR)]
    if names:
        g += [_lab(x1 - 18, (top + yL) / 2, names[0], size=11, anchor="end", italic=True),
              _lab(x1 - 18, (yL + bot) / 2, names[1], size=11, anchor="end", italic=True),
              _lab(x2 + 18, (top + yR) / 2, names[2], size=11, anchor="start", italic=True),
              _lab(x2 + 18, (yR + bot) / 2, names[3], size=11, anchor="start", italic=True)]
    if src:
        ym = (yL + yR) / 2
        g += [vsrc(xs, ym), ln(xs, ym - 14, xs, yL), ln(xs, yL, x1, yL), ln(xs, ym + 14, xs, yR), ln(xs, yR, x1 - 6, yR),
              _c7_hop(x1, yR), ln(x1 + 6, yR, x2, yR), _lab(xs - 20, ym, src_lab, size=12, anchor="end", italic=True)]
    return g


def _c7_block(cx, cy, w, h, lines, size=12):
    """A labelled box (one or two lines of text)."""
    g = [box(cx, cy, w, h)]
    n = len(lines)
    for i, s in enumerate(lines):
        g.append(_lab(cx, cy + (i - (n - 1) / 2) * (size + 3), s, size=size))
    return g


def _c7_igbt_h(x1, x2, y, below=True):
    """A transistor switch on a horizontal wire from x1 to x2 (drawn like the GATE figures: two slanted leads to a bar, gate below)."""
    c = (x1 + x2) / 2
    yb = y + 18 if below else y - 18
    g = [ln(x1, y, c - 22, y), ln(x2, y, c + 22, y), ln(c - 22, y, c - 10, yb - (4 if below else -4)),
         arrowto(c + 10, yb - (4 if below else -4), c + 22, y, size=6), ln(c - 16, yb, c + 16, yb, w=2),
         ln(c - 12, yb + (5 if below else -5), c + 12, yb + (5 if below else -5)), ln(c, yb + (5 if below else -5), c, yb + (14 if below else -14))]
    return g


@fig("pe7-drive-block", PE7)
def pe7_drive_block():
    """Lesson figure: supply -> power converter -> motor -> load, with sensors and a controller."""
    g = []
    g += _c7_block(70, 70, 100, 44, ["Supply", "(ac or dc)"])
    g += _c7_block(230, 70, 120, 44, ["Power", "converter"])
    g += [circ(380, 70, 26), _lab(380, 70, "M", size=14)]
    g += _c7_block(530, 70, 100, 44, ["Load", "(fan, hoist...)"])
    g += [arrowto(120, 70, 168, 70, size=7), arrowto(290, 70, 352, 70, size=7), ln(406, 70, 440, 70, w=3),
          ln(440, 70, 478, 70, w=3), _lab(442, 56, "shaft", size=11)]
    g += _c7_block(230, 175, 120, 44, ["Controller"])
    g += [arrowto(230, 153, 230, 94, size=7), _lab(238, 124, "firing / switching", size=11, anchor="start"),
          ln(380, 96, 380, 175), arrowto(380, 175, 292, 175, size=7), _lab(388, 140, "speed, current", size=11, anchor="start"),
          _lab(388, 154, "(sensors)", size=11, anchor="start"),
          arrowto(80, 175, 168, 175, size=7), _lab(76, 175, "wanted speed", size=12, anchor="end")]
    save("pe7-drive-block", svg(620, 210, '<g transform="translate(15,0)">' + "\n".join(g) + "</g>"))


@fig("pe7-sep-motor", PE7)
def pe7_sep_motor():
    """Lesson figure: converter output Va across the armature (La, Ra, E); field winding with its own supply Vf."""
    t, b = 40, 220
    g = _c7_block(70, 130, 90, 60, ["converter", "sets V_a"])
    g += [ln(115, 110, 200, 110), ln(200, 110, 200, t), ln(200, t, 300, t), ln(115, 150, 200, 150), ln(200, 150, 200, b), ln(200, b, 300, b)]
    g += _c7_arm(300, t, b)
    g += [arrowto(220, t, 262, t, size=7), _lab(242, t - 14, "I_a", size=12, italic=True),
          arrowto(160, 190, 160, 70, size=6), _lab(152, 130, "V_a", size=12, anchor="end", italic=True)]
    g += [_lab(300, b + 22, "armature", size=12)]
    # field
    fx = 470
    g += [dcsrc(fx - 60, 130, 14), ln(fx - 60, 116, fx - 60, 70), ln(fx - 60, 70, fx, 70), coil(fx, 85, 175, turns=6, side=1),
          ln(fx, 70, fx, 85), ln(fx, 175, fx, 190), ln(fx, 190, fx - 60, 190), ln(fx - 60, 190, fx - 60, 144),
          _lab(fx - 80, 130, "V_f", size=12, anchor="end", italic=True), _lab(fx + 18, 130, "field (flux φ)", size=12, anchor="start"),
          _lab(fx - 30, b + 22, "field winding", size=12)]
    save("pe7-sep-motor", svg(620, 260, '<g transform="translate(10,0)">' + "\n".join(g) + "</g>"))


@fig("pe7-1ph-drive", PE7)
def pe7_1ph_drive():
    """Lesson figure: single-phase full converter (T1..T4) feeding the armature."""
    top, bot = 40, 230
    g = _c7_bridge(50, 140, 240, top, bot)
    g += [ln(240, top, 360, top), ln(240, bot, 360, bot)]
    g += _c7_arm(360, top, bot)
    g += [arrowto(275, top, 320, top, size=7), _lab(298, top - 14, "i_a", size=12, italic=True),
          arrowto(310, 205, 310, 70, size=6), _lab(302, 140, "v_a", size=12, anchor="end", italic=True)]
    g += [_lab(250, 262, "T_1, T_2 fired at α; T_3, T_4 at π + α", size=12)]
    save("pe7-1ph-drive", svg(480, 280, *g))


@fig("pe7-regen", PE7)
def pe7_regen():
    """Lesson figure: regenerative braking: armature reversed (E + at the bottom), alpha > 90, Va negative, power to the ac side."""
    top, bot = 40, 230
    g = _c7_bridge(50, 140, 240, top, bot, names=None)
    g += [ln(240, top, 360, top), ln(240, bot, 360, bot)]
    g += _c7_arm(360, top, bot, plus_top=False)
    g += [arrowto(275, top, 320, top, size=7), _lab(298, top - 14, "I_a", size=12, italic=True),
          _lab(300, top + 16, "+", size=12), _lab(300, bot - 12, "−", size=12),
          _lab(300, 135, "V_a < 0", size=12),
          arrowto(120, 255, 40, 255, size=7), _lab(130, 255, "power flows back to the ac supply", size=12, anchor="start")]
    g += [_lab(210, 282, "armature reversed: E now drives I_a through the bridge; α > 90°", size=12)]
    save("pe7-regen", svg(500, 300, *g))


@fig("pe7-dual", PE7)
def pe7_dual():
    """Lesson figure: dual converter: converter 1 (+ to the armature top) and converter 2 (connected the other way round)."""
    xP, xN, xm = 250, 300, 400
    g = []
    g += _c7_block(130, 90, 140, 56, ["Converter 1", "carries +I_a"])
    g += _c7_block(130, 210, 140, 56, ["Converter 2", "carries −I_a"])
    g += [_lab(207, 68, "+", size=12), _lab(207, 114, "−", size=12), _lab(207, 188, "+", size=12), _lab(207, 234, "−", size=12)]
    # converter 1: + to P, - to N (hop over P);  converter 2: + to N (hop over P), - to P
    g += [ln(200, 75, xP, 75), dot(xP, 75), ln(200, 105, xP - 6, 105), _c7_hop(xP, 105), ln(xP + 6, 105, xN, 105), dot(xN, 105),
          ln(200, 195, xP - 6, 195), _c7_hop(xP, 195), ln(xP + 6, 195, xN, 195), dot(xN, 195), ln(200, 225, xP, 225), dot(xP, 225),
          ln(xP, 50, xP, 225), ln(xN, 105, xN, 250), ln(xP, 50, xm, 50), ln(xN, 250, xm, 250), dot(xP, 50) if False else ""]
    g += _c7_arm(xm, 50, 250)
    g += [ln(60, 90, 30, 90), ln(30, 90, 30, 210), ln(30, 210, 60, 210), ln(30, 150, 10, 150), _lab(14, 138, "ac", size=12)]
    g += [_lab(230, 285, "converter 2 is connected the other way round, so it carries the reverse current", size=12)]
    save("pe7-dual", svg(480, 300, *[x for x in g if x]))


@fig("pe7-loops", PE7)
def pe7_loops():
    """Lesson figure: speed loop outside, current loop inside, limiter on the current reference."""
    y = 70
    def summ(x):
        return [circ(x, y, 12), _lab(x - 6, y - 6, "+", size=10), _lab(x + 2, y + 18, "−", size=11)]
    g = [_lab(10, y - 16, "ω*", size=12, anchor="start", italic=True), arrowto(10, y, 48, y, size=6)] + summ(60)
    g += [arrowto(72, y, 98, y, size=6)] + _c7_block(145, y, 90, 40, ["speed", "controller"])
    g += [arrowto(190, y, 212, y, size=6)] + _c7_block(240, y, 52, 34, ["limit"], size=11)
    g += [arrowto(266, y, 298, y, size=6), _lab(282, y - 14, "I*", size=12, italic=True)] + summ(310)
    g += [arrowto(322, y, 348, y, size=6)] + _c7_block(395, y, 90, 40, ["current", "controller"])
    g += [arrowto(440, y, 462, y, size=6), _lab(451, y - 14, "α", size=12, italic=True)] + _c7_block(505, y, 80, 40, ["converter"])
    g += [arrowto(545, y, 572, y, size=6), circ(595, y, 22), _lab(595, y, "M", size=13)]
    # current feedback
    g += [ln(560, y, 560, 130), ln(560, 130, 310, 130), arrowto(310, 130, 310, 82, size=6), _lab(430, 144, "measured current I_a", size=12)]
    g += [ln(617, y, 640, y), ln(640, y, 640, 180), ln(640, 180, 60, 180), arrowto(60, 180, 60, 82, size=6), _lab(350, 194, "measured speed ω", size=12)]
    save("pe7-loops", svg(660, 210, *g))


@fig("pe7-chop-ckt", PE7)
def pe7_chop_ckt():
    """Lesson figure: step-down chopper drive: Vs, switch S, free-wheeling diode D, armature."""
    t, b = 40, 220
    xs, xd, xm = 50, 230, 340
    g = [battery_v(xs, t, b, plus_top=True), _lab(xs - 18, (t + b) / 2, "V_s", size=12, anchor="end", italic=True),
         ln(xs, t, 110, t), switch(110, t, 160, t), ln(163, t, xm, t), _lab(135, t - 22, "S", size=12, italic=True),
         dot(xd, t), dot(xd, b), diode(xd, b, xd, t), _lab(xd - 16, (t + b) / 2, "D", size=12, anchor="end", italic=True),
         ln(xs, b, xm, b)]
    g += _c7_arm(xm, t, b)
    g += [arrowto(260, t, 305, t, size=7), _lab(282, t - 14, "i_a", size=12, italic=True),
          arrowto(290, 195, 290, 70, size=6), _lab(282, 132, "v_a", size=12, anchor="end", italic=True)]
    save("pe7-chop-ckt", svg(440, 240, *g))


@fig("pe7-chop-regen", PE7)
def pe7_chop_regen():
    """Lesson figure: regenerative braking with a step-up chopper: S across the motor, D from the motor to the supply."""
    t, b = 40, 220
    xs, xsw, xm = 50, 230, 340
    g = [battery_v(xs, t, b, plus_top=True), _lab(xs - 18, (t + b) / 2, "V_s", size=12, anchor="end", italic=True),
         ln(xs, t, 100, t), diode(170, t, 100, t), ln(170, t, xm, t), _lab(135, t - 20, "D", size=12, italic=True),
         dot(xsw, t), dot(xsw, b), ln(xsw, t, xsw, 105), switch(xsw, 105, xsw, 155), ln(xsw, 158, xsw, b),
         _lab(xsw - 22, 130, "S", size=12, anchor="end", italic=True), ln(xs, b, xm, b)]
    g += _c7_arm(xm, t, b)
    g += [arrowto(305, t, 260, t, size=7), _lab(282, t - 14, "i_a", size=12, italic=True),
          arrowto(160, t + 16, 110, t + 16, size=6), _lab(135, t + 30, "to supply", size=11)]
    g += [_lab(220, 250, "S on: E drives a rising current through L_a and S", size=12),
          _lab(220, 268, "S off: L_a pushes the current through D into V_s", size=12)]
    save("pe7-chop-regen", svg(460, 285, *g))


@fig("pe7-vfd", PE7)
def pe7_vfd():
    """Lesson figure: VFD: 3-phase mains -> diode rectifier -> dc link C (+ braking chopper and R) -> PWM inverter -> IM."""
    g = []
    for i, y in enumerate((50, 70, 90)):
        g += [odot(20, y), ln(23, y, 60, y)]
    g += [_lab(14, 30, "mains", size=12, anchor="start")]
    g += _c7_block(110, 70, 100, 70, ["diode", "rectifier"])
    top, bot = 45, 175
    g += [ln(160, 50, 200, 50), ln(160, 90, 180, 90), ln(180, 90, 180, 165), ln(180, 165, 200, 165)]
    g += [ln(200, 50, 400, 50), ln(200, 165, 400, 165)]
    # dc link capacitor
    g += [dot(240, 50), dot(240, 165), ln(240, 50, 240, 100), cap_v(240, 100, 114), ln(240, 114, 240, 165), _lab(256, 107, "C", size=12, italic=True, anchor="start")]
    # braking chopper: resistor + switch in series across the link
    g += [dot(320, 50), dot(320, 165), ln(320, 50, 320, 62), zig(320, 62, 320, 100), ln(320, 100, 320, 112), switch(320, 112, 320, 150), ln(320, 153, 320, 165),
          _lab(336, 81, "R", size=12, italic=True, anchor="start"), _lab(336, 131, "braking", size=11, anchor="start"), _lab(336, 144, "chopper", size=11, anchor="start")]
    g += [ln(400, 50, 420, 50), ln(400, 165, 420, 165), ln(420, 50, 420, 75), ln(420, 165, 420, 140)]
    g += _c7_block(470, 108, 100, 70, ["PWM", "inverter"])
    for y in (88, 108, 128):
        g += [ln(520, y, 560, y)]
    g += [circ(585, 108, 24), _lab(585, 108, "IM", size=13)]
    g += [_lab(240, 200, "dc link", size=12), _lab(470, 160, "variable f and V", size=11)]
    save("pe7-vfd", svg(630, 215, *g))


@fig("pe7-rotor-chop", PE7)
def pe7_rotor_chop():
    """Lesson figure: slip rings -> diode bridge -> Ld -> R shunted by a chopper switch."""
    g = [circ(70, 110, 30), _lab(70, 110, "IM", size=13), ln(70, 80, 70, 40), _lab(78, 36, "stator from mains", size=11, anchor="start")]
    for y in (95, 110, 125):
        g += [ln(100, y, 150, y)]
    g += [_lab(125, 145, "slip rings", size=11)]
    g += _c7_block(200, 110, 90, 60, ["diode", "bridge"])
    g += [ln(245, 90, 290, 90), bumps(290, 90, 350, n=4), ln(350, 90, 400, 90), _lab(320, 72, "L_d", size=12, italic=True),
          ln(245, 130, 400, 130), dot(400, 90), dot(400, 130), zig(400, 90, 400, 130), _lab(386, 110, "R", size=12, italic=True, anchor="end"),
          ln(400, 90, 450, 90), ln(400, 130, 450, 130), ln(450, 90, 450, 95), switch(450, 95, 450, 125), ln(450, 128, 450, 130),
          _lab(464, 110, "chopper switch", size=11, anchor="start")]
    g += [_lab(280, 175, "R_eff = (1 − D) R: raise D, less resistance, higher speed", size=12)]
    save("pe7-rotor-chop", svg(580, 190, *g))


@fig("pe7-kramer", PE7)
def pe7_kramer():
    """Lesson figure: static Kramer drive."""
    g = [ln(20, 30, 600, 30), _lab(20, 18, "3-phase mains", size=12, anchor="start")]
    g += [ln(70, 30, 70, 70), circ(70, 100, 30), _lab(70, 100, "IM", size=13), _lab(108, 70, "stator", size=11, anchor="start")]
    for y in (88, 100, 112):
        g += [ln(100, y, 140, y)]
    g += [_lab(118, 132, "rotor", size=11)]
    g += _c7_block(190, 100, 90, 56, ["diode", "bridge"])
    g += [ln(235, 82, 270, 82), bumps(270, 82, 320, n=4), ln(320, 82, 350, 82), _lab(295, 66, "L_d", size=12, italic=True), ln(235, 118, 350, 118)]
    g += _c7_block(410, 100, 120, 56, ["thyristor", "inverter (α > 90°)"], size=11)
    # transformer back to the mains: primary (from the inverter) and secondary (to the mains bus)
    g += [ln(470, 100, 530, 100), coil(530, 100, 140, turns=3, side=1), ln(530, 140, 530, 150), ln(530, 150, 470, 150), ln(470, 150, 470, 118),
          coil(552, 140, 100, turns=3, side=-1), ln(552, 100, 552, 30), dot(552, 30), ln(552, 140, 552, 150), ln(552, 150, 575, 150),
          _lab(578, 150, "return", size=10, anchor="start"), _lab(562, 120, "transformer", size=11, anchor="start")]
    g += [_lab(300, 175, "slip power: rotor → dc link → inverter → back to the mains", size=12)]
    save("pe7-kramer", svg(660, 195, *g))


@fig("pe7-im-circuit", PE7)
def pe7_im_circuit():
    """Lesson figure: per-phase equivalent circuit of an induction motor (magnetising branch left out) fed at frequency f;
    both leakage reactances are scaled by k = f / f_rated."""
    t, b = 50, 170
    g = [vsrc(40, 110), ln(40, 96, 40, t), ln(40, 124, 40, b), _lab(18, 110, "V", size=13, italic=True, anchor="end"),
         ln(40, t, 80, t), zig(80, t, 150, t), _lab(115, t - 20, "R_1", size=12, italic=True),
         ln(150, t, 170, t), bumps(170, t, 240, n=4), _lab(205, t - 24, "j k X_1", size=12, italic=True),
         ln(240, t, 290, t), dot(290, t), ln(290, t, 320, t), bumps(320, t, 390, n=4), _lab(355, t - 24, "j k X_2′", size=12, italic=True),
         ln(390, t, 440, t), zig(440, t, 440, b), _lab(456, 110, "R_2′ / s", size=12, italic=True, anchor="start"),
         ln(40, b, 440, b), dot(290, b), ln(290, t + 8, 290, b - 8, dash=True),
         _lab(298, 100, "E", size=12, italic=True, anchor="start"), _lab(298, 118, "(air gap)", size=11, anchor="start"),
         arrowto(60, t - 14, 76, t - 14, size=5), _lab(58, t - 14, "I", size=12, italic=True, anchor="end")]
    g += [_lab(10, 198, "k = f / f_{rated}: both reactances grow with the frequency; the resistances do not", size=12, anchor="start"),
          _lab(10, 216, "magnetising branch left out (its current is small)", size=11, anchor="start")]
    save("pe7-im-circuit", svg(540, 230, '<g transform="translate(20,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2008-61", PE7)
def g2008_61():
    """GATE 2008 Q61: 230 V 50 Hz single-phase full bridge; output Io through L, 2 ohm and a 150 V battery (+ at the bottom)."""
    top, bot = 40, 230
    g = _c7_bridge(50, 140, 240, top, bot, src_lab="", names=None)
    g += [_lab(20, 125, "230 V,", size=12, anchor="end"), _lab(20, 143, "50 Hz", size=12, anchor="end")]
    g += [ln(240, top, 280, top), bumps(280, top, 340, n=4), ln(340, top, 370, top), arrowto(250, top - 12, 272, top - 12, size=6),
          _lab(262, top - 26, "I_o", size=12, italic=True), ln(370, top, 370, 90), zig(370, 90, 370, 140), ln(370, 140, 370, 170),
          battery_v(370, 170, 200, plus_top=False), ln(370, 200, 370, bot), ln(240, bot, 370, bot),
          _lab(388, 115, "2 Ω", size=12, anchor="start"), _lab(388, 185, "150 V", size=12, anchor="start")]
    save("q-gate2008-61", svg(460, 250, '<g transform="translate(40,0)">' + "\n".join(g) + "</g>"))


@fig("q-gate2013-32", PE7)
def g2013_32():
    """GATE 2013 Q32: 200 V source, transistor chopper in the top line, diode across the motor (cathode up), motor La Ra."""
    t, b = 40, 200
    xs, xd, xm = 60, 260, 360
    g = [dcsrc(xs, 120, 16), ln(xs, 104, xs, t), ln(xs, 136, xs, b), _lab(xs + 24, 124, "200 V", size=12, anchor="start")]
    g += [ln(xs, t, 120, t)] + _c7_igbt_h(120, 210, t) + [ln(210, t, xm, t)]
    g += [dot(xd, t), dot(xd, b), diode(xd, b, xd, t), ln(xs, b, xm, b), ln(xm, t, xm, 96), circ(xm, 120, 24), ln(xm, 144, xm, b),
          _lab(xm + 34, 120, "L_a, R_a", size=12, anchor="start", italic=True)]
    save("q-gate2013-32", svg(470, 220, *g))


@fig("q-gate2022-63", PE7)
def g2022_63():
    """GATE 2022 Q63: speed 1000 rpm until 4 s, linear rise to 1500 rpm at 8 s, then constant."""
    ox, oy = 80, 190
    X = lambda t: ox + t * 32
    Y = lambda n: oy - (n - 800) * 0.2
    g = [arrowto(ox - 15, oy, 420, oy, size=7), arrowto(ox, oy + 12, ox, 20, size=7), _lab(426, oy, "Time (s)", size=12, anchor="start"),
         _lab(ox - 8, 70, "Speed (rpm)", size=12, anchor="end"),
         poly([(ox + 4, Y(1000)), (X(4), Y(1000)), (X(8), Y(1500)), (X(11), Y(1500))], w=2.2),
         ln(X(4), Y(1000), X(4), oy, dash=True), ln(X(8), Y(1500), X(8), oy, dash=True), ln(ox, Y(1500), X(8), Y(1500), dash=True),
         _lab(X(4), oy + 16, "4", size=12), _lab(X(8), oy + 16, "8", size=12), _lab(ox - 8, Y(1000), "1000", size=12, anchor="end"),
         _lab(ox - 8, Y(1500), "1500", size=12, anchor="end")]
    save("q-gate2022-63", svg(500, 220, *g))


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
    print("wrote", len(keys))
