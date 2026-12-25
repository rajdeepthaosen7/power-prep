"""Figures of GATE papers whose scan was cut off at an edge, drawn again from the printed paper (Dec 2026).
Each one is written over the scan in its chapter's figures folder. Run: python3 build_redrawn.py"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "..")
sys.path[:0] = [HERE, os.path.join(CONTENT, "tools")]
from svgkit import svg  # noqa: E402
from handkit import (ln, label, zig, dot, odot, gnd, diode, battery_v, npn, opamp, cap_h, cap_v, arrowto, box,  # noqa: E402
                     bumps, coil, vsrc, path, poly)


def save(chapter, name, w, h, g, dx=0, dy=0):
    g = [f'<g transform="translate({dx},{dy})">', *g, "</g>"] if dx or dy else g
    with open(os.path.join(CONTENT, chapter, "figures", name + ".svg"), "w") as f:
        f.write(svg(w, h, *g))


def small(x, y, s, anchor="middle", italic=False):
    return label(x, y, s, size=12, anchor=anchor, italic=italic)


def ring(x, y, r=17, sign=True):
    """A voltage source: a circle, with + on top and - below it when sign is set."""
    c = f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.6"/>'
    return "\n".join([c, label(x - 13, y - r - 7, "+", size=14), label(x - 13, y + r + 8, "−", size=14)]) if sign else c


def dash(x1, y1, x2, y2):
    return ln(x1, y1, x2, y2, w=1, dash=True)


# ---------- diodes ----------

def gate2008_8():
    """Diode model, the clipper and the four waves offered; narrow, so that a phone shows the letters large enough."""
    def pair(y, left, right):
        return [odot(20, y), ln(23.5, y, 50, y), diode(50, y, 100, y, size=14), ln(100, y, 126.5, y), odot(130, y), label(20, y - 15, left, size=15), label(130, y - 15, right, size=15),
                label(168, y, "≡", size=22), odot(206, y)]
    g = [*pair(42, "+", "−"), ln(209.5, 42, 236, 42), ln(236, 29, 236, 55, w=1.8), ln(244, 35, 244, 49, w=3), ln(244, 42, 262, 42), zig(262, 42, 322, 42, n=6, amp=6, lead=0.12),
         ln(322, 42, 336.5, 42), odot(340, 42), label(240, 16, "0.7 V", size=14), label(292, 22, "R_d", size=14),
         *pair(100, "−", "+"), ln(209.5, 100, 252, 100), ln(252, 100, 284, 84), ln(286, 100, 336.5, 100), odot(340, 100)]
    t, b = 162, 272
    g += [vsrc(120, 217, 17), label(94, 217, "10 sin ωt", size=14, anchor="end"), ln(120, 200, 120, t), zig(120, t, 220, t, n=6, amp=6, lead=0.22), label(170, t - 18, "10 kΩ", size=14), ln(220, t, 350, t),
          ln(120, 234, 120, b), ln(120, b, 350, b), dot(230, t), dot(230, b), diode(230, t, 230, 228, size=15), battery_v(230, 224, b), label(250, 249, "5 V", size=14, anchor="start"),
          arrowto(306, 200, 306, t + 8), ln(306, 234, 306, b - 6), label(306, 217, "v_o", size=14), zig(350, t, 350, b, n=6, amp=6, lead=0.25), label(364, 217, "10 kΩ", size=14, anchor="start")]

    def wave(x, y, letter, f, marks):
        """The output against time: one volt is 4.8 px, one cycle is 110 px."""
        pts = [(x + 110 * k / 120, y - 4.8 * f(math.sin(2 * math.pi * k / 120))) for k in range(121)]
        o = [label(x - 50, y - 66, letter, size=15), arrowto(x, y + 60, x, y - 62), arrowto(x, y, x + 142, y), small(x + 140, y + 15, "ωt"),
             small(x - 8, y + 10, "0"), small(x + 47, y + 13, "π"), small(x + 118, y + 13, "2π"), poly(pts)]
        for v, name, k in marks:
            o += [dash(x, y - 4.8 * v, x + k, y - 4.8 * v), label(x - 5, y - 4.8 * v, name, size=13, anchor="end")]
        return o
    g += wave(72, 380, "(A)", lambda v: 5 * v, [(5, "+5 V", 27), (-5, "−5 V", 82)])
    g += wave(292, 380, "(B)", lambda v: 10 * v if 10 * v < 5.7 else 5.7 + (10 * v - 5.7) * 0.22, [(5.7, "+5.7 V", 47), (-10, "−10 V", 82)])
    g += wave(72, 530, "(C)", lambda v: min(10 * v, 5.7), [(5.7, "+5.7 V", 12), (-10, "−10 V", 82)])
    g += wave(292, 530, "(D)", lambda v: 10 * v if 10 * v > -5.7 else -5.7 + (10 * v + 5.7) * 0.22, [(10, "10 V", 27), (-5.7, "−5.7 V", 110)])
    save("analog-digital/05-diodes", "q-gate2008-08", 446, 600, g)


def gate2010_22():
    """Two cells, each through a diode; as printed, the 15 V cell has its long (+) plate at the bottom."""
    g = [battery_v(60, 40, 190), label(38, 115, "10 V", size=14, anchor="end"), ln(60, 40, 80, 40), diode(80, 40, 150, 40, size=16), ln(150, 40, 190, 40), dot(190, 40),
         zig(190, 40, 190, 110, n=6, amp=6, lead=0.14), label(176, 75, "10 kΩ", size=14, anchor="end"), zig(190, 120, 190, 190, n=6, amp=6, lead=0.14), ln(190, 110, 190, 120),
         label(176, 155, "10 kΩ", size=14, anchor="end"), dot(190, 115), ln(190, 115, 222, 115), label(230, 115, "V_o", size=14, anchor="start"),
         zig(190, 40, 280, 40, n=6, amp=6, lead=0.2), label(235, 20, "10 kΩ", size=14), diode(350, 40, 280, 40, size=16), ln(350, 40, 370, 40),
         battery_v(370, 40, 190, plus_top=False), label(392, 115, "15 V", size=14, anchor="start"), ln(60, 190, 370, 190), dot(190, 190), gnd(190, 190)]
    save("analog-digital/05-diodes", "q-gate2010-22", 440, 214, g)


def gate2014_s2_23():
    """Bridge rectifier, capacitor, Rs, Zener and load; the wires cross once without joining, shown by a small hump."""
    xa, xb, t, b, m = 190, 250, 62, 178, 120
    g = [vsrc(80, 120, 18), label(58, 120, "20/√2 V", size=16, anchor="end"), ln(80, 102, 80, 30), ln(80, 30, 220, 30), ln(220, 30, 220, t), ln(xa, t, xb, t),
         ln(80, 138, 80, 214), ln(80, 214, 220, 214), ln(220, 214, 220, b), ln(xa, b, xb, b),
         diode(xa, m, xa, t, size=15), diode(xb, t, xb, m, size=15), diode(xa, m, xa, b, size=15), diode(xb, b, xb, m, size=15),
         ln(xb, m, 282, m), ln(282, m, 282, 30), ln(282, 30, 320, 30), ln(xa, m, 158, m), ln(158, m, 158, 196), ln(158, 196, 212, 196), path("M 212 196 A 8 8 0 0 1 228 196", w=1.5), ln(228, 196, 480, 196),
         dot(310, 30), dot(310, 196), cap_v(310, 30, 196), zig(320, 30, 400, 30, n=6, amp=6, lead=0.2), label(360, 12, "R_s", size=16), ln(400, 30, 480, 30),
         dot(410, 30), dot(410, 196), diode(410, 196, 410, 30, size=16), ln(398.8, 103.4, 394, 98, w=1.8), ln(421.2, 103.4, 426, 109, w=1.8), label(390, 104, "5 V", size=16, anchor="end"), label(390, 124, "1/4 W", size=16, anchor="end"),
         zig(480, 30, 480, 196, n=6, amp=6, lead=0.32), label(494, 113, "R_L", size=16, anchor="start")]
    save("analog-digital/05-diodes", "q-gate2014-s2-23", 528, 224, g)


def gate2021_24():
    """Bridge rectifier with a capacitor filter."""
    x1, x2, t, b = 170, 240, 20, 200
    g = [vsrc(80, 110, 18), label(54, 110, "V_i", size=14, anchor="end"), ln(80, 92, 80, 75), ln(80, 75, x1, 75), dot(x1, 75), ln(80, 128, 80, 145), ln(80, 145, x1 - 8, 145), path(f"M {x1 - 8} 145 A 8 8 0 0 1 {x1 + 8} 145", w=1.5),
         ln(x1 + 8, 145, x2, 145), dot(x2, 145), diode(x1, 75, x1, t, size=15), diode(x2, 75, x2, t, size=15), ln(x1, 75, x1, 150), ln(x2, 75, x2, 150), diode(x1, b, x1, 150, size=15), diode(x2, b, x2, 150, size=15),
         ln(x1, t, 390, t), ln(x1, b, 390, b), dot(x2, t), dot(x2, b), dot(320, t), dot(320, b), cap_v(320, t, b), label(300, 110, "C", size=14, anchor="end"), zig(390, t, 390, b, n=6, amp=6, lead=0.32), label(404, 110, "R", size=14, anchor="start")]
    save("analog-digital/05-diodes", "q-gate2021-24", 440, 220, g)


def gate2022_25():
    """D1 in the upper wire towards the output, D2 in the lower wire back to the input."""
    g = [odot(60, 40), ln(63.5, 40, 120, 40), diode(120, 40, 190, 40, size=20), ln(190, 40, 336.5, 40), odot(340, 40), label(155, 16, "D_1", size=14),
         odot(60, 190), ln(63.5, 190, 120, 190), diode(190, 190, 120, 190, size=20), ln(190, 190, 336.5, 190), odot(340, 190), label(155, 216, "D_2", size=14),
         dot(250, 40), dot(250, 190), zig(250, 40, 250, 190, n=6, amp=8, lead=0.22), label(268, 115, "R_1", size=14, anchor="start"),
         label(60, 62, "+", size=16), label(60, 166, "−", size=16), label(340, 62, "+", size=16), label(340, 166, "−", size=16), label(340, 115, "V_out", size=14),
         label(46, 104, "V_in", size=14, anchor="end"), ln(56, 116, 124, 116), path("M 62 116 q 14 -30 28 0 t 28 0", w=1.8)]
    save("analog-digital/05-diodes", "q-gate2022-25", 390, 232, g)


# ---------- transistors and op-amps ----------

def gate2014_s1_23():
    """Common-emitter amplifier; the emitter resistor is bypassed by C."""
    q, p = npn(250, 150)
    cx, cy = p["c"]; ex, ey = p["e"]; bx, by = p["b"]
    g = [q, odot(cx, 20), label(cx + 10, 20, "+V_CC", size=14, anchor="start"), zig(cx, 23.5, cx, 102, n=6, amp=6, lead=0.2), label(cx - 16, 62, "10k", size=14, anchor="end"), ln(cx, 102, cx, cy), dot(cx, 108),
         cap_h(cx, 330, 108), label(298, 88, "C", size=14), ln(330, 108, 346.5, 108), odot(350, 108), label(360, 108, "v_o", size=14, anchor="start"), label(280, 150, "h_fe = 100", size=14, anchor="start"),
         zig(150, by, bx, by, n=6, amp=6, lead=0.14), label(190, 130, "10k", size=14), cap_h(80, 150, by), label(115, 128, "C", size=14), ln(80, by, 80, 192), vsrc(80, 210, 18), label(56, 210, "v_i", size=14, anchor="end"), ln(80, 228, 80, 262), gnd(80, 262),
         ln(ex, ey, ex, 188), dot(ex, 188), zig(ex, 188, ex, 250, n=6, amp=6, lead=0.12), label(ex - 16, 219, "1k", size=14, anchor="end"), ln(ex, 188, 320, 188), cap_v(320, 188, 250), label(338, 219, "C", size=14, anchor="start"),
         ln(320, 250, ex, 250), dot(ex, 250), ln(ex, 250, ex, 262), gnd(ex, 262)]
    save("analog-digital/06-transistors-amplifiers", "q-gate2014-s1-23", 390, 288, g)


def gate2014_s2_22():
    """Base from 5 V through Rs, collector from another 5 V through Rc."""
    q, p = npn(230, 130)
    cx, cy = p["c"]; ex, ey = p["e"]; bx, by = p["b"]
    g = [q, battery_v(90, by, 230), label(68, 180, "5 V", size=14, anchor="end"), label(108, 164, "+", size=14), zig(90, by, bx, by, n=6, amp=6, lead=0.24), label(140, 110, "R_s = 2 kΩ", size=14),
         ln(cx, cy, cx, 92), zig(cx, 30, cx, 92, n=6, amp=6, lead=0.12), label(cx - 14, 61, "R_c", size=14, anchor="end"), ln(cx, 30, 340, 30), battery_v(340, 30, 230), label(362, 130, "5 V", size=14, anchor="start"), label(358, 113, "+", size=14),
         label(262, 134, "β = 100", size=14, anchor="start"), ln(ex, ey, ex, 230), ln(90, 230, 340, 230), dot(ex, 230)]
    save("analog-digital/06-transistors-amplifiers", "q-gate2014-s2-22", 410, 246, g)


def gate2015_s1_24():
    """Collector-to-base feedback bias."""
    q, p = npn(200, 170)
    cx, cy = p["c"]; ex, ey = p["e"]; bx, by = p["b"]
    g = [q, odot(cx, 34), label(cx, 14, "15 V", size=14), zig(cx, 37.5, cx, 110, n=6, amp=6, lead=0.2), label(cx + 14, 74, "R_C", size=14, anchor="start"), ln(cx, 110, cx, cy), dot(cx, 122), ln(cx, 122, 276.5, 122), odot(280, 122), label(290, 122, "V_C", size=14, anchor="start"),
         zig(100, 122, cx, 122, n=6, amp=6, lead=0.2), label(158, 102, "R_B", size=14), ln(100, 122, 100, by), ln(100, by, bx, by), ln(ex, ey, ex, 214), gnd(ex, 214)]
    save("analog-digital/06-transistors-amplifiers", "q-gate2015-s1-24", 330, 236, g, dx=-10)


def gate2011_12():
    """A difference amplifier feeding an inverting Schmitt trigger."""
    a, p = opamp(170, 100, w=76, h=72)
    b, q = opamp(340, 118, w=76, h=72)
    (xi, yi), (xn, yn), (xo, yo) = p["inv"], p["non"], p["out"]
    (ui, vi), (un, vn), (uo, vo) = q["inv"], q["non"], q["out"]
    res = lambda x1, y1, x2, y2: zig(x1, y1, x2, y2, n=6, amp=6, lead=0.2)
    pins = lambda x, y: [ln(x, y - 21, x, y - 40), label(x + 5, y - 45, "+12 V", size=14, anchor="start"), ln(x, y + 21, x, y + 40), label(x + 5, y + 46, "−12 V", size=14, anchor="start")]
    g = [a, b, *pins(202, 100), *pins(372, 118),
         odot(40, yi), odot(40, yn), res(43.5, yi, 140, yi), res(43.5, yn, 140, yn), label(92, yi - 16, "R", size=16), label(92, yn + 18, "R", size=16), arrowto(28, yn, 28, yi), label(16, 100, "v_i", size=16, anchor="end"),
         dot(140, yi), ln(140, yi, xi, yi), dot(140, yn), ln(140, yn, xn, yn), res(140, yn, 140, 190), label(154, 156, "R", size=16, anchor="start"), gnd(140, 190),
         ln(140, yi, 140, 26), res(140, 26, 270, 26), label(205, 9, "R", size=16), ln(270, 26, 270, yo), dot(270, yo), ln(xo, yo, ui, vi),
         ln(un, vn, 316, vn), ln(316, vn, 316, 200), dot(316, 200), res(236, 200, 316, 200), label(276, 218, "R", size=16), gnd(236, 200), res(316, 200, 440, 200), label(378, 218, "R", size=16), ln(440, 200, 440, vo), dot(440, vo),
         ln(uo, vo, 470, vo), odot(473.5, vo), label(484, vo, "v_o", size=16, anchor="start"), arrowto(473.5, 176, 473.5, 130), odot(473.5, 184), ln(473.5, 187.5, 473.5, 192), gnd(473.5, 192)]
    save("analog-digital/07-op-amps", "q-gate2011-12", 524, 230, g, dx=6)


# ---------- circuits, control, power electronics, signals ----------

def tilted(x1, y1, x2, y2, long=30, wide=15):
    """A box resistor along a slanted line."""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    mx, my, h, w = (x1 + x2) / 2, (y1 + y2) / 2, long / 2, wide / 2
    c = [(mx + s * ux * h - t * uy * w, my + s * uy * h + t * ux * w) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return "\n".join([ln(x1, y1, mx - ux * h, my - uy * h), ln(mx + ux * h, my + uy * h, x2, y2), poly(c, w=1.6, close=True)])


def gate2022_21():
    """Star source ABC and star load, joined by three wires; n and n' are not joined."""
    n, m = (130, 118), (340, 118)
    g = [dot(*n, r=4), dot(*m, r=4), label(146, 112, "n", size=14, italic=True), label(358, 112, "n′", size=14, italic=True),
         ln(130, 118, 130, 86), vsrc(130, 68, 18), ln(130, 50, 130, 20), ln(130, 20, 340, 20), ln(340, 20, 340, 40), tilted(340, 40, 340, 118), label(158, 70, "E_A", size=14, anchor="start"), label(116, 44, "+", size=15), label(356, 80, "Z_A", size=14, anchor="start"),
         ln(130, 118, 159, 135), vsrc(175, 144, 18), ln(191, 153, 208, 162), ln(208, 162, 290, 162), tilted(290, 162, 340, 118), label(184, 116, "E_B", size=14, anchor="start"), label(210, 148, "+", size=15), label(294, 128, "Z_B", size=14, anchor="end"),
         ln(130, 118, 101, 135), vsrc(85, 144, 18), ln(69, 153, 46, 166), ln(46, 166, 46, 200), ln(46, 200, 390, 200), ln(390, 200, 390, 162), tilted(340, 118, 390, 162), label(76, 116, "E_C", size=14, anchor="end"), label(50, 148, "+", size=15), label(388, 132, "Z_C", size=14, anchor="start")]
    save("electric-circuits/11-three-phase", "q-gate2022-21", 430, 214, g)


def gate2015_s2_35():
    """Polar plots of G1 and G2, and the four plots offered for their product."""
    def axes(x, y, name=None):
        o = [arrowto(x - 62, y, x + 72, y), arrowto(x, y + 58, x, y - 58), small(x + 70, y + 14, "Re"), small(x - 14, y - 54, "Im")]
        return o + ([label(x - 96, y - 52, name, size=14)] if name else [])
    thick = lambda x1, y1, x2, y2: ln(x1, y1, x2, y2, w=5)
    up = lambda x, y: [small(x + 14, y - 28, "ω"), arrowto(x + 26, y - 22, x + 26, y - 40, size=5), small(x + 14, y - 46, "∞")]
    down = lambda x, y: [small(x + 14, y + 28, "ω"), arrowto(x + 26, y + 22, x + 26, y + 40, size=5), small(x + 14, y + 46, "0")]
    a, b = 120, 350
    g = [*axes(a, 70), thick(a, 70, a, 120), *down(a, 70), label(a - 12, 98, "G_{1}(s)", size=13, anchor="end"), small(a + 46, 42, "ω = ∞"), arrowto(a + 28, 48, a + 5, 66, size=5),
         *axes(b, 70), thick(b, 70, b, 20), *up(b, 70), label(b - 12, 44, "G_{2}(s)", size=13, anchor="end"), small(b + 50, 98, "ω = 0"), arrowto(b + 28, 92, b + 5, 75, size=5)]
    y1, y2 = 220, 370
    g += [*axes(a, y1, "(A)"), thick(a - 56, y1, a, y1), small(a + 46, y1 - 28, "ω = 0"), arrowto(a + 28, y1 - 22, a + 5, y1 - 5, size=5), small(a - 54, y1 + 16, "∞"), arrowto(a - 28, y1 + 16, a - 44, y1 + 16, size=5), small(a - 18, y1 + 16, "ω"),
          *axes(b, y1, "(B)"), dot(b + 36, y1, r=4.5), small(b + 36, y1 + 16, "1"),
          *axes(a, y2, "(C)"), dot(a, y2, r=4.5),
          *axes(b, y2, "(D)"), thick(b, y2 - 50, b, y2 + 50), *up(b, y2), *down(b, y2)]
    save("control-systems/05-frequency-response", "q-gate2015-s2-35", 460, 436, g)


def gate2018_23():
    """Supply voltage and the current of a semi-converter fired at 30 degrees, two cycles."""
    big = lambda x, y, t, anchor="middle": label(x, y, t, size=15, anchor=anchor)
    x0, y, one = 90, 100, 190     # start, zero line, one cycle in px
    X = lambda deg: x0 + one * deg / 360
    sine = [(X(d), y - 66 * math.sin(math.radians(d))) for d in range(0, 721, 6)]
    cur = [(X(d), y - 26 * v) for d, v in ((0, 0), (30, 0), (30, 1), (180, 1), (180, 0), (210, 0), (210, -1), (360, -1), (360, 0), (390, 0), (390, 1), (540, 1), (540, 0), (570, 0), (570, -1), (720, -1), (720, 0))]
    g = [arrowto(x0, y + 60, x0, y - 82), arrowto(x0, y, X(720) + 34, y), label(X(720) + 26, y + 16, "ωt", size=15), big(x0 - 8, y + 9, "0"), big(x0 - 8, y - 78, "voltage and", "end"), big(x0 - 8, y - 64, "current", "end"),
         poly(sine, w=1.4), poly(cur, w=2.2), label(X(135) + 4, y - 74, "V_m sin(ωt)", size=15, anchor="start"),
         dash(X(30), y - 30, X(30), y + 30), big(X(30) + 2, y + 40, "30°"), dash(X(180), y, X(180), y + 44), big(X(180) - 6, y + 54, "180°"), dash(X(210), y, X(210), y + 78), big(X(210), y + 88, "210°"),
         big(X(105), y - 13, "I_0"), arrowto(X(105) - 20, y, X(105) - 20, y - 26, size=5), arrowto(X(105) - 20, y - 26, X(105) - 20, y, size=5),
         big(X(290), y + 13, "I_0"), arrowto(X(290) - 20, y, X(290) - 20, y + 26, size=5), arrowto(X(290) - 20, y + 26, X(290) - 20, y, size=5)]
    save("power-electronics/03-controlled-rectifiers", "q-gate2018-23", 520, 196, g)


def gate2007_10():
    """A triangular spectrum that ends at 1 kHz, and the four spectra offered after sampling every 1 ms."""
    x, w = 260, 50
    g = [ln(x - 110, 80, x + 130, 80), arrowto(x, 84, x, 12), poly([(x - w, 80), (x, 32), (x + w, 80)]), label(x + 10, 16, "|U(jω)|", size=14, anchor="start"), small(x + w, 95, "1 kHz"), small(x + 128, 94, "ω")]
    ys = (190, 290, 390, 490)
    for y, s in zip(ys, "ABCD"):
        g += [label(40, y - 44, f"({s})", size=14), ln(90, y, 440, y), arrowto(x, y + 4, x, y - 68), small(438, y + 14, "ω"), label(x + 10, y - 66, "|U*(jω)|", size=13, anchor="start")]
    a, b, c, d = ys
    g += [poly([(x - 3 * w - 12, a - 12)] + [(x + k * w, a - (48 if k % 2 == 0 else 0)) for k in range(-3, 4)] + [(x + 3 * w + 12, a - 12)]), ln(100, b - 48, 420, b - 48, w=1.8),
          poly([(x - w, c), (x, c - 48), (x + w, c)]), poly([(x - 90, d - 40)] + [(x + k * 25, d - (48 if k % 2 == 0 else 24)) for k in range(-3, 4)] + [(x + 90, d - 40)])]
    save("signals-systems/06-sampling-dtft", "q-gate2007-10", 470, 512, g)


# ---------- power systems ----------

def gate2018_8():
    """Three sources joined by R-L links."""
    t, b = 40, 200
    g = [ln(90, t, 100, t), zig(100, t, 160, t, n=6, amp=6, lead=0.14), bumps(170, t, 220, n=4), ln(160, t, 170, t), ln(220, t, 250, t), dot(250, t), ln(250, t, 280, t), bumps(280, t, 330, n=4), ln(330, t, 340, t),
         zig(340, t, 400, t, n=6, amp=6, lead=0.14), ln(400, t, 410, t), ln(90, b, 410, b), dot(250, b)]
    g += [label(x, 18, s, size=14, italic=True) for x, s in ((130, "R"), (195, "L"), (305, "L"), (370, "R"))]
    for k, x in enumerate((90, 250, 410), 1):
        g += [ln(x, t, x, 123), ring(x, 140), ln(x, 157, x, b), label(x - 26, 140, f"v_{{{k}}}(t)", size=14, anchor="end"), arrowto(x + 18, 104, x + 18, 64, size=8), label(x + 28, 84, f"P_{k}", size=14, anchor="start")]
    save("power-systems/07-power-flow-compensation", "q-gate2018-08", 460, 214, g)


def star(x, y, s, earth):
    """The star sign beside a machine, its neutral earthed through a reactance on the side s (-1 left, 1 right)."""
    n = (x, y)
    return [ln(x, y, x, y - 13), ln(x, y, x - 10, y + 8), ln(x, y, x + 10, y + 8), ln(x, y, x + 24 * s, y), coil(x + 24 * s, y, y + 30, turns=4, side=s), gnd(x + 24 * s, y + 30), label(x + 40 * s, y + 14, earth, size=16, anchor="end" if s < 0 else "start")]


def trafo(x, y):
    """Two windings side by side, as in a one-line diagram."""
    return [coil(x - 5, y - 26, y + 26, turns=4, side=1), coil(x + 5, y - 26, y + 26, turns=4, side=-1), ln(x - 24, y - 26, x - 5, y - 26), ln(x - 24, y + 26, x - 5, y + 26), ln(x + 5, y - 26, x + 24, y - 26), ln(x + 5, y + 26, x + 24, y + 26)]


def gate2014_s1_16():
    """(a) the two-bus system, (b) its zero sequence network; the dots are the ends of the two gaps."""
    big = lambda x, y, t: label(x, y, t, size=16)
    y = 60
    g = [*star(78, y, -1, "X_Gn"), vsrc(116, y, 17), ln(133, y, 192, y), ln(160, y - 32, 160, y + 32, w=2.6), big(160, 14, "Bus 1"), *trafo(208, y), big(208, 14, "T_1"),
         ln(214, y, 354, y), *trafo(368, y), big(368, 14, "T_2"), ln(384, y, 443, y), ln(416, y - 32, 416, y + 32, w=2.6), big(416, 14, "Bus 2"), vsrc(460, y, 17), *star(498, y, 1, "X_Mn"), label(288, 122, "(a)", size=16)]
    t, b = 170, 250
    g += [ln(90, t, 120, t), bumps(120, t, 160), ln(160, t, 180, t), bumps(180, t, 220), ln(220, t, 236, t), dot(236, t), dot(250, t), ln(250, t, 262, t), bumps(262, t, 302), ln(302, t, 322, t), bumps(322, t, 362), ln(362, t, 392, t), dot(392, t),
          dot(406, t), ln(406, t, 420, t), bumps(420, t, 460), ln(460, t, 486, t), ln(376, t, 376, b), ln(90, t, 90, 190), coil(90, 190, 230, turns=4, side=-1), ln(90, 230, 90, b), ln(486, t, 486, 190), coil(486, 190, 230, turns=4, side=1), ln(486, 230, 486, b), ln(90, b, 486, b),
          label(72, 210, "3X_Gn", size=16, anchor="end"), label(504, 210, "3X_Mn", size=16, anchor="start"), label(288, 272, "(b)", size=16)]
    g += [label(x, 148, s, size=16) for x, s in ((140, "X_0G"), (200, "X_0T1"), (282, "X_0L"), (342, "X_0T2"), (440, "X_0M"))]
    save("power-systems/14-unsymmetrical-faults", "q-gate2014-s1-16", 580, 286, g)


def gate2023_20():
    """Three buses, two parallel lines, breakers B1 to B9 and two loads."""
    big = lambda x, y, t: label(x, y, t, size=16)
    br = lambda x, y, s, up=True: [box(x, y, 11, 11), label(x, y - 21 if up else y + 22, s, size=16)]
    num = lambda x, y, s: [f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/>', label(x, y + 1, s, size=16)]
    load = lambda x1, x2, y: [ln(x1, y, x2, y, w=3), arrowto(x2, y - 1, x2, y + 34, w=3, size=11), label(x2 + 10, y + 18, "R-L", size=16, anchor="start", italic=True), label(x2 + 10, y + 34, "load", size=16, anchor="start")]
    g = [vsrc(34, 96, 18), ln(52, 96, 70.5, 96), *br(76, 96, "B_9"), ln(81.5, 96, 104, 96), ln(104, 46, 104, 146, w=3), *num(104, 26, "1"),
         ln(104, 70, 126.5, 70), *br(132, 70, "B_1"), ln(137.5, 70, 246.5, 70), *br(252, 70, "B_3"), ln(257.5, 70, 280, 70), big(192, 56, "Line 1"),
         ln(104, 122, 126.5, 122), *br(132, 122, "B_2"), ln(137.5, 122, 246.5, 122), *br(252, 122, "B_4"), ln(257.5, 122, 280, 122), big(192, 137, "Line 2"),
         ln(280, 46, 280, 186, w=3), *num(280, 26, "2"), ln(280, 96, 302.5, 96), *br(308, 96, "B_5"), ln(313.5, 96, 426.5, 96), *br(432, 96, "B_7"), big(370, 82, "Line 3"), ln(437.5, 96, 460, 96), ln(460, 70, 460, 122, w=3), *num(460, 50, "3"),
         ln(460, 96, 478.5, 96), *br(484, 96, "B_8"), *load(489.5, 512, 96), ln(280, 164, 302.5, 164), *br(308, 164, "B_6"), *load(313.5, 336, 164)]
    save("power-systems/15-protection", "q-gate2023-20", 560, 210, g)


def gate2015_s2_26():
    """Generator and infinite bus joined by two lines, one of them opened, and the four rotor-angle curves."""
    big = lambda x, y, t, anchor="middle": label(x, y, t, size=14, anchor=anchor)
    g = [vsrc(34, 74, 20), big(8, 14, "Synchronous generator", "start"), big(34, 110, "E∠δ"), ln(54, 74, 70, 74), bumps(70, 74, 114, n=4), big(92, 54, "X_s"), ln(114, 74, 150, 74), ln(150, 38, 150, 114, w=2.4),
         ln(150, 52, 164, 52), ln(164, 52, 180, 40), odot(164, 52, 2), odot(184, 52, 2), ln(186, 52, 226, 52), bumps(226, 52, 270, n=4), ln(270, 52, 306, 52), odot(308, 52, 2), odot(328, 52, 2), ln(328, 52, 312, 40), ln(330, 52, 344, 52), big(248, 32, "Line 1"),
         ln(150, 98, 226, 98), bumps(226, 98, 270, n=4), ln(270, 98, 344, 98), big(248, 116, "Line 2"), ln(344, 38, 344, 114, w=2.4), *[ln(344, y, 354, y - 9, w=1.2) for y in range(48, 118, 10)], big(362, 62, "Infinite bus", "start"), big(362, 86, "1∠0", "start")]

    def swing(x, zero, letter, before, after, top, bottom, lt):
        """delta against time: level before t1, then a dying swing about the level after."""
        t1 = 34
        pts = [(x + t1 + k * 1.2, zero - (after + (before - after) * math.cos(2 * math.pi * k / 24) * math.exp(-k / 150))) for k in range(91)]
        return [label(x - 46, top + 6, letter, size=15), arrowto(x, bottom, x, top), label(x - 12, top + 8, "δ", size=15), arrowto(x, zero, x + 158, zero), small(x + 146, zero + (-13 if letter == "(D)" else 15), "time"), label(x - 5, zero, "δ = 0", size=13, anchor="end"),
                ln(x, zero - before, x + t1, zero - before, w=1.8), poly(pts), dash(x + t1, zero, x + t1, zero - before), label(x + t1, zero + lt, "t_1", size=13)]
    a, b = 54, 276
    g += swing(a, 294, "(A)", 45, 84, 150, 306, 15) + swing(b, 252, "(B)", 60, 24, 150, 306, 15)
    g += swing(a, 366, "(C)", -42, -82, 336, 500, -14) + swing(b, 384, "(D)", -60, -24, 336, 500, -14)
    save("power-systems/12-stability", "q-gate2015-s2-26", 460, 508, g, dx=10)


if __name__ == "__main__":
    for f in (gate2008_8, gate2010_22, gate2014_s2_23, gate2021_24, gate2022_25, gate2014_s1_23, gate2014_s2_22, gate2015_s1_24, gate2011_12, gate2022_21, gate2015_s2_35,
              gate2018_23, gate2007_10, gate2018_8, gate2014_s1_16, gate2023_20, gate2015_s2_26):
        f()
