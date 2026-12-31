"""Concept figures for logic families and converters (Digital, Chapter 4).
Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py. The q-*.svg files belong to exam questions.
"""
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


def sw(x, y, name, color=BLUE):
    """A vertical switch, 40 high, from (x, y) to (x, y + 40)."""
    return line(x, y, x, y + 8) + line(x, y + 8, x + 14, y + 30, color, 2.6) + line(x, y + 32, x, y + 40) + dot(x, y + 8, color, 2.5) + dot(x, y + 32, color, 2.5) + t(x + 26, y + 18, name, color, bold=True)


def gnd(x, y):
    return line(x - 10, y, x + 10, y, w=2.2) + line(x - 6, y + 4, x + 6, y + 4) + line(x - 2, y + 8, x + 2, y + 8)


@fig("ad4-pull", 420, 240)
def _():
    o = []
    for x, n in ((100, 0), (300, 1)):
        o += [line(x - 20, 20, x + 20, 20, w=2.4), t(x + 26, 20, "+5 V", size=12, anchor="start"), zigzag(x, 24, x, 74, color=RED), line(x, 20, x, 24), line(x, 74, x, 100), line(x, 86, x + 60, 86), dot(x, 86), t(x + 68, 86, "Y", bold=True, anchor="start"), t(x - 14, 50, "pulls up", RED, 11, "end")]
        if n == 0:
            o += [line(x - 30, 100, x + 30, 100), sw(x - 30, 100, "A"), sw(x + 30, 100, "B"), line(x - 30, 140, x + 30, 140), line(x, 140, x, 170), gnd(x, 170), t(x, 206, "side by side", size=12), t(x, 226, "NOR", BLUE, 15, bold=True)]
        else:
            o += [sw(x, 94, "A"), sw(x, 132, "B"), gnd(x, 172), t(x, 206, "one behind the other", size=12), t(x, 226, "NAND", BLUE, 15, bold=True)]
    return o


@fig("ad4-noise", 420, 230)
def _():
    o = [line(80, 200, 80, 20, w=3), line(310, 200, 310, 20, w=3), t(80, 216, "sender", bold=True), t(310, 216, "receiver", bold=True)]

    def y(v):
        return 200 - v * 60
    o += [rect(83, 20, 224, y(2.4) - 20, sw=0, fill=RED, op=0.08), rect(83, y(.4), 224, 200 - y(.4), sw=0, fill=BLUE, op=0.1)]
    for v, n, x, c, a in ((2.4, "V_OH", 80, RED, "end"), (0.4, "V_OL", 80, BLUE, "end"), (2.0, "V_IH", 310, RED, "start"), (0.8, "V_IL", 310, BLUE, "start")):
        o += [line(x - 8, y(v), x + 8, y(v), c, 3), t(x + (-14 if a == "end" else 14), y(v), n, c, anchor=a), line(88, y(v), 302, y(v), c, 1, True)]
    return o + [t(195, y(2.2), "room for noise, NM_H", RED, 12), t(195, y(.6), "room for noise, NM_L", BLUE, 12), t(195, 36, "a sure 1", RED), t(195, 188, "a sure 0", BLUE), t(195, y(1.4), "forbidden zone", size=12)]


@fig("ad4-cmos", 380, 280)
def _():
    o = [line(130, 20, 250, 20, w=2.4), t(262, 20, "V_DD", anchor="start"), line(150, 20, 150, 40), line(230, 20, 230, 40), sw(150, 40, "A", RED), sw(230, 40, "B", RED), line(150, 80, 150, 104), line(230, 80, 230, 104), line(150, 104, 230, 104), line(190, 104, 190, 130), line(190, 116, 300, 116), dot(190, 116), t(310, 116, "Y", bold=True)]
    return o + [sw(190, 130, "A", BLUE), sw(190, 170, "B", BLUE), gnd(190, 214), t(20, 52, "PMOS:", RED, 12, "start", bold=True), t(20, 70, "close at 0", RED, 12, "start"), t(20, 86, "side by side", RED, 12, "start"), t(20, 160, "NMOS:", BLUE, 12, "start", bold=True), t(20, 178, "close at 1", BLUE, 12, "start"), t(20, 194, "in a row", BLUE, 12, "start"), t(190, 260, "only one of the two networks conducts", bold=True, size=12)]


@fig("ad4-stairs", 460, 230)
def _():
    o = [axes(50, 195, 330, 175, "number", "V")]
    pts = []
    for n in range(8):
        x, y = 60 + n * 38, 195 - n * 21
        pts += [(x, y), (x + 38, y)]
        o += [t(x + 19, 211, f"{n:03b}", size=11)]
    return o + [poly(pts, BLUE, 2.6), both(180, 195 - 3 * 21, 180, 195 - 4 * 21, GREEN), t(172, 122, "1 step", GREEN, 12, "end")]


@fig("ad4-ladder", 460, 210)
def _():
    o = [t(24, 44, "V_ref"), arrow(16, 60, 88, 60, RED, 2.4), t(50, 76, "I", RED)]
    for i, x in enumerate((90, 190, 290)):
        o += [dot(x, 60), zigzag(x, 74, x, 130, color=BLUE), line(x, 60, x, 74), line(x, 130, x, 150), arrow(x, 150, x, 172, RED, 1.8), t(x + 14, 102, "2R", BLUE, anchor="start"), t(x, 188, f"I/{2 ** (i + 1)}", RED, bold=True)]
        if i < 2:
            o += [zigzag(x + 22, 60, x + 78, 60, color=BLUE), line(x, 60, x + 22, 60), line(x + 78, 60, x + 100, 60), t(x + 50, 80, "R", BLUE)]
    return o + [line(290, 60, 390, 60), zigzag(390, 74, 390, 130, color=BLUE), line(390, 60, 390, 74), gnd(390, 134), t(404, 102, "2R", BLUE, anchor="start"), arrow(202, 34, 262, 34, GREEN), t(270, 34, "looking on from any node: 2R", GREEN, 12, "start")]


@fig("ad4-sar", 440, 240)
def _():
    def y(v):
        return 200 - v * 34
    o = [axes(50, 200, 350, 185, "clock", "V"), line(50, y(3.5), 390, y(3.5), RED, 2), t(386, y(3.5) + 16, "input 3.5 V", RED, 12, "end")]
    v, p = 0, []
    for k in range(5):
        tr = v + 2.5 / 2 ** k
        keep = tr <= 3.5
        x = 60 + k * 64
        p += [(x, y(tr)), (x + 64, y(tr))]
        o += [t(x + 32, 216, k + 1), t(x + 32, y(tr) + 15 if keep else y(tr) - 11, f"{tr:.3g}", BLUE, 11), t(x + 32, 28, "keep: 1" if keep else "off: 0", GREEN if keep else PURPLE, 12, bold=True)]
        if keep:
            v = tr
    return o + [poly(p, BLUE, 2.6)]


@fig("ad4-dual", 430, 220)
def _():
    o = [axes(50, 180, 330, 160, "time", "capacitor"), poly([(50, 180), (200, 60), (330, 180)], BLUE, 2.8), poly([(50, 180), (200, 120), (265, 180)], GREEN, 2.4), line(200, 40, 200, 188, dash=True)]
    return o + [both(50, 196, 200, 196), t(125, 210, "T_1 fixed: input", size=12), both(200, 196, 330, 196), t(268, 210, "T_2: reference", size=12), t(120, 96, "large input", BLUE, 12, "end"), t(150, 162, "small", GREEN, 12, "start"), t(286, 118, "same slope", size=12, anchor="start")]


@fig("ad4-map", 460, 230)
def _():
    o = [box(10, 10, 210, 36, "two hands on the output", BLUE), arrow(115, 47, 115, 70), box(10, 72, 100, 40, ["TTL", "strong hands"], BLUE, 12), box(120, 72, 100, 40, ["ECL: fast", "CMOS: cool"], BLUE, 12)]
    o += [box(240, 10, 210, 36, "2ⁿ steps", GREEN), arrow(345, 47, 345, 70), box(240, 72, 100, 40, ["DAC", "R-2R ladder"], GREEN, 12), box(350, 72, 100, 40, ["ADC", "a ruler"], GREEN, 12), line(400, 113, 400, 142), line(68, 142, 400, 142)]
    for i, (a, b) in enumerate((("flash", "1 clock"), ("SAR", "n clocks"), ("counter", "to 2ⁿ"), ("dual slope", "exact"))):
        o += [box(20 + i * 110, 162, 96, 44, [a, b], ORANGE, 12), arrow(68 + i * 110, 142, 68 + i * 110, 160)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
