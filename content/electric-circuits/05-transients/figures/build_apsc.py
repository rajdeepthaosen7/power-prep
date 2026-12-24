"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402

from handkit import ln, label, zig, dot, battery_v, cap_v, switch  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def aephe2024_10():
    """100 V cell, switch (closes at t = 0), 10 ohm in series, then 10 uF in parallel with 10 ohm."""
    yt, yb, xl, xc, xr = 50, 180, 50, 230, 320
    g = [ln(xl, yt, xl, 100), battery_v(xl, 100, 130, plus_top=True), ln(xl, 130, xl, yb),
         label(xl - 18, 120, "100 V", size=12, anchor="end"),
         ln(xl, yt, 80, yt), switch(80, yt, 120, yt), label(100, yt - 22, "t = 0", size=12, italic=True),
         ln(120, yt, 140, yt), zig(140, yt, 210, yt, n=6, amp=5, lead=0.12), label(175, yt - 12, "10 Ω", size=12),
         ln(210, yt, xr, yt), dot(xc, yt), dot(xc, yb),
         ln(xc, yt, xc, 108), cap_v(xc, 108, 122), ln(xc, 122, xc, yb), label(xc - 14, 120, "10 μF", size=12, anchor="end"),
         zig(xr, yt, xr, yb, n=6, amp=5, lead=0.25), label(xr + 12, 120, "10 Ω", size=12, anchor="start"),
         ln(xl, yb, xr, yb)]
    save("q-aephe2024-10", svg(380, 210, *g))


if __name__ == "__main__":
    aephe2024_10()
