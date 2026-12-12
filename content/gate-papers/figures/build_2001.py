"""Figures of GATE EE 2001 (SVG). Run: python3 build_2001.py (writes .svg files next to this script).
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


def q1_14():
    """Polar plot of a type-1, 3-pole open-loop system: comes in from infinity at the bottom as w -> 0, crosses the negative
    real axis at -1.42, loops above the axis and ends at the origin as w -> infinity."""
    ox, oy = 200, 70
    g = [arrowto(40, oy, 290, oy), arrowto(ox, 215, ox, 12), label(212, 18, "GH-plane", anchor="start", size=12),
         label(298, oy, "Re", anchor="start", size=12),
         path(f"M 186 205 C 172 160, 112 120, 118 {oy} C 122 30, 178 22, {ox} {oy}", w=2),
         dot(118, oy, r=2.5), label(112, oy + 14, "−1.42", anchor="end", size=12),
         label(186, 222, "ω = 0", size=12), label(208, oy + 16, "ω = ∞", anchor="start", size=12)]
    save("q-gate2001-1-14", svg(330, 235, *g))


def q2_3():
    """Star network: R_A from terminal A, R_B from terminal B, R_C from terminal C, all meeting at one common point."""
    cx, cy = 160, 115
    g = [odot(40, 40), label(28, 40, "A", anchor="end"), ln(43.5, 40, cx, 40), zig(cx, 40, cx, cy, n=5),
         label(cx + 12, 75, "R_A", italic=True, anchor="start"),
         odot(40, 150), label(28, 150, "B", anchor="end"), ln(43.5, 150, 95, 150), zig(95, 150, cx, cy, n=5),
         label(112, 118, "R_B", italic=True, anchor="end"),
         zig(cx, cy, 225, 150, n=5), label(208, 118, "R_C", italic=True, anchor="start"), ln(225, 150, 225, 185),
         odot(40, 185), label(28, 185, "C", anchor="end"), ln(43.5, 185, 225, 185), dot(cx, cy)]
    save("q-gate2001-2-3", svg(270, 205, *g))


def q2_16():
    """Asymptotic log-magnitude plot: -40 dB/dec from 54 dB at w = 0.1 rad/s, -60 dB/dec from 2 rad/s,
    -40 dB/dec from 5 rad/s and -60 dB/dec from 25 rad/s."""
    ox, oy = 60, 230
    def x(w):
        return ox + 85 * math.log10(w / 0.1)
    k = 1.25  # px per dB
    pts = [(0.1, 54)]
    for w, s in [(2, -40), (5, -60), (25, -40), (60, -60)]:
        w0, d0 = pts[-1]
        pts.append((w, d0 + s * math.log10(w / w0)))
    y0 = 45
    P = [(x(w), y0 + (54 - d) * k) for w, d in pts]
    g = [arrowto(ox - 10, oy, 395, oy), arrowto(ox, oy + 10, ox, 12), label(ox - 8, 18, "dB", italic=True, anchor="end"),
         label(390, oy + 18, "rad/s", italic=True), poly(P, w=2), ln(ox - 4, y0, ox + 4, y0), label(ox - 8, y0, "54", anchor="end", size=12),
         label(ox, oy + 16, "0.1", size=12)]
    for (px, py), s in zip(P[1:4], ["2", "5", "25"]):
        g += [ln(px, py, px, oy, w=1.1), label(px, oy + 16, s, size=12)]
    for i, s in enumerate(["−40 dB/dec", "−60 dB/dec", "−40 dB/dec", "−60 dB/dec"]):
        (x1, y1), (x2, y2) = P[i], P[i + 1]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        g += [label(mx + 30, my - 34, s, anchor="start", size=12), arrowto(mx + 34, my - 28, mx + 3, my - 4, w=1.1)]
    save("q-gate2001-2-16", svg(420, 260, *g))


if __name__ == "__main__":
    q1_14()
    q2_3()
    q2_16()
