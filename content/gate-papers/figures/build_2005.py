"""Figures of GATE EE 2005 (SVG). Run: python3 build_2005.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (gatehelp copy of the paper). Q38 follows the GATE solved-paper
copy, which prints the forward gain as 3 (the gatehelp copy prints 3/s)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import (ln, poly, path, dot, odot, coil, label, zig, bumps, gnd, arrowto, box, diode, battery_v,  # noqa: E402
                     csrc, vsrc, nmos, opamp, switch, and_right)

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def q3():
    """Two-port: shunt Z1 across port 1, series Z2 from port 1 to port 2."""
    yt, yb, xl, xj, xr = 50, 170, 40, 130, 330
    g = [odot(xl, yt), odot(xl, yb), odot(xr, yt), odot(xr, yb),
         ln(xl + 3.5, yt, 200, yt), box(225, yt, 50, 22), ln(250, yt, xr - 3.5, yt), label(225, yt - 22, "Z_2", italic=True),
         ln(xl + 3.5, yb, xr - 3.5, yb), dot(xj, yt), dot(xj, yb), ln(xj, yt, xj, 85), box(xj, 110, 22, 50), ln(xj, 135, xj, yb),
         label(xj + 24, 110, "Z_1", italic=True, anchor="start"),
         arrowto(55, yt, 95, yt), label(75, yt - 14, "I_1", italic=True),
         arrowto(315, yt, 275, yt), label(295, yt - 14, "I_2", italic=True),
         label(xl, yt + 20, "+"), label(xl, yb - 20, "−"), label(xl - 4, 110, "V_1", italic=True, anchor="end"),
         label(xr, yt + 20, "+"), label(xr, yb - 20, "−"), label(xr + 4, 110, "V_2", italic=True, anchor="start")]
    save("q-gate2005-3", svg(380, 200, *g))


def q7():
    """Root locus: three straight branches from the origin, along the negative real axis and at +-60 degrees through
    1 +- j sqrt3 and 2 +- j 2 sqrt3."""
    s, ox, oy = 38, 200, 175
    X = lambda a: ox + a * s  # noqa: E731
    Y = lambda b: oy - b * s  # noqa: E731
    r3 = math.sqrt(3)
    g = [arrowto(X(-4.2), oy, X(4.0), oy), label(X(4.0) + 8, oy, "σ", italic=True, anchor="start"),
         arrowto(ox, Y(-4.2), ox, Y(4.3)), label(ox + 8, Y(4.3), "jω", italic=True, anchor="start")]
    for k in (-3, -2, -1, 1, 2, 3):
        g += [ln(X(k), oy - 4, X(k), oy + 4), label(X(k) + (9 if k > 0 else 0), oy + 15, f"{k}".replace("-", "−"), size=12)]
    for b, t in ((r3, "√3"), (2 * r3, "2√3"), (-r3, "−√3"), (-2 * r3, "−2√3")):
        g += [ln(ox - 4, Y(b), ox + 4, Y(b)), label(ox - 8, Y(b), t, size=12, anchor="end")]
    for b in (1, -1):
        g += [ln(X(1), Y(b * r3), ox, Y(b * r3), w=1, dash=True), ln(X(1), Y(b * r3), X(1), oy, w=1, dash=True),
              ln(X(2), Y(b * 2 * r3), ox, Y(b * 2 * r3), w=1, dash=True), ln(X(2), Y(b * 2 * r3), X(2), oy, w=1, dash=True)]
        g += [ln(ox, oy, X(2.3), Y(b * 2.3 * r3), w=2.4), arrowto(X(1.35), Y(b * 1.35 * r3), X(1.6), Y(b * 1.6 * r3), w=2.4, size=9)]
    g += [ln(ox, oy, X(-3.9), oy, w=2.4), arrowto(X(-1.7), oy, X(-2.1), oy, w=2.4, size=9),
          f'<circle cx="{ox}" cy="{oy}" r="5" fill="none" stroke="currentColor" stroke-width="1.6"/>',
          ln(ox - 4, oy - 4, ox + 4, oy + 4, w=1.6), ln(ox - 4, oy + 4, ox + 4, oy - 4, w=1.6)]
    save("q-gate2005-7", svg(380, 350, *g))


def q15():
    """Induction motor torque/speed curve through braking, motoring and generating regions; points W, X, Y, Z."""
    ox, oy, sx, sy = 150, 140, 190, 90     # speed 1 (synchronous) -> 190 px; peak torque -> 90 px
    sm = 0.3

    def T(sl):
        return 0 if sl == 0 else 1 / (sl / sm + sm / sl)
    pts = []
    for i in range(0, 401):
        n = -0.6 + i * (1.2 - (-0.6)) / 400
        pts.append((ox + n * sx, oy - T(1 - n) * sy))
    g = [arrowto(20, oy, 400, oy), label(392, oy - 14, "Speed", size=12),
         arrowto(ox, 245, ox, 25), label(ox, 15, "Torque", size=12), poly(pts, w=2.2)]
    for name, n, dx, dy in (("W", -0.4, -6, -14), ("X", 0.35, -12, -12), ("Y", 0.85, 12, -10), ("Z", 1.07, -14, 6)):
        x, y = ox + n * sx, oy - T(1 - n) * sy
        g += [dot(x, y, 3.5), label(x + dx, y + dy, name)]
    save("q-gate2005-15", svg(420, 260, *g))


def q23():
    """1 mA source; D1 from the top node down to the middle node; D2 from the bottom node up to the middle node
    (current I marked downward); two 2 k resistors in series on the right with the same middle node."""
    xl, xm, xr, yt, ym, yb = 50, 150, 240, 30, 140, 250
    g = [ln(xl, yt, xr, yt), ln(xl, yb, xr, yb), ln(xl, yt, xl, ym - 16), ln(xl, ym + 16, xl, yb), csrc(xl, ym, 16),
         label(xl - 22, ym, "1 mA", anchor="end"), odot(xm, yt), odot(xm, yb), odot(xr, ym),
         diode(xm, yt + 3.5, xm, ym, size=12), diode(xm, yb - 3.5, xm, ym, size=12), ln(xm, ym, xr - 3.5, ym),
         label(xm + 14, 82, "D_1", italic=True, anchor="start"), label(xm + 14, 200, "D_2", italic=True, anchor="start"),
         arrowto(xm - 18, ym + 10, xm - 18, ym + 38), label(xm - 30, ym + 22, "I", italic=True),
         zig(xr, yt, xr, ym - 3.5), zig(xr, ym + 3.5, xr, yb), label(xr + 12, 85, "2 kΩ", anchor="start"),
         label(xr + 12, 195, "2 kΩ", anchor="start")]
    save("q-gate2005-23", svg(310, 270, *g))


def q25():
    """10 V source, 1 k to node D, 1 k to terminal a, 2 k from a to b; ideal NMOS from D to the bottom rail with a
    2 V cell from gate to source."""
    yt, yb = 40, 230
    xb, xd, xr, xa = 70, 170, 300, 360
    m, p = nmos(xd - 16, 150)
    g = [battery_v(xb, yt, yb), label(xb - 18, (yt + yb) / 2, "10 V", anchor="end"),
         ln(xb, yt, 85, yt), zig(85, yt, 145, yt), label(115, yt - 18, "1 kΩ"), ln(145, yt, xd, yt), dot(xd, yt),
         label(xd, yt - 14, "D"),
         zig(xd, yt, 250, yt), label(210, yt - 18, "1 kΩ"), ln(250, yt, xa - 3.5, yt), dot(xr, yt), odot(xa, yt),
         label(xa + 10, yt, "a", anchor="start"),
         zig(xr, yt, xr, yb), label(xr + 12, (yt + yb) / 2, "2 kΩ", anchor="start"),
         ln(xb, yb, xa - 3.5, yb), dot(xr, yb), odot(xa, yb), label(xa + 10, yb, "b", anchor="start"),
         label(xa, yt + 22, "+"), label(xa, yb - 22, "−"), label(xa + 2, (yt + yb) / 2, "V_ab", italic=True, anchor="start"),
         m, ln(xd, yt, *p["d"]), ln(*p["s"], xd, yb), dot(xd, yb),
         label(p["d"][0] + 6, p["d"][1] + 8, "D", size=11, anchor="start"), label(p["s"][0] + 6, p["s"][1] - 8, "S", size=11, anchor="start"),
         label(p["g"][0] + 4, p["g"][1] - 10, "G", size=11),
         ln(*p["g"], 120, 150), battery_v(120, 150, yb), label(104, 192, "2 V", anchor="end"), dot(120, yb)]
    save("q-gate2005-25", svg(400, 250, *g))


def q32():
    """Lines R, B, Y: R1 from line R to a node on line B, and a second R1 from that node to line Y."""
    xn = 160
    g = [odot(40, 40), label(28, 40, "R", anchor="end"), ln(43.5, 40, xn, 40), arrowto(70, 40, 105, 40),
         label(88, 28, "I_R", italic=True), zig(xn, 40, xn, 130), label(xn + 14, 85, "R_1", italic=True, anchor="start"),
         odot(40, 130), label(28, 130, "B", anchor="end"), ln(43.5, 130, xn, 130), arrowto(70, 130, 105, 130),
         label(88, 118, "I_B", italic=True), dot(xn, 130),
         zig(xn, 130, 230, 215), label(212, 160, "R_1", italic=True, anchor="start"),
         odot(40, 215), label(28, 215, "Y", anchor="end"), ln(43.5, 215, 230, 215), arrowto(70, 215, 105, 215),
         label(88, 203, "I_Y", italic=True)]
    save("q-gate2005-32", svg(270, 240, *g))


def q34():
    """10 V, 10 ohm, 10 mH in a loop; switch closing at t = 0 directly across the inductor."""
    xl, xL, xs, yt, yb = 50, 200, 280, 40, 190
    g = [battery_v(xl, yt, yb), label(xl - 18, (yt + yb) / 2, "10 V", anchor="end"),
         ln(xl, yt, 90, yt), zig(90, yt, 160, yt), label(125, yt - 18, "10 Ω"), ln(160, yt, xs, yt), dot(xL, yt),
         ln(xL, yt, xL, 80), coil(xL, 80, 150, turns=4, side=-1), ln(xL, 150, xL, yb), label(xL + 10, 115, "10 mH", anchor="start"),
         ln(xl, yb, xs, yb), dot(xL, yb), ln(xs, yt, xs, 90), switch(xs, 93, xs, 140), ln(xs, 143, xs, yb),
         label(xs + 18, 118, "t = 0", italic=True, anchor="start")]
    save("q-gate2005-34", svg(350, 210, *g))


def q36():
    """20 ohm across a 4 V source; 10 ohm in series to P; 10 ohm from P to Q; unknown network at P-Q."""
    yt, yb = 40, 180
    x20, xb, xs, xp = 40, 120, 250, 320
    g = [ln(x20, yt, 160, yt), ln(220, yt, xs, yt), ln(x20, yb, xs, yb), zig(x20, yt, x20, yb), label(x20 + 12, 110, "20 Ω", anchor="start"),
         dot(xb, yt), dot(xb, yb), battery_v(xb, yt, yb), label(xb + 18, 110, "4 V", anchor="start"),
         zig(160, yt, 220, yt), label(190, yt - 18, "10 Ω"),
         dot(xs, yt), dot(xs, yb), zig(xs, yt, xs, yb), label(xs - 12, 110, "10 Ω", anchor="end"),
         ln(xs, yt, xp - 3.5, yt), ln(xs, yb, xp - 3.5, yb), odot(xp, yt), odot(xp, yb),
         label(xp, yt - 14, "P"), label(xp, yb + 14, "Q"), ln(xp + 3.5, yt, 360, yt), ln(xp + 3.5, yb, 360, yb),
         box(410, 110, 100, 160), label(410, 100, "Unknown"), label(410, 120, "Network")]
    save("q-gate2005-36", svg(470, 200, *g))


def q38():
    """R(s) -> summer (+R, -Y) -> gain 3 -> second summer (R subtracted, fed from above) -> 2/(s+2) -> Y(s)."""
    from bdkit import Diagram
    d = Diagram(500, 150)
    y = 70
    d.text(28, y - 14, "R(s)")
    s1 = d.sum(100, y, {"l": "+", "b": "−"})
    d.wire([(20, y), s1["l"]])
    d.dot(60, y)
    tx = 150
    d.items.append(f'<polygon points="{tx},{y - 17} {tx},{y + 17} {tx + 36},{y}" fill="none" stroke="currentColor" stroke-width="1.4"/>')
    d.text(tx + 12, y + 1, "3", italic=False)
    d.wire([s1["r"], (tx, y)])
    s2 = d.sum(240, y, {"l": "+", "t": "−"})
    d.wire([(tx + 36, y), s2["l"]])
    d.wire([(60, y), (60, 25), (240, 25), s2["t"]])
    g = d.block(330, y, "2 / (s + 2)", w=100)
    d.wire([s2["r"], g["l"]])
    d.wire([g["r"], (460, y)])
    d.text(470, y - 14, "Y(s)")
    d.dot(420, y)
    d.wire([(420, y), (420, 125), (100, 125), s1["b"]])
    save("q-gate2005-38", d.svg())


def q40():
    """Unity feedback: controller K + 0.366s in series with 1/(s(s+1))."""
    from bdkit import Diagram
    d = Diagram(480, 130)
    y = 50
    d.text(28, y - 14, "R(s)")
    s = d.sum(80, y, {"l": "+", "b": "−"})
    d.wire([(20, y), s["l"]])
    c = d.block(185, y, "K + 0.366s", w=110)
    d.wire([s["r"], c["l"]])
    p = d.block(330, y, "1 / s(s + 1)", w=110)
    d.wire([c["r"], p["l"]])
    d.wire([p["r"], (450, y)])
    d.text(456, y - 14, "Y(s)")
    d.dot(415, y)
    d.wire([(415, y), (415, 105), (80, 105), s["b"]])
    save("q-gate2005-40", d.svg())


def cap_v(x, y1, y2):
    """Vertical capacitor between y1 and y2."""
    m = (y1 + y2) / 2
    return "\n".join([ln(x, y1, x, m - 4), ln(x - 11, m - 4, x + 11, m - 4, w=1.8), ln(x - 11, m + 4, x + 11, m + 4, w=1.8),
                      ln(x, m + 4, x, y2)])


def q60():
    """Buses 1-2-3 joined by +j0.1 lines; shunt capacitors -j20.0, -j20.0, -j10.0 to ground."""
    xs, y = [60, 200, 340], 60
    g = []
    for x, n, z in zip(xs, "123", ["−j20.0", "−j20.0", "−j10.0"]):
        g += [f'<circle cx="{x}" cy="{y - 30}" r="10" fill="none" stroke="currentColor" stroke-width="1.4"/>',
              label(x, y - 29, n, size=12), ln(x, y - 20, x, y), dot(x, y), ln(x, y, x, 80), ln(x, 80, x + 14, 80),
              cap_v(x + 14, 80, 150), gnd(x + 14, 150), label(x + 30, 115, z, size=12, anchor="start")]
    for a, b in ((xs[0], xs[1]), (xs[1], xs[2])):
        m = (a + b) / 2
        g += [ln(a, y, m - 25, y), bumps(m - 25, y, m + 25, n=4), ln(m + 25, y, b, y), label(m, y - 18, "+j0.1", size=12)]
    save("q-gate2005-60", svg(420, 180, *g))


def q62():
    """Two networks in cascade: series Z1 = 10 at 30 degrees, then shunt Z2 (each in a dashed box)."""
    yt, yb = 50, 160
    g = [odot(30, yt), odot(30, yb), odot(330, yt), odot(330, yb), ln(33.5, yt, 85, yt), ln(125, yt, 326.5, yt),
         ln(33.5, yb, 326.5, yb), ln(245, yt, 245, 85), ln(245, 125, 245, yb),
         box(105, 105, 90, 150, dash=True), box(245, 105, 80, 150, dash=True),
         f'<rect x="85" y="{yt - 9}" width="40" height="18" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         label(105, 14, "Z_1 = 10∠30° Ω"), dot(175, yt), dot(175, yb), dot(245, yt), dot(245, yb),
         f'<rect x="236" y="85" width="18" height="40" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         label(230, 105, "Z_2", italic=True, anchor="end")]
    save("q-gate2005-62", svg(360, 195, *g))


def q72():
    """Input sine wave v_i(t); op-amp with no feedback: v_in through R to the - input, antiparallel diodes between the
    inputs, R from the + input to ground, R_L across the output."""
    g = [arrowto(20, 110, 20, 25), label(28, 30, "v_i", italic=True, anchor="start"), arrowto(14, 80, 190, 80), label(190, 94, "t", italic=True)]
    pts = [(20 + i * 1.5, 80 - 35 * math.sin(i * 1.5 / 75 * math.pi)) for i in range(0, 101)]
    g += [poly(pts, w=2)]
    o = 220
    a, p = opamp(o + 150, 90, w=70, h=70)
    yi, yn = p["inv"][1], p["non"][1]
    g += [a, odot(o + 10, yi), label(o, yi, "v_in", italic=True, anchor="end"), zig(o + 13.5, yi, o + 75, yi),
          label(o + 44, yi - 16, "R", italic=True), ln(o + 75, yi, o + 150, yi),
          dot(o + 90, yi), dot(o + 120, yi), dot(o + 120, yn), ln(o + 90, yn, o + 150, yn),
          diode(o + 90, yi, o + 90, yn, size=10), diode(o + 120, yn, o + 120, yi, size=10),
          zig(o + 120, yn, o + 120, 180), label(o + 106, 150, "R", italic=True, anchor="end"),
          ln(o + 20, 180, o + 320, 180), dot(o + 120, 180), gnd(o + 200, 180), dot(o + 200, 180),
          ln(o + 185, 90 - 26, o + 185, 30), odot(o + 185, 27), label(o + 195, 18, "+V", italic=True, anchor="start"),
          ln(o + 185, 90 + 26, o + 185, 140), odot(o + 185, 143), label(o + 195, 150, "−V", italic=True, anchor="start"),
          ln(o + 220, 90, o + 316.5, 90), dot(o + 270, 90), zig(o + 270, 90, o + 270, 180),
          label(o + 258, 135, "R_L", italic=True, anchor="end"), dot(o + 270, 180),
          odot(o + 320, 90), odot(o + 320, 180), label(o + 320, 106, "+"), label(o + 320, 164, "−"),
          label(o + 326, 135, "V_out", italic=True, anchor="start")]
    save("q-gate2005-72", svg(600, 210, *g))


def q74():
    """NMOS logic: load transistors (gate tied to V_DD); X1 inverter whose output drives a transistor in parallel with
    the X2 transistor, both pulling Q down."""
    yv, yg = 40, 300
    g = [ln(58, yv, 340, yv), ln(200, yv, 200, 22), odot(200, 18), label(212, 12, "V_DD", italic=True, anchor="start"),
         ln(100, yg, 340, yg), dot(220, yg), gnd(220, yg)]
    # left load and X1 transistor
    m1, p1 = nmos(84, 100)
    m2, p2 = nmos(84, 220)
    g += [m1, m2, ln(100, yv, *p1["d"]), ln(*p1["g"], 58, 100), ln(58, 100, 58, yv), ln(58, yv, 100, yv),
          ln(*p1["s"], *p2["d"]), dot(100, 160), ln(*p2["s"], 100, yg), ln(*p2["g"], 30, 220), odot(27, 220),
          label(20, 220, "X_1", italic=True, anchor="end")]
    # middle transistor driven by the X1 stage
    m3, p3 = nmos(204, 230)
    g += [m3, ln(100, 160, 150, 160), ln(150, 160, 150, 230), ln(150, 230, *p3["g"]), ln(*p3["s"], 220, yg),
          ln(*p3["d"], 220, 180), ln(220, 180, 356, 180)]
    # right load and X2 transistor
    m4, p4 = nmos(324, 100)
    m5, p5 = nmos(324, 230)
    g += [m4, m5, ln(340, yv, *p4["d"]), ln(*p4["g"], 296, 100), ln(296, 100, 296, yv), dot(296, yv),
          ln(*p4["s"], *p5["d"]), dot(340, 180), ln(*p5["s"], 340, yg), ln(*p5["g"], 275, 230), odot(272, 230),
          label(266, 216, "X_2", italic=True, anchor="end"), ln(340, 180, 386.5, 180), odot(390, 180),
          label(400, 180, "Q", italic=True, anchor="start")]
    save("q-gate2005-74", svg(430, 330, *g))


def q75():
    """NAND of X2 and Q feeds an AND gate with X1; the AND output is Q (fed back)."""
    g = [label(20, 40, "X_1", italic=True, anchor="end"), ln(26, 40, 200, 40),
         label(20, 95, "X_2", italic=True, anchor="end"), ln(26, 95, 90, 95),
         and_right(90, 105, w=50, h=40, bubble=True), ln(148, 105, 170, 105), ln(170, 105, 170, 60), ln(170, 60, 200, 60),
         and_right(200, 50, w=56, h=44), ln(256, 50, 320, 50), label(330, 50, "Q", italic=True, anchor="start"),
         dot(290, 50), ln(290, 50, 290, 150), ln(290, 150, 60, 150), ln(60, 150, 60, 115), ln(60, 115, 90, 115)]
    save("q-gate2005-75", svg(390, 170, '<g transform="translate(30,0)">', *g, "</g>"))


def q76():
    """Voltage across the device stays at V for t1 while the current ramps up to I, then falls to 0 over t2 while the
    current stays at I."""
    ox, oy = 40, 200
    xa, xb, xc = 120, 200, 290
    yV, yI = 50, 110
    g = [arrowto(ox, oy, ox, 20), arrowto(ox, oy, 380, oy), label(388, oy, "t", italic=True, anchor="start"),
         poly([(ox, yV), (xb, yV), (xc, oy)], w=2.2), ln(xb, yV, xb, oy, w=2.2), label(150, yV - 12, "V", italic=True),
         label(60, yV + 16, "υ", italic=True),
         ln(xa, oy, xb, yI, dash=True), ln(xb, yI, 350, yI, dash=True), label(355, yI - 12, "I", italic=True),
         label(143, 152, "i", italic=True),
         arrowto(160, 222, xa, 222), arrowto(160, 222, xb, 222), label(160, 238, "t_1", italic=True),
         arrowto(245, 222, xb, 222), arrowto(245, 222, xc, 222), label(245, 238, "t_2", italic=True)]
    save("q-gate2005-76", svg(410, 255, *g))


def q81a():
    """120 V source; switch S at point 1 connects it to 20 ohm in series with the coil (10 H, 40 ohm); point 2 connects
    the coil branch to a resistor R instead."""
    yt, yb = 40, 230
    g = [battery_v(40, yt, yb), label(22, 135, "120 V", anchor="end"), ln(40, yt, 126.5, yt), odot(130, yt),
         label(130, yt - 14, "1"), odot(150, 75), label(162, 80, "2", anchor="start"), label(118, 62, "S"),
         odot(170, yt + 8), ln(170, yt + 8, 133, yt + 2), ln(173.5, yt + 8, 190, yt + 8), ln(190, yt + 8, 190, yt),
         ln(190, yt, 210, yt), zig(210, yt, 290, yt), label(250, yt - 18, "20 Ω"), ln(290, yt, 330, yt),
         ln(330, yt, 330, 70), coil(330, 70, 130, turns=4, side=1), label(346, 100, "10 H", anchor="start"),
         zig(330, 130, 330, yb), label(342, 185, "40 Ω", anchor="start"),
         ln(150, 78.5, 150, 130), zig(150, 130, 150, yb), label(162, 180, "R", italic=True, anchor="start"),
         ln(40, yb, 330, yb), dot(150, yb)]
    save("q-gate2005-81a", svg(430, 250, '<g transform="translate(30,0)">', *g, "</g>"))
    save("q-gate2005-81a-s", svg(430, 250, '<g transform="translate(30,0)">', *g, "</g>"))  # the linked question: a figure belongs to one question


if __name__ == "__main__":
    for f in [q3, q7, q15, q23, q25, q32, q34, q36, q38, q40, q60, q62, q72, q74, q75, q76, q81a]:
        f()
