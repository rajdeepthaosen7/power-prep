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


def _curve(x0, y0, x1, y1, bend=0.55):
    """Rising saturation-type curve from (x0, y0) up to (x1, y1)."""
    cx, cy = x0 + (x1 - x0) * 0.08, y0 - (y0 - y1) * bend
    return path(f"M {x0} {y0} Q {cx:.1f} {cy:.1f} {x1} {y1}", w=1.7)


def q1_8():
    """Alternator magnetization curves: no-load and A from the origin; B from a separate point;
    C, rated-current upf curve and D all from the same point on the field-current axis."""
    ox, oy = 50, 230
    g = [arrowto(ox - 20, oy, 470, oy, size=8), arrowto(ox, oy + 10, ox, 30, size=8),
         label(250, 252, "Exciting current", size=13),
         _curve(ox, oy, 150, 100), label(110, 62, "No load", size=12), arrowto(110, 72, 96, 120, size=6),
         _curve(ox, oy, 150, 140, bend=0.45), label(110, 205, "A", size=13), arrowto(106, 194, 92, 181, size=5),
         _curve(165, oy, 215, 125, bend=0.6), label(225, 205, "B", size=13), arrowto(220, 194, 188, 165, size=5),
         _curve(290, oy, 315, 125, bend=0.65), label(262, 175, "C", size=13), arrowto(268, 165, 296, 160, size=5),
         _curve(290, oy, 395, 95, bend=0.6),
         label(395, 48, "Rated armature", size=12), label(395, 64, "current, unity pf", size=12), arrowto(380, 74, 360, 112, size=6),
         _curve(290, oy, 380, 125, bend=0.55), label(375, 205, "D", size=13), arrowto(368, 194, 330, 167, size=5)]
    save("q-gate2001-1-8", svg(480, 265, *g))


def q1_21():
    """4-to-1 MUX: inputs 3, 2, 1 tied to VCC, input 0 to ground; S1 = X, S0 = Y; output f."""
    bx, by, bw, bh = 150, 30, 140, 140
    g = [box(bx + bw / 2, by + bh / 2, bw, bh), label(bx + 80, by + 40, "4-to-1 MUX", size=13)]
    ys = {3: 50, 2: 80, 1: 110, 0: 140}
    for k, y in ys.items():
        g += [ln(bx - 30, y, bx, y), label(bx + 12, y, str(k), size=12)]
    g += [ln(bx - 30, 50, bx - 30, 110), ln(bx - 30, 80, bx - 70, 80), dot(bx - 30, 80), dot(bx - 70, 80),
          label(bx - 70, 62, "V_CC", size=13),
          ln(bx - 30, 140, bx - 30, 175), gnd(bx - 30, 175),
          ln(bx + bw, 100, bx + bw + 60, 100), dot(bx + bw + 60, 100), label(bx + bw + 70, 100, "f", italic=True, anchor="start"),
          label(bx + 80, by + bh - 14, "S_1", size=12), label(bx + 115, by + bh - 14, "S_0", size=12),
          ln(bx + 80, by + bh, bx + 80, by + bh + 35), dot(bx + 80, by + bh + 35), label(bx + 80, by + bh + 50, "x", italic=True),
          ln(bx + 115, by + bh, bx + 115, by + bh + 35), dot(bx + 115, by + bh + 35), label(bx + 115, by + bh + 50, "y", italic=True)]
    save("q-gate2001-1-21", svg(400, 235, *g))


if __name__ == "__main__":
    q1_14()
    q2_3()
    q2_16()
    q1_8()
    q1_21()
