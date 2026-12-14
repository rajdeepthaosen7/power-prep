"""Concept figures for Electric Circuits Ch 5 (transients), added in the Dec 2026 rewrite.
Registered in build_figures.py (run that one), or run this file directly: python3 build_figures_2.py [keys].
Circuits: schemdraw. Graphs: hand-made SVG with figkit. Lines and text use currentColor; colours carry meaning:
blue = what the capacitor / inductor is replaced by, green = steady state / final value, red = transient part,
orange = switching instant or initial slope, purple = the source or envelope.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from svgkit import drawing_svg  # noqa: E402
import figkit as fk  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

BLUE, RED, GREEN, PURPLE, ORANGE, GRAY, TEAL = fk.BLUE, fk.RED, fk.GREEN, fk.PURPLE, fk.ORANGE, fk.GRAY, fk.TEAL
CC = fk.CC


def write(name, content):
    with open(os.path.join(HERE, name + ".svg"), "w") as f:
        f.write(content)


def save(name, d):
    write(name, drawing_svg(d))


def D():
    return schemdraw.Drawing(show=False, unit=2.6)


def T(d, xy, s, color=None, size=None):
    kw = {"fontsize": size} if size else {}
    lab = elm.Label().at(xy).label(s, **kw)
    if color:
        lab = lab.color(color)
    d += lab


def closed_switch(d, at, length, label):
    """A closed switch: a plain wire with two small contact dots."""
    d += elm.Line().at(at).right().length(length)
    T(d, (at[0] + length / 2 + 0.35, at[1] - 0.5), label, size=12)
    d += elm.Dot(open=True).at(at)
    d += elm.Dot(open=True).at((at[0] + length, at[1]))


def open_switch(d, at, length, label):
    d += elm.Switch().at(at).right().length(length)
    T(d, (at[0] + length / 2 + 0.35, at[1] - 0.5), label, size=12)


def gap_v(d, at, length, label, color=GREEN):
    d += elm.Line().at(at).down().length(0.6)
    d += elm.Gap().down().length(length - 1.2).label(label, loc="bottom", color=color)
    d += elm.Line().down().length(0.6)
    d += elm.Dot(open=True).at((at[0], at[1] - 0.6)).color(color)
    d += elm.Dot(open=True).at((at[0], at[1] - length + 0.6)).color(color)


# ---------------------------------------------------------------- lesson 1

def fig_no_jump():
    """Why v_C cannot jump: a jump needs an infinite current spike; a real circuit gives a smooth rise."""
    o = []
    # left panel: impossible jump
    X, Y, parts = fk.axes(60, 40, 200, 90, 0, 4, 0, 1.2, "", "vC")
    o += parts
    o.append(fk.poly([(X(0), Y(0)), (X(1), Y(0)), (X(1), Y(1)), (X(4), Y(1))], RED, 2.4))
    o.append(fk.note(X(2), 22, "a sudden jump in vC ...", 12, color=RED))
    X2, Y2, parts2 = fk.axes(60, 175, 200, 80, 0, 4, 0, 1.2, "", "iC")
    o += parts2
    o.append(fk.vec(X2(1), Y2(0), X2(1), Y2(1.25), RED, 2.4))
    o.append(fk.note(X2(1) + 10, Y2(0.9), "infinite spike", 12, anchor="start", color=RED))
    o.append(fk.note(160, 290, "... needs infinite current (iC = C dvC/dt): impossible", 12, color=RED))
    # right panel: real
    X, Y, parts = fk.axes(380, 40, 200, 90, 0, 4, 0, 1.2, "", "vC")
    o += parts
    o.append(fk.poly([(X(0), Y(0)), (X(1), Y(0))] + fk.curve(lambda t: 1 - math.exp(-(t - 1) * 2.2), 1, 4, X, Y), GREEN, 2.4))
    o.append(fk.note(X(2), 22, "a real circuit: vC bends smoothly ...", 12, color=GREEN))
    X2, Y2, parts2 = fk.axes(380, 175, 200, 80, 0, 4, 0, 1.2, "", "iC")
    o += parts2
    o.append(fk.poly([(X2(0), Y2(0)), (X2(1), Y2(0)), (X2(1), Y2(0.9))] +
                     fk.curve(lambda t: 0.9 * math.exp(-(t - 1) * 2.2), 1, 4, X2, Y2), GREEN, 2.4))
    o.append(fk.note(X2(1) + 10, Y2(0.95), "finite jump", 12, anchor="start", color=GREEN))
    o.append(fk.note(480, 290, "... while iC may jump to a finite value", 12, color=GREEN))
    for xx in (60, 380):
        for yy in (130, 255):
            o.append(fk.note(xx + 222, yy, "t", 12, anchor="start"))
    o.append(fk.cline(320, 20, 320, 300, GRAY, 1, "4 4"))
    o.append(fk.note(320, 318, "The same for an inductor: swap vC for iL and iC for vL (vL = L diL/dt).", 12))
    write("ec5-no-jump", fk.svg(640, 330, "\n".join(o)))


def fig_lc():
    """Picture table: what C and L look like at t = 0+ and at t = infinity (DC)."""
    d = D()
    xs = [0.0, 6.0, 11.0]
    T(d, (xs[0] + 1.0, 2.1), "the element")
    T(d, (xs[1] + 1.0, 2.1), "at t = 0+")
    T(d, (xs[2] + 1.0, 2.1), "at t = ∞ (DC)")
    rows = [("C, uncharged (v = 0)", "C"), ("C, charged to V0", "C"), ("L, no current (i = 0)", "L"), ("L, carrying I0", "L")]
    for k, (name, kind) in enumerate(rows):
        y = -k * 2.6
        T(d, (xs[0] + 1.0, y + 0.9), name, size=12)
        if kind == "C":
            d += elm.Capacitor().at((xs[0], y)).right().length(2.0)
        else:
            d += elm.Inductor2().at((xs[0], y)).right().length(2.0)
        # at 0+
        if k == 0:
            d += elm.Line().at((xs[1], y)).right().length(2.0).color(BLUE)
            T(d, (xs[1] + 1.0, y - 0.6), "short circuit (a wire)", BLUE, 12)
        elif k == 1:
            d += elm.SourceV().at((xs[1], y)).right().length(2.0).color(BLUE)
            T(d, (xs[1] + 1.0, y - 0.9), "voltage source V0", BLUE, 12)
        elif k == 2:
            d += elm.Line().at((xs[1], y)).right().length(0.6).color(BLUE)
            d += elm.Dot(open=True).color(BLUE)
            d += elm.Gap().right().length(0.8)
            d += elm.Dot(open=True).color(BLUE)
            d += elm.Line().right().length(0.6).color(BLUE)
            T(d, (xs[1] + 1.0, y - 0.6), "open circuit (a break)", BLUE, 12)
        else:
            d += elm.SourceI().at((xs[1], y)).right().length(2.0).color(BLUE)
            T(d, (xs[1] + 1.0, y - 0.9), "current source I0", BLUE, 12)
        # at infinity
        if kind == "C":
            d += elm.Line().at((xs[2], y)).right().length(0.6).color(GREEN)
            d += elm.Dot(open=True).color(GREEN)
            d += elm.Gap().right().length(0.8)
            d += elm.Dot(open=True).color(GREEN)
            d += elm.Line().right().length(0.6).color(GREEN)
            T(d, (xs[2] + 1.0, y - 0.6), "open circuit (i = 0)", GREEN, 12)
        else:
            d += elm.Line().at((xs[2], y)).right().length(2.0).color(GREEN)
            T(d, (xs[2] + 1.0, y - 0.6), "short circuit (v = 0)", GREEN, 12)
    T(d, (6.5, -9.6), "why: vC and iL cannot jump at switching; in DC steady state nothing changes, so iC = 0 and vL = 0", size=12)
    save("ec5-lc", d)


def _rc_panel(d, x0, mode):
    """Source 12 V, switch, 2 ohm to node a; from a: C and 6 ohm in parallel to the bottom wire."""
    y0 = 0
    d += elm.SourceV().at((x0, y0)).up().length(3.0).label("12 V", loc="bottom")
    top = (x0, y0 + 3.0)
    if mode == "before":
        closed_switch(d, top, 1.2, "S closed")
    else:
        open_switch(d, top, 1.2, "S open")
    d += elm.Resistor().at((x0 + 1.2, y0 + 3.0)).right().length(1.8).label("2 Ω")
    a = (x0 + 3.0, y0 + 3.0)
    d += elm.Dot().at(a)
    d += elm.Line().at(a).right().length(1.8)
    d += elm.Resistor().at((x0 + 4.8, y0 + 3.0)).down().length(3.0).label("6 Ω", loc="bottom")
    d += elm.Line().at((x0 + 4.8, y0)).left().length(4.8)
    d += elm.Dot().at((x0 + 3.0, y0))
    if mode == "before":
        gap_v(d, a, 3.0, "C = open", GREEN)
        T(d, (x0 + 3.9, y0 + 3.45), "1.5 A →", RED, 12)
        T(d, (x0 + 2.4, y0 - 0.7), "vC = 6 × 1.5 = 9 V", GREEN, 12)
        T(d, (x0 + 2.4, y0 + 4.8), "(a) t = 0−: old steady state")
    elif mode == "after":
        d += elm.SourceV().at((x0 + 3.0, y0)).up().length(3.0).color(BLUE).label("9 V", loc="bottom", color=BLUE)
        T(d, (x0 + 3.9, y0 + 3.45), "1.5 A →", RED, 12)
        T(d, (x0 + 2.4, y0 - 0.7), "C kept its 9 V: a voltage source", BLUE, 12)
        T(d, (x0 + 2.4, y0 + 4.8), "(b) t = 0+: just after opening")
    else:
        gap_v(d, a, 3.0, "C = open", GREEN)
        T(d, (x0 + 2.4, y0 - 0.7), "no source left: vC = 0, i = 0", GREEN, 12)
        T(d, (x0 + 2.4, y0 + 4.8), "(c) t = ∞: new steady state")


def fig_steps_c():
    d = D()
    for k, mode in enumerate(["before", "after", "final"]):
        _rc_panel(d, k * 7.6, mode)
    save("ec5-steps-c", d)


def _rl_panel(d, x0, mode):
    """Source 12 V, switch, 3 ohm to node a; from a: L (2 H) and 6 ohm in parallel."""
    y0 = 0
    d += elm.SourceV().at((x0, y0)).up().length(3.0).label("12 V", loc="bottom")
    top = (x0, y0 + 3.0)
    if mode == "before":
        closed_switch(d, top, 1.2, "S closed")
    else:
        open_switch(d, top, 1.2, "S open")
    d += elm.Resistor().at((x0 + 1.2, y0 + 3.0)).right().length(1.8).label("3 Ω")
    a = (x0 + 3.0, y0 + 3.0)
    d += elm.Dot().at(a)
    d += elm.Line().at(a).right().length(1.8)
    d += elm.Resistor().at((x0 + 4.8, y0 + 3.0)).down().length(3.0).label("6 Ω", loc="bottom")
    d += elm.Line().at((x0 + 4.8, y0)).left().length(4.8)
    d += elm.Dot().at((x0 + 3.0, y0))
    if mode == "before":
        d += elm.Line().at(a).down().length(3.0).color(GREEN)
        T(d, (x0 + 3.85, y0 + 1.9), "L = short", GREEN, 12)
        T(d, (x0 + 3.6, y0 + 1.2), "4 A ↓", RED, 12)
        T(d, (x0 + 2.4, y0 - 0.7), "iL = 12/3 = 4 A (6 Ω is shorted)", GREEN, 12)
        T(d, (x0 + 2.4, y0 + 4.8), "(a) t = 0−: old steady state")
    elif mode == "after":
        d += elm.SourceI().at(a).down().length(3.0).color(BLUE).label("4 A", loc="top", color=BLUE)
        T(d, (x0 + 3.9, y0 + 3.45), "← 4 A", RED, 12)
        T(d, (x0 + 2.4, y0 - 0.7), "L keeps its 4 A: a current source", BLUE, 12)
        T(d, (x0 + 2.4, y0 + 4.8), "(b) t = 0+: just after opening")
    else:
        d += elm.Line().at(a).down().length(3.0).color(GREEN)
        T(d, (x0 + 3.85, y0 + 1.5), "L = short", GREEN, 12)
        T(d, (x0 + 2.4, y0 - 0.7), "no source left: iL = 0", GREEN, 12)
        T(d, (x0 + 2.4, y0 + 4.8), "(c) t = ∞: new steady state")


def fig_steps_l():
    d = D()
    for k, mode in enumerate(["before", "after", "final"]):
        _rl_panel(d, k * 7.6, mode)
    save("ec5-steps-l", d)


# ---------------------------------------------------------------- lesson 2

def fig_first_order_circuits():
    d = D()
    # RC
    d += elm.SourceV().at((0, 0)).up().length(3.0).label("V", loc="bottom")
    open_switch(d, (0, 3.0), 1.2, "S")
    d += elm.Resistor().at((1.2, 3.0)).right().length(2.2).label(("+", "R", "−"), loc="top")
    d += elm.Line().right().length(0.6)
    d += elm.Capacitor().down().length(3.0).label(("+", "vC", "−"), loc="bottom").label("C", loc="top")
    d += elm.Line().left().length(4.0)
    T(d, (2.0, 1.5), "i ↻", RED)
    T(d, (2.0, -0.8), "(a) RC: V = Ri + vC,  i = C dvC/dt")
    # RL
    x0 = 7.8
    d += elm.SourceV().at((x0, 0)).up().length(3.0).label("V", loc="bottom")
    open_switch(d, (x0, 3.0), 1.2, "S")
    d += elm.Resistor().at((x0 + 1.2, 3.0)).right().length(2.2).label(("+", "R", "−"), loc="top")
    d += elm.Line().right().length(0.6)
    d += elm.Inductor2().down().length(3.0).label(("+", "vL", "−"), loc="bottom").label("L", loc="top")
    d += elm.Line().left().length(4.0)
    T(d, (x0 + 2.0, 1.5), "i ↻", RED)
    T(d, (x0 + 2.0, -0.8), "(b) RL: V = Ri + vL,  vL = L di/dt")
    T(d, (5.9, -1.6), "S closes at t = 0. The drop across R is vR = Ri (+ on the side where i enters).", size=12)
    save("ec5-first-order-circuits", d)


def fig_rl_curves():
    o = []
    X, Y, parts = fk.axes(60, 30, 470, 170, 0, 5.2, 0, 1.1, "t", "")
    o += parts
    o.append(fk.poly(fk.curve(lambda t: 1 - math.exp(-t), 0, 5.2, X, Y), BLUE, 2.4))
    o.append(fk.poly(fk.curve(lambda t: math.exp(-t), 0, 5.2, X, Y), RED, 2.4))
    o.append(fk.cline(X(0), Y(1), X(5.2), Y(1), GREEN, 1.2, "5 4"))
    o.append(fk.note(X(0) - 6, Y(1), "V/R", 12, anchor="end", color=GREEN))
    for t, lab in [(1, "τ"), (2, "2τ"), (3, "3τ"), (4, "4τ"), (5, "5τ")]:
        o.append(fk.cline(X(t), Y(0) - 3, X(t), Y(0) + 3, CC, 1.2))
        o.append(fk.note(X(t), Y(0) + 15, lab, 12))
    o.append(fk.cline(X(1), Y(0), X(1), Y(0.632), CC, 1, "4 3"))
    o.append(fk.dot(X(1), Y(0.632), 4, BLUE))
    o.append(fk.dot(X(1), Y(0.368), 4, RED))
    o.append(fk.note(X(1) + 10, Y(0.57), "current at 63.2 % of V/R", 11, anchor="start", color=BLUE))
    o.append(fk.note(X(1) + 10, Y(0.45), "vL down to 36.8 % of V", 11, anchor="start", color=RED))
    o.append(fk.note(X(3.4), Y(1) - 14, "current i = (V/R)(1 − e^(−t/τ))", 12, color=BLUE))
    o.append(fk.note(X(3.8), Y(0.18), "inductor voltage vL = V e^(−t/τ)  (scale: V)", 12, color=RED))
    o.append(fk.note(300, 250, "RL circuit switched onto V: τ = L/R. The current rises; the inductor's voltage falls.", 12))
    write("ec5-rl-curves", fk.svg(600, 265, "\n".join(o)))


def fig_universal():
    """General first-order curve: from x(0+) to x(inf), with the initial-slope line reaching the final value at tau."""
    o = []
    for k, (x0, xinf, title) in enumerate([(0.2, 1.0, "rising: x(0+) below x(∞)"), (1.0, 0.25, "falling: x(0+) above x(∞)")]):
        ox = 60 + k * 320
        X, Y, parts = fk.axes(ox, 40, 230, 160, 0, 4.2, 0, 1.15, "", "x")
        o += parts
        o.append(fk.note(X(4.2) + 18, Y(0), "t", 12, anchor="start"))
        f = lambda t, a=x0, b=xinf: b + (a - b) * math.exp(-t)
        o.append(fk.poly(fk.curve(f, 0, 4.2, X, Y), BLUE, 2.4))
        o.append(fk.cline(X(0), Y(xinf), X(4.2), Y(xinf), GREEN, 1.3, "5 4"))
        o.append(fk.note(X(4.2), Y(xinf) + (12 if xinf > x0 else -12), "x(∞)", 12, anchor="end", color=GREEN))
        o.append(fk.dot(X(0), Y(x0), 4, PURPLE))
        o.append(fk.note(X(0) + 8, Y(x0) + (12 if xinf > x0 else -12), "x(0+)", 12, anchor="start", color=PURPLE))
        # initial slope line reaches x(inf) at t = 1
        o.append(fk.cline(X(0), Y(x0), X(1), Y(xinf), ORANGE, 1.6, "6 3"))
        o.append(fk.cline(X(1), Y(0), X(1), Y(xinf), CC, 1, "3 3"))
        o.append(fk.note(X(1), Y(0) + 15, "τ", 13))
        gap63 = x0 + 0.632 * (xinf - x0)
        o.append(fk.dot(X(1), Y(gap63), 4, BLUE))
        o.append(fk.note(X(1) + 8, Y(gap63) + (14 if xinf > x0 else -14), "63.2 % of the gap covered", 11, anchor="start", color=BLUE))
        o.append(fk.note(ox + 115, 22, title, 12, weight="bold"))
    o.append(fk.note(320, 238, "orange: if x kept its starting speed, it would reach x(∞) in exactly one τ", 12, color=ORANGE))
    o.append(fk.note(320, 256, "x(t) = x(∞) + [x(0+) − x(∞)] e^(−t/τ)", 13, color=BLUE))
    write("ec5-universal", fk.svg(640, 270, "\n".join(o)))


def fig_rth():
    """Finding R_th seen by C: remove C, switch the sources off, look in from C's terminals."""
    d = D()
    # (a) the circuit
    d += elm.SourceV().at((0, 0)).up().length(3.0).label("20 V", loc="bottom")
    d += elm.Resistor().at((0, 3.0)).right().length(3.0).label("10 Ω")
    d += elm.Dot()
    d += elm.Line().right().length(1.8)
    d += elm.Capacitor().down().length(3.0).label("20 µF", loc="bottom")
    d += elm.Line().left().length(4.8)
    d += elm.Resistor().at((3.0, 3.0)).down().length(3.0).label("10 Ω", loc="bottom")
    d += elm.Dot().at((3.0, 0))
    T(d, (2.4, 4.4), "(a) the circuit")
    # (b) C removed, source off
    x0 = 10.0
    d += elm.Line().at((x0, 0)).up().length(3.0).color(BLUE)
    T(d, (x0 - 1.5, 1.5), "source off = wire", BLUE, 12)
    d += elm.Resistor().at((x0, 3.0)).right().length(3.0).label("10 Ω")
    d += elm.Dot()
    d += elm.Line().right().length(1.8)
    d += elm.Dot(open=True)
    d += elm.Line().at((x0 + 3.0, 0)).right().length(1.8)
    d += elm.Dot(open=True)
    d += elm.Line().at((x0, 0)).right().length(3.0)
    d += elm.Resistor().at((x0 + 3.0, 3.0)).down().length(3.0).label("10 Ω", loc="bottom")
    d += elm.Dot().at((x0 + 3.0, 0))
    d += elm.Arrow().at((x0 + 6.0, 1.5)).left().length(1.0).color(ORANGE)
    T(d, (x0 + 7.4, 1.5), "look in here", ORANGE, 12)
    T(d, (x0 + 2.4, 4.4), "(b) C taken out, source switched off")
    T(d, (x0 + 2.4, -0.8), "Rth = 10 Ω parallel 10 Ω = 5 Ω,  τ = Rth C = 100 µs", BLUE, 12)
    save("ec5-rth", d)


# ---------------------------------------------------------------- lesson 3

def fig_rlc_circuits():
    d = D()
    d += elm.SourceV().at((0, 0)).up().length(3.0).label("V", loc="bottom")
    open_switch(d, (0, 3.0), 1.2, "S (t = 0)")
    d += elm.Resistor().at((1.2, 3.0)).right().length(2.0).label("R")
    d += elm.Inductor2().right().length(2.0).label("L")
    d += elm.Capacitor().down().length(3.0).label(("+", "vC", "−"), loc="bottom").label("C", loc="top")
    d += elm.Line().left().length(5.2)
    T(d, (2.6, 1.5), "one current i ↻", RED)
    T(d, (2.6, 4.4), "(a) series RLC: KVL")
    x0 = 8.4
    d += elm.SourceI().at((x0, 0)).up().length(3.0).label("I", loc="bottom")
    d += elm.Line().at((x0, 3.0)).right().length(6.0)
    d += elm.Line().at((x0, 0)).right().length(6.0)
    for k, (cls, lab) in enumerate([(elm.Resistor, "R"), (elm.Inductor2, "L"), (elm.Capacitor, "C")]):
        x = x0 + 2.0 * (k + 1)
        d += elm.Dot().at((x, 3.0))
        d += cls().at((x, 3.0)).down().length(3.0).label(lab, loc="bottom")
        d += elm.Dot().at((x, 0))
    T(d, (x0 + 3.0, 4.4), "(b) parallel RLC: KCL")
    T(d, (x0 + 3.0, -0.8), "one voltage v across all three", RED)
    save("ec5-rlc-circuits", d)


def fig_damping():
    o = []
    X, Y, parts = fk.axes(50, 30, 370, 210, 0, 10, 0, 2.05, "", "vC")
    o.append(fk.note(X(10) + 18, Y(0), "t", 12, anchor="start"))
    o += parts
    wn = 1.0
    def step(z):
        def f(t):
            if z < 1:
                wd = wn * math.sqrt(1 - z * z)
                return 1 - math.exp(-z * wn * t) * (math.cos(wd * t) + z / math.sqrt(1 - z * z) * math.sin(wd * t))
            if z == 1:
                return 1 - (1 + wn * t) * math.exp(-wn * t)
            r = math.sqrt(z * z - 1)
            s1, s2 = -wn * (z - r), -wn * (z + r)
            return 1 + (s2 * math.exp(s1 * t) - s1 * math.exp(s2 * t)) / (s1 - s2)
        return f
    o.append(fk.cline(X(0), Y(1), X(10), Y(1), GREEN, 1.2, "5 4"))
    o.append(fk.note(X(0) - 6, Y(1), "V", 12, anchor="end", color=GREEN))
    o.append(fk.note(X(0) - 6, Y(2), "2V", 12, anchor="end"))
    o.append(fk.poly(fk.curve(step(0.0), 0, 10, X, Y, 300), GRAY, 1.6, "4 3"))
    o.append(fk.poly(fk.curve(step(0.2), 0, 10, X, Y, 300), RED, 2.2))
    o.append(fk.poly(fk.curve(step(1.0), 0, 10, X, Y), GREEN, 2.4))
    o.append(fk.poly(fk.curve(step(2.0), 0, 10, X, Y), BLUE, 2.2))
    legend = [(GRAY, "4 3", "undamped, ζ = 0 (R = 0)", "swings 0 to 2V for ever"),
              (RED, None, "underdamped, ζ = 0.2", "overshoots, then rings"),
              (GREEN, None, "critically damped, ζ = 1", "fastest with no overshoot"),
              (BLUE, None, "overdamped, ζ = 2", "slow, no overshoot")]
    for k, (col, da, l1, l2) in enumerate(legend):
        yy = 50 + k * 48
        o.append(fk.cline(470, yy, 500, yy, col, 2.4, da))
        o.append(fk.note(508, yy - 7, l1, 11, anchor="start", color=col))
        o.append(fk.note(508, yy + 8, l2, 11, anchor="start", color=col))
    o.append(fk.note(330, 272, "Series RLC switched onto V (ωn = 1 rad/s, so t in s): only the damping ζ is changed.", 12))
    write("ec5-damping", fk.svg(680, 285, "\n".join(o)))


def fig_roots():
    """Where the two roots sit for each damping case."""
    o = []
    cx, cy = 330, 150
    o.append(fk.cline(40, cy, 620, cy, CC, 1.2)); o.append(fk.arrow_head(622, cy, "right"))
    o.append(fk.cline(cx, 270, cx, 25, CC, 1.2)); o.append(fk.arrow_head(cx, 23, "up"))
    o.append(fk.note(612, cy + 16, "σ (real)", 12, anchor="end"))
    o.append(fk.note(cx + 8, 30, "jω (imaginary)", 12, anchor="start"))
    sc = 90  # pixels per unit (w0 = 1)
    # circle of radius w0
    o.append(fk.circle(cx, cy, sc, GRAY, None, width=1, dash="4 4"))
    o.append(fk.note(cx + sc * 0.72, cy - sc * 0.72 - 8, "radius ωn", 11, anchor="start", color=GRAY))
    def cross(x, y, col):
        return fk.cline(x - 6, y - 6, x + 6, y + 6, col, 2.4) + fk.cline(x - 6, y + 6, x + 6, y - 6, col, 2.4)
    # undamped
    o.append(cross(cx, cy - sc, GRAY)); o.append(cross(cx, cy + sc, GRAY))
    o.append(fk.note(cx + 12, cy - sc - 14, "ζ = 0: ±jωn", 11, anchor="start", color=GRAY))
    # underdamped z = 0.8
    z = 0.8
    px, py = cx - sc * z, cy - sc * math.sqrt(1 - z * z)
    o.append(cross(px, py, RED)); o.append(cross(px, 2 * cy - py, RED))
    o.append(fk.note(px - 10, py - 12, "0 < ζ < 1: −α ± jωd", 11, anchor="end", color=RED))
    o.append(fk.cline(px, py, px, cy, RED, 1, "3 3"))
    o.append(fk.note(px - 4, (py + cy) / 2, "ωd", 11, anchor="end", color=RED))
    o.append(fk.cline(px, cy + 4, cx, cy + 4, RED, 1, "3 3"))
    o.append(fk.note((px + cx) / 2, cy + 16, "α", 11, color=RED))
    # critical
    o.append(cross(cx - sc, cy, GREEN))
    o.append(fk.note(cx - sc, cy + 34, "ζ = 1: −α twice", 11, color=GREEN))
    # overdamped z = 1.25: roots -0.5 and -2.0
    for r in (0.5, 2.0):
        o.append(cross(cx - sc * r, cy, BLUE))
    o.append(fk.note(cx - sc * 2.0, cy - 24, "ζ > 1: two real roots (both blue)", 11, color=BLUE))
    o.append(fk.note(330, 292, "Left of the jω axis = dies out. Distance from the axis (α) sets how fast; height (ωd) sets the ringing.", 11))
    write("ec5-roots", fk.svg(660, 305, "\n".join(o)))


def fig_envelope():
    o = []
    X, Y, parts = fk.axes(60, 30, 500, 210, 0, 14, -0.05, 2.0, "", "vC")
    o += parts
    o.append(fk.note(X(14) + 18, Y(0), "t", 12, anchor="start"))
    z, wn = 0.15, 1.0
    wd = wn * math.sqrt(1 - z * z)
    a = z * wn
    f = lambda t: 1 - math.exp(-a * t) * (math.cos(wd * t) + z / math.sqrt(1 - z * z) * math.sin(wd * t))
    up = lambda t: 1 + math.exp(-a * t) / math.sqrt(1 - z * z)
    dn = lambda t: 1 - math.exp(-a * t) / math.sqrt(1 - z * z)
    o.append(fk.cline(X(0), Y(1), X(14), Y(1), GREEN, 1.2, "5 4"))
    o.append(fk.note(X(0) - 6, Y(1), "V", 12, anchor="end", color=GREEN))
    o.append(fk.poly(fk.curve(up, 0.5, 14, X, Y), PURPLE, 1.4, "6 4"))
    o.append(fk.poly(fk.curve(dn, 0, 14, X, Y), PURPLE, 1.4, "6 4"))
    o.append(fk.poly(fk.curve(f, 0, 14, X, Y, 300), RED, 2.4))
    tp = math.pi / wd
    o.append(fk.dot(X(tp), Y(f(tp)), 4, ORANGE))
    o.append(fk.note(X(tp) + 4, Y(1.9), "first peak at tp = π/ωd", 11, anchor="start", color=ORANGE))
    o.append(fk.cline(X(tp), Y(f(tp)), X(tp), Y(1), ORANGE, 1.2, "3 3"))
    o.append(fk.note(X(tp) - 6, Y((f(tp) + 1) / 2), "overshoot", 11, anchor="end", color=ORANGE))
    t1, t2 = 2 * tp, 4 * tp
    yy = Y(0.2)
    o.append(fk.vec(X(t1), yy, X(t2), yy, CC, 1.2, head=6)); o.append(fk.vec(X(t2), yy, X(t1), yy, CC, 1.2, head=6))
    o.append(fk.cline(X(t1), Y(f(t1)), X(t1), yy, CC, 1, "2 3")); o.append(fk.cline(X(t2), Y(f(t2)), X(t2), yy, CC, 1, "2 3"))
    o.append(fk.note((X(t1) + X(t2)) / 2, yy + 13, "one full swing takes 2π/ωd", 11))
    o.append(fk.note(X(10.4), Y(1.55), "envelope: decays as e^(−αt)", 11, anchor="start", color=PURPLE))
    o.append(fk.note(310, 272, "Underdamped: an oscillation at ωd inside a shrinking envelope e^(−αt).", 12))
    write("ec5-envelope", fk.svg(620, 285, "\n".join(o)))


# ---------------------------------------------------------------- lesson 4

def fig_ac_rl_circuit():
    d = D()
    d += elm.SourceSin().at((0, 0)).up().length(3.0).label("v", loc="bottom")
    open_switch(d, (0, 3.0), 1.4, "S")
    d += elm.Resistor().at((1.4, 3.0)).right().length(2.6).label("R")
    d += elm.Line().right().length(1.0)
    d += elm.Inductor2().down().length(3.0).label("L", loc="bottom")
    d += elm.Line().left().length(5.0)
    T(d, (2.6, 1.5), "i ↻", RED)
    T(d, (2.5, -0.8), "v = Vm sin(ωt + θ); S closes at t = 0", PURPLE, 12)
    T(d, (2.5, -1.5), "no current before: i(0−) = 0, so i(0+) = 0", RED, 12)
    save("ec5-ac-rl-circuit", d)


def _wave_axes(o, oy, title, tmax=4.2, ymin=-2.1, ymax=2.1, h=170):
    X, Y, parts = fk.axes(60, oy, 520, h, 0, tmax, ymin, ymax, "", "")
    o += parts
    o.append(fk.note(X(tmax) + 18, Y(0), "t", 12, anchor="start"))
    for c in range(1, int(tmax) + 1):
        o.append(fk.cline(X(c), Y(0) - 3, X(c), Y(0) + 3, CC, 1.2))
        o.append(fk.note(X(c), Y(0) + 14, str(c), 11))
    o.append(fk.note(60, oy - 10, title, 12, anchor="start", weight="bold"))
    return X, Y


def fig_no_offset():
    o = []
    phi = math.radians(80)
    X, Y = _wave_axes(o, 40, "switching at θ = φ: the steady current is at zero anyway, so no transient")
    v = lambda c: 1.6 * math.sin(2 * math.pi * c + phi)
    i = lambda c: 1.0 * math.sin(2 * math.pi * c)
    o.append(fk.poly(fk.curve(v, 0, 4.2, X, Y, 400), PURPLE, 1.6, "5 3"))
    o.append(fk.poly(fk.curve(i, 0, 4.2, X, Y, 400), GREEN, 2.4))
    o.append(fk.vec(X(0) + 30, Y(-1.85), X(0) + 3, Y(0) + 4, ORANGE, 1.4, head=7))
    o.append(fk.note(X(0) + 34, Y(-1.85), "switch closes here: v is already at Vm sin φ, i = 0", 11, anchor="start", color=ORANGE))
    o.append(fk.note(X(1.27), Y(1.75), "voltage v", 11, anchor="start", color=PURPLE))
    o.append(fk.note(X(2.27), Y(1.05) - 6, "current i: steady from the first instant", 11, anchor="start", color=GREEN))
    write("ec5-no-offset", fk.svg(640, 250, "\n".join(o)))


def fig_max_offset():
    o = []
    rl = 0.06  # R/(omega L) small: strongly inductive
    k = 2 * math.pi * rl  # decay per cycle in units of omega t cycles
    X, Y = _wave_axes(o, 55, "switching at the worst angle (θ − φ = −90°): the doubling effect", tmax=4.2, ymin=-1.3, ymax=2.1, h=230)
    ss = lambda c: -math.cos(2 * math.pi * c)
    dc = lambda c: math.exp(-k * c)
    tot = lambda c: ss(c) + dc(c)
    o.append(fk.poly(fk.curve(ss, 0, 4.2, X, Y, 400), GREEN, 1.6, "5 3"))
    o.append(fk.poly(fk.curve(dc, 0, 4.2, X, Y, 100), RED, 1.8, "7 4"))
    o.append(fk.poly(fk.curve(tot, 0, 4.2, X, Y, 400), BLUE, 2.6))
    o.append(fk.cline(X(0), Y(2), X(4.2), Y(2), CC, 1, "2 3"))
    o.append(fk.note(X(0) - 6, Y(2), "2Im", 11, anchor="end"))
    o.append(fk.note(X(0) - 6, Y(1), "Im", 11, anchor="end"))
    o.append(fk.note(X(0) - 6, Y(-1), "−Im", 11, anchor="end"))
    pk = tot(0.5)
    o.append(fk.dot(X(0.5), Y(pk), 4, ORANGE))
    o.append(fk.note(X(0.5) + 10, Y(pk) + 4, f"first peak ≈ {pk:.2f} Im, half a cycle after closing", 11, anchor="start", color=ORANGE))
    o.append(fk.note(X(2.7), Y(1.62), "red: DC offset Im e^(−Rt/L)", 11, anchor="start", color=RED))
    o.append(fk.note(X(2.6), Y(-1.2), "steady AC current (green, dashed)", 11, anchor="start", color=GREEN))
    o.append(fk.note(X(0.3), Y(-1.2), "total current (blue) = green + red", 11, anchor="start", color=BLUE))
    o.append(fk.note(320, 322, "Time is marked in cycles of the supply. Im = Vm/Z = peak of the steady current.", 12))
    o.append(fk.note(320, 338, "The offset starts equal to Im and dies away with τ = L/R.", 12))
    write("ec5-max-offset", fk.svg(640, 350, "\n".join(o)))


def fig_switch_angle():
    """Steady current wave and the size of the DC offset against the closing instant."""
    o = []
    phi = math.radians(60)
    X, Y, parts = fk.axes(60, 30, 520, 150, 0, 360, -1.25, 1.25, "", "")
    o += parts
    o.append(fk.note(X(360) + 18, Y(0), "θ", 13, anchor="start"))
    for deg in (90, 180, 270, 360):
        o.append(fk.cline(X(deg), Y(0) - 3, X(deg), Y(0) + 3, CC, 1.2))
        o.append(fk.note(X(deg), Y(0) + 14, f"{deg}°", 11))
    v = lambda d: math.sin(math.radians(d))
    iss = lambda d: math.sin(math.radians(d) - phi)
    off = lambda d: -iss(d)
    o.append(fk.poly(fk.curve(v, 0, 360, X, Y), PURPLE, 1.6, "5 3"))
    o.append(fk.poly(fk.curve(iss, 0, 360, X, Y), GREEN, 2.2))
    o.append(fk.poly(fk.curve(off, 0, 360, X, Y), RED, 2.0, "7 4"))
    o.append(fk.dot(X(60), Y(0), 5, GREEN)); o.append(fk.dot(X(240), Y(0), 5, GREEN))
    o.append(fk.note(X(60) - 2, Y(0) - 14, "A", 12, color=GREEN, weight="bold"))
    o.append(fk.note(X(240) + 12, Y(0) - 14, "B", 12, color=GREEN, weight="bold"))
    o.append(fk.dot(X(330), Y(off(330)), 5, RED)); o.append(fk.dot(X(150), Y(off(150)), 5, RED))
    o.append(fk.note(X(150), Y(off(150)) + 16, "C", 12, color=RED, weight="bold"))
    o.append(fk.note(X(330), Y(off(330)) - 16, "D", 12, color=RED, weight="bold"))
    o.append(fk.note(X(20), Y(1.12), "voltage v at the closing instant", 11, anchor="start", color=PURPLE))
    o.append(fk.note(320, 212, "green: steady current at the closing instant, iss(0) = Im sin(θ − φ);  red: starting DC offset = −iss(0)", 11))
    o.append(fk.note(320, 230, "A (θ = φ) and B (θ = φ + 180°): no offset.   C (θ = φ + 90°) and D (θ = φ − 90°): largest offset.", 11))
    o.append(fk.note(320, 248, "This example: φ = 60°. The x-axis is the closing angle θ on the voltage wave.", 11))
    write("ec5-switch-angle", fk.svg(640, 262, "\n".join(o)))


NEW_FIGS = {
    "ec5-no-jump": fig_no_jump, "ec5-lc": fig_lc, "ec5-steps-c": fig_steps_c, "ec5-steps-l": fig_steps_l,
    "ec5-first-order-circuits": fig_first_order_circuits, "ec5-rl-curves": fig_rl_curves,
    "ec5-universal": fig_universal, "ec5-rth": fig_rth,
    "ec5-rlc-circuits": fig_rlc_circuits, "ec5-damping": fig_damping, "ec5-roots": fig_roots,
    "ec5-envelope": fig_envelope,
    "ec5-ac-rl-circuit": fig_ac_rl_circuit, "ec5-no-offset": fig_no_offset, "ec5-max-offset": fig_max_offset,
    "ec5-switch-angle": fig_switch_angle,
}

if __name__ == "__main__":
    for key in sys.argv[1:] or list(NEW_FIGS):
        NEW_FIGS[key]()
        print("wrote", key)
