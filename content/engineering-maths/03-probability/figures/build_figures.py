"""Concept figures for probability (Maths, Chapter 3). Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py."""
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


@fig("pr-venn", 360, 190)
def _():
    return [rect(10, 10, 340, 170, INK, 1.4), circle(140, 90, 62, BLUE, 2, fill=BLUE, op=0.18), circle(215, 90, 62, RED, 2, fill=RED, op=0.18), t(110, 90, "A", BLUE, 16, bold=True), t(246, 90, "B", RED, 16, bold=True), t(178, 84, "both", size=12), t(178, 100, "2 ×", size=12, bold=True), t(330, 26, "S"), t(180, 168, "A + B − both", bold=True)]


@fig("pr-tree", 460, 240)
def _():
    o = [dot(30, 120, INK, 5), t(30, 98, "1000", bold=True)]
    for y, n, c, p, g, b, pb in ((60, 600, BLUE, "60 %", 588, 12, "2 %"), (180, 400, GREEN, "40 %", 380, 20, "5 %")):
        o += [arrow(36, 118 if y < 120 else 122, 142, y, c), t(80, y + (18 if y < 120 else -16), p, c, 12), rect(144, y - 16, 72, 32, c, 1.6, fill=c, op=0.12, rx=6), t(180, y, n, c, bold=True), t(180, y - 28 if y < 120 else y + 28, "machine 1" if y < 120 else "machine 2", c, 12)]
        o += [arrow(217, y, 310, y - 24), arrow(217, y, 310, y + 24, RED), t(345, y - 24, f"{g} good", size=12), t(345, y + 24, f"{b} bad", RED, bold=True), t(262, y + 28, pb, RED, 12)]
    o += [line(396, 76, 412, 76, RED), line(396, 212, 412, 212, RED), line(412, 76, 412, 212, RED), t(420, 134, "32", RED, 16, "start", bold=True), t(420, 152, "bad", RED, 12, "start")]
    return o


@fig("pr-pdf", 480, 210)
def _():
    g = lambda x: math.exp(-((x - 95) / 42) ** 2 / 2)
    o = [axes(20, 170, 195, 150, "x", "f(x)"), poly([(20 + x, 170 - 110 * g(x)) for x in range(80, 131, 2)] + [(150, 170), (100, 170)], RED, fill=RED, op=0.25, close=True, w=0), curve(lambda x: (20 + x, 170 - 110 * g(x)), 0, 190, color=BLUE, w=2.4)]
    o += [t(100, 186, "a", RED), t(150, 186, "b", RED), t(124, 140, "P", RED, bold=True), t(110, 203, "area = probability", size=12)]
    F, s = [], 0
    tot = sum(g(x) for x in range(0, 190, 2))
    for x in range(0, 190, 2):
        s += g(x) / tot
        F.append((255 + x, 170 - 110 * s))
    o += [axes(255, 170, 195, 150, "x", "F(x)"), poly(F, GREEN, 2.4), line(255, 60, 445, 60, dash=True, w=1), t(244, 60, "1"), t(350, 203, "area so far, from 0 to 1", size=12)]
    return o


@fig("pr-balance", 420, 160)
def _():
    o = [line(40, 90, 380, 90, w=4)]
    for x, p, r in ((70, "0.5", 22), (190, "0.3", 17), (340, "0.2", 14)):
        o += [circle(x, 90 - r - 2, r, BLUE, 1.8, fill=BLUE, op=0.2), t(x, 90 - r - 2, p, BLUE, 12, bold=True)]
    m = 70 * .5 + 190 * .3 + 340 * .2
    o += [poly([(m, 93), (m - 14, 120), (m + 14, 120)], RED, 2, fill=RED, op=0.3, close=True), t(m, 136, "mean", RED, bold=True), t(70, 106, "x_1"), t(200, 106, "x_2"), t(340, 106, "x_3")]
    return o


@fig("pr-shapes", 470, 170)
def _():
    o = []
    for x0, n in ((15, "uniform"), (170, "exponential"), (325, "normal")):
        o += [arrow(x0, 120, x0 + 135, 120, w=1.2), t(x0 + 65, 150, n, bold=True)]
    o += [poly([(15, 120), (40, 120), (40, 70), (120, 70), (120, 120), (140, 120)], BLUE, 2.4), t(40, 134, "a", size=12), t(120, 134, "b", size=12), t(80, 58, "1/(b − a)", BLUE, 12)]
    o += [line(180, 120, 180, 30, RED, 2.4), curve(lambda x: (180 + x, 120 - 90 * math.exp(-x / 32)), 0, 118, color=RED, w=2.4), t(222, 40, "λ e^(−λx)", RED, 12, "start"), line(212, 120, 212, 87, dash=True, w=1), t(212, 134, "1/λ", size=12)]
    o += [curve(lambda x: (390 + x, 120 - 90 * math.exp(-(x / 22) ** 2 / 2)), -62, 62, color=GREEN, w=2.4), line(390, 120, 390, 30, dash=True, w=1), t(390, 134, "μ", size=12), both(390, 66, 412, 66, GREEN), t(420, 58, "σ", GREEN)]
    return o


@fig("pr-meet", 300, 260)
def _():
    x, y, s = 50, 215, 180
    P = lambda a, b: (x + s * a, y - s * b)
    return [poly([P(0, 0), P(.25, 0), P(1, .75), P(1, 1), P(.75, 1), P(0, .25)], GREEN, 1.6, fill=GREEN, op=0.25, close=True), rect(x, y - s, s, s, INK, 2), line(*P(0, 0), *P(1, 1), dash=True, w=1), t(*P(.5, .5), "meet", GREEN, 14, bold=True), t(*P(.75, .22), "miss", RED), t(*P(.22, .78), "miss", RED), t(x + s / 2, 246, "time of A (60 min)", size=12), t(*P(.12, -.07), "15", size=12), both(*P(.27, -.07), *P(1, -.07)), t(26, y - 22, "15", size=12), t(26, y - s / 2 - 20, "B", bold=True)]


@fig("pr-corr", 330, 230)
def _():
    o = [rect(30, 20, 270, 180, INK, 1.2), line(165, 20, 165, 200, dash=True), line(30, 110, 300, 110, dash=True)]
    for a, b in ((60, 170), (80, 150), (100, 160), (120, 128), (140, 136), (150, 100), (175, 118), (190, 88), (210, 96), (230, 66), (250, 78), (275, 44), (120, 90), (205, 130)):
        o.append(dot(a, b, BLUE, 4))
    o += [t(282, 34, "+", GREEN, 22, bold=True), t(46, 188, "+", GREEN, 22, bold=True), t(46, 36, "−", RED, 24, bold=True), t(284, 188, "−", RED, 24, bold=True), t(165, 214, "mean of x", size=12)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
