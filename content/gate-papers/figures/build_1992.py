"""Figures of GATE EE 1992 (hand-drawn SVG paths). Run: python3 build_1992.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (sources-public/gate-ee-old/GATE-Electrical-Engineering-1992.pdf)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import ln, dot, label, zig, cap_v, battery_v, switch, poly, arrowto  # noqa: E402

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


def q3_2():
    """Q3.2: per-unit terminal voltage or excitation voltage against per-unit stator current. All four curves start at
    1 on the vertical axis: P a straight line rising; Q rising to a peak and then bending back; R dipping below 1 and
    then rising; S a straight line falling to zero a little beyond 1.0 pu current."""
    ox, oy, ux, uy = 60, 230, 150, 120   # origin and pixels per pu
    X = lambda i: ox + i * ux
    Y = lambda v: oy - v * uy
    g = [arrowto(ox, oy, ox + 260, oy, size=6), arrowto(ox, oy, ox, 20, size=6), label(ox - 8, Y(1), "1", anchor="end", size=12),
         label(ox - 8, oy + 4, "0", anchor="end", size=12), label(X(1), oy + 16, "1.0", size=12),
         ln(ox, Y(1), X(1), Y(1), w=1, dash=True), ln(X(1), Y(1), X(1), oy, w=1, dash=True),
         label(ox + 130, oy + 34, "pu stator current", size=12), label(18, 130, "pu terminal or excitation voltage", size=12),
         poly([(X(0), Y(1)), (X(0.45), Y(1.6))], w=1.8), label(X(0.5), Y(1.52), "P", size=12, anchor="start"),
         poly([(X(i / 20 * 1.2), Y(1 + 0.9 * (i / 20 * 1.2) - 0.55 * (i / 20 * 1.2) ** 2)) for i in range(21)], w=1.8),
         label(X(1.25), Y(1.35), "Q", size=12),
         poly([(X(i / 20 * 1.15), Y(1 - 0.45 * (i / 20 * 1.15) + 0.35 * (i / 20 * 1.15) ** 2)) for i in range(21)], w=1.8),
         label(X(0.62), Y(0.8), "R", size=12),
         poly([(X(0), Y(1)), (X(1.1), Y(0))], w=1.8), label(X(1.08), Y(0.2), "S", size=12, anchor="start")]
    g[8] = label(ox + 10, 14, "pu terminal or excitation voltage", size=12, anchor="start")
    save("q-gate1992-q3-2", svg(340, 270, *g))


if __name__ == "__main__":
    q1_3()
    q3_2()
