"""Concept figures for vectors and electrostatics (Fields, Chapter 1).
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


@fig("em1-distance", 420, 230)
def _():
    o = [axes(50, 200, 330, 180, "x", "y")]
    P, Q = (120, 80), (310, 120)
    o += [arrow(50, 200, *P, BLUE), arrow(50, 200, *Q, BLUE), arrow(*P, *Q, RED, 2.4), dot(*P), dot(*Q)]
    o += [t(74, 136, "r_P", BLUE), t(200, 170, "r_Q", BLUE), t(225, 84, "R = r_Q − r_P", RED, bold=True), t(118, 62, "P (start)"), t(330, 106, "Q (end)")]
    return o


@fig("em1-dot-cross", 640, 240)
def _():
    o = [arrow(40, 180, 270, 180, BLUE, 2.4), arrow(40, 180, 200, 70, RED, 2.4), line(200, 70, 200, 180, dash=True), arc(40, 180, 40, 0, 34.5)]
    o += [t(262, 198, "A", BLUE, bold=True), t(210, 60, "B", RED, bold=True), t(92, 164, "θ"), line(40, 190, 200, 190, GREEN, 4), t(120, 206, "shadow = B cos θ", GREEN)]
    o += [t(150, 24, "A · B = A × (shadow of B on A)")]
    x = 350
    o += [poly([(x, 180), (x + 170, 180), (x + 250, 80), (x + 80, 80)], fill=GREEN, op=0.15, close=True, w=0.8)]
    o += [arrow(x, 180, x + 170, 180, BLUE, 2.4), arrow(x, 180, x + 80, 80, RED, 2.4), line(x + 80, 80, x + 80, 180, dash=True), arc(x, 180, 34, 0, 51), t(x + 44, 164, "θ")]
    o += [t(x + 165, 198, "A", BLUE, bold=True), t(x + 72, 66, "B", RED, bold=True), t(x + 88, 130, "B sin θ", anchor="start"), t(x + 130, 24, "|A × B| = area of the parallelogram"), t(x + 180, 110, "area", GREEN)]
    o += [t(x + 125, 222, "direction: square to the page (right-hand rule)", size=12)]
    return o


@fig("em1-coords", 680, 270)
def _():
    o = []
    for k, (x0, name) in enumerate([(60, "Cartesian (x, y, z)"), (280, "Cylindrical (r, φ, z)"), (500, "Spherical (R, θ, φ)")]):
        y0 = 190
        o += [arrow(x0 + 40, y0, x0 + 160, y0, w=1.2), arrow(x0 + 40, y0, x0 - 14, y0 + 44, w=1.2), arrow(x0 + 40, y0, x0 + 40, y0 - 145, w=1.2)]
        o += [t(x0 + 170, y0, "y", italic=True), t(x0 - 20, y0 + 50, "x", italic=True), t(x0 + 50, y0 - 145, "z", italic=True), t(x0 + 75, 18, name, bold=True)]
        O, P, F = (x0 + 40, y0), (x0 + 110, y0 - 85), (x0 + 110, y0 + 28)
        o += [dot(*P, RED, 5), t(P[0] + 14, P[1] - 6, "P", RED, bold=True), line(*P, *F, dash=True)]
        if k == 0:
            o += [line(*F, x0 + 76 + 68, y0, BLUE, dash=True), line(*F, x0 + 6, y0 + 28, BLUE, dash=True), t(x0 + 124, y0 - 25, "z", GREEN), t(x0 + 58, y0 + 40, "y", GREEN), t(x0 + 140, y0 + 18, "x", GREEN)]
        if k == 1:
            o += [arrow(*O, *F, BLUE, 2), t(x0 + 82, y0 + 4, "r", BLUE, bold=True), t(x0 + 122, y0 - 25, "z", GREEN, bold=True), arc(*O, 26, 219, 338, ORANGE, end=True), t(x0 + 44, y0 + 38, "φ", ORANGE, bold=True)]
        if k == 2:
            o += [arrow(*O, *P, BLUE, 2), line(*O, *F, dash=True), t(x0 + 84, y0 - 38, "R", BLUE, bold=True), arc(*O, 42, 90, 51, GREEN, end=True), t(x0 + 60, y0 - 54, "θ", GREEN, bold=True),
                  arc(*O, 26, 219, 338, ORANGE, end=True), t(x0 + 44, y0 + 38, "φ", ORANGE, bold=True), t(x0 + 112, y0 + 42, "R sin θ", size=12)]
    return o


@fig("em1-dv", 560, 260)
def _():
    cx, cy = 60, 220
    o = [t(180, 18, "seen from above (along z)"), arrow(cx, cy, cx + 270, cy, w=1.2), arrow(cx, cy, cx, cy - 195, w=1.2), dot(cx, cy)]
    a1, a2, r1, r2 = 32, 50, 140, 195
    p = [pol(cx, cy, r1, a1 + (a2 - a1) * i / 12) for i in range(13)] + [pol(cx, cy, r2, a2 - (a2 - a1) * i / 12) for i in range(13)]
    o += [poly(p, RED, 2, fill=RED, op=0.2, close=True), line(cx, cy, *pol(cx, cy, r1, a1), dash=True), line(cx, cy, *pol(cx, cy, r1, a2), dash=True)]
    o += [arc(cx, cy, 60, a1, a2, ORANGE), t(*pol(cx, cy, 78, 41), "dφ", ORANGE), t(*pol(cx, cy, 168, 24), "dr", BLUE, bold=True), t(*pol(cx, cy, 222, 41), "r dφ", GREEN, bold=True)]
    o += [t(*pol(cx, cy, 108, 60), "r"), lines(330, 80, ["Turn by dφ at distance r:", "you move along an arc of length r dφ.", "", "So the small box has the sides", "dr,  r dφ  and  dz (out of the page),", "and dv = r dr dφ dz."])]
    return o


@fig("em1-gradient", 600, 260)
def _():
    o = []
    for i, r in enumerate((110, 84, 58, 32)):
        o += [ellipse(180, 130, r * 1.35, r * 0.95, BLUE, 1.6), t(180, 130 + r * 0.95 + 8 if i else 245, f"{10 * (i + 1)} V", BLUE, 11)]
    for a in (20, 60, 120, 160, 200, 340):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        x, y = 180 + 113 * c, 130 - 80 * s
        nx, ny = c / 1.35, s / .95
        n = math.hypot(nx, ny)
        o.append(arrow(x, y, x - 34 * nx / n, y + 34 * ny / n, RED, 2.2))
    o += [dot(180, 130), t(180, 116, "top"), lines(370, 80, ["blue: lines of equal V", ], BLUE), lines(370, 104, ["red: gradient, points uphill"], RED),
          lines(370, 140, ["• square to the lines of equal V", "• long where the lines are close (steep)", "• E = −∇V would point downhill"])]
    return o


@fig("em1-div-box", 600, 230)
def _():
    x, y, w, h, d = 220, 80, 130, 90, 30
    o = [rect(x, y, w, h, BLUE, 2), poly([(x, y), (x + d, y - d), (x + w + d, y - d), (x + w, y)], BLUE, 2), poly([(x + w, y), (x + w + d, y - d), (x + w + d, y + h - d), (x + w, y + h)], BLUE, 2)]
    o += [arrow(110, 125, 214, 125, RED, 2.6), arrow(x + w + 18, 110, x + w + 160, 110, RED, 3.4)]
    o += [t(110, 100, "enters:", RED), t(110, 145, "Aₓ · Δy Δz", RED), t(480, 86, "leaves:", RED), t(500, 134, "(Aₓ + change over Δx) · Δy Δz", RED)]
    o += [both(x, y + h + 14, x + w, y + h + 14), t(x + w / 2, y + h + 28, "Δx"), t(x - 12, y + h - 12, "Δz"), t(x + w + 22, y + h + 2, "Δy", anchor="start"), t(300, 20, "leaves − enters = only the change of Aₓ is left", GREEN, bold=True)]
    return o


@fig("em1-div-theorem", 560, 240)
def _():
    o = []
    for i in range(4):
        for j in range(3):
            o.append(rect(60 + i * 55, 45 + j * 50, 55, 50, BLUE, 1))
    for i in range(1, 4):
        for j in range(3):
            X, Y = 60 + i * 55, 70 + j * 50
            o += [arrow(X, Y - 7, X + 17, Y - 7, INK, 1.2, head=5), arrow(X, Y + 7, X - 17, Y + 7, INK, 1.2, head=5)]
    for j in range(3):
        o += [arrow(280, 70 + j * 50, 312, 70 + j * 50, RED, 2.4), arrow(60, 70 + j * 50, 28, 70 + j * 50, RED, 2.4)]
    for i in range(4):
        o += [arrow(87 + i * 55, 45, 87 + i * 55, 15, RED, 2.4), arrow(87 + i * 55, 195, 87 + i * 55, 225, RED, 2.4)]
    o += [lines(340, 80, ["At an inside wall the outflow of", "one cage is the inflow of the next:", "they cancel."]), lines(340, 154, ["Only the outer skin", "(red) is left."], RED)]
    return o


@fig("em1-curl-river", 600, 230)
def _():
    o = [rect(20, 185, 380, 12, INK, 1, fill=INK, op=0.25), t(210, 212, "bank: the water is slow here")]
    for i, y in enumerate((165, 135, 105, 75, 45)):
        o.append(arrow(40, y, 90 + 62 * (i + 1), y, BLUE, 2))
    for cx, cy, w in ((190, 105, True),):
        o += [circle(cx, cy, 24, ORANGE, 2, fill="white", op=0.75)] + [line(*pol(cx, cy, 24, a), *pol(cx, cy, 24, a + 180), ORANGE, 2) for a in (20, 80, 140)]
        o += [arc(cx, cy, 33, 150, 30, RED, 2.2, end=True, size=9)]
    o += [lines(430, 62, ["Top of the wheel:", "strong push."], BLUE), lines(430, 112, ["Bottom: weak push."], BLUE), lines(430, 146, ["So the wheel spins:", "curl is not zero,", "though all lines are straight."], RED)]
    return o


@fig("em1-curl-loop", 600, 240)
def _():
    x, y, s = 90, 50, 130
    o = [arrow(x, y + s, x + s, y + s, GREEN, 2.6), arrow(x + s, y + s, x + s, y, GREEN, 2.6), arrow(x + s, y, x, y, GREEN, 2.6), arrow(x, y, x, y + s, GREEN, 2.6)]
    o += [t(x + s / 2, y + s + 18, "+Aₓ Δx", RED), t(x + s / 2, y - 16, "−(Aₓ + change over Δy) Δx", RED), t(x + s + 10, y + s / 2, "+(A_y + change over Δx) Δy", BLUE, anchor="start"), t(x - 10, y + s / 2, "−A_y Δy", BLUE, anchor="end")]
    o += [arc(x + s / 2, y + s / 2, 28, 200, 480, ORANGE, end=True), lines(400, 90, ["Go once round, anticlockwise.", "Going with the field: plus.", "Going against it: minus."]), lines(400, 160, ["What is left, for each unit", "of area, is the curl."], GREEN)]
    return o


@fig("em1-three-fields", 640, 230)
def _():
    o = []
    for a in range(0, 360, 45):
        o.append(arrow(*pol(110, 105, 16, a), *pol(110, 105, 72, a), RED, 2))
    o += [dot(110, 105, RED, 5), t(110, 200, "divergence: yes"), t(110, 219, "curl: no")]
    for r in (28, 50, 72):
        for a in (0, 90, 180, 270):
            o.append(arc(320, 105, r, a + 8, a + 82, BLUE, 2, end=True))
    o += [t(320, 200, "divergence: no"), t(320, 219, "curl: yes (inside)")]
    for i in range(5):
        o.append(arrow(460, 40 + i * 32, 600, 40 + i * 32, GREEN, 2))
    o += [t(530, 200, "divergence: no"), t(530, 219, "curl: no")]
    return o


def field_lines(q, starts, x0, y0, w, h, step=3, n=600):
    out = []
    for sx, sy in starts:
        x, y, pts = sx, sy, [(sx, sy)]
        for _i in range(n):
            ex = ey = 0
            for (cx, cy, c) in q:
                d2 = (x - cx) ** 2 + (y - cy) ** 2
                ex += c * (x - cx) / d2 ** 1.5
                ey += c * (y - cy) / d2 ** 1.5
            m = math.hypot(ex, ey)
            if m < 1e-9:
                break
            x, y = x + step * ex / m, y + step * ey / m
            if not (x0 < x < x0 + w and y0 < y < y0 + h) or any(c < 0 and math.hypot(x - cx, y - cy) < 11 for cx, cy, c in q):
                break
            pts.append((x, y))
        if len(pts) > 6:
            out.append(poly(pts, RED, 1.5))
            k = min(len(pts) // 2, 28)
            (a, b), (c, d) = pts[k - 1], pts[k]
            out.append(head(c, d, math.degrees(math.atan2(-(d - b), c - a)), RED, 9))
    return out


@fig("em1-lines", 660, 260)
def _():
    o = []
    ring = lambda cx, cy: [pol(cx, cy, 11, a + 11) for a in range(0, 360, 30)]
    o += field_lines([(100, 125, 1), (220, 125, -1)], ring(100, 125), 5, 15, 310, 215)
    o += [charge(100, 125, "+"), charge(220, 125, "-"), t(160, 246, "plus and minus: lines run across")]
    o += field_lines([(430, 125, 1), (550, 125, 1)], ring(430, 125) + [pol(550, 125, 11, a + 19) for a in range(0, 360, 30)], 335, 15, 315, 215)
    o += [charge(430, 125, "+"), charge(550, 125, "+"), dot(490, 125, GREEN, 5), t(490, 144, "E = 0", GREEN, bold=True), t(490, 246, "two plus charges: they push apart")]
    return o


@fig("em1-ring", 600, 260)
def _():
    cx, cy = 180, 205
    P = (180, 75)
    o = [ellipse(cx, cy, 110, 28, BLUE, 3), line(cx, cy, cx, 20, dash=True), dot(70, 205, RED, 6), dot(290, 205, RED, 6), line(70, 205, *P, dash=True), line(290, 205, *P, dash=True), dot(*P)]
    o += [arrow(*P, 180 + 46, 75 - 54, RED, 2.2), arrow(*P, 180 - 46, 75 - 54, RED, 2.2), arrow(*P, 180, 6, GREEN, 3), t(192, 86, "P", anchor="start"), t(60, 188, "dQ"), t(302, 188, "dQ")]
    o += [t(125, 215, "a", BLUE), line(cx, cy, 70, 205, BLUE, 1), t(170, 150, "h"), t(256, 140, "s"), arc(cx, 75, 52, -90, -50, ORANGE), t(203, 138, "α", ORANGE)]
    o += [lines(340, 60, ["Each piece: k dQ / s², slanting."], RED), lines(340, 88, ["Sideways parts cancel in pairs."]), lines(340, 116, ["Along the axis: × cos α = h / s."], GREEN), lines(340, 154, ["Same s and α for every piece,", "so just put Q for dQ."])]
    return o


@fig("em1-line-charge", 600, 270)
def _():
    x = 90
    P = (290, 170)
    o = [line(x, 15, x, 255, RED, 5), t(x - 16, 30, "ρ_L", RED), dot(*P), t(302, 184, "P", anchor="start"), line(x, 170, *P), rect(x - 5, 60, 10, 20, ORANGE, 2, fill=ORANGE, op=0.9), t(x - 22, 70, "dz", ORANGE)]
    o += [line(x, 70, *P, dash=True), both(x - 40, 70, x - 40, 170), t(x - 52, 120, "z"), t(190, 184, "r"), t(196, 108, "s"), arc(*P, 60, 180, 153, GREEN), t(218, 152, "α", GREEN, bold=True)]
    o += [arrow(*P, 350, 200, RED, 1.8), arrow(*P, 368, 170, GREEN, 3), t(360, 212, "dE", RED), t(384, 158, "dE cos α", GREEN, anchor="start")]
    o += [lines(330, 40, ["For the piece above there is one below,", "so only the part straight away stays.", "Seen from P, an endless wire", "fills the angles from −90° to +90°."])]
    return o


@fig("em1-plates", 600, 240)
def _():
    o = [line(200, 40, 200, 190, RED, 5), line(330, 40, 330, 190, BLUE, 5), t(200, 26, "+ρₛ", RED, bold=True), t(330, 26, "−ρₛ", BLUE, bold=True)]
    for y in (70, 150):
        o += [arrow(206, y, 256, y, RED, 2.2), arrow(194, y, 144, y, RED, 2.2), arrow(336, y, 386, y, RED, 2.2)]
        o += [arrow(270, y + 16, 324, y + 16, BLUE, 2.2), arrow(90, y + 16, 140, y + 16, BLUE, 2.2), arrow(440, y + 16, 390, y + 16, BLUE, 2.2)]
    o += [t(115, 214, "outside: cancel, E = 0"), t(265, 214, "add: ρₛ/ε₀", GREEN, bold=True), t(415, 214, "outside: cancel, E = 0"), t(520, 90, "red: field of the", RED, 12), t(520, 106, "plus sheet alone", RED, 12), t(520, 140, "blue: field of the", BLUE, 12), t(520, 156, "minus sheet alone", BLUE, 12)]
    return o


def blob(cx, cy, r, color=BLUE):
    return curve(lambda a: (cx + r * (1 + .13 * math.sin(3 * a) + .07 * math.cos(2 * a)) * math.cos(a) * 1.15, cy - r * (1 + .13 * math.sin(3 * a) + .07 * math.cos(2 * a)) * math.sin(a)), 0, 2 * math.pi, 90, color=color, w=2, dash="6 4")


@fig("em1-flux-bag", 600, 240)
def _():
    o = [blob(130, 115, 72), charge(125, 118, "+")] + [arrow(*pol(125, 118, 14, a), *pol(125, 118, 112, a), RED, 1.8) for a in range(10, 370, 45)]
    o += [t(130, 232, "charge inside: every line comes out once")]
    o += [blob(470, 115, 58), charge(345, 118, "+")]
    for a in (-24, -12, 0, 12, 24):
        o.append(arrow(*pol(345, 118, 14, a), *pol(345, 118, 235, a), RED, 1.8))
    o += [t(460, 232, "charge outside: in and out again, total 0")]
    return o


@fig("em1-sphere-graph", 640, 250)
def _():
    def g(x0, title, inside):
        o = [axes(x0, 200, 245, 160, "r", "E"), t(x0 + 120, 20, title, bold=True), line(x0 + 80, 60, x0 + 80, 200, dash=True), t(x0 + 80, 215, "a"), line(x0, 75, x0 + 80, 75, dash=True)]
        o += [poly([(x0, 200), (x0 + 80, 75)], RED, 2.6) if inside else poly([(x0, 200), (x0 + 80, 200), (x0 + 80, 75)], RED, 2.6)]
        o += [curve(lambda r: (x0 + r, 200 - 125 * (80 / r) ** 2), 80, 235, color=RED, w=2.6), t(x0 + 150, 108, "falls as 1/r²", anchor="start"), t(x0 + 40, 234, "inside", size=12), t(x0 + 150, 234, "outside", size=12)]
        o += [t(x0 + 44, 60, "kQ/a²", size=12)]
        return o
    return g(50, "insulating ball (charge all through)", True) + [t(112, 160, "∝ r", RED)] + g(370, "conducting ball (charge on the skin)", False) + [t(410, 186, "E = 0", RED)]


@fig("em1-hollow", 560, 250)
def _():
    cx, cy = 140, 125
    o = [circle(cx, cy, 100, INK, 2, fill=INK, op=0.13), circle(cx, cy, 58, INK, 2, fill="white", op=0.9), charge(cx, cy, "+"), circle(cx, cy, 79, GREEN, 2, dash="6 4")]
    for a in range(0, 360, 45):
        o += [t(*pol(cx, cy, 65, a), "−", BLUE, 17, bold=True), t(*pol(cx, cy, 93, a + 10), "+", RED, 15, bold=True), arrow(*pol(cx, cy, 13, a), *pol(cx, cy, 56, a), RED, 1.5, head=6), arrow(*pol(cx, cy, 101, a), *pol(cx, cy, 122, a), RED, 1.5, head=6)]
    o += [lines(290, 60, ["green: bag drawn within the metal.", "E = 0 there, so the charge in it is 0:"], GREEN), lines(290, 104, ["+q in the hollow and −q on the inner wall."], BLUE), lines(290, 140, ["The shell was neutral,", "so +q is left on the outer wall."], RED)]
    return o


@fig("em1-hill", 600, 240)
def _():
    o = [axes(40, 200, 400, 170, "distance", "V")]
    f = lambda u: (240 + u, 200 - min(150, 3000 / max(abs(u), 1)))
    o += [curve(f, -180, -20, color=RED, w=2.6), curve(f, 20, 180, color=RED, w=2.6), line(220, 50, 260, 50, RED, 2.6), charge(240, 212, "+"), dot(300, 142, BLUE, 7), arrow(308, 148, 340, 164, BLUE, 2)]
    o += [t(330, 112, "a positive charge", BLUE, anchor="start"), t(330, 130, "rolls downhill", BLUE, anchor="start"), t(110, 90, "steep = strong field"), arrow(150, 100, 212, 120, w=1.2), t(410, 162, "flat = weak field", size=12)]
    return o


@fig("em1-ev-ball", 560, 300)
def _():
    o = []
    for y0, lab in ((140, "E"), (280, "V")):
        o += [axes(50, y0, 260, 105, "r", lab), line(130, y0 - 95, 130, y0, dash=True), t(130, y0 + 13, "a", size=12)]
    o += [poly([(50, 140), (130, 140), (130, 55)], RED, 2.6), curve(lambda r: (50 + r, 140 - 85 * (80 / r) ** 2), 80, 245, color=RED, w=2.6), t(90, 126, "0", RED)]
    o += [line(50, 195, 130, 195, BLUE, 2.6), curve(lambda r: (50 + r, 280 - 85 * 80 / r), 80, 245, color=BLUE, w=2.6), t(90, 183, "kQ/a", BLUE)]
    o += [t(215, 95, "kQ/r²", RED), t(225, 226, "kQ/r", BLUE), lines(345, 80, ["Metal ball: no field inside,", "so no work to go further in."]), lines(345, 200, ["The potential stays at its", "highest value. It is NOT zero."], BLUE)]
    return o


@fig("em1-zero-circle", 520, 260)
def _():
    X = lambda x: 190 + 26 * x
    Y = lambda y: 125 - 26 * y
    o = [arrow(20, 125, 490, 125, w=1.2), arrow(190, 245, 190, 10, w=1.2), circle(X(-2), Y(0), 104, GREEN, 2.6)]
    P = (X(-2 + 4 * math.cos(1.1)), Y(4 * math.sin(1.1)))
    o += [line(X(0), Y(0), *P, RED, 1.6, dash=True), line(X(6), Y(0), *P, BLUE, 1.6, dash=True), dot(*P), t(X(-.6), Y(1.9), "r₁", RED), t(X(3.7), Y(2.1), "2r₁", BLUE), t(X(0) + 16, Y(-.75), "q"), t(X(6), Y(-1), "−2q"), t(X(-2), Y(-.7), "centre (−2, 0)", size=12), dot(X(-2), Y(0), GREEN)]
    o += [t(400, 40, "V = 0 all along the green circle", GREEN), t(X(2) + 8, Y(-.6), "2", size=12), t(X(-6) - 10, Y(-.6), "−6", size=12), charge(X(0), Y(0), "+"), charge(X(6), Y(0), "-", r=13)]
    return o


@fig("em1-map", 620, 200)
def _():
    o = [box(20, 75, 130, 50, ["charge", "ρ"], ORANGE), box(245, 75, 130, 50, ["field", "E"], RED), box(470, 75, 130, 50, ["potential", "V"], BLUE)]
    o += [arrow(152, 88, 243, 88), arrow(243, 112, 152, 112), arrow(377, 88, 468, 88), arrow(468, 112, 377, 112)]
    o += [t(197, 70, "Coulomb, Gauss", size=12), t(197, 130, "ρ = ε ∇·E", size=12), t(422, 70, "V = −∫E·dl", size=12), t(422, 130, "E = −∇V", size=12)]
    o += [curve(lambda u: (85 + 450 * u, 127 + 160 * u * (1 - u)), 0, 1, color=GREEN), head(535, 127, 20, GREEN), t(310, 188, "straight to V: add up kQ/r, plain numbers", GREEN, 12)]
    return o


@fig("em1-gauss", 680, 275)
def _():
    o = []
    cx, cy = 110, 130
    o += [circle(cx, cy, 60, BLUE, 1.8, "6 4"), ellipse(cx, cy, 60, 16, INK, 1.2, True), dot(cx, cy, RED, 5)]
    o += [arrow(*pol(cx, cy, 14, a), *pol(cx, cy, 82, a), RED, 1.4, head=6) for a in range(0, 360, 45)]
    o += [t(cx, 24, "point charge: sphere", BLUE), t(cx, 232, "E = Q / (4πε₀r²)")]
    cx = 330
    o += [ellipse(cx, 70, 40, 12, BLUE, 1.8, "6 4"), ellipse(cx, 190, 40, 12, BLUE, 1.8, "6 4"), line(cx - 40, 70, cx - 40, 190, BLUE, 1.8, "6 4"), line(cx + 40, 70, cx + 40, 190, BLUE, 1.8, "6 4"), line(cx, 45, cx, 215, RED, 3)]
    for y in (95, 130, 165):
        o += [arrow(cx + 4, y, cx + 70, y, RED, 1.4, head=6), arrow(cx - 4, y, cx - 70, y, RED, 1.4, head=6)]
    o += [t(cx, 24, "line charge: can (cylinder)", BLUE), t(cx, 232, "E = ρ_L / (2πε₀r)")]
    o += [poly([(500, 80), (560, 60), (560, 190), (500, 210)], RED, fill=RED, op=0.15, close=True), rect(505, 118, 50, 30, BLUE, 1.8, "5 3", rx=4)]
    for y in (100, 135, 170):
        o += [arrow(565, y, 620, y, RED, 1.4, head=6), arrow(495, y, 440, y, RED, 1.4, head=6)]
    o += [t(540, 24, "sheet: small pill-box", BLUE), t(540, 232, "E = ρₛ / (2ε₀), at any distance")]
    o += [t(330, 262, "Choose a closed surface (dashed) on which E is the same; then E × area = charge inside / ε₀", size=12)]
    return o


@fig("em1-equip", 640, 300)
def _():
    cx, cy = 170, 150
    o = [circle(cx, cy, r, BLUE, 1.4, True) for r in (40, 70, 100)] + [charge(cx, cy, "+", r=8)]
    o += [arrow(*pol(cx, cy, 12, a), *pol(cx, cy, 125, a), RED, 1.3, head=6) for a in range(0, 360, 30)]
    o += [t(cx + 112, cy - 26, "V₃", BLUE, 12), t(cx + 81, cy - 20, "V₂", BLUE, 12), t(cx + 50, cy - 12, "V₁", BLUE, 12)]
    o += [lines(330, 80, ["red: field lines (direction of E)"], RED), lines(330, 104, ["blue dashed: equipotential surfaces"], BLUE), lines(330, 140, ["they always cross at right angles", "moving along an equipotential takes no work", "E = −∇V: E points towards falling V"], gap=24)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
