"""Concept figures for magnetostatics (Fields, Chapter 3).
Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py.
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


def needle(x, y, deg, s=15):
    c, d = math.cos(math.radians(deg)), -math.sin(math.radians(deg))
    n = lambda a, b: (x + a * c - b * d, y + a * d + b * c)
    return poly([n(s, 0), n(0, 5), n(0, -5)], RED, 1, fill=RED, op=0.8, close=True) + poly([n(-s, 0), n(0, 5), n(0, -5)], BLUE, 1, fill=BLUE, op=0.4, close=True)


def ring(cx, cy, r, ccw=True, color=GREEN, a=0):
    """A field circle with two arrow heads."""
    o = circle(cx, cy, r, color, 1.6)
    for b in (a, a + 180):
        x, y = pol(cx, cy, r, b)
        o += head(x, y, b + (90 if ccw else -90), color, 9)
    return o


@fig("em3-oersted", 440, 240)
def _():
    cx, cy = 130, 120
    o = [circle(cx, cy, 45, GREEN, 1, True), circle(cx, cy, 85, GREEN, 1, True), outof(cx, cy, INK, 11), t(cx + 2, cy + 24, "I", bold=True)]
    o += [needle(*pol(cx, cy, 85, a), a + 90) for a in range(0, 360, 45)] + [needle(*pol(cx, cy, 45, a), a + 90, 11) for a in range(0, 360, 90)]
    o += [lines(250, 80, ["The current comes towards you.", "Every needle stands across the", "line to the wire.", "Together they show circles."])]
    return o


@fig("em3-biot", 380, 220)
def _():
    o = [path("M40 200 Q 60 120 110 100 Q 170 76 180 20", INK, 3), line(98, 106, 124, 94, RED, 6), arrow(98, 106, 142, 86, RED, 2.6), t(118, 128, "I dl", RED, bold=True), arrow(112, 100, 290, 150, BLUE, 1.8), t(206, 116, "R", BLUE), dot(296, 152), t(310, 170, "point P"), arc(112, 100, 34, -16, 24), t(158, 96, "θ"), into(296, 126, GREEN, 9), t(296, 104, "dH into page", GREEN, 12), head(177, 40, 80, INK, 9), t(194, 40, "I")]
    return o


@fig("em3-finite", 360, 240)
def _():
    o = [line(80, 20, 80, 220, INK, 5), arrow(80, 60, 80, 34, RED, 2), t(64, 40, "I", RED), dot(250, 140), t(264, 140, "P", anchor="start"), line(80, 140, 250, 140, dash=True), t(170, 154, "ρ"), line(250, 140, 80, 20, BLUE), line(250, 140, 80, 220, BLUE)]
    o += [arc(250, 140, 50, 144.8, 180, RED), arc(250, 140, 62, 180, 205.2, PURPLE), t(184, 118, "α_2 (+)", RED, 12), t(196, 182, "α_1 (−)", PURPLE, 12)]
    return o


@fig("em3-two-wires", 460, 210)
def _():
    o = []
    for x, k in ((110, 0), (350, 1)):
        a, b = x - 55, x + 55
        o += [ring(a, 90, 38, True, GREEN, 90), ring(b, 90, 38, k == 0, PURPLE, 90), outof(a, 90, INK), outof(b, 90, INK) if k == 0 else into(b, 90, INK)]
        o += [arrow(x - 6, 100, x - 6, 66, GREEN, 2.4), arrow(x + 7, 66, x + 7, 100, PURPLE, 2.4) if k == 0 else arrow(x + 7, 100, x + 7, 66, PURPLE, 2.4)]
        o += [t(x, 150, "same direction" if k == 0 else "opposite", bold=True), t(x, 168, "middle: cancel" if k == 0 else "middle: add", size=12), t(x, 186, "wires attract" if k == 0 else "wires repel", RED, 12)]
        o += [arrow(a, 20, a + 28, 20, RED), arrow(b, 20, b - 28, 20, RED)] if k == 0 else [arrow(a + 14, 20, a - 14, 20, RED), arrow(b - 14, 20, b + 14, 20, RED)]
    return o


@fig("em3-ampere", 440, 220)
def _():
    o = [outof(110, 110, INK, 10), path("M60 60 Q 120 20 170 60 Q 210 110 160 160 Q 100 200 50 150 Q 30 100 60 60 z", BLUE, 2.4), head(170, 60, -45, BLUE, 10), line(110, 110, 170, 60, dash=True), line(110, 110, 189, 96, dash=True), t(154, 88, "dφ", size=12), t(110, 210, "once round: 360°, gives I", BLUE, bold=True)]
    o += [outof(260, 110, INK, 10), path("M320 70 Q 380 40 410 90 Q 420 150 360 160 Q 310 140 320 70 z", RED, 2.4), head(410, 90, -80, RED, 10), line(260, 110, 352, 54, dash=True), line(260, 110, 370, 160, dash=True), t(350, 210, "forward and back: gives 0", RED, bold=True)]
    return o


@fig("em3-wire", 420, 230)
def _():
    a = 110
    o = [axes(50, 190, 330, 160, "ρ", "H"), rect(50, 30, a, 160, sw=0, fill=ORANGE, op=0.15), line(50, 190, 50 + a, 60, BLUE, 2.6), curve(lambda r: (50 + r, 190 - 130 * a / r), a, 320, color=BLUE, w=2.6), line(50 + a, 60, 50 + a, 190, dash=True, w=1)]
    o += [t(50 + a, 206, "a (skin)"), t(105, 178, "inside", ORANGE, 12), t(94, 92, "∝ ρ", BLUE), t(270, 92, "outside ∝ 1/ρ", BLUE), t(50 + a + 8, 48, "I / 2πa", anchor="start")]
    return o


@fig("em3-sheet", 420, 190)
def _():
    o = []
    for i in range(12):
        o.append(outof(40 + i * 30, 95, INK, 8))
    o += [rect(130, 45, 150, 100, BLUE, 2, True), arrow(260, 45, 150, 45, GREEN, 2.6), arrow(150, 145, 260, 145, GREEN, 2.6), t(205, 30, "H = K/2", GREEN), t(205, 162, "H = K/2", GREEN), t(205, 124, "inside: K·w", BLUE, 12), t(380, 66, "K towards you", size=12)]
    return o


@fig("em3-solenoid", 440, 200)
def _():
    o = [rect(50, 60, 330, 80, INK, 0.8, True)]
    for i in range(12):
        x = 62 + i * 28
        o += [outof(x, 60, INK, 9), into(x, 140, INK, 9)]
    for y in (82, 100, 118):
        o.append(arrow(60, y, 370, y, GREEN, 1.8))
    o += [rect(150, 20, 140, 80, RED, 2.2, True), t(300, 26, "outside: 0", RED, 12, "start"), t(220, 88, "H·l counts", RED, 12), t(410, 100, "H = nI", GREEN, bold=True), t(220, 172, "turns inside the loop: n·l", RED, 12)]
    return o


@fig("em3-divb", 440, 230)
def _():
    o = []
    for x, w in ((60, 160), (270, 60), (360, 60)):
        o += [rect(x, 95, w / 2, 40, BLUE, 1.6, fill=BLUE, op=0.2), rect(x + w / 2, 95, w / 2, 40, RED, 1.6, fill=RED, op=0.2), t(x + w / 4, 115, "S", BLUE, bold=True), t(x + 3 * w / 4, 115, "N", RED, bold=True)]
    for h in (34, 62):
        o += [path(f"M218 98 C 262 {95 - h} 18 {95 - h} 62 98", GREEN), head(136, 97 - h * .75, 180, GREEN), path(f"M218 132 C 262 {135 + h} 18 {135 + h} 62 132", GREEN), head(136, 133 + h * .75, 180, GREEN)]
    o += [t(140, 210, "lines are closed loops", GREEN, 12), t(345, 160, "cut it: two magnets", bold=True), t(345, 178, "never a pole alone", size=12)]
    return o


@fig("em3-boundary", 400, 220)
def _():
    o = [rect(10, 110, 380, 100, sw=0, fill=INK, op=0.1), line(10, 110, 390, 110, w=2)]
    for x in (120, 210, 300):
        o += [arrow(x - 80, 176, x, 111, RED, 2.2), arrow(x, 109, x + 3, 34, RED, 2.2)]
    o += [t(20, 30, "air", anchor="start"), t(20, 196, "iron, μ_r large", anchor="start"), line(300, 110, 300, 186, dash=True, w=1), arc(300, 110, 34, 219, 270), t(284, 156, "θ_1"), t(330, 60, "square to", size=12, anchor="start"), t(330, 76, "the surface", size=12, anchor="start")]
    return o


@fig("em3-circle", 360, 230)
def _():
    cx, cy, r = 180, 115, 78
    o = [into(x, y, GREEN, 7) for x in range(40, 340, 56) for y in (30, 86, 144, 200)]
    o += [circle(cx, cy, r, BLUE, 2.2), charge(cx + r, cy, "+", RED), arrow(cx + r, cy - 10, cx + r, cy - 62, BLUE, 2.4), arrow(cx + r - 10, cy, cx + r - 52, cy, RED, 2.6), t(cx + r + 14, cy - 48, "v", BLUE, bold=True), t(cx + r - 34, cy + 16, "force", RED), dot(cx, cy), line(cx, cy, *pol(cx, cy, r, 215), dash=True), t(cx + 4, cy + 56, "r = mv/qB", size=12)]
    return o


@fig("em3-cycloid", 440, 190)
def _():
    k = 22
    f = lambda a: (50 + k * (a - math.sin(a)), 140 - k * (1 - math.cos(a)))
    o = [arrow(30, 150, 30, 50, RED, 2.2), t(30, 38, "E", RED, bold=True), outof(400, 40, GREEN, 9), t(400, 62, "B towards you", GREEN, 12, "middle"), curve(f, 0, 5 * math.pi, 200, color=BLUE, w=2.6), line(30, 140, 420, 140, dash=True, w=1)]
    o += [charge(50, 140, "+", RED), arrow(150, 168, 300, 168, PURPLE, 2.4), t(225, 182, "drift E/B, along E × B", PURPLE, 12), t(190, 154, "rest", size=12)]
    return o


@fig("em3-l-steps", 460, 90)
def _():
    o = []
    for i, (a, b, c) in enumerate([("I", "assume", INK), ("H", "Ampère", RED), ("B", "× μ", PURPLE), ("Φ", "× area", GREEN), ("λ", "× turns", ORANGE), ("L", "÷ I", BLUE)]):
        x = 6 + i * 76
        o += [rect(x, 20, 58, 50, c, fill=c, op=0.1, rx=8), t(x + 29, 38, a, c, 16, bold=True), t(x + 29, 57, b, c, 11)]
        if i < 5:
            o.append(arrow(x + 59, 45, x + 75, 45, head=6))
    return o


@fig("em3-loop-wire", 360, 230)
def _():
    o = [line(50, 15, 50, 215, INK, 4), arrow(50, 80, 50, 40, RED), t(34, 50, "I", RED), rect(150, 60, 110, 110, BLUE, 2.4)]
    for i, w in enumerate((9, 7, 6, 5, 4)):
        for j in range(3):
            o.append(into(162 + i * 22, 84 + j * 31, GREEN, w))
    o += [both(52, 190, 148, 190), t(100, 204, "d"), both(150, 190, 260, 190), t(205, 204, "a"), t(276, 115, "a", BLUE), rect(178, 60, 10, 110, RED, 1.2, fill=RED, op=0.25), t(183, 48, "dx", RED, 12)]
    return o


@fig("em3-map", 460, 300)
def _():
    o = [box(140, 6, 180, 38, "current makes H", INK), box(8, 78, 200, 50, ["Biot and Savart:", "add small pieces"], BLUE), box(252, 78, 200, 50, ["Ampère: walk round it", "curl H = J"], BLUE)]
    o += [arrow(190, 45, 120, 76), arrow(270, 45, 340, 76), box(140, 160, 180, 40, "B = μH, div B = 0", GREEN), arrow(108, 129, 170, 158), arrow(352, 129, 290, 158)]
    o += [box(8, 240, 130, 46, ["borders:", "H_t, B_n same"], PURPLE, 12), box(165, 240, 130, 46, ["force:", "q v × B, BIl"], RED, 12), box(322, 240, 130, 46, ["inductance:", "flux per ampere"], ORANGE, 12), arrow(180, 201, 90, 238), arrow(230, 201, 230, 238), arrow(280, 201, 380, 238)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
