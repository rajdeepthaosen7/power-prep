"""Figures of GATE EE 2003 (SVG). Run: python3 build_2003.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (gatehelp copy of the paper; Q60 checked against the
GATE solved-paper copy, which gives the load impedances j1.0, j2.0 and j3.0)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import drawing_svg, svg  # noqa: E402
from handkit import ln, poly, path, dot, odot, coil, label, zig, bumps, gnd, arrowto  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d if isinstance(d, str) else drawing_svg(d).replace("fill:white", "fill:none"))


def D():
    return schemdraw.Drawing(show=False, unit=2.6)


def circ(x, y, r, sym=""):
    out = f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    if sym == "+":
        out += ln(x - r * 0.6, y, x + r * 0.6, y) + ln(x, y - r * 0.6, x, y + r * 0.6)
    elif sym == "-":
        out += ln(x - r * 0.6, y, x + r * 0.6, y)
    elif sym == "~":
        out += path(f"M {x - r * 0.55} {y} q {r * 0.28} {-r * 0.55} {r * 0.55} 0 t {r * 0.55} 0", w=1.4)
    return out


def q4():
    """Axes (X right, Y down, Z out of the page at an angle) and the two conductors +I and -I with P midway."""
    g = [circ(60, 100, 9, "+"), arrowto(69, 100, 150, 100), label(160, 100, "X", italic=False),
         arrowto(60, 109, 60, 185), label(60, 198, "Y", italic=False),
         arrowto(66, 94, 125, 45), label(134, 37, "Z", italic=False)]
    x1, x2, xp, yc = 230, 410, 320, 90
    g += [circ(x1, yc, 9, "+"), label(x1, yc - 24, "+I", italic=True),
          circ(x2, yc, 9, "-"), label(x2, yc - 24, "−I", italic=True), label(xp, yc - 4, "P", italic=False),
          dot(xp, yc + 22, 2.5)]
    yd = yc + 22
    g += [ln(x1, yd - 6, x1, yd + 6), ln(x2, yd - 6, x2, yd + 6), ln(xp, yd - 5, xp, yd + 5),
          ln(x1, yd, x1 + 32, yd), label(x1 + 45, yd, "d", italic=True), ln(x1 + 58, yd, xp + 32, yd),
          label(xp + 45, yd, "d", italic=True), ln(xp + 58, yd, x2, yd)]
    save("q-gate2003-4", svg(440, 210, *g))


def q44():
    """Three-winding transformer on one core: winding 1 (N1) on the left limb fed by V1, winding 2 (N2) on the
    right limb feeding R = 10 ohm, winding 3 (N3) on the bottom yoke across a capacitor Xc = 2.5 ohm."""
    g = []
    ox, oy, ow, oh = 140, 30, 120, 130     # outer core
    t = 22                                  # core thickness
    g += [f'<rect x="{ox}" y="{oy}" width="{ow}" height="{oh}" fill="none" stroke="currentColor" stroke-width="1.6"/>',
          f'<rect x="{ox + t}" y="{oy + t}" width="{ow - 2 * t}" height="{oh - 2 * t}" fill="none" stroke="currentColor" stroke-width="1.6"/>']
    # winding 1 on the left limb
    yl0, yl1 = 62, 118
    g += [coil(ox + t / 2 + 6, yl0, yl1, turns=5, side=-1), label(ox + t + 12, 80, "N_1", size=12, anchor="start"),
          label(ox - 10, 90, "1", size=12)]
    g += [ln(ox + t / 2 + 6, yl0, 60, yl0), ln(ox + t / 2 + 6, yl1, 60, yl1), ln(60, yl0, 60, 74), ln(60, 106, 60, yl1),
          circ(60, 90, 16, "~"), label(28, 90, "V_1", italic=True), arrowto(80, yl0, 110, yl0),
          label(92, yl0 - 12, "I_1", size=12, italic=True)]
    # winding 2 on the right limb
    xr = ox + ow - t / 2 - 6
    g += [coil(xr, yl0, yl1, turns=5, side=1), label(ox + ow - t - 12, 80, "N_2", size=12, anchor="end"),
          label(ox + ow + 10, 90, "2", size=12)]
    g += [ln(xr, yl0, 330, yl0), ln(xr, yl1, 330, yl1), zig(330, yl0, 330, yl1), arrowto(280, yl0, 310, yl0),
          label(292, yl0 - 12, "I_2", size=12, italic=True), label(340, 90, "R = 10 Ω", anchor="start")]
    # winding 3 on the bottom yoke (vertical turns), to the capacitor below
    yb = oy + oh - t / 2
    turns = "".join(f"M {x} {yb - 13} L {x - 6} {yb + 13} " for x in (190, 200, 210))
    g += [path(turns, w=1.6), ln(184, yb + 13, 184, 205), ln(216, yb - 13, 222, yb + 13), ln(222, yb + 13, 222, 205),
          label(200, oy + oh - t - 10, "N_3", size=12), label(234, yb + 22, "3", size=12),
          ln(184, 205, 196, 205), ln(208, 205, 222, 205), ln(196, 195, 196, 215), ln(204, 195, 204, 215),
          label(200, 230, "X_C = 2.5 Ω")]
    save("q-gate2003-44", svg(430, 245, *g))


def q53():
    """DC feeder P-R-S-Q (0.1, 0.15, 0.2 ohm), fed at P by V_P and at Q by V_Q; loads 10, 20, 30, 15 A."""
    xs = [60, 170, 280, 390]
    y = 80
    g = [ln(xs[0], y, xs[-1], y, w=1.8)]
    for x, n, a in zip(xs, "PRSQ", ["10 A", "20 A", "30 A", "15 A"]):
        g += [dot(x, y), arrowto(x, y, x, y + 48), label(x, y + 62, a, size=12)]
    g += [label(xs[0] - 12, y + 12, "P"), label(xs[3] + 12, y + 12, "Q"), label(xs[1], y - 14, "R"), label(xs[2], y - 14, "S")]
    g += [label(115, y - 14, "0.1 Ω", size=12), label(225, y - 14, "0.15 Ω", size=12), label(335, y - 14, "0.2 Ω", size=12)]
    g += [ln(20, 30, xs[0], y), label(20, 18, "V_P", italic=True), ln(430, 30, xs[3], y), label(430, 18, "V_Q", italic=True)]
    save("q-gate2003-53", svg(450, 160, *g))


def q60():
    """Unbalanced sources Ea, Eb, Ec (star, grounded), lines j1.0 ohm each, loads j1.0, j2.0, j3.0 ohm (star, grounded)."""
    g = []
    ys = [40, 100, 160]
    xl, xr = 40, 420
    for y, e, z in zip(ys, ["E_a", "E_b", "E_c"], ["j1.0 Ω", "j2.0 Ω", "j3.0 Ω"]):
        g += [ln(xl, y, 90, y), circ(104, y, 14), label(90, y - 24, e, italic=True), ln(118, y, 150, y), dot(150, y),
              ln(150, y, 175, y), bumps(175, y, 225, n=4), label(200, y - 16, "j1.0 Ω", size=12), ln(225, y, 260, y),
              dot(260, y), ln(260, y, 300, y), bumps(300, y, 350, n=4), label(325, y - 16, z, size=12), ln(350, y, xr, y)]
    g += [ln(xl, ys[0], xl, ys[2]), ln(xr, ys[0], xr, ys[2]), dot(xl, ys[1]), dot(xr, ys[1]),
          ln(xl, ys[1], 18, ys[1]), gnd(18, ys[1]), ln(xr, ys[1], 442, ys[1]), gnd(442, ys[1])]
    g += [label(200, 190, "line", size=12), label(325, 190, "load", size=12)]
    save("q-gate2003-60", svg(470, 205, *g))


def q61():
    """n-channel enhancement MOSFET: drain fed from 10 V through R_D (current I_D), gate tied to drain, source grounded."""
    d = D()
    d += (m := elm.NFet().right().reverse())
    d += elm.Ground().at(m.source)
    d += (r := elm.Resistor().up().at(m.drain).label("$R_D$", loc="bottom"))
    d += elm.Vdd().label("10 V")
    d += elm.Line().left().at(m.gate).length(0.6)
    d += elm.Line().up().toy(m.drain[1] + 0.5)
    d += elm.Line().right().tox(m.drain)
    d += elm.Dot().at((m.drain[0], m.drain[1] + 0.5))
    d += elm.Arrow().down().at((r.start[0] - 0.6, r.end[1] - 0.2)).length(1.0).label("$I_D$", loc="top")
    save("q-gate2003-61", d)


def q62():
    """Inverting op-amp: 1 k input resistor; feedback T network 10 k - node - 10 k with 1 k from the node to ground."""
    d = D()
    d += (op := elm.Opamp(leads=True))
    d += elm.Line().left().at(op.in2).length(0.4)
    d += elm.Ground()
    d += elm.Resistor().left().at(op.in1).label("1 kΩ", loc="bottom")
    d += elm.Dot(open=True).label("$v_{in}$", loc="left")
    d += elm.Line().up().at(op.in1).length(2.4)
    d += elm.Resistor().right().length(2.6).label("10 kΩ")
    d += (j := elm.Dot())
    d += elm.Resistor().right().tox(op.out[0] + 0.8).label("10 kΩ")
    d += elm.Line().down().toy(op.out)
    d += elm.Resistor().down().at(j.center).length(1.6).label("1 kΩ", loc="bottom")
    d += elm.Ground()
    d += elm.Dot().at((op.out[0] + 0.8, op.out[1]))
    d += elm.Line().right().at(op.out).length(1.6)
    d += elm.Dot(open=True).label("$v_{out}$", loc="right")
    save("q-gate2003-62", d)


def q64():
    """555 astable: R_A from the supply to the discharge node, R_B to the capacitor node (joined to Th and Tr),
    C to ground; output V_out."""
    g = []
    bx, by, bw, bh = 200, 100, 100, 130
    g += [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="currentColor" stroke-width="1.6"/>',
          label(250, 150, "555"), label(250, 168, "Timer"), label(250, 186, "IC")]
    xr = 120
    g += [odot(260, 22), ln(260, 26, 260, 50), dot(260, 50), ln(xr, 50, 260, 50), ln(260, 50, 260, by)]
    g += [zig(xr, 50, xr, 96), label(xr - 14, 73, "R_A", anchor="end", italic=True), dot(xr, 96)]
    g += [zig(xr, 96, xr, 140), label(xr - 14, 118, "R_B", anchor="end", italic=True), dot(xr, 140)]
    # discharge: from the R_A/R_B node round the left to the bottom of the IC
    g += [ln(xr, 96, 60, 96), ln(60, 96, 60, 222), ln(60, 222, bx, 222)]
    # threshold and trigger
    g += [ln(xr, 140, bx, 140), poly([(160, 140), (160, 122), (bx, 122)], w=1.5), label(bx - 6, 114, "Th", size=12, anchor="end"),
          label(bx - 6, 152, "Tr", size=12, anchor="end")]
    g += [ln(xr, 140, xr, 158), ln(xr - 12, 158, xr + 12, 158), ln(xr - 12, 165, xr + 12, 165), ln(xr, 165, xr, 178),
          gnd(xr, 178), label(xr - 18, 162, "C", anchor="end", italic=True)]
    g += [ln(bx + bw, 165, bx + bw + 35, 165), odot(bx + bw + 39, 165), label(bx + bw + 48, 165, "V_out", anchor="start", italic=True)]
    save("q-gate2003-64", svg(400, 245, *g))


def q76():
    """Asymptotic Bode plot of K/(1 + s/a): magnitude flat at 20 log K, breaking at a to -20 dB/decade;
    phase 0 until 0.1a, falling -45 degrees per decade to -90 degrees at 10a."""
    g = []
    # magnitude
    ox, oy = 70, 95
    g += [arrowto(50, oy, 330, oy), arrowto(ox, oy + 20, ox, 18), label(340, oy, "ω", italic=True),
          label(ox - 6, 22, "|G(jω)| dB", anchor="end", size=12)]
    xa = 170
    g += [poly([(ox, 50), (xa, 50), (250, 130)], w=2), ln(xa, oy - 3, xa, oy + 3), label(xa, oy + 14, "a", italic=True, size=12),
          label(110, 40, "20 log K", size=12), label(250, 40, "−20 dB/decade", size=12), arrowto(250, 50, 222, 100, w=1.1)]
    # phase
    py = 190
    g += [arrowto(50, py, 330, py), arrowto(ox, 280, ox, py - 15), label(340, py, "ω", italic=True),
          label(ox - 6, 240, "Ph°", anchor="end", size=12)]
    x01, x10 = 110, 230
    g += [poly([(ox, py), (x01, py), (x10, 262), (310, 262)], w=2), ln(x01, py - 3, x01, py + 3), ln(x10, py - 3, x10, py + 3),
          label(x01, py - 12, "0.1a", size=12), label(x10, py - 12, "10a", size=12),
          label(270, 218, "−45°/decade", size=12), arrowto(262, 226, 196, 240, w=1.1)]
    save("q-gate2003-76", svg(370, 290, *g))


def q88():
    """Quasi-square inverter output: +1 for a pulse of width alpha in the first half cycle, -1 for width alpha in the
    second; zero in between."""
    g = []
    x0, xpi, x2pi, y0, A = 50, 210, 370, 90, 40
    g += [arrowto(30, y0, 400, y0), label(410, y0, "ωt", italic=True, anchor="start"), ln(x0, 30, x0, 150)]
    h = 100  # pulse width alpha in px (alpha = 2*pi*100/320 here, only a sketch)
    a1, a2 = (x0 + xpi) / 2 - h / 2, (x0 + xpi) / 2 + h / 2
    b1, b2 = (xpi + x2pi) / 2 - h / 2, (xpi + x2pi) / 2 + h / 2
    g += [poly([(x0, y0), (a1, y0), (a1, y0 - A), (a2, y0 - A), (a2, y0), (b1, y0), (b1, y0 + A), (b2, y0 + A), (b2, y0), (x2pi, y0)], w=2.2)]
    g += [ln(xpi, y0 - 4, xpi, y0 + 4), label(xpi, y0 - 13, "π", italic=True, size=12), ln(x2pi, y0 - 4, x2pi, y0 + 4),
          label(x2pi, y0 - 13, "2π", italic=True, size=12), label(x0 - 8, y0 + 12, "0", size=12)]
    g += [ln(x0 - 4, y0 - A, x0 + 4, y0 - A), label(x0 - 8, y0 - A, "1", anchor="end", size=12),
          ln(x0 - 4, y0 + A, x0 + 4, y0 + A), label(x0 - 8, y0 + A, "−1", anchor="end", size=12)]
    for p, q, yy in ((a1, a2, y0 - A - 14), (b1, b2, y0 + A + 14)):
        m = (p + q) / 2
        g += [arrowto(m - 10, yy, p, yy), arrowto(m + 10, yy, q, yy), label(m, yy, "α", italic=True)]
    save("q-gate2003-88", svg(430, 160, *g))
    save("q-gate2003-88-s", svg(430, 160, *g))  # the linked question: a figure belongs to one question


def q9():
    """OCC (X) from the origin and full-load zpf curve (Y) starting at a field current; a vertical line at one
    field current meets Y at Q (1.0 p.u., dashed to the voltage axis) and X at P above it."""
    ox, oy = 60, 200
    g = [arrowto(ox, oy, ox, 20, size=7), ln(ox, oy, 340, oy), label(ox + 40, 18, "Voltage (p.u.)", size=12, anchor="start"),
         label(200, 222, "Field current", size=12),
         path(f"M {ox} {oy} Q {ox + 20} 50 {ox + 260} 25", w=1.8), label(ox + 272, 22, "X", size=13),
         path(f"M {ox + 120} {oy} Q {ox + 130} 95 {ox + 230} 70", w=1.8), label(ox + 242, 66, "Y", size=13)]
    xq = ox + 175
    g += [ln(xq, oy, xq, 40, w=1.2), ln(ox, 100, xq, 100, w=1, dash=True), label(ox - 8, 100, "1.0", size=12, anchor="end"),
          dot(xq, 100), label(xq + 12, 112, "Q", size=12), dot(xq, 44), label(xq + 12, 56, "P", size=12)]
    save("q-gate2003-9", svg(380, 235, *g))


def q19():
    """4-to-1 MUX: inputs I0 to I3 on the left (to be chosen), select S1 = P and S0 = Q, output F = S."""
    bx, by, bw, bh = 120, 30, 130, 130
    g = [ln(bx, by, bx + bw, by), ln(bx + bw, by, bx + bw, by + bh), ln(bx + bw, by + bh, bx, by + bh), ln(bx, by + bh, bx, by),
         label(bx + bw / 2, by - 12, "4 to 1 MUX", size=12)]
    for k, y in enumerate((50, 75, 100, 125)):
        g += [ln(bx - 60, y, bx, y), label(bx + 14, y, f"I_{k}", size=12)]
    g += [label(bx + bw - 16, by + 60, "F", size=12), ln(bx + bw, by + 60, bx + bw + 60, by + 60), label(bx + bw + 70, by + 60, "S", size=13),
          label(bx + 55, by + bh - 14, "S_1", size=12), label(bx + 90, by + bh - 14, "S_0", size=12),
          ln(bx + 55, by + bh, bx + 55, by + bh + 35), label(bx + 55, by + bh + 48, "P", size=13),
          ln(bx + 90, by + bh, bx + 90, by + bh + 35), label(bx + 90, by + bh + 48, "Q", size=13)]
    save("q-gate2003-19", svg(360, 230, *g))


if __name__ == "__main__":
    for f in [q4, q44, q53, q60, q61, q62, q64, q76, q88, q9, q19]:
        f()
