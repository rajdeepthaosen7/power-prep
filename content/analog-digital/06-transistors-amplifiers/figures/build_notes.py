"""Lesson figures for transistors and amplifiers, drawn with content/tools/notekit.py.
Run: python3 build_notes.py [keys]. The older ad6-bjt (output curves) is in build_figures.py.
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


def gnd(x, y):
    return line(x - 10, y, x + 10, y, w=2.2) + line(x - 6, y + 4, x + 6, y + 4) + line(x - 2, y + 8, x + 2, y + 8)


def npn(x, y, left=False):
    """npn with its base bar at x; collector ends at (x±20, y-30), emitter at (x±20, y+30); base lead 16 long."""
    s = -1 if left else 1
    return line(x, y - 16, x, y + 16, w=3) + line(x - 16 * s, y, x, y) + line(x, y - 8, x + 20 * s, y - 22) + line(x + 20 * s, y - 22, x + 20 * s, y - 30) + arrow(x, y + 8, x + 20 * s, y + 22, head=7, w=1.6) + line(x + 20 * s, y + 22, x + 20 * s, y + 30)


@fig("ad6-inside", 450, 240)
def _():
    o = [rect(20, 50, 130, 110, BLUE, 1.8, fill=BLUE, op=0.16), rect(150, 50, 34, 110, RED, 1.8, fill=RED, op=0.14), rect(184, 50, 200, 110, BLUE, 1.8, fill=BLUE, op=0.07)]
    o += [t(85, 34, "emitter n, crowded", BLUE, 12), t(167, 18, "base p, thin", RED, 12), line(167, 26, 167, 48, RED, 1), t(290, 34, "collector n, large", BLUE, 12)]
    for i, y in enumerate((68, 88, 108, 128, 146)):
        for k in range(4):
            o.append(dot(36 + k * 22 + (i % 2) * 6, y, BLUE, 3.4))
        if i != 3:
            o.append(arrow(120, y, 330, y, BLUE, 2.2))
    o += [arrow(120, 128, 162, 128, BLUE, 2.2), circle(168, 128, 6, RED, 1.8), arrow(168, 196, 168, 164, RED, 2.2), t(168, 208, "I_B: 1 part", RED, 12, bold=True), t(70, 184, "I_E: 100 parts", BLUE, 12, bold=True), t(312, 184, "I_C: 99 parts", BLUE, 12, bold=True), t(225, 230, "arrows show electrons; current runs the other way", size=11)]
    return o


@fig("ad6-bias", 420, 280)
def _():
    o = [line(60, 24, 220, 24, w=2.2), t(234, 24, "V_CC", anchor="start"), line(80, 24, 80, 40), zigzag(80, 40, 80, 100), t(62, 70, "R_1", anchor="end"), line(80, 100, 80, 160), dot(80, 130), zigzag(80, 160, 80, 220), t(62, 190, "R_2", anchor="end"), line(80, 220, 80, 240), gnd(80, 240)]
    o += [line(80, 130, 164, 130), npn(180, 130), line(200, 100, 200, 90), zigzag(200, 34, 200, 90), line(200, 24, 200, 34), t(216, 62, "R_C", anchor="start"), zigzag(200, 164, 200, 220, color=RED), line(200, 160, 200, 164), line(200, 220, 200, 240), gnd(200, 240), t(216, 192, "R_E", RED, 13, "start", bold=True), t(122, 118, "held", GREEN, 12, bold=True)]
    return o + [lines(270, 110, ["I_C rises", "→ emitter rises", "→ V_BE falls", "→ I_C falls back"], RED, 12, gap=20)]


@fig("ad6-mirror", 400, 230)
def _():
    o = [gnd(150, 20), t(168, 24, "0 V", anchor="start", size=12), line(150, 20, 150, 20)]
    o = [line(130, 22, 170, 22, w=2.2), t(180, 22, "0 V", anchor="start", size=12), zigzag(150, 28, 150, 80), line(150, 22, 150, 28), t(134, 54, "1 k", anchor="end"), arrow(150, 82, 150, 104, RED, 2.2), t(138, 94, "I", RED, 14, "end", bold=True), line(150, 104, 150, 120), npn(170, 150, True), dot(150, 112), line(150, 112, 192, 112), line(192, 112, 192, 150), dot(192, 150), line(186, 150, 214, 150), npn(230, 150), line(150, 180, 150, 196), line(250, 180, 250, 196), line(130, 196, 270, 196, w=2.2), t(280, 196, "−5 V", anchor="start", size=12), arrow(250, 66, 250, 118, RED, 2.2), t(264, 90, "I", RED, 14, "start", bold=True), t(284, 90, "the copy", RED, 12, "start"), t(200, 218, "same V_BE, so the same current", bold=True, size=12), t(84, 150, "sets it", size=12)]
    return o


@fig("ad6-pi", 460, 190)
def _():
    o = [t(30, 40, "base", bold=True), line(52, 40, 120, 40), zigzag(120, 52, 120, 118, color=BLUE), line(120, 40, 120, 52), t(104, 84, "r_π", BLUE, 14, "end", bold=True), line(120, 118, 120, 140), line(120, 140, 300, 140), dot(210, 140), line(210, 140, 210, 156), t(210, 172, "emitter", bold=True)]
    o += [poly([(300, 62), (322, 88), (300, 114), (278, 88)], RED, 2, close=True), arrow(300, 74, 300, 102, RED, 2), line(300, 62, 300, 40), line(300, 114, 300, 140), line(300, 40, 370, 40), t(404, 40, "collector", bold=True), t(330, 88, "g_m v_be", RED, 14, "start", bold=True), both(142, 48, 142, 132), t(150, 90, "v_be", anchor="start")]
    return o


@fig("ad6-bode", 430, 210)
def _():
    o = [axes(50, 160, 340, 140, "f", "gain"), poly([(56, 150), (130, 60), (290, 60), (380, 150)], BLUE, 3), line(56, 60, 130, 60, GREEN, 2.4, True), line(130, 60, 130, 160, dash=True), line(290, 60, 290, 160, dash=True)]
    return o + [t(210, 44, "mid band", bold=True), t(86, 46, "direct coupled", GREEN, 11), t(88, 178, "large capacitors", size=12), t(88, 194, "block", size=12), t(336, 178, "small capacitors", size=12), t(336, 194, "short", size=12)]


@fig("ad6-mos", 440, 230)
def _():
    o = [rect(40, 90, 340, 90, ORANGE, 1.8, fill=ORANGE, op=0.1), rect(60, 90, 80, 40, BLUE, 1.8, fill=BLUE, op=0.25), rect(280, 90, 80, 40, BLUE, 1.8, fill=BLUE, op=0.25), rect(140, 78, 140, 12, PURPLE, 1.2, fill=PURPLE, op=0.18), rect(140, 62, 140, 16, INK, 1.8, fill=INK, op=0.25)]
    o += [t(100, 112, "n", BLUE, 14, bold=True), t(320, 112, "n", BLUE, 14, bold=True), t(210, 160, "p-type body", ORANGE), line(100, 90, 100, 40), t(100, 28, "source", bold=True), line(320, 90, 320, 40), t(320, 28, "drain", bold=True), line(210, 62, 210, 40), t(210, 28, "gate +", RED, bold=True), t(210, 84, "glass", PURPLE, 10)]
    o += [rect(140, 91, 140, 8, BLUE, 0, fill=BLUE, op=0.55)]
    return o + [t(210, 114, "channel: electrons", BLUE, 12), t(210, 208, "no current through the glass: the gate commands by its field", bold=True, size=12)]


@fig("ad6-moscurve", 430, 230)
def _():
    o = [axes(50, 180, 330, 160, "V_DS", "I_D")]
    for v, c in ((1, BLUE), (1.6, BLUE), (2.2, BLUE)):
        pts = []
        for i in range(0, 91):
            x = i / 20
            y = v * x - x * x / 2 if x < v else v * v / 2
            pts.append((50 + x * 68, 180 - y * 54))
        o += [poly(pts, c, 2.6)]
    o += [poly([(50 + i * 68 / 20, 180 - (i / 20) ** 2 / 2 * 54) for i in range(0, 48)], RED, 1.8, True), t(212, 30, "border: V_DS = V_GS − V_TH", RED, 12, "start"), t(80, 38, "triode:", size=12), t(80, 54, "a resistor", size=12), t(300, 140, "saturation: a current source", size=12), t(364, 160, "", size=11), t(300, 62, "more gate voltage", BLUE, 12, "start"), arrow(290, 100, 290, 62, BLUE, 1.8)]
    return o


@fig("ad6-fb", 440, 200)
def _():
    o = [t(24, 60, "x_i", bold=True), arrow(40, 60, 98, 60), circle(112, 60, 13), t(112, 60, "Σ"), t(94, 48, "+", size=12), t(126, 84, "−", RED, 15, bold=True), arrow(126, 60, 176, 60), t(150, 46, "x_d"), box(178, 38, 90, 44, "A", BLUE, 16), line(268, 60, 340, 60), arrow(340, 60, 390, 60), t(410, 60, "x_o", bold=True), dot(330, 60), line(330, 60, 330, 134), arrow(330, 134, 270, 134), box(178, 112, 90, 44, "β", RED, 16), line(178, 134, 112, 134), arrow(112, 134, 112, 75, RED), t(94, 116, "βx_o", RED, 13, "end")]
    return o + [t(220, 182, "the amplifier works only on the difference", bold=True, size=12)]


@fig("ad6-map", 450, 250)
def _():
    o = [box(10, 14, 200, 42, ["BJT: a small current", "commands a large one"], BLUE, 12), box(240, 14, 200, 42, ["MOSFET: a field", "commands, no current"], PURPLE, 12), arrow(110, 57, 110, 82), arrow(340, 57, 340, 82), box(10, 84, 200, 40, ["bias: hold the Q point"], BLUE, 12), box(240, 84, 200, 40, ["triode or saturation"], PURPLE, 12), arrow(150, 125, 190, 148), arrow(300, 125, 260, 148), box(120, 150, 210, 38, "g_m, then R: the gain", GREEN, 13), arrow(225, 189, 225, 206), box(120, 208, 210, 34, "feedback makes it exact", RED, 13)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
