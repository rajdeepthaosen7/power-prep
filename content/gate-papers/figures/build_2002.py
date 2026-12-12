"""Figures of GATE EE 2002 (hand-drawn SVG paths). Run: python3 build_2002.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE Forum / gatehelp copy of the paper)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import arrow_head, svg, text  # noqa: E402
from handkit import ln, poly, odot, dot, label, zig, box, cap_v, opamp, arrowto  # noqa: E402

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


if __name__ == "__main__":
    q1_7()
    q2_1()
    q2_8()
    q2_9()
