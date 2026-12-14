"""Concept figures for Electric Circuits Ch 4 (network theorems).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
L = 'stroke="currentColor" fill="none" stroke-width="1.6"'
DASH = 'stroke="currentColor" fill="none" stroke-width="1.2" stroke-dasharray="5 4"'
BLUE = "#2f6bff"
RED = "#e5484d"
GREEN = "#1f9d55"
PURPLE = "#8e4ec6"
ORANGE = "#d9822b"


def write(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, attrs=L):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {attrs}/>'


def circle(cx, cy, r, attrs=L):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" {attrs}/>'


def vec(x1, y1, x2, y2, color="currentColor", width=2.2, dash=False, head=9):
    d = ' stroke-dasharray="6 4"' if dash else ""
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    px, py = -math.sin(ang) * head * 0.45, math.cos(ang) * head * 0.45
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')


def ctext(x, y, s, color, size=13, anchor="middle", italic=True, weight=None):
    st = ' font-style="italic"' if italic else ""
    wt = f' font-weight="{weight}"' if weight else ""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{st}{wt}>{s}</text>')


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def coil_zig(x1, y1, x2, y2, n=5, amp=6):
    """A winding drawn as a small zig-zag along a straight line."""
    pts = [(x1, y1)]
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    m = 2 * n
    for i in range(1, m):
        t = i / m
        s = amp if i % 2 else -amp
        pts.append((x1 + dx * t + px * s, y1 + dy * t + py * s))
    pts.append((x2, y2))
    return '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" stroke="currentColor" fill="none" stroke-width="1.6"/>'


def resistor(o, x1, y, x2, lab, below=False):
    """Horizontal zig-zag resistor from x1 to x2 at height y."""
    o.append(coil_zig(x1, y, x2, y, n=4, amp=7))
    o.append(ctext((x1 + x2) / 2, y + (20 if below else -18), lab, "currentColor", 13))


def vsrc(o, x, y1, y2, lab):
    cy = (y1 + y2) / 2
    o.append(line(x, y1, x, cy - 18)); o.append(line(x, cy + 18, x, y2))
    o.append(circle(x, cy, 18))
    o.append(ctext(x, cy - 7, "+", "currentColor", 13, italic=False)); o.append(ctext(x, cy + 8, "−", "currentColor", 13, italic=False))
    o.append(ctext(x - 26, cy, lab, "currentColor", 13, anchor="end"))


def fig_thevenin():
    o = []
    o.append(f'<rect x="30" y="40" width="200" height="150" rx="10" stroke="currentColor" fill="{BLUE}" fill-opacity="0.08" stroke-width="1.6"/>')
    o.append(ctext(130, 100, "any linear circuit", "currentColor", 13, italic=False))
    o.append(ctext(130, 120, "(sources + resistors)", "currentColor", 11, italic=False))
    for y, lab in [(70, "a"), (160, "b")]:
        o.append(line(230, y, 280, y)); o.append(circle(284, y, 4)); o.append(ctext(296, y, lab, "currentColor", 13, anchor="start"))
    o.append(ctext(340, 115, "=", "currentColor", 28, italic=False))
    vsrc(o, 420, 70, 160, "Vth")
    o.append(line(420, 70, 450, 70)); resistor(o, 450, 70, 530, "Rth"); o.append(line(530, 70, 570, 70))
    o.append(line(420, 160, 570, 160))
    for y, lab in [(70, "a"), (160, "b")]:
        o.append(circle(574, y, 4)); o.append(ctext(586, y, lab, "currentColor", 13, anchor="start"))
    o.append(ctext(300, 225, "Vth = open-circuit voltage across a–b", BLUE, 12, italic=False))
    o.append(ctext(300, 245, "Rth = resistance seen from a–b with independent sources killed", BLUE, 12, italic=False))
    o.append(ctext(300, 265, "(voltage source → short, current source → open); also Rth = Voc / Isc", "currentColor", 11, italic=False))
    write("ec4-thevenin", svg(620, 280, "\n".join(o)))


def fig_maxpower():
    o = []
    X = lambda r: 70 + r * 110
    Y = lambda p: 230 - p * 170
    o.append(vec(X(0), Y(0), X(4.4), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(0), X(0), Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(4.4) + 6, Y(0), "RL / Rth", "currentColor", 12, anchor="start")); o.append(ctext(X(0) + 8, Y(1.15), "power in RL (as a fraction of Pmax)", "currentColor", 12, anchor="start"))
    rs = [i * 0.02 for i in range(1, 211)]
    pts = " ".join(f"{X(r):.1f},{Y(4 * r / (1 + r) ** 2):.1f}" for r in rs)
    o.append(f'<polyline points="{pts}" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    eff = " ".join(f"{X(r):.1f},{Y(r / (1 + r)):.1f}" for r in rs)
    o.append(f'<polyline points="{eff}" stroke="{GREEN}" fill="none" stroke-width="1.8" stroke-dasharray="6 4"/>')
    o.append(line(X(1), Y(0), X(1), Y(1), DASH)); o.append(circle(X(1), Y(1), 4, f'fill="{BLUE}" stroke="none"'))
    o.append(ctext(X(1) + 8, Y(1) - 12, "peak when RL = Rth: Pmax = Vth² / (4 Rth)", BLUE, 12, italic=False, anchor="start"))
    o.append(circle(X(1), Y(0.5), 4, f'fill="{GREEN}" stroke="none"'))
    o.append(ctext(X(1) + 10, Y(0.5) + 14, "efficiency only 50 % there", GREEN, 12, italic=False, anchor="start"))
    o.append(ctext(X(3.6), Y(0.8) - 12, "efficiency", GREEN, 11, italic=False))
    for v in (1, 2, 3, 4):
        o.append(line(X(v), Y(0) - 3, X(v), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"')); o.append(ctext(X(v), Y(0) + 14, str(v), "currentColor", 11, italic=False))
    write("ec4-maxpower", svg(620, 260, "\n".join(o)))


# ---------------- graphs added in the Dec 2026 rewrite (figkit helpers) ----------------
import figkit as fk  # noqa: E402
GRAY = fk.GRAY


def _arrowtext(x, y, s, color, size=12, anchor="middle"):
    return fk.note(x, y, s, size, anchor=anchor, color=color)


def fig_linear_vi():
    o = []
    # left: resistor
    X, Y, parts = fk.axes(50, 30, 220, 170, 0, 1.0, 0, 1.0, "v", "i")
    o += parts
    o.append(fk.poly([(X(0), Y(0)), (X(0.95), Y(0.95))], BLUE, 2.4))
    for v, lab in ((0.4, "v1"), (0.8, "2 v1")):
        o.append(fk.cline(X(v), Y(0), X(v), Y(v), dash="4 3"))
        o.append(fk.cline(X(0), Y(v), X(v), Y(v), dash="4 3"))
        o.append(fk.dot(X(v), Y(v), 4, BLUE))
        o.append(fk.note(X(v), Y(0) + 14, lab, 11))
    o.append(fk.note(X(0) - 6, Y(0.4), "i1", 11, anchor="end"))
    o.append(fk.note(X(0) - 6, Y(0.8), "2 i1", 11, anchor="end"))
    o.append(fk.note(160, 250, "resistor: a straight line through 0", 12, color=BLUE))
    o.append(fk.note(160, 268, "double v → double i", 12, color=GREEN))
    # right: diode
    X, Y, parts = fk.axes(370, 30, 220, 170, 0, 1.0, 0, 1.0, "v", "i")
    o += parts
    f = lambda v: 0.95 * (math.exp(v / 0.08) - 1) / (math.exp(0.85 / 0.08) - 1)
    o.append(fk.poly(fk.curve(f, 0, 0.85, X, Y, 160), RED, 2.4))
    for v, lab in ((0.4, "v1"), (0.8, "2 v1")):
        o.append(fk.cline(X(v), Y(0), X(v), Y(f(v)), dash="4 3"))
        o.append(fk.dot(X(v), Y(f(v)), 4, RED))
        o.append(fk.note(X(v), Y(0) + 14, lab, 11))
    o.append(fk.note(X(0.8) - 8, Y(f(0.8)), "far more than double", 11, anchor="end", color=RED))
    o.append(fk.note(480, 250, "diode: a curve", 12, color=RED))
    o.append(fk.note(480, 268, "double v → NOT double i", 12, color=RED))
    write("ec4-linear-vi", svg(640, 282, "\n".join(o)))


def fig_power_parabola():
    o = []
    X, Y, parts = fk.axes(70, 25, 420, 190, 0, 3.4, 0, 22, "current (in units of i1)", "power P = I²R (W)")
    o += parts
    o.append(fk.poly(fk.curve(lambda x: 2 * x * x, 0, 3.3, X, Y), BLUE, 2.4))
    pts = [(1, 2, "i1 alone: 2 W", BLUE), (2, 8, "2 i1 alone: 8 W", BLUE), (3, 18, "together 3 i1: 18 W", GREEN)]
    for x, p, lab, col in pts:
        o.append(fk.cline(X(x), Y(0), X(x), Y(p), dash="4 3"))
        o.append(fk.dot(X(x), Y(p), 4.5, col))
        o.append(fk.note(X(x) - 8, Y(p) - 2, lab, 12, anchor="end", color=col))
        o.append(fk.note(X(x), Y(0) + 14, str(x), 11))
    o.append(fk.cline(X(0), Y(10), X(3.3), Y(10), RED, 1.6, dash="6 4"))
    o.append(fk.note(X(0.1), Y(10) - 10, "2 + 8 = 10 W: wrong", 12, anchor="start", color=RED))
    o.append(fk.note(290, 272, "the extra 8 W is the cross term 2R i1 i2 = 2 × R × i1 × 2 i1 = 4 × (R i1²)", 12, color=GREEN))
    write("ec4-power-parabola", svg(580, 285, "\n".join(o)))


def fig_source_vi():
    o = []
    titles = [("ideal voltage source", "flat: V never changes (R = 0)", BLUE),
              ("ideal current source", "vertical: I never changes (R = ∞)", ORANGE),
              ("practical source (either form)", "sloping: V = Voc − R I", GREEN)]
    for k, (t1, t2, col) in enumerate(titles):
        ox = 40 + k * 230
        X, Y, parts = fk.axes(ox, 30, 160, 140, 0, 1.0, 0, 1.0, "I", "V")
        o += parts
        if k == 0:
            o.append(fk.poly([(X(0), Y(0.7)), (X(0.95), Y(0.7))], col, 2.6))
            o.append(fk.note(X(0) - 6, Y(0.7), "Vs", 12, anchor="end"))
        elif k == 1:
            o.append(fk.poly([(X(0.6), Y(0)), (X(0.6), Y(0.95))], col, 2.6))
            o.append(fk.note(X(0.6), Y(0) + 14, "Is", 12))
        else:
            o.append(fk.poly([(X(0), Y(0.75)), (X(0.8), Y(0))], col, 2.6))
            o.append(fk.dot(X(0), Y(0.75), 4, col))
            o.append(fk.dot(X(0.8), Y(0), 4, col))
            o.append(fk.note(X(0) + 8, Y(0.75) - 10, "Voc = Vs = Is R", 11, anchor="start", color=col))
            o.append(fk.note(X(0.8), Y(0) + 14, "Isc = Vs / R = Is", 11, color=col))
            o.append(fk.note(X(0.48), Y(0.45), "slope R", 11, anchor="start"))
        o.append(fk.note(ox + 80, 222, t1, 12, weight="bold"))
        o.append(fk.note(ox + 80, 240, t2, 11, color=col))
    write("ec4-source-vi", svg(700, 255, "\n".join(o)))


def fig_vi_line():
    o = []
    X, Y, parts = fk.axes(90, 25, 400, 220, 0, 3.4, 0, 10, "I drawn from a (A)", "V across a–b (V)")
    o += parts
    o.append(fk.poly([(X(0), Y(9)), (X(3), Y(0))], BLUE, 2.6))
    o.append(fk.dot(X(0), Y(9), 5, BLUE))
    o.append(fk.dot(X(3), Y(0), 5, ORANGE))
    o.append(fk.note(X(0) - 8, Y(9), "Voc = 9 V", 12, anchor="end", color=BLUE))
    o.append(fk.note(X(3), Y(0) + 16, "Isc = 3 A", 12, color=ORANGE))
    rows = []
    for r, col in ((15, GRAY), (6, GREEN), (3, PURPLE)):
        i = 9 / (3 + r)
        v = r * i
        imax = min(2.3, 9.8 / r)
        o.append(fk.cline(X(0), Y(0), X(imax), Y(r * imax), col, 1.2, dash="5 4"))
        o.append(fk.dot(X(i), Y(v), 4.5, col))
        rows.append((f"● {r} Ω load: {i:g} A, {v:g} V", col))
    for k, (t, col) in enumerate(rows):
        o.append(fk.note(X(2.0), Y(9.4 - 0.8 * k), t, 12, anchor="start", color=col))
    o.append(fk.note(X(1.6), Y(0.9), "slope = Voc / Isc = Rth = 3 Ω", 12, anchor="start", color=BLUE))
    o.append(fk.note(290, 300, "dashed: each load's own line V = RL × I; the working point is where it meets the network's line", 11))
    write("ec4-vi-line", svg(590, 312, "\n".join(o)))


def fig_neg_rth():
    o = []
    X, Y, parts = fk.axes(70, 25, 380, 200, 0, 3.2, 0, 12, "I drawn from a", "V across a–b")
    o += parts
    o.append(fk.poly([(X(0), Y(6)), (X(2), Y(0))], GREEN, 2.6))
    o.append(fk.poly([(X(0), Y(6)), (X(1.9), Y(11.7))], RED, 2.6))
    o.append(fk.dot(X(0), Y(6), 4.5))
    o.append(fk.note(X(0) - 6, Y(6), "Voc", 12, anchor="end"))
    o.append(fk.note(X(1.2), Y(4.6), "Rth = +3 Ω: V falls as I rises", 12, anchor="start", color=GREEN))
    o.append(fk.note(X(1.95), Y(11.0), "Rth = −3 Ω: V rises as I rises", 12, anchor="start", color=RED))
    o.append(fk.note(270, 282, "a negative resistance pushes current out instead of resisting it (needs a dependent source)", 11))
    write("ec4-neg-rth", svg(580, 295, "\n".join(o)))


def fig_conjugate():
    o = []
    X, Y, parts = fk.axes(60, 25, 360, 240, -0.5, 7.5, -5, 5, "R (Ω)", "jX (Ω)")
    o += parts
    o.append(fk.vec(X(0), Y(0), X(3), Y(4), BLUE, 2.4))
    o.append(fk.vec(X(0), Y(0), X(3), Y(-4), GREEN, 2.4))
    o.append(fk.cline(X(3), Y(4), X(3), Y(-4), GRAY, 1.2, dash="4 3"))
    o.append(fk.vec(X(0), Y(0) + 0, X(6), Y(0), PURPLE, 3.0))
    o.append(fk.note(X(3) + 8, Y(4), "Zs = 3 + j4 (source)", 12, anchor="start", color=BLUE))
    o.append(fk.note(X(3) + 8, Y(-4), "ZL = Zs* = 3 − j4 (best load)", 12, anchor="start", color=GREEN))
    o.append(fk.note(X(6), Y(0) - 14, "Zs + ZL = 6 Ω", 12, color=PURPLE))
    o.append(fk.note(X(6), Y(0) + 16, "(reactances cancel)", 11, color=PURPLE))
    o.append(fk.note(X(3) + 8, Y(0.9), "mirror", 11, anchor="start", color=GRAY))
    write("ec4-conjugate", svg(520, 290, "\n".join(o)))


def fig_resistive_load():
    o = []
    X, Y, parts = fk.axes(80, 25, 400, 200, 0, 16, 0, 0.07, "RL (Ω)", "P / V² (per volt²)")
    o += parts
    f = lambda r: r / ((4 + r) ** 2 + 9)
    o.append(fk.poly(fk.curve(f, 0, 15.5, X, Y, 200), BLUE, 2.4))
    o.append(fk.cline(X(0), Y(1 / 16), X(15.5), Y(1 / 16), GREEN, 1.4, dash="6 4"))
    o.append(fk.note(X(15.5), Y(1 / 16) - 10, "conjugate load 4 − j3: 0.0625", 11, anchor="end", color=GREEN))
    o.append(fk.cline(X(5), Y(0), X(5), Y(f(5)), dash="4 3"))
    o.append(fk.dot(X(5), Y(f(5)), 4.5, BLUE))
    o.append(fk.note(X(6), Y(0.033), "peak at RL = |Zs| = 5 Ω", 12, anchor="start", color=BLUE))
    o.append(fk.note(X(6), Y(0.026), "P = 0.0556 V²", 12, anchor="start", color=BLUE))
    o.append(fk.cline(X(4), Y(0), X(4), Y(f(4)), RED, 1.2, dash="4 3"))
    o.append(fk.dot(X(4), Y(f(4)), 4, RED))
    o.append(fk.note(X(4) - 6, Y(0.02), "RL = 4 Ω (real part):", 11, anchor="end", color=RED))
    o.append(fk.note(X(4) - 6, Y(0.014), "P = 0.0548 V²", 11, anchor="end", color=RED))
    for v in (4, 5, 10, 15):
        o.append(fk.note(X(v), Y(0) + 14, str(v), 11))
    o.append(fk.note(280, 262, "source Zs = 4 + j3; the load may only be a resistor", 12))
    write("ec4-resistive-load", svg(560, 275, "\n".join(o)))


def fig_current_locus():
    o = []
    cx, cy, sc = 150, 60, 170  # origin of the phasor plane, pixels per (V/X)
    P = lambda x, y: (cx + sc * x, cy - sc * y)
    o.append(fk.vec(*P(-0.1, 0), *P(1.25, 0), "currentColor", 1.6))
    o.append(fk.note(*P(1.27, 0.06), "V (reference)", 12, anchor="start"))
    pts = [(math.radians(a)) for a in range(0, 181, 3)]
    o.append(fk.poly([P(0.5 * math.sin(t), -0.5 - 0.5 * math.cos(t)) for t in pts], BLUE, 2.4))
    o.append(fk.cline(*P(0, 0), *P(0, -1), GRAY, 1.2, dash="4 3"))
    o.append(fk.note(*P(-0.04, -0.5), "diameter V / X", 12, anchor="end", color=GRAY))
    for r, col, lab in ((0.0, ORANGE, "R = 0: I = V / X, 90° lag"), (1.0, GREEN, "R = X: 45° lag, most power"), (3.0, PURPLE, "R = 3X")):
        phi = math.atan2(1, r) if r else math.pi / 2
        mag = math.sin(phi)
        x, y = mag * math.cos(phi), -mag * math.sin(phi)
        o.append(fk.vec(*P(0, 0), *P(x, y), col, 2.2))
        o.append(fk.note(P(x, y)[0] + 8, P(x, y)[1] + 4, lab, 12, anchor="start", color=col))
    o.append(fk.dot(*P(0, 0), 4))
    o.append(fk.note(*P(0.06, 0.08), "R = ∞: I = 0", 12, anchor="start", color=RED))
    o.append(fk.note(300, 268, "tip of I as R goes from 0 to ∞: a semicircle", 12, color=BLUE))
    write("ec4-current-locus", svg(560, 285, "\n".join(o)))


FIGS = {"ec4-thevenin": fig_thevenin, "ec4-maxpower": fig_maxpower,
        "ec4-linear-vi": fig_linear_vi, "ec4-power-parabola": fig_power_parabola,
        "ec4-source-vi": fig_source_vi, "ec4-vi-line": fig_vi_line, "ec4-neg-rth": fig_neg_rth,
        "ec4-conjugate": fig_conjugate, "ec4-resistive-load": fig_resistive_load,
        "ec4-current-locus": fig_current_locus}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
