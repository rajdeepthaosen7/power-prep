"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402

from handkit import ln, label, zig, battery_v, path, dot  # noqa: E402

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


def uto2025_5():
    """Graph: chord L-M-R (b from L to M, c from M to R), arc f over the top from L to R, and a, d, e from L, M, R down to the bottom node."""
    L, M, R, B = (40, 90), (160, 90), (280, 90), (160, 250)
    g = [path(f"M {L[0]} {L[1]} C 70 10, 250 10, {R[0]} {R[1]}"), ln(*L, *M), ln(*M, *R), ln(*L, *B), ln(*M, *B), ln(*R, *B),
         label(160, 18, "f", italic=True), label(100, 112, "b", italic=True), label(220, 112, "c", italic=True),
         label(88, 180, "a", italic=True), label(176, 175, "d", italic=True), label(240, 180, "e", italic=True),
         dot(*L), dot(*M), dot(*R), dot(*B)]
    save("q-uto2025-5", svg(320, 280, '<g transform="translate(0,8)">', *g, "</g>"))


if __name__ == "__main__":
    jmaegcl2023_10()
    uto2025_5()
