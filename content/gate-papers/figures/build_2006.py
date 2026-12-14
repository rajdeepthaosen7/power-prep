"""Figures of GATE EE 2006 (SVG). Run: python3 build_2006.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (gatehelp copy of the paper)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import (ln, poly, path, dot, odot, coil, label, zig, bumps, gnd, arrowto, box, diode, battery_v,  # noqa: E402
                     csrc, vsrc, scr, cap_h, cap_v, npn, opamp)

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


# ---------------- Figures added Dec 2026 (questions that were left out before) ----------------

def axes(ox, oy, left, right, up, down, xl="", yl="", w=1.3):
    """Axes crossing at (ox, oy): x from ox-left to ox+right (arrow), y from oy+down to oy-up (arrow)."""
    g = [arrowto(ox - left, oy, ox + right, oy, w=w), arrowto(ox, oy + down, ox, oy - up, w=w)]
    if xl:
        g.append(label(ox + right + 6, oy, xl, italic=True, size=12, anchor="start"))
    if yl:
        g.append(label(ox + 6, oy - up - 2, yl, italic=True, size=12, anchor="start"))
    return g


def wave(f, x0, x1, n=80):
    """Points of y = f(x) for x from x0 to x1."""
    return [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]


def tag(x, y, k):
    return label(x, y, f"({k})")


def q4():
    """Three-limbed core with a winding on each limb (R, Y, B); all the winding tops joined to one line and all the
    bottoms to another, so the three windings are in parallel."""
    g = [box(180, 120, 240, 110, w_=2), box(128, 120, 66, 54), box(232, 120, 66, 54)]
    for x, name in ((60, "R"), (180, "Y"), (300, "B")):
        g += [box(x, 120, 22, 40), ln(x - 11, 108, x + 11, 108, w=1), ln(x - 11, 116, x + 11, 116, w=1),
              ln(x - 11, 124, x + 11, 124, w=1), ln(x - 11, 132, x + 11, 132, w=1),
              ln(x - 8, 100, x - 8, 30), ln(x + 8, 140, x + 8, 210), dot(x - 8, 30), dot(x + 8, 210),
              label(x, 16, name)]
    g += [ln(30, 30, 330, 30), ln(30, 210, 330, 210), dot(30, 30), dot(330, 30), dot(30, 210), dot(330, 210)]
    save("q-gate2006-4", svg(360, 230, *g))


def q17():
    """10 V source with 1 ohm to node A; D1 from A to ground; D2 from A to B with 1 ohm across it; at B: 1 ohm to
    ground, D3 from ground up to B, and a 5 A source pushing current up into B."""
    yt, yb, xa, xb = 70, 200, 150, 260
    g = [battery_v(40, yt, yb), label(56, 175, "10 V", anchor="start"), ln(40, yt, 60, yt), zig(60, yt, 130, yt),
         label(95, yt - 18, "1 Ω"), ln(130, yt, xa, yt), dot(xa, yt), label(xa - 4, yt - 12, "A", size=12, anchor="end"),
         diode(xa, yt, xa, yb), label(xa + 12, 150, "D_1", anchor="start"),
         diode(xa, yt, xb, yt), label(205, yt + 18, "D_2"),
         ln(xa, yt, xa, 30), zig(xa, 30, xb, 30), label(205, 14, "1 Ω"), ln(xb, 30, xb, yt),
         dot(xb, yt), label(xb + 4, yt - 12, "B", size=12, anchor="start"), ln(xb, yt, 420, yt),
         zig(xb, yt, xb, yb), label(xb + 12, 135, "1 Ω", anchor="start"),
         diode(340, yb, 340, yt), label(352, 160, "D_3", anchor="start"),
         ln(420, yt, 420, 120), csrc(420, 135, 15), ln(420, 150, 420, yb), label(440, 135, "5 A", anchor="start"),
         ln(40, yb, 420, yb), dot(xa, yb), dot(xb, yb), dot(340, yb), dot(340, yt)]
    save("q-gate2006-17", svg(480, 220, *g))


def q19():
    """Top: the clamper. V_in in series with C to node X; X goes to the op-amp's inverting input and up to the top
    line; the non-inverting input is grounded; a diode from the op-amp output P (anode) up to the top line; R_L from
    the top line to ground; supplies +12 V and -12 V. Top right: the input, a sine wave.
    Below, the four options for the voltage at P: (A) the sine shifted up so that its lowest point touches 0;
    (B) the sine shifted down so that its highest point touches 0; (C) +12 V with short dips to -0.7 V;
    (D) -12 V with short pulses up to +0.7 V."""
    g = [vsrc(40, 160, 14), ln(40, 146, 40, 115), ln(40, 174, 40, 200), gnd(40, 200),
         label(22, 160, "V_in", italic=True, anchor="end"),
         ln(40, 115, 95, 115), cap_h(95, 125, 115), label(110, 135, "C", italic=True), ln(125, 115, 170, 115),
         dot(150, 115), ln(150, 115, 150, 60), ln(150, 60, 330, 60)]
    t, p = opamp(170, 130, w=70, h=60)
    g += [t, ln(p["non"][0], p["non"][1], 160, 145), ln(160, 145, 160, 200), ln(40, 200, 330, 200), dot(160, 200),
          ln(205, 115, 205, 92), label(210, 88, "+12 V", size=12, anchor="start"),
          ln(205, 145, 205, 168), label(210, 172, "−12 V", size=12, anchor="start"),
          ln(240, 130, 270, 130), dot(270, 130), odot(286, 146, 8), label(286, 146, "P", size=11),
          diode(270, 130, 270, 60), dot(270, 60), zig(330, 60, 330, 200), label(342, 130, "R_L", italic=True, anchor="start")]
    ox, oy = 400, 130
    g += axes(ox, oy, 8, 140, 55, 45, "t", "V_in")
    g.append(poly(wave(lambda x: oy - 35 * math.sin((x - ox) / 20), ox, ox + 125)))
    # options
    for k, (cx, cy) in {"A": (60, 300), "B": (330, 300), "C": (60, 420), "D": (330, 420)}.items():
        g.append(tag(cx - 40, cy - 30, k) if k in "AB" else tag(cx - 55, cy - 62, k))
        if k == "A":
            g += axes(cx, cy, 8, 190, 70, 15, "t")
            g.append(poly(wave(lambda x: cy - 30 - 30 * math.sin((x - cx) / 20), cx, cx + 170)))
        elif k == "B":
            g += axes(cx, cy - 55, 8, 190, 15, 70, "t")
            g.append(poly(wave(lambda x: cy - 25 - 30 * math.sin((x - cx) / 20), cx, cx + 170)))
        elif k == "C":
            hi, lo = cy - 45, cy + 8
            g += axes(cx, cy, 8, 190, 60, 25, "t")
            pts = [(cx, hi)]
            for x in (cx + 45, cx + 150):
                pts += [(x, hi), (x, lo), (x + 12, lo), (x + 12, hi)]
            pts.append((cx + 185, hi))
            g += [poly(pts, w=2), label(cx - 6, hi, "12 V", size=11, anchor="end"), label(cx - 6, lo + 2, "−0.7 V", size=11, anchor="end")]
        else:
            hi, lo = cy - 8, cy + 40
            g += axes(cx, cy, 8, 190, 30, 55, "t")
            pts = [(cx, lo)]
            for x in (cx + 70, cx + 165):
                pts += [(x, lo), (x, hi), (x + 12, hi), (x + 12, lo)]
            pts.append((cx + 185, lo))
            g += [poly(pts, w=2), label(cx - 6, hi - 2, "0.7 V", size=11, anchor="end"), label(cx - 6, lo, "−12 V", size=11, anchor="end")]
    save("q-gate2006-19", svg(600, 480, '<g transform="translate(35,0)">', *g, "</g>"))


def q28():
    """Input terminals; R_i in the top line to the + terminal of v_i (left open, v_i measured across it); a dependent
    source A v_i (+ at the top) in series with R_o feeds the output terminals."""
    yt, yb = 40, 170
    g = [odot(20, yt), odot(20, yb), ln(23.5, yt, 50, yt), zig(50, yt, 130, yt), label(90, yt - 18, "R_i", italic=True),
         ln(130, yt, 160, yt), dot(160, yt), label(160, yt + 16, "+", size=14), label(160, 105, "v_i", italic=True),
         label(160, yb - 16, "−", size=14), ln(23.5, yb, 330, yb), dot(160, yb),
         ln(230, yt, 230, 85), poly([(230, 85), (246, 105), (230, 125), (214, 105)], close=True, w=1.5),
         label(230, 97, "+", size=11), label(230, 113, "−", size=11), ln(230, 125, 230, yb),
         label(254, 105, "Av_i", italic=True, anchor="start"),
         ln(230, yt, 250, yt), zig(250, yt, 310, yt), label(280, yt - 18, "R_o", italic=True), ln(310, yt, 330, yt),
         odot(333.5, yt), odot(333.5, yb)]
    save("q-gate2006-28", svg(360, 190, *g))


def q29():
    """I (up) with L1 above it on the left; R1 then R2 along the top; after R1, C1 over L2 to the bottom line; after
    R2, L3 over R3 to the bottom; then C2 to the bottom; then V (+ at the top) to the bottom."""
    yt, yb = 30, 210
    xa, xb, xc, xd = 160, 260, 340, 420
    g = [ln(40, yt, 40, 40), coil(40, 40, 100, turns=4, side=-1), label(56, 75, "L_1", anchor="start"), ln(40, 100, 40, 125),
         csrc(40, 140, 15), label(30, 168, "I", italic=True, anchor="end"), ln(40, 155, 40, yb),
         zig(40, yt, xa, yt), label(100, yt - 16, "R_1"), zig(xa, yt, xb, yt), label(210, yt - 16, "R_2"),
         ln(xb, yt, xd, yt), ln(40, yb, xd, yb),
         dot(xa, yt), cap_v(xa, yt, 100), label(xa + 16, 65, "C_1", anchor="start"), coil(xa, 100, 170, turns=4, side=1),
         ln(xa, 170, xa, yb), label(xa + 18, 140, "L_2", anchor="start"), dot(xa, yb),
         dot(xb, yt), coil(xb, yt, 110, turns=4, side=1), label(xb + 18, 70, "L_3", anchor="start"), zig(xb, 110, xb, yb),
         label(xb + 12, 165, "R_3", anchor="start"), dot(xb, yb),
         dot(xc, yt), cap_v(xc, yt, yb), label(xc + 16, 120, "C_2", anchor="start"), dot(xc, yb),
         ln(xd, yt, xd, 106), f'<circle cx="{xd}" cy="120" r="14" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         label(xd, 113, "+", size=11), label(xd, 128, "−", size=11), ln(xd, 134, xd, yb),
         label(xd + 22, 120, "V", italic=True, anchor="start")]
    save("q-gate2006-29", svg(460, 230, *g))


def q30():
    """Port 1 (left): the top line from terminal 1 stops short (open); port 2 (right): its top terminal is joined
    straight down to the common bottom line (short)."""
    yt, yb = 50, 170
    g = [dot(30, yt), ln(30, yt, 160, yt), dot(400, 70), ln(400, 70, 250, 70), ln(250, 70, 250, yb), ln(30, yb, 400, yb),
         dot(30, yb), dot(400, yb), arrowto(70, 22, 110, 22), label(55, 22, "I_1", italic=True, anchor="end"),
         arrowto(370, 22, 330, 22), label(385, 22, "I_2", italic=True, anchor="start"),
         label(30, 70, "+", size=12), label(30, 110, "V_1", italic=True), label(30, 150, "−", size=12),
         label(400, 90, "+", size=12), label(400, 120, "V_2", italic=True), label(400, 150, "−", size=12)]
    save("q-gate2006-30", svg(430, 190, *g))


def q32():
    """Top left: the circuit. Left branch: R (current I) above the source V1. Middle branch: R, L and C in series.
    V2 is measured across the middle branch; V1 across the source; V_C across C.
    Then the four phasor options: (A) I, V2 and V1 all along one horizontal line, V_C straight down;
    (B) and (C) triangles of phasors with V_C slanting; (D) V1 and V2 straight up, I horizontal, V_C straight down."""
    yt, yb = 20, 230
    g = [ln(40, yt, 220, yt), ln(40, yb, 220, yb), zig(40, yt, 40, 90), arrowto(48, 40, 48, 26, size=5),
         label(54, 34, "I", italic=True, anchor="start"), ln(40, 90, 40, 160), dot(40, 110), ln(40, 110, 85, 110),
         vsrc(40, 175, 14), ln(40, 189, 40, yb), arrowto(85, yb, 85, 113), label(92, 170, "V_1", italic=True, anchor="start"),
         dot(140, yt), zig(140, yt, 140, 80), coil(140, 80, 145, turns=4, side=1),
         ln(140, 145, 140, 170), dot(140, 160), ln(140, 160, 185, 160), cap_v(140, 170, yb),
         arrowto(185, yb, 185, 163), label(160, 205, "V_C", italic=True, anchor="start"),
         arrowto(215, yb, 215, 24), label(222, 125, "V_2", italic=True, anchor="start")]
    # options
    def ph(x1, y1, x2, y2, name, dx=0, dy=-12):
        return [arrowto(x1, y1, x2, y2, w=1.6, size=7), label((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, name, italic=True, size=12)]
    ox, oy = 300, 40
    g.append(tag(ox - 25, oy, "A"))
    g += ph(ox, oy, ox + 60, oy, "I") + ph(ox + 60, oy, ox + 120, oy, "V_2") + ph(ox + 120, oy, ox + 180, oy, "V_1")
    g += ph(ox, oy, ox, oy + 45, "V_C", dx=14, dy=10)
    ox, oy = 330, 200
    g.append(tag(ox - 55, oy - 30, "B"))
    g += ph(ox, oy, ox + 70, oy, "V_1", dx=10, dy=12) + ph(ox, oy, ox + 40, oy - 60, "V_2", dx=-12) + ph(ox + 70, oy, ox + 50, oy - 55, "I", dx=14)
    g += ph(ox, oy, ox - 35, oy + 50, "V_C", dx=-14, dy=0)
    ox, oy = 330, 310
    g.append(tag(ox - 75, oy + 10, "C"))
    g += ph(ox, oy, ox + 75, oy, "V_1") + ph(ox, oy, ox + 40, oy + 60, "V_2", dx=-12, dy=0) + ph(ox + 40, oy + 60, ox + 75, oy, "I", dx=14, dy=6)
    g += ph(ox, oy, ox - 40, oy - 50, "V_C", dx=-16, dy=0)
    ox, oy = 470, 300
    g.append(tag(ox - 25, oy - 40, "D"))
    g += ph(ox, oy, ox, oy - 60, "V_2", dx=14, dy=10) + ph(ox, oy - 60, ox, oy - 100, "V_1", dx=14, dy=-6)
    g += ph(ox, oy, ox + 60, oy, "I", dy=12) + ph(ox, oy, ox, oy + 50, "V_C", dx=14, dy=10)
    save("q-gate2006-32", svg(560, 380, *g))


def q48():
    """The four Bode magnitude options, |H| in dB against log(omega), axis marks -1 to +3 and 20, 40, -20, -40 dB:
    (A) flat at -20 dB up to 0, rising to 0 dB at +1, flat to +2, then falling steeply;
    (B) flat at +20 dB up to 0, falling to 0 dB at +1, flat to +2, then falling steeply;
    (C) flat at +20 dB up to 0, falling to 0 dB at +1, flat to +2, then rising steeply;
    (D) 0 dB up to 0, falling to -20 dB at +1, flat to +2, then rising steeply."""
    g = []
    d, v = 40, 0.9   # px per decade, px per dB
    for k, (cx, cy) in {"A": (70, 80), "B": (330, 80), "C": (70, 230), "D": (330, 230)}.items():
        X = lambda L: cx + L * d  # noqa: E731
        Y = lambda dB: cy - dB * v  # noqa: E731
        g += [tag(cx - 55, cy - 50, k), arrowto(cx - 45, cy, X(3) + 25, cy), arrowto(cx, cy + 45, cx, cy - 50),
              label(X(3) + 28, cy, "log ω", size=11, anchor="start"), label(cx + 6, cy - 50, "|H| dB", size=11, anchor="start")]
        for L in (-1, 1, 2, 3):
            g += [ln(X(L), cy - 3, X(L), cy + 3), label(X(L), cy + 12, f"{L:+d}" if L > 0 else "−1", size=10)]
        for dB in (20, 40, -20, -40):
            g += [ln(cx - 3, Y(dB), cx + 3, Y(dB)), label(cx - 6, Y(dB), str(dB).replace("-", "−"), size=10, anchor="end")]
        pts = {"A": [(-1, -20), (0, -20), (1, 0), (2, 0), (2.9, -36)],
               "B": [(-1, 20), (0, 20), (1, 0), (2, 0), (2.9, -36)],
               "C": [(-1, 20), (0, 20), (1, 0), (2, 0), (2.7, 32)],
               "D": [(-1, 0), (0, 0), (1, -20), (2, -20), (2.7, 8)]}[k]
        g.append(poly([(X(a), Y(b)) for a, b in pts], w=2.2))
    save("q-gate2006-48", svg(560, 300, *g))


def q49():
    """The four root locus options on the s-plane (poles x, zeros o):
    (A) and (B): poles at -2, -1 and +2, zero at +1; branches on the real axis between -2 and -1 that break away and
    go straight up and down (asymptotes at +/-90 deg), and a branch from +2 to +1. (A) also draws arrows on the real
    axis left of -2, between -1 and 0 and right of +2; (B) has no locus there.
    (C) and (D): zero at -1, poles at -2, +1 and +2; the branches break away between +1 and +2 and go up and down
    ((C) and (D) differ only in the arrows on the real axis)."""
    g = []
    u = 34
    for k, (cx, cy) in {"A": (150, 70), "B": (430, 70), "C": (150, 220), "D": (430, 220)}.items():
        X = lambda s: cx + s * u  # noqa: E731
        g += [tag(cx - 135, cy - 45, k), arrowto(X(-3.4), cy, X(3.3), cy), label(X(3.3) + 8, cy, "σ", italic=True, anchor="start"),
              arrowto(cx, cy + 55, cx, cy - 60), label(cx + 6, cy - 58, "jω", italic=True, size=12, anchor="start")]
        for s in (-2, -1, 1, 2):
            g.append(label(X(s), cy + 14, f"{s:+d}".replace("-", "−"), size=10))
        def cross(s):
            x = X(s)
            return [ln(x - 5, cy - 5, x + 5, cy + 5, w=1.8), ln(x - 5, cy + 5, x + 5, cy - 5, w=1.8)]
        def zero(s):
            return [f'<circle cx="{X(s):.1f}" cy="{cy}" r="5" fill="none" stroke="currentColor" stroke-width="1.8"/>']
        if k in "AB":
            g += cross(-2) + cross(-1) + cross(2) + zero(1)
            g += [ln(X(-2), cy, X(-1), cy, w=2.4), ln(X(1), cy, X(2), cy, w=2.4),
                  arrowto(X(2), cy - 0, X(1.45), cy, w=2, size=7),
                  path(f"M {X(-1.5)} {cy} Q {X(-1.5) - 8} {cy - 20} {X(-1.5)} {cy - 50}", w=2.2),
                  path(f"M {X(-1.5)} {cy} Q {X(-1.5) - 8} {cy + 20} {X(-1.5)} {cy + 50}", w=2.2),
                  arrowto(X(-1.5) - 4, cy - 30, X(-1.5) - 2, cy - 42, size=6), arrowto(X(-1.5) - 4, cy + 30, X(-1.5) - 2, cy + 42, size=6)]
            if k == "A":
                g += [arrowto(X(-3.2), cy, X(-2.5), cy, w=2, size=7), arrowto(X(-0.2), cy, X(-0.7), cy, w=2, size=7),
                      arrowto(X(3.0), cy, X(2.4), cy, w=2, size=7)]
        else:
            g += cross(-2) + zero(-1) + cross(1) + cross(2)
            g += [ln(X(-2), cy, X(-1), cy, w=2.4), arrowto(X(-2), cy, X(-1.4), cy, w=2, size=7),
                  ln(X(1), cy, X(2), cy, w=2.4), arrowto(X(2), cy, X(1.6), cy, w=2, size=7),
                  arrowto(X(3.0), cy, X(2.4), cy, w=2, size=7) if k == "C" else arrowto(X(1.3), cy, X(1.15), cy, w=2, size=7),
                  path(f"M {X(1.5)} {cy} Q {X(1.5) + 8} {cy - 20} {X(1.5)} {cy - 50}", w=2.2),
                  path(f"M {X(1.5)} {cy} Q {X(1.5) + 8} {cy + 20} {X(1.5)} {cy + 50}", w=2.2)]
    save("q-gate2006-49", svg(580, 290, *g))


def q52():
    """Four Nyquist plots (Im against Re), each ending at the origin at omega = infinity, with -1 marked:
    (1) comes up from below and crosses the negative real axis between -1 and 0, then curls into the origin
    (does not go round -1); (2) comes down from above, goes round -1 and into the origin;
    (3) comes up from below-left, crosses the negative real axis to the left of -1, then curls over into the origin;
    (4) like (3), crossing the negative real axis to the left of -1, then dipping below the axis near -1 before
    reaching the origin."""
    g = []
    u = 40
    for k, (cx, cy) in {"1": (110, 80), "2": (330, 80), "3": (110, 230), "4": (330, 230)}.items():
        g += [label(cx - 90, cy - 55, f"({k})"), arrowto(cx - 85, cy, cx + 85, cy), label(cx + 90, cy, "Re", size=11, anchor="start"),
              arrowto(cx, cy + 60, cx, cy - 60), label(cx + 5, cy - 62, "Im", size=11, anchor="start"),
              dot(cx - u, cy, 2.5), label(cx - u, cy + 12, "−1", size=10), label(cx + 26, cy - 9, "ω=∞", size=9)]
        if k == "1":
            g += [path(f"M {cx - 25} {cy + 45} C {cx - 25} {cy + 10} {cx - 22} {cy - 25} {cx - 2} {cy - 18} "
                       f"C {cx + 12} {cy - 12} {cx + 6} {cy} {cx} {cy}", w=2), arrowto(cx - 22, cy + 30, cx - 24, cy + 40, size=6)]
        elif k == "2":
            g += [path(f"M {cx + 2} {cy - 55} C {cx - 40} {cy - 40} {cx - 75} {cy + 10} {cx - 45} {cy + 18} "
                       f"C {cx - 20} {cy + 24} {cx - 10} {cy + 4} {cx} {cy}", w=2), arrowto(cx - 20, cy - 42, cx - 12, cy - 48, size=6)]
        elif k == "3":
            g += [path(f"M {cx - 30} {cy + 55} C {cx - 70} {cy + 20} {cx - 70} {cy - 30} {cx - 30} {cy - 28} "
                       f"C {cx - 8} {cy - 26} {cx + 4} {cy - 10} {cx} {cy}", w=2), arrowto(cx - 40, cy + 47, cx - 32, cy + 53, size=6)]
        else:
            g += [path(f"M {cx - 22} {cy + 55} C {cx - 70} {cy + 20} {cx - 72} {cy - 30} {cx - 40} {cy - 26} "
                       f"C {cx - 14} {cy - 22} {cx - 30} {cy + 12} {cx - 14} {cy + 8} C {cx - 6} {cy + 6} {cx - 2} {cy + 2} {cx} {cy}", w=2),
                  arrowto(cx - 32, cy + 47, cx - 24, cy + 53, size=6)]
    save("q-gate2006-52", svg(440, 300, *g))


def q57():
    """Top: the circuit. V_i in, D1 (anode at V_i) to the output line V_o; from V_o: 2 ohm in series with a 10 V cell
    (+ at the top) to the bottom line; D2 with its anode on a 5 V cell (+ at the top) and its cathode at V_o;
    R_L = infinity. Below, the four options for V_o against V_i: (A) flat at 10 V up to V_i = 10, then rising with
    slope 1; (B) flat at 5 V up to 5, then rising; (C) flat at 5 V up to 5, rising, then flat at 10 V from 10;
    (D) a line through the origin up to 10 V at V_i = 10, then flat at 10 V."""
    yt, yb = 30, 180
    g = [ln(20, yt, 60, yt), diode(60, yt, 110, yt), label(85, yt - 18, "D_1"), ln(110, yt, 330, yt), ln(20, yb, 330, yb),
         odot(20, yt), odot(20, yb), arrowto(32, yb - 10, 32, yt + 12), label(40, 105, "V_i", italic=True, anchor="start"),
         dot(150, yt), zig(150, yt, 150, 100), label(162, 70, "2 Ω", anchor="start"), battery_v(150, 100, yb),
         label(165, 140, "10 V", anchor="start"), dot(230, yt), diode(230, 110, 230, yt), label(244, 70, "D_2", anchor="start"),
         battery_v(230, 110, yb), label(245, 150, "5 V", anchor="start"), arrowto(290, yb - 10, 290, yt + 12),
         label(296, 105, "V_o", italic=True, anchor="start"), zig(330, yt, 330, yb), label(342, 105, "R_L = ∞", anchor="start"),
         dot(150, yb), dot(230, yb)]
    u = 7
    for k, (cx, cy) in {"A": (80, 330), "B": (320, 330), "C": (80, 480), "D": (320, 480)}.items():
        X = lambda v: cx + v * u  # noqa: E731
        Y = lambda v: cy - v * u  # noqa: E731
        g += [tag(cx - 60, cy - 70, k)] + axes(cx, cy, 45, 140, 110, 25 if k == "D" else 10, "V_i", "V_o")
        pts = {"A": [(-6, 10), (10, 10), (15, 15)], "B": [(-6, 5), (5, 5), (12, 12)],
               "C": [(-6, 5), (5, 5), (10, 10), (17, 10)], "D": [(-4, -4), (10, 10), (17, 10)]}[k]
        g.append(poly([(X(a), Y(b)) for a, b in pts], w=2.2))
        for v in sorted({b for a, b in pts if b > 0 and b in (5, 10)}):
            g.append(label(cx + 6, Y(v) - 9, str(v), size=10, anchor="start"))
            g.append(label(X(v), cy + 12, str(v), size=10))
    save("q-gate2006-57", svg(520, 510, *g))


def q58():
    """V_i through 15 k to the base of transistor Q; 100 k from the base to -12 V; collector through 2.2 k to +12 V;
    emitter to ground."""
    t, p = npn(200, 140)
    bx, by = p["b"]
    g = [t, odot(36.5, by), label(28, by, "V_i", italic=True, anchor="end"), ln(40, by, 70, by), zig(70, by, 150, by),
         label(110, by - 18, "15 kΩ"), ln(150, by, bx, by), dot(160, by), zig(160, by, 160, 230), label(150, 200, "100 kΩ", anchor="end"),
         ln(160, 230, 160, 240), dot(160, 243), label(170, 245, "−12 V", anchor="start"),
         ln(*p["c"], p["c"][0], 100), zig(p["c"][0], 100, p["c"][0], 40), label(p["c"][0] + 12, 70, "2.2 kΩ", anchor="start"),
         ln(p["c"][0], 40, p["c"][0], 25), dot(p["c"][0], 22), label(p["c"][0] + 10, 22, "+12 V", anchor="start"),
         ln(*p["e"], p["e"][0], 185), gnd(p["e"][0], 185), label(p["e"][0] + 12, 140, "Q", anchor="start")]
    save("q-gate2006-58", svg(350, 260, '<g transform="translate(25,0)">', *g, "</g>"))


def q59():
    """Top: the oscillator. C from the inverting input to ground. Between the output and the inverting input: R1 with a
    diode, and R2 with a diode facing the other way. P is the non-inverting input, with 10 k to ground; between the
    output and P: 2 k with a diode that conducts when the output is negative (current from P to the output), and 10 k
    with a diode that conducts when the output is positive (current from the output to P). Supplies +/-12 V.
    Below, the four options for the voltage at P: (A) a square wave between +6 V and -10 V; (B) a square wave between
    +10 V and -6 V; (C) a wave of rising and falling exponential curves between +6 V and -10 V; (D) the same curves
    between +10 V and -6 V."""
    t, p = opamp(150, 110, w=70, h=60)
    xi, yi = p["inv"]
    xn, yn = p["non"]
    xo = 300
    g = [t, ln(220, 110, xo + 20, 110), dot(xo, 110), ln(xo, 30, xo, 190),
         ln(120, yi, xi, yi), ln(120, 30, 120, yi), dot(120, yi), cap_v(70, yi, 140), ln(70, yi, 120, yi), gnd(70, 140),
         label(54, 118, "C", italic=True, anchor="end"),
         ln(120, 30, 170, 30), zig(170, 30, 230, 30), label(200, 14, "R_1", italic=True), diode(xo, 30, 240, 30), ln(230, 30, 240, 30),
         ln(140, 60, 140, 30), dot(140, 30), ln(140, 60, 170, 60), zig(170, 60, 230, 60), label(200, 46, "R_2", italic=True),
         diode(240, 60, xo, 60), ln(230, 60, 240, 60),
         ln(xn, yn, 120, yn), ln(120, yn, 120, 190), dot(120, 160), odot(98, 176, 8), label(98, 176, "P", size=11),
         zig(120, 190, 120, 250), gnd(120, 250), label(132, 225, "10 kΩ", anchor="start"),
         ln(120, 160, 170, 160), zig(170, 160, 230, 160), label(200, 146, "2 kΩ"), diode(240, 160, xo, 160), ln(230, 160, 240, 160),
         ln(150, 160, 150, 190), ln(150, 190, 170, 190), zig(170, 190, 230, 190), label(200, 206, "10 kΩ"), diode(xo, 190, 240, 190),
         ln(230, 190, 240, 190), ln(120, 190, 150, 190), dot(xo, 160), dot(xo, 190)]
    for k, (cx, cy) in {"A": (60, 330), "B": (320, 330), "C": (60, 470), "D": (320, 470)}.items():
        hi, lo = (6, -10) if k in "AC" else (10, -6)
        Y = lambda v: cy - v * 4  # noqa: E731
        g += [tag(cx - 45, cy - 45, k)] + axes(cx, cy, 8, 190, 55, 55, "t")
        g += [label(cx - 6, Y(hi), str(hi), size=10, anchor="end"), label(cx - 6, Y(lo), str(lo).replace("-", "−"), size=10, anchor="end")]
        if k in "AB":
            pts, x, up = [(cx, Y(hi))], cx, True
            for _ in range(4):
                x += 42
                pts += [(x, Y(hi if up else lo)), (x, Y(lo if up else hi))]
                up = not up
            g.append(poly(pts + [(cx + 180, pts[-1][1])], w=2))
        else:
            pts, x, v, up = [], cx, lo, True
            for _ in range(4):
                a, b = (lo, hi) if up else (hi, lo)
                pts += [(x + 42 * i / 20, Y(b + (a - b) * math.exp(-1.4 * i / 20) - (a - b) * math.exp(-1.4))) for i in range(21)]
                x += 42
                up = not up
            g.append(poly(pts, w=2))
    save("q-gate2006-59", svg(540, 530, *g))


def q61():
    """Top: a 1 kHz clock drives a 3-bit counter; its three outputs go to the three 2R legs of an R-2R ladder (an end
    2R to ground); the ladder feeds the inverting input of an op-amp with 1 k feedback; the non-inverting input goes to
    ground through 10 k; supplies +12 V and -12 V; output V_o.
    (In the paper the three wires enter the counter from its right side.) Below: the output seen, in steps of 1 ms: 7, 3, 5, 1, 6, 2, 4, 0, then again 7, 3, 5, 1, 6, 2, 4."""
    yl = 40
    xs = [80, 140, 200, 260]
    g = [ln(xs[0], yl, 400, yl), zig(xs[0], yl, xs[0], 100), gnd(xs[0], 100), label(xs[0] + 10, 70, "2R", size=11, anchor="start")]
    for i in range(3):
        g += [zig(xs[i], yl, xs[i + 1], yl), label((xs[i] + xs[i + 1]) / 2, yl - 16, "R", size=11),
              zig(xs[i + 1], yl, xs[i + 1], 100), label(xs[i + 1] + 8, 82, "2R", size=11, anchor="start"), dot(xs[i + 1], yl)]
    g += [box(200, 230, 160, 50), label(200, 232, "Counter", size=12), odot(60, 230), ln(63.5, 230, 120, 230),
          label(60, 248, "1 kHz clock", size=10, anchor="start"),
          ln(xs[1], 100, xs[1], 205), ln(xs[2], 100, xs[2], 205), ln(xs[3], 100, xs[3], 205)]
    t, p = opamp(320, 150, w=70, h=60)
    g += [t, ln(xs[3], yl, 300, yl), ln(300, yl, 300, p["inv"][1]), ln(300, p["inv"][1], 320, p["inv"][1]),
          zig(300, yl, 410, yl), label(355, yl - 16, "1 kΩ", size=11), ln(410, yl, 410, 150), ln(390, 150, 430, 150),
          dot(410, 150), dot(433, 150), label(440, 150, "V_o", italic=True, anchor="start"),
          ln(320, p["non"][1], 305, p["non"][1]), zig(305, p["non"][1], 305, 225), gnd(305, 225), label(314, 218, "10 kΩ", size=10, anchor="start"),
          ln(355, 135, 355, 112), label(360, 108, "+12 V", size=11, anchor="start"),
          ln(355, 165, 355, 188), label(360, 192, "−12 V", size=11, anchor="start")]
    # staircase graph
    ox, oy, c = 60, 430, 15
    for i in range(17):
        g.append(ln(ox + i * c, oy, ox + i * c, oy - 7 * c, w=0.6))
    for j in range(8):
        g.append(ln(ox, oy - j * c, ox + 16 * c, oy - j * c, w=0.6))
        g.append(label(ox - 8, oy - j * c, str(j), size=10, anchor="end"))
    for i in range(8):
        g.append(label(ox + i * c, oy + 12, str(i), size=10))
    g.append(label(ox + 13 * c, oy + 12, "ms", size=10))
    seq = [7, 3, 5, 1, 6, 2, 4, 0, 7, 3, 5, 1, 6, 2, 4, 0]
    pts = []
    for i, v in enumerate(seq):
        pts += [(ox + i * c, oy - v * c), (ox + (i + 1) * c, oy - v * c)]
    g.append(poly(pts, w=2.4))
    save("q-gate2006-61", svg(480, 460, *g))


if __name__ == "__main__":
    for f in [q3, q4, q15, q16, q17, q18, q19, q20, q28, q29, q30, q32, q48, q49, q52, q57, q58, q59, q60, q61, q65, q67, q70]:
        f()
