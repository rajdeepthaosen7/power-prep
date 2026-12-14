"""Figures of GATE EE 2002 (hand-drawn SVG paths). Run: python3 build_2002.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE Forum / gatehelp copy of the paper)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import arrow_head, svg, text  # noqa: E402
from handkit import ln, poly, odot, dot, label, zig, box, cap_v, opamp, arrowto  # noqa: E402
from handkit import coil, vsrc, diode, bumps  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, body):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(body)


def path(d, lw=2.0):
    return f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>'


def line(x1, y1, x2, y2, lw=1.3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="{lw}"/>'


def q1_7():
    """Fig. 1.7: torque-speed curves A-D of a dc motor, all from one common point P.
    A rises (curving up), B falls slightly in a straight line, C falls along a curve, D is vertical down to the torque axis."""
    ox, oy = 60, 160          # origin of the axes
    px, py = 135, 92          # common starting point of the four curves
    g = [
        line(ox, oy, 262, oy), arrow_head(266, oy, "right"),          # torque axis
        line(ox, oy, ox, 22), arrow_head(ox, 18, "up"),               # speed axis
        text(ox - 6, 26, "Speed", anchor="end"),
        text(266, oy + 18, "Torque", anchor="end"),
        # A: speed rises with torque, bending upward
        path(f"M {px} {py} Q 170 84 192 46"), text(199, 38, "A"),
        # B: straight line, speed falls slightly
        path(f"M {px} {py} L 205 104"), text(214, 105, "B", anchor="start"),
        # C: speed falls along a curve (steep at first, then flattening)
        path(f"M {px} {py} Q 158 128 205 130"), text(214, 131, "C", anchor="start"),
        # D: vertical line, torque fixed while speed falls to zero
        path(f"M {px} {py} L {px} {oy}"), text(px - 10, 118, "D", anchor="end"),
    ]
    save("q-gate2002-1-7", svg(290, 190, *g))


def q2_1():
    """Two-port T network in a dashed box: 2 ohm series arms from each port, 2 ohm shunt arm; I1 and I2 flow in."""
    yt, yb, xl, xr, xm = 60, 160, 40, 340, 190
    g = [odot(xl, yt), odot(xl, yb), odot(xr, yt), odot(xr, yb),
         box(xm, 100, 200, 140, dash=True),
         ln(xl + 3.5, yt, 105, yt), zig(105, yt, 160, yt), label(132, yt - 15, "2 Ω"), ln(160, yt, 220, yt),
         zig(220, yt, 275, yt), label(248, yt - 15, "2 Ω"), ln(275, yt, xr - 3.5, yt),
         dot(xm, yt), zig(xm, yt, xm, yb), label(xm + 14, 110, "2 Ω", anchor="start"), dot(xm, yb),
         ln(xl + 3.5, yb, xr - 3.5, yb),
         arrowto(52, yt, 80, yt), label(64, yt + 16, "I_1", italic=True),
         arrowto(328, yt, 300, yt), label(316, yt + 16, "I_2", italic=True),
         arrowto(xl, yb - 12, xl, yt + 20), label(xl - 8, 112, "E_1", italic=True, anchor="end"),
         arrowto(xr, yb - 12, xr, yt + 20), label(xr + 8, 112, "E_2", italic=True, anchor="start")]
    save("q-gate2002-2-1", svg(390, 190, *g))


def q2_8():
    """A single pulse (0 to 11 V, 10 us) applied through 1 k to 10 k and 11 nF, both across the output."""
    yt, yb, xi, xn, xc = 50, 150, 110, 230, 300
    g = [odot(xi, yt), odot(xi, yb),
         ln(xi + 3.5, yt, 150, yt), zig(150, yt, 205, yt), label(178, yt - 18, "1 kΩ"), ln(205, yt, xc, yt),
         dot(xn, yt), zig(xn, yt, xn, yb), label(xn - 12, 100, "10 kΩ", anchor="end"), dot(xn, yb),
         ln(xc, yt, xc, 94), cap_v(xc, 94, 106), ln(xc, 106, xc, yb), label(xc + 14, 100, "11 nF", anchor="start"),
         ln(xi + 3.5, yb, xc, yb),
         # the pulse: 0 to 11 V for 10 us
         poly([(28, 112), (48, 112), (48, 82), (80, 82), (80, 112), (96, 112)], w=1.8),
         label(44, 78, "11 V", anchor="end", size=12), label(22, 112, "0", anchor="end", size=12),
         label(64, 128, "10 μs", size=12)]
    save("q-gate2002-2-8", svg(370, 175, *g))


def q2_9():
    """Schmitt trigger: input through 10 k to the - input; output v0 to the + input through 10 k, and 3 k from the
    + input to a +2 V source."""
    a, p = opamp(150, 70, w=70, h=70)
    yi, yn = p["inv"][1], p["non"][1]
    xo, xr = 220, 250
    g = [a, odot(40, yi), label(32, yi, "10 sin(ωt)", anchor="end"),
         ln(43.5, yi, 70, yi), zig(70, yi, 125, yi), label(98, yi - 18, "10 kΩ"), ln(125, yi, 150, yi),
         ln(xo, 70, 286.5, 70), odot(290, 70), label(298, 70, "v_0", italic=True, anchor="start"),
         dot(xr, 70), zig(xr, 70, xr, 150), label(xr + 12, 110, "10 kΩ", anchor="start"),
         dot(xr, 150), ln(150, yn, 120, yn), ln(120, yn, 120, 150), ln(120, 150, xr, 150),
         zig(xr, 150, xr, 220), label(xr + 12, 185, "3 kΩ", anchor="start"),
         ln(xr, 220, xr, 226.5), odot(xr, 230), label(xr, 250, "+2 V")]
    save("q-gate2002-2-9", svg(400, 262, '<g transform="translate(60,0)">', *g, "</g>"))


def q1_2():
    """Triangle wave: +1 at t = 0 and 2, -1 at t = -1, 1 and 3 (period 2)."""
    ox, oy, ux, uy = 170, 90, 60, 55
    X = lambda t: ox + t * ux  # noqa: E731
    Y = lambda v: oy - v * uy  # noqa: E731
    pts = [(X(t), Y(v)) for t, v in [(-1.4, -0.6), (-1, -1), (0, 1), (1, -1), (2, 1), (3, -1), (3.4, -0.6)]]
    g = [arrowto(20, oy, 400, oy, size=7), arrowto(ox, 165, ox, 15, size=7), label(ox + 8, 14, "f(t)", size=12, anchor="start"),
         poly(pts, w=1.8),
         ln(X(-1), oy - 4, X(-1), oy + 4), label(X(-1) - 4, oy - 12, "−1", size=12),
         label(ox + 9, oy + 13, "0", size=12)]
    for t in (1, 2, 3):
        g += [ln(X(t), oy - 4, X(t), oy + 4), label(X(t) + 9, oy + (14 if t != 2 else 14), str(t), size=12)]
    g += [ln(ox, Y(1), ox - 5, Y(1)), label(ox - 12, Y(1), "1", size=12),
          ln(ox - 40, Y(-1), X(1), Y(-1), dash=True), label(ox - 50, Y(-1), "−1", size=12)]
    save("q-gate2002-1-2", svg(420, 180, *g))


def q1_9():
    """Three-winding 400:200:200 V transformer on one core, drawn as in the paper (no polarity dots).
    The 400 V 50 Hz source feeds the 400 V winding; the 400 V winding's bottom, the two 200 V windings in series
    (bottom ends joined) and the voltmeter V close the loop from the top of the source to the top of the third winding."""
    g = [vsrc(80, 130, r=20), label(34, 120, "400 V", size=12), label(34, 140, "50 Hz", size=12),
         ln(80, 110, 80, 50), ln(80, 150, 80, 200), ln(80, 50, 220, 50),
         ln(160, 50, 160, 70), coil(160, 70, 150, turns=4, side=1), ln(160, 150, 160, 200), ln(80, 200, 160, 200),
         ln(186, 75, 186, 160, w=2), ln(191, 75, 191, 160, w=2),
         ln(220, 50, 220, 70), coil(220, 70, 150, turns=4, side=1), ln(220, 150, 220, 195),
         ln(246, 75, 246, 160, w=2), ln(251, 75, 251, 160, w=2),
         ln(280, 50, 280, 70), coil(280, 70, 150, turns=4, side=1), ln(280, 150, 280, 195), ln(220, 195, 280, 195),
         ln(280, 50, 360, 50), ln(360, 50, 360, 112),
         f'<circle cx="360" cy="130" r="18" fill="none" stroke="currentColor" stroke-width="1.5"/>', label(360, 131, "V", size=14),
         ln(360, 148, 360, 235), ln(360, 235, 120, 235), ln(120, 235, 120, 200),
         label(255, 220, "400 : 200 : 200", size=12)]
    save("q-gate2002-1-9", svg(400, 250, *g))


def q1_12():
    """10 sin(wt) source, series 1 kOhm; across the output: Zener Dz (cathode up) in series with diode D (anode up),
    and the 1 kOhm load; Vo across the load."""
    dx = 70
    g = [vsrc(140, 120, r=18), label(116, 112, "10 sin(ωt)", size=12, anchor="end"), label(116, 132, "ω = 314 rad/s", size=12, anchor="end"),
         ln(140, 102, 140, 40), ln(140, 138, 140, 200), ln(140, 40, 190, 40), zig(190, 40, 270, 40, n=6, amp=6, lead=0.15),
         label(230, 22, "1 kΩ", size=12), ln(270, 40, 410, 40), ln(140, 200, 410, 200),
         diode(240 + dx, 110, 240 + dx, 40, size=12), ln(231.6 + dx, 67.8, 227 + dx, 63), ln(248.4 + dx, 67.8, 253 + dx, 72.5),
         label(214 + dx, 76, "D_Z", size=12),
         ln(240 + dx, 110, 240 + dx, 120), diode(240 + dx, 120, 240 + dx, 200, size=12), label(214 + dx, 168, "D", size=12),
         zig(410, 40, 410, 200, n=6, amp=6, lead=0.3), label(426, 120, "1 kΩ", size=12, anchor="start"),
         arrowto(370, 180, 370, 60, size=7), label(355, 120, "V_O", size=12)]
    save("q-gate2002-1-12", svg(480, 215, *g))


def q1_13():
    """Balanced star load 5∠60° Ω per phase on lines R, Y, B; W1 current coil in line R, pressure coil (PC) R-Y;
    W2 current coil in line B, pressure coil B-Y."""
    g = [label(20, 40, "R", size=13), label(20, 120, "Y", size=13), label(20, 200, "B", size=13),
         ln(32, 40, 90, 40), box(110, 40, 40, 22), label(110, 40, "W1", size=12), ln(130, 40, 260, 40),
         ln(32, 120, 230, 120),
         ln(32, 200, 90, 200), box(110, 200, 40, 22), label(110, 200, "W2", size=12), ln(130, 200, 260, 200),
         zig(110, 51, 110, 120, n=6, amp=5, lead=0.2), zig(110, 189, 110, 120, n=6, amp=5, lead=0.2), dot(110, 120),
         label(60, 80, "PC", size=11), label(60, 160, "PC", size=11),
         zig(260, 40, 320, 110, n=6, amp=5, lead=0.15), label(318, 68, "5∠60° Ω", size=12, anchor="start"),
         zig(230, 120, 320, 120, n=6, amp=5, lead=0.15), label(272, 140, "5∠60° Ω", size=12),
         zig(260, 200, 320, 130, n=6, amp=5, lead=0.15), label(318, 175, "5∠60° Ω", size=12, anchor="start"),
         ln(320, 110, 320, 130), dot(320, 120)]
    save("q-gate2002-1-13", svg(400, 225, *g))


def q1_18():
    """Three lines in a row with relays R1 (start of line 1) and R2 (start of line 2); reaches as drawn in the paper:
    Zone 1 (R1) ends inside line 1; Zone 2 (R1) ends near the far end of line 2, beyond the end of Zone 1 (R2);
    Zone 1 (R2) ends inside line 2; Zone 2 (R2) ends inside line 3."""
    y = 90
    buses = [30, 330, 430, 610]
    g = [ln(30, y, 610, y, w=1.6)]
    for b in buses:
        g += [ln(b, y - 14, b, y + 14, w=2)]
    for cx in (50, 318, 342, 418, 442, 592):
        g += [box(cx, y, 12, 12)]
    g += [label(50, y + 22, "R1", size=12), label(345, y + 24, "R2", size=12)]
    z1r1, z2r1, z1r2, z2r2 = 250, 410, 380, 480
    g += [arrowto(40, y + 38, z1r1, y + 38, size=7), ln(z1r1, y, z1r1, y + 46, w=1, dash=True), label(150, y + 54, "Zone 1 (R1)", size=12),
          arrowto(z1r1 + 5, y + 66, z2r1, y + 66, size=7), ln(z2r1, y, z2r1, y + 76, w=1, dash=True), label(330, y + 84, "Zone 2 (R1)", size=12),
          arrowto(345, y - 30, z1r2, y - 30, size=7), ln(z1r2, y - 60, z1r2, y, w=1, dash=True), label(300, y - 44, "Zone 1 (R2)", size=12),
          arrowto(z1r2 + 3, y - 52, z2r2, y - 52, size=7), ln(z2r2, y - 66, z2r2, y, w=1, dash=True), label(440, y - 72, "Zone 2 (R2)", size=12)]
    save("q-gate2002-1-18", svg(640, 190, *g))


if __name__ == "__main__":
    q1_7()
    q2_1()
    q2_8()
    q2_9()
    q1_2()
    q1_9()
    q1_12()
    q1_13()
    q1_18()
