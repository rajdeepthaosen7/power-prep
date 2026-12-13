"""Concept figures for Signals & Systems Ch 5 (Laplace transform of signals and systems).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode); colours carry meaning.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, arrow_head, circle, cline, curve,  # noqa: E402
                    dot, lines, note, poly, polygon, rbox, svg, tbox, vec, writer)

OUT = os.path.dirname(os.path.abspath(__file__))
write = writer(OUT)
E = math.exp
PI = math.pi


# ---------------------------------------------------------------- helpers
def ax(ox, oy, w, h, xmin, xmax, ymin, ymax, xlab="t", ylab="", xt=(), yt=(), origin=True):
    """Axes for a small time plot. (ox, oy) = top-left of the plotting area. Returns X, Y, parts."""
    def X(x):
        return ox + (x - xmin) / (xmax - xmin) * w

    def Y(y):
        return oy + (ymax - y) / (ymax - ymin) * h
    yb = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    xl = X(0) if xmin <= 0 <= xmax else X(xmin)
    p = [cline(X(xmin), yb, X(xmax) + 10, yb, CC, 1.2), arrow_head(X(xmax) + 12, yb, "right"),
         cline(xl, Y(ymin), xl, Y(ymax) - 8, CC, 1.2), arrow_head(xl, Y(ymax) - 10, "up")]
    if xlab:
        p.append(note(X(xmax) + 16, yb, xlab, 12, anchor="start", italic=True))
    if ylab:
        p.append(note(xl + 7, Y(ymax) - 8, ylab, 12, anchor="start"))
    if origin:
        p.append(note(xl - 7, yb + 11, "0", 11))
    for v, lab in xt:
        p.append(cline(X(v), yb - 3, X(v), yb + 3, CC, 1.2))
        p.append(note(X(v), yb + 13, lab, 11))
    for v, lab in yt:
        p.append(cline(xl - 3, Y(v), xl + 3, Y(v), CC, 1.2))
        p.append(note(xl - 6, Y(v), lab, 11, anchor="end"))
    return X, Y, p


def cv(f, a, b, X, Y, color, width=2.2, dash=None, n=160, lo=None, hi=None):
    pts = []
    for k in range(n + 1):
        t = a + (b - a) * k / n
        v = f(t)
        if lo is not None:
            v = max(lo, v)
        if hi is not None:
            v = min(hi, v)
        pts.append((X(t), Y(v)))
    return poly(pts, color, width, dash)


def area(f, a, b, X, Y, color, op=0.18, n=120):
    pts = [(X(a), Y(0))] + [(X(a + (b - a) * k / n), Y(f(a + (b - a) * k / n))) for k in range(n + 1)] + [(X(b), Y(0))]
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{op}" stroke="none"/>'


def splane(cx, cy, sc, sx=(-3, 3), sy=(-3, 3), size=12, lab=True):
    """Axes of an s-plane. Returns S(sigma, omega) -> (x, y) and parts."""
    def S(sg, w):
        return cx + sg * sc, cy - w * sc
    p = [cline(cx + sx[0] * sc, cy, cx + sx[1] * sc + 8, cy, CC, 1.2), arrow_head(cx + sx[1] * sc + 10, cy, "right"),
         cline(cx, cy - sy[0] * sc, cx, cy - sy[1] * sc - 8, CC, 1.2), arrow_head(cx, cy - sy[1] * sc - 10, "up")]
    if lab:
        p.append(note(cx + sx[1] * sc + 14, cy, "σ", size, anchor="start", italic=True))
        p.append(note(cx + 6, cy - sy[1] * sc - 10, "jω", size, anchor="start", italic=True))
    return S, p


def pole(x, y, color=RED, r=5.5, w=2.4):
    return cline(x - r, y - r, x + r, y + r, color, w) + cline(x - r, y + r, x + r, y - r, color, w)


def zero(x, y, color=BLUE, r=5):
    return circle(x, y, r, color, width=2.2)


def shade(x1, y1, x2, y2, color, op=0.14):
    return f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" fill="{color}" fill-opacity="{op}" stroke="none"/>'


def impulse(x, y0, y1, color=CC, w=2.2):
    return cline(x, y0, x, y1 + 7, color, w) + arrow_head(x, y1, "up" if y1 < y0 else "down", size=8)


# ---------------------------------------------------------------- lesson 1
def damping():
    o = []
    X, Y, p = ax(30, 50, 160, 120, 0, 3, 0, 20, "t", "", xt=[(1, "1"), (2, "2"), (3, "3")], yt=[(20, "20")])
    o += p
    o.append(cv(lambda t: E(t), 0, 3, X, Y, RED))
    o.append(note(110, 28, "x(t) = eᵗ u(t)", 13, color=RED, weight="600"))
    o.append(lines(110, 200, ["grows for ever:", "its area is infinite,", "so no Fourier transform"], 11, color=RED))
    o.append(note(222, 110, "×", 22))
    X, Y, p = ax(260, 50, 160, 120, 0, 3, 0, 1.1, "t", "", xt=[(1, "1"), (2, "2"), (3, "3")], yt=[(1, "1")])
    o += p
    o.append(cv(lambda t: E(-2 * t), 0, 3, X, Y, BLUE))
    o.append(note(340, 28, "damping factor e⁻²ᵗ", 13, color=BLUE, weight="600"))
    o.append(lines(340, 200, ["(σ = 2): a 'brake'", "that we choose", "ourselves"], 11, color=BLUE))
    o.append(note(452, 110, "=", 22))
    X, Y, p = ax(490, 50, 160, 120, 0, 3, 0, 1.1, "t", "", xt=[(1, "1"), (2, "2"), (3, "3")], yt=[(1, "1")])
    o += p
    o.append(area(lambda t: E(-t), 0, 3, X, Y, GREEN, 0.2))
    o.append(cv(lambda t: E(-t), 0, 3, X, Y, GREEN))
    o.append(note(570, 28, "product = e⁻ᵗ", 13, color=GREEN, weight="600"))
    o.append(lines(570, 200, ["dies out: area = 1,", "finite. Now the", "integral works"], 11, color=GREEN))
    o.append(note(345, 262, "Laplace transform of x(t) = Fourier transform of [x(t) × damping factor]. We pick σ big enough to tame the growth.", 12))
    write("ss5-damping", svg(690, 280, "\n".join(o)))


def splane_fig():
    o = []
    cx, cy, sc = 345, 235, 72
    o.append(shade(cx - 3.6 * sc, cy - 2.5 * sc, cx, cy + 1.25 * sc, GREEN, 0.10))
    o.append(shade(cx, cy - 2.5 * sc, cx + 3.6 * sc, cy + 1.25 * sc, RED, 0.08))
    S, p = splane(cx, cy, sc, (-3.6, 3.6), (-1.25, 2.5), 14)
    o += p
    o.append(cline(cx, cy + 1.25 * sc, cx, cy - 2.5 * sc, BLUE, 3.0))
    o.append(note(cx - 1.8 * sc, cy + 1.05 * sc, "left half: σ < 0", 12, color=GREEN, weight="600"))
    o.append(note(cx + 1.8 * sc, cy + 1.05 * sc, "right half: σ > 0", 12, color=RED, weight="600"))
    o.append(note(cx + 8, cy + 0.75 * sc, "jω axis: σ = 0", 12, color=BLUE, anchor="start", weight="600"))
    pts = [(-2, 1.0, GREEN, "decaying wave"), (0, 1.0, BLUE, "steady wave"), (2, 1.0, RED, "growing wave"),
           (-2, 0, GREEN, "decaying, no wave"), (2, 0, RED, "growing, no wave")]
    for sg, w, col, lab in pts:
        x, y = S(sg, w)
        o.append(dot(x, y, 4.5, col))
        bx = x - 48
        by = y - 62 if w > 0 else y + 14
        o.append(rbox(bx, by, bx + 96, by + 44, col, None, r=4, width=1.0))
        a, b = 0.02, 0.98
        if w > 0:
            f = (lambda s: (lambda t: E(s * 1.8 * t) * math.sin(14 * t) / E(max(s, 0) * 1.8)))(sg / 2)
        else:
            f = (lambda s: (lambda t: E(s * 1.4 * t) / E(max(s, 0) * 1.4)))(sg / 2)
        pts2 = [(bx + 4 + 88 * (a + (b - a) * k / 100), by + 22 - 17 * f(a + (b - a) * k / 100)) for k in range(101)]
        o.append(cline(bx + 4, by + 22, bx + 92, by + 22, CC, 0.6))
        o.append(poly(pts2, col, 1.6))
        if w > 0:
            o.append(note(x + 8, y + 16, lab, 11, color=col, anchor="start", weight="600"))
        else:
            o.append(note(x + (54 if sg >= 0 else -54), y + 36, lab, 11, color=col, anchor="start" if sg >= 0 else "end", weight="600"))
    o.append(note(345, 22, "Each point s = σ + jω of the s-plane stands for one signal eˢᵗ: σ sets growth or decay, ω sets how fast it waves.", 12))
    o.append(note(345, 345, "On the jω axis (σ = 0) the signals are pure sine waves: that line is where Fourier lives.", 12, color=BLUE))
    write("ss5-splane", svg(690, 360, "\n".join(o)))


def step_area():
    o = []
    X, Y, p = ax(70, 40, 480, 150, 0, 4, 0, 1.15, "t", "", xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], yt=[(1, "1")])
    o += p
    o.append(area(lambda t: E(-t), 0, 4, X, Y, BLUE, 0.13))
    o.append(area(lambda t: E(-2 * t), 0, 4, X, Y, GREEN, 0.22))
    o.append(cv(lambda t: E(-t), 0, 4, X, Y, BLUE))
    o.append(cv(lambda t: E(-2 * t), 0, 4, X, Y, GREEN))
    o.append(note(X(1.5), Y(0.95), "s = 1: u(t)·e⁻ᵗ, shaded area = 1/1 = 1", 12, color=BLUE, anchor="start", weight="600"))
    o.append(note(X(1.5), Y(0.78), "s = 2: u(t)·e⁻²ᵗ, shaded area = 1/2", 12, color=GREEN, anchor="start", weight="600"))
    o.append(note(320, 228, "For a real s, F(s) is just the area under f(t)·e⁻ˢᵗ. For the step that area is 1/s: a bigger s brakes harder, less area.", 12))
    write("ss5-step-area", svg(650, 245, "\n".join(o)))


def roc_same():
    o = []
    X, Y, p = ax(60, 45, 230, 110, -2.5, 2.5, -1.2, 1.4, "t", "", xt=[(1, "1"), (-1, "−1")], yt=[(1, "1")])
    o += p
    o.append(cline(X(-2.5), Y(0), X(0), Y(0), BLUE, 2.4))
    o.append(cv(lambda t: E(-t), 0, 2.5, X, Y, BLUE))
    o.append(note(175, 25, "right-sided: x₁(t) = e⁻ᵗ u(t)", 13, color=BLUE, weight="600"))
    X2, Y2, p = ax(400, 45, 230, 110, -1.8, 2.5, -6.5, 1.5, "t", "", xt=[(1, "1"), (-1, "−1")], yt=[])
    o += p
    o.append(cv(lambda t: -E(-t), -1.8, 0, X2, Y2, RED, lo=-6.5))
    o.append(note(X2(0) + 8, Y2(-2.2), "−1 at t = 0", 10, color=RED, anchor="start"))
    o.append(cline(X2(0), Y2(0), X2(2.5), Y2(0), RED, 2.4))
    o.append(note(515, 25, "left-sided: x₂(t) = −e⁻ᵗ u(−t)", 13, color=RED, weight="600"))
    o.append(note(X2(-1.75), Y2(-6.0), "keeps falling as t → −∞", 10, color=RED, anchor="end"))
    # s-planes
    for cxp, col, right in ((175, BLUE, True), (515, RED, False)):
        cy, sc = 262, 34
        if right:
            o.append(shade(cxp - 34, cy - 62, cxp + 3.2 * sc, cy + 62, col, 0.16))
        else:
            o.append(shade(cxp - 3.4 * sc, cy - 62, cxp - 34, cy + 62, col, 0.16))
        o.append(cline(cxp - 34, cy - 62, cxp - 34, cy + 62, col, 1.4, "5 4"))
        S, p = splane(cxp, cy, sc, (-3.4, 3.2), (-1.8, 1.8))
        o += p
        o.append(pole(cxp - 34, cy, CC))
        o.append(note(cxp - 40, cy + 20, "−1", 11))
        o.append(note(cxp + (60 if right else -78), cy - 38, "ROC", 13, color=col, weight="700"))
        o.append(note(cxp, cy + 78, "ROC: σ > −1 (right of the pole)" if right else "ROC: σ < −1 (left of the pole)", 12, color=col))
    o.append(note(345, 372, "Both give the SAME formula X(s) = 1/(s + 1). Only the ROC tells which signal it is.", 13, weight="600"))
    write("ss5-roc-same", svg(690, 388, "\n".join(o)))


def roc_types():
    o = []
    cases = [("right-sided", "σ > −1 (right of all poles)", [-1, -2], ("r", -1), BLUE),
             ("left-sided", "σ < −2 (left of all poles)", [-1, -2], ("l", -2), RED),
             ("two-sided", "−1 < σ < 2 (a strip)", [-1, 2], ("s", -1, 2), PURPLE),
             ("finite duration", "the whole plane", [], ("a",), GREEN)]
    for k, (title, cap, ps, roc, col) in enumerate(cases):
        cx, cy, sc = 90 + k * 170, 110, 22
        top, bot, lft, rgt = cy - 60, cy + 60, cx - 72, cx + 72
        if roc[0] == "r":
            o.append(shade(cx + roc[1] * sc, top, rgt, bot, col, 0.18))
        elif roc[0] == "l":
            o.append(shade(lft, top, cx + roc[1] * sc, bot, col, 0.18))
        elif roc[0] == "s":
            o.append(shade(cx + roc[1] * sc, top, cx + roc[2] * sc, bot, col, 0.18))
        else:
            o.append(shade(lft, top, rgt, bot, col, 0.18))
        S, p = splane(cx, cy, sc, (-3.2, 2.9), (-2.6, 2.6), 11)
        o += p
        for q in ps:
            o.append(pole(cx + q * sc, cy, CC, 4.5, 2.0))
            o.append(note(cx + q * sc, cy + 14, f"{q}".replace("-", "−"), 10))
        o.append(note(cx, 30, title, 13, color=col, weight="700"))
        o.append(note(cx, 190, cap, 10.5, color=col))
    o.append(note(345, 218, "The ROC never contains a pole. Its edges are vertical lines through poles.", 12))
    write("ss5-roc-types", svg(690, 232, "\n".join(o)))


# ---------------------------------------------------------------- lesson 2
def time_shift():
    o = []
    specs = [("t·u(t): the ramp", lambda t: max(t, 0), BLUE, "1/s²"),
             ("(t − 2)·u(t − 2): ramp delayed by 2", lambda t: max(t - 2, 0), GREEN, "e⁻²ˢ/s²"),
             ("t·u(t − 2): NOT a delay", lambda t: t if t >= 2 else 0, RED, "not e⁻²ˢ/s²")]
    for k, (title, f, col, tr) in enumerate(specs):
        ox = 25 + k * 225
        X, Y, p = ax(ox, 45, 170, 110, 0, 4, 0, 4.2, "t", "", xt=[(2, "2"), (4, "4")], yt=[(2, "2")])
        o += p
        pts = [(X(t), Y(f(t))) for t in [i * 0.02 for i in range(201)]]
        if k == 2:
            o.append(poly([(X(0), Y(0)), (X(2), Y(0))], col, 2.2))
            o.append(cline(X(2), Y(0), X(2), Y(2), col, 1.2, "3 3"))
            o.append(poly([(X(2), Y(2)), (X(4), Y(4))], col, 2.2))
            o.append(cv(lambda t: max(t - 2, 0), 0, 4, X, Y, GRAY, 1.2, "4 3"))
            o.append(note(X(2) + 6, Y(1.2), "jump of 2", 10, color=col, anchor="start"))
        else:
            o.append(poly(pts, col, 2.2))
        o.append(note(ox + 95, 25, title, 12, color=col, weight="600"))
        o.append(note(ox + 95, 190, "transform: " + tr, 12, color=col))
    o.append(note(345, 218, "Delay means the WHOLE picture slides right. Chopping the old ramp with u(t − 2) is a different signal.", 12))
    write("ss5-time-shift", svg(690, 232, "\n".join(o)))


def s_shift():
    o = []
    cx, cy, sc = 130, 140, 24
    o.append(note(130, 22, "poles move left by a = 1", 13, weight="600"))
    S, p = splane(cx, cy, sc, (-2.8, 2.5), (-3.6, 3.6))
    o += p
    for w in (3, -3):
        o.append(pole(*S(0, w), BLUE))
        o.append(pole(*S(-1, w), RED))
        x1, y1 = S(-0.2, w)
        x2, y2 = S(-0.8, w)
        o.append(vec(x1, y1, x2, y2, CC, 1.4, head=7))
    o.append(note(S(0, 3)[0] + 10, S(0, 3)[1], "±j3: sin 3t", 11, color=BLUE, anchor="start"))
    o.append(note(S(-1, -3)[0] - 4, S(-1, -3)[1] + 18, "−1 ± j3", 11, color=RED))
    X, Y, p = ax(300, 50, 330, 150, 0, 4, -1.15, 1.15, "t", "", xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], yt=[(1, "1"), (-1, "−1")])
    o += p
    o.append(cv(lambda t: math.sin(3 * t), 0, 4, X, Y, BLUE, 1.4, "5 4", 300))
    o.append(cv(lambda t: E(-t), 0, 4, X, Y, GRAY, 1.0, "3 3"))
    o.append(cv(lambda t: -E(-t), 0, 4, X, Y, GRAY, 1.0, "3 3"))
    o.append(cv(lambda t: E(-t) * math.sin(3 * t), 0, 4, X, Y, RED, 2.2, None, 300))
    o.append(note(465, 30, "sin 3t (blue)  ×  e⁻ᵗ  =  e⁻ᵗ sin 3t (red)", 13, weight="600"))
    o.append(note(345, 262, "Multiply by e⁻ᵃᵗ in time ⇔ replace s by s + a: every pole slides a to the left, so the wave now decays.", 12))
    write("ss5-s-shift", svg(690, 278, "\n".join(o)))


def scaling():
    o = []
    X, Y, p = ax(50, 50, 260, 130, 0, 3, 0, 1.4, "t", "", xt=[(0.5, "0.5"), (1, "1"), (2, "2"), (3, "3")], yt=[(1, "1")])
    o += p
    o.append(cv(lambda t: E(-t), 0, 3, X, Y, BLUE))
    o.append(cv(lambda t: E(-2 * t), 0, 3, X, Y, RED))
    o.append(cline(X(1), Y(E(-1)), X(1), Y(0), BLUE, 1, "3 3"))
    o.append(cline(X(0.5), Y(E(-1)), X(0.5), Y(0), RED, 1, "3 3"))
    o.append(cline(X(0.5), Y(E(-1)), X(1), Y(E(-1)), GRAY, 1, "3 3"))
    o.append(note(X(1.2), Y(1.25), "blue: f(t) = e⁻ᵗ", 12, color=BLUE, anchor="start", weight="600"))
    o.append(note(X(1.2), Y(1.05), "red: f(2t) = e⁻²ᵗ", 12, color=RED, anchor="start", weight="600"))
    o.append(note(X(1.05), Y(0.45), "both reach 0.37", 10, color=GRAY, anchor="start"))
    o.append(note(190, 28, "time squeezed by 2: things happen twice as fast", 12))
    cx, cy, sc = 520, 120, 45
    S, p = splane(cx, cy, sc, (-3, 1.5), (-1.5, 1.5))
    o += p
    o.append(pole(*S(-1, 0), BLUE))
    o.append(pole(*S(-2, 0), RED))
    o.append(note(S(-1, 0)[0], cy + 18, "−1", 11, color=BLUE))
    o.append(note(S(-2, 0)[0], cy + 18, "−2", 11, color=RED))
    o.append(vec(S(-1.15, 0.45)[0], S(0, 0.45)[1], S(-1.85, 0.45)[0], S(0, 0.45)[1], CC, 1.4, head=7))
    o.append(note(520, 28, "pole moves twice as far from 0", 12))
    o.append(note(345, 222, "f(at) ⇔ (1/a)·F(s/a): squeeze time by a, stretch the s-plane by a (poles go a times further out).", 12))
    write("ss5-scaling", svg(690, 238, "\n".join(o)))


def diff_jump():
    o = []
    X, Y, p = ax(40, 50, 240, 120, -1, 3, -1.15, 1.25, "t", "", xt=[(1, "1"), (2, "2")], yt=[])
    o += p
    o.append(cline(X(-1), Y(0), X(0), Y(0), BLUE, 2.4))
    o.append(cv(lambda t: E(-t), 0, 3, X, Y, BLUE))
    o.append(dot(X(0), Y(0), 4, BLUE))
    o.append(circle(X(0), Y(1), 4, BLUE, width=1.8))
    o.append(note(X(0) - 6, Y(0) + 26, "f(0⁻) = 0", 11, color=BLUE, anchor="end"))
    o.append(note(X(0) + 10, Y(1) - 6, "f(0⁺) = 1", 11, color=BLUE, anchor="start"))
    o.append(note(170, 25, "f(t) = e⁻ᵗ u(t): jumps at t = 0", 13, color=BLUE, weight="600"))
    X2, Y2, p = ax(400, 50, 240, 120, -1, 3, -1.15, 1.25, "t", "", xt=[(1, "1"), (2, "2")], yt=[(-1, "−1")])
    o += p
    o.append(impulse(X2(0), Y2(0), Y2(1.2), GREEN, 2.4))
    o.append(note(X2(0) + 10, Y2(1.05), "δ(t): the jump (size 1)", 11, color=GREEN, anchor="start"))
    o.append(cv(lambda t: -E(-t), 0.001, 3, X2, Y2, RED))
    o.append(note(X2(1.3), Y2(-0.55), "−e⁻ᵗ: the slope", 11, color=RED, anchor="start"))
    o.append(note(520, 25, "f′(t) = δ(t) − e⁻ᵗ u(t)", 13, weight="600"))
    o.append(note(345, 210, "s·F(s) − f(0⁻) = s/(s + 1) − 0 = 1 − 1/(s + 1): the '1' is the impulse, −1/(s + 1) is −e⁻ᵗ.", 12))
    o.append(note(345, 230, "Starting the integral at 0⁻ (just before the switch) keeps the jump; starting at 0⁺ would lose it.", 12))
    write("ss5-diff-jump", svg(690, 245, "\n".join(o)))


def integral_area():
    o = []
    X, Y, p = ax(40, 50, 250, 120, 0, 4, 0, 1.15, "time", "", xt=[(1, "1"), (2, "2"), (4, "4")], yt=[(1, "1")])
    o += p
    o.append(area(lambda t: E(-t), 0, 1.5, X, Y, GREEN, 0.25))
    o.append(cv(lambda t: E(-t), 0, 4, X, Y, BLUE))
    o.append(cline(X(1.5), Y(0), X(1.5), Y(E(-1.5)), GREEN, 1.4, "3 3"))
    o.append(note(X(1.5), Y(0) + 13, "t", 11, italic=True, color=GREEN))
    o.append(note(170, 25, "f = e⁻ᵗ: area shaded from 0 up to time t", 13, color=BLUE, weight="600"))
    X2, Y2, p = ax(400, 50, 250, 120, 0, 4, 0, 1.15, "t", "", xt=[(1, "1"), (2, "2"), (4, "4")], yt=[(1, "1")])
    o += p
    o.append(cv(lambda t: 1 - E(-t), 0, 4, X2, Y2, GREEN))
    o.append(dot(X2(1.5), Y2(1 - E(-1.5)), 4, GREEN))
    o.append(cline(X2(0), Y2(1), X2(4), Y2(1), GRAY, 1, "4 3"))
    o.append(note(525, 25, "g(t) = area so far = 1 − e⁻ᵗ", 13, color=GREEN, weight="600"))
    o.append(note(345, 212, "Integrating collects area, which grows slowly: in s it is division by s. 1/(s + 1) ÷ s = 1/(s(s + 1)).", 12))
    write("ss5-integral-area", svg(690, 228, "\n".join(o)))


def conv_product():
    o = []
    o.append(note(345, 22, "The same system, seen two ways", 13, weight="600"))
    y = 70
    o.append(note(60, y, "x(t)", 14, italic=True, color=BLUE))
    o.append(vec(85, y, 160, y, CC, 1.6))
    o.append(tbox(165, y - 24, 285, y + 24, ["h(t)"], CC, None, 14))
    o.append(vec(290, y, 365, y, CC, 1.6))
    o.append(note(372, y, "y(t) = x(t) * h(t)", 14, anchor="start", color=RED))
    o.append(note(560, y - 10, "flip, slide, multiply, add:", 11, color=RED))
    o.append(note(560, y + 8, "one integral for every t", 11, color=RED))
    y = 160
    o.append(note(60, y, "X(s)", 14, italic=True, color=BLUE))
    o.append(vec(85, y, 160, y, CC, 1.6))
    o.append(tbox(165, y - 24, 285, y + 24, ["H(s)"], CC, None, 14))
    o.append(vec(290, y, 365, y, CC, 1.6))
    o.append(note(372, y, "Y(s) = H(s)·X(s)", 14, anchor="start", color=GREEN))
    o.append(note(560, y, "one multiplication", 11, color=GREEN))
    o.append(vec(225, 98, 225, 132, GRAY, 1.4, head=7))
    o.append(note(232, 115, "Laplace", 11, anchor="start", color=GRAY))
    o.append(note(345, 205, "Convolution in time becomes plain multiplication in s.", 12))
    write("ss5-conv-product", svg(690, 220, "\n".join(o)))


def periodic():
    o = []
    X, Y, p = ax(40, 45, 600, 110, 0, 6.2, 0, 1.3, "t", "", xt=[(1, "1"), (2, "2 = T"), (3, "3"), (4, "4 = 2T"), (6, "6 = 3T")], yt=[(1, "1")])
    o += p
    cols = [BLUE, GREEN, ORANGE]
    for k in range(3):
        x0 = 2 * k
        o.append(poly([(X(x0), Y(0)), (X(x0), Y(1)), (X(x0 + 1), Y(1)), (X(x0 + 1), Y(0)), (X(x0 + 2), Y(0))], cols[k], 2.4))
        o.append(note(X(x0 + 0.5), Y(1) - 14, ["first period: F₁(s)", "copy delayed by T", "copy delayed by 2T"][k], 11, color=cols[k]))
        o.append(note(X(x0 + 1), 185, ["F₁(s)", "+ F₁(s)·(delay T)", "+ F₁(s)·(delay 2T)"][k], 11, color=cols[k]))
    o.append(note(345, 215, "A periodic signal = its first period + the same piece delayed by T, 2T, 3T, … (a geometric series in s).", 12))
    write("ss5-periodic", svg(690, 230, "\n".join(o)))


# ---------------------------------------------------------------- lesson 3
def pf_split():
    o = []
    o.append(tbox(20, 60, 200, 110, ["F(s) = 2 / ((s + 1)(s + 3))"], PURPLE, PURPLE, 12))
    o.append(vec(200, 75, 240, 55, CC, 1.4, head=7))
    o.append(vec(200, 95, 240, 125, CC, 1.4, head=7))
    o.append(note(245, 50, "1/(s + 1) → e⁻ᵗ", 13, color=BLUE, anchor="start", weight="600"))
    o.append(note(245, 130, "−1/(s + 3) → −e⁻³ᵗ", 13, color=RED, anchor="start", weight="600"))
    o.append(note(110, 140, "one hard fraction", 11, color=PURPLE))
    o.append(note(300, 165, "two easy ones from the table", 11))
    X, Y, p = ax(430, 30, 220, 160, 0, 3, -1.1, 1.1, "t", "", xt=[(1, "1"), (2, "2"), (3, "3")], yt=[(1, "1"), (-1, "−1")])
    o += p
    o.append(cv(lambda t: E(-t), 0, 3, X, Y, BLUE, 1.6, "5 4"))
    o.append(cv(lambda t: -E(-3 * t), 0, 3, X, Y, RED, 1.6, "5 4"))
    o.append(cv(lambda t: E(-t) - E(-3 * t), 0, 3, X, Y, GREEN, 2.6))
    o.append(note(X(1.2), Y(0.52), "sum: f(t) = e⁻ᵗ − e⁻³ᵗ", 12, color=GREEN, anchor="start", weight="600"))
    o.append(note(345, 228, "Like a prism splitting white light into colours: partial fractions split F(s) into one simple term per pole.", 12))
    write("ss5-pf-split", svg(690, 242, "\n".join(o)))


def coverup():
    o = []

    def row(y, cover_first, sval, res, col):
        o.append(note(40, y, "A =" if cover_first else "B =", 14, anchor="start", color=col, weight="600"))
        o.append(note(150, y - 14, "2", 15))
        o.append(cline(85, y, 215, y, CC, 1.4))
        o.append(note(120, y + 16, "(s + 1)", 14))
        o.append(note(180, y + 16, "(s + 3)", 14))
        bx = 92 if cover_first else 152
        o.append(rbox(bx, y + 3, bx + 58, y + 29, col, col, op=1.0, r=4))
        o.append(note(bx + 28, y + 16, "covered", 10, color="#ffffff", weight="700"))
        o.append(vec(235, y, 300, y, CC, 1.4, head=7))
        o.append(note(268, y - 12, "put s = " + sval, 11, color=col))
        o.append(note(320, y, res, 14, anchor="start", color=col, weight="600"))
    row(60, True, "−1", "2 / (−1 + 3) = 2/2 = 1", BLUE)
    row(150, False, "−3", "2 / (−3 + 1) = 2/(−2) = −1", RED)
    o.append(note(345, 215, "Cover the factor of the pole you want, put s = that pole in what is left. Every other term dies there.", 12))
    write("ss5-coverup", svg(690, 230, "\n".join(o)))


def repeated():
    o = []
    X, Y, p = ax(50, 40, 380, 160, 0, 5, 0, 1.75, "t", "", xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")], yt=[(1, "1")])
    o += p
    o.append(cv(lambda t: E(-t), 0, 5, X, Y, BLUE, 1.6, "5 4"))
    o.append(cv(lambda t: 2 * t * E(-t), 0, 5, X, Y, RED, 1.6, "5 4"))
    o.append(cv(lambda t: (1 + 2 * t) * E(-t), 0, 5, X, Y, GREEN, 2.6))
    o.append(dot(X(1), Y(2 * E(-1)), 4, RED))
    o.append(note(X(1.6), Y(1.62), "red: 2te⁻ᵗ, peak (dot) at t = 1/a = 1", 11, color=RED, anchor="start"))
    o.append(note(X(0.62), Y(0.4), "e⁻ᵗ", 12, color=BLUE, anchor="start"))
    o.append(note(X(2.2), Y((1 + 4.4) * E(-2.2)) - 12, "h(t) = (1 + 2t)e⁻ᵗ", 12, color=GREEN, anchor="start", weight="600"))
    o.append(lines(570, 70, ["a double pole at −1", "gives TWO terms:", "", "1/(s + 1) → e⁻ᵗ", "1/(s + 1)² → te⁻ᵗ", "",
                             "t·e⁻ᵗ first rises", "(the t wins), then falls", "(the e⁻ᵗ wins)"], 12))
    write("ss5-repeated", svg(690, 240, "\n".join(o)))


def complex_poles():
    o = []
    cx, cy, sc = 120, 140, 32
    S, p = splane(cx, cy, sc, (-2.4, 1.5), (-2.6, 2.6))
    o += p
    for w in (2, -2):
        o.append(pole(*S(-1, w), RED))
        o.append(cline(S(-1, w)[0], S(-1, w)[1], S(0, w)[0], S(0, w)[1], GRAY, 1, "3 3"))
    o.append(cline(S(-1, 0)[0], cy, S(-1, 2)[0], S(-1, 2)[1], GRAY, 1, "3 3"))
    o.append(note(S(-1, 0)[0], cy + 14, "−1", 11))
    o.append(note(cx + 8, S(0, 2)[1], "j2", 11, anchor="start"))
    o.append(note(cx + 8, S(0, -2)[1], "−j2", 11, anchor="start"))
    o.append(note(120, 18, "poles −1 ± j2", 13, color=RED, weight="600"))
    o.append(lines(120, 250, ["real part −1 → decays like e⁻ᵗ", "imaginary part 2 → waves at 2 rad/s"], 11))
    X, Y, p = ax(290, 55, 360, 160, 0, 4.5, -1.5, 1.5, "t", "", xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], yt=[(1, "1"), (-1, "−1")])
    o += p
    r2 = math.sqrt(2)
    o.append(cv(lambda t: r2 * E(-t), 0, 4.5, X, Y, GRAY, 1.0, "3 3"))
    o.append(cv(lambda t: -r2 * E(-t), 0, 4.5, X, Y, GRAY, 1.0, "3 3"))
    o.append(cv(lambda t: E(-t) * (math.cos(2 * t) + math.sin(2 * t)), 0, 4.5, X, Y, RED, 2.4, None, 300))
    o.append(note(X(0.9), Y(1.2), "envelope ±√2·e⁻ᵗ", 11, color=GRAY, anchor="start"))
    o.append(note(470, 18, "f(t) = e⁻ᵗ(cos 2t + sin 2t)", 13, color=RED, weight="600"))
    o.append(note(470, 250, "starts at f(0) = 1, swings at 2 rad/s inside a shrinking envelope", 11))
    write("ss5-complex", svg(690, 278, "\n".join(o)))


def delay_inverse():
    o = []
    X, Y, p = ax(60, 40, 520, 130, 0, 6, 0, 1.15, "t", "", xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5"), (6, "6")], yt=[(1, "1")])
    o += p
    o.append(cv(lambda t: E(-t), 0, 6, X, Y, BLUE, 1.6, "5 4"))
    o.append(cline(X(0), Y(0), X(2), Y(0), RED, 2.6))
    o.append(cv(lambda t: E(-(t - 2)), 2, 6, X, Y, RED, 2.6))
    o.append(vec(X(0.15), Y(1.02), X(1.85), Y(1.02), GRAY, 1.4, head=7))
    o.append(note(X(1), Y(1.02) - 12, "slide by 2", 11, color=GRAY))
    o.append(note(X(0.45), Y(0.8), "e⁻ᵗ u(t)", 12, color=BLUE, anchor="start"))
    o.append(note(X(2.7), Y(0.6), "e⁻⁽ᵗ⁻²⁾ u(t − 2) ← e⁻²ˢ/(s + 1)", 12, color=RED, anchor="start", weight="600"))
    o.append(note(345, 208, "1/(s + 1) gives e⁻ᵗ u(t). For e⁻²ˢ/(s + 1): put e⁻²ˢ aside, invert the rest, then slide the answer 2 s right.", 12))
    write("ss5-delay-inverse", svg(690, 222, "\n".join(o)))


# ---------------------------------------------------------------- lesson 4
def weight_window():
    o = []
    X, Y, p = ax(60, 45, 520, 160, 0, 4, 0, 4.3, "t", "", xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], yt=[(1, "1"), (4, "4")])
    o += p
    for s, col, lab, at in ((0.5, BLUE, "s = 0.5: weight spread far out", 2.6), (1.5, GREEN, "s = 1.5", 0.9), (4, RED, "s = 4: weight crowded near t = 0⁺", 0.25)):
        o.append(area(lambda t, s=s: s * E(-s * t), 0, 4, X, Y, col, 0.08))
        o.append(cv(lambda t, s=s: s * E(-s * t), 0, 4, X, Y, col, 2.2, None, 300))
        o.append(note(X(at) + 8, Y(s * E(-s * at)) - 10, lab, 12, color=col, anchor="start", weight="600"))
    o.append(note(320, 22, "The weight s·e⁻ˢᵗ always has area 1. sF(s) = ∫ f(t)·(s·e⁻ˢᵗ) dt is a weighted average of f(t).", 12))
    o.append(note(320, 240, "s → ∞: the average only sees f near 0⁺ (initial value).   s → 0: it sees only the far end (final value).", 12))
    write("ss5-weight-window", svg(690, 255, "\n".join(o)))


def ivt_proof():
    o = []
    X, Y, p = ax(40, 50, 250, 130, -0.6, 3, -0.6, 3.4, "t", "", xt=[(1, "1"), (2, "2")], yt=[])
    o += p
    o.append(cline(X(-0.6), Y(1), X(0), Y(1), BLUE, 2.4))
    o.append(cv(lambda t: 1 + 2 * E(-2 * t), 0, 3, X, Y, BLUE))
    o.append(circle(X(0), Y(3), 4, BLUE, width=1.8))
    o.append(dot(X(0), Y(1), 4, BLUE))
    o.append(note(X(0) + 8, Y(3), "f(0⁺) = 3", 11, color=BLUE, anchor="start"))
    o.append(note(X(-0.3), Y(1) - 14, "f(0⁻) = 1", 11, color=BLUE))
    o.append(note(170, 25, "f(t): jumps from 1 to 3 at t = 0", 13, color=BLUE, weight="600"))
    X2, Y2, p = ax(400, 50, 250, 130, -0.6, 3, -4.2, 2.6, "t", "", xt=[(1, "1"), (2, "2")], yt=[])
    o += p
    o.append(impulse(X2(0), Y2(0), Y2(2.4), GREEN, 2.4))
    o.append(note(X2(0) + 8, Y2(2.2), "jump: 2·δ(t)", 11, color=GREEN, anchor="start"))
    o.append(cv(lambda t: -4 * E(-2 * t), 0.001, 3, X2, Y2, RED))
    o.append(note(X2(0.6), Y2(-2.4), "smooth part of f′", 11, color=RED, anchor="start"))
    o.append(cv(lambda t: 2.0 * E(-6 * t), 0, 3, X2, Y2, PURPLE, 1.4, "5 4"))
    o.append(note(X2(0.75), Y2(0.9), "e⁻ˢᵗ for a large s", 11, color=PURPLE, anchor="start"))
    o.append(note(525, 25, "f′(t) and the factor e⁻ˢᵗ", 13, weight="600"))
    o.append(note(345, 215, "As s → ∞, e⁻ˢᵗ wipes out the smooth part but not the impulse sitting AT t = 0 (there e⁻ˢᵗ = 1).", 12))
    o.append(note(345, 235, "So ∫ f′e⁻ˢᵗ dt → size of the jump = f(0⁺) − f(0⁻). That is the whole initial value theorem.", 12))
    write("ss5-ivt-proof", svg(690, 250, "\n".join(o)))


def ivt_degree():
    o = []
    panels = [("gap 2 or more: starts at 0", lambda t: 2.5 - 5 * E(-t) + 2.5 * E(-2 * t), "5/(s(s² + 3s + 2))", (0, 3.3), BLUE, None),
              ("gap 1: starts at 3 (= 3/1)", lambda t: -E(-3 * t) + 4 * E(-7 * t), "(3s + 5)/(s² + 10s + 21)", (-0.4, 3.3), GREEN, None),
              ("gap 0: impulse at 0, then 1", lambda t: E(-t), "(s + 2)/(s + 1) = 1 + 1/(s + 1)", (0, 3.3), RED, True)]
    for k, (title, f, fs, (lo, hi), col, imp) in enumerate(panels):
        ox = 30 + k * 225
        X, Y, p = ax(ox, 50, 170, 110, 0, 3, lo, hi, "t", "", xt=[(1, "1"), (2, "2")], yt=[(1, "1"), (3, "3")] if k < 2 else [(1, "1")])
        o += p
        o.append(cv(f, 0, 3, X, Y, col))
        if imp:
            o.append(impulse(X(0) + 2, Y(0), Y(3.1), col, 2.2))
            o.append(note(X(0) + 10, Y(3.0), "δ(t)", 11, color=col, anchor="start"))
        o.append(dot(X(0), Y(f(0)), 4, col))
        o.append(note(ox + 95, 28, title, 12, color=col, weight="600"))
        o.append(note(ox + 95, 198, fs, 11, color=col))
    o.append(note(345, 225, "Degree gap = (degree of denominator) − (degree of numerator). It decides how the signal starts.", 12))
    write("ss5-ivt-degree", svg(690, 240, "\n".join(o)))


def fvt_cases():
    o = []
    cases = [("valid: settles", "10/(s(s + 5))", [(-5, 0)], [], GREEN, lambda t: 2 - 2 * E(-5 * t), (-0.5, 3.0), "y(∞) = 2 = formula ✓", None),
             ("poles on jω axis", "2/(s² + 4)", [(0, 2), (0, -2)], [], ORANGE, lambda t: math.sin(2 * t), (-1.3, 1.6), "formula says 0 ✗", 0),
             ("pole in right half", "1/(s(s − 1))", [(1, 0)], [], RED, lambda t: E(t) - 1, (-1.3, 3.0), "formula says −1 ✗", -1),
             ("F has a double pole at 0", "1/s²  (ramp)", [(0, 0)], [], PURPLE, lambda t: t, (-0.3, 3.0), "formula says ∞: no value ✗", None)]
    for k, (title, fs, ps, dbl, col, f, (lo, hi), verdict, fv) in enumerate(cases):
        cx = 88 + k * 172
        o.append(note(cx, 20, title, 12, color=col, weight="700"))
        o.append(note(cx, 38, "F(s) = " + fs, 11))
        sc = 15
        S, p = splane(cx, 100, sc, (-3.8, 2.4), (-2.6, 2.6), 10)
        o += p
        o.append(shade(cx - 3.8 * sc, 100 - 2.6 * sc, cx, 100 + 2.6 * sc, GREEN, 0.10))
        for sg, w in ps:
            x, y = S(sg if sg > -3.8 else -3.6, w)
            o.append(pole(x, y, col, 4.5, 2.0))
        for sg, w in dbl:
            x, y = S(sg, w)
            o.append(pole(x - 3, y, col, 4.5, 2.0) + pole(x + 3, y, col, 4.5, 2.0))
        o.append(note(cx, 152, "poles of sF(s)", 10, color=GRAY))
        X, Y, p = ax(cx - 62, 172, 120, 90, 0, 3, lo, hi, "t", "", xt=[], yt=[])
        o += p
        tend = 3.0
        while f(tend) > hi:
            tend -= 0.01
        o.append(cv(f, 0, tend, X, Y, col, 2.2, None, 200, lo=lo, hi=hi))
        if fv is not None:
            o.append(cline(X(0), Y(fv), X(3), Y(fv), col, 1.2, "4 3"))
        if k == 0:
            o.append(cline(X(0), Y(2), X(3), Y(2), col, 1.2, "4 3"))
        o.append(note(cx, 290, verdict, 11, color=col, weight="600"))
    o.append(note(345, 316, "Shaded = open left half. Final value theorem is safe only if every pole of sF(s) is in the shaded part.", 12))
    write("ss5-fvt-cases", svg(690, 330, "\n".join(o)))


# ---------------------------------------------------------------- lesson 5
def ode_to_h():
    o = []
    boxes = [("dy/dt + 3y = 2x", "differential equation", BLUE),
             ("sY + 3Y = 2X", "d/dt → s (rest at 0⁻)", PURPLE),
             ("H(s) = 2/(s + 3)", "H = Y/X", GREEN),
             ("h(t) = 2e⁻³ᵗ u(t)", "inverse transform", RED)]
    for k, (eq, cap, col) in enumerate(boxes):
        x1 = 15 + k * 170
        o.append(rbox(x1, 50, x1 + 150, 100, col, col, op=0.10, r=6))
        o.append(note(x1 + 75, 75, eq, 13, color=col, weight="600"))
        o.append(note(x1 + 75, 118, cap, 11))
        if k < 3:
            o.append(vec(x1 + 152, 75, x1 + 168, 75, CC, 1.4, head=6))
    o.append(note(345, 25, "From a differential equation to the impulse response, in four moves", 13, weight="600"))
    o.append(note(345, 150, "Calculus (derivatives) becomes algebra (multiplying by s); the algebra is solved; then we come back to time.", 12))
    write("ss5-ode-to-h", svg(690, 165, "\n".join(o)))


def impulse_step():
    o = []
    X, Y, p = ax(40, 50, 250, 130, 0, 2, 0, 2.2, "t", "", xt=[(1 / 3, "1/3"), (1, "1"), (2, "2")], yt=[(2, "2")])
    o += p
    o.append(area(lambda t: 2 * E(-3 * t), 0, 0.6, X, Y, GREEN, 0.25))
    o.append(cv(lambda t: 2 * E(-3 * t), 0, 2, X, Y, BLUE))
    o.append(note(165, 25, "impulse response h(t) = 2e⁻³ᵗ", 13, color=BLUE, weight="600"))
    o.append(note(X(0.65) + 6, Y(0.55), "area up to t", 11, color=GREEN, anchor="start"))
    X2, Y2, p = ax(400, 50, 250, 130, 0, 2, 0, 0.8, "t", "", xt=[(1 / 3, "1/3"), (1, "1"), (2, "2")], yt=[(2 / 3, "2/3")])
    o += p
    o.append(cline(X2(0), Y2(2 / 3), X2(2), Y2(2 / 3), GRAY, 1, "4 3"))
    o.append(cv(lambda t: 2 / 3 * (1 - E(-3 * t)), 0, 2, X2, Y2, GREEN))
    o.append(dot(X2(0.6), Y2(2 / 3 * (1 - E(-1.8))), 4, GREEN))
    o.append(note(525, 25, "step response = (2/3)(1 − e⁻³ᵗ)", 13, color=GREEN, weight="600"))
    o.append(note(X2(0.35), Y2(2 / 3) - 12, "final value 2/3 = H(0) = dc gain", 11, color=GRAY, anchor="start"))
    o.append(note(345, 215, "Step response = running area of h(t)  (in s: H(s)/s).   h(t) = slope of the step response  (in s: × s).", 12))
    write("ss5-impulse-step", svg(690, 230, "\n".join(o)))


def pole_shapes():
    o = []
    cases = [("real, left half", [(-1.5, 0)], lambda t: E(-1.5 * t), GREEN, "decays: stable"),
             ("at the origin", [(0, 0)], lambda t: 1.0, ORANGE, "stays constant"),
             ("real, right half", [(1, 0)], lambda t: E(1.0 * t) / E(2.5), RED, "grows: unstable"),
             ("complex, left half", [(-0.7, 2), (-0.7, -2)], lambda t: E(-0.7 * t) * math.cos(6 * t), GREEN, "decaying ringing: stable"),
             ("on the jω axis", [(0, 2), (0, -2)], lambda t: math.cos(6 * t), ORANGE, "rings for ever: marginal"),
             ("complex, right half", [(0.6, 2), (0.6, -2)], lambda t: E(0.6 * t) * math.cos(6 * t) / E(1.5), RED, "growing ringing: unstable")]
    for k, (title, ps, f, col, verdict) in enumerate(cases):
        r, c = divmod(k, 3)
        x0, y0 = 10 + c * 222, 20 + r * 175
        o.append(note(x0 + 105, y0 + 8, title, 12, color=col, weight="700"))
        cx, cy, sc = x0 + 50, y0 + 85, 18
        S, p = splane(cx, cy, sc, (-2.3, 1.6), (-2.6, 2.6), 10)
        o += p
        for sg, w in ps:
            o.append(pole(*S(sg, w), col, 4.5, 2.0))
        X, Y, p = ax(x0 + 112, y0 + 45, 95, 80, 0, 2.5, -1.15, 1.15, "t", "", xt=[], yt=[], origin=False)
        o += p
        o.append(cv(f, 0, 2.5, X, Y, col, 2.0, None, 250, lo=-1.15, hi=1.15))
        o.append(note(x0 + 105, y0 + 150, verdict, 11, color=col))
    write("ss5-pole-shapes", svg(700, 375, "\n".join(o)))


def forced_natural():
    o = []
    X, Y, p = ax(60, 45, 430, 160, 0, 2, -0.75, 0.85, "t", "", xt=[(1 / 3, "1/3"), (1, "1"), (2, "2")], yt=[(2 / 3, "2/3"), (-2 / 3, "−2/3")])
    o += p
    o.append(cline(X(0), Y(2 / 3), X(2), Y(2 / 3), GREEN, 2.0, "6 4"))
    o.append(cv(lambda t: -2 / 3 * E(-3 * t), 0, 2, X, Y, RED, 2.0, "6 4"))
    o.append(cv(lambda t: 2 / 3 * (1 - E(-3 * t)), 0, 2, X, Y, BLUE, 2.8))
    o.append(lines(605, 70, ["forced part 2/3", "from the input's", "pole at s = 0"], 12, color=GREEN))
    o.append(lines(605, 140, ["natural part −(2/3)e⁻³ᵗ", "from the system's", "pole at s = −3"], 12, color=RED))
    o.append(note(X(1.0), Y(0.5), "total y(t)", 12, color=BLUE, anchor="start", weight="600"))
    o.append(note(345, 240, "Every response = (terms from the input's poles) + (terms from the system's poles, the natural modes).", 12))
    write("ss5-forced-natural", svg(700, 255, "\n".join(o)))


def moving_avg():
    o = []
    X, Y, p = ax(50, 50, 560, 150, 0, 4, -1.2, 1.2, "t", "", xt=[(0.5, "T/2"), (1, "T"), (2, "2T"), (3, "3T"), (4, "4T")], yt=[(1, "1")])
    o += p
    w = PI  # input period 2T with T = 1
    o.append(shade(X(1.5), Y(1.2), X(2.5), Y(-1.2), ORANGE, 0.12))
    o.append(note((X(1.5) + X(2.5)) / 2, Y(1.2) - 8, "window of width T", 11, color=ORANGE))
    o.append(cv(lambda t: math.sin(w * t), 0, 4, X, Y, BLUE, 2.0, None, 300))
    o.append(cv(lambda t: (2 / PI) * math.sin(w * (t - 0.5)), 0.0, 4, X, Y, RED, 2.4, None, 300))
    o.append(vec(X(0.5), Y(1.08), X(1.0), Y(1.08), GRAY, 1.2, head=6))
    o.append(note(X(0.75), Y(1.08) - 10, "lag T/2", 10, color=GRAY))
    o.append(note(330, 25, "blue: input sine of period 2T.   red: its moving average over a window of width T.", 12, weight="600"))
    o.append(note(330, 228, "The output is the input delayed by T/2 = a quarter of the period = 90°, and shrunk to 2/π ≈ 0.64.", 12))
    write("ss5-moving-avg", svg(690, 245, "\n".join(o)))


def cascade_tri():
    o = []
    X, Y, p = ax(60, 40, 440, 170, 0, 3, -2.1, 2.3, "t", "", xt=[(1, "1"), (2, "2"), (3, "3")], yt=[(1, "1"), (2, "2"), (-2, "−2")])
    o += p
    o.append(cv(lambda t: t, 0, 2.25, X, Y, BLUE, 1.5, "5 4"))
    o.append(cv(lambda t: -2 * max(t - 1, 0), 0, 2.03, X, Y, RED, 1.5, "5 4"))
    o.append(cv(lambda t: max(t - 2, 0), 0, 3, X, Y, GREEN, 1.5, "5 4"))
    o.append(poly([(X(0), Y(0)), (X(1), Y(1)), (X(2), Y(0)), (X(3), Y(0))], PURPLE, 3.0))
    o.append(note(X(1), Y(0.45), "peak 1 at t = 1", 12, color=PURPLE, weight="600"))
    o.append(note(560, 60, "blue: t·u(t)", 12, color=BLUE, anchor="start"))
    o.append(note(560, 80, "red: −2(t − 1)u(t − 1)", 12, color=RED, anchor="start"))
    o.append(note(560, 100, "green: (t − 2)u(t − 2)", 12, color=GREEN, anchor="start"))
    o.append(note(560, 120, "purple: their sum", 12, color=PURPLE, anchor="start", weight="600"))
    o.append(note(560, 155, "(1 − e⁻ˢ)²/s²", 12, anchor="start"))
    o.append(note(560, 175, "= (1 − 2e⁻ˢ + e⁻²ˢ)/s²", 12, anchor="start"))
    o.append(note(345, 245, "Two unit pulses in cascade: H = G·G. Each term of G² is a delayed ramp; together they draw a triangle.", 12))
    write("ss5-cascade-tri", svg(720, 260, "\n".join(o)))


FIGS = {
    "ss5-damping": damping, "ss5-splane": splane_fig, "ss5-step-area": step_area, "ss5-roc-same": roc_same,
    "ss5-roc-types": roc_types,
    "ss5-time-shift": time_shift, "ss5-s-shift": s_shift, "ss5-scaling": scaling, "ss5-diff-jump": diff_jump,
    "ss5-integral-area": integral_area, "ss5-conv-product": conv_product, "ss5-periodic": periodic,
    "ss5-pf-split": pf_split, "ss5-coverup": coverup, "ss5-repeated": repeated, "ss5-complex": complex_poles,
    "ss5-delay-inverse": delay_inverse,
    "ss5-weight-window": weight_window, "ss5-ivt-proof": ivt_proof, "ss5-ivt-degree": ivt_degree, "ss5-fvt-cases": fvt_cases,
    "ss5-ode-to-h": ode_to_h, "ss5-impulse-step": impulse_step, "ss5-pole-shapes": pole_shapes,
    "ss5-forced-natural": forced_natural, "ss5-moving-avg": moving_avg, "ss5-cascade-tri": cascade_tri,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
