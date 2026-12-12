"""Figures of GATE EE 1993 (SVG). Run: python3 build_1993.py (writes .svg files next to this script).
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


def q6_1():
    """5 V dc cell and 10 sin t source in series on the left; 1 ohm, 2 H on top; 1 F down the right side."""
    xl, xr, yt, yb = 60, 300, 40, 190
    g = [battery_v(xl, yt, 95, plus_top=True), label(xl - 18, 67, "5 V", anchor="end"),
         ln(xl, 95, xl, 120), vsrc(xl, 136), ln(xl, 150, xl, yb),
         label(xl - 18, 122, "+"), label(xl - 18, 154, "−"), label(xl + 20, 136, "10 sin t", anchor="start"),
         ln(xl, yt, 110, yt), arrowto(70, yt, 98, yt), label(84, yt - 14, "i(t)", italic=True),
         zig(110, yt, 160, yt), label(135, yt + 20, "1 Ω"), ln(160, yt, 185, yt),
         bumps(185, yt, 245, n=4), label(215, yt + 20, "2 H"), ln(245, yt, xr, yt),
         ln(xr, yt, xr, 120), cap_v(xr, 120, 132), ln(xr, 132, xr, yb), label(xr + 16, 126, "1 F", anchor="start"),
         ln(xl, yb, xr, yb)]
    save("q-gate1993-6-1", svg(350, 215, '<g transform="translate(10,0)">', *g, "</g>"))


def q6_2():
    """10 ohm in series with two parallel branches (4 H with 1 F; and 1 F alone), fed from an ac source at the bottom."""
    xl, xa, xb, xr, yt, yp, yb = 40, 140, 150, 330, 90, 40, 200
    g = [ln(xl, yb, 165, yb), vsrc(180, yb), ln(195, yb, xr, yb), ln(xl, yb, xl, yt),
         ln(xl, yt, 70, yt), zig(70, yt, 120, yt), label(95, yt - 18, "10 Ω"), ln(120, yt, xb, yt), dot(xb, yt),
         ln(xb, yp, xb, 130), ln(xb, yp, 180, yp), bumps(180, yp, 230, n=4), label(205, yp - 16, "4 H"),
         ln(230, yp, 250, yp), cap_h(250, 280, yp), label(265, yp - 18, "1 F"), ln(280, yp, 300, yp),
         ln(xb, 130, 220, 130), cap_h(220, 250, 130), label(235, 154, "1 F"), ln(250, 130, 300, 130),
         ln(300, yp, 300, 130), dot(300, yt), ln(300, yt, xr, yt), ln(xr, yt, xr, yb)]
    save("q-gate1993-6-2", svg(370, 225, *g))


if __name__ == "__main__":
    q6_1()
    q6_2()
