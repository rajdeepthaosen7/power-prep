"""Figures of past questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, zig, dot, odot, gnd, diode, battery_v, npn, opamp, cap_h, arrowto  # noqa: E402,F401

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def apdcl2023_9():
    """Inverting amplifier: R1 from V_in to the (-) input; R2 and C both from (-) to the output; (+) to ground."""
    oa, p = opamp(170, 120)
    xi, yi = p["inv"]
    xo, yo = p["out"]
    xn, yn = p["non"]
    xf = 140
    g = [oa, label(200, 124, "A", size=13, italic=True), odot(30, yi), label(16, yi + 5, "V_in", size=12, anchor="end"),
         ln(34, yi, 60, yi), zig(60, yi, 120, yi, n=6, amp=5, lead=0.1), ln(120, yi, xi, yi), label(90, yi - 14, "R₁", size=12),
         dot(xf, yi), ln(xf, yi, xf, 30), ln(xf, 30, 175, 30), zig(175, 30, 225, 30, n=6, amp=5, lead=0.1), ln(225, 30, 260, 30),
         label(200, 16, "R₂", size=12), dot(xf, 65), ln(xf, 65, 194, 65), cap_h(194, 206, 65), ln(206, 65, 260, 65), label(200, 47, "C", size=12),
         ln(260, 30, 260, yo), dot(260, 65), dot(260, yo), ln(xo, yo, 300, yo), odot(304, yo), label(312, yo + 5, "V_out", size=12, anchor="start"),
         ln(xn, yn, xf, yn), ln(xf, yn, xf, 175), gnd(xf, 175),
         label(206, 100, "+15 V", size=11, anchor="start"), label(206, 152, "−15 V", size=11, anchor="start")]
    save("q-apdcl2023-9", svg(400, 200, '<g transform="translate(30,0)">', *g, "</g>"))


def gate2022_16():
    """GATE 2022 Q16, as on page 13 of the paper: 0.1 V DC through R1 to the (-) input, C1 from the output back to it,
    (+) input to ground through R2, supplies +VDD and -VEE."""
    oa, p = opamp(200, 110, w=80, h=84)
    (xi, yi), (xn, yn), (xo, yo) = p["inv"], p["non"], p["out"]
    xs, xf, yg, xr = 50, 155, 200, 170     # source, feedback node, ground level, R2
    src = f'<circle cx="{xs}" cy="148" r="16" fill="none" stroke="currentColor" stroke-width="1.6"/>'
    g = [oa, src, label(xs, 141, "+", size=13), label(xs, 155, "−", size=13), label(xs - 24, 148, "0.1 V", size=14, anchor="end"),
         ln(xs, 132, xs, yi), ln(xs, yi, 75, yi), zig(75, yi, 135, yi, n=6, amp=6, lead=0.1), ln(135, yi, xi, yi), label(105, yi - 18, "R_1", size=14),
         ln(xs, 164, xs, yg), gnd(xs, yg),
         dot(xf, yi), ln(xf, yi, xf, 36), cap_h(xf, 315, 36), label(235, 14, "C_1", size=14), ln(315, 36, 315, yo), dot(315, yo),
         ln(xo, yo, 350, yo), odot(353.5, yo), label(362, yo, "V_out", size=14, anchor="start"),
         ln(xn, yn, xr, yn), zig(xr, yn, xr, yg, n=6, amp=6, lead=0.16), gnd(xr, yg), label(xr + 16, 168, "R_2", size=14, anchor="start"),
         ln(236, 87, 236, 72), label(242, 66, "+V_DD", size=13), ln(236, 133, 236, 148), label(242, 158, "−V_EE", size=13)]
    save("q-gate2022-16", svg(420, 224, '<g transform="translate(16,0)">', *g, "</g>"))


def supplies(x, y, w, h, top, bottom, at=0.4, lead=20):
    """The two supply pins of an op-amp drawn with opamp(x, y, w, h), at this share of its width."""
    px, half = x + w * at, h / 2 * (1 - at)
    return [ln(px, y - half, px, y - half - lead), odot(px, y - half - lead - 3.5), label(px + 9, y - half - lead - 5, top, size=13, anchor="start"),
            ln(px, y + half, px, y + half + lead), odot(px, y + half + lead + 3.5), label(px + 9, y + half + lead + 6, bottom, size=13, anchor="start")]


def gate2010_21():
    """GATE 2010 Q21: non-inverting amplifier, R to ground, 2R feedback, +2 V at the (+) input, supplies +-10 V."""
    oa, p = opamp(170, 110, w=80, h=76)
    (xi, yi), (xn, yn), (xo, yo) = p["inv"], p["non"], p["out"]
    g = [oa, gnd(50, yi), zig(50, yi, 140, yi, n=6, amp=6, lead=0.2), label(95, yi - 18, "R", size=14), dot(140, yi), ln(140, yi, xi, yi),
         ln(140, yi, 140, 30), zig(140, 30, 290, 30, n=6, amp=6, lead=0.32), label(215, 12, "2R", size=14), ln(290, 30, 290, yo), dot(290, yo),
         ln(xo, yo, 330, yo), odot(333.5, yo), label(342, yo, "V_o", size=14, anchor="start"),
         ln(xn, yn, 130, yn), battery_v(130, yn, 168), label(108, 149, "+2 V", size=14, anchor="end"), gnd(130, 168),
         *supplies(170, 110, 80, 76, "+10 V", "−10 V")]
    save("q-gate2010-21", svg(370, 192, *g))


def gate2013_1():
    """GATE 2013 Q1: 5 V through 1 kOhm to the (-) input; the npn transistor Q sits in the feedback path, base grounded."""
    oa, p = opamp(170, 120, w=80, h=76)
    (xi, yi), (xn, yn), (xo, yo) = p["inv"], p["non"], p["out"]
    g = [oa, f'<circle cx="50" cy="150" r="16" fill="none" stroke="currentColor" stroke-width="1.6"/>', label(50, 143, "+", size=13), label(50, 157, "−", size=13),
         label(28, 150, "5 V", size=14, anchor="end"), ln(50, 134, 50, yi), ln(50, 166, 50, 182), gnd(50, 182),
         zig(50, yi, 140, yi, n=6, amp=6, lead=0.2), label(95, yi - 18, "1 kΩ", size=14), dot(140, yi), ln(140, yi, xi, yi),
         ln(140, yi, 140, 20), ln(140, 20, 330, 20), ln(330, 20, 330, 48), ln(330, 48, 312, 60),
         ln(312, 52, 312, 84, w=2.4), arrowto(312, 76, 330, 88, w=1.5, size=8), ln(330, 88, 330, yo), dot(330, yo), label(350, 68, "Q", size=14, italic=True),
         ln(312, 68, 288, 68), ln(288, 68, 288, 80), gnd(288, 80),
         ln(xo, yo, 372, yo), odot(375.5, yo), label(368, yo + 18, "V_out", size=14, anchor="start"),
         ln(xn, yn, 140, yn), ln(140, yn, 140, 152), gnd(140, 152), *supplies(170, 120, 80, 76, "+15 V", "−15 V")]
    save("q-gate2013-01", svg(416, 206, '<g transform="translate(4,0)">', *g, "</g>"))


def gate2014_s3_22():
    """GATE 2014 S3-Q22: the first op-amp has feedback only to its (+) input (R1, R2); the second is a non-inverting amplifier."""
    a, p = opamp(130, 120, w=80, h=76)
    b, q = opamp(330, 101, w=80, h=76)
    (xi, yi), (xn, yn), (xo, yo) = p["inv"], p["non"], p["out"]
    (ui, vi), (un, vn), (uo, vo) = q["inv"], q["non"], q["out"]
    g = [a, b, odot(40, yi), label(28, yi, "v_i", size=14, anchor="end"), ln(43.5, yi, xi, yi),
         ln(xn, yn, 95, yn), ln(95, yn, 95, 196), dot(95, 196), zig(95, 196, 240, 196, n=6, amp=6, lead=0.3), label(168, 214, "R_2", size=14),
         ln(240, 196, 240, yo), dot(240, yo), zig(95, 196, 95, 250, n=6, amp=6, lead=0.12), label(112, 224, "R_1", size=14, anchor="start"), gnd(95, 250),
         ln(xo, yo, un, vn),
         gnd(236, vi), zig(236, vi, 300, vi, n=6, amp=6, lead=0.16), label(268, vi - 18, "R", size=14), dot(300, vi), ln(300, vi, ui, vi),
         ln(300, vi, 300, 26), zig(300, 26, 440, 26, n=6, amp=6, lead=0.3), label(370, 9, "R", size=14), ln(440, 26, 440, vo), dot(440, vo),
         ln(uo, vo, 480, vo), odot(483.5, vo), label(496, 121, "v_o", size=14), odot(483.5, 142), ln(483.5, 145.5, 483.5, 150), gnd(483.5, 150),
         *supplies(130, 120, 80, 76, "+V_sat", "−V_sat"), *supplies(330, 101, 80, 76, "+V_sat", "−V_sat", lead=12)]
    save("q-gate2014s3-22", svg(514, 278, *g))


if __name__ == "__main__":
    apdcl2023_9()
    gate2022_16()
    gate2010_21()
    gate2013_1()
    gate2014_s3_22()
