"""Concept figures for vector calculus (Engineering Maths, Chapter 4).
Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py. The q-*.svg files belong to exam questions.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from notekit import *  # noqa: E402,F403

OUT = os.path.dirname(os.path.abspath(__file__))
FIGS = {}


def fig(name, w, h):
    def deco(f):
        FIGS[name] = lambda: save(OUT, name, w, h, f())
        return f
    return deco


@fig("vec-grad", 420, 250)
def _():
    cx, cy = 170, 120
    o = []
    for k, r in enumerate((30, 58, 86)):
        o += [ellipse(cx, cy, r * 1.25, r * .85, GREEN, 1.8)]
    o += [dot(cx, cy, GREEN, 3), t(cx, cy - 12, "top", GREEN, 12)]
    a = math.radians(28)
    px, py = cx + 86 * 1.25 * math.cos(a), cy + 86 * .85 * math.sin(a)
    nx, ny = math.cos(a) / 1.25, math.sin(a) / .85
    n = math.hypot(nx, ny)
    nx, ny = nx / n, ny / n
    o += [arrow(px, py, px - 56 * nx, py - 56 * ny, RED, 3), line(px + 56 * ny, py - 56 * nx, px - 56 * ny, py + 56 * nx, BLUE, 1.8, True), dot(px, py)]
    return o + [t(px - 40 * nx + 14, py - 40 * ny - 10, "∇φ", RED, 15, bold=True), t(px + 12, py + 12, "you", size=12, anchor="start"), t(px + 58 * ny + 6, py - 58 * nx, "level way: no rise", BLUE, 12, "start"), t(170, 238, "lines of equal height: the gradient crosses them at 90°", size=12)]


@fig("vec-box", 420, 210)
def _():
    o = [rect(140, 60, 120, 84, BLUE, 2, fill=BLUE, op=0.1), poly([(140, 60), (170, 36), (290, 36), (260, 60)], BLUE, 1.6), poly([(290, 36), (290, 120), (260, 144)], BLUE, 1.6)]
    o += [arrow(60, 102, 136, 102, RED, 2.6), arrow(276, 96, 370, 96, RED, 3.4), t(92, 84, "F_1", RED, bold=True), t(330, 76, "F_1 + change", RED, bold=True), t(200, 158, "Δx", size=13), t(284, 136, "Δy", anchor="start"), t(130, 128, "Δz", anchor="end")]
    return o + [t(210, 190, "surplus = change of F_1 along x × area of the face", bold=True, size=12)]


@fig("vec-curl", 420, 230)
def _():
    o = [rect(110, 40, 140, 120, INK, 1.4, True), arrow(110, 160, 250, 160, BLUE, 2), arrow(250, 160, 250, 40, RED, 3.2), arrow(250, 40, 110, 40, BLUE, 3), arrow(110, 40, 110, 160, RED, 2)]
    o += [t(262, 100, "F_2 larger", RED, 12, "start"), t(98, 100, "F_2", RED, 12, "end"), t(180, 176, "F_1", BLUE, 12), t(180, 26, "F_1 larger, walked against", BLUE, 12), t(180, 200, "Δx"), arc(180, 100, 26, 40, 320, PURPLE, 2.2, end=True), t(180, 100, "turns?", PURPLE, 11)]
    return o + [t(200, 222, "right minus left, bottom minus top", bold=True, size=12)]


@fig("vec-line", 420, 200)
def _():
    P = [(40, 160), (110, 100), (190, 84), (270, 110), (350, 60)]
    o = [path("M40 160 C 80 110 120 84 190 84 S 290 120 350 60", INK, 2.4), dot(40, 160), dot(350, 60), t(28, 172, "A", bold=True), t(364, 54, "B", bold=True)]
    o += [arrow(190, 84, 240, 87, BLUE, 3), t(236, 104, "dr", BLUE, bold=True), arrow(190, 84, 232, 32, RED, 2.6), t(242, 26, "F", RED, 15, bold=True), line(232, 32, 232, 86, INK, 1.2, True), t(216, 74, "θ", size=12), t(200, 184, "push along the way = F cos θ × step", bold=True, size=12)]
    return o


@fig("vec-path", 420, 220)
def _():
    o = [path("M20 180 C 120 176 150 40 230 40 S 340 176 400 180", GREEN, 2.4, GREEN, 0.08)]
    A, B = (90, 158), (230, 40)
    o += [path("M90 158 C 130 150 160 80 230 40", RED, 2.6), path("M90 158 C 200 190 260 120 230 40", BLUE, 2.6), path("M90 158 C 150 176 190 130 190 110 S 200 60 230 40", PURPLE, 2.2)]
    o += [dot(*A), dot(*B), t(78, 146, "A", bold=True), t(230, 24, "B", bold=True), line(230, 40, 330, 40, dash=True), line(90, 158, 330, 158, dash=True), both(320, 40, 320, 158), t(330, 100, "φ(B) − φ(A)", bold=True, anchor="start", size=12), t(210, 206, "every way climbs the same height", size=12)]
    return o


@fig("vec-gauss", 420, 220)
def _():
    o = []
    for i in range(3):
        for j in range(2):
            o.append(rect(110 + i * 66, 40 + j * 66, 66, 66, BLUE, 1.2, fill=BLUE, op=0.07))
    o.append(rect(110, 40, 198, 132, RED, 3))
    for i in (1, 2):
        for j in (0, 1):
            x, y = 110 + i * 66, 73 + j * 66
            o += [arrow(x - 2, y - 6, x + 18, y - 6, INK, 1.6, head=6), arrow(x + 2, y + 6, x - 18, y + 6, INK, 1.6, head=6)]
    for j in (0, 1):
        o += [arrow(308, 73 + j * 66, 344, 73 + j * 66, RED, 2.6), arrow(110, 73 + j * 66, 74, 73 + j * 66, RED, 2.6)]
    for i in range(3):
        o += [arrow(143 + i * 66, 40, 143 + i * 66, 12, RED, 2.6), arrow(143 + i * 66, 172, 143 + i * 66, 198, RED, 2.6)]
    return o + [t(352, 106, "skin", RED, 13, "start", bold=True), t(352, 124, "is left", RED, 12, "start")]


@fig("vec-green", 420, 220)
def _():
    o = [rect(110, 30, 198, 132, RED, 3)]
    for i in range(3):
        for j in range(2):
            cx, cy = 143 + i * 66, 63 + j * 66
            o.append(arc(cx, cy, 20, 30, 330, BLUE, 2, end=True))
    for x in (176, 242):
        o += [line(x, 30, x, 162, INK, 1.2, True)]
    o += [line(110, 96, 308, 96, INK, 1.2, True), head(220, 162, 0, RED, 11), head(308, 90, 90, RED, 11), head(200, 30, 180, RED, 11), head(110, 104, 270, RED, 11)]
    return o + [t(318, 70, "edge", RED, 13, "start", bold=True), t(318, 88, "is left", RED, 12, "start"), t(210, 186, "neighbours walk their common edge", size=12), t(210, 203, "in opposite directions", size=12)]


@fig("vec-map", 450, 220)
def _():
    o = []
    rows = (("small step", "gradient", "end points", GREEN), ("small wheel", "curl", "rim: Stokes", BLUE), ("small box", "divergence", "skin: Gauss", RED))
    for i, (a, b, c, col) in enumerate(rows):
        y = 38 + i * 60
        o += [box(10, y, 110, 40, a, col), arrow(122, y + 20, 160, y + 20), box(164, y, 110, 40, b, col), arrow(276, y + 20, 324, y + 20), box(328, y, 114, 40, c, col)]
    return o + [t(219, 18, "for one point", size=12), t(385, 18, "all added up", size=12)]


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
