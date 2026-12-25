"""Figures for Signals & Systems, Chapter 1 (notes and questions).
Run: python3 build_figures.py   (writes the .svg files next to this script)
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import plot, svg, text  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def curve(f, a, b, n=80):
    return [(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def title(x, y, s):
    return text(x, y, s, size=13, italic=True)


# ---------------- notes ----------------

# Even and odd parts of the unit step
save("sg1-even-odd-step", svg(
    760, 165,
    plot([[(-2, 0), (0, 0)], [(0, 1), (2, 1)]], xmin=-2.2, xmax=2.2, ymin=-1.2, ymax=1.3, w=250, h=150, ylabel="u(t)",
         yticks=[(1, "1")], label_origin=False),
    plot([[(-2, 0.5), (2, 0.5)]], xmin=-2.2, xmax=2.2, ymin=-1.2, ymax=1.3, w=250, h=150, ox=255, ylabel="x_e(t)",
         notes=[(0.12, 0.72, "½", "start")], label_origin=False),
    plot([[(-2, -0.5), (0, -0.5)], [(0, 0.5), (2, 0.5)]], xmin=-2.2, xmax=2.2, ymin=-1.2, ymax=1.3, w=250, h=150, ox=510,
         ylabel="x_o(t)", notes=[(0.12, 0.72, "½", "start"), (0.12, -0.5, "−½", "start")], label_origin=False),
    text(253, 40, "=", size=20), text(508, 40, "+", size=20)))

# The four basic signals
save("sg1-basic-signals", svg(
    760, 160,
    plot([[(-1.5, 0), (0, 0)], [(0, 1), (2, 1)]], xmin=-1.6, xmax=2.2, ymin=-1.2, ymax=1.5, w=190, h=150, ylabel="u(t)",
         yticks=[(1, "1")], label_origin=False),
    plot([[(-1.5, 0), (0, 0), (1.4, 1.4)]], xmin=-1.6, xmax=2.2, ymin=-1.2, ymax=1.5, w=190, h=150, ox=190, ylabel="r(t)",
         xticks=[(1, "1")], yticks=[(1, "1")], guides=[((1, 0), (1, 1)), ((0, 1), (1, 1))], label_origin=False),
    plot([[(-1.5, 0), (2, 0)]], xmin=-1.6, xmax=2.2, ymin=-1.2, ymax=1.5, w=190, h=150, ox=380, ylabel="δ(t)",
         impulses=[(0, 1.2, "(1)")], label_origin=False),
    plot([[(-1.5, -1), (0, -1)], [(0, 1), (2, 1)]], xmin=-1.6, xmax=2.2, ymin=-1.2, ymax=1.5, w=190, h=150, ox=570,
         ylabel="sgn(t)", yticks=[(1, "1")], notes=[(0.25, -1.0, "−1", "start")], label_origin=False)))

# Discrete impulse and step
save("sg1-dt-impulse-step", svg(
    560, 150,
    plot([[(-4, 0), (4, 0)]], xmin=-4.3, xmax=4.3, ymin=-0.3, ymax=1.3, w=270, h=140, xlabel="n", ylabel="δ[n]",
         stems=[(0, 1)], xticks=[(k, str(k)) for k in (-3, -2, -1, 1, 2, 3)], label_origin=True),
    plot([[(-4, 0), (4, 0)]], xmin=-4.3, xmax=4.3, ymin=-0.3, ymax=1.3, w=270, h=140, ox=285, xlabel="n", ylabel="u[n]",
         stems=[(k, 1) for k in range(0, 5)], xticks=[(k, str(k)) for k in (-3, -2, -1, 1, 2, 3)], label_origin=True)))

# Trapezoid from ramps
save("sg1-trapezoid", svg(
    560, 165,
    plot([[(0, 0), (1, 0), (2, 1), (3, 1), (4, 0), (5, 0)]], xmax=5.3, ymin=-0.2, ymax=1.4, w=280, h=150, ylabel="x(t)",
         xticks=[(k, str(k)) for k in (1, 2, 3, 4)], yticks=[(1, "1")], guides=[((0, 1), (2, 1))]),
    plot([[(0, 0), (1, 0), (2.7, 1.7)], [(0, 0), (2, 0), (2.9, -0.9)], [(0, 0), (3, 0), (3.9, -0.9)], [(0, 0), (4, 0), (5, 1)]],
         xmax=5.3, ymin=-1.0, ymax=1.8, w=280, h=150, ox=280, ylabel="ramps",
         xticks=[(k, str(k)) for k in (1, 2, 3, 4)],
         notes=[(1.35, 1.25, "+r(t−1)", "end"), (2.0, -0.75, "−r(t−2)", "end"), (3.95, -0.75, "−r(t−3)", "start"),
                (4.75, 1.15, "+r(t−4)", "end")])))

# Time operations on a pulse that rises then falls (a right-angled triangle shape makes reversal visible)
base = [(0, 0), (0, 1), (2, 0)]
save("sg1-operations", svg(
    760, 165,
    plot([[(-2.5, 0), (0, 0), (0, 1), (2, 0), (3.5, 0)]], xmin=-2.6, xmax=3.6, ymin=-0.2, ymax=1.4, w=190, h=150,
         ylabel="x(t)", xticks=[(2, "2")], yticks=[(1, "1")], label_origin=False),
    plot([[(-2.5, 0), (1, 0), (1, 1), (3, 0), (3.5, 0)]], xmin=-2.6, xmax=3.6, ymin=-0.2, ymax=1.4, w=190, h=150, ox=190,
         ylabel="x(t − 1)", xticks=[(1, "1"), (3, "3")], yticks=[(1, "1")], label_origin=False),
    plot([[(-2.5, 0), (-2, 0), (0, 1), (0, 0), (3.5, 0)]], xmin=-2.6, xmax=3.6, ymin=-0.2, ymax=1.4, w=190, h=150, ox=380,
         ylabel="x(−t)", xticks=[(-2, "−2")], yticks=[(1, "1")], label_origin=False),
    plot([[(-2.5, 0), (0, 0), (0, 1), (1, 0), (3.5, 0)]], xmin=-2.6, xmax=3.6, ymin=-0.2, ymax=1.4, w=190, h=150, ox=570,
         ylabel="x(2t)", xticks=[(1, "1")], yticks=[(1, "1")], label_origin=False)))

# ---------------- questions ----------------

# GATE 2010 Q50: f(t) unit pulse on (0, 1); g(t) unit pulse on (3, 5)
save("q-gate2010-50", svg(
    560, 150,
    plot([[(0, 0), (0, 1), (1, 1), (1, 0), (2, 0)]], xmax=2.2, ymin=-0.2, ymax=1.4, w=220, h=140, ylabel="f(t)",
         xticks=[(1, "1")], yticks=[(1, "1")]),
    plot([[(0, 0), (3, 0), (3, 1), (5, 1), (5, 0), (6, 0)]], xmax=6.4, ymin=-0.2, ymax=1.4, w=320, h=140, ox=240,
         ylabel="g(t)", xticks=[(3, "3"), (5, "5")], yticks=[(1, "1")])))

# GATE 2014 S1 Q33: 1 on (0, T), drops to 0 at T, ramps to 1 at 2T, then 1
save("q-gate2014-s1-33", svg(
    330, 160,
    plot([[(0, 1), (1, 1), (1, 0), (2, 1), (3, 1)]], xmax=3.2, ymin=-0.2, ymax=1.4, w=330, h=150, ylabel="x(t)",
         xticks=[(1, "T"), (2, "2T")], yticks=[(1, "1")], guides=[((0, 1), (0, 0))])))

# GATE 2017 Set-2 Q23: 4 for 1 s, -2 for 2 s, 0 for 1 s; period 4 s (drawn from -3.3 to 4.7)
pts = [(-3.6, 4), (-3.3, 4), (-3.3, -2), (-1.3, -2), (-1.3, 0), (-0.3, 0), (-0.3, 4), (0.7, 4), (0.7, -2), (2.7, -2),
       (2.7, 0), (3.7, 0), (3.7, 4), (4.7, 4), (4.7, -2), (5.0, -2)]
save("q-gate2017-s2-23", svg(
    560, 200,
    plot([pts], xmin=-3.8, xmax=5.2, ymin=-3.3, ymax=4.8, w=560, h=190, ylabel="f(t)",
         xticks=[(-3.3, "−3.3"), (-1.3, "−1.3"), (-0.3, "−0.3"), (0.7, "0.7"), (2.7, "2.7"), (3.7, "3.7"), (4.7, "4.7")],
         yticks=[(4, "4"), (-2, "−2")], label_origin=False, xtick_y=-2.2, left=30)))

# GATE 2021 Q48: full-wave rectified sine clipped at 0.707 Vm
def clipped(th):
    s = abs(math.sin(th))
    return min(s, math.sqrt(0.5))


save("q-gate2021-48", svg(
    560, 180,
    plot([curve(clipped, 0, 3.25 * math.pi, 240)], xmax=3.4 * math.pi, ymin=-0.15, ymax=1.25, w=560, h=170, xlabel="ωt",
         ylabel="v", dashed=[curve(lambda t: abs(math.sin(t)), 0, 3.25 * math.pi, 240)],
         xticks=[(math.pi / 4, "π/4"), (3 * math.pi / 4, "3π/4"), (math.pi, "π"), (2 * math.pi, "2π"), (3 * math.pi, "3π")],
         yticks=[(1, "Vm"), (math.sqrt(0.5), "0.707Vm")], guides=[((0, 1), (math.pi / 2, 1))], left=68)))

# GATE 1995 Q1.5: ramp 0 -> A over (0, T/2), then -A over (T/2, T); two periods
pts = []
for k in range(2):
    pts += [(2 * k, 0), (2 * k + 1, 1), (2 * k + 1, -1), (2 * k + 2, -1)]
save("q-gate1995-1-5", svg(
    360, 160,
    plot([pts], xmax=4.3, ymin=-1.6, ymax=1.4, w=360, h=160, ylabel="e(t)",
         xticks=[(1, "T/2"), (2, "T")], yticks=[(1, "+A"), (-1, "−A")], xtick_y=-1.15)))

# GATE 2002 Q1.24: +100 V on (0, π/3), (2π/3, 4π/3), (5π/3, 2π); −100 V on (π/3, 2π/3) and (4π/3, 5π/3)
p3 = math.pi / 3
pts = [(0, 100), (p3, 100), (p3, -100), (2 * p3, -100), (2 * p3, 100), (4 * p3, 100), (4 * p3, -100), (5 * p3, -100),
       (5 * p3, 100), (6 * p3, 100), (6 * p3, 0)]
save("q-gate2002-1-24", svg(
    440, 190,
    plot([pts], xmax=2.15 * math.pi, ymin=-150, ymax=130, w=440, h=190, xlabel="θ", ylabel="v", xtick_y=-112, left=62,
         xticks=[(p3, "π/3"), (2 * p3, "2π/3"), (math.pi, "π"), (4 * p3, "4π/3"), (5 * p3, "5π/3"), (2 * math.pi, "2π")],
         yticks=[(100, "100 V"), (-100, "−100 V")])))

# GATE 2004 Q31 / APGCL 2023 Q10: ramp 0 -> -6 over (0, T/2), then +6 over (T/2, T); two periods
pts = []
for k in range(2):
    pts += [(2 * k, 0), (2 * k + 1, -6), (2 * k + 1, 6), (2 * k + 2, 6), (2 * k + 2, 0)]
save("q-gate2004-31", svg(
    380, 170,
    plot([pts], xmax=4.3, ymin=-9, ymax=8, w=380, h=170, ylabel="i(t)", left=50,
         xticks=[(1, "T/2"), (2, "T")], yticks=[(6, "6 A"), (-6, "−6 A")], xtick_y=-6.8)))

# GATE 2005 Q33: ramp 0 -> 1 over (0, T/2), zero over (T/2, T); repeats
pts = [(0, 0), (1, 1), (1, 0), (2, 0), (3, 1), (3, 0), (4, 0), (5, 1), (5, 0), (5.3, 0)]
save("q-gate2005-33", svg(
    420, 160,
    plot([pts], xmax=5.5, ymin=-0.2, ymax=1.35, w=420, h=150, ylabel="v(t)",
         xticks=[(1, "T/2"), (2, "T"), (3, "3T/2"), (4, "2T")], yticks=[(1, "1")], guides=[((0, 1), (5, 1))])))

# APDCL 2023 Q65: sawtooth 0 -> 50 A in 4 s, repeating
pts = [(0, 0), (4, 50), (4, 0), (8, 50), (8, 0), (12, 50), (12, 0)]
save("q-apdcl2023-65", svg(
    380, 165,
    plot([pts], xmax=13, ymin=-5, ymax=60, w=380, h=155, xlabel="t (s)", ylabel="i (A)",
         xticks=[(4, "4"), (8, "8"), (12, "12")], yticks=[(50, "50")], guides=[((0, 50), (12, 50))])))

# FOREST 2025 Q8 and EIPED 2024 Q35: sawtooth 0 -> 9 A in 3 s, repeating (one file each: a figure belongs to one question)
pts = [(0, 0), (3, 9), (3, 0), (6, 9), (6, 0), (9, 9), (9, 0), (12, 9), (12, 0)]
for name in ("q-forest2025-8", "q-eiped2024-35"):
    save(name, svg(
        380, 165,
        plot([pts], xmax=13, ymin=-1, ymax=11, w=380, h=155, xlabel="t (s)", ylabel="i (A)",
             xticks=[(3, "3"), (6, "6"), (9, "9"), (12, "12")], yticks=[(9, "9")], guides=[((0, 9), (12, 9))])))


# =====================================================================================
# Concept figures added in the Dec 2026 rewrite (colour carries meaning; lines/text currentColor)
# =====================================================================================
from figkit import BLUE, RED, GREEN, PURPLE, ORANGE, GRAY, TEAL, CC  # noqa: E402
from figkit import ctext, cline, poly, polygon, rbox, tbox, circle, dot, vec, path  # noqa: E402
from bdkit import Diagram  # noqa: E402
from svgkit import arrow_head  # noqa: E402


class Ax:
    """A small graph. (ox, oy) = top-left of the plotting area, w x h its size, in pixels."""

    def __init__(self, ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel="t", ylabel="", origin=True, yaxis_at=0.0):
        self.ox, self.oy, self.w, self.h = ox, oy, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.o = []
        y0 = self.Y(0) if ymin <= 0 <= ymax else self.Y(ymin)
        xa = yaxis_at if (yaxis_at is not None and xmin <= yaxis_at <= xmax) else xmin
        x0 = self.X(xa)
        self.o.append(cline(ox, y0, ox + w + 10, y0, CC, 1.2))
        self.o.append(arrow_head(ox + w + 12, y0, "right"))
        if yaxis_at is not None:
            self.o.append(cline(x0, oy + h, x0, oy - 8, CC, 1.2))
            self.o.append(arrow_head(x0, oy - 10, "up"))
            if ylabel:
                self.o.append(ctext(x0 + 6, oy - 8, ylabel, CC, 12, anchor="start", italic=True))
        if xlabel:
            self.o.append(ctext(ox + w + 16, y0, xlabel, CC, 12, anchor="start", italic=True))
        if origin and yaxis_at is not None:
            self.o.append(ctext(x0 - 7, y0 + 11, "0", CC, 11))

    def X(self, x):
        return self.ox + (x - self.xmin) / (self.xmax - self.xmin) * self.w

    def Y(self, y):
        return self.oy + (self.ymax - y) / (self.ymax - self.ymin) * self.h

    def xt(self, v, lab, color=CC, below=13):
        y0 = self.Y(0) if self.ymin <= 0 <= self.ymax else self.Y(self.ymin)
        self.o.append(cline(self.X(v), y0 - 3, self.X(v), y0 + 3, CC, 1.2))
        self.o.append(ctext(self.X(v), y0 + below, lab, color, 11))
        return self

    def yt(self, v, lab, color=CC, at=0.0):
        x0 = self.X(at)
        self.o.append(cline(x0 - 3, self.Y(v), x0 + 3, self.Y(v), CC, 1.2))
        self.o.append(ctext(x0 - 6, self.Y(v), lab, color, 11, anchor="end"))
        return self

    def pts(self, pts, color=CC, width=2.0, dash=None):
        self.o.append(poly([(self.X(a), self.Y(b)) for a, b in pts], color, width, dash))
        return self

    def fn(self, f, a, b, color=CC, width=2.0, dash=None, n=160):
        return self.pts([(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)], color, width, dash)

    def fill(self, f, a, b, color, op=0.22, n=120, base=0.0):
        top = [(self.X(a + (b - a) * k / n), self.Y(f(a + (b - a) * k / n))) for k in range(n + 1)]
        pts = [(self.X(a), self.Y(base))] + top + [(self.X(b), self.Y(base))]
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.o.append(f'<polygon points="{p}" fill="{color}" fill-opacity="{op}" stroke="none"/>')
        return self

    def guide(self, x1, y1, x2, y2, color=CC):
        self.o.append(cline(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), color, 1, "4 3"))
        return self

    def stems(self, sv, color=CC, r=3.4, width=1.6):
        for n, v in sv:
            self.o.append(cline(self.X(n), self.Y(0), self.X(n), self.Y(v), color, width))
            self.o.append(dot(self.X(n), self.Y(v), r, color))
        return self

    def imp(self, x, hgt, lab="", color=CC, lab_dx=7):
        tip = self.Y(hgt) + (7 if hgt > 0 else -7)
        self.o.append(cline(self.X(x), self.Y(0), self.X(x), tip, color, 2.2))
        hd = arrow_head(self.X(x), self.Y(hgt), "up" if hgt > 0 else "down", size=8)
        self.o.append(hd.replace('fill="currentColor"', f'fill="{color}"'))
        if lab:
            self.o.append(ctext(self.X(x) + lab_dx, self.Y(hgt) + 3, lab, color, 11, anchor="start"))
        return self

    def t(self, x, y, s, color=CC, anchor="middle", size=11, italic=False):
        self.o.append(ctext(self.X(x), self.Y(y), s, color, size, anchor=anchor, italic=italic))
        return self

    def dot(self, x, y, color=CC, r=3.5):
        self.o.append(dot(self.X(x), self.Y(y), r, color))
        return self

    def raw(self, s):
        self.o.append(s)
        return self

    def g(self):
        return "\n".join(self.o)


def cap(x, y, s, color=CC, size=12):
    """A caption under a panel."""
    return ctext(x, y, s, color, size)


def rng(a, b, n=200):
    return [a + (b - a) * k / n for k in range(n + 1)]


# ---------------- Lesson 1: what are signals ----------------
def fig_signal_examples():
    a = Ax(30, 30, 190, 100, 0, 4, -1.2, 1.2, "t", "v(t)")
    a.fn(lambda t: math.sin(2 * math.pi * t), 0, 4, BLUE)
    b = Ax(285, 30, 190, 100, 0, 4, -1.2, 1.2, "t", "speed")
    b.fn(lambda t: 1 - math.exp(-1.4 * t), 0, 4, ORANGE)
    c = Ax(540, 30, 190, 100, 0, 4, -1.2, 1.2, "t", "temperature")
    c.fn(lambda t: 0.35 + 0.35 * math.sin(1.4 * t - 1) + 0.08 * math.sin(7 * t), 0, 4, GREEN)
    write_svg("sg1-signal-examples", svg(
        770, 175, a.g(), b.g(), c.g(),
        cap(125, 160, "mains voltage: repeats 50 times a second", BLUE),
        cap(380, 160, "motor speed after switch-on", ORANGE),
        cap(635, 160, "transformer temperature over a day", GREEN)))


def fig_ct_dt():
    f = lambda t: 0.9 * math.sin(2 * math.pi * t / 6 + 0.6)  # noqa: E731
    a = Ax(40, 30, 280, 110, 0, 8, -1.1, 1.1, "t", "x(t)")
    a.fn(f, 0, 8, BLUE)
    b = Ax(420, 30, 280, 110, 0, 8, -1.1, 1.1, "n", "x[n]")
    b.fn(f, 0, 8, GRAY, 1.2, "4 3")
    b.stems([(k, f(k)) for k in range(0, 9)], BLUE)
    for k in range(1, 9):
        b.xt(k, str(k), below=-10 if f(k) < 0 else 13)
    write_svg("sg1-ct-dt", svg(
        770, 200, a.g(), b.g(),
        cap(180, 165, "continuous time: a value at every instant", BLUE),
        cap(560, 165, "discrete time: one value per sample (dots only)", BLUE),
        ctext(560, 182, "x[n] = x(nTs); the dashed curve is not part of x[n]", GRAY, 11)))


def fig_sampling_ramp():
    a = Ax(60, 25, 420, 150, 0, 2.1, 0, 4.3, "t (s)", "x")
    a.fn(lambda t: 2 * t, 0, 2.1, GRAY, 1.3, "5 4")
    a.stems([(k * 0.5, k) for k in range(4)], BLUE)
    for k in range(1, 4):
        a.yt(k, str(k)).guide(0, k, k * 0.5, k)
    for k, lab in [(0.5, "0.5"), (1, "1"), (1.5, "1.5")]:
        a.xt(k, lab)
    for k in range(4):
        a.t(k * 0.5, -0.75, f"n = {k}", BLUE)
    a.t(0.08, 4.0, "x(t) = 2t (dashed line)", GRAY, "start")
    a.t(0.08, 3.6, "samples every Ts = 0.5 s (dots)", BLUE, "start")
    write_svg("sg1-sampling-ramp", svg(560, 215, a.g()))


def fig_four_kinds():
    f = lambda t: 0.5 + 0.42 * math.sin(2 * math.pi * t / 8) + 0.12 * math.sin(2 * math.pi * t / 3)  # noqa: E731
    q = lambda v: round(v * 4) / 4  # noqa: E731
    panels = []
    spots = [(40, 45), (420, 45), (40, 210), (420, 210)]
    for k, (ox, oy) in enumerate(spots):
        a = Ax(ox, oy, 280, 105, 0, 8, 0, 1.05, "t" if k in (0, 2) else "n", "")
        if k in (2, 3):
            for lv in (0.25, 0.5, 0.75, 1.0):
                a.guide(0, lv, 8, lv, GRAY)
        if k == 0:
            a.fn(f, 0, 8, BLUE)
        elif k == 1:
            a.stems([(n, f(n)) for n in range(9)], BLUE)
        elif k == 2:
            pts = []
            for i in range(80):
                t0, t1 = i * 0.1, (i + 1) * 0.1
                pts += [(t0, q(f(t0))), (t1, q(f(t0)))]
            a.pts(pts, ORANGE)
        else:
            a.stems([(n, q(f(n))) for n in range(9)], ORANGE)
        panels.append(a.g())
    caps = [(180, 170, "CT analog: any time, any value", BLUE), (560, 170, "DT analog: samples, any value", BLUE),
            (180, 335, "CT, values on fixed levels only", ORANGE), (560, 335, "DT digital (ADC output)", ORANGE)]
    write_svg("sg1-four-kinds", svg(770, 350, *panels, *[cap(x, y, s, c) for x, y, s, c in caps],
                                    ctext(385, 12, "time: continuous (left) or discrete (right)   ·   values: any (top) or fixed levels (bottom)", CC, 11)))


def fig_system_box():
    d = Diagram(640, 220)
    b = d.block(320, 45, "system T", w=150, h=44)
    d.wire([(140, 45), b["l"]]); d.wire([b["r"], (500, 45)])
    d.text(130, 45, "input x(t)", anchor="end"); d.text(510, 45, "output y(t) = T{x(t)}", anchor="start")
    rows = [("i(t)", "resistor R", "v(t) = R i(t)"), ("x(t)", "delay 2 s", "y(t) = x(t − 2)"),
            ("x[n]", "running sum", "y[n] = x[0] + … + x[n]")]
    for k, (i, m, o) in enumerate(rows):
        y = 115 + 40 * k
        bb = d.block(320, y, m, w=130, h=28)
        d.wire([(200, y), bb["l"]]); d.wire([bb["r"], (440, y)])
        d.text(190, y, i, anchor="end"); d.text(450, y, o, anchor="start")
    write_svg("sg1-system-box", d.svg())


def write_svg(name, content):
    save(name, content)


fig_signal_examples(); fig_ct_dt(); fig_sampling_ramp(); fig_four_kinds(); fig_system_box()


# ---------------- Lesson 2: kinds of signals ----------------
def fig_even_odd_shapes():
    a = Ax(50, 30, 280, 130, -3.2, 3.2, -1.3, 1.3, "t", "even: cos t")
    a.fn(math.cos, -3.2, 3.2, BLUE)
    a.guide(-2, 0, -2, math.cos(2), BLUE).guide(2, 0, 2, math.cos(2), BLUE)
    a.dot(-2, math.cos(2), BLUE).dot(2, math.cos(2), BLUE).xt(-2, "−2", below=-10).xt(2, "2", below=-10)
    a.t(0.15, -1.2, "x(−2) = x(2): a mirror pair", BLUE, "start")
    b = Ax(430, 30, 280, 130, -3.2, 3.2, -1.3, 1.3, "t", "odd: sin t")
    b.fn(math.sin, -3.2, 3.2, ORANGE)
    b.guide(-1.2, 0, -1.2, math.sin(-1.2), ORANGE).guide(1.2, 0, 1.2, math.sin(1.2), ORANGE)
    b.dot(-1.2, math.sin(-1.2), ORANGE).dot(1.2, math.sin(1.2), ORANGE).xt(-1.2, "−a", below=-10).xt(1.2, "a")
    b.raw(cline(b.X(-1.2), b.Y(math.sin(-1.2)), b.X(1.2), b.Y(math.sin(1.2)), ORANGE, 1, "2 3"))
    b.dot(0, 0, RED)
    b.t(1.4, -1.0, "x(−a) = −x(a); x(0) = 0", ORANGE, "start")
    write_svg("sg1-even-odd-shapes", svg(770, 190, a.g(), b.g(),
                                         cap(190, 182, "fold along the vertical axis: the two halves match", BLUE),
                                         cap(570, 182, "turn half a circle about the origin: it matches", ORANGE)))


def fig_even_odd_exp():
    e = lambda t: math.exp(-t) if t >= 0 else 0.0  # noqa: E731
    a = Ax(35, 30, 210, 120, -3, 3, -0.7, 1.2, "t", "")
    a.fn(e, 0.001, 3, BLUE).pts([(-3, 0), (0, 0)], BLUE).pts([(0, 0), (0, 1)], BLUE, 1.2, "2 2")
    a.fn(lambda t: math.exp(t), -3, -0.001, GRAY, 1.6, "5 3").yt(1, "1")
    a.t(0.35, 0.95, "x(t) = exp(−t) u(t)", BLUE, "start").t(-0.3, 0.95, "x(−t)", GRAY, "end")
    b = Ax(290, 30, 210, 120, -3, 3, -0.7, 1.2, "t", "")
    b.fn(lambda t: 0.5 * math.exp(-abs(t)), -3, 3, GREEN).yt(0.5, "½")
    b.t(0.5, 0.85, "x_e = ½ exp(−|t|)", GREEN, "start")
    c = Ax(545, 30, 210, 120, -3, 3, -0.7, 1.2, "t", "")
    c.fn(lambda t: 0.5 * math.exp(-t), 0.001, 3, PURPLE).fn(lambda t: -0.5 * math.exp(t), -3, -0.001, PURPLE)
    c.pts([(0, -0.5), (0, 0.5)], PURPLE, 1.2, "2 2").yt(0.5, "½")
    c.t(0.5, 0.85, "x_o = ½ sgn(t) exp(−|t|)", PURPLE, "start")
    write_svg("sg1-even-odd-exp", svg(780, 185, a.g(), b.g(), c.g(),
                                      ctext(267, 75, "→", CC, 20), ctext(522, 75, "+", CC, 20),
                                      cap(140, 172, "x(t) and its mirror x(−t)"), cap(395, 172, "even part: average of the two", GREEN),
                                      cap(650, 172, "odd part: half the difference", PURPLE)))


def fig_odd_even_area():
    a = Ax(50, 30, 280, 140, -1.15, 1.15, -1.2, 1.2, "t", "t³ (odd)")
    a.fill(lambda t: t ** 3, 0, 1, GREEN).fill(lambda t: t ** 3, -1, 0, RED)
    a.fn(lambda t: t ** 3, -1.1, 1.1, ORANGE).xt(-1, "−1", below=-10).xt(1, "1")
    a.t(0.65, 0.65, "+¼", GREEN, size=13).t(-0.65, -0.65, "−¼", RED, size=13)
    b = Ax(430, 30, 280, 140, -1.15, 1.15, -0.3, 1.35, "t", "t² (even)")
    b.fill(lambda t: t * t, 0, 1, BLUE).fill(lambda t: t * t, -1, 0, BLUE)
    b.fn(lambda t: t * t, -1.12, 1.12, BLUE).xt(-1, "−1").xt(1, "1")
    b.t(0.72, 0.2, "⅓", BLUE, size=13).t(-0.72, 0.2, "⅓", BLUE, size=13)
    write_svg("sg1-odd-even-area", svg(770, 215, a.g(), b.g(),
                                       cap(190, 200, "odd: the two areas cancel, total 0", ORANGE),
                                       cap(570, 200, "even: the two areas are equal, total ⅔ = 2 × ⅓", BLUE)))


def fig_period_sum():
    a = Ax(50, 25, 640, 170, 0, 4.3 * math.pi, -2.2, 2.2, "t", "")
    a.fn(lambda t: math.cos(2 * t), 0, 4.3 * math.pi, BLUE, 1.1, n=400)
    a.fn(lambda t: math.cos(3 * t), 0, 4.3 * math.pi, ORANGE, 1.1, n=400)
    a.fn(lambda t: math.cos(2 * t) + math.cos(3 * t), 0, 4.3 * math.pi, PURPLE, 2.2, n=500)
    for k, lab in [(2 * math.pi, "2π"), (4 * math.pi, "4π")]:
        a.guide(k, -2.2, k, 2.2, RED).xt(k, lab, RED)
    a.xt(math.pi, "π").xt(2 * math.pi / 3, "2π/3")
    a.t(2 * math.pi, 2.35, "both back in step", RED)
    write_svg("sg1-period-sum", svg(760, 250, a.g(),
                                    ctext(140, 238, "cos 2t: period π", BLUE, 12), ctext(330, 238, "cos 3t: period 2π/3", ORANGE, 12),
                                    ctext(560, 238, "sum: repeats only every 2π", PURPLE, 12)))


def fig_dt_periodic():
    a = Ax(50, 25, 640, 95, 0, 25, -1.2, 1.2, "n", "cos(πn/6)")
    a.fn(lambda t: math.cos(math.pi * t / 6), 0, 25, GRAY, 1, "4 3")
    a.stems([(n, math.cos(math.pi * n / 6)) for n in range(26)], BLUE, 2.8)
    for k in (12, 24):
        a.guide(k, -1.2, k, 1.2, RED).xt(k, str(k), RED, below=14)
    a.t(12.3, 1.22, "same pattern again after 12 samples", RED, "start")
    b = Ax(50, 175, 640, 95, 0, 25, -1.2, 1.2, "n", "cos(n)")
    b.fn(math.cos, 0, 25, GRAY, 1, "4 3")
    b.stems([(n, math.cos(n)) for n in range(26)], ORANGE, 2.8)
    b.t(25.5, -1.05, "never exactly repeats", ORANGE, "end")
    write_svg("sg1-dt-periodic", svg(760, 290, a.g(), b.g()))


def fig_causal_kinds():
    a = Ax(35, 30, 200, 110, -3, 3, -0.2, 1.2, "t", "")
    a.fn(lambda t: math.exp(-1.2 * t), 0, 3, BLUE).pts([(-3, 0), (0, 0), (0, 1)], BLUE)
    a.t(0.35, 1.05, "exp(−2t) u(t)", BLUE, "start")
    b = Ax(290, 30, 200, 110, -3, 3, -0.2, 1.2, "t", "")
    b.fn(lambda t: math.exp(1.2 * t), -3, 0, ORANGE).pts([(0, 1), (0, 0), (3, 0)], ORANGE)
    b.t(0.35, 1.05, "exp(3t) u(−t)", ORANGE, "start")
    c = Ax(545, 30, 200, 110, -3, 3, -0.2, 1.2, "t", "")
    c.fn(lambda t: math.exp(-1.2 * abs(t)), -3, 3, PURPLE)
    c.t(0.35, 1.05, "exp(−|t|)", PURPLE, "start")
    write_svg("sg1-causal-kinds", svg(780, 180, a.g(), b.g(), c.g(),
                                      cap(135, 168, "causal: zero for t < 0", BLUE), cap(390, 168, "anti-causal: zero for t > 0", ORANGE),
                                      cap(645, 168, "non-causal: both sides", PURPLE)))


fig_even_odd_shapes(); fig_even_odd_exp(); fig_odd_even_area(); fig_period_sum(); fig_dt_periodic(); fig_causal_kinds()


# ---------------- Lesson 3: basic signals ----------------
def fig_step_uses():
    a = Ax(35, 30, 200, 110, -1, 5, -0.4, 1.3, "t", "u(t − 3)")
    a.pts([(-1, 0), (3, 0), (3, 1), (5, 1)], BLUE).xt(3, "3").yt(1, "1")
    b = Ax(290, 30, 200, 110, -1, 5, -1.25, 1.3, "t", "")
    b.pts([(-1, 0), (0, 0), (0, 1), (5, 1)], BLUE, 1.4, "5 3").pts([(-1, 0), (2, 0), (2, -1), (5, -1)], RED, 1.4, "5 3")
    b.pts([(-1, 0.02), (0, 0.02), (0, 1), (2, 1), (2, 0.02), (5, 0.02)], PURPLE, 2.4).xt(2, "2")
    b.t(0.1, 1.2, "u(t) − u(t − 2)", PURPLE, "start").t(2.3, 0.82, "u(t)", BLUE, "start").t(2.3, -0.8, "−u(t − 2)", RED, "start")
    c = Ax(545, 30, 200, 110, -1, 5, -0.4, 1.3, "t", "")
    c.fn(lambda t: math.exp(-0.9 * t), -0.3, 0, GRAY, 1.3, "5 3").fn(lambda t: math.exp(-0.9 * t), 0, 5, ORANGE)
    c.pts([(-1, 0), (0, 0), (0, 1)], ORANGE)
    c.t(0.5, 1.12, "exp(−2t) u(t)", ORANGE, "start")
    write_svg("sg1-step-uses", svg(780, 180, a.g(), b.g(), c.g(),
                                   cap(135, 170, "switch on at t = 3", BLUE), cap(390, 170, "on at 0, off at 2: a pulse", PURPLE),
                                   cap(645, 170, "a step switches a signal on", ORANGE)))


def fig_impulse_limit():
    a = Ax(60, 25, 330, 170, -0.4, 1.3, 0, 4.4, "t", "")
    for wd, col in [(1, BLUE), (0.5, GREEN), (0.25, ORANGE)]:
        a.pts([(-0.4, 0), (0, 0), (0, 1 / wd), (wd, 1 / wd), (wd, 0), (1.3, 0)], col, 2)
        a.t(wd + 0.03, 1 / wd + 0.15, f"width {wd}, height {1 / wd:g}", col, "start")
    a.yt(1, "1").yt(2, "2").yt(4, "4")
    b = Ax(480, 25, 220, 170, -1, 1.3, 0, 4.4, "t", "δ(t)")
    b.imp(0, 3.8, "area 1", RED)
    write_svg("sg1-impulse-limit", svg(760, 245, a.g(), b.g(),
                                       ctext(430, 110, "→", CC, 24), ctext(430, 135, "width → 0", CC, 11),
                                       cap(225, 230, "every pulse has area = width × height = 1"),
                                       cap(590, 230, "the limit: an arrow of area 1", RED)))


def fig_step_derivative():
    a = Ax(45, 30, 300, 110, -0.6, 1.6, -0.2, 1.3, "t", "smooth step")
    a.pts([(-0.6, 0), (0, 0), (0.3, 1), (1.6, 1)], BLUE).xt(0.3, "ε").yt(1, "1")
    a.t(0.4, 0.55, "rises by 1 in time ε", BLUE, "start")
    b = Ax(420, 30, 300, 110, -0.6, 1.6, -0.2, 1.3, "t", "its slope")
    b.pts([(-0.6, 0), (0, 0), (0, 1), (0.3, 1), (0.3, 0), (1.6, 0)], RED).xt(0.3, "ε").yt(1, "1/ε")
    b.t(0.4, 0.55, "height 1/ε, width ε: area 1", RED, "start")
    write_svg("sg1-step-derivative", svg(770, 185, a.g(), b.g(), ctext(385, 85, "d/dt", CC, 13),
                                         ctext(385, 100, "→", CC, 20),
                                         cap(195, 172, "as ε → 0 this becomes u(t)", BLUE),
                                         cap(570, 172, "as ε → 0 this becomes δ(t)", RED)))


def fig_sifting():
    f = lambda t: 1 + 0.6 * math.sin(1.3 * t) + 0.1 * t  # noqa: E731
    t0 = 2.2
    a = Ax(45, 30, 300, 140, 0, 4.5, 0, 2.3, "t", "")
    a.fn(f, 0, 4.5, BLUE).imp(t0, 1.0, "δ(t − t₀)", RED).xt(t0, "t₀")
    a.t(0.2, 2.15, "x(t)", BLUE, "start")
    b = Ax(420, 30, 300, 140, 0, 4.5, 0, 2.3, "t", "")
    b.fn(f, 0, 4.5, GRAY, 1.2, "5 3").imp(t0, f(t0), "area x(t₀)", PURPLE).xt(t0, "t₀")
    b.guide(0, f(t0), t0, f(t0), PURPLE).t(0.2, 2.15, "x(t) δ(t − t₀)", PURPLE, "start")
    write_svg("sg1-sifting", svg(770, 215, a.g(), b.g(), ctext(385, 95, "×", CC, 20),
                                 cap(195, 205, "a signal and an impulse at t₀"),
                                 cap(570, 205, "product: only the value at t₀ survives", PURPLE)))


def fig_impulse_scaling():
    a = Ax(60, 25, 280, 140, -0.3, 1.2, 0, 1.4, "t", "p(t)")
    a.pts([(-0.3, 0), (0, 0), (0, 1), (0.8, 1), (0.8, 0), (1.2, 0)], BLUE).xt(0.8, "ε").yt(1, "1/ε")
    a.fill(lambda t: 1, 0, 0.8, BLUE, 0.15).t(0.4, 0.5, "area 1", BLUE)
    b = Ax(430, 25, 280, 140, -0.3, 1.2, 0, 1.4, "t", "p(2t)")
    b.pts([(-0.3, 0), (0, 0), (0, 1), (0.4, 1), (0.4, 0), (1.2, 0)], RED).xt(0.4, "ε/2").yt(1, "1/ε")
    b.fill(lambda t: 1, 0, 0.4, RED, 0.15).t(0.62, 0.5, "area ½", RED, "start")
    write_svg("sg1-impulse-scaling", svg(770, 210, a.g(), b.g(),
                                         cap(200, 198, "narrow pulse of area 1 (becomes δ(t))", BLUE),
                                         cap(570, 198, "squeezed by 2: same height, half width", RED)))


def fig_exponentials():
    a = Ax(35, 30, 200, 110, 0, 3, 0, 2.2, "t", "")
    a.fn(lambda t: 2 * math.exp(-1.3 * t), 0, 3, BLUE).fn(lambda t: 0.25 * math.exp(0.75 * t), 0, 3, RED)
    a.t(0.5, 1.6, "a < 0: decays", BLUE, "start").t(2.95, 2.05, "a > 0: grows", RED, "end")
    b = Ax(290, 30, 200, 110, 0, 3, -1.2, 1.2, "t", "")
    b.fn(lambda t: math.exp(-0.8 * t), 0, 3, GRAY, 1.2, "5 3").fn(lambda t: -math.exp(-0.8 * t), 0, 3, GRAY, 1.2, "5 3")
    b.fn(lambda t: math.exp(-0.8 * t) * math.cos(9 * t), 0, 3, PURPLE, 1.8, n=300)
    c = Ax(545, 30, 200, 110, 0, 3, -1.2, 1.2, "t", "")
    c.fn(lambda t: math.cos(4 * t), 0, 3, GREEN)
    write_svg("sg1-exponentials", svg(780, 180, a.g(), b.g(), c.g(),
                                      cap(135, 168, "real exponential A exp(at)"),
                                      cap(390, 168, "damped sinusoid: ringing dies away", PURPLE),
                                      cap(645, 168, "sinusoid A cos(ωt + φ)", GREEN)))


def fig_euler_circle():
    o = []
    cx, cy, R = 150, 140, 95
    o.append(cline(cx - 125, cy, cx + 125, cy, CC, 1.1)); o.append(cline(cx, cy + 120, cx, cy - 120, CC, 1.1))
    o.append(ctext(cx + 130, cy, "real", CC, 11, anchor="start")); o.append(ctext(cx + 6, cy - 120, "imaginary", CC, 11, anchor="start"))
    o.append(circle(cx, cy, R, GRAY, None, width=1.2, dash="4 3"))
    ang = math.radians(50)
    px, py = cx + R * math.cos(ang), cy - R * math.sin(ang)
    o.append(vec(cx, cy, px, py, PURPLE, 2.4))
    o.append(cline(px, py, px, cy, BLUE, 1.6, "4 3")); o.append(cline(px, py, cx, py, ORANGE, 1.6, "4 3"))
    o.append(cline(cx, cy, px, cy, BLUE, 3)); o.append(cline(cx, cy, cx, py, ORANGE, 3))
    o.append(path(f"M {cx + 28:.1f} {cy:.1f} A 28 28 0 0 0 {cx + 28 * math.cos(ang):.1f} {cy - 28 * math.sin(ang):.1f}", CC, 1.2))
    o.append(ctext(cx + 38, cy - 14, "ωt", CC, 12, italic=True))
    o.append(ctext(px + 8, py - 8, "exp(jωt), length 1", PURPLE, 12, anchor="start"))
    o.append(ctext((cx + px) / 2, cy + 16, "cos ωt", BLUE, 12)); o.append(ctext(cx - 6, (cy + py) / 2, "sin ωt", ORANGE, 12, anchor="end"))
    o.append(ctext(cx + R + 4, cy + 14, "1", CC, 11, anchor="start"))
    o.append(lines_txt(330, 70, ["the arrow turns at ω rad/s;", "its shadow on the real axis is cos ωt,",
                                 "on the imaginary axis sin ωt.", "", "exp(−jωt) turns the other way;",
                                 "adding the two arrows cancels the", "sin parts and doubles the cos part:",
                                 "exp(jωt) + exp(−jωt) = 2 cos ωt"]))
    write_svg("sg1-euler-circle", svg(640, 280, "\n".join(o)))


def lines_txt(x, y, rows, color=CC, size=12, gap=17):
    return "\n".join(ctext(x, y + k * gap, r, color, size, anchor="start") for k, r in enumerate(rows))


def fig_jump_ramp_build():
    T = 1.0
    a = Ax(45, 30, 300, 150, -0.3, 3.2, -1.3, 2.3, "t", "pieces")
    a.pts([(-0.3, 0), (0, 0), (0, 1), (3.2, 1)], BLUE, 1.6)
    a.pts([(-0.3, 0), (1, 0), (1, -1), (3.2, -1)], RED, 1.6)
    a.pts([(-0.3, 0), (1, 0), (3.2, 2.2)], GREEN, 1.6)
    a.pts([(-0.3, 0), (2, 0), (3.2, -1.2)], ORANGE, 1.6)
    a.t(0.05, 1.15, "u(t)", BLUE, "start").t(1.05, -1.15, "−u(t − T)", RED, "start")
    a.t(2.7, 2.05, "+(t − T)/T · u(t − T)", GREEN, "end").t(2.0, -0.45, "−(t − 2T)/T · u(t − 2T)", ORANGE, "end")
    for k, lab in [(1, "T"), (2, "2T")]:
        a.xt(k, lab, below=-10)
    b = Ax(430, 30, 300, 150, -0.3, 3.2, -1.3, 2.3, "t", "sum")
    b.pts([(-0.3, 0), (0, 0), (0, 1), (1, 1), (1, 0), (2, 1), (3.2, 1)], PURPLE, 2.4)
    b.xt(1, "T").xt(2, "2T").yt(1, "1")
    write_svg("sg1-jump-ramp-build", svg(770, 215, a.g(), b.g(), ctext(388, 105, "=", CC, 22),
                                         cap(195, 205, "two steps for the jumps, two ramps for the slope changes"),
                                         cap(580, 205, "the waveform of GATE 2014", PURPLE)))


fig_step_uses(); fig_impulse_limit(); fig_step_derivative(); fig_sifting(); fig_impulse_scaling()
fig_exponentials(); fig_euler_circle(); fig_jump_ramp_build()


# ---------------- Lesson 4: operations ----------------
TRI = [(-1, 0), (0, 0), (0, 1), (2, 0), (5, 0)]  # a right-angled pulse: jumps to 1 at 0, falls to 0 at 2


def fig_value_ops():
    specs = [("x(t)", 1, 0, CC), ("2x(t)", 2, 0, BLUE), ("−x(t)", -1, 0, RED), ("x(t) + 0.5", 1, 0.5, GREEN)]
    out = []
    for k, (lab, A, c, col) in enumerate(specs):
        a = Ax(30 + 190 * k, 30, 150, 120, -1, 3, -1.3, 2.3, "t", lab)
        a.pts([(t, A * y + c) for t, y in [(-1, 0), (0, 0), (0, 1), (2, 0), (3, 0)]], col)
        a.xt(2, "2", below=-10 if A < 0 else 13)
        if k == 3:
            a.guide(-1, 0.5, 3, 0.5, GREEN)
        out.append(a.g())
    write_svg("sg1-value-ops", svg(770, 190, *out,
                                   ctext(385, 182, "value operations change the heights; the times (0 and 2) stay where they are", CC, 12)))


def fig_shift_why():
    a = Ax(50, 30, 640, 130, -1, 6, -0.25, 1.35, "t", "")
    a.pts(TRI[:-1] + [(6, 0)], GRAY, 1.6, "5 3")
    a.pts([(-1, 0), (3, 0), (3, 1), (5, 0), (6, 0)], BLUE, 2.4)
    a.dot(0, 1, GRAY).dot(3, 1, BLUE).dot(1, 0.5, GRAY).dot(4, 0.5, BLUE)
    a.raw(vec(a.X(0.1), a.Y(1.12), a.X(2.9), a.Y(1.12), RED, 1.6))
    a.raw(vec(a.X(1.1), a.Y(0.62), a.X(3.9), a.Y(0.62), RED, 1.6))
    a.t(1.5, 1.25, "+3 s", RED).xt(2, "2").xt(3, "3").xt(5, "5").xt(1, "1").xt(4, "4")
    a.t(-0.9, 1.15, "x(t) (dashed)", GRAY, "start").t(5.1, 0.35, "x(t − 3)", BLUE, "start")
    write_svg("sg1-shift-why", svg(770, 200, a.g(),
                                   ctext(385, 190, "x(t − 3) at t = 3 is x(0); at t = 4 it is x(1): every point arrives 3 s later", CC, 12)))


def fig_shift_scale_steps():
    f = [(0, 0), (0, 1), (4, 0)]  # x(t): jumps to 1 at 0, falls to 0 at 4
    def panel(ox, oy, pts, col, lab, ticks, dash=None):
        a = Ax(ox, oy, 210, 95, -1, 7, -0.2, 1.3, "t", lab)
        a.pts([(-1, 0)] + pts + [(7, 0)], col, 2.2, dash)
        for v in ticks:
            a.xt(v, f"{v:g}")
        return a.g()
    good = [panel(35, 30, f, CC, "x(t)", [4]),
            panel(290, 30, [(2, 0), (2, 1), (6, 0)], BLUE, "v(t) = x(t − 2)", [2, 6]),
            panel(545, 30, [(1, 0), (1, 1), (3, 0)], GREEN, "y(t) = v(2t) = x(2t − 2)", [1, 3])]
    bad = [panel(290, 185, [(0, 0), (0, 1), (2, 0)], RED, "x(2t)", [2]),
           panel(545, 185, [(2, 0), (2, 1), (4, 0)], RED, "x(2t) moved 2 right", [2, 4])]
    write_svg("sg1-shift-scale-steps", svg(780, 320, *good, *bad,
                                           ctext(263, 80, "shift", BLUE, 12), ctext(263, 95, "→", CC, 18),
                                           ctext(518, 80, "squeeze", GREEN, 12), ctext(518, 95, "→", CC, 18),
                                           ctext(140, 150, "✓ shift first, then scale:", GREEN, 12),
                                           ctext(140, 168, "on from 1 to 3", GREEN, 12),
                                           ctext(140, 245, "✗ scale first, then shift", RED, 12),
                                           ctext(140, 263, "by 2: on from 2 to 4", RED, 12),
                                           ctext(140, 281, "= x(2(t − 2)) = x(2t − 4)", RED, 12)))


def fig_reverse_shift():
    def panel(ox, pts, col, lab, ticks):
        a = Ax(ox, 30, 210, 100, -5, 5, -0.2, 1.3, "t", lab)
        a.pts([(-5, 0)] + pts + [(5, 0)], col, 2.2)
        for v in ticks:
            a.xt(v, f"{v:g}".replace("-", "−"))
        return a.g()
    write_svg("sg1-reverse-shift", svg(780, 185,
                                       panel(35, [(-1, 0), (-1, 1), (2, 0)], CC, "x(t)", [-1, 2]),
                                       panel(290, [(-4, 0), (-4, 1), (-1, 0)], BLUE, "v(t) = x(t + 3)", [-4, -1]),
                                       panel(545, [(1, 0), (4, 1), (4, 0)], GREEN, "v(−t) = x(3 − t)", [1, 4]),
                                       ctext(263, 70, "advance 3", BLUE, 11), ctext(263, 85, "→", CC, 18),
                                       ctext(518, 70, "reverse", GREEN, 11), ctext(518, 85, "→", CC, 18),
                                       cap(140, 170, "on from −1 to 2"), cap(395, 170, "on from −4 to −1", BLUE),
                                       cap(650, 170, "on from 1 to 4", GREEN)))


def fig_decimation():
    xs = {n: v for n, v in zip(range(0, 9), [1, 3, 2, 4, 3, 2, 3, 1, 2])}
    a = Ax(50, 25, 300, 110, -1, 9, 0, 4.4, "n", "x[n]")
    a.stems([(n, v) for n, v in xs.items() if n % 2], GRAY).stems([(n, v) for n, v in xs.items() if n % 2 == 0], BLUE)
    for n in range(1, 9):
        a.xt(n, str(n))
    b = Ax(450, 25, 300, 110, -1, 9, 0, 4.4, "n", "x[2n]")
    b.stems([(n, xs[2 * n]) for n in range(0, 5)], BLUE)
    for n in range(1, 5):
        b.xt(n, str(n))
    c = Ax(50, 195, 700, 100, -1, 17, 0, 4.4, "n", "x[n/2]")
    c.stems([(2 * n, v) for n, v in xs.items()], GREEN)
    c.stems([(2 * n + 1, 0.001) for n in range(8)], GRAY, 2.5)
    for n in range(2, 17, 2):
        c.xt(n, str(n))
    write_svg("sg1-decimation", svg(780, 335, a.g(), b.g(), c.g(),
                                    ctext(200, 165, "grey samples (odd n) will be lost", GRAY, 12),
                                    ctext(600, 165, "decimation: keep x[0], x[2], x[4], …", BLUE, 12),
                                    ctext(400, 325, "interpolation: the same samples spread apart, zeros put in between", GREEN, 12)))


fig_value_ops(); fig_shift_why(); fig_shift_scale_steps(); fig_reverse_shift(); fig_decimation()


# ---------------- Lesson 5: energy and power ----------------
def fig_energy_area():
    a = Ax(40, 30, 150, 110, -0.5, 3, 0, 10, "t", "x(t)")
    a.pts([(-0.5, 0), (0, 0), (0, 3), (2, 3), (2, 0), (3, 0)], BLUE).yt(3, "3").xt(2, "2")
    b = Ax(225, 30, 150, 110, -0.5, 3, 0, 10, "t", "x²(t)")
    b.fill(lambda t: 9, 0, 2, PURPLE).pts([(-0.5, 0), (0, 0), (0, 9), (2, 9), (2, 0), (3, 0)], PURPLE).yt(9, "9").xt(2, "2")
    b.t(1, 4.5, "area 18", PURPLE, size=12)
    c = Ax(430, 30, 150, 110, -0.3, 2.5, 0, 1.15, "t", "")
    c.fn(lambda t: math.exp(-2 * t), 0, 2.5, BLUE).pts([(-0.3, 0), (0, 0), (0, 1)], BLUE).yt(1, "1")
    c.t(0.25, 0.92, "exp(−2t)", BLUE, "start")
    d = Ax(610, 30, 150, 110, -0.3, 2.5, 0, 1.15, "t", "")
    d.fill(lambda t: math.exp(-4 * t), 0, 2.5, PURPLE).fn(lambda t: math.exp(-4 * t), 0, 2.5, PURPLE)
    d.pts([(-0.3, 0), (0, 0), (0, 1)], PURPLE).t(0.25, 0.92, "exp(−4t)", PURPLE, "start").t(0.9, 0.3, "area ¼", PURPLE, "start")
    write_svg("sg1-energy-area", svg(790, 185, a.g(), b.g(), c.g(), d.g(),
                                     ctext(207, 72, "square", CC, 11), ctext(207, 88, "→", CC, 18), ctext(597, 72, "square", CC, 11), ctext(597, 88, "→", CC, 18),
                                     cap(205, 172, "pulse: square it, then take the area", PURPLE),
                                     cap(595, 172, "decaying exponential: same idea", PURPLE)))


def fig_energy_power_classes():
    a = Ax(35, 30, 200, 105, -1, 4, -1.2, 1.2, "t", "")
    a.pts([(-1, 0), (0.5, 0), (0.5, 1), (1.8, 1), (1.8, 0), (4, 0)], BLUE)
    b = Ax(290, 30, 200, 105, -1, 4, -1.2, 1.2, "t", "")
    b.fn(lambda t: math.cos(5 * t), -1, 4, GREEN, n=300)
    c = Ax(545, 30, 200, 105, -1, 4, -1.2, 1.2, "t", "")
    c.fn(lambda t: 0.05 * math.exp(t), 0, 3.15, RED).pts([(-1, 0), (0, 0), (0, 0.05)], RED)
    write_svg("sg1-energy-power-classes", svg(780, 200, a.g(), b.g(), c.g(),
                                              cap(135, 162, "energy signal: lasts a while, then 0", BLUE),
                                              cap(135, 180, "E finite, P = 0", BLUE),
                                              cap(390, 162, "power signal: goes on for ever, never grows", GREEN),
                                              cap(390, 180, "P finite, E = ∞", GREEN),
                                              cap(645, 162, "neither: grows without limit", RED),
                                              cap(645, 180, "E = ∞ and P = ∞", RED)))


def fig_power_window():
    a = Ax(50, 30, 600, 110, -5, 5, -0.25, 1.4, "t", "u(t)")
    a.raw(f'<rect x="{a.X(-4):.1f}" y="{a.Y(1.35):.1f}" width="{a.X(4) - a.X(-4):.1f}" height="{a.Y(0) - a.Y(1.35):.1f}" '
          f'fill="{GRAY}" fill-opacity="0.10" stroke="{GRAY}" stroke-dasharray="4 3"/>')
    a.fill(lambda t: 1, 0, 4, BLUE, 0.25).pts([(-5, 0), (0, 0), (0, 1), (5, 1)], BLUE)
    a.xt(-4, "−T").xt(4, "T").yt(1, "1")
    a.t(-2, 0.5, "window −T to T: length 2T", GRAY).t(2, 0.5, "energy inside: T", BLUE)
    write_svg("sg1-power-window", svg(720, 180, a.g(),
                                      ctext(360, 170, "average power = T / 2T = ½, however wide the window is made", BLUE, 12)))


def fig_cos_squared():
    a = Ax(60, 30, 620, 170, 0, 4 * math.pi, -1.2, 1.25, "ωt", "")
    a.fn(math.cos, 0, 4 * math.pi, GRAY, 1.3, "5 3", n=300)
    a.fill(lambda t: max(math.cos(t) ** 2, 0.5), 0, 4 * math.pi, GREEN, 0.25, n=400, base=0.5)
    a.fill(lambda t: min(math.cos(t) ** 2, 0.5), 0, 4 * math.pi, ORANGE, 0.0, n=400, base=0.5)
    # dips below the mean line
    for k in range(4):
        c0 = math.pi / 4 + k * math.pi
        a.fill(lambda t: math.cos(t) ** 2, c0, c0 + math.pi / 2, ORANGE, 0.28, base=0.5)
    a.fn(lambda t: math.cos(t) ** 2, 0, 4 * math.pi, PURPLE, 2.2, n=400)
    a.guide(0, 0.5, 4 * math.pi, 0.5, RED).yt(0.5, "½").yt(1, "1").yt(-1, "−1")
    a.xt(math.pi, "π").xt(2 * math.pi, "2π").xt(3 * math.pi, "3π").xt(4 * math.pi, "4π")
    a.t(4 * math.pi + 0.15, 0.62, "mean ½", RED, "start")
    write_svg("sg1-cos-squared", svg(760, 262, a.g(),
                                     ctext(380, 228, "cos ωt (dashed) and cos²ωt (solid): the green humps above ½ exactly fill the orange dips below", CC, 12),
                                     ctext(380, 245, "so the average of cos² over a period is ½", PURPLE, 12)))


def fig_ramp_energy():
    a = Ax(60, 30, 270, 150, 0, 1.2, 0, 1.15, "t", "")
    a.raw(f'<rect x="{a.X(0):.1f}" y="{a.Y(1):.1f}" width="{a.X(1) - a.X(0):.1f}" height="{a.Y(0) - a.Y(1):.1f}" '
          f'fill="none" stroke="{GRAY}" stroke-dasharray="4 3"/>')
    a.fill(lambda t: t * t, 0, 1, PURPLE).fn(lambda t: t, 0, 1, BLUE).fn(lambda t: t * t, 0, 1, PURPLE)
    a.xt(1, "T").yt(1, "A, A²")
    a.t(0.35, 0.72, "x = At/T", BLUE).t(0.82, 0.25, "⅓", PURPLE, size=14).t(0.55, 1.07, "box A² × T", GRAY)
    a.t(1.02, 0.85, "x² = A²t²/T²", PURPLE, "start")
    write_svg("sg1-ramp-energy", svg(560, 220, a.g(),
                                     ctext(205, 210, "the area under x² is one third of the box: E = A²T/3", PURPLE, 12)))


def fig_energy_scaling():
    def panel(ox, pts, col, lab, xt, yt, area):
        a = Ax(ox, 30, 200, 110, -0.3, 1.6, 0, 2.4, "t", lab)
        a.pts([(-0.3, 0)] + pts + [(1.6, 0)], col)
        hi = max(p[1] for p in pts)
        lo, rr = pts[0][0], pts[-1][0]
        a.fill(lambda t: hi * hi / 2 if False else hi, lo, rr, col, 0.18)
        for v, s in xt:
            a.xt(v, s)
        for v, s in yt:
            a.yt(v, s)
        a.t((lo + rr) / 2, hi + 0.2, area, col)
        return a.g()
    write_svg("sg1-energy-scaling", svg(780, 190,
                                        panel(35, [(0, 0), (0, 1), (1, 1), (1, 0)], CC, "x(t)", [(1, "1")], [(1, "1")], "E = 1"),
                                        panel(290, [(0, 0), (0, 1), (0.5, 1), (0.5, 0)], BLUE, "x(2t)", [(0.5, "½")], [(1, "1")], "E = ½"),
                                        panel(545, [(0.5, 0), (0.5, 2), (1, 2), (1, 0)], PURPLE, "2x(2t − 1)", [(0.5, "½"), (1, "1")], [(2, "2")], "E = 4 × ½ = 2"),
                                        cap(135, 175, "a unit pulse"), cap(390, 175, "half as long: half the energy", BLUE),
                                        cap(645, 175, "twice as tall: 4 times the energy", PURPLE)))


def fig_sampled_tri():
    ts = [k * 0.25 for k in range(-4, 5)]
    a = Ax(50, 30, 300, 120, -1.2, 1.2, 0, 1.2, "t", "x₁ = |t|")
    a.fn(abs, -1, 1, GRAY, 1.2, "4 3").stems([(t, abs(t)) for t in ts], BLUE)
    a.xt(-1, "−1").xt(1, "1")
    b = Ax(430, 30, 300, 120, -1.2, 1.2, 0, 1.2, "t", "x₂ = 1 − |t|")
    b.fn(lambda t: 1 - abs(t), -1, 1, GRAY, 1.2, "4 3").stems([(t, 1 - abs(t)) for t in ts], ORANGE)
    b.xt(-1, "−1").xt(1, "1")
    write_svg("sg1-sampled-tri", svg(780, 195, a.g(), b.g(),
                                     cap(200, 180, "two samples at full height 1: sum of squares 3.75", BLUE),
                                     cap(580, 180, "only one sample at height 1: sum of squares 2.75", ORANGE)))


fig_energy_area(); fig_energy_power_classes(); fig_power_window(); fig_cos_squared(); fig_ramp_energy()
fig_energy_scaling(); fig_sampled_tri()


# ---------------- Lesson 6: average and RMS ----------------
def fig_avg_balance():
    w = lambda t: (8 * (t % 1)) if (t % 1) < 0.5 else -4  # noqa: E731
    a = Ax(60, 30, 600, 170, 0, 2.05, -5, 5, "t", "i (A)", origin=False)
    for k in range(2):
        a.fill(lambda t: 8 * (t - k), k, k + 0.5, GREEN, 0.25).fill(lambda t: -4, k + 0.5, k + 1, RED, 0.2)
        a.pts([(k, 0), (k + 0.5, 4), (k + 0.5, -4), (k + 1, -4), (k + 1, 0)], BLUE, 2.2)
    a.guide(0, -1, 2.05, -1, PURPLE).yt(4, "4").yt(-4, "−4").yt(-1, "−1", PURPLE)
    a.xt(0.5, "T/2", below=-10).xt(1, "T", below=-10).xt(2, "2T", below=-10)
    a.t(0.36, 1.3, "+T", GREEN, size=12).t(0.75, -2.5, "−2T", RED, size=12).t(2.07, -1.35, "average −1", PURPLE, "start")
    write_svg("sg1-avg-balance", svg(760, 250, a.g(),
                                     ctext(380, 232, "net area per period = T − 2T = −T; spread evenly over the period T, the average is −1 A", CC, 12)))


def fig_rms_steps():
    sq = lambda t: 5 if (t % 2) < 1 else -5  # noqa: E731
    a = Ax(35, 30, 180, 120, 0, 4.1, -7, 7, "t", "x(t)", origin=False)
    pts = []
    for k in range(4):
        v = 5 if k % 2 == 0 else -5
        pts += [(k, v), (k + 1, v)]
    a.pts(pts, BLUE).yt(5, "5").yt(-5, "−5")
    b = Ax(290, 30, 200, 120, 0, 4.1, -6, 30, "t", "x²(t)")
    b.fill(lambda t: 25, 0, 4, PURPLE, 0.18).pts([(0, 25), (4, 25)], PURPLE).yt(25, "25")
    c = Ax(545, 30, 200, 120, 0, 4.1, -6, 30, "t", "")
    c.pts([(0, 5), (4, 5)], GREEN, 2.4, "7 4").yt(5, "5").yt(25, "25")
    c.guide(0, 25, 4, 25, PURPLE).t(2, 27.5, "mean of square = 25", PURPLE).t(2, 8.5, "root: 5", GREEN)
    write_svg("sg1-rms-steps", svg(780, 190, a.g(), b.g(), c.g(),
                                   ctext(262, 80, "square", CC, 11), ctext(262, 96, "→", CC, 18),
                                   ctext(515, 66, "mean,", CC, 11), ctext(515, 80, "then √", CC, 11), ctext(515, 96, "→", CC, 18),
                                   cap(135, 178, "average 0 (equal up and down)", BLUE), cap(390, 178, "square: 25 all the time", PURPLE),
                                   cap(645, 178, "RMS = √25 = 5 V", GREEN)))


def fig_rectified():
    a = Ax(50, 30, 300, 120, 0, 4 * math.pi, 0, 1.15, "ωt", "half-wave")
    a.fill(lambda t: max(math.sin(t), 0), 0, 4 * math.pi, BLUE, 0.15, n=300)
    a.fn(lambda t: max(math.sin(t), 0), 0, 4 * math.pi, BLUE, n=300).guide(0, 1 / math.pi, 4 * math.pi, 1 / math.pi, RED)
    a.yt(1, "Vm").yt(1 / math.pi, "Vm/π", RED).xt(math.pi, "π").xt(2 * math.pi, "2π").xt(4 * math.pi, "4π")
    b = Ax(440, 30, 300, 120, 0, 4 * math.pi, 0, 1.15, "ωt", "full-wave")
    b.fill(lambda t: abs(math.sin(t)), 0, 4 * math.pi, GREEN, 0.15, n=300)
    b.fn(lambda t: abs(math.sin(t)), 0, 4 * math.pi, GREEN, n=300).guide(0, 2 / math.pi, 4 * math.pi, 2 / math.pi, RED)
    b.yt(1, "Vm").yt(2 / math.pi, "2Vm/π", RED).xt(math.pi, "π").xt(2 * math.pi, "2π").xt(4 * math.pi, "4π")
    write_svg("sg1-rectified", svg(790, 200, a.g(), b.g(),
                                   cap(200, 185, "one hump (area 2Vm) per period 2π: average Vm/π", BLUE),
                                   cap(590, 185, "two humps per 2π: twice the average, 2Vm/π", GREEN)))


def fig_duty_pulse():
    a = Ax(60, 30, 600, 120, 0, 3.15, 0, 1.3, "t", "")
    for k in range(3):
        a.fill(lambda t: 1, k, k + 0.25, BLUE, 0.2)
        a.pts([(k, 0), (k, 1), (k + 0.25, 1), (k + 0.25, 0), (k + 1, 0)], BLUE)
    a.guide(0, 0.25, 3.15, 0.25, RED).guide(0, 0.5, 3.15, 0.5, GREEN)
    a.yt(1, "A").yt(0.25, "AD", RED).yt(0.5, "A√D", GREEN)
    a.xt(0.25, "DT").xt(1, "T").xt(2, "2T").xt(3, "3T")
    a.t(3.17, 0.25, "average", RED, "start").t(3.17, 0.5, "RMS", GREEN, "start")
    write_svg("sg1-duty-pulse", svg(760, 195, a.g(),
                                    ctext(370, 185, "on at height A for a fraction D of each period (here D = ¼)", CC, 12)))


def fig_saw_tri():
    a = Ax(50, 30, 300, 140, 0, 3.1, -1.25, 1.25, "t", "sawtooth 0 to A")
    for k in range(3):
        a.pts([(k, 0), (k + 1, 1), (k + 1, 0)], BLUE)
    a.guide(0, 1 / math.sqrt(3), 3.1, 1 / math.sqrt(3), RED).yt(1, "A").yt(1 / math.sqrt(3), "A/√3", RED)
    b = Ax(440, 30, 300, 140, 0, 3.1, -1.25, 1.25, "t", "triangle −A to A")
    pts = []
    for k in range(3):
        pts += [(k, -1), (k + 0.5, 1)]
    pts += [(3, -1)]
    b.pts(pts, ORANGE).guide(0, 1 / math.sqrt(3), 3.1, 1 / math.sqrt(3), RED)
    b.yt(1, "A").yt(-1, "−A").yt(1 / math.sqrt(3), "A/√3", RED)
    write_svg("sg1-saw-tri", svg(790, 215, a.g(), b.g(),
                                 cap(200, 200, "average A/2, RMS A/√3", BLUE),
                                 cap(590, 200, "average 0, RMS still A/√3 (every piece is a straight ramp)", ORANGE)))


def fig_cross_terms():
    a = Ax(60, 30, 300, 130, 0, 2 * math.pi, -1.2, 1.2, "t", "")
    a.fn(math.cos, 0, 2 * math.pi, BLUE, 1.6).fn(lambda t: math.cos(2 * t), 0, 2 * math.pi, ORANGE, 1.6)
    a.xt(math.pi, "π").xt(2 * math.pi, "2π")
    a.t(0.1, 1.12, "cos t", BLUE, "start").t(1.9, 1.12, "cos 2t", ORANGE, "start")
    p = lambda t: math.cos(t) * math.cos(2 * t)  # noqa: E731
    b = Ax(450, 30, 300, 130, 0, 2 * math.pi, -1.2, 1.2, "t", "product")
    b.fill(lambda t: max(p(t), 0), 0, 2 * math.pi, GREEN, 0.3, n=300).fill(lambda t: min(p(t), 0), 0, 2 * math.pi, RED, 0.3, n=300)
    b.fn(p, 0, 2 * math.pi, PURPLE, 2, n=300).xt(math.pi, "π").xt(2 * math.pi, "2π")
    write_svg("sg1-cross-terms", svg(800, 205, a.g(), b.g(), ctext(405, 95, "×", CC, 20),
                                     cap(210, 192, "two cosines of different frequency"),
                                     cap(600, 192, "their product: green and red areas cancel, mean 0", PURPLE)))


fig_avg_balance(); fig_rms_steps(); fig_rectified(); fig_duty_pulse(); fig_saw_tri(); fig_cross_terms()


# ---------------- Lesson 7: properties of systems -------------

def fig_time_window():
    o = [rbox(40, 50, 360, 120, GREEN, GREEN, 0.10, dash="4 3", width=1),
         rbox(360, 50, 680, 120, RED, RED, 0.10, dash="4 3", width=1),
         ctext(200, 36, "past: a causal system may use it", GREEN, 12),
         ctext(520, 36, "future: a causal system may not use it", RED, 12),
         cline(30, 120, 690, 120, CC, 1.4), arrow_head(694, 120, "right"), ctext(702, 120, "time", CC, 12, anchor="start", italic=True),
         cline(360, 44, 360, 126, PURPLE, 2), ctext(360, 138, "now (t)", PURPLE, 12),
         vec(44, 78, 356, 78, GREEN, 1.6), ctext(200, 68, "an integral up to t uses all of this", GREEN, 11),
         dot(190, 120, 5, GREEN), ctext(190, 138, "x(t − 2)", GREEN, 12), ctext(190, 154, "2 s ago: memory", GREEN, 11),
         dot(360, 120, 5, PURPLE), ctext(360, 154, "x(t): memoryless uses only this", PURPLE, 11),
         dot(530, 120, 5, RED), ctext(530, 138, "x(t + 1)", RED, 12), ctext(530, 154, "1 s ahead: non-causal", RED, 11)]
    write_svg("sg1-time-window", svg(740, 170, *o))


def fig_causality_map():
    a = Ax(70, 30, 330, 250, -3, 3, -3, 5, "t", "argument of x", origin=False)
    X, Y = a.X, a.Y
    a.raw(polygon([(X(-3), Y(-3)), (X(3), Y(3)), (X(3), Y(5)), (X(-3), Y(5))], "none", RED, 0.10, 0))
    a.raw(polygon([(X(-3), Y(-3)), (X(3), Y(3)), (X(3), Y(-3))], "none", GREEN, 0.10, 0))
    a.pts([(-3, -3), (3, 3)], CC, 1.4, "5 4")
    a.fn(lambda t: t - 2, -1, 3, GREEN, 2.2).fn(lambda t: 2 * t, -1.5, 2.5, ORANGE, 2.2)
    a.fn(lambda t: -t, -3, 3, PURPLE, 2.2).fn(math.exp, -3, math.log(5), RED, 2.2)
    a.t(3.08, 3.0, "= t (now)", CC, "start", 11)
    a.t(3.05, 0.9, "t − 2", GREEN, "start").t(2.55, 4.7, "2t", ORANGE, "start")
    a.t(-2.9, 3.4, "−t", PURPLE, "start").t(1.0, 4.75, "e^t", RED, "end")
    a.t(-2.6, 4.4, "future (above)", RED, "start", 11).t(2.9, -2.6, "past (below)", GREEN, "end", 11)
    a.xt(1, "1").xt(2, "2").xt(-1, "−1").xt(-2, "−2")
    rows = [("t − 2: always below the line", GREEN, "→ causal"),
            ("2t: above the line for t > 0", ORANGE, "→ non-causal"),
            ("−t: above the line for t < 0", PURPLE, "→ non-causal"),
            ("e^t: above the line for every t", RED, "→ non-causal")]
    o = [a.g()]
    for k, (s, c, v) in enumerate(rows):
        o.append(ctext(510, 90 + 40 * k, s, c, 12, anchor="start"))
        o.append(ctext(530, 107 + 40 * k, v, c, 12, anchor="start"))
    o.append(ctext(510, 60, "Plot what time the system reads:", CC, 12, anchor="start"))
    o.append(ctext(510, 265, "one point above the line is enough", CC, 11, anchor="start"))
    write_svg("sg1-causality-map", svg(790, 300, *o))


def fig_two_routes():
    o = []

    def row(y, first, second, c1, c2, out, inp="x(t)"):
        o.append(ctext(50, y, inp, CC, 13, italic=True))
        o.append(vec(72, y, 118, y, CC, 1.4))
        o.append(tbox(120, y - 16, 270, y + 16, [first], c1, c1))
        o.append(vec(270, y, 318, y, CC, 1.4))
        o.append(tbox(320, y - 16, 470, y + 16, [second], c2, c2))
        o.append(vec(470, y, 518, y, CC, 1.4))
        o.append(ctext(526, y, out, CC, 12, anchor="start"))

    def panel(y0, op, op2, col, verdict, head, inp):
        o.append(ctext(20, y0 - 14, head, col, 13, anchor="start", weight="bold"))
        row(y0 + 18, op, "system", col, BLUE, "result A", inp)
        row(y0 + 68, "system", op2, BLUE, col, "result B", inp)
        o.append(path(f"M 600 {y0 + 18} Q 625 {y0 + 43} 600 {y0 + 68}", CC, 1.4))
        o.append(ctext(632, y0 + 36, "A = B for", CC, 12, anchor="start"))
        o.append(ctext(632, y0 + 52, "every input?", CC, 12, anchor="start"))
        o.append(ctext(632, y0 + 70, verdict, col, 12, anchor="start", weight="bold"))

    panel(30, "a·x1 + b·x2", "a·y1 + b·y2", GREEN, "→ linear", "Linearity: combine first, or system first?", "x1, x2")
    panel(170, "delay by t0", "delay by t0", ORANGE, "→ time-invariant", "Time invariance: delay first, or system first?", "x(t)")
    write_svg("sg1-two-routes", svg(760, 285, *o))


def fig_ti_x2t():
    def panel(ox, oy, lo, hi, col, lab):
        a = Ax(ox, oy, 170, 60, -0.4, 4.6, 0, 1.4, "t", "", origin=False)
        a.fill(lambda t: 1, lo, hi, col, 0.2).pts([(-0.4, 0), (lo, 0), (lo, 1), (hi, 1), (hi, 0), (4.6, 0)], col)
        for v in range(5):
            a.xt(v, str(v))
        return [a.g(), ctext(ox + 85, oy - 14, lab, col, 12)]
    o = []
    o += panel(40, 40, 0, 2, BLUE, "input x(t)")
    o += panel(290, 40, 0, 1, PURPLE, "output y(t) = x(2t)")
    o += panel(540, 40, 2, 3, GREEN, "route 1: delay the output, y(t − 2)")
    o += panel(40, 190, 2, 4, ORANGE, "input delayed first, x(t − 2)")
    o += panel(540, 190, 1, 2, RED, "route 2: system output x(2t − 2)")
    o += [vec(228, 80, 282, 80, CC, 1.4), ctext(255, 68, "system", CC, 11),
          vec(478, 80, 532, 80, CC, 1.4), ctext(505, 68, "delay 2", CC, 11),
          vec(125, 125, 125, 168, CC, 1.4), ctext(132, 148, "delay 2", CC, 11, anchor="start"),
          vec(228, 230, 532, 230, CC, 1.4), ctext(380, 218, "system (squeeze time by 2)", CC, 11),
          ctext(380, 288, "pulse on 2 to 3 (green) is not the pulse on 1 to 2 (red): time-varying", CC, 12),
          ]
    write_svg("sg1-ti-x2t", svg(760, 300, *o))


def fig_stability():
    a = Ax(50, 30, 300, 150, 0, 6, -0.4, 4.4, "t", "integrator")
    a.raw(rbox(a.X(0), a.Y(1.0), a.X(6), a.Y(-0.4), BLUE, BLUE, 0.06, width=0))
    a.pts([(0, 1), (6, 1)], BLUE, 2.2).fn(lambda t: min(t, 4.3), 0, 4.3, RED, 2.4)
    a.guide(0, 3, 6, 3, GRAY).yt(1, "1").yt(3, "M")
    a.t(5.9, 1.25, "input u(t)", BLUE, "end").t(3.2, 4.1, "output t: passes any M", RED, "end")
    b = Ax(440, 30, 300, 150, 0, 4 * math.pi, -1.6, 1.6, "t", "y = x(t) cos t")
    b.raw(rbox(b.X(0), b.Y(1.0), b.X(4 * math.pi), b.Y(-1.0), GREEN, GREEN, 0.08, width=0))
    b.pts([(0, 1), (4 * math.pi, 1)], BLUE, 2.0, "6 4").fn(math.cos, 0, 4 * math.pi, GREEN, 2.2)
    b.yt(1, "M").yt(-1, "−M").t(4 * math.pi, 1.3, "input x = M", BLUE, "end")
    write_svg("sg1-stability", svg(790, 225, a.g(), b.g(),
                                   cap(200, 212, "a bounded step gives a ramp that grows forever: unstable", RED),
                                   cap(590, 212, "|cos t| ≤ 1, so |y| ≤ M stays inside the band: stable", GREEN)))


def fig_not_invertible():
    o = [ctext(130, 22, "y = x²", CC, 13, weight="bold")]
    o += [tbox(30, 45, 110, 75, ["x = 2"], RED), tbox(30, 95, 110, 125, ["x = −2"], RED), tbox(30, 145, 110, 175, ["x = 3"], GRAY),
          tbox(170, 70, 240, 100, ["y = 4"], RED), tbox(170, 145, 240, 175, ["y = 9"], GRAY),
          vec(110, 60, 168, 82, RED, 1.6), vec(110, 110, 168, 90, RED, 1.6), vec(110, 160, 168, 160, GRAY, 1.6),
          ctext(140, 200, "two inputs, one output:", RED, 11), ctext(140, 215, "the sign is lost", RED, 11)]
    xs = [(0, 1.0), (1, 2.0), (2, 1.5), (3, -1.0), (4, 2.0), (5, 1.0)]
    a = Ax(340, 30, 330, 70, -0.5, 5.6, -1.4, 2.4, "n", "x[n]", origin=False, yaxis_at=-0.5)
    a.stems(xs, BLUE)
    b = Ax(340, 140, 330, 70, -0.5, 5.6, -1.4, 4.4, "n", "y[n] = (1 + (−1)^n) x[n]", origin=False, yaxis_at=-0.5)
    b.stems([(n, 2 * v if n % 2 == 0 else 0) for n, v in xs], PURPLE)
    for n, v in xs:
        a.xt(n, str(n), below=-10 if v < 0 else 13)
        if n % 2:
            b.raw(ctext(b.X(n), b.Y(0), "×", RED, 16))
    b.xt(0, "0").xt(2, "2").xt(4, "4")
    o += [a.g(), b.g(), ctext(505, 228, "odd samples are multiplied by 0 (red ×) and cannot be got back", RED, 11)]
    write_svg("sg1-not-invertible", svg(740, 240, *o))


def fig_lti_delays():
    o = [ctext(40, 80, "x(t)", CC, 13, italic=True),
         vec(62, 80, 98, 80, CC, 1.4), tbox(100, 62, 200, 98, ["delay τ"], ORANGE, ORANGE),
         vec(200, 80, 278, 80, CC, 1.4), ctext(240, 68, "x(t − τ)", ORANGE, 12),
         tbox(280, 62, 380, 98, ["h(t)"], BLUE, BLUE),
         vec(380, 80, 438, 80, CC, 1.4), ctext(409, 68, "y(t − τ)", BLUE, 11),
         tbox(440, 62, 540, 98, ["delay τ"], ORANGE, ORANGE),
         vec(540, 80, 598, 80, CC, 1.4), ctext(606, 80, "y(t − 2τ)", PURPLE, 14, anchor="start", weight="bold"),
         rbox(270, 46, 550, 114, PURPLE, dash="5 4", width=1.4, r=8),
         ctext(410, 32, "together: the system with impulse response h(t − τ)", PURPLE, 12),
         ctext(370, 140, "each delay adds τ: two delays give 2τ", CC, 12)]
    write_svg("sg1-lti-delays", svg(720, 155, *o))


fig_time_window(); fig_causality_map(); fig_two_routes(); fig_ti_x2t(); fig_stability(); fig_not_invertible(); fig_lti_delays()


# ---------------- Lesson 8: chapter summary -------------

def fig_summary_family():
    o = []
    boxes = [(40, "δ(t)", "unit impulse", RED), (290, "u(t)", "unit step", BLUE), (540, "r(t) = t u(t)", "unit ramp", GREEN)]
    for x0, name, sub, col in boxes:
        o.append(rbox(x0, 40, x0 + 170, 160, col, col, 0.06, r=8))
        o.append(ctext(x0 + 85, 58, name, col, 13, weight="bold"))
        o.append(ctext(x0 + 85, 148, sub, CC, 11))
    a = Ax(65, 75, 115, 55, -1, 1.6, 0, 1.25, "t", "", origin=False)
    a.imp(0, 1.1, "area 1", RED)
    b = Ax(315, 75, 115, 55, -1, 1.6, 0, 1.25, "t", "", origin=False)
    b.pts([(-1, 0), (0, 0), (0, 1), (1.6, 1)], BLUE)
    c = Ax(565, 75, 115, 55, -1, 1.6, 0, 1.25, "t", "", origin=False)
    c.pts([(-1, 0), (0, 0), (1.25, 1.25)], GREEN)
    o += [a.g(), b.g(), c.g()]
    for x0 in (210, 460):
        o.append(vec(x0 + 5, 82, x0 + 75, 82, CC, 1.6))
        o.append(ctext(x0 + 40, 72, "integrate", CC, 11))
        o.append(vec(x0 + 75, 122, x0 + 5, 122, PURPLE, 1.6))
        o.append(ctext(x0 + 40, 136, "d/dt", PURPLE, 11))
    o.append(ctext(125, 190, "sgn(t) = 2u(t) − 1", CC, 12))
    o.append(ctext(375, 190, "pulse = u(t) − u(t − T)", CC, 12))
    o.append(ctext(625, 190, "δ[n] = u[n] − u[n − 1]", CC, 12))
    write_svg("sg1-summary-family", svg(750, 210, *o))


def fig_summary_tests():
    rows = [("Memoryless", "only x at the same instant?", "x(t − 1), ∫ up to t", GREEN),
            ("Causal", "every argument ≤ t, for every t?", "x(t + 1), x(2t), x(−t)", GREEN),
            ("Linear", "zero in zero out, x to power 1?", "x², 2x + 3, sin x", BLUE),
            ("Time-invariant", "no clock t outside x, only shifts inside?", "t x(t), x(2t), x(t) cos t", ORANGE),
            ("BIBO stable", "every bounded input, bounded output?", "integrator, t x(t), d/dt", RED),
            ("Invertible", "different inputs, different outputs?", "x², d/dt, zeroed samples", PURPLE)]
    o = [ctext(30, 22, "Property", CC, 12, anchor="start", weight="bold"),
         ctext(170, 22, "Ask", CC, 12, anchor="start", weight="bold"),
         ctext(485, 22, "Fails for, e.g.", CC, 12, anchor="start", weight="bold")]
    for k, (p, q, f, col) in enumerate(rows):
        y = 52 + 36 * k
        o.append(rbox(20, y - 15, 740, y + 15, col, col, 0.08, r=5, width=1))
        o.append(ctext(30, y, p, col, 12, anchor="start", weight="bold"))
        o.append(ctext(170, y, q, CC, 12, anchor="start"))
        o.append(ctext(485, y, f, CC, 12, anchor="start"))
    o.append(ctext(380, 272, "to prove “no”, one counter-example is enough", CC, 12))
    write_svg("sg1-summary-tests", svg(760, 285, *o))


def fig_summary_avg_rms():
    data = [("sine", 0, 1 / math.sqrt(2)), ("full-wave", 2 / math.pi, 1 / math.sqrt(2)),
            ("half-wave", 1 / math.pi, 0.5), ("square ±A", 0, 1.0),
            ("sawtooth 0→A", 0.5, 1 / math.sqrt(3)), ("triangle ±A", 0, 1 / math.sqrt(3))]
    a = Ax(70, 30, 600, 170, 0, 6, 0, 1.1, "", "× peak A", origin=False)
    a.yt(1, "1").yt(0.5, "0.5")
    a.guide(0, 1, 6, 1, GRAY)
    o = []
    for k, (nm, av, rm) in enumerate(data):
        x = k + 0.5
        for dx, v, col in ((-0.17, av, RED), (0.17, rm, GREEN)):
            if v > 0:
                o.append(rbox(a.X(x + dx - 0.14), a.Y(v), a.X(x + dx + 0.14), a.Y(0), col, col, 0.35, width=1))
            o.append(ctext(a.X(x + dx), a.Y(v) - 9, f"{v:.3f}".rstrip("0").rstrip(".") if v else "0", col, 10))
        o.append(ctext(a.X(x), a.Y(0) + 14, nm, CC, 11))
    o += [rbox(500, 8, 512, 20, RED, RED, 0.35, width=1), ctext(518, 14, "average", RED, 11, anchor="start"),
          rbox(590, 8, 602, 20, GREEN, GREEN, 0.35, width=1), ctext(608, 14, "RMS", GREEN, 11, anchor="start")]
    write_svg("sg1-summary-avg-rms", svg(720, 235, a.g(), *o))


fig_summary_family(); fig_summary_tests(); fig_summary_avg_rms()
