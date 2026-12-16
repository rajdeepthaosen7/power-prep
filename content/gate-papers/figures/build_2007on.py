"""Figures of one-mark GATE EE questions from 2007 to 2025 kept in the paper files (SVG).
Run: python3 build_2007on.py (writes .svg files next to this script). Each figure follows the original paper's drawing."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import ln, path, poly, dot, odot, label, zig, bumps, gnd, arrowto, box, opamp, cap_h, cap_v, coil, csrc, vsrc, battery_v  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def circ(x, y, r=14, w=1.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="{w}"/>'


def g2013_2():
    """Series 100 uF from the + input to the + output; across the output, 10 kohm in series with 100 uF."""
    yt, yb = 40, 170
    g = [odot(40, yt), odot(40, yb), odot(300, yt), odot(300, yb), cap_h(44, 120, yt), ln(120, yt, 296, yt),
         ln(44, yb, 296, yb), label(82, yt - 18, "100 μF", size=12), label(30, yt + 18, "+"), label(30, yb - 6, "−"),
         label(310, yt + 18, "+"), label(310, yb - 6, "−"), label(40, 108, "V₁(s)", size=13), label(300, 108, "V₂(s)", size=13),
         dot(210, yt), dot(210, yb), zig(210, yt, 210, 110, n=6, amp=5, lead=0.2), label(180, 80, "10 kΩ", size=12, anchor="end"),
         cap_v(210, 110, yb), label(180, 144, "100 μF", size=12, anchor="end")]
    save("q-gate2013-q2", svg(340, 200, *g))


def g2013_22():
    """Loop: voltmeter V across the source side; -j1 ohm (with V1 across it) and j2 ohm (with V2 across it) in series; current I."""
    xl, xr, yt, yb = 40, 330, 50, 150
    g = [ln(xl, yt, 110, yt), cap_h(110, 160, yt), ln(160, yt, 200, yt), bumps(200, yt, 260, n=4), ln(260, yt, xr, yt),
         ln(xr, yt, xr, yb), ln(xr, yb, xl, yb), ln(xl, yb, xl, 114), circ(xl, 100), label(xl, 105, "V", size=12), ln(xl, 86, xl, yt),
         label(135, yt - 18, "−j1 Ω", size=12), label(230, yt - 18, "j2 Ω", size=12),
         ln(110, yt, 110, 80), ln(160, yt, 160, 80), ln(110, 80, 121, 80), ln(149, 80, 160, 80), circ(135, 80, 12), label(135, 85, "V₁", size=11),
         ln(200, yt, 200, 80), ln(260, yt, 260, 80), ln(200, 80, 218, 80), ln(242, 80, 260, 80), circ(230, 80, 12), label(230, 85, "V₂", size=11),
         arrowto(xr + 14, 70, xr + 14, 110, size=6), label(xr + 24, 95, "I", size=12, italic=True)]
    save("q-gate2013-q22", svg(370, 180, *g))


def g2015s1_23():
    """Floating input v_i: top terminal through C to the (-) input, bottom terminal through C to the (+) input;
    R from (-) to the output, R from (+) to ground."""
    oa, p = opamp(200, 90)
    xi, xn = p["inv"], p["non"]
    g = [oa, odot(60, xi[1]), odot(60, xn[1]), ln(64, xi[1], 120, xi[1]), cap_h(120, 160, xi[1]), ln(160, xi[1], 200, xi[1]),
         ln(64, xn[1], 120, xn[1]), cap_h(120, 160, xn[1]), ln(160, xn[1], 200, xn[1]), label(140, xi[1] - 16, "C", size=12),
         label(140, xn[1] + 26, "C", size=12), dot(180, xi[1]), ln(180, xi[1], 180, 30), ln(180, 30, 230, 30), zig(230, 30, 290, 30, n=5, lead=0.2),
         ln(290, 30, 300, 30), ln(300, 30, 300, 90), label(260, 16, "R", size=12), dot(300, 90), ln(260, 90, 340, 90), odot(344, 90),
         label(352, 95, "v₀ = V₀∠δ", size=12, anchor="start"), dot(180, xn[1]), zig(180, xn[1], 180, 160, n=5, lead=0.2), gnd(180, 160),
         label(196, 145, "R", size=12, anchor="start"), arrowto(72, xn[1] - 4, 72, xi[1] + 4, size=5),
         label(54, 95, "vᵢ = Vᵢ∠0", size=12, anchor="end")]
    save("q-gate2015-s1-q23", svg(460, 190, *g))


def g2015s1_29():
    """2 V source (+ at top) on the left; 1 ohm along the top to node X; 1 ohm from X down (current i downward);
    dependent source 20i from X to A (+ at A); 2 ohm from A to B (the bottom line)."""
    yt, yb, xs, xx, xa = 40, 150, 40, 170, 300
    g = [ln(xs, yt, 90, yt), zig(90, yt, 140, yt, n=5, lead=0.2), ln(140, yt, xx, yt), label(115, yt - 14, "1 Ω", size=12),
         ln(xs, yt, xs, 85), ln(xs - 14, 85, xs + 14, 85, w=1.8), ln(xs - 7, 93, xs + 7, 93, w=1.8), ln(xs, 93, xs, yb),
         label(xs + 18, 82, "+", size=12), label(xs - 18, 96, "2 V", size=12, anchor="end"), ln(xs, yb, xa, yb),
         dot(xx, yt), zig(xx, yt, xx, yb, n=6, lead=0.2), label(xx - 12, 100, "1 Ω", size=12, anchor="end"), dot(xx, yb),
         arrowto(xx + 16, 82, xx + 16, 112, size=5), label(xx + 24, 102, "i", size=12, anchor="start", italic=True),
         ln(xx, yt, 215, yt), path(f"M 215 {yt} L 235 {yt - 14} L 255 {yt} L 235 {yt + 14} Z", w=1.5), label(222, yt + 4, "−", size=11),
         label(248, yt + 4, "+", size=11), label(235, yt - 20, "20i", size=12), ln(255, yt, xa, yt), dot(xa, yt), dot(xa, yb),
         zig(xa, yt, xa, yb, n=6, lead=0.2), label(xa + 12, 100, "2 Ω", size=12, anchor="start"), ln(xa, yt, 340, yt), ln(xa, yb, 340, yb),
         odot(344, yt), odot(344, yb), label(356, yt + 4, "A", size=13), label(356, yb + 4, "B", size=13)]
    save("q-gate2015-s1-q29", svg(380, 180, *g))


def g2015s2_32():
    """Per-phase equivalent circuit: 0.04 ohm and j0.22 ohm in series, j6.28 ohm shunt (V_g across it), then j0.22 ohm and 0.05/s ohm."""
    yt, yb = 40, 170
    g = [odot(30, yt), odot(30, yb), ln(34, yt, 50, yt), zig(50, yt, 100, yt, n=5, lead=0.2), ln(100, yt, 110, yt), bumps(110, yt, 170, n=4),
         ln(170, yt, 270, yt), label(75, yt - 16, "0.04 Ω", size=12), label(140, yt - 16, "j0.22 Ω", size=12),
         dot(210, yt), dot(210, yb), ln(210, yt, 210, 80), path("M 210 80 " + " ".join("c 9 2, 9 13, 0 13" for _ in range(4)), w=1.6),
         ln(210, 132, 210, yb), label(196, 110, "j6.28 Ω", size=12, anchor="end"), arrowto(228, 130, 228, 84, size=5),
         label(236, 112, "Vg", size=12, anchor="start", italic=True), bumps(270, yt, 330, n=4), label(300, yt - 16, "j0.22 Ω", size=12),
         ln(330, yt, 360, yt), zig(360, yt, 360, yb, n=6, lead=0.2), label(374, 110, "0.05/s Ω", size=12, anchor="start"),
         ln(34, yb, 360, yb), arrowto(30, 150, 30, 60, size=5), label(14, 110, "Vs", size=12, italic=True)]
    save("q-gate2015-s2-q32", svg(450, 200, *g))


def g2007_6():
    """Three equal sub-conductors at the corners of an equilateral triangle; Y on the outer (top) surface of the top
    one, X on its inner (bottom) surface; Z and W are two points inside the triangle, below the top sub-conductor."""
    g = [circ(150, 50, 11), circ(70, 190, 11), circ(230, 190, 11), dot(150, 39, 2.5), dot(150, 61, 2.5),
         label(150, 24, "Y", size=12), label(150, 75, "X", size=12), dot(130, 112, 2.5), label(118, 108, "Z", size=12),
         dot(175, 118, 2.5), label(188, 120, "W", size=12)]
    save("q-gate2007-q6", svg(300, 220, *g))


def g2008_14():
    """Machine at bus X, line XY, machine at bus Y; an a-phase to ground fault F at the middle of the line."""
    y = 60
    g = [circ(40, y, 16), path(f"M 31 {y} q 4.5 -8 9 0 t 9 0", w=1.4), ln(56, y, 330, y), circ(346, y, 16),
         path(f"M 337 {y} q 4.5 -8 9 0 t 9 0", w=1.4), ln(100, y - 22, 100, y + 22, w=2.4), ln(286, y - 22, 286, y + 22, w=2.4),
         label(100, y - 34, "X", size=13), label(286, y - 34, "Y", size=13),
         poly([(193, y), (186, y + 18), (200, y + 22), (193, y + 40)], w=1.6), arrowto(193, y + 34, 193, y + 44, size=6),
         label(206, y + 20, "F", size=13, anchor="start")]
    save("q-gate2008-q14", svg(380, 120, *g))


def g2011_3():
    """Left side: current i(t) arrow up; top branch 1 F and 1 H in series, middle branch 1 ohm (the two branches in
    parallel); bottom branch 1 ohm in series with the 1.0 sin t V source (+ on the left)."""
    xl, xr, y1, y2, y3 = 40, 260, 40, 90, 150
    g = [ln(xl, y1, xl, y3), ln(xr, y1, xr, y3), ln(xl, y1, 100, y1), cap_h(100, 130, y1), ln(130, y1, 160, y1),
         bumps(160, y1, 210, n=4), ln(210, y1, xr, y1), label(115, y1 - 18, "1 F", size=12), label(185, y1 - 18, "1 H", size=12),
         dot(xl, y2), dot(xr, y2), ln(xl, y2, 120, y2), zig(120, y2, 180, y2, n=5, lead=0.15), ln(180, y2, xr, y2),
         label(150, y2 - 16, "1 Ω", size=12), ln(xl, y3, 80, y3), zig(80, y3, 130, y3, n=5, lead=0.15), ln(130, y3, 166, y3),
         label(105, y3 - 16, "1 Ω", size=12), vsrc(180, y3), ln(194, y3, xr, y3), label(160, y3 + 18, "+", size=12),
         label(180, y3 + 30, "1.0 sin t V", size=12), arrowto(xl, 132, xl, 110, size=7), label(xl - 8, 122, "i(t)", size=12, anchor="end", italic=True)]
    save("q-gate2011-q3", svg(300, 200, *g))


def g2012_4():
    """Diamond drawn as a square: left node L, top node T, right node R, bottom node B, centre node C.
    L-T: 1 ohm; T-R: j1 ohm (current I from T to R); L-B: -j1 ohm; B-R: 1 ohm.
    C-L and C-R: 1 at 0 deg V sources, + at C. C to T and B to C: 1 at 0 deg A sources pointing up."""
    xl, xc, xr, yt, ym, yb = 50, 210, 370, 40, 140, 240
    def src_h(x1, x2):
        m = (x1 + x2) / 2
        return [ln(x1, ym, m - 14, ym), circ(m, ym), path(f"M {m - 8} {ym} q 4 -8 8 0 t 8 0", w=1.4), ln(m + 14, ym, x2, ym)]
    g = [ln(xl, ym, xl, yt), ln(xl, yt, 90, yt), zig(90, yt, 150, yt, n=5, lead=0.15), ln(150, yt, xc, yt), label(120, yt - 16, "1 Ω", size=12),
         dot(xc, yt), ln(xc, yt, 250, yt), bumps(250, yt, 310, n=4), ln(310, yt, xr, yt), ln(xr, yt, xr, ym), label(280, yt - 18, "j1 Ω", size=12),
         arrowto(236, yt + 12, 262, yt + 12, size=5), label(249, yt + 24, "I", size=12, italic=True),
         ln(xl, ym, xl, yb), ln(xl, yb, 110, yb), cap_h(110, 130, yb), ln(130, yb, xc, yb), label(120, yb + 20, "−j1 Ω", size=12),
         dot(xc, yb), ln(xc, yb, 250, yb), zig(250, yb, 310, yb, n=5, lead=0.15), ln(310, yb, xr, yb), ln(xr, yb, xr, ym),
         label(280, yb + 18, "1 Ω", size=12), dot(xl, ym), dot(xr, ym), dot(xc, ym)]
    g += src_h(xl, xc) + src_h(xc, xr)
    g += [label(xc - 26, ym - 12, "+", size=12), label(xc + 26, ym - 12, "+", size=12), label(130, ym + 26, "1∠0° V", size=12),
          label(290, ym + 26, "1∠0° V", size=12), ln(xc, ym, xc, 104), csrc(xc, 90), ln(xc, 76, xc, yt),
          label(xc + 20, 90, "1∠0° A", size=12, anchor="start"), ln(xc, yb, xc, 204), csrc(xc, 190), ln(xc, 176, xc, ym),
          label(xc + 20, 190, "1∠0° A", size=12, anchor="start")]
    save("q-gate2012-q4", svg(420, 280, *g))


def g2014s2_12():
    """Autotransformer: 1000 V winding at the bottom, the 100 V winding in series above it (dots at the top of both,
    so the voltages add); 1000 V applied across the lower winding, 1100 V taken across both."""
    x = 170
    g = [coil(x, 40, 80, turns=3), coil(x, 80, 200, turns=8), dot(x - 10, 44, 2.5), dot(x - 10, 84, 2.5), dot(x, 80),
         ln(x, 40, 270, 40), ln(x, 200, 270, 200), ln(x, 80, 70, 80), ln(x, 200, 70, 200), odot(66, 80), odot(66, 200),
         odot(274, 40), odot(274, 200), label(60, 140, "1000 V", size=12, anchor="end"), label(282, 120, "1100 V", size=12, anchor="start"),
         label(x + 18, 60, "100 V", size=11, anchor="start"), label(x + 18, 140, "1000 V", size=11, anchor="start"),
         arrowto(76, 190, 76, 92, size=5), arrowto(264, 190, 264, 52, size=5)]
    save("q-gate2014-s2-q12", svg(360, 230, *g))


def g2014s3_8():
    """Ladder seen from Z(s): series 1 H, shunt 1 F, series 1 H, shunt 1 F."""
    yt, yb = 40, 140
    g = [odot(40, yt), odot(40, yb), ln(44, yt, 80, yt), bumps(80, yt, 140, n=4), ln(140, yt, 220, yt), bumps(220, yt, 280, n=4),
         ln(280, yt, 340, yt), label(110, yt - 18, "1H", size=12), label(250, yt - 18, "1H", size=12), dot(180, yt), cap_v(180, yt, yb),
         label(196, 90, "1F", size=12, anchor="start"), cap_v(340, yt, yb), label(356, 90, "1F", size=12, anchor="start"),
         ln(44, yb, 340, yb), dot(180, yb), label(30, 90, "Z(s)", size=13, anchor="end"), arrowto(52, 90, 70, 90, size=5)]
    save("q-gate2014-s3-q8", svg(400, 170, *g))


def g2017_2_3():
    """Three panels: X arrows pointing straight out from a centre; Y arrows going round a closed loop;
    Z curved arms swirling out from a centre."""
    import math
    g = []
    for k, (cx, name) in enumerate(((80, "X"), (230, "Y"), (380, "Z"))):
        g += [box(cx, 95, 130, 130), label(cx - 52, 42, name, size=13, italic=True)]
    for i in range(8):
        a = i * math.pi / 4
        g.append(arrowto(80, 95, 80 + 50 * math.cos(a), 95 + 50 * math.sin(a), size=6))
    for i in range(8):
        a, b = i * math.pi / 4, (i + 0.8) * math.pi / 4
        for r in (30, 46):
            g.append(arrowto(230 + r * math.cos(a), 95 + r * 0.8 * math.sin(a), 230 + r * math.cos(b), 95 + r * 0.8 * math.sin(b), size=5))
    for i in range(6):
        a = i * math.pi / 3
        pts = [(380 + t * 48 * math.cos(a + 1.3 * t), 95 + t * 48 * math.sin(a + 1.3 * t)) for t in [j / 10 for j in range(11)]]
        g.append(poly(pts[:-1], w=1.4))
        g.append(arrowto(*pts[-2], *pts[-1], size=6))
    save("q-gate2017-2-q3", svg(460, 170, *g))


def g2020_18():
    """Current I1 through ammeter A1 into a node that splits into I2 (through A2) and I3 (through A3)."""
    g = [ln(20, 80, 100, 80), circ(116, 80, 16), label(116, 81, "A1", size=11), ln(132, 80, 200, 80), ln(200, 40, 200, 120),
         ln(200, 40, 250, 40), circ(266, 40, 16), label(266, 41, "A2", size=11), ln(282, 40, 340, 40),
         ln(200, 120, 250, 120), circ(266, 120, 16), label(266, 121, "A3", size=11), ln(282, 120, 340, 120),
         arrowto(40, 66, 74, 66, size=5), label(57, 54, "I_1", size=12, italic=True), arrowto(212, 28, 240, 28, size=5),
         label(226, 16, "I_2", size=12, italic=True), arrowto(212, 108, 240, 108, size=5), label(226, 140, "I_3", size=12, italic=True)]
    save("q-gate2020-q18", svg(360, 160, *g))


def g2021_14():
    """10 V source at w = 5k rad/s; current I through 10 ohm and j5 ohm in series; then j5 ohm shunt, and a branch of
    j5 ohm in series with C (C at the far right, down to the bottom line)."""
    yt, yb = 40, 140
    g = [ln(40, yt, 80, yt), zig(80, yt, 130, yt, n=5, lead=0.15), ln(130, yt, 150, yt), bumps(150, yt, 200, n=4), ln(200, yt, 260, yt),
         bumps(260, yt, 310, n=4), ln(310, yt, 340, yt), label(105, yt - 16, "10 Ω", size=12), label(175, yt - 18, "j5 Ω", size=12),
         label(285, yt - 18, "j5 Ω", size=12), arrowto(48, yt - 10, 72, yt - 10, size=5), label(60, yt - 22, "I", size=12, italic=True),
         ln(40, yt, 40, 76), vsrc(40, 90), ln(40, 104, 40, yb), label(20, 90, "10 V", size=12, anchor="end"),
         label(62, 90, "ω = 5k rad/s", size=12, anchor="start"), dot(230, yt), coil(230, 60, 120, turns=4, side=1), ln(230, yt, 230, 60),
         ln(230, 120, 230, yb), label(250, 90, "j5 Ω", size=12, anchor="start"), cap_v(340, yt, yb), label(356, 90, "C", size=13, anchor="start"),
         ln(40, yb, 340, yb), dot(230, yb)]
    save("q-gate2021-q14", svg(430, 170, '<g transform="translate(40,0)">', *g, "</g>"))


def g2021_23():
    """12 V supply (+ at the top). R1 = 4.7 kohm from the top line to the base node, R2 from the base node to the bottom line;
    pnp transistor: emitter through RE = 1.2 kohm to the top line, collector through RC = 3.3 kohm to the bottom line."""
    yt, yb, xb, xq = 30, 250, 80, 200
    g = [ln(xb, yt, 360, yt), ln(xb, yb, 360, yb), zig(xb, yt, xb, 130, n=6, lead=0.2), label(xb - 12, 70, "R_1", size=12, anchor="end"),
         label(xb - 12, 88, "4.7 kΩ", size=12, anchor="end"), dot(xb, 130), zig(xb, 130, xb, yb, n=6, lead=0.25),
         label(xb - 12, 190, "R_2", size=12, anchor="end"), ln(xb, 130, xq - 20, 130),
         zig(xq + 16, yt, xq + 16, 102, n=6, lead=0.2), label(xq + 4, 66, "R_E", size=12, anchor="end"), label(xq + 28, 66, "1.2 kΩ", size=12, anchor="start"),
         ln(xq, 117, xq, 143, w=2.2), ln(xq, 130, xq - 20, 130), arrowto(xq + 16, 102, xq + 2, 124, size=6), ln(xq + 16, 102, xq + 16, 102),
         ln(xq, 136, xq + 16, 158), zig(xq + 16, 158, xq + 16, yb, n=6, lead=0.2), label(xq + 4, 204, "R_C", size=12, anchor="end"),
         label(xq + 28, 204, "3.3 kΩ", size=12, anchor="start"), ln(340, yt, 340, 124), battery_v(340, 124, 144), ln(340, 144, 340, yb),
         label(358, 134, "12 V", size=12, anchor="start"), dot(xq + 16, yt), dot(xq + 16, yb)]
    save("q-gate2021-q23", svg(400, 270, *g))


def g2025_25():
    """Four sketches of E_R against R, each rising (or falling) in a straight line up to R = a and then falling off as 1/R^2:
    (i) up to rho0 a/eps0, (ii) up to 2 rho0 a/eps0, (iii) down to -rho0 a/eps0, (iv) down to -2 rho0 a/eps0."""
    g = []
    panels = [("(i)", 1), ("(ii)", 2), ("(iii)", -1), ("(iv)", -2)]
    for k, (name, m) in enumerate(panels):
        ox, oy = 80 + (k % 2) * 250, 90 + (k // 2) * 170
        g += [arrowto(ox, oy, ox + 190, oy, size=5), arrowto(ox, oy + 65, ox, oy - 65, size=5), label(ox + 196, oy + 12, "R", size=12, italic=True),
              label(ox + 6, oy - 70, "E_R", size=12, anchor="start"), label(ox + 95, oy + 80, "Fig. " + name, size=12)]
        a, h = 60, 25 * m
        pts = [(ox, oy), (ox + a, oy - h)] + [(ox + a + i * 6, oy - h * (a / (a + i * 6)) ** 2) for i in range(1, 21)]
        g += [poly(pts, w=1.8), ln(ox + a, oy, ox + a, oy - h, w=1, dash=True), ln(ox, oy - h, ox + a, oy - h, w=1, dash=True),
              label(ox + a, oy + (12 if m > 0 else -12), "a", size=12, italic=True)]
        val = {1: "ρ₀a/ε₀", 2: "2ρ₀a/ε₀", -1: "−ρ₀a/ε₀", -2: "−2ρ₀a/ε₀"}[m]
        g.append(label(ox - 4, oy - h, val, size=11, anchor="end"))
    save("q-gate2025-q25", svg(560, 360, *g))


if __name__ == "__main__":
    for f in (g2007_6, g2008_14, g2011_3, g2012_4, g2013_2, g2013_22, g2014s2_12, g2014s3_8, g2015s1_23, g2015s1_29, g2015s2_32,
              g2017_2_3, g2020_18, g2021_14, g2021_23, g2025_25):
        f()
