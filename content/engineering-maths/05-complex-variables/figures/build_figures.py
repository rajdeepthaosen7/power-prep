"""Concept figures for complex variables (Engineering Maths, Chapter 5). Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py. The q-*.svg files belong to exam questions."""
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


def plane(cx, cy, r, re="Re", im="Im"):
    return line(cx - r, cy, cx + r, cy, w=1.2) + arrow(cx + r - 8, cy, cx + r + 4, cy, w=1.2) + line(cx, cy + r, cx, cy - r, w=1.2) + arrow(cx, cy - r + 8, cx, cy - r - 4, w=1.2) + t(cx + r + 16, cy, re, size=12) + t(cx + 14, cy - r - 2, im, size=12)


@fig("cv-turn", 400, 240)
def _():
    o = [plane(190, 125, 100), circle(190, 125, 76, "#9aa0b0", 1.2, True), arrow(190, 125, 266, 125, BLUE, 3), arrow(190, 125, 190, 49, RED, 3), arrow(190, 125, 114, 125, GREEN, 3)]
    o += [arc(190, 125, 46, 6, 84, PURPLE, 2, end=True), arc(190, 125, 46, 96, 174, PURPLE, 2, end=True), t(236, 78, "× i", PURPLE, 14, bold=True), t(144, 78, "× i", PURPLE, 14, bold=True), t(268, 142, "1", BLUE, 14, bold=True), t(204, 46, "i", RED, 14, "start", bold=True), t(110, 142, "−1", GREEN, 14, bold=True)]
    return o


@fig("cv-roots", 400, 240)
def _():
    o = [plane(190, 125, 100), circle(190, 125, 76, "#9aa0b0", 1.4, True)]
    for a, n in ((60, "60°"), (180, "180°"), (300, "300°")):
        x, y = pol(190, 125, 76, a)
        o += [arrow(190, 125, x, y, BLUE, 2.6)]
        lx, ly = pol(190, 125, 98, a)
        o += [t(lx + (-8 if a == 180 else 0), ly + (-12 if a == 180 else 0), n, BLUE, 13, bold=True)]
    return o + [arc(190, 125, 30, 64, 176, RED, 2, end=True), t(150, 88, "120°", RED, 12), t(306, 60, "all have", size=12), t(306, 76, "length 2", size=12)]


@fig("cv-cr", 420, 200)
def _():
    o = [dot(210, 100, INK, 5), arrow(80, 100, 200, 100, BLUE, 3), arrow(210, 184, 210, 112, RED, 3), t(224, 86, "z", italic=True, size=15), t(136, 84, "along x:", BLUE, 12), t(136, 118, "u_x + i v_x", BLUE, 14, bold=True), t(224, 150, "along y:", RED, 12, "start"), t(224, 168, "v_y − i u_y", RED, 14, "start", bold=True)]
    return o + [t(320, 92, "must be equal", GREEN, 13, bold=True), t(320, 112, "= f′(z)", GREEN, 13)]


@fig("cv-shrink", 440, 210)
def _():
    o = [path("M30 100 C 30 30 120 20 180 40 S 220 170 140 176 S 30 160 30 100", BLUE, 2.6, BLUE, .05), head(112, 27, 180, BLUE, 11)]
    P = ((90, 90), (150, 124))
    for x, y in P:
        o += [dot(x, y, RED, 4)]
    o += [t(90, 74, "pole", RED, 12), t(150, 142, "pole", RED, 12), arrow(222, 105, 262, 105, INK, 2.4)]
    for x, y in P:
        o += [dot(x + 220, y, RED, 4), circle(x + 220, y, 20, BLUE, 2.4), head(x + 220 - 2, y - 20, 180, BLUE, 10)]
    return o + [t(110, 196, "one large loop", size=12), t(340, 196, "small circles, same result", size=12)]


@fig("cv-map", 450, 220)
def _():
    o = [box(10, 12, 130, 44, ["i = quarter turn", "angles add"], PURPLE, 12), arrow(142, 34, 162, 34), box(164, 12, 130, 44, ["same slope from", "all sides: CR"], BLUE, 12), arrow(296, 34, 316, 34), box(318, 12, 124, 44, ["loop gives 0", "(Green + CR)"], BLUE, 12), arrow(380, 57, 380, 82), box(250, 84, 192, 44, ["only 1/(z − a) survives:", "2πi"], RED, 12), arrow(248, 106, 224, 106), box(30, 84, 192, 44, ["shrink the loop", "to the poles inside"], GREEN, 12), arrow(126, 129, 126, 154), box(30, 156, 412, 40, "answer = 2πi × sum of the residues inside", INK, 14)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
