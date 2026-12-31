"""Concept figures for conductors, dielectrics and capacitance (Fields, Chapter 2).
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


@fig("em2-drift", 460, 200)
def _():
    o = [line(30, 60, 400, 60, w=2), line(30, 130, 400, 130, w=2), ellipse(400, 95, 12, 35), ellipse(30, 95, 12, 35)]
    o += [rect(250, 61, 150, 68, BLUE, sw=0, fill=BLUE, op=0.14), line(250, 60, 250, 130, BLUE, dash=True)]
    for x, y in [(70, 80), (110, 110), (150, 78), (190, 112), (225, 84), (280, 80), (300, 112), (335, 84), (365, 112)]:
        o += [charge(x, y, "-", BLUE, 7), arrow(x + 9, y, x + 27, y, BLUE, 1.4, head=5)]
    o += [both(250, 148, 400, 148), t(325, 166, "length v_d (walk in 1 second)", BLUE), t(418, 95, "area A", anchor="start", size=12)]
    o += [arrow(150, 30, 70, 30, RED, 2), t(160, 30, "field E and current I (electrons walk the other way)", RED, anchor="start", size=12)]
    return o


@fig("em2-shield", 460, 250)
def _():
    o = []
    for y in (50, 90, 130, 170, 210):
        if y in (50, 210):
            o += [path(f"M20 {y} Q 230 {y + (-26 if y == 50 else 26)} 440 {y}", RED), head(236, y + (-13 if y == 50 else 13), 0, RED)]
        else:
            o += [arrow(20, y, 146, y, RED), arrow(314, y, 440, y, RED)]
    o += [rect(160, 62, 140, 136, INK, sw=2, fill=INK, op=0.05, rx=14)]
    for y in (84, 107, 130, 153, 176):
        o += [charge(160, y, "-", BLUE, 8), charge(300, y, "+", RED, 8)]
    o += [t(230, 116, "E = 0 inside", bold=True), t(230, 138, "one potential", size=12), t(230, 236, "outside field + own field of the two layers = 0", size=12), t(60, 32, "outside field", RED, size=12)]
    return o


@fig("em2-images", 520, 300)
def _():
    x0, gy, h = 200, 150, 90
    o = [line(20, gy, 380, gy, w=3), t(388, gy, "V = 0", anchor="start", bold=True)]
    for i in range(20, 380, 14):
        o += [line(i, gy + 10, i + 8, gy + 2, w=0.8)]
    q = (x0, gy - h)
    k = lambda x, y: (((x - x0) / ((x - x0) ** 2 + (y - gy + h) ** 2) ** 1.5 - (x - x0) / ((x - x0) ** 2 + (y - gy - h) ** 2) ** 1.5),
                      ((y - gy + h) / ((x - x0) ** 2 + (y - gy + h) ** 2) ** 1.5 - (y - gy - h) / ((x - x0) ** 2 + (y - gy - h) ** 2) ** 1.5))
    for a in range(-30, 211, 30):
        x, y = pol(q[0], q[1], 12, -a if a else 0)
        pts = [(x, y)]
        for _i in range(900):
            ex, ey = k(x, y)
            n = math.hypot(ex, ey)
            x, y = x + ex / n * 1.5, y + ey / n * 1.5
            pts.append((x, y))
            if y >= gy or not (15 < x < 385) or y < 12:
                break
        o += [poly(pts[::4] + [pts[-1]], BLUE)]
        if y >= gy:
            o += [head(x, gy - 2, -90, BLUE, 7)]
    o += [charge(*q, "+", RED, 12), charge(x0, gy + h, "-", BLUE, 12), line(x0, gy + 12, x0, gy + h - 13, dash=True, w=1)]
    o += [t(x0, q[1] - 24, "+Q", RED), t(x0 + 22, gy + h, "−Q (image)", BLUE, anchor="start"), both(60, q[1], 60, gy), t(48, gy - h / 2, "h"), both(60, gy + 4, 60, gy + h), t(48, gy + h / 2, "h")]
    o += [t(396, 60, "above: real field", BLUE, anchor="start", size=12), t(396, 78, "= field of the pair", BLUE, anchor="start", size=12), t(396, 220, "below: metal,", anchor="start", size=12), t(396, 238, "really E = 0", anchor="start", size=12)]
    return o


@fig("em2-corner", 360, 280)
def _():
    cx, cy, d = 180, 140, 75
    o = [line(cx, cy, 340, cy, w=3), line(cx, cy, cx, 14, w=3), line(20, cy, cx, cy, dash=True, w=1), line(cx, cy, cx, 266, dash=True, w=1)]
    o += [charge(cx + d, cy - d, "+", RED, 12), charge(cx - d, cy - d, "-", BLUE, 12), charge(cx + d, cy + d, "-", BLUE, 12), charge(cx - d, cy + d, "+", RED, 12)]
    o += [t(cx + d + 20, cy - d - 14, "+Q (real)", RED, anchor="start"), t(cx - d, cy - d - 24, "image −Q", BLUE), t(cx + d, cy + d + 24, "image −Q", BLUE), t(cx - d, cy + d + 24, "image +Q", RED)]
    o += [both(cx + 3, cy - d + 20, cx + d, cy - d + 20), t(cx + d / 2, cy - d + 34, "d"), t(320, cy - 14, "V = 0", size=12), t(cx - 24, 24, "V = 0", size=12)]
    return o


@fig("em2-laplace", 440, 230)
def _():
    x0, y0, w = 60, 180, 280
    o = [axes(x0, y0, w + 60, 160, "x", "V"), line(x0 + w, 20, x0 + w, y0, w=3), line(x0, 20, x0, y0, w=3)]
    o += [line(x0, y0, x0 + w, 60, BLUE, 2.4), curve(lambda u: (x0 + w * u, y0 - 4 * 85 * u * (1 - u)), 0, 1, color=RED, w=2.4)]
    o += [t(x0 + w + 8, 60, "V_0", BLUE, anchor="start"), t(x0 + 175, 72, "no charge: straight", BLUE, anchor="end", size=12), t(x0 + w / 2, 160, "charge ρ, both plates at 0 V", RED, size=12), t(x0, 200, "x = 0"), t(x0 + w, 200, "x = d")]
    return o


@fig("em2-dipoles", 460, 270)
def _():
    o = [rect(50, 30, 360, 12, RED, fill=RED, op=0.25), rect(50, 228, 360, 12, BLUE, fill=BLUE, op=0.25), rect(50, 60, 360, 150, INK, sw=1.2, fill=GREEN, op=0.08)]
    for i in range(9):
        o += [t(70 + i * 40, 36, "+", RED, 15, bold=True), t(70 + i * 40, 233, "−", BLUE, 16, bold=True)]
    for i in range(7):
        for j in range(3):
            x, y = 82 + i * 49, 86 + j * 48
            o += [ellipse(x, y, 11, 20, w=1), t(x, y - 9, "−", BLUE, 14, bold=True), t(x, y + 9, "+", RED, 13, bold=True)]
    o += [t(420, 66, "bound −", BLUE, anchor="start", size=11), t(420, 204, "bound +", RED, anchor="start", size=11), t(230, 14, "free charge on the plate: ρ_s", RED, size=12), t(230, 256, "field in the slab = 1/ε_r of the field without it", size=12)]
    o += [arrow(24, 60, 24, 210, PURPLE, 2.2), t(14, 135, "E", PURPLE)]
    return o


@fig("em2-tan-delta", 320, 240)
def _():
    ox, oy = 70, 200
    o = [arrow(ox, oy, 290, oy, INK, 2.2), t(300, oy - 12, "V"), arrow(ox, oy, ox, 40, BLUE, 2.2), t(ox - 18, 46, "I_C", BLUE)]
    o += [arrow(ox, oy, ox + 48, oy, RED, 2.4), t(ox + 30, oy + 18, "I_R (loss)", RED), line(ox, 40, ox + 48, 40, dash=True, w=1), line(ox + 48, oy, ox + 48, 40, dash=True, w=1)]
    o += [arrow(ox, oy, ox + 48, 40, PURPLE, 2.4), t(ox + 62, 50, "I", PURPLE, anchor="start"), arc(ox, oy, 80, 73.3, 90), t(ox + 14, oy - 96, "δ"), arc(ox, oy, 34, 0, 73.3), t(ox + 56, oy - 28, "90° − δ", anchor="start", size=12)]
    o += [t(ox + 90, 96, "tan δ = I_R / I_C", anchor="start", bold=True)]
    return o


@fig("em2-boundary", 480, 240)
def _():
    o = [rect(10, 120, 460, 100, INK, sw=0, fill=BLUE, op=0.1), line(10, 120, 470, 120, w=2)]
    o += [t(20, 26, "material 1", anchor="start", size=12), t(20, 208, "material 2", anchor="start", size=12)]
    o += [rect(60, 104, 130, 32, GREEN, sw=1.8), arrow(100, 104, 150, 104, GREEN, 2.2), arrow(150, 136, 100, 136, GREEN, 2.2), arrow(70, 74, 180, 74, RED, 2.2), arrow(70, 166, 180, 166, RED, 2.2), t(125, 58, "E_1t", RED), t(125, 184, "E_2t", RED), t(125, 218, "loop: no net work", GREEN, size=12)]
    o += [ellipse(350, 106, 52, 11, GREEN), ellipse(350, 134, 52, 11, GREEN), line(298, 106, 298, 134, GREEN), line(402, 106, 402, 134, GREEN), arrow(350, 100, 350, 48, PURPLE, 2.4), arrow(350, 192, 350, 142, PURPLE, 2.4), t(364, 56, "D_1n", PURPLE, anchor="start"), t(364, 180, "D_2n", PURPLE, anchor="start"), t(350, 218, "box: in = out", GREEN, size=12)]
    return o


@fig("em2-refraction", 420, 260)
def _():
    o = [rect(10, 130, 400, 120, INK, sw=0, fill=BLUE, op=0.12), line(10, 130, 410, 130, w=2), line(210, 12, 210, 248, dash=True, w=1)]
    a, b = math.radians(30), math.radians(60)
    o += [arrow(210 - 120 * math.sin(b), 130 + 120 * math.cos(b), 210, 130, RED, 2.6), arrow(210, 130, 210 + 110 * math.sin(a), 130 - 110 * math.cos(a), RED, 2.6)]
    o += [arc(210, 130, 44, 60, 90), t(222, 70, "θ_1"), arc(210, 130, 44, 210, 270), t(184, 186, "θ_2"), t(396, 30, "small ε: steep, strong E", anchor="end", size=12), t(396, 232, "large ε: flat, weak E", anchor="end", size=12), t(204, 22, "normal", anchor="end", size=12)]
    return o


@fig("em2-cap-steps", 480, 100)
def _():
    o = []
    for i, (a, b, c) in enumerate([("assume Q", "", INK), ("find E", "Gauss", RED), ("find V", "add up E", PURPLE), ("C = Q / V", "Q cancels", BLUE)]):
        x = 8 + i * 120
        o += [rect(x, 26, 100, 48, c, fill=c, op=0.1, rx=8), t(x + 50, 44 if b else 50, a, c, bold=True)]
        if b:
            o += [t(x + 50, 62, b, c, 11)]
        if i < 3:
            o += [arrow(x + 101, 50, x + 119, 50)]
    return o


@fig("em2-coax", 460, 240)
def _():
    cx, cy = 120, 120
    o = [circle(cx, cy, 100, w=3), circle(cx, cy, 26, RED, 2.4, fill=RED, op=0.2)]
    for k in range(16):
        a = 22.5 * k
        o += [arrow(*pol(cx, cy, 27, a), *pol(cx, cy, 98, a), BLUE, 1.4, head=6)]
    o += [t(cx, cy, "+ρ_L", RED, 12), axes(270, 200, 170, 170, "r", "E")]
    o += [curve(lambda r: (270 + r * 1.35, 200 - 140 * 26 / r), 26, 100, color=BLUE, w=2.4), line(270 + 35, 60, 270 + 35, 200, dash=True, w=1), line(270 + 135, 164, 270 + 135, 200, dash=True, w=1)]
    o += [t(305, 214, "a"), t(405, 214, "b"), t(312, 46, "strongest here", RED, anchor="start", size=12), t(362, 122, "falls as 1/r", BLUE, anchor="start", size=12)]
    return o


@fig("em2-energy", 390, 220)
def _():
    o = [axes(60, 180, 240, 160, "charge", "voltage"), poly([(60, 180), (250, 180), (250, 60)], BLUE, fill=BLUE, op=0.18, close=True, w=0), line(60, 180, 250, 60, BLUE, 2.4), line(250, 60, 250, 180, dash=True, w=1), line(60, 60, 250, 60, dash=True, w=1)]
    o += [t(48, 60, "V"), t(250, 198, "Q"), t(192, 154, "W = ½QV", BLUE, bold=True), t(120, 50, "last bit climbs the full V", size=11, anchor="start")]
    return o


@fig("em2-series-parallel", 480, 260)
def _():
    o = [line(30, 40, 200, 40, w=4), line(30, 180, 200, 180, w=4), rect(30, 42, 170, 60, sw=0, fill=BLUE, op=0.15), rect(30, 102, 170, 76, sw=0, fill=GREEN, op=0.15), line(30, 102, 200, 102, w=1)]
    o += [t(60, 72, "ε_1", BLUE), t(60, 142, "ε_2", GREEN), arrow(130, 42, 130, 176, RED, 2.2), t(116, 206, "one line passes both", RED, size=12), t(116, 226, "SERIES, same D", bold=True), t(116, 20, "layers")]
    x = 270
    o += [line(x, 40, x + 180, 40, w=4), line(x, 180, x + 180, 180, w=4), rect(x, 42, 80, 136, sw=0, fill=BLUE, op=0.15), rect(x + 80, 42, 100, 136, sw=0, fill=GREEN, op=0.15), line(x + 80, 42, x + 80, 178, w=1)]
    o += [t(x + 20, 110, "ε_1", BLUE), t(x + 160, 110, "ε_2", GREEN), arrow(x + 50, 42, x + 50, 176, RED, 2.2), arrow(x + 125, 42, x + 125, 176, RED, 2.2), t(x + 90, 206, "each line stays in one", RED, size=12), t(x + 90, 226, "PARALLEL, same E", bold=True), t(x + 90, 20, "side by side")]
    return o


@fig("em2-map", 460, 300)
def _():
    o = [box(140, 6, 180, 36, "put matter in a field"), box(10, 80, 190, 54, "", RED), box(260, 80, 190, 54, "", GREEN)]
    o += [t(105, 98, "conductor: charges run", RED, bold=True), t(105, 118, "E = 0 inside", RED, 12), t(355, 98, "dielectric: they lean", GREEN, bold=True), t(355, 118, "E falls to 1/ε_r", GREEN, 12)]
    o += [arrow(190, 43, 120, 78), arrow(270, 43, 340, 78)]
    o += [box(10, 176, 190, 40, "images, Laplace", RED), box(260, 176, 190, 40, "borders: E_t, D_n same", GREEN), arrow(105, 135, 105, 174), arrow(355, 135, 355, 174)]
    o += [box(120, 250, 220, 42, "capacitor: C = Q/V, W = ½CV²", BLUE), arrow(105, 217, 180, 248), arrow(355, 217, 280, 248)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or FIGS:
        FIGS[k]()
