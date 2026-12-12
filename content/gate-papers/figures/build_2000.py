"""Figures of GATE EE 2000 (SVG). Run: python3 build_2000.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE solved-paper copy). In Q1.6 the scan does not show clearly which
op-amp input is which; the drawing follows the question's words (source to the + input, divider to the - input)."""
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


def q1_3():
    """1 mA current source into the - input node; 1 k from the - input to the output; + input grounded; +/-5 V supplies."""
    a, p = opamp(140, 80, w=70, h=70)
    yi, yn = p["inv"][1], p["non"][1]
    g = [a, csrc(60, 110, up=True), label(80, 110, "1 mA", anchor="start"), ln(60, 96, 60, yi), ln(60, yi, 140, yi), dot(110, yi),
         ln(60, 124, 60, 150), gnd(60, 150), ln(110, yi, 110, 25), ln(110, 25, 155, 25), zig(155, 25, 205, 25),
         label(180, 8, "1 kΩ"), ln(205, 25, 240, 25), ln(240, 25, 240, 80), dot(240, 80), ln(210, 80, 266.5, 80), odot(270, 80),
         label(278, 80, "V_0", italic=True, anchor="start"), ln(140, yn, 125, yn), ln(125, yn, 125, 150), gnd(125, 150),
         ln(175, 80 - 17, 175, 50), odot(175, 46.5), label(184, 46, "+5 V", anchor="start", size=12),
         ln(175, 80 + 17, 175, 112), odot(175, 115.5), label(184, 118, "−5 V", anchor="start", size=12)]
    save("q-gate2000-1-3", svg(320, 180, '<g transform="translate(0,6)">', *g, "</g>"))


def q1_6():
    """Vs through 100 ohm to the + input; output to a 1 k load; divider 900 ohm (from the output) and 100 ohm (to ground),
    middle point to the - input."""
    a, p = opamp(150, 70, w=70, h=70, plus_top=True)
    yn, yi = p["non"][1], p["inv"][1]
    g = [a, vsrc(40, 100), label(22, 100, "V_s", italic=True, anchor="end"), label(40, 78, "+", size=12), label(40, 124, "−", size=12),
         ln(40, 86, 40, yn), ln(40, yn, 70, yn), zig(70, yn, 120, yn), label(95, yn - 18, "100 Ω"), ln(120, yn, 150, yn),
         ln(40, 114, 40, 175), ln(40, 175, 320, 175),
         ln(220, 70, 330, 70), dot(270, 70), dot(320, 70), zig(320, 70, 320, 175), label(332, 122, "1 kΩ", anchor="start"),
         ln(270, 70, 270, 130), ln(270, 130, 250, 130), zig(250, 130, 190, 130), label(220, 148, "900 Ω"),
         ln(190, 130, 125, 130), dot(125, 130), ln(150, yi, 125, yi), ln(125, yi, 125, 130), zig(125, 130, 125, 175),
         label(113, 153, "100 Ω", anchor="end"), dot(125, 175), dot(320, 175)]
    save("q-gate2000-1-6", svg(380, 195, *g))


def q2_2():
    """Current I enters a node; 4 ohm from the node to the return line; 2 ohm from the node to the + of a dependent
    source 2I whose - is on the return line."""
    yt, yb = 40, 170
    g = [odot(30, yt), odot(30, yb), ln(33.5, yt, 220, yt), arrowto(40, yt, 62, yt), label(52, yt - 14, "I", italic=True),
         dot(90, yt), zig(90, yt, 90, yb), label(102, 105, "4 Ω", anchor="start"), zig(130, yt, 190, yt), label(160, yt - 18, "2 Ω"),
         ln(220, yt, 220, 82), poly([(220, 82), (243, 105), (220, 128), (197, 105)], close=True, w=1.6),
         label(220, 95, "+", size=12), label(220, 117, "−", size=12), label(252, 105, "2I", italic=True, anchor="start"),
         ln(220, 128, 220, yb), ln(33.5, yb, 220, yb), dot(90, yb)]
    save("q-gate2000-2-2", svg(290, 195, *g))


def q2_3():
    """Source, 4 ohm and -j2 ohm in series with the primary of an ideal 1:4 transformer (dots at the top); load ZL =
    10 at 30 degrees ohm on the secondary."""
    xs, yt, yb = 40, 40, 170
    g = [vsrc(xs, 105), label(xs, 88, "+", size=11), label(xs, 124, "−", size=11), ln(xs, 91, xs, yt), ln(xs, 119, xs, yb),
         ln(xs, yt, 65, yt), zig(65, yt, 110, yt), label(88, yt - 18, "4 Ω"), ln(110, yt, 125, yt), cap_h(125, 155, yt),
         label(140, yt - 18, "−j2 Ω"), ln(155, yt, 180, yt), ln(180, yt, 180, 70), coil(180, 70, 140, turns=4, side=1),
         ln(180, 140, 180, yb), ln(xs, yb, 180, yb),
         coil(220, 70, 140, turns=4, side=-1), ln(220, 70, 220, yt), ln(220, 140, 220, yb),
         ln(198, 64, 198, 146, w=1.2), ln(202, 64, 202, 146, w=1.2), dot(172, 64, r=2.5), dot(228, 64, r=2.5),
         label(200, 30, "1 : 4", size=12),
         ln(220, yt, 330, yt), ln(330, yt, 330, 88), box(330, 105, 60, 34), label(330, 105, "Z_L", italic=True),
         ln(330, 122, 330, yb), ln(220, yb, 330, yb), label(368, 105, "10∠30° Ω", anchor="start", size=12)]
    save("q-gate2000-2-3", svg(450, 190, *g))


if __name__ == "__main__":
    q1_3()
    q1_6()
    q2_2()
    q2_3()
