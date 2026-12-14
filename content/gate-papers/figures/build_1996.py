"""Figures of GATE EE 1996 (SVG). Run: python3 build_1996.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (prepp.in scan)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import ln, path, label, zig, arrowto, box, battery_h, dot  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def q1_5():
    """Rectangular wave x(t): +1 from 0 to 2 ms, -1 from 2 to 4 ms, repeating (period 4 ms)."""
    x0, y0, u, a = 170, 80, 30, 30   # origin, px per ms, amplitude
    g = [arrowto(20, y0, 330, y0, size=6), arrowto(x0, 140, x0, 15, size=6), label(x0 + 6, 18, "x(t)", size=12, anchor="start"),
         label(334, y0 + 4, "t (ms)", size=11, anchor="start")]
    pts = []
    for k in range(-3, 3):   # each half-period is 2 ms; high on [0, 2) ms
        lvl = y0 - a if k % 2 == 0 else y0 + a
        pts += [(x0 + 2 * k * u, lvl), (x0 + 2 * (k + 1) * u, lvl)]
    d = "M " + " L ".join(f"{px} {py}" for px, py in pts if 35 <= px <= 305)
    g.append(path(d, w=1.8))
    for k, t in [(-4, "−4"), (-2, "−2"), (2, "2"), (4, "4")]:
        g.append(label(x0 + k * u, y0 + 46, t, size=11))
    g.append(label(x0 + 5, y0 + 16, "0", size=11, anchor="start"))
    save("q-gate1996-1-5", svg(380, 150, *g))


def q1_6():
    """Loop: element X at the top, 6 V cell and 1 ohm resistor at the bottom; current i shown clockwise."""
    g = [ln(40, 30, 125, 30), box(150, 30, 50, 26), label(150, 35, "X", size=14), ln(175, 30, 260, 30),
         ln(40, 30, 40, 140), ln(260, 30, 260, 140),
         battery_h(40, 120, 140, plus_left=True), label(80, 172, "6 V", size=12), label(62, 125, "+", size=12),
         ln(120, 140, 170, 140), zig(170, 140, 240, 140, n=6, amp=6, lead=0.15), ln(240, 140, 260, 140),
         label(205, 168, "1 Ω", size=12),
         path("M 125 95 A 28 28 0 0 1 175 95", w=1.4), arrowto(171, 89, 176, 96, size=6), label(150, 74, "i", size=13, italic=True)]
    save("q-gate1996-1-6", svg(300, 190, *g))


def q1_9():
    """Left: a network of linear resistors and independent sources with terminals A, B. Right: its v-i line,
    i = 4 mA at v = 0 and v = 8 V at i = 0."""
    g = [path("M 30 60 C 20 20, 150 10, 180 45 C 200 70, 190 110, 150 118 C 100 128, 20 120, 30 60 Z", w=1.6),
         label(105, 55, "Network of linear", size=11), label(105, 72, "resistors and", size=11), label(105, 89, "independent sources", size=11),
         ln(185, 50, 250, 50), dot(250, 50), label(262, 54, "A", size=12, anchor="start"),
         ln(185, 105, 250, 105), dot(250, 105), label(262, 109, "B", size=12, anchor="start"),
         arrowto(205, 50, 228, 50, size=6), label(216, 40, "i", size=12, italic=True),
         label(244, 70, "+", size=12), label(244, 100, "−", size=12), label(244, 85, "v", size=12, italic=True),
         arrowto(320, 150, 470, 150, size=6), arrowto(330, 160, 330, 20, size=6),
         label(474, 154, "v", size=12, anchor="start", italic=True), label(336, 22, "i", size=12, anchor="start", italic=True),
         ln(330, 40, 450, 150, w=1.8), dot(330, 40), dot(450, 150),
         label(338, 38, "4 mA", size=11, anchor="start"), label(450, 170, "8 V", size=11), label(322, 168, "(0, 0)", size=11)]
    save("q-gate1996-1-9", svg(500, 180, *g))


if __name__ == "__main__":
    q1_5()
    q1_6()
    q1_9()
