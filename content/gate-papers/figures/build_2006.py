"""Figures of GATE EE 2006 (SVG). Run: python3 build_2006.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (gatehelp copy of the paper)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import (ln, poly, path, dot, odot, coil, label, zig, bumps, gnd, arrowto, box, diode, battery_v,  # noqa: E402
                     csrc, scr, cap_h, cap_v, npn)

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def q3():
    """Current source 1 at 0 deg across X-Y; across the same terminals R, L (2j) and C (-j) in series; arrow looking in."""
    yt, yb, xs, xb, xt = 30, 210, 50, 150, 240
    g = [ln(xs, yt, xt - 3.5, yt), ln(xs, yb, xt - 3.5, yb), ln(xs, yt, xs, 104), csrc(xs, 120, 16), ln(xs, 136, xs, yb),
         label(xs - 22, 120, "1∠0° A", anchor="end"), dot(xb, yt), dot(xb, yb),
         zig(xb, yt, xb, 85), label(xb + 12, 58, "R", italic=True, anchor="start"),
         coil(xb, 90, 145, turns=4, side=1), ln(xb, 85, xb, 90), label(xb + 18, 118, "Z_L", italic=True, anchor="start"),
         ln(xb, 145, xb, 155), cap_v(xb, 155, yb), label(xb + 18, 182, "Z_C", italic=True, anchor="start"),
         odot(xt, yt), odot(xt, yb), label(xt + 10, yt, "X", anchor="start"), label(xt + 10, yb, "Y", anchor="start"),
         arrowto(225, 120, 195, 120)]
    save("q-gate2006-3", svg(330, 230, '<g transform="translate(40,0)">', *g, "</g>"))


def q15():
    """Oscilloscope screen, 10 x 8 divisions. Upper trace: square wave 2 divisions high, changing level every 2
    divisions. Lower trace: triangular wave 3 divisions high with a period of 8 divisions."""
    c, x0, y0 = 26, 20, 15
    g = []
    for i in range(11):
        g.append(ln(x0 + i * c, y0, x0 + i * c, y0 + 8 * c, w=0.8))
    for j in range(9):
        g.append(ln(x0, y0 + j * c, x0 + 10 * c, y0 + j * c, w=0.8))
    P = lambda a, b: (x0 + a * c, y0 + b * c)  # noqa: E731
    sq = [P(0, 1), P(2, 1), P(2, 3), P(4, 3), P(4, 1), P(6, 1), P(6, 3), P(8, 3), P(8, 1), P(10, 1)]
    tri = [P(0, 7), P(4, 4), P(8, 7), P(10, 5)]
    g += [poly(sq, w=2.4), poly(tri, w=2.4)]
    save("q-gate2006-15", svg(300, 240, *g))


def q16():
    """Voltage: square wave, negative for the first half period and positive for the second. Current: triangular wave,
    rising during the negative half of the voltage and falling during the positive half."""
    x0, x1, h = 50, 330, 70
    g = []
    for yc, name in ((50, "v"), (150, "i")):
        g += [arrowto(x0, yc, x1 + 20, yc), label(x1 + 28, yc, "t", italic=True, anchor="start"),
              label(x0 - 10, yc, "0", size=12, anchor="end"), label(x0 - 30, yc, name, italic=True, anchor="end")]
    xs = [x0 + k * h for k in range(5)]
    sq = [(xs[0], 50), (xs[0], 72), (xs[1], 72), (xs[1], 28), (xs[2], 28), (xs[2], 72), (xs[3], 72), (xs[3], 28), (xs[4], 28), (xs[4], 50)]
    tri = [(xs[0], 178), (xs[1], 122), (xs[2], 178), (xs[3], 122), (xs[4], 178)]
    g += [poly(sq, w=2.2), poly(tri, w=2.2)]
    save("q-gate2006-16", svg(390, 195, *g))


def q18():
    """The four options, inverter output voltage V against frequency f (50 Hz marked):
    (A) a straight line from the origin; (B) a constant voltage; (C) starting at a non-zero voltage, rising along a curve
    to 50 Hz, then flat; (D) a straight line from the origin to 50 Hz, then flat."""
    g = []
    panels = {"A": (0, 0), "B": (1, 0), "C": (0, 1), "D": (1, 1)}
    for k, (i, j) in panels.items():
        ox, oy = 60 + i * 210, 100 + j * 120
        f50 = ox + 80
        g += [label(ox - 35, oy - 50, f"({k})"), arrowto(ox, oy + 12, ox, oy - 75), label(ox + 8, oy - 75, "V", italic=True, anchor="start"),
              arrowto(ox - 12, oy, ox + 150, oy), label(ox + 156, oy, "f", italic=True, anchor="start"),
              label(f50, oy + 14, "50", size=12)]
        if k == "A":
            g.append(poly([(ox, oy), (ox + 120, oy - 60)], w=2.2))
        elif k == "B":
            g.append(poly([(ox, oy - 45), (ox + 120, oy - 45)], w=2.2))
        elif k == "C":
            g.append(path(f"M {ox} {oy - 15} Q {ox + 50} {oy - 18} {f50} {oy - 50} L {ox + 130} {oy - 50}", w=2.2))
        else:
            g.append(poly([(ox, oy), (f50, oy - 50), (ox + 130, oy - 50)], w=2.2))
    save("q-gate2006-18", svg(440, 245, *g))


def q20():
    """Isolating transformer V_in to V; D1 in series to the load (L, then a resistor); D2 across the load as a
    freewheeling diode; load current i_L."""
    yt, yb = 40, 190
    g = [ln(20, yt, 90, yt), ln(90, yt, 90, 75), coil(90, 75, 155, turns=5, side=1), ln(90, 155, 90, yb), ln(20, yb, 90, yb),
         ln(108, 70, 108, 160, w=1.6), ln(114, 70, 114, 160, w=1.6),
         coil(132, 75, 155, turns=5, side=-1), ln(132, 75, 132, yt), ln(132, 155, 132, yb),
         arrowto(68, 150, 68, 85), label(62, 118, "V_in", italic=True, anchor="end"),
         arrowto(152, 150, 152, 85), label(158, 118, "V", italic=True, anchor="start"),
         ln(132, yt, 170, yt), diode(170, yt, 220, yt), label(195, yt - 20, "D_1", italic=True), ln(220, yt, 280, yt),
         dot(250, yt), arrowto(260, yt, 285, yt), label(272, yt - 14, "i_L", italic=True),
         ln(280, yt, 300, yt), bumps(300, yt, 350, n=4), label(325, yt - 18, "L", italic=True), ln(350, yt, 380, yt),
         ln(380, yt, 380, 85), box(380, 115, 18, 60), ln(380, 145, 380, yb), ln(132, yb, 380, yb), dot(250, yb),
         diode(250, yb, 250, yt), label(262, 115, "D_2", italic=True, anchor="start")]
    save("q-gate2006-20", svg(410, 210, *g))


def q60():
    """TTL NOT gate: Q1 with its emitter at the input V_i, base to +5 V through 4 k, collector to the base of Q2;
    Q2 collector to +5 V through 1.6 k, emitter to ground."""
    yr, x1, yb1 = 30, 110, 170
    g = [ln(x1, yr, 300, yr), odot(303.5, yr), label(312, yr, "+5 V", anchor="start"),
         zig(x1, yr, x1, 120), label(x1 - 12, 75, "4 kΩ", anchor="end"), ln(x1, 120, x1, yb1),
         ln(x1 - 14, yb1, x1 + 14, yb1, w=2.2),
         ln(x1 - 6, yb1, x1 - 20, yb1 + 14), arrowto(x1 - 8, yb1 + 2, x1 - 17, yb1 + 11, size=8), ln(x1 - 20, yb1 + 14, 40, yb1 + 14),
         odot(36.5, yb1 + 14), label(28, yb1 + 14, "V_i", italic=True, anchor="end"),
         ln(x1 + 6, yb1, x1 + 20, yb1 + 14), label(x1 + 4, yb1 + 26, "Q_1", italic=True)]
    t, p = npn(220, yb1 + 14)
    g += [t, ln(x1 + 20, yb1 + 14, *p["b"]), ln(236, yr, 236, 60), zig(236, 60, 236, 125), label(248, 92, "1.6 kΩ", anchor="start"),
          ln(236, 125, *p["c"]), ln(*p["e"], 236, 230), gnd(236, 230), label(250, yb1 + 6, "Q_2", italic=True, anchor="start")]
    save("q-gate2006-60", svg(360, 260, *g))


def q65():
    """Single-pulse PWM: +V for a pulse of width 2d centred at pi/2, -V for width 2d centred at 3 pi/2."""
    ox, oy, s, V = 50, 110, 60, 50      # s px per pi/2
    X = lambda a: ox + a * s  # noqa: E731
    w = 0.8 * s                          # 2d = 144 degrees is 0.8 of pi/2 * 2 ... sketch only
    g = [arrowto(ox, oy + V + 20, ox, oy - V - 25), arrowto(ox - 10, oy, X(4) + 30, oy), label(X(4) + 38, oy, "ωt", italic=True, anchor="start"),
         label(ox - 8, oy - V, "V", italic=True, anchor="end"), label(ox - 8, oy + V, "−V", italic=True, anchor="end"),
         ln(ox - 4, oy - V, ox + 4, oy - V), ln(ox - 4, oy + V, ox + 4, oy + V)]
    a1, a2 = X(1) - w, X(1) + w
    b1, b2 = X(3) - w, X(3) + w
    g += [poly([(a1, oy), (a1, oy - V), (a2, oy - V), (a2, oy)], w=2.2), ln(X(1), oy, X(1), oy - V, w=1),
          poly([(b1, oy), (b1, oy + V), (b2, oy + V), (b2, oy)], w=2.2), ln(X(3), oy, X(3), oy + V, w=1),
          label(X(1), oy + 14, "π/2", italic=True, size=12), label(X(2) + 6, oy + 14, "π", italic=True, size=12),
          label(X(3), oy - 14, "3π/2", italic=True, size=12), label(X(4) + 8, oy + 14, "2π", italic=True, size=12),
          arrowto(X(1), oy - V - 14, a1, oy - V - 14), arrowto(X(1), oy - V - 14, a2, oy - V - 14), label(X(1), oy - V - 27, "2d", italic=True),
          ln(a1, oy - V - 20, a1, oy - V - 8), ln(a2, oy - V - 20, a2, oy - V - 8),
          arrowto(X(3), oy + V + 14, b1, oy + V + 14), arrowto(X(3), oy + V + 14, b2, oy + V + 14), label(X(3), oy + V + 27, "2d", italic=True),
          ln(b1, oy + V + 8, b1, oy + V + 20), ln(b2, oy + V + 8, b2, oy + V + 20)]
    save("q-gate2006-65", svg(360, 220, *g))


def q67():
    """100 V source; two 50 ohm resistors from the positive rail to the anodes of Th1 and Th2; C between the anodes;
    the thyristor cathodes go to the negative rail."""
    yt, yb, xb, x1, x2 = 30, 220, 40, 150, 260
    g = [battery_v(xb, yt, yb), label(xb - 18, 125, "100 V", anchor="end"), ln(xb, yt, x2, yt), ln(xb, yb, x2, yb),
         dot(x1, yt), zig(x1, yt, x1, 110), label(x1 + 12, 70, "50 Ω", anchor="start"), dot(x1, 125), ln(x1, 110, x1, 145),
         zig(x2, yt, x2, 110), label(x2 + 12, 70, "50 Ω", anchor="start"), dot(x2, 125), ln(x2, 110, x2, 145),
         cap_h(x1, x2, 125), label(205, 145, "C", italic=True),
         scr(x1, 145, x1, yb, size=12), label(x1 + 14, 183, "Th_1", anchor="start"), dot(x1, yb),
         scr(x2, 145, x2, yb, size=12), label(x2 + 14, 183, "Th_2", anchor="start")]
    save("q-gate2006-67", svg(350, 240, '<g transform="translate(40,0)">', *g, "</g>"))


def q70():
    """100 V source; SCR in the top line; load: 20 ohm in series with 0.5 H, in parallel with 5 k."""
    yt, yb, xb, x1, x2 = 30, 230, 40, 170, 260
    g = [battery_v(xb, yt, yb), label(xb - 18, 130, "100 V", anchor="end"), ln(xb, yt, 90, yt), scr(90, yt, 140, yt, size=12),
         ln(140, yt, x2, yt), ln(xb, yb, x2, yb), dot(x1, yt), dot(x1, yb),
         zig(x1, yt, x1, 120), label(x1 - 12, 75, "20 Ω", anchor="end"), coil(x1, 120, 190, turns=4, side=-1), ln(x1, 190, x1, yb),
         label(x1 - 20, 155, "0.5 H", anchor="end"), zig(x2, yt, x2, yb), label(x2 + 12, 130, "5 kΩ", anchor="start")]
    save("q-gate2006-70", svg(360, 250, '<g transform="translate(40,0)">', *g, "</g>"))


if __name__ == "__main__":
    for f in [q3, q15, q16, q18, q20, q60, q65, q67, q70]:
        f()
