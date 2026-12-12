"""Figures of GATE EE 1992 (hand-drawn SVG paths). Run: python3 build_1992.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (sources-public/gate-ee-old/GATE-Electrical-Engineering-1992.pdf)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import ln, dot, label, zig, cap_v, battery_v, switch  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, body):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(body)


def q1_3():
    """Q1.3: 10 V cell, switch and R in series along the top wire; 2R and C both across the output."""
    yt, yb, xs, xn, xc = 50, 170, 45, 230, 320
    g = [battery_v(xs, yt, yb, plus_top=True), label(xs + 18, 115, "10 V", anchor="start", size=12),
         ln(xs, yt, 75, yt), switch(75, yt, 115, yt), ln(118, yt, 140, yt),
         zig(140, yt, 195, yt), label(168, yt - 16, "R", italic=True), ln(195, yt, xc, yt),
         dot(xn, yt), zig(xn, yt, xn, yb), label(xn + 14, 114, "2R", anchor="start", italic=True), dot(xn, yb),
         ln(xc, yt, xc, 104), cap_v(xc, 104, 116), ln(xc, 116, xc, yb), label(xc + 16, 114, "C", anchor="start", italic=True),
         ln(xs, yb, xc, yb)]
    save("q-gate1992-1-3", svg(360, 200, *g))


if __name__ == "__main__":
    q1_3()
