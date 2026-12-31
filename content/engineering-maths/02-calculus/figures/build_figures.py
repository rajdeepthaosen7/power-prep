"""Concept figures for calculus (Maths, Chapter 2). Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py."""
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


@fig("cal-sinx", 420, 240)
def _():
    ox, oy, R, a = 40, 200, 240, 34
    px, py = pol(ox, oy, R, a)
    ty = oy - R * math.tan(math.radians(a))
    o = [line(ox, oy, ox + R + 60, oy), line(ox, oy, ox + R, ty), arc(ox, oy, R, 0, a, PURPLE, 3), line(px, py, px, oy, BLUE, 2.6), line(ox + R, oy, ox + R, ty, GREEN, 2.6), arc(ox, oy, 40, 0, a), t(ox + 54, oy - 15, "x")]
    o += [t(px - 28, oy - 60, "sin x", BLUE), t(ox + R + 28, oy - 90, "tan x", GREEN), t(ox + R - 21, oy - 14, "arc x", PURPLE, 11), t(ox + 110, oy + 18, "radius 1")]
    return o


@fig("cal-mvt", 420, 250)
def _():
    f = lambda u: (50 + 300 * u, 200 - (20 + 80 * u + 85 * math.sin(math.pi * u)))
    A, B, C = f(0), f(1), f(.5)
    m = (B[1] - A[1]) / (B[0] - A[0])
    o = [axes(30, 220, 350, 200, "x", "y"), curve(f, 0, 1, color=BLUE, w=2.6), line(*A, *B, INK, 1.8), line(C[0] - 110, C[1] - 110 * m, C[0] + 110, C[1] + 110 * m, RED, 2.2), dot(*A), dot(*B), dot(*C, RED, 4)]
    o += [line(C[0], C[1], C[0], 220, dash=True, w=1), t(C[0], 234, "c", RED), t(A[0], 234, "a"), t(B[0], 234, "b"), t(240, 170, "chord: average slope", size=12, anchor="start"), t(C[0] - 60, C[1] - 28, "same slope here", RED, 12)]
    return o


@fig("cal-turning", 460, 210)
def _():
    f = lambda u: (30 + 400 * u, 105 - 70 * math.sin(2 * math.pi * u))
    o = [curve(f, 0, 1, color=BLUE, w=2.8)]
    P, Q = f(.25), f(.75)
    o += [line(P[0] - 45, P[1], P[0] + 45, P[1], RED, 2), line(Q[0] - 45, Q[1], Q[0] + 45, Q[1], RED, 2), dot(*P, RED, 4), dot(*Q, RED, 4)]
    o += [t(P[0], P[1] - 16, "top: slope 0, f″ < 0", RED), t(Q[0], Q[1] + 18, "bottom: slope 0, f″ > 0", RED), t(60, 56, "+", GREEN, 20), t(214, 72, "slope −", PURPLE, anchor="start"), t(414, 142, "+", GREEN, 20)]
    return o


@fig("cal-strips", 460, 220)
def _():
    f = lambda x: 180 - (60 + 40 * math.sin(x / 55) + x * .12)
    o = [axes(30, 180, 370, 160, "x", "f(x)")]
    for i in range(12):
        x = 50 + i * 20
        o.append(rect(x, f(x + 10), 20, 180 - f(x + 10), BLUE, 1, fill=BLUE, op=0.15))
    o += [rect(290, f(300), 20, 180 - f(300), RED, 1.6, fill=RED, op=0.3), curve(lambda x: (x, f(x)), 40, 370, color=INK, w=2.4), t(170, 168, "area F(x)", BLUE, bold=True), t(300, 196, "dx", RED), arrow(338, 140, 312, 140, RED, 1.4), t(342, 134, "one more strip:", RED, 12, "start"), t(342, 150, "f(x) dx", RED, 12, "start")]
    return o


@fig("cal-odd", 460, 190)
def _():
    o = []
    for x0, k in ((115, 0), (345, 1)):
        g = (lambda u: 48 * math.sin(math.pi * u)) if k == 0 else (lambda u: 48 * math.cos(math.pi * u / 2))
        L = [(x0 - 90 + 3 * i, 90 - g(-1 + i / 30)) for i in range(31)]
        R = [(x0 + 3 * i, 90 - g(i / 30)) for i in range(31)]
        c = GREEN if k else RED
        o += [poly(L + [(x0, 90), (x0 - 90, 90)], c, fill=c, op=0.2, close=True, w=0), poly([(x0, 90)] + R + [(x0 + 90, 90)], GREEN, fill=GREEN, op=0.2, close=True, w=0), poly(L + R, INK, 2.2), line(x0 - 100, 90, x0 + 100, 90), line(x0, 24, x0, 150)]
        o += [t(x0 - 45, 110 if k == 0 else 72, "+" if k else "−", size=18, bold=True), t(x0 + 45, 70, "+", size=18, bold=True), t(x0, 172, "even: 2 × one side" if k else "odd: total 0", bold=True)]
    return o


@fig("cal-saddle", 470, 170)
def _():
    o = []
    for x, name, c1, c2, w in ((80, "minimum", 1, 1, "rt − s² > 0, r > 0"), (235, "maximum", -1, -1, "rt − s² > 0, r < 0"), (390, "saddle", 1, -1, "rt − s² < 0")):
        o += [curve(lambda u, x=x, c=c1: (x + 58 * u, 72 - 38 * c * u * u), -1, 1, color=BLUE, w=2.4), curve(lambda u, x=x, c=c2: (x + 34 * u, 72 + 18 * u - 34 * c * u * u), -1, 1, color=RED, w=2.4), dot(x, 72, INK, 4), t(x, 134, name, bold=True), t(x, 154, w, size=12)]
    return o


@fig("cal-order", 460, 220)
def _():
    o = []
    for x0, k in ((30, 0), (260, 1)):
        P = lambda u, v: (x0 + 150 * u, 180 - 150 * v)
        o += [axes(x0, 180, 175, 168, "x", "y"), curve(lambda u: P(u, u * u), 0, 1, color=INK, w=2), curve(lambda u: P(u * u, u), 0, 1, color=INK, w=2)]
        for i in range(1, 10):
            u, w = i / 10, 3 if i == 5 else 1.4
            c = RED if i == 5 else BLUE
            o.append(line(*P(u * u, u), *P(math.sqrt(u), u), c, w) if k else line(*P(u, u * u), *P(u, math.sqrt(u)), c, w))
        o += [t(x0 + 80, 206, "slices at fixed y: dx first" if k else "slices at fixed x: dy first", size=12, bold=True)]
    o += [t(136, 140, "y = x²", size=12, anchor="start"), t(40, 60, "y = √x", size=12, anchor="start")]
    return o


@fig("cal-polar", 360, 230)
def _():
    ox, oy = 40, 200
    o = [line(ox, oy, 330, oy), line(ox, oy, *pol(ox, oy, 250, 52)), line(ox, oy, *pol(ox, oy, 250, 34))]
    pts = [pol(ox, oy, 180, a) for a in range(34, 53)] + [pol(ox, oy, 225, a) for a in range(52, 33, -1)]
    o += [poly(pts, RED, 2.2, fill=RED, op=0.25, close=True), arc(ox, oy, 60, 34, 52), t(*pol(ox, oy, 78, 43), "dθ"), t(*pol(ox, oy, 206, 29), "dr", RED), t(*pol(ox, oy, 160, 43), "r dθ", RED), t(*pol(ox, oy, 100, 27), "r"), t(230, 178, "area = r dθ × dr", RED, 13, bold=True)]
    return o


@fig("cal-geo", 260, 230)
def _():
    x, y, w, h, o = 30, 15, 200, 200, []
    cols = [BLUE, RED, GREEN, PURPLE, ORANGE, BLUE, RED]
    for i, c in enumerate(cols):
        if i % 2 == 0:
            o.append(rect(x, y, w / 2, h, c, 1.4, fill=c, op=0.18))
            cx, cy = x + w / 4, y + h / 2
            x, w = x + w / 2, w / 2
        else:
            o.append(rect(x, y, w, h / 2, c, 1.4, fill=c, op=0.18))
            cx, cy = x + w / 2, y + h / 4
            y, h = y + h / 2, h / 2
        if i < 5:
            o.append(t(cx, cy, f"1/{2 ** (i + 1)}", c, 15 - 1.4 * i, bold=True))
    return o + [rect(30, 15, 200, 200, INK, 2)]


@fig("cal-taylor", 460, 230)
def _():
    P = lambda x, y: (40 + 60 * x, 115 - 62 * y)
    o = [line(30, 115, 440, 115), line(40, 15, 40, 215)]
    o += [curve(lambda x: P(x, math.sin(x)), 0, 6.5, color=INK, w=3), curve(lambda x: P(x, x), 0, 1.6, color=BLUE, w=2), curve(lambda x: P(x, x - x ** 3 / 6), 0, 3.02, color=RED, w=2), curve(lambda x: P(x, x - x ** 3 / 6 + x ** 5 / 120), 0, 3.85, color=GREEN, w=2)]
    o += [t(148, 20, "x", BLUE, bold=True), t(228, 206, "x − x³/6", RED, anchor="start"), t(278, 24, "+ x⁵/120", GREEN, anchor="start"), t(396, 146, "sin x", anchor="start")]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
