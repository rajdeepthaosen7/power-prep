"""Concept figures for time-varying fields (Fields, Chapter 4).
Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py.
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


@fig("em4-magnet", 470, 200)
def _():
    o = []
    for i, (n, d) in enumerate((("push in", 1), ("at rest", 0), ("pull out", -1))):
        x = 10 + i * 155
        o += [rect(x, 40, 28, 24, BLUE, 1.6, fill=BLUE, op=0.2), rect(x + 28, 40, 28, 24, RED, 1.6, fill=RED, op=0.2), t(x + 14, 52, "S", BLUE, 12, bold=True), t(x + 42, 52, "N", RED, 12, bold=True)]
        for k in range(5):
            o.append(ellipse(x + 80 + k * 10, 52, 6, 24, ORANGE, 2))
        if d:
            o.append(arrow(x + (6 if d > 0 else 50), 22, x + (50 if d > 0 else 6), 22, INK, 2))
        o += [line(x + 78, 76, x + 78, 100), line(x + 122, 76, x + 122, 100), circle(x + 100, 122, 26, INK, 2), line(x + 78, 100, x + 80, 106), line(x + 122, 100, x + 120, 106)]
        a = 90 - 45 * d
        o += [arrow(x + 100, 134, *pol(x + 100, 134, 28, a), RED if d else INK, 2.2, head=7), t(x + 78, 176, n, bold=True)]
    return o


@fig("em4-rod", 400, 200)
def _():
    o = [into(x, y, GREEN, 7) for x in range(60, 330, 45) for y in (60, 100, 140)]
    o += [line(40, 35, 340, 35, w=3), line(40, 165, 340, 165, w=3), line(40, 35, 40, 165, w=3), rect(214, 35, 44, 130, RED, sw=0, fill=RED, op=0.2), line(214, 28, 214, 172, BLUE, 6), arrow(258, 100, 306, 100, RED, 2.4), t(290, 86, "u", RED, bold=True), t(200, 120, "rod", BLUE, 12, "end"), both(214, 184, 258, 184, RED), t(236, 194, "u × 1 s", RED, 11), both(356, 35, 356, 165), t(370, 100, "l"), t(120, 18, "B into the page", GREEN, 12)]
    return o


@fig("em4-gap", 440, 220)
def _():
    o = [arrow(20, 110, 130, 110, INK, 2.4), t(50, 94, "I"), line(130, 110, 190, 110, w=2.4), line(190, 50, 190, 170, w=5), line(270, 50, 270, 170, w=5), arrow(270, 110, 400, 110, INK, 2.4), t(380, 94, "I")]
    o += [ellipse(120, 110, 14, 52, BLUE, 2.4, fill=BLUE, op=0.15), t(108, 44, "surface 1: I passes", BLUE, 12), path("M120 58 C 180 10 236 30 236 110 C 236 190 180 210 120 162", RED, 2.2, fill=RED, op=0.08), t(240, 26, "surface 2: only a growing field", RED, 12, "start")]
    for y in (66, 88, 132, 154):
        o.append(arrow(194, y, 266, y, PURPLE, 1.8))
    o += [t(230, 194, "D grows", PURPLE, 12), t(186, 62, "+", RED, 15, "end"), t(276, 62, "−", BLUE, 15, "start")]
    return o


@fig("em4-wave", 460, 230)
def _():
    ox, oy, L = 40, 120, 380
    o = [arrow(ox, oy, ox + L, oy, INK, 1.6), t(ox + L - 6, oy + 18, "travels")]
    E = [(ox + x, oy - 75 * math.sin(2 * math.pi * x / 170)) for x in range(0, 341, 4)]
    H = [(ox + x - 34 * math.sin(2 * math.pi * x / 170), oy + 34 * math.sin(2 * math.pi * x / 170)) for x in range(0, 341, 4)]
    for x in range(10, 341, 16):
        s = math.sin(2 * math.pi * x / 170)
        o += [line(ox + x, oy, ox + x, oy - 75 * s, RED, 1), line(ox + x, oy, ox + x - 34 * s, oy + 34 * s, BLUE, 1)]
    o += [poly(E, RED, 2.6), poly(H, BLUE, 2.6), t(ox + 42, 30, "E", RED, 16, bold=True), t(ox - 6, oy + 48, "H", BLUE, 16, bold=True), both(ox + 42, 206, ox + 212, 206), t(ox + 127, 220, "λ")]
    return o


@fig("em4-skin", 470, 200)
def _():
    o = [circle(100, 95, 72, INK, 2)]
    for r, op in ((72, .5), (64, .35), (55, .22), (44, .12)):
        o.append(circle(100, 95, r - 4, RED, 8 if r > 50 else 7, op=0).replace('stroke-width="8"', f'stroke-width="8" stroke-opacity="{op}"').replace('stroke-width="7"', f'stroke-width="8" stroke-opacity="{op}"'))
    o += [t(100, 95, "little", size=12), t(100, 184, "AC crowds under the skin", size=12), axes(240, 160, 170, 140, "depth", "J"), curve(lambda x: (240 + x, 160 - 115 * math.exp(-x / 45)), 0, 160, color=RED, w=2.6), line(285, 160, 285, 160 - 115 / math.e, dash=True), line(240, 160 - 115 / math.e, 285, 160 - 115 / math.e, dash=True), t(285, 176, "δ", bold=True), t(232, 160 - 115 / math.e, "37 %", size=11, anchor="end"), t(232, 45, "100 %", size=11, anchor="end")]
    return o


@fig("em4-wall", 430, 210)
def _():
    o = [line(20, 180, 380, 180, w=4), line(200, 180, 200, 40, dash=True, w=1), t(212, 44, "normal", size=12, anchor="start")]
    a = math.radians(40)
    d = (math.sin(a), math.cos(a))
    for i in range(3):
        x = 110 + i * 90
        o.append(line(x, 180, x + 120 * math.cos(a), 180 - 120 * math.sin(a), BLUE, 2))
    lam = 90 * math.sin(a)
    o += [arrow(200 - 125 * d[0], 180 - 125 * d[1], 198, 178, RED, 2.6), arc(200, 180, 50, 90, 130), t(184, 118, "θ"), both(200, 194, 290, 194), t(300, 196, "λ / sin θ, longer", INK, 12, "start")]
    o += [both(290 + 40 * math.cos(a), 180 - 40 * math.sin(a), 290 + 40 * math.cos(a) - lam * d[0], 180 - 40 * math.sin(a) - lam * d[1], GREEN), t(318, 122, "λ", GREEN, 14, bold=True)]
    return o


@fig("em4-map", 460, 260)
def _():
    o = [box(10, 10, 200, 50, ["changing B makes E", "Faraday"], BLUE), box(250, 10, 200, 50, ["changing D makes H", "Maxwell"], RED), arrow(211, 26, 248, 26, INK), arrow(249, 46, 212, 46, INK)]
    o += [box(10, 104, 200, 44, ["generator, transformer,", "eddy currents"], BLUE, 12), box(250, 104, 200, 44, ["current through", "the capacitor"], RED, 12), arrow(110, 61, 110, 102), arrow(350, 61, 350, 102)]
    o += [box(130, 176, 200, 34, "wave, c = 1/√(μ₀ε₀)", GREEN), box(130, 222, 200, 32, "in metal: skin depth δ", ORANGE), arrow(230, 62, 230, 174, GREEN), arrow(230, 211, 230, 221, head=6)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
