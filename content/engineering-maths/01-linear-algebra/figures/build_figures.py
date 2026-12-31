"""Concept figures for linear algebra (Maths, Chapter 1). Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py."""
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


def grid(x0, y0, s, nx, ny):
    return [line(x0 + i * s, y0, x0 + i * s, y0 - ny * s, w=0.5, color="#9aa0b0") for i in range(nx + 1)] + [line(x0, y0 - j * s, x0 + nx * s, y0 - j * s, w=0.5, color="#9aa0b0") for j in range(ny + 1)]


@fig("la-machine", 620, 230)
def _():
    s = 36
    o = grid(40, 190, s, 4, 4) + [poly([(40, 190), (40 + s, 190), (40 + s, 190 - s), (40, 190 - s)], w=0.8, fill=ORANGE, op=0.25, close=True), arrow(40, 190, 40 + s, 190, BLUE, 3), arrow(40, 190, 40, 190 - s, RED, 3)]
    o += [t(40 + s, 206, "[1, 0]", BLUE), t(16, 190 - s, "[0, 1]", RED), box(225, 90, 110, 52, ["A = 2  1", "      1  2"], PURPLE), arrow(192, 116, 222, 116), arrow(338, 116, 368, 116)]
    x = 400
    o += grid(x, 190, s, 4, 4) + [poly([(x, 190), (x + 2 * s, 190 - s), (x + 3 * s, 190 - 3 * s), (x + s, 190 - 2 * s)], w=0.8, fill=ORANGE, op=0.25, close=True), arrow(x, 190, x + 2 * s, 190 - s, BLUE, 3), arrow(x, 190, x + s, 190 - 2 * s, RED, 3)]
    o += [t(x + 2 * s + 34, 190 - s + 8, "column 1", BLUE), t(x + s - 34, 190 - 2 * s - 12, "column 2", RED)]
    return o


@fig("la-area", 600, 260)
def _():
    x, y, a, b, c, d = 60, 220, 150, 60, 50, 120
    o = [rect(x, y - c - d, a + b, c + d, INK, 1, True)]
    o += [poly([(x, y), (x + a, y - c), (x + a + b, y - c - d), (x + b, y - d)], GREEN, 2, fill=GREEN, op=0.25, close=True), arrow(x, y, x + a, y - c, BLUE, 2.6), arrow(x, y, x + b, y - d, RED, 2.6)]
    o += [line(x + a, y, x + a, y - c, w=0.9, dash=True), line(x + a, y - c, x + a + b, y - c, w=0.9, dash=True), line(x + b, y - d, x + b, y - c - d, w=0.9, dash=True), line(x, y - d, x + b, y - d, w=0.9, dash=True)]
    o += [t(x + a - 32, y - c - 8, "(a, c)", BLUE), t(x + b + 26, y - d + 6, "(b, d)", RED), t(x + 105, y - 88, "area = ad − bc", GREEN, 14, bold=True)]
    o += [t(x + 95, y - 12, "½ac", size=12), t(x + a + b / 2, y - 24, "bc", size=12), t(x + a + 42, y - 72, "½bd", size=12), t(x + 18, y - 82, "½bd", size=12), t(x + 28, y - d - 32, "bc", size=12), t(x + 105, y - c - d + 14, "½ac", size=12)]
    o += [lines(320, 90, ["Big rectangle: (a + b)(c + d).", "Take away the six waste pieces.", "What stays is ad − bc."]), lines(320, 172, ["Same direction of both arrows:", "flat, area 0, no inverse."], RED)]
    return o


@fig("la-lines", 640, 220)
def _():
    o = []
    for x, cap, k, r in ((30, "cross: one solution", 0, "r(A) = 2, r(A|b) = 2"), (240, "parallel: none", 1, "r(A) = 1, r(A|b) = 2"), (450, "same line: endless", 2, "r(A) = 1, r(A|b) = 1")):
        o += [arrow(x, 150, x + 160, 150, w=1), arrow(x + 15, 165, x + 15, 15, w=1), line(x + 10, 60, x + 140, 140, BLUE, 2.6)]
        if k == 0:
            o += [line(x + 25, 135, x + 135, 40, RED, 2.6), dot(x + 74, 99.5, GREEN, 6)]
        if k == 1:
            o.append(line(x + 40, 40, x + 153, 110, RED, 2.6))
        if k == 2:
            o.append(line(x + 10, 60, x + 140, 140, RED, 2.6, "10 8"))
        o += [t(x + 80, 184, cap, GREEN if k != 1 else RED, bold=True), t(x + 80, 204, r, size=12)]
    return o


@fig("la-eigen", 620, 270)
def _():
    cx, cy, u = 190, 145, 26
    X = lambda p: (cx + u * p[0], cy - u * p[1])
    o = [arrow(20, cy, 370, cy, w=1), arrow(cx, 262, cx, 8, w=1), circle(cx, cy, u * 1.41, "#8b8b99", 1, True)]
    A = lambda p: (2 * p[0] + p[1], p[0] + 2 * p[1])
    for p, c in (((1, 1), GREEN), ((1, -1), ORANGE), ((-1.41, 0), RED)):
        q = A(p)
        o += [arrow(*X((0, 0)), *X(q), c, 2, True), arrow(*X((0, 0)), *X(p), c, 3)]
    o += [t(*X((3.9, 3.2)), "3 times as long", GREEN, 12), t(*X((2.9, -1.4)), "λ = 1: stays", ORANGE, 12), t(*X((-3.6, -2.1)), "turned", RED, 12)]
    o += [lines(400, 60, ["A = [2 1; 1 2]", "", "thick: before", "dashed: after A has worked"]), lines(400, 160, ["Along [1, 1] and [1, −1] the arrow", "keeps its line: eigenvectors.", "λ = 3 and λ = 1."], GREEN)]
    return o


@fig("la-rotation", 560, 230)
def _():
    cx, cy, r, th = 150, 185, 130, 30
    o = [arrow(cx - 110, cy, cx + 160, cy, w=1), arrow(cx, cy + 25, cx, 20, w=1), arrow(cx, cy, cx + r, cy, BLUE, 1.6, True), arrow(cx, cy, cx, cy - r, RED, 1.6, True)]
    p, q = pol(cx, cy, r, th), pol(cx, cy, r, 90 + th)
    o += [arrow(cx, cy, *p, BLUE, 3), arrow(cx, cy, *q, RED, 3), arc(cx, cy, 48, 0, th, ORANGE, end=True), arc(cx, cy, 48, 90, 90 + th, ORANGE, end=True), t(cx + 62, cy - 15, "θ", ORANGE), t(cx - 16, cy - 62, "θ", ORANGE)]
    o += [t(p[0] + 8, p[1] - 12, "[cos θ, sin θ]", BLUE, anchor="start"), t(q[0] + 6, q[1] - 14, "[−sin θ, cos θ]", RED)]
    o += [lines(350, 150, ["Side by side:", "R = [ cos θ   −sin θ ]", "      [ sin θ     cos θ ]"])]
    return o


@fig("la-ellipse", 620, 230)
def _():
    o = []
    for x, R, lab in ((110, None, "x with |Px| = 1"), (400, 90, "Px")):
        o += [arrow(x - 100, 115, x + 110, 115, w=1), arrow(x, 215, x, 12, w=1)]
        pts = []
        for i in range(73):
            a = 2 * math.pi * i / 72
            m, n = (1, 1) if R else (0.25 * 3, 0.5 * 3)
            k = R or 60
            a1, a2 = k * m * math.cos(a), k * n * math.sin(a)
            pts.append((x + (a1 + a2) / math.sqrt(2), 115 - (a1 - a2) / math.sqrt(2)))
        o.append(poly(pts, BLUE, 2.4, fill=BLUE, op=0.12))
        for (k, l), c in (((1, 1), GREEN), ((1, -1), ORANGE)):
            L = (R or 60) * (1 if R else (0.75 if l == 1 else 1.5))
            o.append(arrow(x, 115, x + L / math.sqrt(2), 115 - l * L / math.sqrt(2), c, 2.6))
        o.append(t(x, 224, lab))
    o += [arrow(228, 100, 280, 100), t(254, 84, "P"), t(156, 70, "¼", GREEN), t(184, 166, "½", ORANGE), t(478, 50, "×4", GREEN), t(478, 182, "×2", ORANGE), lines(520, 100, ["stretched to", "length 1"], size=12)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
