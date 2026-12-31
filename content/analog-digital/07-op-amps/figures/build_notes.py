"""Lesson figures for op-amps, drawn with content/tools/notekit.py.
Run: python3 build_notes.py [keys]. The older two (ad7-inv, ad7-integ) are in build_figures.py.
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


def amp(x, y, top="−", s=30, color=INK):
    """Op-amp triangle, left edge at x, centred on y; inputs at y∓s/2, tip at (x + 1.7 s, y)."""
    b = "+" if top == "−" else "−"
    return poly([(x, y - s), (x, y + s), (x + 1.7 * s, y)], color, 2, close=True) + t(x + 10, y - s / 2, top, bold=True) + t(x + 10, y + s / 2, b, bold=True)


@fig("ad7-servo", 440, 200)
def _():
    o = [amp(170, 80), line(120, 65, 170, 65), line(120, 95, 170, 95), t(108, 95, "v₊", BLUE, 14, "end", bold=True), t(108, 65, "v₋", RED, 14, "end", bold=True), line(221, 80, 330, 80), dot(290, 80), line(290, 80, 290, 26), line(290, 26, 140, 26), line(140, 26, 140, 65), arrow(140, 40, 140, 62, RED, 2), t(344, 80, "output", anchor="start")]
    return o + [t(214, 16, "feedback", RED, 12), t(220, 140, "v₋ too low: output rises and lifts it", size=12), t(220, 158, "v₋ too high: output falls and lowers it", size=12), t(220, 182, "it rests only when both are equal", bold=True, size=12)]


@fig("ad7-loop", 440, 190)
def _():
    o = [amp(90, 70, "−"), box(210, 50, 70, 40, "× (−1)", RED, 14), line(141, 70, 210, 70), arrow(180, 70, 208, 70), line(280, 70, 350, 70), t(366, 70, "v_o", bold=True), dot(320, 70), line(320, 70, 320, 140), line(320, 140, 60, 140), line(60, 140, 60, 85), arrow(60, 85, 88, 85), t(40, 55, "v_i", bold=True), line(50, 55, 90, 55)]
    return o + [t(164, 54, "↑", BLUE, 16, bold=True), t(300, 54, "↓", RED, 16, bold=True), t(190, 126, "one turn-over in the loop: negative", bold=True, size=12), t(190, 162, "start with a rise ↑, come back as a fall ↓", size=12)]


@fig("ad7-seesaw", 420, 200)
def _():
    o = [line(130, 74, 210, 110, BLUE, 5), line(210, 110, 370, 182, RED, 5), poly([(210, 112), (196, 138), (224, 138)], INK, 1.8, fill=INK, op=0.3, close=True), line(60, 110, 400, 110, "#9aa0b0", 1, True), both(130, 76, 130, 108), both(370, 112, 370, 180), t(116, 92, "v_i", BLUE, 14, "end", bold=True), t(384, 146, "v_o", RED, 14, "start", bold=True)]
    return o + [t(176, 80, "R_1", BLUE, 14, bold=True), t(292, 132, "R_f", RED, 14, bold=True), t(210, 156, "virtual ground: 0 V", size=12), t(60, 98, "0 V", size=11)]


@fig("ad7-ina", 450, 300)
def _():
    o = [amp(70, 60, "+", 26), amp(70, 240, "−", 26), t(38, 47, "v_1", BLUE, 14, bold=True), line(48, 47, 70, 47), t(38, 253, "v_2", BLUE, 14, bold=True), line(48, 253, 70, 253)]
    o += [line(114, 60, 190, 60), line(114, 240, 190, 240), dot(150, 60), dot(150, 240), zigzag(150, 66, 150, 112), line(150, 60, 150, 66), t(166, 90, "R", anchor="start"), zigzag(150, 126, 150, 174, color=RED), line(150, 112, 150, 126), t(166, 150, "R_G", RED, 14, "start", bold=True), zigzag(150, 188, 150, 234), line(150, 174, 150, 188), line(150, 234, 150, 240), t(166, 212, "R", anchor="start")]
    o += [dot(150, 119), line(150, 119, 56, 119), line(56, 119, 56, 73), line(56, 73, 70, 73), dot(150, 181), line(150, 181, 56, 181), line(56, 181, 56, 227), line(56, 227, 70, 227), arrow(134, 164, 134, 136, RED, 2.4), t(124, 150, "i", RED, 14, "end", bold=True)]
    o += [box(240, 110, 110, 80, ["difference", "amplifier", "gain 1"], INK, 12), line(190, 60, 210, 60), line(210, 60, 210, 130), arrow(210, 130, 238, 130), line(190, 240, 210, 240), line(210, 240, 210, 170), arrow(210, 170, 238, 170), arrow(350, 150, 390, 150), t(410, 150, "v_o", bold=True)]
    return o + [t(300, 252, "one current through R, R_G, R", RED, 12), t(300, 270, "common part: no current", size=12)]


@fig("ad7-filters", 440, 230)
def _():
    o = []
    for x0, kind in ((20, 0), (240, 1)):
        lp = (lambda s: 1 / (1 + math.exp((s - (6.4 if kind == 0 else 3)) * 2.6)))
        hp = (lambda s: 1 / (1 + math.exp(-(s - (3.4 if kind == 0 else 6.6)) * 2.6)))
        tot = (lambda s: lp(s) * hp(s)) if kind == 0 else (lambda s: lp(s) + hp(s))
        o += [axes(x0, 170, 170, 130, "f"), curve(lambda s: (x0 + s * 16, 170 - 90 * lp(s)), 0, 10, color=BLUE, w=1.8, dash=True), curve(lambda s: (x0 + s * 16, 170 - 90 * hp(s)), 0, 10, color=RED, w=1.8, dash=True), curve(lambda s: (x0 + s * 16, 168 - 90 * tot(s)), 0, 10, color=GREEN, w=3.2)]
    return o + [t(100, 22, "in a row", bold=True), t(320, 22, "side by side", bold=True), t(100, 196, "both must agree:", size=12), t(100, 213, "band-pass", GREEN, 13, bold=True), t(320, 196, "one is enough:", size=12), t(320, 213, "band-stop", GREEN, 13, bold=True)]


@fig("ad7-schmitt", 450, 220)
def _():
    o = [line(20, 110, 190, 110), arrow(184, 110, 196, 110), line(105, 200, 105, 24), arrow(105, 30, 105, 18), t(206, 110, "v_i", italic=True), t(118, 16, "v_o", italic=True)]
    o += [line(30, 45, 145, 45, BLUE, 2.8), arrow(145, 45, 145, 172, BLUE, 2.8), line(145, 175, 185, 175, BLUE, 2.8), line(145, 175, 65, 175, RED, 2.8), arrow(65, 175, 65, 48, RED, 2.8), t(160, 98, "+βV", BLUE, 12, "start"), t(50, 124, "−βV", RED, 12, "end")]
    X = lambda s: 250 + s * 18
    f = lambda s: 80 - 40 * math.sin(.72 * s) - 7 * math.sin(6 * s)
    o += [line(250, 80, 430, 80, "#9aa0b0", 1), curve(lambda s: (X(s), f(s)), 0, 9.6, 200, color=INK, w=2), line(250, 56, 430, 56, BLUE, 1.2, True), line(250, 104, 430, 104, RED, 1.2, True)]
    hi, pts, s = True, [], 0
    while s <= 9.6:
        v = 80 - f(s)
        if hi and v > 24:
            pts += [(X(s), 145), (X(s), 190)]
            hi = False
        elif not hi and v < -24:
            pts += [(X(s), 190), (X(s), 145)]
            hi = True
        pts.append((X(s), 145 if hi else 190))
        s += .02
    return o + [poly(pts, GREEN, 2.6), t(340, 24, "trembling input", size=12), t(340, 208, "clean output", GREEN, 12)]


@fig("ad7-astable", 440, 220)
def _():
    X = lambda s: 50 + s * 34
    o = [line(50, 100, 400, 100), arrow(394, 100, 406, 100), line(50, 190, 50, 14), t(416, 100, "t", italic=True)]
    b, tl = .5, math.log(3)
    sq, cp, s, v0, sg = [], [], 0.0, -.5, 1
    while s < 9.6:
        e = min(s + tl, 9.8)
        sq += [(X(s), 100 - 74 * sg), (X(e), 100 - 74 * sg)]
        for i in range(31):
            u = (e - s) * i / 30
            cp.append((X(s + u), 100 - 74 * (sg + (v0 - sg) * math.exp(-u))))
        v0, sg, s = .5 * sg, -sg, s + tl
    o += [poly(sq, BLUE, 2.4), poly(cp, RED, 2.6), line(50, 63, 390, 63, GREEN, 1.2, True), line(50, 137, 390, 137, GREEN, 1.2, True), t(44, 63, "+βV", GREEN, 12, "end"), t(44, 137, "−βV", GREEN, 12, "end"), t(44, 26, "+V", BLUE, 12, "end"), t(44, 174, "−V", BLUE, 12, "end")]
    return o + [t(150, 208, "output", BLUE, 12, bold=True), t(270, 208, "capacitor", RED, 12, bold=True)]


@fig("ad7-prec", 450, 200)
def _():
    o = [amp(90, 80, "−"), t(50, 95, "v_i", bold=True), line(60, 95, 90, 95), line(141, 80, 166, 80), poly([(166, 71), (166, 89), (184, 80)], RED, 1.8, fill=RED, op=0.35, close=True), line(184, 70, 184, 90, RED, 2.6), line(184, 80, 250, 80), dot(220, 80), line(220, 80, 220, 26), line(220, 26, 72, 26), line(72, 26, 72, 65), line(72, 65, 90, 65), zigzag(220, 90, 220, 140), line(220, 80, 220, 90), gnd(220, 142), t(236, 116, "R", anchor="start"), t(264, 80, "v_o", bold=True)]
    o += [line(310, 130, 420, 130), arrow(414, 130, 426, 130), line(365, 160, 365, 34), arrow(365, 40, 365, 28), poly([(314, 130), (365, 130), (415, 60)], BLUE, 3), poly([(365, 130), (385, 130), (422, 78)], RED, 1.8, True), t(434, 130, "v_i", italic=True), t(378, 26, "v_o", italic=True)]
    return o + [t(368, 182, "red: diode alone", size=12), t(150, 182, "the diode is inside the loop", bold=True, size=12)]


@fig("ad7-map", 460, 250)
def _():
    o = [box(130, 8, 200, 38, "op-amp: huge gain", INK, 13), arrow(180, 47, 110, 74), arrow(280, 47, 350, 74), box(10, 76, 200, 42, ["negative feedback", "v₊ = v₋, no input current"], GREEN, 12), box(250, 76, 200, 42, ["positive feedback", "it swings or it snaps"], RED, 12)]
    for i, (a, b) in enumerate((("R only", "+ − ×"), ("with C", "∫, d/dt, filter"))):
        o += [box(10 + i * 106, 148, 96, 44, [a, b], GREEN, 11), arrow(110 + (i * 2 - 1) * 30, 119, 58 + i * 106, 146)]
    for i, (a, b) in enumerate((("in step", "Wien: sine"), ("snaps", "Schmitt, 555"))):
        o += [box(250 + i * 104, 148, 96, 44, [a, b], RED, 11), arrow(350 + (i * 2 - 1) * 30, 119, 298 + i * 104, 146)]
    return o + [t(230, 222, "first question for every circuit: where does the feedback go?", bold=True, size=12)]


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
