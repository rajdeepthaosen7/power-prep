"""Figures of GATE EE 1999 (SVG). Run: python3 build_1999.py (writes .svg files next to this script).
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


def q1_19():
    """Radial feeder from the left: breakers CB1-CB2, CB3-CB4, CB5-CB6 in three sections; fault F between CB5 and CB6."""
    y = 40
    xs = [(40, 220), (240, 420), (440, 640)]
    g = []
    names = iter(["CB1", "CB2", "CB3", "CB4", "CB5", "CB6"])
    for a, b in xs:
        g += [ln(a, y - 14, a, y + 14, w=2), ln(b, y - 14, b, y + 14, w=2)] if (a, b) == xs[0] else [ln(a, y - 14, a, y + 14, w=2)]
        for cx in (a + 30, b - 30):
            g += [box(cx, y, 34, 22), label(cx, y + 28, next(names), size=12)]
        g += [ln(a, y, a + 13, y), ln(a + 47, y, b - 47, y), ln(b - 13, y, b, y)]
    g += [ln(220, y - 14, 220, y + 14, w=2), ln(420, y - 14, 420, y + 14, w=2), ln(640, y - 14, 640, y + 14, w=2),
          ln(220, y, 240, y), ln(420, y, 440, y),
          ln(530, y + 16, 552, y - 16, w=1.8), label(526, y + 30, "F", italic=True)]
    save("q-gate1999-1-19", svg(680, 85, '<g transform="translate(0,5)">', *g, "</g>"))


def _fet(ox, oy, broken=True, arrow="in", jfet=False):
    """One FET symbol with its gate lead on the left; channel bar at ox, centre oy."""
    g = []
    if jfet:
        g += [ln(ox, oy - 22, ox, oy + 22, w=2), ln(ox, oy - 12, ox + 30, oy - 12), ln(ox + 30, oy - 12, ox + 30, oy - 30),
              ln(ox, oy + 12, ox + 30, oy + 12), ln(ox + 30, oy + 12, ox + 30, oy + 30), dot(ox + 30, oy - 30), dot(ox + 30, oy + 30),
              arrowto(ox - 32, oy, ox - 1, oy, size=7), dot(ox - 32, oy)]
        return g
    g += [ln(ox - 8, oy - 20, ox - 8, oy + 20, w=1.8), ln(ox - 8, oy, ox - 34, oy), dot(ox - 34, oy)]
    if broken:
        g += [ln(ox, oy - 22, ox, oy - 9, w=2), ln(ox, oy - 5, ox, oy + 5, w=2), ln(ox, oy + 9, ox, oy + 22, w=2)]
    else:
        g += [ln(ox, oy - 22, ox, oy + 22, w=2.4)]
    g += [ln(ox, oy - 18, ox + 30, oy - 18), ln(ox + 30, oy - 18, ox + 30, oy - 32), dot(ox + 30, oy - 32),
          ln(ox, oy + 18, ox + 30, oy + 18), ln(ox + 30, oy + 18, ox + 30, oy + 32), dot(ox + 30, oy + 32)]
    if arrow == "in":
        g += [arrowto(ox + 34, oy, ox + 1, oy, size=7)]
    elif arrow == "out":
        g += [arrowto(ox + 1, oy, ox + 30, oy, size=7), dot(ox + 34, oy)]
    elif arrow == "in-src":
        g += [arrowto(ox + 30, oy + 18, ox + 2, oy + 18, size=7)]
    return g


def q1_5():
    """Four FET symbols (a)-(d), as drawn in the paper."""
    g = []
    g += [label(20, 50, "(a)")] + _fet(90, 50, broken=True, arrow="in")
    g += [label(220, 50, "(b)")] + _fet(290, 50, broken=True, arrow="out")
    g += [label(20, 140, "(c)")] + _fet(90, 140, broken=False, arrow="in-src")
    g += [label(220, 140, "(d)")] + _fet(290, 140, jfet=True)
    save("q-gate1999-1-5", svg(380, 185, *g))


def q1_12():
    """Series loop: 100 V 50 Hz source, 20 ohm, inductor (200 V across it) and capacitor (200 V across it)."""
    g = [vsrc(70, 90, r=16), ln(70, 74, 70, 30), ln(70, 106, 70, 150), ln(70, 150, 330, 150),
         arrowto(70, 30, 92, 30, size=7), label(90, 18, "i", italic=True),
         zig(92, 30, 150, 30, n=6, amp=6), label(121, 50, "20 Ω", size=12),
         ln(150, 30, 200, 30), bumps(200, 30, 260, n=4), ln(260, 30, 330, 30),
         label(230, 52, "200 V", size=12), arrowto(196, 52, 178, 52, size=5), arrowto(264, 52, 282, 52, size=5),
         ln(330, 30, 330, 80), cap_v(330, 80, 110), ln(330, 110, 330, 150),
         arrowto(370, 90, 370, 34, size=6), arrowto(370, 100, 370, 146, size=6), label(378, 95, "200 V", size=12, anchor="start"),
         label(8, 82, "100 V", size=12, anchor="start"), label(8, 100, "50 Hz", size=12, anchor="start")]
    save("q-gate1999-1-12", svg(440, 170, *[x for x in g]))


if __name__ == "__main__":
    q1_19()
    q1_5()
    q1_12()
