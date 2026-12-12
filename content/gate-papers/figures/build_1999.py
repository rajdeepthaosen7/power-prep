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


if __name__ == "__main__":
    q1_19()
