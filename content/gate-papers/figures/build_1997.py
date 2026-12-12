"""Figures of GATE EE 1997 (SVG). Run: python3 build_1997.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE solved-paper copy)."""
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


def q2_1():
    """Pi network: 10 ohm across port 1, 10 ohm in series between the ports, 10 ohm across port 2."""
    yt, yb, xl, xa, xb, xr = 50, 160, 40, 110, 250, 320
    g = [odot(xl, yt), odot(xl, yb), odot(xr, yt), odot(xr, yb),
         ln(xl + 3.5, yt, 150, yt), zig(150, yt, 210, yt), label(180, yt - 18, "10 Ω"), ln(210, yt, xr - 3.5, yt),
         ln(xl + 3.5, yb, xr - 3.5, yb), dot(xa, yt), dot(xa, yb), dot(xb, yt), dot(xb, yb),
         zig(xa, yt, xa, yb), label(xa + 12, 105, "10 Ω", anchor="start"),
         zig(xb, yt, xb, yb), label(xb + 12, 105, "10 Ω", anchor="start"),
         arrowto(52, yt, 82, yt), label(66, yt - 14, "I_1", italic=True),
         arrowto(278, yt, 308, yt), label(292, yt - 14, "I_2", italic=True),
         label(xl, yt + 20, "+"), label(xl, yb - 20, "−"), label(xl - 6, 105, "V_1", italic=True, anchor="end"),
         label(xr, yt + 20, "+"), label(xr, yb - 20, "−"), label(xr + 6, 105, "V_2", italic=True, anchor="start")]
    save("q-gate1997-2-1", svg(370, 185, '<g transform="translate(10,0)">', *g, "</g>"))


def q2_12():
    """Adder: 1 V and 2 V each through 1 k to the inverting input; 1 k feedback; + input grounded."""
    a, p = opamp(220, 110, w=70, h=70)
    yi, yn = p["inv"][1], p["non"][1]
    g = [a, odot(40, 50), label(32, 50, "1 V", anchor="end"), ln(43.5, 50, 70, 50), zig(70, 50, 120, 50), label(95, 32, "1 kΩ"),
         ln(120, 50, 160, 50), ln(160, 50, 160, 140),
         odot(40, 140), label(32, 140, "2 V", anchor="end"), ln(43.5, 140, 70, 140), zig(70, 140, 120, 140), label(95, 162, "1 kΩ"),
         ln(120, 140, 160, 140), label(30, 96, "Input", anchor="end"),
         ln(160, yi, 220, yi), dot(160, yi), dot(195, yi),
         ln(195, yi, 195, 35), ln(195, 35, 240, 35), zig(240, 35, 290, 35), label(265, 17, "1 kΩ"), ln(290, 35, 330, 35),
         ln(330, 35, 330, 110), ln(290, 110, 375, 110), dot(330, 110), arrowto(360, 110, 380, 110),
         label(386, 110, "Output", anchor="start"),
         ln(220, yn, 205, yn), ln(205, yn, 205, 170), gnd(205, 170)]
    save("q-gate1997-2-12", svg(460, 200, '<g transform="translate(20,0)">', *g, "</g>"))


if __name__ == "__main__":
    q2_1()
    q2_12()
