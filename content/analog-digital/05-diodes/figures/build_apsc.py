"""Figures of APSC 2023 questions written in this chapter (SVG), drawn like the original paper.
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


def apdcl2023_7():
    """2 V cell on the left; across its top, a diode (pointing right) in parallel with 2 kohm; 6 kohm down the right side."""
    xl, xr, yd, yt, yb = 40, 260, 30, 90, 200
    g = [ln(xl, yd, xl, yb), ln(xl, yd, 120, yd), diode(120, yd, 180, yd, size=12), ln(180, yd, xr, yd), ln(xr, yd, xr, yt),
         dot(xl, yt), dot(xr, yt), ln(xl, yt, 115, yt), zig(115, yt, 185, yt, n=6, amp=5, lead=0.1), ln(185, yt, xr, yt),
         label(150, yt + 22, "2 kΩ", size=12), battery_v(xl, 110, 150), label(xl - 18, 124, "+", size=12),
         label(xl - 18, 150, "−", size=12), label(xl - 26, 137, "2 V", size=12, anchor="end"),
         ln(xr, yt, xr, 115), zig(xr, 115, xr, 175, n=6, amp=5, lead=0.15), ln(xr, 175, xr, yb),
         label(xr + 12, 150, "6 kΩ", size=12, anchor="start"), ln(xl, yb, xr, yb)]
    # the cell sits on the left wire: blank the wire behind it
    g[0] = ln(xl, yd, xl, 110) + ln(xl, 150, xl, yb)
    save("q-apdcl2023-7", svg(360, 225, '<g transform="translate(40,0)">', *g, "</g>"))


if __name__ == "__main__":
    apdcl2023_7()
