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
