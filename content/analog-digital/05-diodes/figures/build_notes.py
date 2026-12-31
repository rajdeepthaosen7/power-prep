"""Lesson figures for diodes, drawn with content/tools/notekit.py.
Run: python3 build_notes.py [keys]. The older two (ad5-clip, ad5-zener) are in build_figures.py.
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


def diode(x, y, deg=0, color=INK, zener=False):
    """A diode of length 24 centred at (x, y); deg is the direction of its arrow (0 right, 90 up)."""
    a = math.radians(deg)
    ux, uy, px, py = math.cos(a), -math.sin(a), math.sin(a), math.cos(a)

    def p(u, v):
        return x + u * ux + v * px, y + u * uy + v * py
    o = poly([p(-9, -9), p(-9, 9), p(9, 0)], color, 1.6, fill=color, op=0.35, close=True) + line(*p(9, -10), *p(9, 10), color, 2.4)
    if zener:
        o += line(*p(9, -10), *p(14, -13), color, 2) + line(*p(9, 10), *p(4, 13), color, 2)
    return o


def gnd(x, y):
    return line(x - 10, y, x + 10, y, w=2.2) + line(x - 6, y + 4, x + 6, y + 4) + line(x - 2, y + 8, x + 2, y + 8)


def cell(x, y, label, plus_up=True, side="start"):
    """A battery in a vertical wire, 10 high, + plate at the top unless told otherwise."""
    a, b = (14, 7) if plus_up else (7, 14)
    return line(x - a, y, x + a, y, w=2) + line(x - b, y + 8, x + b, y + 8, w=2) + t(x + 22, y + 4, label, anchor=side, size=12)


def cap(x, y, vertical=False):
    if vertical:
        return line(x - 14, y - 4, x + 14, y - 4, w=2.4) + line(x - 14, y + 4, x + 14, y + 4, w=2.4)
    return line(x - 4, y - 14, x - 4, y + 14, w=2.4) + line(x + 4, y - 14, x + 4, y + 14, w=2.4)


@fig("ad5-junction", 440, 230)
def _():
    o = [rect(20, 40, 400, 100, sw=1.8), rect(170, 40, 50, 100, BLUE, 0, fill=BLUE, op=0.16), rect(220, 40, 50, 100, RED, 0, fill=RED, op=0.16), line(220, 40, 220, 140, dash=True)]
    for i in range(3):
        y = 60 + i * 30
        o += [charge(184, y, "-", BLUE, 8), charge(206, y, "-", BLUE, 8), charge(234, y, "+", RED, 8), charge(256, y, "+", RED, 8)]
        for k in range(4):
            o += [circle(46 + k * 32 + (i % 2) * 8, y, 5, RED), dot(300 + k * 30 + (i % 2) * 8, y, BLUE, 4.5)]
    o += [t(90, 24, "p: holes", RED, bold=True), t(350, 24, "n: electrons", BLUE, bold=True), t(220, 24, "only ions", size=12), arrow(262, 158, 178, 158, PURPLE, 2.4), t(220, 176, "field of the ions", PURPLE, 12), t(220, 196, "pushes electrons back to n, holes back to p", size=12), t(220, 216, "wall: 0.7 V in silicon", bold=True, size=12)]
    return o


@fig("ad5-curve", 430, 250)
def _():
    X, Y = 190, 160
    o = [line(20, Y, 400, Y), arrow(390, Y, 402, Y), line(X, 230, X, 22), arrow(X, 30, X, 18), t(410, Y, "V", italic=True), t(X + 12, 18, "I", italic=True)]
    pts = [(X + v * 200, Y - 1.2 * (math.exp(v / 0.13) - 1) * 0.62) for v in [i / 100 for i in range(0, 69)]]
    o += [poly([p for p in pts if p[1] > 26], BLUE, 2.8), poly([(X, Y), (X - 14, Y + 8), (X - 40, Y + 12), (30, Y + 13)], RED, 2.8)]
    o += [line(X + 118, Y - 6, X + 118, Y + 6), t(X + 118, Y + 18, "0.7 V", size=12), t(X + 112, 60, "wall lowered:", BLUE, 12, "end"), t(X + 112, 76, "steep rise", BLUE, 12, "end"), t(100, Y + 30, "wall raised: only I_S", RED, 12), t(100, Y + 46, "(doubles every 10 °C)", RED, 11)]
    return o


@fig("ad5-models", 450, 170)
def _():
    o = []
    for i, (n, f) in enumerate((("ideal", [(0, 0), (0, 1)]), ("0.7 V drop", [(0, 0), (.4, 0), (.4, 1)]), ("0.7 V and r_d", [(0, 0), (.4, 0), (.75, 1)]))):
        x = 60 + i * 145
        o += [line(x - 40, 120, x + 72, 120), arrow(x + 66, 120, x + 76, 120), line(x, 135, x, 24), arrow(x, 30, x, 18), t(x + 84, 120, "v", italic=True), t(x + 10, 20, "i", italic=True), poly([(x - 40, 120)] + [(x + a * 80, 120 - b * 84) for a, b in f], BLUE, 3), t(x + 16, 154, n, bold=True, size=12)]
        if i:
            o.append(t(x + 32, 134, "0.7", size=11))
    return o


@fig("ad5-piv", 440, 220)
def _():
    o = []
    for x, c in ((20, False), (240, True)):
        o += [circle(x + 20, 100, 15), t(x + 20, 100, "~", size=18), line(x + 20, 85, x + 20, 50), line(x + 20, 50, x + 70, 50), diode(x + 82, 50), line(x + 94, 50, x + 150, 50), line(x + 20, 115, x + 20, 150), line(x + 20, 150, x + 150, 150)]
        o += [t(x + 58, 34, "−V_m", RED, bold=True)]
        if c:
            o += [line(x + 150, 50, x + 150, 96), cap(x + 150, 100, True), line(x + 150, 104, x + 150, 150), t(x + 126, 34, "+V_m", GREEN, bold=True), t(x + 85, 180, "PIV = 2V_m", bold=True), t(x + 85, 202, "the capacitor holds the top", size=12)]
        else:
            o += [zigzag(x + 150, 70, x + 150, 130), line(x + 150, 50, x + 150, 70), line(x + 150, 130, x + 150, 150), t(x + 126, 34, "0", GREEN, bold=True), t(x + 85, 180, "PIV = V_m", bold=True), t(x + 85, 202, "no current, so no voltage", size=12)]
    return o


@fig("ad5-clipper", 450, 210)
def _():
    o = [t(16, 40, "v_i", italic=True), line(28, 40, 44, 40), zigzag(44, 40, 94, 40), line(94, 40, 190, 40), t(69, 22, "R"), t(204, 40, "v_o", italic=True), dot(130, 40), line(130, 40, 130, 64), diode(130, 74, 270, RED), line(130, 86, 130, 112), cell(130, 112, "V_B"), line(130, 120, 130, 150), gnd(130, 150), t(150, 76, "opens at", RED, 12, "start"), t(150, 92, "V_B + 0.7", RED, 12, "start")]
    o += [line(250, 160, 420, 160), arrow(412, 160, 424, 160), line(290, 190, 290, 24), arrow(290, 30, 290, 18), t(434, 160, "v_i", italic=True), t(306, 18, "v_o", italic=True), poly([(262, 188), (366, 84), (418, 84)], BLUE, 2.8), line(290, 84, 366, 84, dash=True), t(284, 84, "V_B + 0.7", RED, 11, "end"), t(338, 140, "follows", BLUE, 12, "start"), t(392, 70, "held", BLUE, 12)]
    return o


@fig("ad5-clamper", 450, 230)
def _():
    o = [circle(36, 100, 15), t(36, 100, "~", size=18), line(36, 85, 36, 50), line(36, 50, 80, 50), cap(84, 50), line(88, 50, 170, 50), line(36, 115, 36, 150), line(36, 150, 170, 150), dot(130, 50), dot(130, 150), line(130, 50, 130, 90), diode(130, 100, 90, RED), line(130, 110, 130, 150), t(70, 28, "−"), t(98, 28, "+"), t(84, 74, "V_m", GREEN, bold=True), t(184, 100, "v_o", italic=True), t(100, 182, "charged once,", size=12), t(100, 198, "then a battery", size=12)]
    o += [line(250, 150, 430, 150), arrow(424, 150, 436, 150), line(250, 200, 250, 24), arrow(250, 30, 250, 18), curve(lambda x: (x, 150 - 45 * math.sin((x - 250) / 13)), 250, 420, color=BLUE, w=1.6, dash=True), curve(lambda x: (x, 105 - 45 * math.sin((x - 250) / 13)), 250, 420, color=GREEN, w=2.8)]
    return o + [line(246, 60, 254, 60), t(242, 60, "2V_m", GREEN, 12, "end"), t(340, 208, "input", BLUE, 12), t(340, 40, "output: never below 0", GREEN, 12)]


@fig("ad5-reg", 440, 220)
def _():
    o = [t(26, 50, "V_in", bold=True), arrow(48, 50, 92, 50, RED, 2.4), t(66, 34, "I_s", RED, bold=True), zigzag(94, 50, 160, 50), t(127, 72, "R_s"), line(160, 50, 340, 50), dot(220, 50), dot(340, 50)]
    o += [arrow(220, 50, 220, 88, RED, 2.2), t(206, 72, "I_Z", RED, 13, "end", bold=True), diode(220, 104, 90, BLUE, True), line(220, 114, 220, 160), t(242, 104, "V_Z", BLUE, anchor="start", bold=True), arrow(340, 50, 340, 80, RED, 2.2), t(354, 68, "I_L", RED, 13, "start", bold=True), zigzag(340, 84, 340, 134), line(340, 134, 340, 160), t(356, 110, "load", anchor="start"), line(48, 160, 340, 160), gnd(280, 160)]
    return o + [t(220, 196, "I_s = I_Z + I_L: what the load does not take, the Zener takes", size=12)]


@fig("ad5-series", 430, 230)
def _():
    o = [t(24, 50, "V_in", bold=True), line(46, 50, 180, 50), line(180, 50, 194, 62), line(190, 62, 226, 62, w=3), line(222, 62, 236, 50), arrow(222, 62, 235, 51, w=1.6), line(236, 50, 350, 50), t(366, 50, "V_o", bold=True), line(208, 62, 208, 110), dot(208, 110), dot(100, 50), line(100, 50, 100, 60), zigzag(100, 60, 100, 100), line(100, 100, 100, 110), line(100, 110, 208, 110), t(84, 80, "R", anchor="end"), line(208, 110, 208, 130), diode(208, 142, 90, BLUE, True), line(208, 152, 208, 180), gnd(208, 180), t(228, 142, "V_Z at the base", BLUE, 12, "start"), line(320, 50, 320, 76), zigzag(320, 76, 320, 130), line(320, 130, 320, 150), gnd(320, 150), t(336, 104, "load", anchor="start"), t(208, 24, "takes V_in − V_o: heat", RED, 12), t(208, 216, "V_o = V_Z − 0.6", bold=True)]
    return o


@fig("ad5-map", 450, 250)
def _():
    o = [box(125, 10, 200, 40, ["p-n junction", "a wall of 0.7 V"], BLUE, 12), arrow(190, 51, 120, 76), arrow(260, 51, 340, 76), t(120, 62, "forward", BLUE, 12, "end"), t(338, 62, "hard reverse", RED, 12, "start"), box(30, 78, 180, 40, ["on or off:", "guess, solve, test"], GREEN, 12), box(260, 78, 170, 40, ["breakdown", "Zener or avalanche"], RED, 12)]
    for i, r in enumerate((["rectifier", "half or full"], ["clipper", "a fence"], ["clamper", "doubler"])):
        o += [box(8 + i * 82, 150, 76, 44, r, GREEN, 11), arrow(120 + (i - 1) * 40, 119, 46 + i * 82, 148)]
    o += [box(262, 150, 80, 44, ["shunt", "regulator"], RED, 11), box(352, 150, 80, 44, ["series", "regulator"], RED, 11), arrow(330, 119, 304, 148), arrow(360, 119, 390, 148), t(225, 226, "one junction, every circuit of this chapter", bold=True, size=12)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
