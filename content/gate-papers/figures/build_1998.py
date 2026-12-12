"""Figures of GATE EE 1998 (SVG). Run: python3 build_1998.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE solved-paper copy). In Q2.23 (A) and (C) the scan does not show
clearly which op-amp input each wire reaches, so those joins follow the question's words."""
import math  # noqa: F401
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import (ln, poly, path, dot, odot, coil, label, zig, bumps, gnd, arrowto, box, diode, battery_v,  # noqa: E402,F401
                     battery_h, csrc, vsrc, nmos, opamp, switch, scr, cap_h, cap_v, npn, and_right, or_right)

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def star_gnd(x, y, s=11):
    """Star (wye) symbol at (x, y) with its neutral grounded below."""
    return "\n".join([ln(x, y, x - s * 0.8, y - s * 0.7), ln(x, y, x + s * 0.8, y - s * 0.7), ln(x, y, x, y + s), gnd(x, y + s)])


def delta(x, y, s=12):
    return poly([(x - s / 2, y + s * 0.43), (x + s / 2, y + s * 0.43), (x, y - s * 0.43)], close=True, w=1.4)


def bus(x, y1, y2, n, yc):
    return "\n".join([ln(x, y1, x, y2, w=2.4), f'<circle cx="{x}" cy="{yc}" r="10" fill="none" stroke="currentColor" stroke-width="1.3"/>',
                      label(x, yc + 1, str(n), size=12), ln(x, yc + 10, x, y1, w=1.2)])


def q2_11():
    """Generator 1 (star, grounded, x = 0.1) at bus 1; transformer (delta on bus 1, grounded star on bus 2, x = 0.15);
    line bus 2 to bus 3 (x = 0.05); generator 2 (star, grounded, x = 0.2) at bus 3."""
    y = 90
    g = [vsrc(70, y, r=12), star_gnd(40, y), label(40, y + 42, "x_g0 = 0.1", anchor="middle", size=12),
         ln(82, y, 230, y), bus(140, 65, 115, 1, 30),
         # transformer: two windings face to face
         coil(232, y - 16, y + 16, turns=3, side=1), coil(252, y - 16, y + 16, turns=3, side=-1),
         ln(220, y, 232, y), ln(252, y, 265, y),
         delta(232, y + 34), star_gnd(256, y + 30),
         label(244, y + 74, "x_t0 = 0.15", size=12),
         ln(265, y, 470, y), bus(320, 65, 115, 2, 30), bus(430, 65, 115, 3, 30),
         label(375, y + 22, "x_l0 = 0.05", size=12),
         ln(470, y, 488, y), vsrc(500, y, r=12), star_gnd(535, y), label(535, y + 42, "x_g0 = 0.2", size=12)]
    save("q-gate1998-2-11", svg(580, 180, *g))


def q2_23():
    """Three op-amp circuits for matching: (A) input through R to the - input, + input held by a divider from Vcc, no
    feedback; (B) input through R to the - input, R and C in parallel from the output to the - input, + input to
    ground through R; (C) input through two series capacitors to the + input, which goes to ground through R; R from
    the capacitors' junction to the output; the output tied to the - input."""
    def src(x, y, yw):
        return [vsrc(x, y, r=11), ln(x, y - 11, x, yw), ln(x, y + 11, x, y + 28), gnd(x, y + 28),
                label(x - 16, y, "v_in", italic=True, anchor="end")]

    def outp(x, y, xe):
        return [ln(x, y, xe - 3.5, y), odot(xe, y), label(xe + 8, y, "v_o", italic=True, anchor="start")]

    # (A)
    a, p = opamp(170, 80, w=60, h=60)
    yi, yn = p["inv"][1], p["non"][1]
    A = [label(0, 30, "(a)", anchor="start"), a] + src(50, 105, yi) + [
         ln(50, yi, 75, yi), zig(75, yi, 125, yi), ln(125, yi, 170, yi),
         odot(145, 10), label(155, 10, "V_cc", italic=True, anchor="start"), ln(145, 13.5, 145, 18), zig(145, 18, 145, 50),
         ln(145, 50, 145, yn), dot(145, yn), ln(145, yn, 170, yn), zig(145, yn, 145, 135), gnd(145, 135)] + outp(230, 80, 285)
    # (B)
    b, p = opamp(170, 80, w=60, h=60)
    yi, yn = p["inv"][1], p["non"][1]
    B = [label(0, 30, "(b)", anchor="start"), b] + src(50, 105, yi) + [
         ln(50, yi, 75, yi), zig(75, yi, 125, yi), ln(125, yi, 170, yi), dot(145, yi),
         ln(145, yi, 145, 10), dot(145, 36), ln(145, 36, 180, 36), zig(180, 36, 225, 36), ln(225, 36, 255, 36), dot(255, 36),
         ln(145, 10, 190, 10), cap_h(190, 215, 10), ln(215, 10, 255, 10), ln(255, 10, 255, 80), dot(255, 80),
         ln(170, yn, 150, yn), ln(150, yn, 150, 100), zig(150, 100, 150, 135), gnd(150, 135)] + outp(230, 80, 285)
    # (C)
    c, p = opamp(180, 80, w=60, h=60, plus_top=True)
    yi, yn = p["inv"][1], p["non"][1]
    C = [label(0, 30, "(c)", anchor="start"), c] + src(40, 105, yn) + [
         ln(40, yn, 60, yn), cap_h(60, 90, yn), ln(90, yn, 105, yn), dot(105, yn), cap_h(105, 135, yn),
         ln(135, yn, 180, yn), dot(155, yn), zig(155, yn, 155, 130), gnd(155, 130),
         ln(105, yn, 105, 18), ln(105, 18, 175, 18), zig(175, 18, 225, 18), ln(225, 18, 265, 18), ln(265, 18, 265, 145),
         dot(265, 80), ln(180, yi, 168, yi), ln(168, yi, 168, 145), ln(168, 145, 265, 145)] + outp(240, 80, 295)
    g = (['<g transform="translate(10,5)">'] + A + ["</g>", '<g transform="translate(10,175)">'] + B +
         ["</g>", '<g transform="translate(10,345)">'] + C + ["</g>"])
    save("q-gate1998-2-23", svg(360, 515, *g))


if __name__ == "__main__":
    q2_11()
    q2_23()
