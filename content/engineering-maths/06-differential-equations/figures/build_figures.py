"""Concept figures for differential equations (Engineering Maths, Chapter 6). Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py."""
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


@fig("de-slope", 430, 245)
def _():
    X, Y = (lambda x: 50 + x * 80), (lambda y: 195 - y * 85)
    o = [axes(50, 195, 340, 180, "x", "y")]
    for i in range(1, 9):
        for j in range(1, 5):
            x, y = i * .46, j * .44
            m = -y * 85 / 80
            n = math.hypot(1, m)
            dx, dy = 11 / n, 11 * m / n
            o.append(line(X(x) - dx, Y(y) + dy, X(x) + dx, Y(y) - dy, "#8a90a6", 1.5))
    for a, c in ((1.95, RED), (1.1, BLUE)):
        o += [curve(lambda x, a=a: (X(x), Y(a * math.exp(-x))), 0, 4, color=c, w=2.8), dot(X(0), Y(a), c, 4.5)]
    return o + [t(42, Y(1.95), "start", RED, 12, "end"), t(42, Y(1.1), "start", BLUE, 12, "end"), t(215, 218, "rule: slope = −y", bold=True, size=12), t(215, 235, "other start, other curve", size=12)]


@fig("de-first", 430, 210)
def _():
    X, Y = (lambda x: 60 + x * 62), (lambda y: 175 - y * 130)
    o = [axes(60, 175, 320, 160, "t", "y"), line(60, Y(1), 370, Y(1), GREEN, 1.8, True), curve(lambda x: (X(x), Y(1 - .8 * math.exp(-x))), 0, 5, color=BLUE, w=3), dot(60, Y(.2), RED, 4.5), t(50, Y(.2), "start", RED, 12, "end"), t(50, Y(1), "final", GREEN, 12, "end")]
    y1 = 1 - .8 * math.exp(-1)
    return o + [line(X(1), 175, X(1), Y(y1), INK, 1.2, True), t(X(1), 190, "τ"), both(X(1), Y(y1), X(1), Y(1)), t(X(1) - 8, Y(.88), "37 % left", size=12, anchor="end"), t(X(3.6), Y(.82), "after 5τ: done", BLUE, 12)]


@fig("de-roots", 450, 210)
def _():
    o = []
    fs = (("two real roots", "creeps", lambda s: 1.25 * math.exp(-.5 * s) - .25 * math.exp(-2.5 * s), GREEN), ("double root", "just right", lambda s: (1 + 1.3 * s) * math.exp(-1.3 * s), BLUE), ("complex roots", "swings", lambda s: math.exp(-.35 * s) * (math.cos(2.4 * s) + .15 * math.sin(2.4 * s)), RED))
    for i, (a, b, f, c) in enumerate(fs):
        x0 = 20 + i * 146
        o += [line(x0, 105, x0 + 122, 105), arrow(x0 + 116, 105, x0 + 128, 105), line(x0, 160, x0, 24), arrow(x0, 30, x0, 18), curve(lambda s, f=f, x0=x0: (x0 + s * 19, 105 - 70 * f(s)), 0, 6.2, color=c, w=2.6), t(x0 + 62, 180, a, c, 12, bold=True), t(x0 + 62, 197, b, size=12)]
    return o


@fig("de-cfpi", 430, 230)
def _():
    X = lambda s: 40 + s * 24
    pi = lambda s: .8 * math.sin(1.6 * s)
    cf = lambda s: 1.0 * math.exp(-.45 * s) * math.cos(3 * s)
    o = []
    for y, f, c, n in ((40, pi, GREEN, "PI: your rhythm, stays"), (105, cf, RED, "CF: own movement, dies"), (178, lambda s: pi(s) + cf(s), BLUE, "sum: the real answer")):
        o += [line(40, y, 390, y, "#9aa0b0", 1), curve(lambda s, f=f, y=y: (X(s), y - 24 * f(s)), 0, 14.4, 160, color=c, w=2.4)]
    return o + [t(215, 72, "PI: your rhythm, it stays", GREEN, 12), t(290, 128, "CF: the own movement, it dies away", RED, 12), t(215, 216, "sum: the real answer", BLUE, 12, bold=True), t(24, 74, "+", size=16, bold=True), t(24, 142, "=", size=16, bold=True)]


@fig("de-pde", 440, 200)
def _():
    o = []
    for x0, n in ((20, 0), (240, 1)):
        f = lambda s, x0=x0: (x0 + 10 + s * 160, 90 + 40 * math.cos(2 * math.pi * s)) if n == 0 else (x0 + 10 + s * 160, 90 - 34 * math.sin(2 * math.pi * s))
        o.append(curve(lambda s, x0=x0, n=n: (x0 + 10 + s * 160, 90 + (-36 if n == 0 else -34) * (math.cos(2 * math.pi * s) if n == 0 else math.sin(2 * math.pi * s))), 0, 1, color=BLUE, w=2.8))
    o += [arrow(48, 84, 82, 112, RED, 2.2), arrow(172, 84, 138, 112, RED, 2.2), t(110, 142, "valley gets warmer", RED, 12), t(110, 24, "heat: u_t ~ curvature", bold=True, size=13), t(110, 164, "goes flat", size=12)]
    o += [arrow(290, 56, 290, 88, RED, 2.4), arrow(370, 124, 370, 92, RED, 2.4), line(250, 90, 410, 90, "#9aa0b0", 1, True), dot(250, 90), dot(410, 90), t(330, 24, "wave: u_tt ~ curvature", bold=True, size=13), t(330, 142, "force back to the middle", RED, 12), t(330, 164, "overshoots, so it swings", size=12)]
    return o


@fig("de-map", 450, 240)
def _():
    o = [box(120, 8, 210, 34, "a rule for the change + a start", INK, 12), arrow(180, 43, 100, 66), arrow(270, 43, 340, 66), box(10, 68, 190, 40, ["first order", "start, final, exponential"], GREEN, 12), box(240, 68, 200, 40, ["second order", "try e^(mx): a quadratic"], BLUE, 12)]
    for i, (a, c) in enumerate((("real: creeps", BLUE), ("double: just right", BLUE), ("complex: swings", BLUE))):
        o += [box(140 + i * 104, 138, 98, 32, a, c, 11), arrow(340 + (i - 1) * 40, 109, 189 + i * 104, 136)]
    return o + [arrow(240, 171, 240, 194), box(120, 196, 240, 34, "right side ≠ 0: add its own shape (PI)", RED, 12)]


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
