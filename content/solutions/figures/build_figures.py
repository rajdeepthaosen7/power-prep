"""New figures of the full solutions (the other sol-*.svg files are copies of lesson figures).

Run: python3 content/solutions/figures/build_figures.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from figkit import *  # noqa: E402,F403
from figkit import BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL  # noqa: E402

pi = math.pi
write = writer(HERE)


def fig(name, w, h, *parts):
    flat = []
    for p in parts:
        flat += p if isinstance(p, list) else [p]
    write("sol-" + name, svg(w, h, *flat))


def T(x, y, s, c=CC, size=13, a="middle", w=None, i=False):
    return ctext(x, y, s, c, size, a, i, w)


def tick(x, y, s, below=True, c=CC):
    return cline(x, y - 3, x, y + 3, c, 1.2) + T(x, y + (15 if below else -13), s, c, 12)


def hatch(pts, c, op=0.16):
    return polygon(pts, "none", c, op, 0)


def cross(x, y, c=RED, r=6):
    return cline(x - r, y - r, x + r, y + r, c, 2.4) + cline(x - r, y + r, x + r, y - r, c, 2.4)


def arc(cx, cy, r, a0, a1, c=CC, width=1.6):
    """Angles in degrees, anticlockwise positive (y up)."""
    p = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / 40)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * k / 40))) for k in range(41)]
    return poly(p, c, width)


def pol(cx, cy, r, deg):
    return cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))


# ---------------- circuits ----------------
x, y = 90, 165
v, i = pol(x, y, 150, 60), pol(x, y, 150, 30)
fig("forest-2025-13", 400, 215, cline(x - 20, y, x + 250, y, GRAY, 1.2, "4 3"), T(x + 255, y + 16, "0° (cosine reference)", GRAY, 12, "end"),
    vec(x, y, *v, BLUE, 2.6), T(v[0] + 8, v[1] - 6, "V at 60°", BLUE, 14, "start", "bold"),
    vec(x, y, *i, RED, 2.6), T(i[0] + 8, i[1] - 2, "I at 30°", RED, 14, "start", "bold"),
    arc(x, y, 62, 30, 60, PURPLE, 2), T(*pol(x, y, 88, 45), "30°", PURPLE, 14, w="bold"),
    T(200, 203, "only the gap of 30° matters for the power", CC, 13))

x, y = 60, 45
i = pol(x, y, 150, -45)
fig("gate-2011-15", 400, 195, vec(x, y, x + 230, y, BLUE, 2.6), T(x + 238, y, "V = 100 at 0°", BLUE, 14, "start", "bold"),
    vec(x, y, *i, RED, 2.6), T(i[0] + 8, i[1] + 4, "I = 10 at −45°", RED, 14, "start", "bold"),
    arc(x, y, 58, -45, 0, PURPLE, 2), T(*pol(x, y, 82, -22), "45° lag", PURPLE, 13, "start"),
    T(200, 182, "the current is behind the voltage: R and L", CC, 13))

x, y = 70, 105
z = (x + 200, y + 56)
fig("gate-2008-2", 420, 210, vec(x - 20, y, x + 290, y, CC, 1.4, head=7), T(x + 295, y, "R", CC, 14, "start", i=True),
    vec(x, y + 95, x, y - 90, CC, 1.4, head=7), T(x + 10, y - 86, "jX", CC, 14, "start", i=True),
    T(x + 110, y - 55, "above: inductive (+j)", ORANGE, 13), T(x + 85, y + 82, "below: capacitive (−j)", TEAL, 13),
    vec(x, y, *z, BLUE, 2.6), cline(z[0], y, z[0], z[1], TEAL, 1.6, "4 3"), T(z[0] + 8, y + 28, "0.667", TEAL, 13, "start"),
    T(x + 110, y - 13, "2.38", RED, 13), T(z[0] + 8, z[1] + 10, "Z = 2.38 − j0.667", BLUE, 13, "start", "bold"))

x, y = 40, 215
P, Q = 266, 200
fig("gate2006-q34", 460, 262, polygon([(x, y), (x + P, y), (x + P, y - Q)], CC, BLUE, 0.10, 1.2),
    cline(x, y, x + P, y, GREEN, 3), T(x + P / 2, y + 17, "P = 16.63 kW", GREEN, 13, w="bold"),
    cline(x, y, x + P, y - Q, BLUE, 2.4), T(x + P / 2 - 24, y - Q / 2 - 16, "S = 20.78 kVA", BLUE, 13, "end", "bold"),
    vec(x + P, y, x + P, y - Q, RED, 2.6), T(x + P - 8, y - 70, "Q = 12.47", RED, 13, "end", "bold"),
    vec(x + P + 22, y - Q, x + P + 22, y, TEAL, 2.6), T(x + P + 32, y - Q / 2 - 8, "capacitor", TEAL, 13, "start", "bold"),
    T(x + P + 32, y - Q / 2 + 9, "gives 12.47", TEAL, 13, "start", "bold"),
    arc(x, y, 46, 0, 36.9, PURPLE), T(x + 58, y - 16, "φ", PURPLE, 14), T(230, 252, "Q and the capacitor cancel. The supply sends only P.", CC, 13))

X, Y, ax = axes(60, 30, 300, 130, 0, 5, 0, 1.15, "t", "i")
fig("gate-2015-s2-28", 420, 225, ax, cline(X(0), Y(1), X(5), Y(1), GRAY, 1.2, "4 3"), T(X(0) - 6, Y(1), "V/R", CC, 13, "end"),
    poly(curve(lambda t: 1 - math.exp(-t), 0, 5, X, Y), BLUE, 2.6),
    cline(X(0), Y(0), X(1.1), Y(1.1), RED, 2, "6 4"), T(X(1.12), Y(1.12), "slope V/L at the start", RED, 13, "start"),
    cline(X(1.4), Y(1 - math.exp(-2) - 0.6 * math.exp(-2)), X(2.7), Y(1 - math.exp(-2) + 0.7 * math.exp(-2)), GREEN, 2.4),
    T(X(1.7), Y(0.62), "smaller slope", GREEN, 13, "start"), cline(X(3.6), Y(1 - math.exp(-4.2)), X(4.8), Y(1 - math.exp(-4.2)), PURPLE, 2.6),
    T(X(3.7), Y(0.82), "almost flat", PURPLE, 13, "start"), T(210, 213, "the slope keeps falling, so d²i/dt² is negative", CC, 13))


# ---------------- signals ----------------
def samples(ox, title, color, shift, f):
    X, Y, ax = axes(ox, 50, 185, 80, 0, 4.4, 0, 1.15, "t", "")
    out = ax + [T(ox + 92, 20, title, color, 13, w="bold")]
    out.append(poly(curve(f, 0, 4.2, X, Y), GRAY, 1.3, "4 3"))
    for k in range(5):
        t = k + shift
        if t > 4.2:
            continue
        hgt = f(t)
        if hgt > 0.03:
            out.append(vec(X(t), Y(0), X(t), Y(hgt), color, 2.4))
        out.append(T(X(t), Y(0) + 14, ["0", "T", "2T", "3T", "4T"][k] if shift == 0 else ["½T", "1½T", "2½T", "3½T"][k], color, 11))
    return out


g = lambda t: max(0.0, 0.25 + 0.7 * math.sin(0.8 * t))
fig("apdcl-2023-57", 460, 190, samples(20, "old output, moved by T/2", BLUE, 0.5, lambda t: g(t - 0.5)),
    samples(250, "output when the input is moved", RED, 0, lambda t: g(t - 0.5) if t >= 0.5 else 0),
    T(230, 178, "blue at ½T, 1½T ... but red at T, 2T ... : not the same", CC, 13))


def stemf(X, y0, f, h, c, lab, dash=False):
    return [cline(X(f), y0, X(f), y0 - h, c, 3.2, "5 4" if dash else None), dot(X(f), y0 - h, 4.5, c), T(X(f), y0 - h - 14, lab, c, 13, w="bold")]


Xf = lambda f: 40 + f * 0.5
fig("aegcl-2023-6", 420, 235,
    T(210, 14, "the two sines before multiplying", GRAY, 13), cline(30, 90, 385, 90, CC, 1.2), T(392, 90, "Hz", CC, 12, "start"),
    stemf(Xf, 90, 250, 42, GRAY, "250", True), stemf(Xf, 90, 350, 42, GRAY, "350", True),
    T(210, 122, "after multiplying", BLUE, 13, w="bold"), cline(30, 205, 385, 205, CC, 1.2), T(392, 205, "Hz", CC, 12, "start"),
    stemf(Xf, 205, 100, 48, GREEN, "100"), stemf(Xf, 205, 600, 48, RED, "600"),
    T(Xf(100), 222, "350 − 250", GREEN, 12), T(Xf(600) - 10, 222, "350 + 250, the highest", RED, 12))

X, Y, ax = axes(40, 35, 330, 110, -4, 4, 0, 1.15, "x (any value, + or −)", "")
fig("gate-2006-25", 430, 200, ax, hatch([(X(-4), Y(0)), (X(-4), Y(1)), (X(4), Y(1)), (X(4), Y(0))], GREEN, 0.12),
    cline(X(-4), Y(1), X(4), Y(1), RED, 1.5, "5 4"), T(X(4), Y(1) - 12, "never above 1", RED, 13, "end"),
    poly(curve(lambda t: math.exp(-abs(t)), -4, 4, X, Y), BLUE, 2.8), T(X(0.9), Y(0.55), "y = e^(−|x|)", BLUE, 14, "start", "bold"),
    T(X(-4) + 4, Y(0) + 14, "never below 0", RED, 13, "start"))

X, Y, ax = axes(50, 30, 280, 110, 0, 4.3, 0, 2.3, "", "i (A)")
blk = []
for k in (0, 2):
    blk += [hatch([(X(k), Y(0)), (X(k), Y(2)), (X(k + 1), Y(2)), (X(k + 1), Y(0))], BLUE, 0.18)]
fig("apgcl-2023-6", 430, 185, ax, blk, poly([(X(a), Y(b)) for a, b in [(0, 2), (1, 2), (1, 0), (2, 0), (2, 2), (3, 2), (3, 0), (4.2, 0)]], BLUE, 2.4),
    T(X(0) - 8, Y(2), "2", CC, 13, "end"), cline(X(0), Y(1.414), X(4.2), Y(1.414), GREEN, 1.8, "6 4"), T(X(4.25), Y(1.414), "r.m.s. 1.414", GREEN, 13, "start"),
    cline(X(0), Y(1), X(4.2), Y(1), RED, 1.8, "3 3"), T(X(4.25), Y(1), "average 1", RED, 13, "start"),
    tick(X(1), Y(0), "T/2"), tick(X(2), Y(0), "T"), tick(X(3), Y(0), "3T/2"), tick(X(4), Y(0), "2T"),
    T(200, 176, "on for half the time at 2 A, then zero", CC, 13))

X1, Y1, a1 = axes(30, 40, 110, 85, -0.6, 3, 0, 3, "t", "")
X2, Y2, a2 = axes(290, 40, 110, 85, -0.6, 3, 0, 3, "t", "")
fig("gate2006-q26", 440, 185, a1, poly([(X1(-0.6), Y1(0)), (X1(0), Y1(0)), (X1(0), Y1(1)), (X1(3), Y1(1))], BLUE, 2.6),
    T(90, 18, "in: a step, never above 1", BLUE, 13), vec(158, 85, 178, 85, CC), tbox(180, 62, 246, 108, ["1/s"], PURPLE, PURPLE, 16, "bold"), vec(248, 85, 268, 85, CC),
    a2, poly([(X2(-0.6), Y2(0)), (X2(0), Y2(0)), (X2(3), Y2(3))], RED, 2.6), T(350, 18, "out: grows for ever", RED, 13), T(X1(0) - 7, Y1(1), "1", CC, 12, "end"),
    T(220, 175, "bounded in, unbounded out: not BIBO stable", CC, 13))

X, Y, ax = axes(50, 25, 290, 130, 0, 4.4 * pi, 0, 11, "", "i (A)")
s = curve(lambda t: 5 + 5 * math.sin(t), 0, 4 * pi, X, Y)
fig("aephe-2024-5", 420, 195, ax, hatch([(X(0), Y(5))] + curve(lambda t: 5 + 5 * math.sin(t), 0, pi, X, Y) + [(X(pi), Y(5))], GREEN, 0.25),
    hatch([(X(pi), Y(5))] + curve(lambda t: 5 + 5 * math.sin(t), pi, 2 * pi, X, Y) + [(X(2 * pi), Y(5))], ORANGE, 0.25),
    poly(s, BLUE, 2.6), cline(X(0), Y(5), X(4 * pi), Y(5), RED, 2, "6 4"), T(X(4 * pi) + 6, Y(5), "average 5", RED, 13, "start", "bold"),
    T(X(0) - 8, Y(10), "10", CC, 12, "end"), T(X(0) - 8, Y(5), "5", CC, 12, "end"), T(X(0) - 8, Y(0), "0", CC, 12, "end"),
    T(210, 182, "the green part above 5 fills the orange part below 5", CC, 13))


# ---------------- machines ----------------
def grid_arrows(ox, title, sub, angs, c, sub_c):
    out = [rbox(ox, 48, ox + 120, 168, CC, None, r=4, width=1.2), T(ox + 60, 34, title, CC, 13, w="bold")]
    k = 0
    for r in range(4):
        for q in range(4):
            a = angs[k % len(angs)]
            k += 1
            if a is None:
                continue
            cx, cy = ox + 18 + q * 28, 66 + r * 28
            dx, dy = 10 * math.cos(math.radians(a)), -10 * math.sin(math.radians(a))
            out.append(vec(cx - dx, cy - dy, cx + dx, cy + dy, c, 1.7, head=6))
    out += [T(ox + 60, 184, sub[0], sub_c, 13, w="bold"), T(ox + 60, 200, sub[1], CC, 12)]
    return out


fig("jmaegcl-2023-21", 460, 212, vec(150, 12, 310, 12, BLUE, 2.4), T(318, 12, "outside field", BLUE, 13, "start"),
    grid_arrows(15, "Paramagnetic", ("μr just above 1", "helps a little"), [0, 70, 200, 10, 130, 0, 300, 350, 20, 250, 0, 160, 0, 90, 330, 220], RED, GREEN),
    grid_arrows(170, "Diamagnetic", ("μr just below 1", "opposes a little"), [180, None, 180, None, None, 180, None, 180, 180, None, 180, None, None, 180, None, 180], ORANGE, RED),
    grid_arrows(325, "Ferromagnetic", ("μr in thousands", "helps a lot"), [0], RED, GREEN))


def ring3(ox, order, c, title, cw):
    cx, cy, r = ox, 95, 48
    out = [T(cx, 18, title, c, 13, w="bold")]
    pts = [pol(cx, cy, r, 90 - 120 * k) for k in range(3)]
    for k in range(3):
        a0 = 90 - 120 * k - 24
        a1 = 90 - 120 * (k + 1) + 24
        p = [pol(cx, cy, r, a0 + (a1 - a0) * j / 20) for j in range(21)]
        if not cw:
            p = p[::-1]
        out += [poly(p[:-1], c, 2), vec(*p[-2], *p[-1], c, 2, head=9)]
    for (px, py), l in zip(pts, "ABC"):
        out += [circle(px, py, 15, CC), T(px, py, l, CC, 15, w="bold")]
    return out + [T(cx, 172, order, CC, 13)]


fig("uto-2025-27", 430, 185, ring3(110, "ABC = BCA = CAB", BLUE, "clockwise", True), ring3(320, "ACB = CBA = BAC", RED, "counterclockwise", False))

X, Y, ax = axes(50, 30, 300, 145, 0, 1.25, 0, 900, "", "loss (W)")
fig("forest-2025-28", 430, 220, ax, poly(curve(lambda t: 600 * t * t, 0, 1.2, X, Y), RED, 2.4), T(X(1.2) + 4, Y(860), "copper 600x²", RED, 13, "start"),
    cline(X(0), Y(300), X(1.2), Y(300), BLUE, 2.4), T(X(1.2) + 4, Y(300), "iron 300", BLUE, 13, "start"),
    cline(X(0.7071), Y(300), X(0.7071), Y(0), GREEN, 1.8, "4 3"), dot(X(0.7071), Y(300), 5, GREEN), T(X(0.68), Y(430), "equal: best efficiency", GREEN, 13, "end", "bold"),
    tick(X(0.7071), Y(0), "0.707", c=GREEN), tick(X(1), Y(0), "1.0"), T(X(0) - 6, Y(300), "300", CC, 12, "end"), T(X(0) - 6, Y(600), "600", CC, 12, "end"),
    T(200, 210, "x = load as a fraction of full load", CC, 13))

# ---------------- power systems ----------------
r = 42
c = [(75, 65), (75 + 2 * r, 65), (75, 65 + 2 * r), (75 + 2 * r, 65 + 2 * r)]
fig("gate-2022-14", 420, 220, [circle(a, b, r, ORANGE, ORANGE, 0.2) for a, b in c], [dot(a, b, 3.5) for a, b in c],
    cline(*c[0], *c[1], GREEN, 2.4), cline(*c[0], *c[2], GREEN, 2.4), cline(*c[0], *c[3], RED, 2.4),
    T(c[0][0] + 42, 50, "2r", GREEN, 14, w="bold"), T(c[0][0] - 20, 108, "2r", GREEN, 14, w="bold"), T(152, 98, "2.83r", RED, 14, w="bold"),
    T(225, 60, "from the top left strand:", CC, 13, "start"), T(225, 84, "itself: 0.7788r", PURPLE, 13, "start"), T(225, 104, "two neighbours: 2r, 2r", GREEN, 13, "start"),
    T(225, 124, "across: √2 × 2r = 2.83r", RED, 13, "start"), T(225, 154, "GMR = 1.723r", BLUE, 15, "start", "bold"))

X, Y, ax = axes(55, 25, 300, 150, 0, 230, 20, 100, "", "cost of next MW")
yb = Y(20)
fig("gate-2021-10", 430, 220, ax, poly([(X(0), Y(40)), (X(230), Y(86))], BLUE, 2.4), T(X(205), Y(92), "unit 1: 40 + 0.2P", BLUE, 13),
    poly([(X(0), Y(32)), (X(170), Y(100))], RED, 2.4), T(X(112), Y(96), "unit 2: 32 + 0.4P", RED, 13, "end"),
    cline(X(0), Y(72), X(225), Y(72), GREEN, 2, "6 4"), T(X(0) - 6, Y(72), "72", GREEN, 13, "end", "bold"), T(X(228), Y(72), "λ = 72", GREEN, 13, "start", "bold"),
    cline(X(100), Y(72), X(100), yb, RED, 1.4, "4 3"), cline(X(160), Y(72), X(160), yb, BLUE, 1.4, "4 3"), dot(X(100), Y(72), 4, RED), dot(X(160), Y(72), 4, BLUE),
    T(X(100), yb + 15, "P₂ = 100", RED, 13, w="bold"), T(X(160), yb + 15, "P₁ = 160", BLUE, 13, w="bold"), T(X(0) - 6, Y(40), "40", CC, 12, "end"), T(X(0) - 6, Y(30), "32", CC, 12, "end"),
    T(X(230), yb + 15, "MW", CC, 12, "start"))

L0, LL = 30, 120
bus = [L0, L0 + LL, L0 + 2 * LL, L0 + 3 * LL]


def zone(y, x2, c, t1, t2):
    return [vec(L0, y, x2, y, c, 3), T(x2 + 8, y, t1, c, 13, "start", "bold"), T(L0 + 4, y - 11, t2, c, 12, "start")]


fig("uto-2025-35", 440, 205, cline(L0, 40, bus[3], 40, CC, 2.4), [cline(b, 26, b, 54, CC, 4) for b in bus], rbox(L0 + 6, 32, L0 + 22, 48, PURPLE, PURPLE, 0.6),
    T(L0 + 14, 14, "relay", PURPLE, 12), [T(bus[k] + 66, 28, f"line {k + 1}", CC, 13) for k in range(3)],
    [cline(b, 58, b, 190, GRAY, 1, "3 4") for b in bus[1:]],
    zone(88, L0 + 0.8 * LL, RED, "80% of line 1", "zone 1, at once"), zone(130, L0 + 1.5 * LL, ORANGE, "50% of line 2", "zone 2, after 0.3 to 0.5 s"),
    zone(172, L0 + 2.2 * LL, BLUE, "20% of line 3", "zone 3, after about 1 s"))

x, y, k = 45, 150, 250
fig("gate2014-s1-q41", 430, 200, vec(x, y, x + k, y, BLUE, 2.6), T(x + k / 2, y + 17, "V₂ = 1", BLUE, 14, w="bold"),
    vec(x + k, y, x + k + 40, y, ORANGE, 2.6), T(x + k + 24, y + 17, "0.05", ORANGE, 13), vec(x + k + 40, y, x + k + 40, y - 80, RED, 2.6), T(x + k + 48, y - 40, "0.1", RED, 13, "start"),
    vec(x, y, x + k + 40, y - 80, GREEN, 2.6), T(x + 130, y - 58, "V₁ = 1.055", GREEN, 14, w="bold"), arc(x, y, 110, 0, 15.4, PURPLE, 2), T(x + 118, y - 14, "5.44°", PURPLE, 13, "start"),
    T(215, 190, "(the line drop is drawn larger than it is)", GRAY, 12))


# ---------------- control ----------------
def splane(ox, oy, w, h, x0, x1, y0, y1):
    X = lambda a: ox + (a - x0) / (x1 - x0) * w
    Y = lambda b: oy + (y1 - b) / (y1 - y0) * h
    return X, Y, [vec(X(x0), Y(0), X(x1) + 12, Y(0), CC, 1.2, head=7), vec(X(0), Y(y0), X(0), Y(y1) - 10, CC, 1.2, head=7),
                  T(X(x1) + 16, Y(0), "σ", CC, 14, "start", i=True), T(X(0) + 8, Y(y1) - 8, "jω", CC, 14, "start", i=True)]


X, Y, ax = splane(40, 25, 330, 180, -3, 4, -2.6, 2.6)
fig("gate2006-q51", 430, 225, hatch([(X(0), Y(-2.6)), (X(0), Y(2.6)), (X(4), Y(2.6)), (X(4), Y(-2.6))], RED, 0.09), ax,
    cross(X(-1), Y(0), GREEN), T(X(-1), Y(0) + 18, "−1", GREEN, 13, w="bold"), cross(X(0), Y(2), ORANGE), cross(X(0), Y(-2), ORANGE),
    T(X(0) - 12, Y(2), "+j2", ORANGE, 13, "end", "bold"), T(X(0) - 12, Y(-2), "−j2", ORANGE, 13, "end", "bold"),
    cross(X(2), Y(1), RED), cross(X(2), Y(-1), RED), T(X(2) + 12, Y(1), "2 + j1", RED, 13, "start", "bold"), T(X(2) + 12, Y(-1), "2 − j1", RED, 13, "start", "bold"),
    T(X(3), Y(-2.3), "right half", RED, 12), T(X(-2), Y(-2.3), "left half", CC, 12))

X, Y, ax = splane(35, 25, 330, 200, -3.6, 5.2, -2.6, 2.6)
fig("gate2016-s2-q52", 430, 245, ax, poly([(X(1), Y(0)), (X(4), Y(0))], BLUE, 3.2), poly([(X(-3.6), Y(0)), (X(0), Y(0))], BLUE, 3.2),
    poly([(X(2 * math.cos(t * pi / 40)), Y(2 * math.sin(t * pi / 40))) for t in range(81)], BLUE, 2.6),
    cross(X(1), Y(0), RED), cross(X(4), Y(0), RED), circle(X(0), Y(0), 6, GREEN, width=2.4), T(X(1), Y(0) + 18, "1", RED, 13, w="bold"), T(X(4), Y(0) + 18, "4", RED, 13, w="bold"),
    dot(X(2), Y(0), 5.5, PURPLE), T(X(2) + 8, Y(0) - 20, "breakaway s = 2", PURPLE, 13, "start", "bold"), T(X(2) + 8, Y(0) + 38, "K = 1", PURPLE, 13, "start", "bold"),
    dot(X(-2), Y(0), 5.5, ORANGE), T(X(-2) - 6, Y(0) - 20, "break-in", ORANGE, 13, "end", "bold"), T(X(-2) - 6, Y(0) + 20, "K = 9", ORANGE, 13, "end", "bold"),
    T(X(0) + 10, Y(2) - 10, "K = 5 here", GRAY, 12, "start"), T(X(0) - 10, Y(0) + 18, "zero", GREEN, 12, "end"))

fig("gate2010-q37", 440, 165, T(28, 75, "u", CC, 17, i=True, w="bold"), vec(42, 75, 89, 75, GREEN, 2.6), tbox(92, 48, 200, 102, ["x₂", "grows as e^(2t)"], RED, RED, 13, "bold"),
    vec(202, 75, 280, 75, GREEN, 2.6), T(241, 60, "× 2", GREEN, 14, w="bold"), tbox(283, 48, 391, 102, ["x₁", "dies as e^(−t)"], BLUE, BLUE, 13, "bold"),
    T(220, 128, "the input has a road to both states: controllable", GREEN, 13), T(220, 148, "one state grows by itself: unstable", RED, 13))

X = lambda d: 60 + d * 88
Y = lambda m: 40 + (60 - m) * 1.55
fig("gate2008-q66", 440, 245, cline(X(0), 20, X(0), 210, CC, 1.2), cline(X(0), Y(0), X(3.9), Y(0), GRAY, 1, "3 4"), T(X(0) - 6, Y(0), "0", CC, 12, "end"),
    T(X(0) - 6, Y(20), "20", CC, 12, "end"), T(X(0) - 6, Y(-20), "−20", CC, 12, "end"), T(X(0) + 6, 16, "dB", CC, 12, "start"),
    poly([(X(0.1), Y(60)), (X(1.1), Y(20)), (X(3.1), Y(-20)), (X(3.9), Y(-20))], BLUE, 2.8), dot(X(1.1), Y(20), 5, GREEN), dot(X(3.1), Y(-20), 5, GREEN),
    T(X(0.62) + 10, Y(44), "−40: two poles at the origin", RED, 13, "start", "bold"), T(X(1.1) + 10, Y(20) - 8, "+20: first zero (ω = 0.1)", GREEN, 13, "start", "bold"),
    T(X(2.25) - 12, Y(-11), "slope −20", CC, 13, "end"), T(X(3.1) - 6, Y(-20) + 20, "+20: second zero", GREEN, 13, w="bold"), T(X(3.55), Y(-20) - 14, "flat", CC, 13),
    T(X(3.6), Y(0) - 10, "ω (log)", CC, 12))


def cubic_pair(K):
    """complex (or right-most real) pair of s^3 + 6 s^2 + 8 s + K"""
    f = lambda s: s ** 3 + 6 * s * s + 8 * s + K
    a, b = -14.0, -4.0
    for _ in range(80):
        m = (a + b) / 2
        if f(m) < 0:
            a = m
        else:
            b = m
    p = -(6 + a)
    q = -K / a
    return a, p / 2, p * p / 4 - q


X, Y, ax = splane(35, 25, 330, 200, -6.6, 2, -4, 4)
up = [(-0.8453, 0.0)]
for n in range(1, 60):
    K = 3.08 + n * 1.45
    a_, re_, d_ = cubic_pair(K)
    if d_ < 0 and math.sqrt(-d_) < 3.7:
        up.append((re_, math.sqrt(-d_)))
st = [p for p in up if p[0] <= 0]
un = [p for p in up if p[0] > -0.03]
fig("apgcl-2023-53", 430, 245, ax, poly([(X(-6.6), Y(0)), (X(-4), Y(0))], BLUE, 3), poly([(X(-2), Y(0)), (X(0), Y(0))], BLUE, 3),
    [poly([(X(a), Y(sg * b)) for a, b in st], BLUE, 2.6) for sg in (1, -1)], [poly([(X(a), Y(sg * b)) for a, b in un], RED, 2.6) for sg in (1, -1)],
    [cross(X(-p), Y(0), CC) for p in (0, 2, 4)], T(X(-2), Y(0) + 18, "−2", CC, 13), T(X(-4), Y(0) + 18, "−4", CC, 13), T(X(0) + 12, Y(0) + 16, "0", CC, 13),
    [dot(X(0), Y(sg * 2.828), 5.5, ORANGE) for sg in (1, -1)], T(X(0) - 12, Y(2.828), "K = 48, +j2.83", ORANGE, 13, "end", "bold"), T(X(0) - 12, Y(-2.828), "−j2.83", ORANGE, 13, "end", "bold"),
    T(X(0.6), Y(3.75), "unstable", RED, 13, "start"), T(X(-3.4), Y(1.2), "stable for K below 48", BLUE, 13))

x, y = 45, 120
fig("gate2005-q40", 420, 165, vec(x, y, x + 280, y, BLUE, 2.6), T(x + 140, y + 17, "K = 1.366", BLUE, 14, w="bold"), vec(x + 280, y, x + 280, y - 75, RED, 2.6),
    T(x + 290, y - 38, "0.366", RED, 14, "start", "bold"), cline(x, y, x + 280, y - 75, GREEN, 2.4), arc(x, y, 92, 0, 15, PURPLE, 2), T(x + 102, y - 13, "15°", PURPLE, 14, "start", "bold"),
    T(x + 120, y - 58, "size √2", GREEN, 13), T(210, 158, "K + j0.366 at ω = 1 rad/s", CC, 13))

# ---------------- measurements ----------------
X, Y, ax = axes(55, 25, 290, 130, 0, 4.4 * pi, -1.6, 5.6, "", "v (volt)")
f2 = lambda t: 2 + 3 * math.sin(t)
fig("gate2005-q22", 430, 190, ax, poly(curve(f2, 0, 4 * pi, X, Y), BLUE, 2.6), cline(X(0), Y(2), X(4 * pi), Y(2), RED, 2.2, "6 4"),
    T(X(4 * pi) + 6, Y(2), "PMMC: 2 V", RED, 13, "start", "bold"), T(X(0) - 7, Y(5), "5", CC, 12, "end"), T(X(0) - 7, Y(2), "2", CC, 12, "end"), T(X(0) - 7, Y(-1), "−1", CC, 12, "end"),
    T(215, 180, "the part above 2 V equals the part below it", CC, 13))

X, Y, ax = axes(40, 25, 340, 130, 0, 2.05 * pi, -1.3, 1.3, "", "")
h3 = lambda t: math.sin(t) + 0.3 * math.sin(3 * t)
fig("gate2000-q2-22", 430, 200, ax, poly(curve(math.sin, 0, 2 * pi, X, Y), GRAY, 2, "6 4"), poly(curve(lambda t: 0.3 * math.sin(3 * t), 0, 2 * pi, X, Y), ORANGE, 1.6),
    poly(curve(h3, 0, 2 * pi, X, Y), BLUE, 2.8), T(X(3.5), Y(1.05), "blue: with harmonic (flat top)", BLUE, 13, "start"), T(X(3.5), Y(0.75), "grey: pure sine", GRAY, 13, "start"),
    T(X(3.5), Y(0.45), "orange: 3rd harmonic alone", ORANGE, 13, "start"), T(215, 188, "different peak, different r.m.s., different area", CC, 13))

# ---------------- analog, digital, 8085 ----------------
X = lambda k: 60 + k * 80
Y = lambda v: 185 - v * 36
st_ = [(1, 2.5, "keep: 1", GREEN), (2, 3.75, "too big: 0", RED), (3, 3.125, "keep: 1", GREEN)]
fig("apgcl-2023-81", 420, 225, cline(X(0), Y(0), X(0), Y(4.6), CC, 1.2), cline(X(0), Y(0), X(4.2), Y(0), CC, 1.2), cline(X(0), Y(3.5), X(4), Y(3.5), BLUE, 2, "6 4"),
    T(X(4) + 4, Y(3.5) - 10, "input 3.5", BLUE, 13, "end", "bold"), poly([(X(0), Y(0)), (X(0.5), Y(0)), (X(0.5), Y(2.5)), (X(1.5), Y(2.5)), (X(1.5), Y(3.75)), (X(2.5), Y(3.75)), (X(2.5), Y(3.125)), (X(3.5), Y(3.125))], CC, 2.4),
    [T(X(k), Y(v) + (16 if k != 2 else -12), f"{v:g} V", c, 13, w="bold") for k, v, s, c in st_], [T(X(k), Y(0) + 15, f"clock {k}", CC, 12) for k, v, s, c in st_],
    [T(X(k), Y(0.45), s, c, 13, w="bold") for k, v, s, c in st_], T(210, 217, "bits so far: 1 0 1, the rest still 0", CC, 13))

X, Y, ax = axes(60, 20, 300, 130, 0, 5, -1.25, 0.35, "", "")
fig("gate-2022-16", 430, 185, ax, cline(X(0), Y(0.12), X(5), Y(0.12), BLUE, 2.2), T(X(3.2), Y(0.27), "input: steady +0.1 V", BLUE, 13, w="bold"),
    poly([(X(0), Y(0)), (X(3), Y(-1)), (X(5), Y(-1))], RED, 2.8), T(X(1.7), Y(-0.42), "output: straight ramp down", RED, 13, "start", "bold"), cline(X(0), Y(-1), X(3), Y(-1), GRAY, 1.2, "4 3"),
    T(X(0) - 7, Y(-1), "−VEE", CC, 13, "end"), T(X(0) - 7, Y(0), "0", CC, 12, "end"), T(X(4), Y(-1.16), "stuck here: saturated", RED, 13), T(X(5) + 14, Y(0), "t", CC, 13, "start", i=True))


def free(x, y, s, c):
    return circle(x, y, 6.5, c, c, 0.25, 1.3) + T(x, y, s, c, 12, w="bold")


def ion(x, y, s, c):
    return rbox(x - 8, y - 8, x + 8, y + 8, c, c, 0.15, 2, width=1.3) + T(x, y, s, c, 13, w="bold")


parts = [rbox(20, 40, 420, 140, CC, None, width=1.4), hatch([(165, 40), (275, 40), (275, 140), (165, 140)], ORANGE, 0.14), cline(220, 40, 220, 140, CC, 1.4)]
for r_ in range(3):
    yy = 60 + r_ * 30
    parts += [free(45 + q * 32 + (r_ % 2) * 8, yy, "+", RED) for q in range(4)] + [free(295 + q * 32 + (r_ % 2) * 8, yy, "−", BLUE) for q in range(4)]
    parts += [ion(180, yy, "−", BLUE), ion(205, yy, "−", BLUE), ion(235, yy, "+", RED), ion(260, yy, "+", RED)]
fig("gate1996-q1-44", 440, 195, parts, T(90, 26, "p side: free holes", RED, 13), T(350, 26, "n side: free electrons", BLUE, 13), T(220, 157, "depletion region", ORANGE, 13, w="bold"),
    T(220, 176, "squares = fixed ions (cannot move), circles = free carriers", CC, 12))

fig("gate2003-q17", 430, 225, T(26, 110, "4 V", GREEN, 14, w="bold"), dot(44, 110, 3.5, GREEN), cline(44, 110, 70, 110, GREEN, 2), resistor_h(70, 150, 110, GREEN), T(110, 93, "33 kΩ", GREEN, 13),
    T(110, 130, "IB (small)", GREEN, 12), cline(150, 110, 205, 110, GREEN, 2), cline(205, 85, 205, 135, CC, 3), cline(205, 98, 235, 75, CC, 2), vec(205, 122, 235, 145, GREEN, 2.2),
    T(188, 143, "0.7 V", GREEN, 13), cline(235, 75, 235, 62, CC, 2), resistor_v(235, 20, 62), cline(235, 20, 235, 10, CC, 2), T(248, 12, "12 V", CC, 13, "start"), T(250, 42, "3.3 kΩ", CC, 13, "start"),
    cline(235, 145, 235, 152, GREEN, 2), resistor_v(235, 152, 194, GREEN), T(250, 173, "3.3 kΩ", GREEN, 13, "start"), cline(235, 194, 235, 202, GREEN, 2), ground(235, 202, GREEN),
    T(300, 173, "IE = 100 IB", GREEN, 13, "start", "bold"), T(300, 95, "green = base loop:", GREEN, 13, "start"), T(300, 112, "its drops add to 4 V", GREEN, 13, "start"))

X, Y, ax = axes(50, 25, 300, 120, -5, 5, -1.3, 1.3, "", "output")
fig("gate-2004-20", 420, 180, ax, poly([(X(-5), Y(-1)), (X(0), Y(-1)), (X(0), Y(1)), (X(5), Y(1))], BLUE, 2.8), T(X(2.5), Y(1) - 13, "level 1", GREEN, 14, w="bold"), T(X(-2.5), Y(-1) + 15, "level 0", RED, 14, w="bold"),
    T(X(2.7), Y(0) + 16, "V₁ above V₂", CC, 13), T(X(-2.7), Y(0) - 13, "V₁ below V₂", CC, 13), T(210, 172, "only two answers: one bit", CC, 13))

fig("apgcl-2023-83", 420, 175, T(85, 16, "registers", CC, 13, w="bold"), T(305, 16, "memory", CC, 13, w="bold"), tbox(45, 35, 125, 70, ["H"], RED, RED, 16, "bold"), tbox(45, 95, 125, 130, ["L"], BLUE, BLUE, 16, "bold"),
    rbox(265, 35, 345, 70, BLUE, BLUE), T(305, 52, "L", BLUE, 16, w="bold"), rbox(265, 95, 345, 130, RED, RED), T(305, 112, "H", RED, 16, w="bold"), T(352, 52, "2050H", CC, 13, "start"), T(352, 112, "2051H", CC, 13, "start"),
    vec(128, 112, 262, 56, BLUE, 2.4), vec(128, 52, 262, 108, RED, 2.4), T(210, 160, "low byte goes to the lower address", CC, 13))


# ---------------- power electronics ----------------
def sq(X, Y, a, n, amp):
    pts = [(X(0), Y(-amp if a else amp))] if a else [(X(0), Y(amp))]
    s_ = -amp if a else amp
    t = a if a else pi
    while t < n * pi:
        pts += [(X(t), Y(s_)), (X(t), Y(-s_))]
        s_ = -s_
        t += pi
    return pts + [(X(n * pi), Y(s_))]


X, Y, ax = axes(60, 25, 290, 55, 0, 4 * pi, 0, 1.3, "", "")
X2, Y2, ax2 = axes(60, 120, 290, 90, 0, 4 * pi, -1.3, 1.3, "", "")
fig("gate1995-q1-22", 420, 235, ax, cline(X(0), Y(1), X(4 * pi), Y(1), GREEN, 2.8), T(X(0) - 7, Y(1), "Id", GREEN, 13, "end", "bold"), T(205, 14, "load current: flat", GREEN, 13, w="bold"),
    ax2, poly(curve(lambda t: 1.15 * math.sin(t), 0, 4 * pi, X2, Y2), GRAY, 1.3, "4 3"), poly(sq(X2, Y2, 0, 4, 1), RED, 2.8), T(X2(0) - 7, Y2(1), "+Id", RED, 13, "end"), T(X2(0) - 7, Y2(-1), "−Id", RED, 13, "end"),
    T(205, 105, "supply current: square (dashed: supply voltage)", RED, 13, w="bold"))

a = pi / 6
X, Y, ax = axes(50, 30, 320, 140, 0, 2.35 * pi, -1.45, 1.45, "", "")
fig("gate-2008-55", 430, 225, ax, poly(curve(lambda t: 0.9 * math.sin(t), 0, 2.3 * pi, X, Y), GRAY, 2, "6 4"), poly(curve(lambda t: 4 / pi * math.sin(t - a), 0, 2.3 * pi, X, Y), GREEN, 2),
    poly([(X(0), Y(-1)), (X(a), Y(-1)), (X(a), Y(1)), (X(a + pi), Y(1)), (X(a + pi), Y(-1)), (X(a + 2 * pi), Y(-1)), (X(a + 2 * pi), Y(1)), (X(2.3 * pi), Y(1))], RED, 2.6),
    T(X(a) + 2, Y(0) + 15, "30°", PURPLE, 13, "start", "bold"), dot(X(a), Y(0), 4, PURPLE), dot(X(0), Y(0), 4, PURPLE), cline(X(0), Y(0), X(a), Y(0), PURPLE, 4),
    T(60, 14, "red: supply current", RED, 13, "start"), T(200, 14, "green: its 50 Hz part", GREEN, 13, "start"), T(215, 200, "dashed: supply voltage", GRAY, 13), T(215, 217, "the current is 30° late and not a sine: two reasons", CC, 13))

# ---------------- fields ----------------
cx, cy, r = 130, 112, 78
fig("gate-2026-15", 430, 225, circle(cx, cy, r, BLUE, width=3), [T(*pol(cx, cy, r, 30 * k + 15), "+", RED, 16, w="bold") for k in range(12)],
    [dot(*pol(cx, cy, r, d), 6, c_) for d, c_ in ((0, RED), (180, RED), (60, GREEN), (240, GREEN))], dot(cx, cy, 6, CC), T(cx + 10, cy + 16, "q", CC, 15, i=True, w="bold"),
    [vec(*pol(cx, cy, 9, d + 180), *pol(cx, cy, 48, d + 180), c_, 2.4) for d, c_ in ((0, RED), (180, RED), (60, GREEN), (240, GREEN))],
    T(240, 80, "the red pair pushes q", RED, 13, "start"), T(240, 97, "left and right equally", RED, 13, "start"), T(240, 128, "so does the green pair", GREEN, 13, "start"), T(240, 158, "total force = 0", CC, 14, "start", "bold"))

fig("gate-1996-1-10", 430, 225, circle(cx, cy, 84, CC, GRAY, 0.35, 1.6), '<circle cx="130" cy="112" r="66" fill="var(--surface, #fff)" stroke="currentColor" stroke-width="1.4"/>',
    [T(*pol(cx, cy, 93, 30 * k), "+", RED, 15, w="bold") for k in range(12)], circle(cx, cy, 40, BLUE, width=1.8, dash="5 4"), T(cx, cy, "E = 0", GREEN, 16, w="bold"),
    T(245, 62, "all charge on the", RED, 13, "start"), T(245, 79, "outer surface", RED, 13, "start"), T(245, 112, "dashed ball: no charge", BLUE, 13, "start"), T(245, 129, "inside it, so no field", BLUE, 13, "start"),
    T(245, 162, "outside: E = Q/(4πε₀r²)", CC, 13, "start"))

fig("gate-1997-1-13", 430, 205, rbox(40, 25, 52, 155, RED, RED, 0.5), rbox(368, 25, 380, 155, BLUE, BLUE, 0.5), T(46, 13, "+", RED, 16, w="bold"), T(374, 13, "−", BLUE, 16, w="bold"),
    [vec(54, 40 + 25 * k, 366, 40 + 25 * k, RED, 1.8) for k in range(5)], [cline(110 + 66 * k, 25, 110 + 66 * k, 155, BLUE, 2, "6 4") for k in range(4)],
    [T(110 + 66 * k, 168, f"{80 - 20 * k} V", BLUE, 13) for k in range(4)], poly([(176, 100), (186, 100), (186, 90)], CC, 1.8), T(130, 193, "red: field lines", RED, 13), T(300, 193, "blue: equipotentials", BLUE, 13))


def cone(ang):
    return vec(*pol(70, 115, 14, ang), *pol(70, 115, 185, ang), GRAY, 1.3, head=7)


fig("gate-2012-38", 430, 230, [cone(d) for d in (-28, -14, 0, 14, 28)], dot(70, 115, 6, RED), T(70, 138, "source", RED, 13), arc(70, 115, 80, -28, 28, BLUE, 3.2), arc(70, 115, 160, -28, 28, GREEN, 3.2),
    T(150, 60, "at r", BLUE, 14, w="bold"), T(186, 22, "at 2r", GREEN, 14, w="bold"), T(275, 80, "at 2r: area × 4", GREEN, 13, "start"), T(275, 98, "so strength ÷ 4", GREEN, 13, "start"), T(275, 130, "flow = strength × area", CC, 13, "start"),
    T(275, 148, "stays the same", CC, 13, "start"), T(215, 220, "area grows as r², so the field must fall as 1/r²", CC, 13))


# =====================================================================================
# Revision sets, 26 to 31 December 2026
# =====================================================================================

# ---------------- measurements ----------------
def res(x, y, n, c, lab):
    """A small zigzag resistor with its label under it."""
    return resistor_h(x, x + n, y, c) + T(x + n / 2, y + 22, lab, c, 13, w="bold")


fig("jephe-2025-22", 440, 200, T(110, 18, "copper coil alone", ORANGE, 14, w="bold"), rbox(30, 45, 190, 80, ORANGE, ORANGE, 0.25), rbox(177, 45, 190, 80, RED, RED, 0.8),
    T(100, 63, "10 Ω", CC, 14), T(184, 97, "+0.8", RED, 13), T(110, 125, "change 8%", RED, 14, w="bold"),
    T(330, 18, "coil + manganin", TEAL, 14, w="bold"), rbox(230, 45, 246, 80, ORANGE, ORANGE, 0.25), rbox(246, 45, 415, 80, TEAL, TEAL, 0.18), rbox(415, 45, 417, 80, RED, RED, 0.8),
    T(330, 63, "90 Ω, does not change", CC, 13), T(238, 97, "10 Ω", ORANGE, 12), T(415, 97, "+0.8", RED, 13), T(330, 125, "change 0.8%", GREEN, 14, w="bold"),
    T(220, 168, "the red part is 0.8 Ω in both pictures", CC, 13), T(220, 187, "on the right it is drowned", CC, 13))

X, Y, ax = axes(50, 20, 270, 140, 0, 4 * pi, -3.4, 9.4, "t", "i (A)")
w = lambda t: 3 + 4 * math.sqrt(2) * math.sin(t)
fig("aephe-2024-25", 440, 205, ax, poly(curve(w, 0, 4 * pi, X, Y), BLUE, 2.6), cline(X(0), Y(3), X(4 * pi), Y(3), RED, 2.2, "6 4"),
    cline(X(0), Y(5), X(4 * pi), Y(5), GREEN, 1.6, "3 3"), T(X(4 * pi) + 6, Y(3) + 6, "PMMC: 3 A", RED, 13, "start", "bold"),
    T(X(4 * pi) + 6, Y(5) - 5, "r.m.s.: 5 A", GREEN, 13, "start"), T(X(0) - 7, Y(3), "3", CC, 12, "end"), T(X(0) - 7, Y(8.66), "8.66", CC, 12, "end"), T(X(0) - 7, Y(-2.66), "−2.66", CC, 12, "end"),
    T(220, 195, "the part above 3 A equals the part below it", CC, 13))

k_ = 0.8
fig("forest-2025-21", 440, 165, T(30, 20, "what the moving-iron meter adds", CC, 13, "start"),
    rbox(30, 40, 30 + 324 * k_, 80, BLUE, BLUE, 0.25), T(30 + 162 * k_, 60, "18² = 324", BLUE, 14, w="bold"),
    rbox(30 + 324 * k_, 40, 30 + 374 * k_, 80, ORANGE, ORANGE, 0.35), T(30 + 349 * k_, 60, "50", ORANGE, 14, w="bold"),
    rbox(30 + 374 * k_, 40, 30 + 398.5 * k_, 80, PURPLE, PURPLE, 0.35), T(30 + 398.5 * k_ + 6, 60, "24.5", PURPLE, 14, "start", "bold"),
    T(30 + 162 * k_, 97, "DC part", BLUE, 13), T(30 + 349 * k_ - 8, 97, "half of 10²", ORANGE, 12), T(30 + 398.5 * k_ + 30, 97, "half of 7²", PURPLE, 12),
    T(220, 128, "total 398.5, and √398.5 ≈ 20 A", GREEN, 14, w="bold"), T(220, 150, "the PMMC sees only the DC part: 18 A", RED, 13))


def meter(x, y, lab, c, r=24):
    return circle(x, y, r, c, c, 0.12, 2) + T(x, y, lab, c, 14, w="bold")


fig("eiped-2024-48", 440, 185, cline(30, 60, 106, 60, CC, 2), meter(130, 60, "V₁", BLUE), cline(154, 60, 276, 60, CC, 2), meter(300, 60, "V₂", ORANGE), cline(324, 60, 410, 60, CC, 2),
    dot(30, 60, 4), dot(410, 60, 4), T(130, 22, "100 MΩ", BLUE, 13), T(300, 22, "125 MΩ", ORANGE, 13), vec(185, 60, 220, 60, GREEN, 2.4), T(212, 44, "same current", GREEN, 12),
    vec(210, 105, 32, 105, BLUE, 1.6, head=7), vec(40, 105, 210, 105, BLUE, 1.6, head=7), T(120, 123, "400 V", BLUE, 14, w="bold"),
    vec(400, 105, 214, 105, ORANGE, 1.6, head=7), vec(220, 105, 408, 105, ORANGE, 1.6, head=7), T(312, 123, "500 V", ORANGE, 14, w="bold"),
    cline(212, 97, 212, 113, CC, 1.4), T(220, 160, "4 parts + 5 parts = 9 parts = 900 V", CC, 13))

X = lambda v: 110 + v * 2600
fig("jephe-2025-q27", 440, 195, T(220, 16, "voltage across each meter as the current grows", CC, 13),
    T(100, 55, "meter 1", BLUE, 13, "end", "bold"), rbox(X(0), 40, X(0.1), 70, BLUE, None), rbox(X(0), 40, X(0.075), 70, BLUE, BLUE, 0.28), T(X(0.0375), 55, "7.5 A", BLUE, 14, w="bold"), T(X(0.1) + 6, 55, "10 A", GRAY, 12, "start"),
    T(100, 105, "meter 2", ORANGE, 13, "end", "bold"), rbox(X(0), 90, X(0.075), 120, ORANGE, ORANGE, 0.32), T(X(0.0375), 105, "15 A: full", ORANGE, 14, w="bold"),
    cline(X(0.075), 32, X(0.075), 134, RED, 2.2, "5 4"), T(X(0.075), 148, "0.075 V: stop here", RED, 13, w="bold"), T(X(0.1), 82, "0.1 V", GRAY, 12),
    T(220, 180, "7.5 + 15 = 22.5 A", GREEN, 14, w="bold"))

X = lambda v: 40 + v * 1.2
fig("aegcl-2023-55", 440, 190, cline(X(0), 90, X(300), 90, CC, 2), [tick(X(v), 90, str(v)) for v in (0, 30, 100, 200, 300)], T(X(300) + 12, 90, "V", CC, 13, "start"),
    [rbox(X(v) - 7.2, 66, X(v) + 7.2, 82, c, c, 0.4) for v, c in ((30, RED), (150, BLUE), (293, GREEN))],
    T(X(30), 50, "24 to 36", RED, 13, w="bold"), T(X(150), 50, "±6 V", BLUE, 13, w="bold"), T(X(287), 50, "±6 V", GREEN, 13, w="bold"),
    T(X(30), 128, "20% of 30", RED, 13), T(X(150), 128, "4% of 150", BLUE, 13), T(X(287), 128, "2% of 300", GREEN, 13),
    T(220, 165, "the same 6 V everywhere: small readings suffer most", CC, 13))

cx, cy, r = 200, 105, 72
top, bot, lf, rt = (cx, cy - r), (cx, cy + r), (cx - r, cy), (cx + r, cy)


def arm(p, q, c, lab, dx, dy):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    return cline(*p, *q, c, 5) + T(m[0] + dx, m[1] + dy, lab, c, 15, w="bold")


fig("uto-2025-41", 430, 225, arm(top, lf, BLUE, "R₁", -20, -10), arm(bot, rt, BLUE, "R₂", 20, 12), arm(top, rt, ORANGE, "R₃", 20, -10), arm(bot, lf, ORANGE, "R₄", -20, 12),
    cline(*lf, cx - 15, cy, CC, 1.6), cline(cx + 15, cy, *rt, CC, 1.6), circle(cx, cy, 15, CC, None), T(cx, cy, "G", CC, 14, w="bold"),
    [dot(*p, 4) for p in (top, bot, lf, rt)], cline(*top, cx, 14, CC, 1.6), cline(cx, 14, 345, 14, CC, 1.6), cline(345, 14, 345, 92, CC, 1.6), cline(331, 92, 359, 92, CC, 2.4), cline(338, 102, 352, 102, CC, 2.4),
    cline(345, 102, 345, 196, CC, 1.6), cline(345, 196, cx, 196, CC, 1.6), cline(cx, 196, *bot, CC, 1.6), T(366, 97, "battery", CC, 13, "start"),
    T(215, 215, "blue × blue = orange × orange", CC, 13))

X, Y, ax = axes(30, 20, 230, 140, 0, 4 * pi, -40, 40, "", "")
x_ = X(4 * pi) + 22
fig("eiped-2024-49", 440, 200, ax, poly(curve(lambda t: 35 * math.sin(t), 0, 4 * pi, X, Y), BLUE, 2.6),
    cline(X(0), Y(24.75), X(4 * pi) + 8, Y(24.75), GREEN, 1.8, "5 4"), T(x_ + 12, Y(24.75), "r.m.s. = 24.75 V", GREEN, 13, "start", "bold"),
    cline(X(pi / 2), Y(35), x_ + 6, Y(35), GRAY, 1, "3 3"), cline(X(3 * pi / 2), Y(-35), x_ + 6, Y(-35), GRAY, 1, "3 3"),
    vec(x_, Y(0), x_, Y(35), PURPLE, 1.8, head=7), vec(x_, Y(0), x_, Y(-35), PURPLE, 1.8, head=7), T(x_ + 12, Y(-14), "peak to peak", PURPLE, 13, "start", "bold"),
    T(x_ + 12, Y(-14) + 17, "14 cm = 70 V", PURPLE, 13, "start", "bold"),
    vec(X(pi / 2), Y(0), X(pi / 2), Y(35), RED, 1.8, head=7), T(X(pi / 2), Y(-8), "35 V", RED, 13, w="bold"),
    T(220, 190, "red: peak, half of the purple", CC, 13))


# ---------------- control ----------------
def roots(c):
    """All roots of a polynomial with first coefficient 1 (Durand-Kerner)."""
    n = len(c) - 1
    z = [(0.4 + 0.9j) ** k * 3 for k in range(n)]
    for _ in range(400):
        new = []
        for i_, zi in enumerate(z):
            p_ = 0
            for a in c:
                p_ = p_ * zi + a
            d_ = 1
            for j_, zj in enumerate(z):
                if j_ != i_:
                    d_ *= zi - zj
            new.append(zi - p_ / d_)
        z = new
    return z


def locus(den, num, ks):
    """Closed-loop poles of den + K num for each K, as one list of points per branch (nearest point joined)."""
    num = [0] * (len(den) - len(num)) + num
    branches = None
    for k_ in ks:
        z = roots([a + k_ * b for a, b in zip(den, num)])
        if branches is None:
            branches = [[r_] for r_ in z]
            continue
        for b in branches:
            best = min(z, key=lambda r_: abs(r_ - b[-1]))
            z.remove(best)
            b.append(best)
    return branches


def near(kb, ks):
    """The gains ks, with extra ones close to the breakaway gain kb, so that the corner is drawn sharp."""
    return sorted(ks + [kb * (1 + e) for e in (-0.03, -0.01, -0.002, -0.0001, 0.0001, 0.002, 0.01, 0.03)])


def draw_locus(X, Y, branches, c=BLUE, lim=None):
    return [poly([(X(p.real), Y(p.imag)) for p in b if lim is None or (lim[0] <= p.real <= lim[1] and abs(p.imag) <= lim[2])], c, 2.6) for b in branches]


def zero(x, y, c=GREEN):
    return circle(x, y, 6, c, None, width=2.4)


def step2(z, wn):
    wd = wn * math.sqrt(1 - z * z)
    return lambda t: 1 - math.exp(-z * wn * t) * (math.cos(wd * t) + z * wn / wd * math.sin(wd * t))


# three loops of one signal flow graph
xs = [40 + 60 * k for k in range(7)]
y = 100


def bend(x1, x2, h, c, lab, ly):
    """Backward branch from x1 to x2 (h > 0: below)."""
    m = (x1 + x2) / 2
    s_ = 1 if h > 0 else -1
    return [path(f"M {x1} {y + 5 * s_} C {x1} {y + h}, {x2} {y + h}, {x2} {y + 5 * s_}", c, 2.6), vec(m + 8, y + h * 0.77, m - 6, y + h * 0.77, c, 2.6), T(m, ly, lab, c, 13, w="bold")]


fig("aephe-2024-40", 440, 270, [cline(xs[k], y, xs[k + 1], y, CC, 1.8) for k in range(6)], [vec(xs[k] + 20, y, xs[k] + 38, y, CC, 1.8, head=8) for k in range(6)],
    [T((xs[k] + xs[k + 1]) / 2, y - 14, lab, CC, 13, i=True) for k, lab in enumerate(["1", "1", "G₁", "G₂", "G₃", "1"])],
    bend(xs[4], xs[2], 60, BLUE, "−H₁", y + 62), bend(xs[5], xs[3], -78, ORANGE, "−H₂", y - 76), bend(xs[5], xs[1], 118, PURPLE, "−1", y + 108),
    [dot(a, y, 4.5) for a in xs], T(24, y, "R", CC, 14, i=True), T(418, y, "C", CC, 14, i=True),
    T(70, 236, "L₁ = −G₁G₂H₁", BLUE, 13, w="bold"), T(215, 236, "L₂ = −G₂G₃H₂", ORANGE, 13, w="bold"), T(360, 236, "L₃ = −G₁G₂G₃", PURPLE, 13, w="bold"), T(220, 259, "all three use G₂, so they all touch", CC, 13))

for name, z, wn, tmax, unit in (("forest-2025-66", 0.5, 2, 5, 1), ("gate2000-q2-24", 0.6, 5, 1.8, 0.5)):
    X, Y, ax = axes(50, 25, 290, 130, 0, tmax, 0, 1.25, "", "c(t)")
    f_ = step2(z, wn)
    tp = pi / (wn * math.sqrt(1 - z * z))
    pk = f_(tp)
    fig(name, 440, 205, ax, cline(X(0), Y(1), X(tmax), Y(1), GRAY, 1.3, "5 4"), T(X(0) - 7, Y(1), "1", CC, 12, "end"), poly(curve(f_, 0, tmax, X, Y), BLUE, 2.8),
        vec(X(tp), Y(1), X(tp), Y(pk), RED, 2, head=6), T(X(tp) + 12, Y(pk) - 6, f"{(pk - 1) * 100:.0f}% overshoot" if z == 0.5 else f"{(pk - 1) * 100:.1f}% overshoot", RED, 13, "start", "bold"),
        [tick(X(unit * k), Y(0), f"{unit * k:g}") for k in range(1, int(tmax / unit) + 1)], T(X(tmax) + 14, Y(0), "t (s)", CC, 12, "start"),
        T(X(tmax) + 6, Y(1), "final value", GRAY, 12, "start"), T(220, 197, f"ζ = {z}, ωₙ = {wn} rad/s: first peak at {tp:.2f} s", CC, 13))

X, Y, ax = axes(50, 25, 290, 130, 0, 1.0, 0, 1.25, "", "c(t)")
f_ = step2(0.6, 11)
fig("forest-2025-65", 440, 205, ax, hatch([(X(0), Y(1.05)), (X(1), Y(1.05)), (X(1), Y(0.95)), (X(0), Y(0.95))], GREEN, 0.0), rbox(X(0), Y(1.02), X(1), Y(0.98), GREEN, GREEN, 0.3, width=0.6),
    poly(curve(f_, 0, 1, X, Y), BLUE, 2.8), poly(curve(lambda t: 1 + math.exp(-6.6 * t) / 0.8, 0.27, 1, X, Y), ORANGE, 1.5, "5 4"), poly(curve(lambda t: 1 - math.exp(-6.6 * t) / 0.8, 0.04, 1, X, Y), ORANGE, 1.5, "5 4"),
    cline(X(0.606), Y(0), X(0.606), Y(1.1), RED, 1.8, "5 4"), T(X(0.606), Y(0) + 15, "0.6 s", RED, 13, w="bold"), T(X(1) + 6, Y(1), "2% band", GREEN, 13, "start", "bold"),
    T(X(0.64), Y(0.6), "orange: the envelope", ORANGE, 13, "start"), T(X(1) + 14, Y(0), "t (s)", CC, 12, "start"), T(220, 197, "after 0.6 s the swing stays inside the band", CC, 13))


def ramp_panel(ox, title, c, f_, note_):
    X, Y, ax = axes(ox, 40, 165, 120, 0, 8, 0, 8, "", "")
    return ax + [T(ox + 80, 16, title, CC, 14, w="bold"), cline(X(0), Y(0), X(8), Y(8), GRAY, 2, "6 4"), poly(curve(f_, 0, 8, X, Y), c, 2.8), T(ox + 85, 178, note_, c, 13, w="bold"), T(X(8) + 8, Y(0) + 14, "t", CC, 12)]


# type 1: G = 1/(s(s+2))... error 1/Kv with closed loop poles at -1, -1: G = 1/(s(s+2)), Kv = 0.5
e1 = lambda t: 2 - (2 + t) * math.exp(-t)
# type 2: G = (2s+1)/s^2, closed loop (s+1)^2: E = 1/(s+1)^2
e2 = lambda t: t * math.exp(-t)
fig("forest-2025-64", 440, 215, ramp_panel(25, "type 1", ORANGE, lambda t: t - e1(t), "the gap stays"), ramp_panel(245, "type 2", GREEN, lambda t: t - e2(t), "the gap closes"),
    T(220, 203, "dashed: the target, a steady ramp", GRAY, 13))

X, Y, ax = axes(50, 25, 250, 130, 0, 5, 0, 1.15, "", "")
wd_ = math.sqrt(3 - 2.25)
f_ = lambda t: (1 / 3) * (1 - math.exp(-1.5 * t) * (math.cos(wd_ * t) + 1.5 / wd_ * math.sin(wd_ * t)))
fig("gate-2018-25", 440, 195, ax, cline(X(0), Y(1), X(5), Y(1), GRAY, 2, "6 4"), T(X(0) - 7, Y(1), "1", CC, 12, "end"), T(X(5) + 8, Y(1), "wanted: 1", GRAY, 13, "start"),
    poly(curve(f_, 0, 5, X, Y), BLUE, 2.8), T(X(5) + 14, Y(0.333), "output: 0.33", BLUE, 13, "start", "bold"), vec(X(4), Y(0.6), X(4), Y(1), RED, 2, head=7), vec(X(4), Y(0.6), X(4), Y(0.345), RED, 2, head=7),
    T(X(4) - 8, Y(0.67), "error 0.67", RED, 14, "end", "bold"), T(X(5) + 14, Y(0), "t", CC, 12, "start"), T(200, 185, "type 0: the gap never closes", CC, 13))

X = lambda k_: 60 + k_ * 5
fig("aegcl-2023-49", 440, 130, rbox(X(0), 45, X(36), 75, GREEN, GREEN, 0.25), rbox(X(36), 45, X(68), 75, RED, RED, 0.22), cline(X(0), 60, X(70), 60, CC, 1.4), T(X(72), 60, "K", CC, 14, "start", i=True),
    T(X(18), 32, "stable", GREEN, 14, w="bold"), T(X(52), 32, "unstable", RED, 14, w="bold"), dot(X(36), 60, 6, ORANGE), T(X(36), 92, "36", ORANGE, 14, w="bold"), T(X(0), 92, "0", CC, 13),
    T(X(36), 116, "at 36: swings for ever at 2.45 rad/s", ORANGE, 13))

X, Y, ax = splane(60, 22, 190, 160, -3, 1.6, -2.7, 2.7)
fig("apgcl-2023-57", 440, 205, ax, [cross(X(0), Y(s_ * 2), ORANGE, 7) for s_ in (1, -1)], cross(X(-0.75), Y(0), GREEN, 7), T(X(0) + 14, Y(2), "+j2", ORANGE, 14, "start", "bold"), T(X(0) + 14, Y(-2), "−j2", ORANGE, 14, "start", "bold"),
    T(X(-0.75), Y(0) + 18, "−0.75", GREEN, 13), T(290, 70, "this pair swings", ORANGE, 13, "start"), T(290, 87, "for ever at 2 rad/s", ORANGE, 13, "start"), T(290, 125, "this one dies out", GREEN, 13, "start"))

X, Y, ax = splane(35, 22, 330, 200, -7, 2.4, -4.6, 4.6)
br = locus([1, 7, 12, 0], [1], near(6.0651, [0.02 * 1.09 ** k for k in range(104)]))
fig("aegcl-2023-50", 440, 245, ax, draw_locus(X, Y, br, BLUE, (-7, 0.75, 4.5)), [cross(X(-p), Y(0), CC) for p in (0, 3, 4)], T(X(-3) + 4, Y(0) + 18, "−3", CC, 13), T(X(-4), Y(0) + 18, "−4", CC, 13), T(X(0) + 12, Y(0) + 16, "0", CC, 13),
    [dot(X(0), Y(s_ * 3.464), 5.5, ORANGE) for s_ in (1, -1)], T(X(0) - 14, Y(3.464), "K = 84: +j3.46", ORANGE, 13, "end", "bold"), T(X(0) - 14, Y(-3.464), "−j3.46", ORANGE, 13, "end", "bold"),
    T(X(0.9), Y(2.6), "unstable", RED, 13, "start"), T(X(-4.2), Y(1.6), "stable for K below 84", BLUE, 13))

X, Y, ax = splane(35, 22, 330, 190, -9.5, 1.6, -4.6, 4.6)
br = locus([1, 12, 36, 0], [1], near(32, [0.05 * 1.05 ** k for k in range(180)]))
fig("apdcl-2023-87", 440, 235, ax, draw_locus(X, Y, br, BLUE, (-9.4, 1.4, 4.5)), cross(X(0), Y(0), CC), cross(X(-6), Y(0), CC), cross(X(-6) + 5, Y(0), CC), T(X(-6), Y(0) + 20, "−6 (double)", CC, 13), T(X(0) + 12, Y(0) + 16, "0", CC, 13),
    dot(X(-2), Y(0), 6, ORANGE), T(X(-2) - 12, Y(-1.1), "−2", ORANGE, 15, w="bold"), T(X(-4.4), Y(2.9), "they meet at −2", ORANGE, 13, w="bold"), T(X(-4.4), Y(2.2), "and leave the axis", ORANGE, 13, w="bold"),
    vec(X(-0.4), Y(0) - 10, X(-1.5), Y(0) - 10, GREEN, 2, head=7), vec(X(-5), Y(0) - 10, X(-3), Y(0) - 10, GREEN, 2, head=7))

X, Y, ax = splane(35, 22, 300, 190, -5.2, 1.6, -4.4, 4.4)
br = locus([1, 5, 6, 0], [1, 1], near(max(-a * (a + 2) * (a + 3) / (a + 1) for a in [-2 - 0.0005 * k for k in range(1, 2000)]), [0.02 * 1.06 ** k for k in range(130)]))
fig("forest-2025-67", 440, 235, ax, cline(X(-2), Y(4.4), X(-2), Y(-4.4), ORANGE, 2, "6 4"), draw_locus(X, Y, br, BLUE, (-5.2, 1.4, 4.4)), [cross(X(-p), Y(0), CC) for p in (0, 2, 3)], zero(X(-1), Y(0)), dot(X(-2), Y(0), 0.1, ORANGE),
    T(X(-1), Y(0) + 19, "zero −1", GREEN, 12), T(X(-3) - 2, Y(0) + 18, "−3", CC, 13), T(X(-2) + 13, Y(0) + 18, "−2", ORANGE, 14, w="bold"), T(X(0) + 10, Y(0) + 16, "0", CC, 13),
    T(X(-1.8), Y(3.8), "asymptote", ORANGE, 13, "start", "bold"), T(X(-1.8), Y(3.0), "through −2", ORANGE, 13, "start", "bold"), T(X(-2.95), Y(3.4), "branch", BLUE, 13, "end"))

X = lambda d: 70 + d * 110
Y = lambda m: 110 - m * 1.7
fig("aegcl-2023-51", 440, 205, cline(X(0), 20, X(0), 185, CC, 1.2), cline(X(0), Y(0), X(2.5), Y(0), CC, 1.2), [cline(X(k), 25, X(k), 180, GRAY, 0.8, "3 4") for k in (1, 2)], poly([(X(0), Y(40)), (X(2), Y(-40))], BLUE, 3),
    [T(X(0) - 7, Y(v), t_, CC, 12, "end") for v, t_ in ((40, "40"), (0, "0"), (-40, "−40"))], T(X(0) + 6, 12, "dB", CC, 12, "start"), T(X(0) + 10, Y(0) + 15, "1", CC, 12), T(X(1) + 12, Y(0) + 15, "10", CC, 12), T(X(2) + 14, Y(0) + 15, "100", CC, 12), T(X(2.5) + 4, Y(0) + 15, "ω (log)", CC, 12),
    cline(X(0), Y(40), X(1), Y(40), RED, 1.6, "5 4"), vec(X(1), Y(40), X(1), Y(3), RED, 2.2), T(X(1) + 8, Y(24), "one decade:", RED, 13, "start", "bold"), T(X(1) + 8, Y(24) + 17, "falls 40 dB", RED, 13, "start", "bold"),
    T(X(0) + 10, Y(-28), "ω × 10: gain ÷ 100", CC, 13, "start"))

X = lambda ph: 60 + (-ph - 125) * 3.9
Y = lambda g_: 160 - g_ * 95
pts = [(-130, 1.3), (-140, 1.2), (-150, 1.0), (-160, 0.8), (-180, 0.5), (-200, 0.3)]
fig("gate-2011-8", 440, 215, cline(X(-125), 20, X(-125), Y(0), CC, 1.2), cline(X(-125), Y(0), X(-210), Y(0), CC, 1.2), T(X(-125) + 5, 14, "gain |G|", CC, 12, "start"), poly([(X(a), Y(b)) for a, b in pts], BLUE, 2.4), [dot(X(a), Y(b), 4, BLUE) for a, b in pts],
    [T(X(a), Y(0) + 15, f"−{-a}°", CC, 11) for a in (-130, -150, -180, -200)], cline(X(-125), Y(1), X(-205), Y(1), GRAY, 1.2, "4 3"), T(X(-125) - 6, Y(1), "1", CC, 13, "end"), cline(X(-180), Y(0), X(-180), Y(1.25), GRAY, 1.2, "4 3"),
    dot(X(-180), Y(1), 6, RED), T(X(-180) + 8, Y(1) - 13, "danger point", RED, 13, "start", "bold"),
    vec(X(-150), Y(1), X(-178), Y(1), GREEN, 2.4), T(X(-164), Y(1) - 13, "PM = 30°", GREEN, 13, w="bold"), vec(X(-180), Y(0.5), X(-180), Y(0.96), ORANGE, 2.4), T(X(-180) + 8, Y(0.72), "GM: × 2 = 6 dB", ORANGE, 13, "start", "bold"),
    T(220, 206, "how far the curve stays from the danger point", CC, 13))

X, Y, ax = splane(50, 20, 260, 120, -6, 6, -2.6, 2.6)
fig("apdcl-2023-95", 440, 175, hatch([(X(0), Y(2.6)), (X(6), Y(2.6)), (X(6), Y(-2.6)), (X(0), Y(-2.6))], RED, 0.10), ax, cross(X(-4), Y(0), GREEN, 7), cross(X(4), Y(0), RED, 7), T(X(-4), Y(0) + 20, "−4", GREEN, 14, w="bold"), T(X(4), Y(0) + 20, "+4", RED, 14, w="bold"),
    T(X(-4), Y(1.5), "dies out", GREEN, 13), T(X(3.2), Y(1.5), "grows", RED, 13), T(180, 165, "one pole on the right is enough: unstable", CC, 13))

fig("eiped-2024-50", 440, 175, T(28, 50, "u", CC, 17, i=True, w="bold"), vec(42, 50, 119, 50, GREEN, 2.6), tbox(122, 24, 250, 76, ["x₁", "grows as e^(2t)"], BLUE, BLUE, 13, "bold"),
    vec(330, 50, 253, 50, CC, 2.6), T(292, 35, "× 3", CC, 14, w="bold"), tbox(333, 24, 435, 76, ["x₂", "grows as e^(5t)"], RED, RED, 12, "bold"),
    path("M 28 64 C 40 125, 330 125, 380 82", GRAY, 1.8, dash="5 5"), cross(205, 109, RED, 8), T(222, 128, "no road from u to x₂", RED, 13, w="bold"), T(220, 158, "x₂ runs away and nothing can stop it", CC, 13))


def small_ramp(ox, title, c, f_, note_):
    X, Y, ax = axes(ox, 42, 112, 100, 0, 8, 0, 8, "", "")
    return ax + [T(ox + 55, 18, title, CC, 14, w="bold"), cline(X(0), Y(0), X(8), Y(8), GRAY, 2, "6 4"), poly(curve(f_, 0, 8, X, Y), c, 2.8), T(ox + 58, 160, note_, c, 13, w="bold")]


# type 0: G = 2/(s+1): E = (s+1)/(s^2 (s+3)), error = 2/9 + t/3 - (2/9) e^(-3t)
e0 = lambda t: 2 / 9 + t / 3 - 2 / 9 * math.exp(-3 * t)
fig("eiped-2024-100", 440, 200, small_ramp(18, "type 0", RED, lambda t: t - e0(t), "gap grows"), small_ramp(164, "type 1", ORANGE, lambda t: t - e1(t), "gap stays"), small_ramp(310, "type 2", GREEN, lambda t: t - e2(t), "gap closes"),
    T(220, 187, "dashed: the ramp. The fixed gap of type 1 is 1/Kv", CC, 13))

X, Y, ax = axes(50, 20, 270, 140, 0, 8, 0, 1.55, "", "c(t)")
f_ = step2(0.25, 2)
wd2 = 2 * math.sqrt(1 - 0.75 ** 2)
g_ = lambda t: 1 - math.exp(-1.5 * t) * (math.cos(wd2 * t) + (1.5 - 2) / wd2 * math.sin(wd2 * t))
fig("apdcl-2023-94", 440, 205, ax, cline(X(0), Y(1), X(8), Y(1), GRAY, 1.3, "5 4"), T(X(0) - 7, Y(1), "1", CC, 12, "end"), poly(curve(f_, 0, 8, X, Y, 200), RED, 2.6), poly(curve(g_, 0, 8, X, Y, 200), BLUE, 2.8),
    T(X(2.1), Y(1.42), "P only: ζ = 0.25, 44% overshoot", RED, 13, "start", "bold"), T(X(2.1), Y(0.55), "P and D: ζ = 0.75, 8%", BLUE, 13, "start", "bold"),
    [tick(X(k), Y(0), str(k)) for k in (2, 4, 6, 8)], T(X(8) + 14, Y(0), "t (s)", CC, 12, "start"), T(220, 197, "with D action it is quiet much sooner", CC, 13))
