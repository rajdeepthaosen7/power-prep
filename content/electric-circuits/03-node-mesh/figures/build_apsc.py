"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402

from handkit import ln, label, zig, battery_v  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def jmaegcl2023_10():
    """Left branch: 4 ohm over a 2 V cell (+ at top); middle: 2 ohm; right: 4.5 V cell (+ at top) reached through 6 ohm on the top wire."""
    yt, yb = 40, 200
    xl, xm, xr = 60, 170, 320
    g = [ln(xl, yt, xm, yt), ln(xm, yt, 200, yt), zig(200, yt, 280, yt, n=6, amp=5, lead=0.12), label(240, yt - 12, "6 Ω", size=12),
         ln(280, yt, xr, yt), ln(xr, yt, xr, 105), battery_v(xr, 105, 135, plus_top=True), label(xr + 20, 125, "4.5 V", size=12, anchor="start"),
         ln(xr, 135, xr, yb), ln(xl, yb, xr, yb),
         zig(xl, yt, xl, 115, n=6, amp=5, lead=0.15), label(xl - 14, 82, "4 Ω", size=12, anchor="end"),
         battery_v(xl, 115, yb, plus_top=True), label(xl - 20, 162, "2 V", size=12, anchor="end"),
         zig(xm, yt, xm, yb, n=6, amp=5, lead=0.3), label(xm + 12, 125, "2 Ω", size=12, anchor="start")]
    save("q-jmaegcl2023-10", svg(400, 230, *g))


if __name__ == "__main__":
    jmaegcl2023_10()
