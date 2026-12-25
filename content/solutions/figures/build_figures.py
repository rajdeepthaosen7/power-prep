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
    def flat(p):
        return [q for x in p for q in flat(x)] if isinstance(p, (list, tuple)) else [p]
    write("sol-" + name, svg(w, h, *flat(parts)))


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


# ---------------- power electronics ----------------
def deg(X, Y, marks):
    """Angle marks under the axis: [(radians, label)]."""
    return [tick(X(a), Y(0), lab) for a, lab in marks]


X, Y, ax = axes(40, 30, 130, 100, 0, 1, 0, 1.15, "", "voltage")
fig("aegcl-2023-77", 440, 185, ax, poly([(X(0), Y(0)), (X(0.35), Y(0)), (X(0.8), Y(1)), (X(1), Y(1))], BLUE, 2.8), T(X(0.62) + 12, Y(0.42), "200 V/µs", BLUE, 13, "start", "bold"), T(105, 155, "voltage across the SCR", CC, 13),
    vec(215, 80, 250, 80, GRAY, 2.4), cline(270, 80, 312, 80, CC, 2), rbox(312, 45, 324, 115, BLUE, BLUE, 0.3), rbox(342, 45, 354, 115, BLUE, BLUE, 0.3), cline(354, 80, 400, 80, CC, 2), vec(366, 80, 396, 80, RED, 2.6),
    T(333, 30, "blocking junction J₂ = a capacitor", CC, 13), T(385, 62, "5 mA", RED, 13, w="bold"), T(333, 136, "C = 25 pF", GREEN, 14, w="bold"), T(333, 155, "this current can fire the SCR", RED, 12))

X, Y, ax = axes(45, 20, 330, 130, 0, 10, -1.25, 1.35, "", "")
fig("gate-2011-25", 440, 215, ax, poly([(X(0), Y(0.9)), (X(2.5), Y(0.9)), (X(3.5), Y(0)), (X(4.2), Y(0))], RED, 2.6), T(X(1.2), Y(0.9) - 12, "current", RED, 13, w="bold"),
    poly([(X(3.5), Y(0)), (X(3.5), Y(-1)), (X(8), Y(0)), (X(9.4), Y(0.35))], BLUE, 2.6), T(X(7.0), Y(0.85), "voltage across", BLUE, 13, w="bold"), T(X(7.0), Y(0.85) + 16, "the SCR", BLUE, 13, w="bold"), T(X(6.2), Y(-0.9), "reverse bias", BLUE, 13),
    cline(X(3.5), Y(0), X(3.5), 200, GRAY, 1, "3 3"), cline(X(6), Y(0), X(6), 178, GRAY, 1, "3 3"), cline(X(8), Y(0), X(8), 200, GRAY, 1, "3 3"),
    vec(X(4.5), 168, X(3.5) + 1, 168, ORANGE, 1.8, head=7), vec(X(4.5), 168, X(6) - 1, 168, ORANGE, 1.8, head=7), T(X(3.5) - 8, 168, "device needs", ORANGE, 13, "end", "bold"),
    vec(X(5), 190, X(3.5) + 1, 190, GREEN, 1.8, head=7), vec(X(5), 190, X(8) - 1, 190, GREEN, 1.8, head=7), T(X(3.5) - 8, 190, "circuit gives", GREEN, 13, "end", "bold"), T(X(10) + 6, Y(0) - 12, "t", CC, 13))

X, Y, ax = axes(45, 20, 290, 110, 0, 4 * pi, 0, 1.15, "", "")
fig("jmaegcl-2023-93", 440, 180, ax, poly(curve(lambda t: abs(math.sin(t)), 0, 4 * pi, X, Y, 200), BLUE, 2.8), cline(X(0), Y(0.637), X(4 * pi), Y(0.637), RED, 2, "6 4"), T(X(4 * pi) + 6, Y(0.637), "205 V", RED, 14, "start", "bold"),
    T(X(0) - 6, Y(1), "322", CC, 13, "end"), deg(X, Y, [(pi * k, lab) for k, lab in ((1, "π"), (2, "2π"), (3, "3π"), (4, "4π"))]), T(200, 170, "the area above the line fills the holes below it", CC, 13))


def pieces(f, a, b, X, Y, c, op=0.2):
    return hatch([(X(a), Y(0))] + curve(f, a, b, X, Y, 60) + [(X(b), Y(0))], c, op)


s_ = math.sin
X, Y, ax = axes(45, 20, 300, 130, 0, 4 * pi, -1.1, 1.15, "", "")
parts = [poly(curve(s_, 0, 4 * pi, X, Y, 200), GRAY, 1.4, "5 4")]
for k in (0, 2 * pi):
    parts += [pieces(s_, k + pi / 3, k + pi, X, Y, BLUE), poly([(X(k + pi / 3), Y(0))] + curve(s_, k + pi / 3, k + pi, X, Y, 60), BLUE, 2.8)]
fig("aegcl-2023-73", 440, 195, ax, parts, cline(X(0), Y(0.239), X(4 * pi), Y(0.239), RED, 1.8, "6 4"), T(X(4 * pi) + 6, Y(0.239) - 4, "78 V", RED, 14, "start", "bold"),
    [T(X(a), Y(0) + 15, lab, CC, 12) for a, lab in ((pi / 3, "60°"), (pi, "180°"), (2 * pi, "360°"))], T(210, 185, "only one piece in every full cycle, from 60° on", CC, 13))

X, Y, ax = axes(45, 20, 300, 130, 0, 2 * pi + pi / 3, -1.1, 1.15, "", "")
a_ = pi / 3
fig("gate-2010-25", 440, 195, ax, poly(curve(s_, 0, 2 * pi + a_, X, Y, 200), GRAY, 1.4, "5 4"), poly(curve(lambda t: -s_(t), 0, 2 * pi + a_, X, Y, 200), GRAY, 1.4, "5 4"),
    [pieces(f_, lo, hi, X, Y, c) for f_, lo, hi, c in ((s_, a_, pi, BLUE), (s_, pi, pi + a_, RED), (lambda t: -s_(t), pi + a_, 2 * pi, BLUE), (lambda t: -s_(t), 2 * pi, 2 * pi + a_, RED), (lambda t: -s_(t), 0, a_, RED))],
    poly(curve(lambda t: -s_(t), 0, a_, X, Y, 40) + curve(s_, a_, pi + a_, X, Y, 100) + curve(lambda t: -s_(t), pi + a_, 2 * pi + a_, X, Y, 100), BLUE, 2.6), cline(X(0), Y(0.318), X(2 * pi + a_), Y(0.318), GREEN, 2, "6 4"),
    T(X(2 * pi + a_) + 6, Y(0.318) - 2, "150 V", GREEN, 14, "start", "bold"), T(X(a_) + 2, Y(0) + 15, "60°", CC, 12, "start"), T(X(pi) - 4, Y(0) + 15, "180°", CC, 12, "end"), T(210, 185, "blue area minus red area = half of the full 300 V", CC, 13))

fig("gate-2000-1-17", 440, 190, dot(40, 50, 4), dot(40, 140, 4), cline(40, 50, 85, 50, CC, 2), resistor_h(85, 145, 50, CC), cline(145, 50, 175, 50, CC, 2), coil_h(175, 235, 50, 4, CC), cline(235, 50, 290, 50, CC, 2), cline(290, 50, 290, 70, CC, 2),
    circle(290, 95, 25, GREEN, GREEN, 0.15, 2.2), T(290, 95, "E", GREEN, 16, w="bold"), T(326, 80, "back emf:", GREEN, 13, "start", "bold"), T(326, 97, "the rotor is", GREEN, 13, "start"), T(326, 114, "still turning", GREEN, 13, "start"), cline(290, 120, 290, 140, CC, 2), cline(290, 140, 40, 140, CC, 2),
    T(115, 28, "Ra: 0 V", RED, 13), T(205, 28, "La: 0 V", RED, 13), vec(255, 50, 275, 50, GRAY, 2), T(265, 34, "i = 0", RED, 13, w="bold"), T(24, 95, "vₐ", BLUE, 16, w="bold"), T(200, 172, "nothing drops on the way, so vₐ = E", BLUE, 14, w="bold"))

X, Y, ax = axes(45, 20, 300, 130, 0, 2 * pi + pi / 3, -1.4, 1.4, "", "")
sq = lambda t: 1 if s_(t - pi / 6) >= 0 else -1
fig("gate2016-s1-q43", 440, 200, ax, poly(curve(lambda t: 0.7 * s_(t), 0, 2 * pi + pi / 3, X, Y, 150), GRAY, 1.8, "5 4"), poly([(X(0), Y(-1)), (X(pi / 6), Y(-1)), (X(pi / 6), Y(1)), (X(7 * pi / 6), Y(1)), (X(7 * pi / 6), Y(-1)), (X(13 * pi / 6), Y(-1)), (X(13 * pi / 6), Y(1)), (X(14 * pi / 6), Y(1))], BLUE, 2.6),
    poly(curve(lambda t: 1.273 * s_(t - pi / 6), 0, 2 * pi + pi / 3, X, Y, 150), RED, 2.4), T(X(2 * pi + pi / 3) + 5, Y(1), "10 A", BLUE, 13, "start", "bold"), T(X(pi / 6) + 5, Y(0) + 14, "30°", CC, 12, "start"),
    T(75, 186, "grey: voltage", GRAY, 13), T(200, 186, "blue: mains current", BLUE, 13), T(345, 186, "red: fundamental", RED, 13))

X, Y, ax = axes(45, 25, 320, 110, 0, 75, -1.3, 1.3, "", "")
fig("gate-2007-13", 440, 195, ax, poly([(X(0), Y(-1)), (X(25), Y(-1)), (X(35), Y(1)), (X(75), Y(1))], BLUE, 2.8), cline(X(25), Y(-1), X(25), Y(1.2), GRAY, 1.1, "3 3"), cline(X(35), Y(1), X(35), Y(-1.2), GRAY, 1.1, "3 3"),
    dot(X(30), Y(0), 6, RED), T(X(35) + 8, Y(0) + 17, "middle: 30°", RED, 14, "start", "bold"), T(X(25) - 6, Y(0) - 13, "α = 25°", CC, 13, "end"), T(X(35) + 6, Y(1) - 13, "α + μ = 35°", CC, 13, "start"), T(X(58), Y(0.72), "mains current", BLUE, 13),
    T(210, 185, "the current passes zero 30° after the voltage", CC, 13))


def bars(yy, on, off, c, lab, k=1.0, x0=110, ton=None, toff=None):
    """One switching period drawn as an on part and an off part (µs)."""
    return [T(x0 - 10, yy, lab, CC, 13, "end"), rbox(x0, yy - 15, x0 + on * k, yy + 15, c, c, 0.35), T(x0 + on * k / 2, yy, ton or f"on {on}", c, 13, w="bold"), rbox(x0 + on * k, yy - 15, x0 + (on + off) * k, yy + 15, GRAY, GRAY, 0.12), T(x0 + (on + off / 2) * k, yy, toff or f"off {off}", GRAY, 13)]


fig("aegcl-2023-71", 440, 170, bars(35, 200, 100, BLUE, "before", 0.78), T(354, 35, "gives × 3", BLUE, 13, "start", "bold"), bars(85, 100, 200, ORANGE, "after", 0.78), T(354, 85, "gives × 1.5", ORANGE, 13, "start", "bold"),
    vec(220, 118, 111, 118, GRAY, 1.6, head=7), vec(220, 118, 343, 118, GRAY, 1.6, head=7), T(227, 133, "period 300 µs, the same", GRAY, 13), T(220, 158, "output: 200 × 3 = 600 V, then 200 × 1.5 = 300 V", CC, 13, w="bold"))

fig("aephe-2024-52", 440, 165, bars(40, 200, 100, BLUE, "", 1.1, 55, "on: 200 µs", "off: 100 µs"), T(165, 75, "inductor +100 V", BLUE, 13), T(330, 75, "inductor −200 V", RED, 13),
    T(165, 100, "100 × 200 = 20 000", BLUE, 13, w="bold"), T(330, 100, "200 × 100 = 20 000", RED, 13, w="bold"), T(220, 140, "what is stored must be given back: both equal", CC, 13))

X, Y, ax = axes(50, 20, 280, 130, 0, 2.15 * pi, -1.4, 1.4, "", "")
fig("apdcl-2023-23", 440, 195, ax, poly([(X(0), Y(0)), (X(0), Y(1)), (X(pi), Y(1)), (X(pi), Y(-1)), (X(2 * pi), Y(-1)), (X(2 * pi), Y(0))], BLUE, 2.6), poly(curve(lambda t: 1.273 * s_(t), 0, 2 * pi, X, Y), RED, 2.6),
    T(X(0) - 6, Y(1) + 3, "230", BLUE, 13, "end"), T(X(pi) + 14, Y(1.05), "red: fundamental", RED, 13, "start", "bold"), T(X(pi) + 14, Y(0.72), "peak 293 V, r.m.s. 207 V", RED, 13, "start"), T(X(pi) + 14, Y(0.3), "blue: output", BLUE, 13, "start"), T(200, 185, "the sine hidden inside the square wave", CC, 13))

fig("apgcl-2023-94", 440, 150, rbox(40, 25, 40 + 15 * 23, 55, BLUE, BLUE, 0.25), T(40 + 7.5 * 23, 40, "motor torque 15 N m", BLUE, 14, w="bold"), rbox(40, 65, 40 + 7 * 23, 95, RED, RED, 0.25), T(40 + 3.5 * 23, 80, "load 7 N m", RED, 14, w="bold"),
    rbox(40 + 7 * 23, 65, 40 + 15 * 23, 95, GREEN, GREEN, 0.3), T(40 + 11 * 23, 80, "left over 8 N m", GREEN, 14, w="bold"), T(220, 128, "only the green part speeds up the shaft: J = 8 ÷ 2 = 4", CC, 13))


# ---------------- analog and digital ----------------
parts = []
for k, (h_, v_, b_) in enumerate((("4", "", "0100"), ("F", "15", "1111"), ("A", "10", "1010"), ("D", "13", "1101"))):
    cx = 68 + 101 * k
    parts += [rbox(cx - 22, 15, cx + 22, 55, BLUE, BLUE, 0.2), T(cx, 36, h_, BLUE, 22, w="bold"), T(cx + 30, 26, v_ and "= " + v_, CC, 13, "start"), vec(cx, 58, cx, 86, GRAY, 1.8)]
    parts += [[rbox(cx - 44 + 22 * j, 90, cx - 22 + 22 * j, 118, GREEN, GREEN, 0.3 if c == "1" else 0.05), T(cx - 33 + 22 * j, 104, c, CC, 15, w="bold"), T(cx - 33 + 22 * j, 132, str(8 >> j), GRAY, 12)] for j, c in enumerate(b_)]
fig("aegcl-2023-64", 440, 165, parts, T(220, 155, "place values 8, 4, 2, 1 in every group", CC, 13))

parts = []
for k, (w_, b_) in enumerate(zip((-128, 64, 32, 16, 8, 4, 2, 1), "11100101")):
    cx = 44 + 50 * k
    c = GRAY if b_ == "0" else (RED if w_ < 0 else BLUE)
    parts += [rbox(cx - 21, 40, cx + 21, 76, c, c, 0.05 if b_ == "0" else 0.25), T(cx, 58, b_, c, 18, w="bold"), T(cx, 24, str(w_).replace("-", "−"), c, 14, w="bold")]
fig("aephe-2024-26", 440, 125, parts, T(220, 105, "−128 + 64 + 32 + 4 + 1 = −27", CC, 16, w="bold"))


def nor(x, y, c=BLUE):
    """NOR gate with its output bubble ending at x+58; inputs near x+6 at y±9."""
    d = f"M{x} {y-19} Q{x+30} {y-19} {x+48} {y} Q{x+30} {y+19} {x} {y+19} Q{x+13} {y} {x} {y-19} Z"
    return [f'<path d="{d}" fill="{c}" fill-opacity="0.15" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>', circle(x + 53, y, 5, c, None, 0, 2.2)]


def tied(x, y):
    return [cline(x - 12, y - 9, x + 5, y - 9, CC, 1.8), cline(x - 12, y + 9, x + 5, y + 9, CC, 1.8), cline(x - 12, y - 9, x - 12, y + 9, CC, 1.8), dot(x - 12, y, 3)]


fig("forest-2025-74", 440, 195, nor(75, 45), tied(75, 45), cline(35, 45, 63, 45, CC, 1.8), T(24, 45, "A", CC, 16, w="bold"), nor(75, 135), tied(75, 135), cline(35, 135, 63, 135, CC, 1.8), T(24, 135, "B", CC, 16, w="bold"),
    nor(205, 90), cline(133, 45, 170, 45, CC, 1.8), cline(170, 45, 170, 81, CC, 1.8), cline(170, 81, 210, 81, CC, 1.8), cline(133, 135, 170, 135, CC, 1.8), cline(170, 135, 170, 99, CC, 1.8), cline(170, 99, 210, 99, CC, 1.8),
    nor(318, 90, ORANGE), tied(318, 90), cline(263, 90, 306, 90, CC, 1.8), cline(376, 90, 398, 90, CC, 1.8), T(412, 90, "Q", CC, 16, w="bold"),
    T(153, 30, "not A", GREEN, 13, w="bold"), T(153, 152, "not B", GREEN, 13, w="bold"), T(284, 74, "A·B", GREEN, 14, w="bold"), T(342, 125, "inverter", ORANGE, 13), T(230, 125, "NOR", BLUE, 13), T(220, 182, "NOT, NOT, then AND, then NOT = NAND", CC, 14, w="bold"))

fig("aegcl-2023-65", 440, 175, dot(35, 80, 4), dot(405, 80, 4), cline(35, 80, 90, 80, CC, 2), cline(350, 80, 405, 80, CC, 2), cline(90, 40, 90, 120, CC, 2), cline(350, 40, 350, 120, CC, 2), cline(90, 40, 195, 40, CC, 2), cline(245, 40, 350, 40, CC, 2), rbox(195, 24, 245, 56, BLUE, BLUE, 0.25), T(220, 40, "A", BLUE, 17, w="bold"),
    cline(90, 120, 130, 120, CC, 2), rbox(130, 104, 180, 136, GREEN, GREEN, 0.25), T(155, 120, "B", GREEN, 17, w="bold"), cline(180, 120, 260, 120, CC, 2), rbox(260, 104, 310, 136, GREEN, GREEN, 0.25), T(285, 120, "C", GREEN, 17, w="bold"), cline(310, 120, 350, 120, CC, 2), T(220, 162, "two roads: through A alone, or through both B and C", CC, 13))


def kmap(x, y, w, h, cols, rows, ones, clab, rlab, c=CC):
    p = [T(x - 12, y - 30, rlab, CC, 13, "end", "bold"), T(x + w * len(cols) / 2, y - 36, clab, CC, 13, w="bold")]
    for j, cl in enumerate(cols):
        p.append(T(x + w * (j + 0.5), y - 13, cl, GRAY, 13))
    for i, rl in enumerate(rows):
        p.append(T(x - 10, y + h * (i + 0.5), rl, GRAY, 13, "end"))
        for j in range(len(cols)):
            on = (i, j) in ones
            p += [poly([(x + w * j, y + h * i), (x + w * (j + 1), y + h * i), (x + w * (j + 1), y + h * (i + 1)), (x + w * j, y + h * (i + 1)), (x + w * j, y + h * i)], GRAY, 1), T(x + w * (j + 0.5), y + h * (i + 0.5), "1" if on else "0", CC if on else GRAY, 16, w="bold" if on else "normal")]
    return p


# rows AB, columns CD in Gray order: A'D = rows 00,01 with D=1 (cols 01, 11); B'C'D = col 01, rows 00 and 10
fig("gate-2004-66", 440, 250, kmap(95, 55, 46, 36, ["00", "01", "11", "10"], ["00", "01", "11", "10"], {(0, 1), (0, 2), (1, 1), (1, 2), (3, 1)}, "CD", "AB"),
    rbox(145, 59, 229, 123, BLUE, None, 0, 10, None, 2.6) , [f'<path d="M150 50 V84 Q150 88 154 88 H174 Q178 88 178 84 V50" fill="none" stroke="{ORANGE}" stroke-width="2.6"/>', f'<path d="M150 204 V170 Q150 166 154 166 H174 Q178 166 178 170 V204" fill="none" stroke="{ORANGE}" stroke-width="2.6"/>'],
    T(300, 90, "blue group of 4:", BLUE, 13, "start"), T(300, 107, "A = 0, D = 1", BLUE, 13, "start", "bold"), T(300, 150, "orange group of 2:", ORANGE, 13, "start"), T(300, 167, "B = 0, C = 0, D = 1", ORANGE, 13, "start", "bold"), T(220, 235, "top and bottom rows are neighbours", CC, 13))

fig("gate-2012-7", 440, 175, kmap(80, 55, 52, 40, ["00", "01", "11", "10"], ["0", "1"], {(0, 2), (0, 3), (1, 0), (1, 1)}, "YZ", "X"), rbox(188, 60, 284, 90, BLUE, None, 0, 12, None, 2.6), rbox(84, 100, 180, 130, ORANGE, None, 0, 12, None, 2.6),
    T(302, 68, "cells 3 and 2:", BLUE, 13, "start"), T(302, 85, "X = 0, Y = 1", BLUE, 13, "start", "bold"), T(302, 108, "cells 4 and 5:", ORANGE, 13, "start"), T(302, 125, "X = 1, Y = 0", ORANGE, 13, "start", "bold"), T(210, 160, "neither pair can grow to a group of four", CC, 13))

parts = []
xs = [55, 145, 235, 325]
for r_, (n_, x_) in enumerate(zip((8, 4, 2, 1), xs)):
    hgt = 160 / n_
    for i in range(n_):
        cy = 30 + hgt * (i + 0.5)
        parts.append(rbox(x_ - 16, cy - 8, x_ + 16, cy + 8, BLUE, BLUE, 0.25))
        if r_ < 3:
            cy2 = 30 + hgt * 2 * (i // 2 + 0.5) + (-4 if i % 2 == 0 else 4)
            parts += [cline(x_ + 16, cy, x_ + 45, cy, GRAY, 1.3), cline(x_ + 45, cy, x_ + 45, cy2, GRAY, 1.3), cline(x_ + 45, cy2, x_ + 74, cy2, GRAY, 1.3)]
        else:
            parts.append(vec(x_ + 16, cy, x_ + 60, cy, CC, 2))
    parts.append(T(x_, 208, str(n_), CC, 16, w="bold"))
    if r_ == 0:
        parts += [cline(x_ - 30, 30 + hgt * (i + 0.5) + d_, x_ - 16, 30 + hgt * (i + 0.5) + d_, GRAY, 1.3) for i in range(8) for d_ in (-4, 4)]
fig("aegcl-2023-66", 440, 235, parts, T(55, 14, "16 inputs", CC, 13), T(385, 92, "1 output", CC, 13), [T((xs[i] + xs[i + 1]) / 2, 208, "+", CC, 16) for i in range(3)], T(355, 208, "= 15", GREEN, 17, "start", "bold"))

parts = []
for i in range(4):
    parts += [T(82, 58 + 34 * i, f"{i}", CC, 15, "end", "bold"), T(112 + 44 * i, 28, f"{i}", CC, 15, w="bold")]
    for j in range(4):
        c, s__ = (GREEN, ">") if i > j else ((GRAY, "=") if i == j else (RED, "<"))
        parts += [rbox(90 + 44 * j, 42 + 34 * i, 134 + 44 * j, 76 + 34 * i, c, c, 0.25 if i > j else 0.08), T(112 + 44 * j, 59 + 34 * i, s__, c, 17, w="bold")]
fig("gate-2012-19", 440, 200, parts, T(178, 10, "B", CC, 15, w="bold"), T(52, 110, "A", CC, 15, w="bold"), T(290, 80, "A bigger: 6", GREEN, 15, "start", "bold"), T(290, 110, "equal: 4", GRAY, 15, "start", "bold"), T(290, 140, "A smaller: 6", RED, 15, "start", "bold"))


def stage(x0, top, lab, c, note):
    return [T(x0, 16, "+5 V", CC, 13), cline(x0, 25, x0, 40, CC, 2), top, cline(x0, 80, x0, 120, CC, 2), dot(x0, 100, 4), rbox(x0 - 32, 120, x0 + 32, 152, BLUE, BLUE, 0.2), T(x0, 136, "transistor", BLUE, 12), cline(x0, 152, x0, 164, CC, 2), ground(x0, 164),
            cline(x0, 100, x0 + 70, 100, CC, 2), cline(x0 + 70, 100, x0 + 70, 126, CC, 2), cline(x0 + 58, 126, x0 + 82, 126, CC, 2.4), cline(x0 + 58, 132, x0 + 82, 132, CC, 2.4), cline(x0 + 70, 132, x0 + 70, 150, CC, 2), ground(x0 + 70, 150), T(x0 + 70, 88, "wire", CC, 12), T(x0 + 25, 195, lab, c, 14, w="bold"), T(x0 + 25, 213, note, c, 13)]


fig("apgcl-2023-16", 440, 228, stage(80, resistor_v(80, 40, 80, RED), "old: resistor on top", RED, "fills slowly"), stage(295, [rbox(263, 40, 327, 74, GREEN, GREEN, 0.25), T(295, 57, "transistor", GREEN, 12), cline(295, 74, 295, 82, CC, 2)], "totem pole", GREEN, "fills and empties fast"))

parts = [cline(80, 20, 80, 180, CC, 3)]
for i in range(1, 4):
    parts += [cline(62, 180 - 40 * i, 150, 180 - 40 * i, RED, 2.4), T(158, 180 - 40 * i, f"mark {i}", RED, 13, "start")]
parts += [T(105, 160 - 40 * i, f"zone {i}", BLUE, 13, "start") for i in range(4)]
fig("forest-2025-73", 440, 205, parts, T(110, 196, "2 bits: 3 marks, 4 zones", CC, 13, w="bold"), [T(275 + 62 * j, 40, h_, GRAY, 13) for j, h_ in enumerate(("bits", "zones", "marks"))], [[T(275 + 62 * j, 66 + 26 * i, t_, CC if i != 2 else GREEN, 15, w="bold" if i == 2 else "normal") for j, t_ in enumerate(r_)] for i, r_ in enumerate((("2", "4", "3"), ("3", "8", "7"), ("4", "16", "15"), ("8", "256", "255")))], T(335, 178, "one comparator per mark", CC, 13))

fig("gate-2012-18", 440, 190, circle(50, 100, 20, CC, None, 0, 2), T(50, 100, "10 V", CC, 13, w="bold"), cline(50, 80, 50, 45, CC, 2), cline(50, 45, 85, 45, CC, 2), resistor_h(85, 155, 45, BLUE), T(120, 22, "1000 Ω", BLUE, 14, w="bold"), cline(155, 45, 215, 45, CC, 2), vec(170, 45, 196, 45, GREEN, 2.6), T(184, 25, "6.2 mA", GREEN, 13, w="bold"),
    rbox(222, 22, 392, 70, ORANGE, None, 0, 4), resistor_h(232, 292, 45, ORANGE), cline(215, 45, 232, 45, CC, 2), T(262, 84, "500 Ω", ORANGE, 14, w="bold"), cline(292, 45, 330, 45, CC, 2), cline(330, 32, 330, 58, CC, 2.4), cline(337, 38, 337, 52, CC, 3.4), T(334, 84, "0.7 V", ORANGE, 14, w="bold"), cline(337, 45, 410, 45, CC, 2), cline(410, 45, 410, 140, CC, 2), cline(410, 140, 50, 140, CC, 2), cline(50, 140, 50, 120, CC, 2),
    T(306, 112, "this is the diode", ORANGE, 13), T(220, 172, "(10 − 0.7) ÷ 1500 = 6.2 mA", CC, 15, w="bold"))

fig("aegcl-2023-68", 440, 190, circle(60, 100, 24, CC, None, 0, 2), T(60, 100, "10 V~", CC, 12), cline(60, 76, 60, 45, CC, 2), cline(60, 45, 160, 45, CC, 2), poly([(160, 33), (160, 57), (182, 45), (160, 33)], RED, 2.2), cline(182, 32, 182, 58, RED, 2.6), cline(182, 45, 290, 45, CC, 2), cline(290, 45, 290, 92, CC, 2), cline(274, 92, 306, 92, CC, 3), cline(274, 101, 306, 101, CC, 3), cline(290, 101, 290, 150, CC, 2), cline(60, 124, 60, 150, CC, 2), cline(60, 150, 390, 150, CC, 2), cline(290, 45, 390, 45, CC, 2), cline(390, 45, 390, 70, CC, 2), resistor_v(390, 70, 125, CC), cline(390, 125, 390, 150, CC, 2),
    T(105, 24, "−14.1 V", BLUE, 15, w="bold"), T(245, 24, "+14.1 V", GREEN, 15, w="bold"), T(171, 78, "blocks 28.3 V", RED, 14, w="bold"), T(262, 97, "full", GREEN, 13, "end"), T(220, 178, "the moment when the input is at its lowest", CC, 13))

fig("aegcl-2023-70", 440, 200, T(40, 50, "20 V", BLUE, 15, w="bold"), dot(65, 50, 4), cline(65, 50, 110, 50, CC, 2), resistor_h(110, 180, 50, BLUE), T(145, 26, "R: 15 V, 15 mA", BLUE, 13, w="bold"), cline(180, 50, 360, 50, CC, 2), dot(250, 50, 4),
    cline(250, 50, 250, 85, CC, 2), poly([(236, 108), (264, 108), (250, 85), (236, 108)], RED, 2.2), poly([(232, 90), (236, 85), (264, 85), (268, 80)], RED, 2.6), cline(250, 108, 250, 150, CC, 2), T(225, 100, "Zener 5 V", RED, 13, "end", "bold"), T(225, 118, "0 mA left", RED, 13, "end"),
    cline(360, 50, 360, 70, CC, 2), resistor_v(360, 70, 125, GREEN), cline(360, 125, 360, 150, CC, 2), T(378, 90, "load", GREEN, 13, "start", "bold"), T(378, 108, "15 mA", GREEN, 13, "start"), cline(65, 150, 360, 150, CC, 2), dot(65, 150, 4), T(220, 182, "worst moment: lowest input, highest load", CC, 14, w="bold"))

fig("jmapgcl-2023-75", 440, 175, T(52, 75, "emitter", CC, 14, w="bold"), T(52, 94, "100", BLUE, 17, w="bold"), hatch([(95, 60), (225, 60), (225, 110), (95, 110)], BLUE, 0.3), rbox(225, 45, 245, 125, ORANGE, ORANGE, 0.4), hatch([(245, 60), (345, 60), (345, 109), (245, 109)], GREEN, 0.3), vec(110, 85, 330, 85, CC, 2.4), T(392, 75, "collector", CC, 14, w="bold"), T(392, 94, "99", GREEN, 17, w="bold"), vec(235, 125, 235, 152, RED, 2.6), T(250, 148, "base: 1", RED, 15, "start", "bold"), T(150, 158, "β = 99 ÷ 1 = 99", CC, 15, w="bold"), T(150, 30, "α = 99 ÷ 100 = 0.99", CC, 15, w="bold"))

fig("aegcl-2023-63", 440, 150, cline(30, 75, 410, 75, CC, 2), [[tick(30 + 19 * d_, 75, ""), T(30 + 19 * d_, 50, f"{d_} dB", BLUE, 13, w="bold"), T(30 + 19 * d_, 98, r__, GREEN, 13, w="bold")] for d_, r__ in ((0, "× 1"), (6, "× 2"), (20, "× 10"))], dot(30 + 19 * 15, 75, 6, RED), T(30 + 19 * 15, 50, "15 dB", RED, 14, w="bold"), T(30 + 19 * 15, 98, "× 5.6", RED, 14, w="bold"), T(220, 132, "0.8 V × 5.6 = 4.5 V", CC, 15, w="bold"))

X, Y, ax = axes(60, 30, 310, 130, 0, 6.6, 0, 5.8, "", "gain")
fig("gate2001-q1-22", 440, 215, ax, poly([(X(0), Y(5)), (X(1), Y(5)), (X(6), Y(0))], BLUE, 2.6), poly([(X(0), Y(2)), (X(4), Y(2)), (X(6), Y(0))], RED, 3), dot(X(1), Y(5), 5, BLUE), dot(X(4), Y(2), 5, RED), T(X(1) + 10, Y(5) - 4, "alone: 10 Hz", BLUE, 13, "start", "bold"), T(X(4) + 14, Y(2) - 24, "with feedback:", RED, 13, "start", "bold"), T(X(4) + 14, Y(2) - 7, "10 kHz", RED, 13, "start", "bold"),
    T(X(0) - 6, Y(5), "10⁵", CC, 13, "end"), T(X(0) - 6, Y(2), "10²", CC, 13, "end"), [tick(X(k), Y(0), lab) for k, lab in ((1, "10"), (2, "100"), (3, "1 k"), (4, "10 k"), (5, "100 k"), (6, "1 M"))], T(X(3.3), 203, "frequency in Hz, every step is × 10", CC, 13))

k_ = 7.4
fig("gate-2011-11", 440, 180, rbox(60, 20, 60 + 30 * k_, 46, BLUE, BLUE, 0.3), T(60 + 9 * k_, 33, "low-pass: up to 30", BLUE, 13), rbox(60 + 20 * k_, 58, 400, 84, ORANGE, ORANGE, 0.3), T(60 + 34 * k_, 71, "high-pass: from 20", ORANGE, 13), rbox(60 + 20 * k_, 100, 60 + 30 * k_, 126, GREEN, GREEN, 0.5), T(60 + 32 * k_, 113, "passes both", GREEN, 14, "start", "bold"),
    vec(50, 140, 415, 140, CC, 1.6), [[cline(60 + v * k_, 20, 60 + v * k_, 140, GRAY, 1, "3 3"), tick(60 + v * k_, 140, str(v))] for v in (20, 30)], T(60, 157, "0", CC, 13), T(400, 157, "Hz", CC, 13))


# ---------------- 8085 ----------------
def cell(x, y, w, s, c=CC, op=0.08, h=30, size=14, wt="bold"):
    return [rbox(x, y, x + w, y + h, c, c, op), T(x + w / 2, y + h / 2 + 1, s, c, size, w=wt)]


rows = (("2000H", "MVI A", GRAY), ("2001H", "05H", GRAY), ("2002H", "ADD B", GREEN), ("2003H", "HLT", GRAY))
fig("forest-2025-94", 440, 185, T(300, 14, "memory", CC, 13), [[T(240, 41 + 32 * i, a__, CC, 13, "end"), cell(250, 26 + 32 * i, 100, t_, c, 0.3 if c == GREEN else 0.08)] for i, (a__, t_, c) in enumerate(rows)],
    T(85, 70, "program counter", BLUE, 13), cell(40, 82, 90, "2002H", BLUE, 0.25, 32), vec(134, 101, 184, 105, BLUE, 2.4), T(362, 73, "done", GRAY, 13, "start"), T(362, 105, "next", GREEN, 14, "start", "bold"), T(220, 172, "it moves on by 1 after every byte", CC, 13))

parts = []
pts = []
for i in range(18):
    x0 = 40 + 20 * i
    pts += [(x0, 70), (x0, 45), (x0 + 10, 45), (x0 + 10, 70)]
pts.append((400, 70))
fig("forest-2025-96", 440, 140, poly(pts, BLUE, 2.2), rbox(40, 38, 60, 77, ORANGE, ORANGE, 0.25), T(40, 24, "one T-state = 0.2 µs", ORANGE, 13, "start", "bold"), vec(220, 92, 41, 92, GRAY, 1.6, head=7), vec(220, 92, 400, 92, GRAY, 1.6, head=7), T(220, 115, "18 T-states = 18 × 0.2 = 3.6 µs", CC, 15, w="bold"))

fig("jephe-2025-96", 440, 150, T(125, 20, "byte 1", CC, 13), T(315, 20, "byte 2", CC, 13), cell(45, 32, 160, "IN or OUT", GRAY, 0.12, 36), [[cell(215 + 25 * k, 32, 25, "x", BLUE, 0.25, 36)] for k in range(8)], T(315, 86, "8 bits for the port number", BLUE, 13, w="bold"), T(220, 125, "00H to FFH = 2⁸ = 256 different devices", CC, 15, w="bold"))

parts = []
for k, (n_, m_) in enumerate((("S", "sign"), ("Z", "zero"), ("", ""), ("AC", "half carry"), ("", ""), ("P", "parity"), ("", ""), ("CY", "carry"))):
    c = BLUE if n_ else GRAY
    parts += [cell(22 + 50 * k, 40, 48, n_, c, 0.25 if n_ else 0.05, 38, 16), T(46 + 50 * k, 26, str(7 - k), GRAY, 12)]
    if m_:
        parts.append(T(46 + 50 * k, 93, m_, CC, 12))
fig("jephe-2025-99", 440, 130, parts, T(220, 118, "three places are not used", GRAY, 13))

fig("gate-2014-s3-q23", 440, 165, T(100, 16, "memory", CC, 13), T(80, 50, "2100H", CC, 13, "end"), cell(90, 34, 70, "34H", BLUE, 0.25, 32), T(80, 84, "2101H", CC, 13, "end"), cell(90, 68, 70, "12H", ORANGE, 0.25, 32),
    T(337, 16, "register pair HL", CC, 13), cell(265, 50, 70, "12H", ORANGE, 0.25, 32), cell(337, 50, 70, "34H", BLUE, 0.25, 32), T(300, 96, "H (high)", ORANGE, 13, w="bold"), T(372, 34, "L (low)", BLUE, 13, w="bold"),
    vec(166, 86, 260, 70, ORANGE, 2.2), poly([(166, 50), (240, 50), (240, 34), (320, 34)], BLUE, 2.2), vec(320, 34, 340, 48, BLUE, 2.2), T(220, 145, "low address to low register: HL = 1234H", CC, 14, w="bold"))

fig("forest-2025-95", 440, 175, T(95, 18, "register pair HL", CC, 13), cell(60, 34, 70, "L", BLUE, 0.25, 32), cell(60, 80, 70, "H", ORANGE, 0.25, 32), T(320, 18, "stack in memory", CC, 13), cell(280, 34, 80, "top", BLUE, 0.25, 32), cell(280, 80, 80, "next", ORANGE, 0.25, 32), T(370, 50, "SP", BLUE, 13, "start", "bold"), T(370, 96, "SP + 1", ORANGE, 13, "start", "bold"),
    [[vec(205, yy, 136, yy, c, 2.4), vec(205, yy, 274, yy, c, 2.4)] for yy, c in ((50, BLUE), (96, ORANGE))], T(220, 145, "both sides change places, SP stays where it is", CC, 13))

fig("forest-2025-97", 440, 190, [[T(x__, 45, a__, CC, 20, w="bold"), T(x__, 80, b__, CC, 20, w="bold"), T(x__, 125, r__, c, 22, w="bold")] for x__, a__, b__, r__, c in ((90, "2", "6", "9", BLUE), (140, "E", "C", "A", GREEN))], T(55, 80, "+", CC, 20), cline(45, 100, 165, 100, CC, 2), T(90, 18, "1", RED, 16, w="bold"), vec(133, 26, 102, 18, RED, 2), T(185, 25, "AC = 1", RED, 15, "start", "bold"),
    T(185, 62, "14 + 12 = 26 = 16 + 10", GREEN, 13, "start"), T(185, 82, "write A, carry 1", GREEN, 13, "start"), T(185, 125, "9A = 1001 1010", CC, 15, "start", "bold"), T(220, 168, "four 1s, an even number, so P = 1", CC, 14, w="bold"))

fig("gate-2009-25", 440, 170, T(120, 40, "1", RED, 22, w="bold"), T(150, 40, "0", CC, 22, w="bold"), T(180, 40, "0", CC, 22, w="bold"), T(85, 76, "−", CC, 22), T(150, 76, "F", CC, 22, w="bold"), T(180, 76, "0", CC, 22, w="bold"), cline(75, 96, 200, 96, CC, 2), T(150, 120, "1", GREEN, 22, w="bold"), T(180, 120, "0", GREEN, 22, w="bold"),
    T(225, 40, "borrowed: CY = 1", RED, 14, "start", "bold"), T(225, 76, "256 − 240 = 16", CC, 14, "start"), T(225, 120, "A = 10H", GREEN, 15, "start", "bold"), T(220, 155, "there is always a 1 waiting in front", CC, 13))

parts = []
for i, (n_, a__, c) in enumerate((("TRAP", "0024H", GREEN), ("RST 7.5", "003CH", GREEN), ("RST 6.5", "0034H", GREEN), ("RST 5.5", "002CH", GREEN), ("INTR", "?", RED))):
    yy = 15 + 34 * i
    parts += [cell(40, yy, 90, n_, c, 0.25, 28), vec(136, yy + 14, 210, yy + 14, c, 2.2), cell(216, yy, 90, a__, c, 0.15, 28)]
fig("forest-2025-99", 440, 205, parts, T(318, 80, "the way is fixed", GREEN, 13, "start"), T(318, 158, "must ask", RED, 13, "start"), T(318, 174, "the device", RED, 13, "start"), T(170, 195, "highest priority on top, lowest at the bottom", CC, 13))


# ---------------- power systems ----------------
def chain(y, items, h=44):
    """Boxes joined by arrows: items = [(x, w, line1, line2, colour)]."""
    p = []
    for k, (x_, w_, a_, b_, c) in enumerate(items):
        p += [rbox(x_, y, x_ + w_, y + h, c, c, 0.2, 6), T(x_ + w_ / 2, y + (h / 2 if not b_ else h / 2 - 9), a_, c, 13), T(x_ + w_ / 2, y + h / 2 + 10, b_, c, 14, w="bold") if b_ else ""]
        if k:
            px, pw = items[k - 1][:2]
            p.append(vec(px + pw + 3, y + h / 2, x_ - 3, y + h / 2, GRAY, 2.2, head=8))
    return p


fig("aephe-2024-79", 440, 150, chain(25, [(15, 95, "fault in line", "2000 A", RED), (150, 90, "CT 400/5", "÷ 80", GRAY), (280, 145, "current in the relay", "25 A", BLUE)]), T(352, 100, "setting 50% of 5 A = 2.5 A", GREEN, 13), T(150, 100, "PSM =", CC, 16, "end", "bold"), T(160, 100, "25 ÷ 2.5 = 10", ORANGE, 16, "start", "bold"), T(220, 135, "ten times above the setting: a big fault", CC, 13))

X, Y, ax = axes(50, 25, 330, 120, 1, 20, 0, 12, "", "time (s)")
idmt = lambda m: 0.14 / (m ** 0.02 - 1)
fig("gate-2000-1-14", 440, 205, ax, poly(curve(idmt, 1.84, 20, X, Y, 150), BLUE, 3), cline(X(10), Y(0), X(10), Y(idmt(10)), GRAY, 1.1, "3 3"), T(X(4.2), Y(8.2), "inverse: more current, faster", BLUE, 13, "start"), T(X(10.5), Y(4.6), "nearly flat: iron saturated", ORANGE, 13, "start", "bold"),
    [tick(X(k), Y(0), str(k)) for k in (1, 5, 10, 15, 20)], T(X(1) - 8, Y(3), "3", CC, 13, "end"), cline(X(1), Y(2.97), X(10), Y(2.97), GRAY, 1.1, "3 3"), T(220, 192, "current, as a multiple of the setting (PSM)", CC, 13))

cx, cy = 95, 135
a1, a2 = pol(cx, cy, 100, 90), pol(cx, cy, 100, 60)
fig("jmapgcl-2023-52", 440, 185, vec(cx, cy, *a1, BLUE, 2.6), vec(cx, cy, *a2, GREEN, 2.6), vec(*a1, *a2, RED, 2.2), T(a1[0] - 8, a1[1] + 25, "star side", BLUE, 13, "end"), T(a2[0] - 6, a2[1] + 40, "delta side", GREEN, 13, "start"), T(152, 30, "difference 52%", RED, 13, "start", "bold"), T(cx + 13, cy - 62, "30°", CC, 13),
    [[rbox(265, y_, 335, y_ + 34, c, c, 0.2, 5), T(300, y_ + 17, s1, c, 14, w="bold"), vec(339, y_ + 17, 361, y_ + 17, GRAY, 2, head=7), rbox(365, y_, 435, y_ + 34, c2, c2, 0.2, 5), T(400, y_ + 17, s2, c2, 14, w="bold")] for y_, s1, s2, c, c2 in ((75, "star", "delta", BLUE, ORANGE), (118, "delta", "star", GREEN, ORANGE))], T(300, 62, "winding", CC, 13), T(400, 62, "its CTs", CC, 13), T(350, 172, "always the opposite", ORANGE, 13, w="bold"), T(95, 165, "same size, 30° apart", CC, 13))

cx, cy, R_ = 330, 95, 62
pa, pb = pol(cx, cy, R_, 240), pol(cx, cy, R_, 120)
fig("apgcl-2023-45", 440, 205, [[cline(40, yy, 210, yy, c, 2.4), T(28, yy, lab, c, 15, w="bold")] for yy, lab, c in ((40, "R", GRAY), (85, "Y", RED), (130, "B", RED))], vec(70, 85, 110, 85, RED, 3), vec(110, 130, 70, 130, RED, 3), T(90, 68, "fault current", RED, 13), T(90, 113, "comes back", RED, 13), poly([(210, 85), (200, 100), (216, 112), (206, 130)], ORANGE, 2.6), cline(210, 85, 210, 85, RED, 2), T(180, 108, "fault", ORANGE, 13), T(120, 24, "no current", GRAY, 13),
    vec(cx, cy, *pa, BLUE, 2.4), vec(cx, cy, *pb, BLUE, 2.4), cline(*pa, *pb, RED, 3), T(pa[0] - 8, cy, "√3", RED, 16, "end", "bold"), T(cx - 4, cy - 42, "1", BLUE, 15, w="bold"), T(cx - 4, cy + 44, "1", BLUE, 15, w="bold"), T(cx + 8, cy, "120° apart", CC, 13, "start"), T(220, 185, "I₂ = 1 A means a fault current of √3 = 1.732 A", CC, 14, w="bold"))

fig("jmaegcl-2023-69", 440, 190, cline(20, 40, 420, 40, CC, 3), T(220, 22, "feeder, many kilometres", CC, 13), [[circle(x_, 40, 11, ORANGE, None, 0, 2.4), T(x_, 20, "CT", ORANGE, 13, w="bold"), cline(x_, 51, x_, 82, ORANGE, 2), rbox(x_ - 42, 82, x_ + 42, 118, BLUE, BLUE, 0.2, 5), T(x_, 100, "relay", BLUE, 14, w="bold")] for x_ in (75, 365)], cline(117, 92, 323, 92, GREEN, 2), cline(117, 108, 323, 108, GREEN, 2), T(220, 76, "two pilot wires", GREEN, 13, w="bold"),
    T(220, 145, "healthy: the two voltages cancel, no pilot current", CC, 13), T(220, 168, "fault inside: a current flows, both relays trip", RED, 13, w="bold"))


def bar(x_, base, h_, w_, c, top="", bot=""):
    return [rbox(x_, base - h_, x_ + w_, base, c, c, 0.3), T(x_ + w_ / 2, base - h_ - 12, top, c, 14, w="bold"), T(x_ + w_ / 2, base + 14, bot, CC, 13)]


fig("aephe-2024-95", 440, 200, bar(45, 145, 90, 55, RED, "₹ 30", "unit 1"), bar(120, 145, 60, 55, BLUE, "₹ 20", "unit 2"), T(110, 20, "price of the next MW", CC, 13), vec(195, 100, 245, 100, GRAY, 2.6), T(220, 82, "move 1 MW", GREEN, 13), T(220, 118, "again, again", GREEN, 13), bar(270, 145, 75, 55, GREEN, "₹ 25", "unit 1"), bar(345, 145, 75, 55, GREEN, "₹ 25", "unit 2"), T(335, 20, "equal: nothing more to save", CC, 13), T(220, 188, "stop when both prices are the same", CC, 14, w="bold"))

X, Y, ax = axes(50, 25, 300, 120, 0, 60, 0, 1.15, "", "cost per hour")
f_ = lambda p: 0.12 + 0.006 * p + 0.00015 * p * p
s50 = 0.006 + 0.015
fig("forest-2025-61", 440, 200, ax, poly(curve(f_, 0, 60, X, Y), BLUE, 2.8), cline(X(28), Y(f_(50) - 22 * s50), X(60), Y(f_(50) + 10 * s50), RED, 2.2), dot(X(50), Y(f_(50)), 5, RED), cline(X(50), Y(0), X(50), Y(f_(50)), GRAY, 1.1, "3 3"), T(X(47), Y(f_(50)) - 14, "slope = 55", RED, 15, "end", "bold"), tick(X(50), Y(0), "50 MW"), T(X(0) + 8, Y(0.36), "225 at no load", GRAY, 13, "start"), T(200, 190, "slope = price of the next megawatt", CC, 13))

X, Y, ax = axes(50, 25, 320, 130, 0, 160, 10, 46, "", "₹ per MWh")
fig("apgcl-2023-43", 440, 205, ax, poly([(X(0), Y(20)), (X(160), Y(36))], BLUE, 2.8), poly([(X(0), Y(16)), (X(140), Y(44))], RED, 2.8), cline(X(0), Y(32), X(160), Y(32), GREEN, 2, "6 4"), T(X(0) - 6, Y(32), "32", GREEN, 14, "end", "bold"), [[dot(X(p), Y(32), 5, c), cline(X(p), Y(32), X(p), Y(10), GRAY, 1.1, "3 3"), tick(X(p), Y(10), lab)] for p, c, lab in ((80, RED, "80"), (120, BLUE, "120"))], T(X(100), Y(40), "unit 2", RED, 14, "end", "bold"), T(X(140), Y(28.5) + 6, "unit 1", BLUE, 14, w="bold"), T(X(0) - 6, Y(20), "20", BLUE, 13, "end"), T(X(0) - 6, Y(15.5), "16", RED, 13, "end"), T(210, 195, "80 + 120 = 200 MW, both at the same price", CC, 13))

X, Y, ax = axes(50, 25, 320, 125, 0, 240, 0, 1.2, "", "price of next MW")
fig("gate2005-q61", 440, 200, ax, poly([(X(0), Y(0.2)), (X(240), Y(1.04))], BLUE, 2.8), poly([(X(0), Y(0.2)), (X(142), Y(1.194))], RED, 2.8), cline(X(0), Y(0.9), X(240), Y(0.9), GREEN, 2, "6 4"), [[dot(X(p), Y(0.9), 5, c), cline(X(p), Y(0.9), X(p), Y(0), GRAY, 1.1, "3 3"), tick(X(p), Y(0), lab)] for p, c, lab in ((100, RED, "100"), (200, BLUE, "200"))], T(X(146), Y(1.17), "unit 2: twice as steep", RED, 13, "start"), T(X(160), Y(0.6), "unit 1", BLUE, 14, "start", "bold"), T(X(0) - 6, Y(0.2), "b", CC, 14, "end"), T(210, 190, "same start, same height: 200 and 100 MW", CC, 13))

fig("aephe-2024-94", 440, 165, [[rbox(150, y_ - 13, 150 + v_ * 44, y_ + 13, c, c, 0.3), T(142, y_, lab, c, 13, "end"), T(158 + v_ * 44, y_, vv, c, 14, "start", "bold")] for y_, v_, lab, vv, c in ((25, 2.5, "plant 1 alone", "+2.5 MW", BLUE), (60, 4, "plant 2 alone", "+4.0 MW", BLUE), (95, 2, "shared line", "−2.0 MW", RED))], cline(60, 116, 400, 116, CC, 1.4), T(220, 140, "loss = 2.5 + 4.0 − 2.0 = 4.5 MW", CC, 16, w="bold"))

fig("aephe-2024-91", 440, 165, circle(55, 65, 24, BLUE, BLUE, 0.15, 2.2), T(55, 65, "1", BLUE, 17, w="bold"), cline(79, 65, 115, 65, CC, 2), resistor_h(115, 215, 65, RED), cline(215, 65, 290, 65, CC, 2), vec(230, 65, 272, 65, BLUE, 2.8), cline(290, 30, 290, 105, CC, 5), circle(335, 40, 24, GREEN, GREEN, 0.15, 2.2), T(335, 40, "2", GREEN, 17, w="bold"), cline(290, 40, 311, 40, CC, 2), vec(290, 92, 350, 92, CC, 2.4), T(358, 92, "load", CC, 14, "start", "bold"),
    T(165, 38, "the line: loss here", RED, 13, w="bold"), T(165, 95, "only P₁ passes", BLUE, 13), T(55, 105, "plant 1", BLUE, 13), T(366, 34, "plant 2,", GREEN, 13, "start"), T(366, 50, "at the load", GREEN, 13, "start"), T(220, 145, "loss = B₁₁P₁², nothing with P₂", CC, 15, w="bold"))


def wires(x_, y_, gap, n_, lab, c):
    return [circle(x_, y_, 9, CC, ORANGE, 0.5, 2), circle(x_ + gap, y_, 9, CC, ORANGE, 0.5, 2), [vec(x_ + gap * (k + 1) / (n_ + 1), y_ + 24, x_ + gap * (k + 1) / (n_ + 1), y_ - 24, c, 2.2, head=7) for k in range(n_)], T(x_ + gap / 2, y_ + 44, lab, c, 13, w="bold")]


fig("uto-2025-30", 440, 145, wires(40, 45, 95, 4, "close: little flux", BLUE), wires(225, 45, 180, 7, "wide apart: more flux", RED), T(220, 128, "the two wires are the edges of a net for flux", CC, 13))

X, Y, ax = axes(50, 25, 320, 120, 0, 2.4, 0, 8, "", "L")
fg = lambda d_: 6.24 + math.log(max(d_, 1e-3))
fig("gate2002-q1-15", 440, 200, ax, poly(curve(fg, 0.01, 2.4, X, Y, 200), BLUE, 2.8), poly([(X(0), Y(0)), (X(1.25), Y(7.8))], GRAY, 1.6, "5 4"), [[cline(X(d_), Y(0), X(d_), Y(fg(d_)), GRAY, 1.1, "3 3"), dot(X(d_), Y(fg(d_)), 5, RED), tick(X(d_), Y(0), f"{d_} m"), T(X(d_) + (8 if d_ == 1 else 0), Y(fg(d_)) + (18 if d_ == 1 else -14), v_, RED, 14, "start" if d_ == 1 else "middle", "bold")] for d_, v_ in ((1, "6.24"), (2, "6.93"))], T(X(1.12), Y(7.9), "if L followed D", GRAY, 13, "end"), T(210, 190, "spacing between the wires: + 100% gives L + 11%", CC, 13))

fig("apgcl-2023-98", 440, 152, cline(40, 45, 360, 45, ORANGE, 5), cline(40, 105, 360, 105, ORANGE, 5), cline(40, 45, 40, 105, CC, 2), cline(360, 45, 360, 105, CC, 2), vec(150, 30, 210, 30, BLUE, 2.4), vec(210, 122, 150, 122, BLUE, 2.4), T(180, 14, "goes out: 11.9 mH", BLUE, 13), T(180, 139, "comes back: 11.9 mH", BLUE, 13), vec(255, 75, 255, 50, GRAY, 1.6, head=7), vec(255, 75, 255, 100, GRAY, 1.6, head=7), T(264, 75, "1.5 m", CC, 13, "start"), T(372, 75, "10 km", CC, 13, "start"), T(120, 75, "loop: 23.8 mH", GREEN, 15, w="bold"))

fig("aephe-2024-97", 440, 190, [[circle(x_, 80, 42, ORANGE, ORANGE, 0.2, 2.4)] for x_ in (115, 325)], [circle(115, 80, r_, BLUE, None, 0, 1.8) for r_ in (14, 27, 58)], [vec(*pol(325, 80, 42, a_), *pol(325, 80, 66, a_), RED, 2, head=7) for a_ in range(0, 360, 45)], [T(*pol(325, 80, 34, a_ + 22), "+", RED, 14, w="bold") for a_ in range(0, 360, 45)], T(325, 80, "empty", GRAY, 13), T(115, 160, "magnetic flux: inside too", BLUE, 13, w="bold"), T(325, 160, "charge: on the surface only", RED, 13, w="bold"), T(115, 178, "use 0.7788 r", BLUE, 13), T(325, 178, "use the real r", RED, 13))

fig("jmapgcl-2023-70", 440, 190, cline(40, 40, 400, 40, CC, 3), [[cline(x_, 40, x_, 80, CC, 2), cline(x_ - 14, 80, x_ + 14, 80, BLUE, 3), cline(x_ - 14, 88, x_ + 14, 88, BLUE, 3), cline(x_, 88, x_, 122, CC, 2), ground(x_, 122), T(x_ + 24, 85, "2000 Ω", BLUE, 14, "start", "bold"), T(x_, 22, "100 km", CC, 13)] for x_ in (120, 290)], T(220, 172, "2000 Ω and 2000 Ω in parallel = 1000 Ω", CC, 15, w="bold"))

fig("jephe-2025-74", 440, 165, circle(50, 85, 22, CC, None, 0, 2), T(50, 85, "~", CC, 22), cline(50, 63, 50, 35, CC, 4), cline(50, 35, 150, 35, CC, 4), cline(150, 35, 235, 35, RED, 1.8), dot(150, 35, 5), dot(235, 35, 5), cline(235, 35, 370, 35, CC, 4), cline(370, 35, 370, 65, CC, 4), rbox(340, 65, 400, 105, BLUE, BLUE, 0.2, 5), T(370, 85, "motor", BLUE, 13), cline(370, 105, 370, 135, CC, 4), cline(370, 135, 50, 135, CC, 4), cline(50, 135, 50, 107, CC, 4),
    T(192, 17, "fuse: thin, more R", RED, 13, w="bold"), T(192, 57, "heat = I²R, melts first", RED, 13), T(200, 88, "the same current flows everywhere", CC, 13), T(200, 158, "thick copper stays cool", CC, 13))

fig("jmaegcl-2023-q65", 440, 165, cline(20, 75, 75, 75, CC, 5), cline(365, 75, 420, 75, CC, 5), rbox(75, 40, 110, 110, GRAY, GRAY, 0.5, 4), rbox(330, 40, 365, 110, GRAY, GRAY, 0.5, 4), rbox(110, 45, 330, 105, ORANGE, ORANGE, 0.18, 0), [dot(120 + 14 * i + (7 if j % 2 else 0), 55 + 10 * j, 1.8, ORANGE) for i in range(15) for j in (0, 1, 3, 4)], poly([(110, 75), (165, 75), (172, 71), (179, 79), (186, 75), (255, 75), (262, 71), (269, 79), (276, 75), (330, 75)], BLUE, 3), T(92, 25, "metal cap", GRAY, 13, w="bold"), T(348, 25, "metal cap", GRAY, 13, w="bold"), T(220, 25, "ceramic body", ORANGE, 13, w="bold"), T(150, 132, "silver element", BLUE, 13, w="bold"), T(290, 132, "quartz sand", ORANGE, 13, w="bold"), T(220, 155, "the sand melts to glass and kills the arc", CC, 13))

fig("uto-2025-47", 440, 175, rbox(20, 15, 210, 120, ORANGE, ORANGE, 0.08, 8), rbox(230, 15, 420, 120, BLUE, BLUE, 0.08, 8), T(115, 32, "overload", ORANGE, 14, w="bold"), T(325, 32, "short circuit", BLUE, 14, w="bold"), cline(60, 95, 60, 105, CC, 2), cline(60, 90, 160, 90, GRAY, 5), poly([(60, 84), (110, 80), (160, 62)], ORANGE, 5), T(105, 58, "strip bends", ORANGE, 13), coil_h(270, 350, 75, 5, BLUE), cline(250, 75, 270, 75, BLUE, 2.4), cline(350, 75, 372, 75, BLUE, 2.4), rbox(285, 82, 335, 92, GRAY, GRAY, 0.5), vec(345, 87, 385, 87, BLUE, 2.4), T(325, 52, "coil pulls", BLUE, 13), T(115, 138, "slow: minutes", ORANGE, 14, w="bold"), T(325, 138, "at once: 10 ms", BLUE, 14, w="bold"), T(220, 163, "both push the same latch", CC, 13))

fig("jmapgcl-2023-65", 440, 185, circle(150, 75, 48, BLUE, None, 0, 10), cline(30, 62, 330, 62, RED, 3), cline(30, 88, 330, 88, CC, 3), vec(40, 62, 80, 62, RED, 3), vec(300, 88, 262, 88, CC, 3), rbox(330, 50, 400, 100, GRAY, GRAY, 0.2, 5), T(365, 75, "load", CC, 14, w="bold"), T(60, 44, "10 A out", RED, 13, w="bold"), T(250, 106, "9.97 A back", CC, 13, w="bold"), T(150, 12, "iron ring", BLUE, 13, w="bold"), vec(285, 62, 285, 30, ORANGE, 2.2), T(293, 32, "30 mA to earth", ORANGE, 13, "start"), T(220, 150, "it trips on the difference, not on the size", CC, 14, w="bold"), T(220, 172, "100 A out and 100 A back: difference 0, no trip", CC, 13))

fig("jephe-2025-78", 440, 170, cline(20, 50, 80, 50, CC, 3), rbox(80, 25, 170, 75, BLUE, BLUE, 0.2, 5), T(125, 50, "breaker", BLUE, 14, w="bold"), cline(170, 50, 270, 50, CC, 3), dot(270, 50, 5), cline(270, 50, 322, 18, CC, 3.4), dot(340, 50, 5), cline(340, 50, 420, 50, CC, 3), T(305, 74, "isolator", ORANGE, 14, w="bold"), T(125, 98, "kills the arc", GREEN, 13), T(125, 116, "gap is hidden", RED, 13), T(305, 98, "cannot kill an arc", RED, 13), T(305, 116, "gap can be seen", GREEN, 13), T(220, 150, "so the breaker opens first, the isolator without current", CC, 13))

tl = ((30, "fault", "begins"), (135, "trip coil", "gets current"), (260, "contacts", "part"), (390, "arc", "is out"))
fig("gate-2003-15", 440, 190, cline(30, 65, 390, 65, CC, 2.4), [[dot(x_, 65, 6, RED if k in (0,) else BLUE), T(x_, 28, a_, CC, 13), T(x_, 44, b_, CC, 13)] for k, (x_, a_, b_) in enumerate(tl)], T(82, 84, "relay", GRAY, 13), T(197, 84, "opening", BLUE, 13), T(325, 84, "arcing", ORANGE, 13),
    vec(262, 112, 136, 112, GREEN, 2.4, head=8), vec(262, 112, 389, 112, GREEN, 2.4, head=8), T(262, 130, "interrupting time of the breaker", GREEN, 14, w="bold"), vec(210, 155, 31, 155, RED, 2, head=8), vec(210, 155, 389, 155, RED, 2, head=8), T(210, 173, "fault clearing time", RED, 13))

fig("jmapgcl-2023-54", 440, 175, rbox(25, 60, 65, 78, CC, GRAY, 0.4), rbox(145, 60, 185, 78, CC, GRAY, 0.4), poly([(65, 69), (80, 62), (95, 74), (112, 62), (128, 74), (145, 69)], RED, 4), T(105, 100, "one hot arc", RED, 13, w="bold"), vec(200, 69, 235, 69, GRAY, 2.4), rbox(250, 100, 280, 118, CC, GRAY, 0.4), rbox(395, 100, 425, 118, CC, GRAY, 0.4), [cline(290 + 16 * k, 25, 290 + 16 * k, 85, BLUE, 3) for k in range(7)], [cline(293 + 16 * k, 45 + 4 * (k % 2), 303 + 16 * k, 45 + 4 * ((k + 1) % 2), RED, 3) for k in range(6)], poly([(280, 105), (284, 75), (287, 47)], RED, 3), poly([(389, 47), (392, 75), (395, 105)], RED, 3), T(338, 12, "metal plates", BLUE, 13, w="bold"), T(338, 140, "many short, cool arcs", GREEN, 13, w="bold"), T(220, 165, "longer, colder and split: more resistance", CC, 13))

X, Y, ax = axes(50, 25, 330, 120, 0, 4 * pi, 0, 2.15, "", "voltage across the contacts")
fig("gate1995-q2-14", 440, 190, ax, poly(curve(lambda t: 1 - math.cos(t), 0, 4 * pi, X, Y, 200), RED, 2.2), poly(curve(lambda t: 1 - (1 + t) * math.exp(-t), 0, 4 * pi, X, Y, 150), GREEN, 3), cline(X(0), Y(1), X(4 * pi), Y(1), GRAY, 1.1, "4 4"), T(X(1.95 * pi), Y(1.7), "no resistor:", RED, 13), T(X(1.95 * pi), Y(1.45), "swings", RED, 13), T(X(4 * pi) + 4, Y(1), "5000 Ω", GREEN, 13, "start", "bold"), T(210, 178, "the right resistor just stops the swing", CC, 13))

fig("forest-2025-60", 440, 170, [[T(x_, 18, t1, c, 14, w="bold"), poly([(x_ - w_, 40), (x_ - w_ + 8, 40 + h_), (x_ + w_ - 8, 40 + h_), (x_ + w_, 40), (x_ - w_, 40)], c, 2.4), hatch([(x_ - w_ + 1, 46), (x_ - w_ + 8, 40 + h_), (x_ + w_ - 8, 40 + h_), (x_ + w_ - 1, 46)], c, 0.35), T(x_, 40 + h_ + 16, t2, CC, 13)] for x_, w_, h_, t1, t2, c in ((75, 16, 22, "air", "weight 29", GRAY), (210, 40, 62, "SF₆", "weight 146", BLUE))], vec(290, 60, 410, 60, GREEN, 3), vec(290, 80, 410, 80, GREEN, 3), T(350, 38, "flows easily", GREEN, 14, w="bold"), T(350, 102, "low viscosity", CC, 13), T(220, 155, "big bucket and quick hands: much heat goes away", CC, 13))

ring = lambda n, r_, a0=0: [pol(110, 95, r_, a0 + 360 * k / n) for k in range(n)]
hexl = []
for q_ in range(-2, 3):
    for r__ in range(-2, 3):
        if abs(q_ + r__) <= 2:
            hexl.append((max(abs(q_), abs(r__), abs(q_ + r__)), 110 + 34 * (q_ + r__ / 2), 95 + 34 * r__ * math.sqrt(3) / 2))
fig("jmapgcl-2023-51", 440, 190, [circle(x_, y_, 16.4, c, c, 0.35, 2) for l_, x_, y_ in hexl for c in ((ORANGE, GREEN, BLUE)[l_],)], T(235, 50, "centre: 1", ORANGE, 15, "start", "bold"), T(235, 78, "second layer: 6", GREEN, 15, "start", "bold"), T(235, 106, "third layer: 12", BLUE, 15, "start", "bold"), T(235, 138, "1 + 6 + 12 = 19", CC, 15, "start", "bold"))

par = lambda x0, x1, y0, sag: [(x0 + (x1 - x0) * k / 40, y0 + 4 * sag * (k / 40) * (1 - k / 40)) for k in range(41)]
fig("forest-2025-55", 440, 175, [cline(x_, 25, x_, 150, CC, 3) for x_ in (25, 135, 185, 405)], poly(par(25, 135, 30, 22), BLUE, 2.8), poly(par(185, 405, 30, 88), RED, 2.8), cline(25, 30, 135, 30, GRAY, 1.1, "4 3"), cline(185, 30, 405, 30, GRAY, 1.1, "4 3"), T(80, 70, "sag 1", BLUE, 14, w="bold"), vec(295, 60, 295, 32, RED, 1.8, head=7), vec(295, 60, 295, 117, RED, 1.8, head=7), T(303, 75, "sag 4", RED, 14, "start", "bold"), T(80, 166, "span 1", CC, 13), T(295, 166, "span 2", CC, 13))

X, Y, ax = axes(50, 25, 330, 120, 0, 80, 0, 1.15, "", "voltage")
imp = lambda t: 1.037 * (math.exp(-t / 68.2) - math.exp(-t / 0.405))
fig("eiped-2024-62", 440, 200, ax, poly([(X(0.05 * k), Y(max(0, imp(0.05 * k)))) for k in range(0, 80)] + curve(imp, 4, 80, X, Y, 80), RED, 2.8), cline(X(0), Y(0.5), X(50), Y(0.5), GRAY, 1.1, "4 3"), cline(X(50), Y(0.5), X(50), Y(0), GRAY, 1.1, "4 3"), tick(X(50), Y(0), "50 µs"), T(X(0) - 6, Y(1), "100%", CC, 12, "end"), T(X(0) - 6, Y(0.5), "50%", CC, 12, "end"), T(X(6), Y(1.02), "peak after only 1.2 µs", RED, 13, "start", "bold"), T(X(54), Y(0.62), "half after 50 µs", CC, 13), T(210, 188, "one short blow, not a 50 Hz wave", CC, 13))

fig("uto-2025-69", 440, 180, [[circle(x_, 80, 34, ORANGE, ORANGE, 0.25, 2.4), [vec(*pol(x_, 80, 34, a_), *pol(x_, 80, 58, a_), GRAY, 1.6, head=6) for a_ in rng]] for x_, rng in ((110, range(0, 360, 45)), (320, (0, 45, 90, 135, 180, 225, 315)))], f'<path d="M311 112 Q313 126 320 134 Q327 126 329 112 Z" fill="{BLUE}" fill-opacity="0.5" stroke="{BLUE}" stroke-width="1.8"/>', [vec(*pol(320, 128, 7, a_), *pol(320, 128, 27, a_), RED, 2.2, head=6) for a_ in (240, 270, 300)], T(350, 138, "strong field", RED, 13, "start", "bold"), T(110, 168, "dry: even field", CC, 13), T(320, 170, "wet: a drop makes a point", BLUE, 13))

# compact versions of lesson figures, with text that stays readable on a phone
fig("jmapgcl-2023-32", 440, 195, cline(25, 15, 25, 100, CC, 5), T(12, 113, "live bus", CC, 13, "start"), cline(25, 55, 85, 55, CC, 3), dot(85, 55, 4), cline(85, 55, 122, 30, CC, 3), dot(130, 55, 4), cline(130, 55, 180, 55, CC, 3), rbox(180, 35, 250, 75, RED, RED, 0.2, 5), T(215, 55, "breaker", RED, 14, w="bold"), cline(250, 55, 415, 55, CC, 3), T(415, 38, "line", CC, 13), cline(350, 55, 350, 75, CC, 3), dot(350, 75, 4), cline(350, 75, 372, 100, CC, 3), dot(350, 112, 4), cline(350, 112, 350, 120, CC, 3), ground(350, 120),
    T(108, 82, "isolator", BLUE, 14, w="bold"), T(382, 100, "earth", GREEN, 14, "start", "bold"), [[circle(x_, y_, 12, c, c, 0.2, 2), T(x_, y_ + 1, n_, c, 14, w="bold")] for x_, y_, n_, c in ((215, 17, "1", RED), (108, 14, "2", BLUE), (400, 78, "3", GREEN))], T(200, 160, "1 stops the current, 2 makes a gap you can see,", CC, 13), T(200, 178, "3 drains the charge", CC, 13))

fig("apgcl-2023-49", 440, 165, cline(60, 65, 420, 65, CC, 2.6), circle(40, 65, 20, CC, None, 0, 2.2), T(40, 65, "G", CC, 15, w="bold"), circle(172, 65, 13, CC, None, 0, 2.2), circle(190, 65, 13, CC, None, 0, 2.2), cline(300, 35, 300, 95, CC, 5), [rbox(x_ - 9, 56, x_ + 9, 74, CC, GRAY, 0.6) for x_ in (110, 245, 355)],
    [rbox(a_, y_, b_, 130 - y_, c, None, 0, 10, "7 5", 2.2) for a_, b_, y_, c in ((8, 130, 18, RED), (90, 265, 10, BLUE), (225, 375, 18, GREEN), (335, 435, 10, PURPLE))], [T(x_, 135, s_1, c, 13, w="bold") for x_, s_1, c in ((60, "generator", RED), (180, "transformer", BLUE), (298, "bus", GREEN), (400, "line", PURPLE))], T(220, 156, "zones overlap at every breaker (grey squares)", CC, 13))

fig("forest-2025-52", 440, 205, [circle(115 + 38 * a_, 100 + 38 * b_, 19, ORANGE, ORANGE, 0.22, 2) for a_, b_ in ((0, 0), (2 * .5, 0), (-1, 0), (.5, math.sqrt(3) / 2), (-.5, math.sqrt(3) / 2), (.5, -math.sqrt(3) / 2), (-.5, -math.sqrt(3) / 2))], cline(153, 100, 77, 100, RED, 3), cline(153, 100, 115 - 19, 100 - 38 * math.sqrt(3) / 2, BLUE, 3), cline(153, 100, 115 + 19, 100 + 38 * math.sqrt(3) / 2, GREEN, 3), dot(153, 100, 5),
    T(205, 45, "from one outer strand:", CC, 13, "start"), T(205, 72, "neighbour: 2r", GREEN, 14, "start", "bold"), T(205, 97, "next but one: 2√3 r", BLUE, 14, "start", "bold"), T(205, 122, "opposite: 4r", RED, 14, "start", "bold"), T(205, 147, "itself: 0.7788 r", ORANGE, 14, "start", "bold"), T(220, 190, "the average of all 49 distances: 2.177 r", CC, 14, w="bold"))

cx, cy, R_ = 120, 100, 72
fig("gate-1997-1-22", 440, 235, vec(40, 170, 405, 170, CC, 1.6, head=8), vec(98, 185, 98, 12, CC, 1.6, head=8), T(412, 170, "R", CC, 15, "start", i=True), T(84, 16, "X", CC, 15, i=True), circle(cx, cy, R_, RED, None, 0, 2.4), cline(98, 170, 137, 30, CC, 2.6), cline(50, 36, 390, 36, BLUE, 2.4, "8 5"), T(300, 20, "reactance relay's limit", BLUE, 14, w="bold"), dot(118, 98, 6), T(104, 94, "F", CC, 15, w="bold"), vec(125, 98, 240, 98, ORANGE, 2.8), dot(245, 98, 6, ORANGE), T(258, 90, "F′, what the", ORANGE, 14, "start", "bold"), T(258, 108, "relay sees", ORANGE, 14, "start", "bold"), T(222, 82, "arc R", ORANGE, 13), T(200, 150, "mho circle", RED, 14, "start", "bold"), T(220, 215, "F′ is outside the circle, but still below the blue line", CC, 13))

fig("jephe-2025-40", 440, 165, [circle(60, 60, 9, ORANGE, ORANGE, 0.5, 2)], circle(60, 60, 20, RED, None, 0, 1.4, ), [circle(190 + a_, 60 + b_, 9, ORANGE, ORANGE, 0.5, 2) for a_ in (-24, 24) for b_ in (-24, 24)], vec(265, 60, 305, 60, GRAY, 2.4), circle(365, 60, 40, GREEN, GREEN, 0.15, 2.4), T(60, 118, "one wire", CC, 13), T(60, 136, "strong field", RED, 13, w="bold"), T(190, 118, "four wires", CC, 13), T(190, 136, "of the same phase", CC, 13), T(365, 118, "acts like one", CC, 13), T(365, 136, "fat wire", GREEN, 13, w="bold"), T(220, 158, "L down, C up, corona down", CC, 14, w="bold"))

fig("uto-2025-77", 440, 185, rbox(30, 15, 290, 27, CC, GRAY, 0.6), hatch([(30, 27), (290, 27), (290, 125), (30, 125)], ORANGE, 0.2), rbox(30, 125, 290, 137, CC, GRAY, 0.6), [vec(x_, 32, x_, 120, GRAY, 1.6, head=7) for x_ in (60, 100, 225, 265)], f'<ellipse cx="162" cy="76" rx="36" ry="17" fill="{BLUE}" fill-opacity="0.15" stroke="{BLUE}" stroke-width="2"/>', [vec(x_, 61, x_, 92, RED, 3, head=8) for x_ in (147, 162, 177)], T(305, 21, "core", CC, 13, "start"), T(305, 60, "paper: field E", GRAY, 14, "start", "bold"), T(305, 82, "void: 3.5 E", RED, 14, "start", "bold"), T(305, 131, "sheath", CC, 13, "start"), T(220, 168, "the weakest place gets the strongest field", CC, 13))

fig("jephe-2025-79", 440, 220, rbox(15, 80, 140, 185, CC, BLUE, 0.12, 0, None, 2.2), T(77, 150, "tank with oil", CC, 13), T(77, 168, "and windings", CC, 13), cline(140, 100, 185, 88, CC, 2.4), cline(140, 116, 185, 104, CC, 2.4), rbox(185, 55, 255, 125, ORANGE, ORANGE, 0.12, 4, None, 2.4), T(220, 40, "Buchholz relay", ORANGE, 14, w="bold"), circle(208, 75, 8, RED, RED, 0.5), cline(216, 75, 240, 75, RED, 2), rbox(226, 95, 234, 122, BLUE, BLUE, 0.5), cline(255, 84, 305, 70, CC, 2.4), cline(255, 100, 305, 86, CC, 2.4), rbox(305, 40, 425, 95, CC, BLUE, 0.12, 20, None, 2.2), T(365, 68, "conservator", CC, 13), [circle(x_, y_, 3, RED, None, 0, 1.6) for x_, y_ in ((90, 128), (105, 116), (122, 106), (160, 101), (178, 96))], T(262, 142, "gas rises: ALARM", RED, 14, "start", "bold"), T(262, 164, "oil rushes: TRIP", BLUE, 14, "start", "bold"), T(220, 208, "gas or oil must pass through the relay on its way up", CC, 13))

X, Y, ax = axes(55, 25, 320, 120, 0, 10, 0, 1.6, "", "voltage")
fig("eiped-2024-85", 440, 200, ax, poly([(X(0), Y(0)), (X(0.03), Y(0.95))] + curve(lambda i_: 1.12 + 0.05 * math.log(i_ + 0.05), 0.05, 10, X, Y, 80), PURPLE, 3), poly([(X(0), Y(0)), (X(4.4), Y(1.5))], GRAY, 1.8, "5 4"), T(X(4.6), Y(1.5), "ordinary resistor", GRAY, 13, "start"), T(X(6.8), Y(1.02) + 6, "zinc oxide", PURPLE, 14, w="bold"), T(X(5.5), Y(0.55), "thousands of amperes,", CC, 13), T(X(5.5), Y(0.33), "but hardly more volts", CC, 13), T(X(10) + 6, Y(0) - 12, "current", CC, 13), T(X(0) - 6, Y(0.93), "normal", CC, 12, "end"), T(215, 185, "normal voltage: almost no current flows", CC, 13))

X, Y, ax = axes(45, 20, 330, 130, 0, 2.35 * pi, -1.25, 1.3, "", "")
fig("gate-2006-14", 440, 195, ax, poly(curve(s_, 0, 2.35 * pi, X, Y), BLUE, 2.6), poly([(X(pi / 2), Y(1)), (X(2.35 * pi), Y(1))], GREEN, 2.8), dot(X(pi / 2), Y(1), 5), vec(X(1.5 * pi), Y(0), X(1.5 * pi), Y(1) + 2, RED, 2.6), vec(X(1.5 * pi), Y(0), X(1.5 * pi), Y(-1) - 2, RED, 2.6), T(X(1.5 * pi) + 9, Y(0.45), "2Vm", RED, 16, "start", "bold"), T(X(1.5 * pi), Y(1) - 13, "capacitor keeps +Vm", GREEN, 13, w="bold"), T(X(0.75 * pi), Y(-0.75), "supply", BLUE, 13, w="bold"), T(200, 184, "half a cycle after opening, the gap must hold 2Vm", CC, 13))

X, Y, ax = axes(45, 20, 330, 135, 0, 10, -1.5, 2.2, "", "")
osc = lambda t: 2.0 * math.exp(-0.6 * (t - 3.6)) * math.sin(5 * (t - 3.6))
fig("gate1996-q1-35", 440, 200, ax, poly(curve(lambda t: 0.9 * math.sin(t * pi / 4.6), 0, 3.6, X, Y) + [(X(3.6), Y(0))], BLUE, 2.8), poly(curve(lambda t: 0.9 * math.sin(t * pi / 4.6), 3.6, 4.6, X, Y, 20), BLUE, 1.6, "4 4"), poly(curve(osc, 3.6, 10, X, Y, 200), RED, 2.4), T(X(0.15), Y(1.4), "current, cut early", BLUE, 13, "start", "bold"), T(X(4.6), Y(1.75), "voltage jumps to i√(L/C)", RED, 14, "start", "bold"), T(205, 188, "a resistor across the contacts calms this voltage", CC, 13))

fig("forest-2025-56", 440, 190, cline(15, 50, 160, 50, CC, 3), cline(280, 50, 425, 50, CC, 3), rbox(160, 28, 280, 72, ORANGE, ORANGE, 0.25, 5), T(220, 50, "machine", CC, 14, w="bold"), [[circle(x_, 50, 11, BLUE, None, 0, 2.4), T(x_, 24, "CT", BLUE, 13, w="bold"), cline(x_, 61, x_, 115, BLUE, 2)] for x_ in (110, 330)], cline(110, 115, 195, 115, BLUE, 2), cline(245, 115, 330, 115, BLUE, 2), rbox(195, 98, 245, 132, RED, RED, 0.2, 4), T(220, 115, "relay", RED, 14, w="bold"), vec(35, 38, 80, 38, GREEN, 2.6), T(57, 20, "I₁ in", GREEN, 14, w="bold"), vec(360, 38, 405, 38, GREEN, 2.6), T(383, 20, "I₂ out", GREEN, 14, w="bold"), T(220, 158, "outside fault: in = out, relay sleeps", GREEN, 13), T(220, 178, "inside fault: some is missing, relay trips", RED, 13, w="bold"))

ly = ((78, GRAY, "outer cover"), (66, GREEN, "steel wires: strength"), (54, RED, "metal sheath: keeps water out"), (43, ORANGE, "paper soaked in oil"), (18, CC, "copper core"))
fig("uto-2025-33", 440, 190, [circle(95, 92, r_, c, c, 0.22, 2) for r_, c, _ in ly], [[cline(95 + r_ * math.cos(math.radians(a_)) * 0.93, 92 - r_ * math.sin(math.radians(a_)) * 0.93, 198, y_, c, 1.4), T(204, y_, s_1, c, 13, "start", "bold")] for (r_, c, s_1), y_, a_ in zip(ly, (22, 57, 92, 127, 162), (62, 32, 0, -32, -50))])

fig("jmapgcl-2023-31", 440, 185, [circle(x_, y_, 15.4, c, c, 0.4, 2) for l_, x_, y_ in [(a_, 110 + (b_ - 110) * 0.94, 92 + (c_ - 95) * 0.94) for a_, b_, c_ in hexl] for c in ((GRAY, GRAY, BLUE)[l_],)], T(230, 50, "steel inside", GRAY, 15, "start", "bold"), T(230, 69, "strength", CC, 13, "start"), T(230, 108, "aluminium outside", BLUE, 15, "start", "bold"), T(230, 127, "carries the current", CC, 13, "start"))

fig("aegcl-2023-37", 440, 215, vec(30, 170, 225, 170, CC, 1.6, head=8), vec(90, 195, 90, 8, CC, 1.6, head=8), T(232, 170, "R", CC, 15, "start", i=True), T(76, 14, "X", CC, 15, i=True), [circle(90 + 0.26 * r_, 170 - 0.966 * r_, r_, c, c, 0.08, 2.4) for r_, c in ((76, BLUE), (55, ORANGE), (37, RED))], cline(90, 170, 113, 84, CC, 3), dot(90, 170, 5), T(240, 45, "zone 3: back-up, slow", BLUE, 14, "start", "bold"), T(240, 75, "zone 2: 120%, delayed", ORANGE, 14, "start", "bold"), T(240, 105, "zone 1: 80 to 90%, at once", RED, 13, "start", "bold"), T(240, 135, "black: the line itself", CC, 13, "start"), T(220, 206, "all circles start at the relay and look forward only", CC, 13))


# ---------------- quick ones ----------------
fig("aegcl-2023-43", 440, 160, rbox(40, 25, 400, 55, GRAY, GRAY, 0.25), T(220, 40, "the same real ohms", CC, 14, w="bold"), [[cline(40 + 180 * k, 62, 40 + 180 * k, 78, BLUE, 2)] for k in range(3)], cline(40, 70, 400, 70, BLUE, 2.4), T(130, 88, "1 old base", BLUE, 13), T(310, 88, "1 old base", BLUE, 13), [cline(40 + 90 * k, 102, 40 + 90 * k, 118, RED, 2) for k in range(5)], cline(40, 110, 400, 110, RED, 2.4), [T(85 + 90 * k, 128, "1 new", RED, 13) for k in range(4)], T(220, 151, "twice the MVA: base ohms half, so 2 pu becomes 4 pu", CC, 13))

fig("uto-2025-80", 440, 170, [[T(100, y_, lab, CC, 13, "end"), rbox(110, y_ - 14, 110 + w_, y_ + 14, GRAY, GRAY, 0.12), rbox(110, y_ - 14, 126, y_ + 14, c, c, 0.55), T(120 + w_, y_, per, c, 15, "start", "bold")] for y_, lab, w_, per, c in ((40, "5000 kVA", 200, "8%", BLUE), (90, "25 000 kVA", 40, "40%", RED))], T(210, 11, "grey: base ohms, colour: real ohms", CC, 13), T(220, 130, "5 times the kVA: the base becomes 5 times smaller,", CC, 13), T(220, 149, "the real ohms stay the same", CC, 13))

fig("aephe-2024-81", 440, 165, [[T(105, y_, lab, CC, 13, "end"), rbox(115, y_ - 14, 115 + w_, y_ + 14, GRAY, GRAY, 0.12), rbox(115, y_ - 14, 115 + 60, y_ + 14, c, c, 0.5), T(125 + w_, y_, per, c, 14, "start", "bold")] for y_, lab, w_, per, c in ((40, "1 Ω base", 200, "0.30 pu", BLUE), (90, "0.5 Ω base", 100, "0.60 pu", RED))], T(220, 11, "the machine's 0.30 Ω never changes", CC, 13), T(220, 128, "base ohms = kV² ÷ MVA", CC, 13), T(220, 148, "both halved: ¼ ÷ ½ = ½", CC, 14, w="bold"))

parts = []
adj = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
for m_, x0, lab, c in ((0, 40, "Y bus: sparse", BLUE), (1, 260, "Z bus: full", RED)):
    for i in range(5):
        for j in range(5):
            on = m_ or i == j or (min(i, j), max(i, j)) in adj
            parts += [rbox(x0 + 28 * j, 15 + 24 * i, x0 + 28 * j + 25, 15 + 24 * i + 21, c if on else GRAY, c if on else GRAY, 0.4 if on else 0.05), "" if on else T(x0 + 28 * j + 12.5, 26 + 24 * i, "0", GRAY, 13)]
    parts.append(T(x0 + 70, 152, lab, c, 14, w="bold"))
fig("aephe-2024-92", 440, 185, parts, T(110, 172, "only direct neighbours", CC, 13), T(330, 172, "everybody feels it", CC, 13))

fig("jmapgcl-2023-q63", 440, 180, [[T(x_ + 55, 18, h_, CC, 13, w="bold"), bar(x_, 130, g_, 45, GREEN, "", "made"), bar(x_ + 65, 130, l_, 45, RED if l_ > g_ else BLUE, "", "used")] for x_, h_, g_, l_ in ((25, "generator lost", 60, 95), (165, "", 0, 0), (290, "after shedding", 60, 60))][0::2], vec(165, 85, 270, 85, GRAY, 2.6), T(217, 66, "shed some load", ORANGE, 13, w="bold"), T(80, 167, "frequency falls", RED, 13, w="bold"), T(345, 167, "frequency recovers", GREEN, 13, w="bold"))

X, Y, ax = axes(50, 25, 330, 115, 45, 55, 0, 1.15, "", "swing of the blades")
rs = lambda f0: (lambda f_1: 0.05 / math.sqrt((1 - (f_1 / f0) ** 2) ** 2 + (0.05 * f_1 / f0) ** 2))
fig("jephe-2025-73", 440, 190, hatch([(X(49), Y(0)), (X(51), Y(0)), (X(51), Y(1.1)), (X(49), Y(1.1))], GREEN, 0.2), ax, poly(curve(lambda f_1: 0.06 + 1 / (1 + ((f_1 - 46.6) / 0.45) ** 2) + 1 / (1 + ((f_1 - 53.4) / 0.45) ** 2), 45, 55, X, Y, 200), RED, 2.6), [tick(X(k), Y(0), str(k)) for k in (47, 50, 53)], T(X(50), Y(0.75), "safe", GREEN, 15, w="bold"), T(X(52.7), Y(1.0), "resonance", RED, 13, "end", "bold"), T(215, 178, "frequency in Hz (the place of the peaks is only a picture)", CC, 13))

fig("aephe-2024-99", 440, 175, chain(25, [(10, 120, "tie-line error", "ΔP + B Δf", RED), (165, 110, "controller", "AGC", BLUE), (310, 120, "power stations", "more or less", GREEN)]), poly([(370, 72), (370, 110), (70, 110), (70, 76)], GRAY, 2.2), vec(70, 90, 70, 72, GRAY, 2.2, head=8), T(220, 127, "the grid answers: the error becomes smaller", CC, 13), T(220, 155, "area control error is driven to zero", CC, 14, w="bold"))

fig("apdcl-2023-84", 440, 170, [[rbox(110, y_ - 14, 110 + w_, y_ + 14, c, c, 0.35), T(100, y_, lab, c, 13, "end", "bold"), T(120 + w_, y_, v_, c, 13, "start")] for y_, lab, w_, v_, c in ((25, "unit 1", 112, "0.004 × 10 = 0.04", BLUE), (65, "unit 2", 140, "0.004 × 12.5 = 0.05", GREEN))], rbox(110, 91, 222, 119, BLUE, BLUE, 0.35), rbox(222, 91, 362, 119, GREEN, GREEN, 0.35), T(100, 105, "load", CC, 13, "end", "bold"), T(372, 105, "0.09", CC, 14, "start", "bold"), T(220, 150, "same fall of frequency for both: 0.004 pu", CC, 14, w="bold"))

fig("jmapgcl-2023-42", 440, 160, chain(45, [(5, 80, "generator", "", BLUE), (105, 75, "rectifier", "", ORANGE), (265, 75, "inverter", "", ORANGE), (360, 75, "homes", "", BLUE)], 36), T(95, 30, "AC", BLUE, 15, w="bold"), T(222, 30, "DC line", RED, 15, w="bold"), T(350, 30, "AC", BLUE, 15, w="bold"), cline(184, 63, 258, 63, RED, 5), T(220, 110, "only the long middle part is DC", CC, 14, w="bold"), T(220, 135, "example: Biswanath Chariali to Agra", CC, 13))

X, Y, ax = axes(50, 25, 310, 120, 0, 1200, 0, 1.1, "", "cost")
fig("uto-2025-38", 440, 195, ax, poly([(X(0), Y(0.12)), (X(1150), Y(1.05))], BLUE, 2.8), poly([(X(0), Y(0.4)), (X(1200), Y(0.78))], RED, 2.8), dot(X(605), Y(0.6), 6), cline(X(605), Y(0.6), X(605), Y(0), GRAY, 1.1, "3 3"), T(X(605), Y(0) + 15, "500 to 800 km", CC, 13), T(X(900), Y(1.0), "AC", BLUE, 15, "end", "bold"), T(X(20), Y(0.62), "DC stations are dear", RED, 13, "start"), T(210, 182, "length of the line", CC, 13))

fig("gate-1998-1-11", 440, 165, [[T(20, y_, lab, CC, 13, "start"), T(300, y_, "AC", BLUE, 14, w="bold") if k == 0 else T(300, y_, a_, RED, 14, w="bold"), T(390, y_, "DC", BLUE, 14, w="bold") if k == 0 else T(390, y_, d_, GREEN, 14, w="bold")] for k, (y_, lab, a_, d_) in enumerate(((20, "what costs power in the line", "", ""), (50, "current that only swings", "yes", "no"), (78, "skin effect", "yes", "no"), (106, "wires for the same power", "3", "2"), (134, "peak voltage (corona)", "1.41 V", "V")))], cline(20, 34, 420, 34, GRAY, 1.2))

X, Y, ax = axes(30, 22, 165, 85, 0, 2 * pi, 0, 1.2, "", "")
X2, Y2, ax2 = axes(255, 22, 165, 85, 0, 2 * pi, -1.2, 1.2, "", "")
rip = lambda t: max(math.cos(((t + pi / 6) % (pi / 3)) - pi / 6), 0)
quasi = [(0, 0), (pi / 6, 0), (pi / 6, 1), (5 * pi / 6, 1), (5 * pi / 6, 0), (7 * pi / 6, 0), (7 * pi / 6, -1), (11 * pi / 6, -1), (11 * pi / 6, 0), (2 * pi, 0)]
fig("aegcl-2023-45", 440, 185, ax, ax2, poly([(X(t), Y(1.0 - 3 * (1 - rip(t)))) for t in [2 * pi * k / 200 for k in range(201)]], RED, 2.4), cline(X(0), Y(0.35), X(2 * pi), Y(0.35), GREEN, 2.8), poly(curve(s_, 0, 2 * pi, X2, Y2), GREEN, 2.2), poly([(X2(a_), Y2(0.72 * b_)) for a_, b_ in quasi], RED, 2.6), T(112, 125, "DC side", CC, 14, w="bold"), T(337, 125, "AC side", CC, 14, w="bold"), T(112, 145, "voltage rough", RED, 13), T(112, 162, "current smooth (coil)", GREEN, 13), T(337, 145, "current rough", RED, 13), T(337, 162, "voltage smooth (grid)", GREEN, 13))


def scr(x, y, d=1, c=BLUE, h=20):
    """A thyristor symbol pointing down (d=1) or up (d=-1), with its gate."""
    return [hatch([(x - 14, y - d * h / 2), (x + 14, y - d * h / 2), (x, y + d * h / 2)], c, 0.3), poly([(x - 14, y - d * h / 2), (x + 14, y - d * h / 2), (x, y + d * h / 2), (x - 14, y - d * h / 2)], c, 2), cline(x - 14, y + d * h / 2, x + 14, y + d * h / 2, c, 2.6), cline(x, y - 40, x, y - h / 2, CC, 2), cline(x, y + h / 2, x, y + 40, CC, 2)]


fig("jmapgcl-2023-76", 440, 190, scr(80, 80), scr(150, 80, -1, RED), cline(80, 40, 150, 40, CC, 2), cline(80, 120, 150, 120, CC, 2), cline(115, 22, 115, 40, CC, 2), cline(115, 120, 115, 138, CC, 2), cline(82, 91, 60, 104, BLUE, 1.8), cline(152, 69, 176, 56, RED, 1.8), vec(195, 80, 250, 80, GRAY, 2.6), [[hatch([(x_ - 14, 80 - d_ * 11), (x_ + 14, 80 - d_ * 11), (x_, 80 + d_ * 11)], c, 0.3), poly([(x_ - 14, 80 - d_ * 11), (x_ + 14, 80 - d_ * 11), (x_, 80 + d_ * 11), (x_ - 14, 80 - d_ * 11)], c, 2)] for x_, d_, c in ((311, 1, BLUE), (339, -1, RED))], cline(297, 69, 353, 69, CC, 2.6), cline(297, 91, 353, 91, CC, 2.6), cline(325, 22, 325, 69, CC, 2), cline(325, 91, 325, 138, CC, 2), cline(345, 91, 372, 108, CC, 2), T(382, 110, "gate", CC, 13, "start"), T(338, 28, "MT2", CC, 13, "start"), T(338, 132, "MT1", CC, 13, "start"), T(115, 162, "two SCRs, head to tail", CC, 13), T(325, 162, "TRIAC", CC, 14, w="bold"))

sw = lambda x_, y_, n_, c: [cline(x_, y_ - 28, x_, y_ - 12, CC, 2), cline(x_, y_ - 12, x_ + 13, y_ + 10, c, 2.6), dot(x_, y_ - 12, 2.5), dot(x_, y_ + 12, 2.5), cline(x_, y_ + 12, x_, y_ + 28, CC, 2), T(x_ - 12, y_, n_, c, 14, "end", "bold")]
fig("eiped-2024-71", 440, 190, cline(60, 20, 330, 20, CC, 2), cline(60, 148, 330, 148, CC, 2), cline(60, 20, 60, 76, CC, 2), cline(60, 92, 60, 148, CC, 2), cline(46, 76, 74, 76, CC, 2.4), cline(52, 92, 68, 92, CC, 4), T(36, 84, "DC", CC, 14, "end", "bold"), sw(170, 48, "S1", BLUE), sw(170, 120, "S2", RED), sw(330, 48, "S3", RED), sw(330, 120, "S4", BLUE), cline(170, 76, 170, 92, CC, 2), cline(330, 76, 330, 92, CC, 2), cline(170, 84, 215, 84, CC, 2), cline(285, 84, 330, 84, CC, 2), rbox(215, 68, 285, 100, GREEN, GREEN, 0.25, 4), T(250, 84, "load", GREEN, 14, w="bold"), T(352, 78, "blue pair:", BLUE, 13, "start"), T(352, 94, "+ V", BLUE, 13, "start", "bold"), T(352, 114, "red pair:", RED, 13, "start"), T(352, 130, "− V", RED, 13, "start", "bold"), T(220, 175, "there is always DC on the left side", CC, 14, w="bold"))

k_ = 7.4
fig("eiped-2024-72", 440, 155, vec(30, 90, 425, 90, CC, 1.8), [tick(30 + 7 * v_, 90, str(v_)) for v_ in (0, 17, 50)], T(405, 108, "Hz", CC, 13), rbox(30, 25, 30 + 7 * 17, 55, GREEN, GREEN, 0.35, 4), T(90, 40, "cycloconverter", GREEN, 13, w="bold"), rbox(30 + 7 * 10, 60, 400, 84, BLUE, BLUE, 0.2, 4), T(260, 72, "inverters with a DC stage", BLUE, 13), T(158, 40, "slow, huge, both directions", CC, 13, "start"), T(220, 140, "output frequency from a 50 Hz supply", CC, 13))

fig("apdcl-2023-26", 440, 175, [rbox(60, 130 - 20 * (k + 1), 120, 130 - 20 * k, BLUE, BLUE, 0.35) for k in range(5)], T(90, 146, "TSC: 5 steps", BLUE, 13), T(90, 18, "50", BLUE, 15, w="bold"), T(155, 85, "−", CC, 22, w="bold"), rbox(190, 116, 250, 130, ORANGE, ORANGE, 0.5), T(220, 146, "TCR: any value", ORANGE, 13), T(220, 102, "7", ORANGE, 15, w="bold"), T(285, 85, "=", CC, 22, w="bold"), rbox(320, 44, 380, 130, GREEN, GREEN, 0.35), T(350, 146, "given to the line", GREEN, 13), T(350, 30, "43", GREEN, 15, w="bold"), T(220, 168, "big steps, then fine trimming", CC, 13))

fig("uto-2025-54", 440, 165, cline(20, 50, 420, 50, CC, 5), vec(40, 32, 100, 32, RED, 2.6), T(118, 32, "50 A", RED, 15, "start", "bold"), circle(230, 50, 24, BLUE, None, 0, 7), T(230, 12, "CT 100 : 5", BLUE, 14, w="bold"), cline(218, 72, 218, 118, BLUE, 2), cline(242, 72, 242, 98, BLUE, 2), cline(242, 98, 300, 98, BLUE, 2), cline(218, 118, 300, 118, BLUE, 2), circle(318, 108, 20, GREEN, GREEN, 0.15, 2.2), T(318, 108, "A", GREEN, 16, w="bold"), T(348, 108, "2.5 A", GREEN, 15, "start", "bold"), T(220, 150, "line = 20 × meter", CC, 15, w="bold"))

fig("gate-2015-s1-33", 440, 190, T(110, 14, "potential transformer", CC, 13, w="bold"), cline(20, 40, 200, 40, CC, 3), cline(20, 130, 200, 130, CC, 3), cline(110, 40, 110, 58, CC, 2), coil_v(110, 58, 112, 4, BLUE), cline(110, 112, 110, 130, CC, 2), T(140, 85, "across", BLUE, 13, "start"), T(110, 152, "voltage is fixed,", CC, 13), T(110, 169, "current is free", CC, 13), T(330, 14, "current transformer", CC, 13, w="bold"), cline(240, 60, 290, 60, CC, 3), coil_h(290, 350, 60, 4, RED), cline(350, 60, 395, 60, CC, 3), rbox(395, 42, 435, 78, GRAY, GRAY, 0.3, 4), T(415, 60, "400 A", CC, 12, w="bold"), vec(248, 44, 280, 44, RED, 2.4), T(320, 92, "in series", RED, 13), T(330, 152, "current is fixed", RED, 13, w="bold"), T(330, 169, "by the big load", CC, 13), T(415, 92, "load", CC, 12))

fig("jmaegcl-2023-82", 440, 185, [[rbox(150, y_ - 22, 215, y_ + 22, BLUE, BLUE, 0.2, 5), T(182, y_, "NOR", BLUE, 14, w="bold"), circle(221, y_, 5, BLUE, None, 0, 2.2)] for y_ in (45, 125)], cline(226, 45, 330, 45, CC, 2), cline(226, 125, 330, 125, CC, 2), cline(270, 45, 270, 70, RED, 2), cline(270, 70, 125, 100, RED, 2), cline(125, 100, 125, 114, RED, 2), cline(125, 114, 150, 114, RED, 2), cline(270, 125, 270, 100, GREEN, 2), cline(270, 100, 125, 70, GREEN, 2), cline(125, 70, 125, 56, GREEN, 2), cline(125, 56, 150, 56, GREEN, 2), cline(80, 34, 150, 34, CC, 2), cline(80, 136, 150, 136, CC, 2), T(66, 34, "R", CC, 15, w="bold"), T(66, 136, "S", CC, 15, w="bold"), T(342, 45, "Q = 1", RED, 16, "start", "bold"), T(342, 126, "Q = 0", GREEN, 16, "start", "bold"), cline(343, 114, 354, 114, GREEN, 2), T(220, 173, "each gate holds the other: one up, one down", CC, 13))

fig("gate-2005-26", 440, 170, rbox(120, 40, 190, 95, ORANGE, ORANGE, 0.2, 6), T(155, 67, "XOR", ORANGE, 14, w="bold"), rbox(260, 35, 345, 110, BLUE, BLUE, 0.15, 4), T(272, 67, "D", BLUE, 15, "start", "bold"), T(332, 67, "Q", BLUE, 15, "end", "bold"), poly([(260, 90), (270, 96), (260, 102)], BLUE, 2), cline(235, 96, 260, 96, CC, 2), T(228, 96, "clock", CC, 12, "end"), cline(190, 67, 260, 67, CC, 2), cline(50, 55, 120, 55, CC, 2), T(38, 55, "X", CC, 16, w="bold"), cline(345, 67, 415, 67, CC, 2), dot(380, 67, 4), poly([(380, 67), (380, 15), (90, 15), (90, 82), (120, 82)], GREEN, 2.2), T(220, 135, "X = 0: Q passes as it is, so Q stays", CC, 13), T(220, 155, "X = 1: Q is turned over at every clock pulse", CC, 13, w="bold"))

fig("gate-2014-s1-21", 440, 145, chain(35, [(50, 85, "counter", "÷ 5", BLUE), (185, 85, "counter", "÷ 5", BLUE), (320, 85, "counter", "÷ 5", BLUE)]), vec(8, 57, 46, 57, GRAY, 2.2, head=8), T(24, 80, "125", RED, 14, w="bold"), T(160, 80, "25", RED, 14, w="bold"), T(295, 80, "5", RED, 14, w="bold"), vec(408, 57, 434, 57, GRAY, 2.2, head=8), T(424, 80, "1", RED, 14, w="bold"), T(220, 16, "pulses that pass at each place", RED, 13), T(220, 125, "5 × 5 × 5 = 125", CC, 16, w="bold"))

fig("gate-2001-1-4", 440, 175, coil_v(110, 40, 120, 5, BLUE), coil_v(290, 40, 120, 5, RED), T(80, 80, "L₁", BLUE, 16, w="bold"), T(330, 80, "L₂", RED, 16, w="bold"), [f'<path d="M120 {y1} C180 {y1 - 25} 220 {y1 - 25} 282 {y1}" fill="none" stroke="{GREEN}" stroke-width="2.4"/>' for y1 in (55, 75)], [f'<path d="M120 {y1} C165 {y1 + 2} 185 {y1 + 18} 150 {y1 + 28} C130 {y1 + 30} 122 {y1 + 20} 122 {y1 + 14}" fill="none" stroke="{GRAY}" stroke-width="2" stroke-dasharray="5 4"/>' for y1 in (95,)], T(200, 22, "shared: part k", GREEN, 13, w="bold"), T(205, 112, "goes past", GRAY, 13), T(220, 160, "nobody can catch more flux than there is", CC, 14, w="bold"))

fig("uto-2025-16", 440, 135, rbox(40, 35, 400, 62, GRAY, GRAY, 0.12), rbox(40, 35, 49, 62, RED, RED, 0.7), T(220, 18, "the largest possible M: √(9 × 4) = 6 H", CC, 13), vec(80, 92, 48, 66, RED, 2, head=8), T(86, 94, "real M = 0.15 H", RED, 14, "start", "bold"), T(220, 121, "k = 0.15 ÷ 6 = 0.025, only 2.5%", CC, 15, w="bold"))

fig("forest-2025-9", 440, 170, rbox(120, 20, 320, 120, GRAY, GRAY, 0.25, 6), f'<rect x="155" y="48" width="130" height="44" fill="none" stroke="{GRAY}" stroke-width="1.6"/>', [cline(112, 42 + 12 * k, 163, 48 + 12 * k, BLUE, 3) for k in range(5)], [cline(277, 48 + 12 * k, 328, 42 + 12 * k, RED, 3) for k in range(5)], T(100, 60, "0.6 H", BLUE, 15, "end", "bold"), T(100, 80, "N turns", BLUE, 13, "end"), T(340, 60, "0.6 H", RED, 15, "start", "bold"), T(340, 80, "N turns", RED, 13, "start"), T(220, 150, "same core, same L, so the same number of turns", CC, 13))

fig("jmapgcl-2023-q11", 440, 185, [[rbox(150, y_, 290, y_ + 50, GRAY, GRAY, 0.15, 6), T(220, y_ + 25, "two-port", CC, 14), cline(98, y_ + 25, 150, y_ + 25, CC, 2), cline(290, y_ + 25, 342, y_ + 25, CC, 2), circle(80, y_ + 25, 18, cl, cl, 0.2, 2.2), T(80, y_ + 25, l1, cl, 13, w="bold"), circle(360, y_ + 25, 18, cr, cr, 0.2, 2.2), T(360, y_ + 25, l2, cr, 13, w="bold")] for y_, l1, l2, cl, cr in ((10, "10 V", "2 A", BLUE, GREEN), (85, "2 A", "10 V", GREEN, BLUE))], T(220, 165, "same reading from both sides: reciprocal", CC, 14, w="bold"))

fig("gate1994-q1-3", 440, 180, coil_v(200, 40, 110, 5, BLUE), coil_v(240, 40, 110, 5, RED), cline(217, 38, 217, 112, CC, 2), cline(223, 38, 223, 112, CC, 2), cline(80, 40, 200, 40, CC, 2), cline(80, 110, 200, 110, CC, 2), cline(240, 40, 360, 40, CC, 2), cline(240, 110, 360, 110, CC, 2), vec(100, 40, 150, 40, BLUE, 2.8), T(125, 22, "I₁ goes in", BLUE, 13, w="bold"), vec(280, 40, 330, 40, RED, 2.8), T(315, 22, "n I₁ comes out", RED, 13, w="bold"), T(70, 75, "V₁ = nV₂", CC, 14, w="bold"), T(375, 75, "V₂", CC, 14, w="bold"), T(220, 145, "I₂ is counted going in, so I₂ = −n I₁", CC, 14), T(220, 167, "h₁₂ = n and h₂₁ = −n", CC, 15, w="bold"))

fig("gate2001-q1-5", 440, 165, rbox(150, 35, 290, 110, GRAY, GRAY, 0.15, 6), T(220, 62, "passive box", CC, 14, w="bold"), T(220, 82, "R, L, C,", CC, 13), T(220, 98, "transformer", CC, 13), rbox(20, 58, 140, 88, BLUE, BLUE, 0.35), T(80, 73, "100 W in", BLUE, 14, w="bold"), rbox(300, 60, 408, 86, GREEN, GREEN, 0.35), T(354, 73, "98 W out", GREEN, 14, w="bold"), vec(220, 112, 220, 130, RED, 2.4), T(232, 128, "2 W heat", RED, 13, "start"), T(220, 154, "volts may rise, watts never", CC, 14, w="bold"), T(80, 45, "100 V, 1 A", CC, 13), T(354, 45, "490 V, 0.2 A", CC, 13))

fig("apdcl-2023-41", 440, 190, dot(30, 50, 4), cline(30, 50, 80, 50, CC, 2), resistor_h(80, 150, 50, BLUE), T(115, 28, "10 Ω", BLUE, 14, w="bold"), cline(150, 50, 260, 50, CC, 2), dot(205, 50, 4), resistor_v(205, 65, 125, RED), cline(205, 50, 205, 65, CC, 2), cline(205, 125, 205, 145, CC, 2), T(222, 88, "50 Ω", RED, 14, "start", "bold"), T(222, 106, "50 V", RED, 13, "start"), resistor_h(260, 330, 50, GRAY), T(295, 28, "5 Ω", GRAY, 14, w="bold"), T(295, 72, "no current", GRAY, 13), cline(330, 50, 380, 50, CC, 2), circle(385, 50, 4, CC, None, 0, 2), cline(30, 145, 380, 145, CC, 2), dot(30, 145, 4), circle(385, 145, 4, CC, None, 0, 2), vec(38, 50, 68, 50, GREEN, 2.8), T(50, 32, "1 A", GREEN, 14, w="bold"), T(30, 98, "60 V", BLUE, 15, w="bold"), T(395, 98, "50 V", RED, 15, w="bold"), T(395, 116, "open", CC, 13), T(210, 176, "input sees 60 Ω, output shows 50 V for 1 A", CC, 14, w="bold"))

X, Y, ax = axes(60, 25, 300, 110, -1.6, 1.6, -0.9, 0.95, "", "")
fig("gate-2014-s3-5", 440, 190, [vec(60, Y(0), 372, Y(0), CC, 1.6, head=8), vec(X(0), 148, X(0), 14, CC, 1.6, head=8)], hatch([(X(0), Y(0)), (X(0), Y(0.5)), (X(1), Y(0.5)), (X(1), Y(0))], BLUE, 0.25), hatch([(X(0), Y(0)), (X(0), Y(-0.5)), (X(-1), Y(-0.5)), (X(-1), Y(0))], RED, 0.25), poly([(X(-1), Y(0)), (X(-1), Y(-0.5)), (X(0), Y(-0.5)), (X(0), Y(0.5)), (X(1), Y(0.5)), (X(1), Y(0))], CC, 2.6), T(X(0.5), Y(0.5) - 12, "+½", BLUE, 15, w="bold"), T(X(-0.5), Y(-0.5) + 14, "−½", RED, 15, w="bold"), T(X(1), Y(0) + 15, "T/2", CC, 13), T(X(-1), Y(0) - 13, "−T/2", CC, 13), T(X(1.6) + 14, Y(0), "t", CC, 14), T(215, 177, "mirror it and it turns over: odd, so only sines", CC, 13))

fig("jmapgcl-2023-86", 440, 180, dot(30, 45, 4), cline(30, 45, 95, 45, CC, 2), coil_h(95, 175, 45, 5, BLUE), T(135, 22, "L: blocks the fast", BLUE, 13, w="bold"), cline(175, 45, 400, 45, CC, 2), dot(240, 45, 4), cline(240, 45, 240, 80, CC, 2), cline(222, 80, 258, 80, RED, 3), cline(222, 90, 258, 90, RED, 3), cline(240, 90, 240, 125, CC, 2), T(268, 85, "C: leads the fast to ground", RED, 13, "start", "bold"), cline(30, 125, 400, 125, CC, 2), dot(30, 125, 4), dot(400, 45, 4), dot(400, 125, 4), vec(320, 45, 370, 45, GREEN, 2.8), T(345, 27, "slow passes", GREEN, 13, w="bold"), T(30, 85, "in", CC, 14, w="bold"), T(405, 108, "out", CC, 14, w="bold"), T(220, 160, "0 Hz: L is a wire, C is a gap, everything passes", CC, 13))

parts = []
for k, (nm, num, fn, c) in enumerate((("low pass", "1", lambda w: 1 / math.hypot(1 - w * w, 1.2 * w), GREEN), ("band pass", "s", lambda w: 1.0 * w / math.hypot(1 - w * w, 0.9 * w), BLUE), ("high pass", "s²", lambda w: w * w / math.hypot(1 - w * w, 1.2 * w), ORANGE), ("notch", "s² + 1", lambda w: abs(1 - w * w) / math.hypot(1 - w * w, 0.7 * w), PURPLE))):
    x0 = 18 + 107 * k
    X, Y, ax = axes(x0, 20, 82, 75, 0, 3.2, 0, 1.25, "", "")
    parts += [ax, poly(curve(lambda w: min(fn(w), 1.2), 0.001, 3.2, X, Y, 80), c, 2.6), T(x0 + 41, 112, nm, c, 13, w="bold"), T(x0 + 41, 132, num, CC, 15)]
fig("gate-2019-6", 440, 170, parts, T(220, 158, "the term on top decides, the bottom is always the same", CC, 13))

X, Y, ax = axes(50, 20, 320, 120, 0, 5, 0, 1.3, "", "size of H")
fig("gate-2022-11", 440, 185, ax, poly(curve(lambda w: 1 / math.hypot(1 - w * w, 1.2 * w), 0, 5, X, Y), GREEN, 2.6), poly(curve(lambda w: 1.0 * w / math.hypot(1 - w * w, 0.9 * w), 0, 5, X, Y), BLUE, 2.6), poly(curve(lambda w: w * w / math.hypot(1 - w * w, 1.2 * w), 0, 5, X, Y), GRAY, 2, "6 4"), T(X(3.4), Y(1.17), "high pass: not possible", GRAY, 13), T(X(0.1), Y(1.17), "low pass", GREEN, 13, "start", "bold"), T(X(1.9), Y(0.72), "band pass", BLUE, 13, "start", "bold"), T(X(4.1), Y(0.42), "falls to 0", RED, 13, w="bold"), T(210, 172, "frequency", CC, 13))

fig("aephe-2024-15", 440, 185, dot(105, 75, 8, RED), [vec(*pol(105, 75, 14, a_), *pol(105, 75, 52, a_), RED, 2.4, head=8) for a_ in range(0, 360, 45)], T(105, 148, "divergence: out of a point", RED, 13, w="bold"), T(105, 168, "div D = charge", CC, 14), [arc(325, 75, r_, 20, 340, BLUE, 2.4) for r_ in (28, 50)], [vec(*pol(325, 75, r_, 336), *pol(325, 75, r_, 352 if r_ > 30 else 358), BLUE, 2.4, head=9) for r_ in (28, 50)], dot(325, 75, 4), T(325, 148, "curl: round a point", BLUE, 13, w="bold"), T(325, 168, "curl E = 0 if nothing changes", CC, 14))

fig("apdcl-2023-50", 440, 180, circle(130, 75, 24, RED, RED, 0.2, 2), [dot(x_, y_, 3, RED) for x_, y_ in ((122, 67), (138, 67), (122, 83), (138, 83))], [arc(130, 75, r_, 15, 345, BLUE, 2.4) for r_ in (40, 58)], [vec(*pol(130, 75, r_, 341), *pol(130, 75, r_, 354), BLUE, 2.4, head=9) for r_ in (40, 58)], T(130, 152, "B changes, E goes round it", CC, 13), T(245, 40, "curl E = −∂B/∂t", GREEN, 16, "start", "bold"), T(245, 62, "arrow = arrow, possible", GREEN, 13, "start"), T(245, 100, "div E = −∂B/∂t", RED, 16, "start", "bold"), T(245, 122, "number = arrow, impossible", RED, 13, "start"))

fig("apdcl-2023-51", 440, 185, cline(20, 80, 170, 80, CC, 3), cline(170, 35, 170, 125, CC, 5), cline(270, 35, 270, 125, CC, 5), cline(270, 80, 420, 80, CC, 3), vec(45, 80, 95, 80, RED, 3), T(80, 60, "current J", RED, 14, w="bold"), vec(330, 80, 385, 80, RED, 3), T(360, 60, "current J", RED, 14, w="bold"), [vec(178, y_, 260, y_, BLUE, 2.2, head=8) for y_ in (50, 80, 110)], T(220, 20, "E grows: ∂D/∂t", BLUE, 14, w="bold"), T(220, 148, "no charge crosses the gap", CC, 13), T(220, 170, "the growing field carries on for the current", CC, 14, w="bold"))
