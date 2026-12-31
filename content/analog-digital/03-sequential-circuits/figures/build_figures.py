"""Concept figures for flip-flops, counters and timers (Digital, Chapter 3).
Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py. The q-*.svg files belong to exam questions.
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


def ff(x, y, w=60, h=70, name="D", color=BLUE, q="Q"):
    """A flip-flop box with a clock mark; (x, y) = top left."""
    return rect(x, y, w, h, color, 2, fill=color, op=0.1, rx=4) + t(x + 14, y + 20, name, color, bold=True) + t(x + w - 14, y + 20, q, color) + poly([(x, y + h - 22), (x + 9, y + h - 16), (x, y + h - 10)], color, 1.6)


@fig("ad3-loop", 460, 150)
def _():
    o = []
    for x0, a in ((20, 1), (250, 0)):
        g1, i1, o1 = gate("NOT", x0 + 40, 50, color=BLUE)
        g2, i2, o2 = gate("NOT", x0 + 120, 50, color=RED)
        o += [g1, g2, wire(o1, i2[0]), poly([o2, (x0 + 180, 50), (x0 + 180, 100), (x0 + 10, 100), (x0 + 10, 50), i1[0]], INK, 1.6)]
        o += [t(x0 + 14, 34, a, GREEN, 16, bold=True), t(x0 + 92, 34, 1 - a, GREEN, 16, bold=True), t(x0 + 176, 34, a, GREEN, 16, bold=True), t(x0 + 95, 126, f"state {a}: agrees with itself", size=12)]
    return o


@fig("ad3-sr", 380, 210)
def _():
    g1, i1, o1 = gate("NOR", 150, 55, color=BLUE)
    g2, i2, o2 = gate("NOR", 150, 155, color=RED)
    o = [g1, g2, wire((60, 45), i1[0]), wire((60, 165), i2[1]), t(46, 45, "R", bold=True), t(46, 165, "S", bold=True)]
    o += [line(*o1, 290, 55), line(*o2, 290, 155), dot(240, 55), dot(240, 155), t(304, 55, "Q", BLUE, bold=True), t(304, 155, "Q̄", RED, bold=True)]
    o += [poly([(240, 55), (240, 88), (112, 122), (112, 145), i2[0]], BLUE, 1.6), poly([(240, 155), (240, 122), (112, 88), (112, 65), i1[1]], RED, 1.6)]
    o += [t(300, 105, "each feeds the other", size=12)]
    return o


@fig("ad3-latch-ff", 470, 230)
def _():
    o = []
    ck = [(60, 0), (90, 1), (150, 0), (210, 1), (270, 0), (330, 1), (390, 0)]
    d = [(60, 0), (105, 1), (130, 0), (180, 1), (240, 0), (300, 1)]
    la = [(60, 0), (105, 1), (130, 0), (210, 1), (240, 0), (330, 1)]
    f = [(60, 0), (210, 1), (330, 1)]
    for y, n, s, c in ((45, "clock", ck, INK), (95, "D", d, PURPLE), (150, "latch", la, RED), (205, "flip-flop", f, BLUE)):
        o += [t(48, y - 12, n, c, 13, "end", bold=True), pulse(60, y, 26, s, 450, c, 2)]
    for a in (90, 210, 330):
        o += [rect(a, 14, 60, 142, sw=0, fill=RED, op=0.08), line(a, 14, a, 208, BLUE, 1, True)]
    return o


@fig("ad3-ripple", 470, 300)
def _():
    o = []
    for k in range(3):
        x = 70 + k * 130
        o += [ff(x, 20, name="T", q=f"Q_{k}"), t(x - 12, 40, "1", size=12), circle(x - 4, 74, 4, BLUE)]
        if k < 2:
            o.append(wire((x + 60, 40), (x + 84, 40), (x + 84, 74), (x + 122, 74)))
    o += [line(20, 74, 62, 74), t(22, 62, "clock", size=12, anchor="start"), line(390, 40, 416, 40)]
    ys, w = (140, 180, 220, 260), 46
    x0 = 60
    names = ("clock", "Q_0", "Q_1", "Q_2")
    clk = [(x0, 0)] + [(x0 + w * i / 2 + 10, (i + 1) % 2) for i in range(17)]
    o.append(pulse(x0, ys[0], 22, clk, x0 + 400, INK, 1.8))
    for b in range(3):
        s, last = [], None
        for n in range(9):
            v = (n >> b) & 1
            if v != last:
                s.append((x0 if n == 0 else x0 + 10 + w * (n - .5), v))
                last = v
        o.append(pulse(x0, ys[b + 1], 22, s, x0 + 400, (BLUE, GREEN, RED)[b], 2))
    o += [t(50, y - 10, n, size=12, anchor="end") for y, n in zip(ys, names)]
    o += [t(x0 + 10 + w * n, 284, n, size=12, bold=True) if n else t(x0 + 10, 284, "0", size=12, bold=True) for n in range(8)]
    return o


@fig("ad3-shift", 440, 190)
def _():
    o = []
    for k in range(4):
        x = 60 + k * 95
        o += [ff(x, 20, 56, 62), line(x - (39 if k else 30), 40, x, 40), dot(x - 14, 108, INK, 3), poly([(x - 14, 108), (x - 14, 66), (x, 66)], INK, 1.4)]
    o += [line(20, 108, 331, 108), t(24, 122, "clock", size=12, anchor="start"), line(401, 40, 426, 40), t(16, 26, "in", size=12, anchor="start"), t(428, 26, "out", size=12, anchor="end")]
    for i, row in enumerate(("1 0 1 1", "0 1 0 1")):
        o += [t(38, 146 + 26 * i, ("before", "after")[i], size=12)] + [t(88 + k * 95, 146 + 26 * i, c, (GREEN, BLUE)[i], 16, bold=True) for k, c in enumerate(row.split())]
    o += [arrow(98 + 95 * k, 152, 78 + 95 * (k + 1), 166, GREEN, 1.3, head=6) for k in range(3)]
    return o


@fig("ad3-ring", 460, 200)
def _():
    o = []
    for cx, name, seq, c in ((110, "ring: 3 states", ["100", "010", "001"], BLUE), (330, "Johnson: 6 states", ["000", "100", "110", "111", "011", "001"], RED)):
        n = len(seq)
        for i, s in enumerate(seq):
            a = 90 - 360 * i / n
            x, y = pol(cx, 92, 66, a)
            o += [rect(x - 20, y - 12, 40, 24, c, 1.6, fill=c, op=0.12, rx=12), t(x, y, s, c, 13, bold=True)]
            m = a - 180 / n
            p, q = pol(cx, 92, 66, m + (22 if n == 3 else 6)), pol(cx, 92, 66, m - (22 if n == 3 else 8))
            o.append(arrow(*p, *q, c, 1.6, head=7))
        o.append(t(cx, 188, name, c, bold=True))
    return o


@fig("ad3-machine", 420, 170)
def _():
    o = [box(120, 20, 120, 56, ["gates:", "next state"], GREEN), box(290, 20, 90, 56, ["flip-flops:", "state"], BLUE), arrow(241, 48, 288, 48), arrow(40, 36, 118, 36), t(74, 24, "input", size=12)]
    o += [poly([(381, 48), (404, 48), (404, 120), (90, 120), (90, 62), (112, 62)], BLUE, 1.8), head(118, 62, 0, BLUE), t(250, 136, "the state goes back", BLUE, 12), arrow(335, 100, 335, 78, INK), t(335, 108, "clock", size=12)]
    return o


@fig("ad3-101", 440, 210)
def _():
    P = {"A": (80, 110), "B": (220, 110), "C": (360, 110)}
    o = []
    for k, (x, y) in P.items():
        o += [circle(x, y, 26, BLUE, 2, fill=BLUE, op=0.1), t(x, y, k, BLUE, 16, bold=True)]
    o += [arrow(108, 104, 192, 104), t(150, 92, "1/0"), arrow(248, 104, 332, 104), t(290, 92, "0/0"), path("M342 130 Q 290 166 240 131", RED, 2.4), head(238, 129, 145, RED), t(290, 166, "1/1: hit!", RED, bold=True)]
    o += [path("M350 86 Q 220 6 92 84", INK, 1.6), head(90, 86, 215), t(220, 34, "0/0"), path("M60 92 C 20 50 80 40 76 82", INK, 1.6), head(77, 83, 275), t(36, 52, "0/0"), path("M208 134 C 190 184 250 184 232 136", INK, 1.6), head(231, 135, 105), t(220, 188, "1/0"), t(80, 154, "nothing yet", size=11), t(376, 154, "10 seen", size=11, anchor="start"), t(172, 146, "1 seen", size=11)]
    return o


@fig("ad3-multi", 470, 210)
def _():
    o = []
    rows = [("bistable", [(110, 0), (190, 1), (320, 0)], [(190, "push"), (320, "push")], BLUE), ("monostable", [(110, 0), (190, 1), (250, 0)], [(190, "push")], GREEN), ("astable", [(110, 0), (140, 1), (180, 0), (220, 1), (260, 0), (300, 1), (340, 0), (380, 1), (420, 0)], [], RED)]
    for i, (n, s, p, c) in enumerate(rows):
        y = 56 + i * 64
        o += [t(98, y - 12, n, c, 13, "end", bold=True), pulse(110, y, 28, s, 450, c, 2.4)]
        for x, k in p:
            o += [arrow(x, y + 22, x, y + 4, INK, 1.4, head=6), t(x + 6, y + 18, k, size=11, anchor="start")]
    o += [both(190, 90, 250, 90, GREEN), t(264, 98, "fixed time, then back", GREEN, 11, "start")]
    return o


@fig("ad3-555", 470, 290)
def _():
    o = [rect(120, 16, 300, 250, INK, 1.4, True), line(70, 20, 170, 20), t(56, 20, "V_CC")]
    for i, y in enumerate((30, 110, 190)):
        o += [zigzag(170, y, 170, y + 50, color=PURPLE), line(170, y - 10 if i == 0 else y - 30, 170, y), t(152, y + 25, "R", PURPLE, 12)]
    o += [line(170, 240, 170, 254), line(158, 254, 182, 254, w=2.4), dot(170, 95), dot(170, 175)]
    for y, m, c in ((110, "⅔", RED), (190, "⅓", GREEN)):
        o += [poly([(230, y - 24), (230, y + 24), (272, y)], c, 2, fill=c, op=0.1, close=True)]
    o += [line(170, 95, 230, 95), line(170, 175, 230, 175), t(200, 84, "⅔ V_CC", RED, 11), t(200, 164, "⅓ V_CC", GREEN, 11)]
    o += [line(60, 125, 230, 125, ORANGE), line(100, 125, 100, 205, ORANGE), line(100, 205, 230, 205, ORANGE), dot(100, 125, ORANGE, 3), t(56, 112, "capacitor", ORANGE, 12)]
    o += [rect(310, 110, 56, 80, BLUE, 2, fill=BLUE, op=0.1, rx=4), t(324, 128, "R", BLUE), t(324, 172, "S", BLUE), t(350, 128, "Q", BLUE), wire((272, 110), (290, 110), (290, 128), (310, 128)), wire((272, 190), (290, 190), (290, 172), (310, 172)), line(366, 128, 440, 128), t(446, 116, "out", anchor="end")]
    o += [t(300, 88, "above ⅔: reset", RED, 12, "start"), t(286, 214, "below ⅓: set", GREEN, 12, "start"), t(300, 246, "reset also empties the capacitor", size=12)]
    return o


@fig("ad3-map", 470, 290)
def _():
    o = []
    X = [("two inverters", "in a loop", BLUE), ("SR latch", "two buttons", BLUE), ("flip-flop", "only at the edge", BLUE)]
    for i, (a, b, c) in enumerate(X):
        o += [box(8 + i * 156, 10, 142, 48, [a, b], c)]
        if i < 2:
            o.append(arrow(151 + i * 156, 34, 163 + i * 156, 34, head=6))
    o += [box(60, 104, 150, 40, "T: toggles", GREEN), box(260, 104, 150, 40, "D: copies", PURPLE), arrow(360, 59, 170, 102), arrow(390, 59, 345, 102)]
    o += [box(60, 184, 150, 40, "counters", GREEN), box(260, 184, 150, 40, "registers, ring", PURPLE), arrow(135, 145, 135, 182), arrow(335, 145, 335, 182)]
    o += [box(110, 246, 250, 36, "state machine: state + gates", ORANGE), arrow(135, 225, 180, 244), arrow(335, 225, 290, 244)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
