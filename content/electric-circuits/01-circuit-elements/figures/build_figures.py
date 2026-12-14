"""Concept figures for Electric Circuits, Chapter 1 (circuit elements and sources), hand-made SVG.
Run: python3 build_figures.py [keys]   (writes only the c1-*.svg concept figures listed here).
The older scripts build_circuits.py and build_graphs.py draw the question figures (q-*.svg) and the
first concept figures (c1-passive-sign, c1-lc-symbols, c1-source-symbols, c1-load-line); this script
does not touch them. Lines and text use currentColor (day and night mode); colours carry meaning.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, arrow_head, axes, cap_h,  # noqa: E402,F401
                    cap_v, circle, cline, coil_h, coil_v, ctext, curve, dot, lines, note, path, poly,
                    polygon, rbox, resistor_h, resistor_v, svg, tbox, vec, writer)

OUT = os.path.dirname(os.path.abspath(__file__))
write = writer(OUT)
FIGS = {}


def reg(key):
    def deco(f):
        FIGS[key] = f
        return f
    return deco


def S(w, h, parts):
    return svg(w, h, "\n".join(p for p in parts if p))


# ---------------- small circuit pieces ----------------

def W(*pts, color=CC, width=1.6):
    """A wire through the given points."""
    return poly(list(pts), color, width)


def vsrc(x, y, r=16, plus="top", color=CC, label=None, lside="left"):
    """Independent voltage source: circle with + and - inside."""
    o = [circle(x, y, r, color)]
    off = r * 0.5
    pos = {"top": ((x, y - off), (x, y + off)), "bottom": ((x, y + off), (x, y - off)),
           "left": ((x - off, y), (x + off, y)), "right": ((x + off, y), (x - off, y))}[plus]
    o.append(ctext(pos[0][0], pos[0][1], "+", color, 14, weight="700"))
    o.append(ctext(pos[1][0], pos[1][1], "−", color, 14, weight="700"))
    if label:
        if lside == "left":
            o.append(ctext(x - r - 6, y, label, color, 13, anchor="end"))
        elif lside == "right":
            o.append(ctext(x + r + 6, y, label, color, 13, anchor="start"))
        elif lside == "top":
            o.append(ctext(x, y - r - 10, label, color, 13))
        else:
            o.append(ctext(x, y + r + 12, label, color, 13))
    return "\n".join(o)


def isrc(x, y, r=16, d="up", color=CC, label=None, lside="left"):
    """Independent current source: circle with an arrow inside."""
    o = [circle(x, y, r, color)]
    k = r * 0.6
    a, b = {"up": ((x, y + k), (x, y - k)), "down": ((x, y - k), (x, y + k)),
            "right": ((x - k, y), (x + k, y)), "left": ((x + k, y), (x - k, y))}[d]
    o.append(vec(a[0], a[1], b[0], b[1], color, 1.8, head=7))
    if label:
        if lside == "left":
            o.append(ctext(x - r - 6, y, label, color, 13, anchor="end"))
        elif lside == "right":
            o.append(ctext(x + r + 6, y, label, color, 13, anchor="start"))
        else:
            o.append(ctext(x, y + r + 12, label, color, 13))
    return "\n".join(o)


def diamond(x, y, s=18, color=CC):
    return polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], color, None, width=1.6)


def dep_v(x, y, s=18, plus="top", color=CC):
    o = [diamond(x, y, s, color)]
    off = s * 0.48
    if plus == "top":
        o += [ctext(x, y - off, "+", color, 13, weight="700"), ctext(x, y + off, "−", color, 13, weight="700")]
    else:
        o += [ctext(x, y + off, "+", color, 13, weight="700"), ctext(x, y - off, "−", color, 13, weight="700")]
    return "\n".join(o)


def dep_i(x, y, s=18, d="up", color=CC):
    k = s * 0.6
    a, b = ((x, y + k), (x, y - k)) if d == "up" else ((x, y - k), (x, y + k))
    return diamond(x, y, s, color) + vec(a[0], a[1], b[0], b[1], color, 1.8, head=7)


def lamp(x, y, r=13, color=CC):
    k = r * 0.7
    return circle(x, y, r, color) + cline(x - k, y - k, x + k, y + k, color) + cline(x - k, y + k, x + k, y - k, color)


def iarrow(x, y, d, color=RED, label=None, lx=0, ly=0, size=11, anchor="middle"):
    """A current arrow head drawn on a wire, with an optional label offset by (lx, ly)."""
    h = size
    if d == "right":
        pts = [(x + h / 2, y), (x - h / 2, y - h / 2.2), (x - h / 2, y + h / 2.2)]
    elif d == "left":
        pts = [(x - h / 2, y), (x + h / 2, y - h / 2.2), (x + h / 2, y + h / 2.2)]
    elif d == "up":
        pts = [(x, y - h / 2), (x - h / 2.2, y + h / 2), (x + h / 2.2, y + h / 2)]
    else:
        pts = [(x, y + h / 2), (x - h / 2.2, y - h / 2), (x + h / 2.2, y - h / 2)]
    o = ['<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{color}"/>']
    if label:
        o.append(ctext(x + lx, y + ly, label, color, 13, anchor=anchor))
    return "\n".join(o)


def pm(x, y, s, color=CC, size=15):
    return ctext(x, y, s, color, size, weight="700")


def xtick(X, Y, x, lab, y0=0, color=CC):
    return cline(X(x), Y(y0) - 3, X(x), Y(y0) + 3, color, 1.2) + note(X(x), Y(y0) + 14, lab, 11, color=color)


def ytick(X, Y, y, lab, x0=0, color=CC):
    return cline(X(x0) - 3, Y(y), X(x0) + 3, Y(y), color, 1.2) + note(X(x0) - 6, Y(y), lab, 11, anchor="end", color=color)


def guide(x1, y1, x2, y2):
    return cline(x1, y1, x2, y2, GRAY, 1, "4 3")


def shade(pts, color, op=0.22):
    return polygon(pts, color, color, op=op, width=0)


def title(x, y, s, size=13):
    return ctext(x, y, s, CC, size, weight="600")


# =====================================================================
# Lesson 01: charge, current, voltage
# =====================================================================

@reg("c1-water-circuit")
def f_water_circuit():
    o = []
    # water circuit (left)
    o.append(title(180, 22, "A water circuit"))
    x1, x2, y1, y2 = 70, 290, 60, 190
    pipe = f'stroke="{BLUE}" stroke-width="9" stroke-opacity="0.30" fill="none"'
    o.append(f'<path d="M {x1} {y1 + 42} V {y1} H {x2} V {y1 + 42}" {pipe}/>')
    o.append(f'<path d="M {x2} {y2 - 42} V {y2} H {x1} V {y2 - 42}" {pipe}/>')
    o.append(circle(x1, 125, 22, BLUE, BLUE, op=0.15))
    o.append(path(f"M {x1 - 10} 134 A 13 13 0 1 1 {x1 + 10} 134", BLUE, 2))
    o.append(arrow_head(x1 + 11, 135, "down", 7).replace("currentColor", BLUE))
    o.append(note(x1 + 30, 125, "pump", 12, anchor="start"))
    o.append(circle(x2, 125, 22, TEAL))
    for a in range(0, 180, 45):
        r = math.radians(a)
        o.append(cline(x2 - 22 * math.cos(r), 125 - 22 * math.sin(r), x2 + 22 * math.cos(r), 125 + 22 * math.sin(r), TEAL, 1.4))
    o.append(note(x2 - 30, 118, "water", 12, anchor="end"))
    o.append(note(x2 - 30, 133, "wheel", 12, anchor="end"))
    o.append(vec(140, y1 - 14, 220, y1 - 14, BLUE, 2))
    o.append(vec(220, y2 + 14, 140, y2 + 14, BLUE, 2))
    o.append(note(180, y1 + 22, "pipe carries the water", 12))
    o.append(note(180, y2 + 32, "flow = litres per second", 12, color=BLUE))
    # electric circuit (right)
    dx = 370
    o.append(title(dx + 145, 22, "An electric circuit"))
    a1, a2 = dx + 35, dx + 255
    o.append(W((a1, 107), (a1, y1), (a2, y1), (a2, 112)))
    o.append(W((a2, 138), (a2, y2), (a1, y2), (a1, 143)))
    o.append(vsrc(a1, 125, 18, "top"))
    o.append(note(a1 + 26, 125, "source", 12, anchor="start"))
    o.append(lamp(a2, 125, 13))
    o.append(note(a2 - 22, 118, "lamp", 12, anchor="end"))
    o.append(note(a2 - 22, 133, "(element)", 12, anchor="end"))
    o.append(iarrow(dx + 145, y1, "right", RED, "i", 0, -14))
    o.append(iarrow(dx + 145, y2, "left", RED))
    o.append(note(dx + 145, y1 + 22, "wire carries the charge", 12))
    o.append(note(dx + 145, y2 + 32, "current i = coulombs per second", 12, color=RED))
    o.append(cline(345, 40, 345, 230, GRAY, 1, "4 4"))
    o.append(note(345, 250, "pump's push (pressure)  is like  voltage v      ·      water flow  is like  current i", 12, color=PURPLE))
    return S(690, 265, o)


@reg("c1-lumped")
def f_lumped():
    o = []
    ox, w = 40, 600
    yb = 70
    o.append(title(340, 18, "At 50 Hz one wavelength is 6000 km"))
    pts = [(ox + w * k / 300, yb - 32 * math.sin(2 * math.pi * k / 300)) for k in range(301)]
    o.append(poly(pts, BLUE, 2))
    o.append(cline(ox, yb, ox + w, yb, GRAY, 1))
    o.append(vec(ox + 300, yb + 50, ox + w, yb + 50, CC, 1.2, head=7) + vec(ox + 300, yb + 50, ox, yb + 50, CC, 1.2, head=7))
    o.append(note(ox + 450, yb + 40, "6000 km", 12))
    o.append(rbox(ox - 2, yb - 6, ox + 3, yb + 6, GREEN, GREEN, op=0.5, width=1))
    o.append(vec(ox + 4, 150, ox + 1, yb + 8, GREEN, 1.4, head=7))
    o.append(lines(ox, 165, ["a whole substation (under 1 km) is a dot on this scale:",
                             "the wave is the same all over it -> LUMPED"], 12, anchor="start", color=GREEN))
    s0, s1 = ox + w * 0.40, ox + w * (0.40 + 400 / 6000)
    o.append(rbox(s0, yb - 40, s1, yb + 40, ORANGE, ORANGE, op=0.18, width=1.2))
    o.append(vec(s1 + 60, 200, s1 + 2, yb + 30, ORANGE, 1.4, head=7))
    o.append(lines(s1 + 64, 205, ["a 400 km line covers a real part of the wave:",
                                  "the voltage differs along it -> DISTRIBUTED"], 12, anchor="start", color=ORANGE))
    return S(690, 235, o)


@reg("c1-current-count")
def f_current_count():
    o = []
    o.append(title(330, 18, "Current = charge crossing a cross-section, per second"))
    y1, y2 = 60, 150
    o.append(cline(40, y1, 620, y1) + cline(40, y2, 620, y2))
    o.append(f'<ellipse cx="330" cy="{(y1 + y2) / 2}" rx="16" ry="{(y2 - y1) / 2}" stroke="{PURPLE}" stroke-width="2" fill="{PURPLE}" fill-opacity="0.12"/>')
    for k, (x, y) in enumerate([(90, 82), (160, 120), (230, 92), (290, 130), (380, 80), (450, 118), (520, 95), (580, 130)]):
        o.append(circle(x, y, 9, RED, RED, op=0.15))
        o.append(ctext(x, y, "+", RED, 13, weight="700"))
        o.append(vec(x + 11, y, x + 34, y, RED, 1.4, head=6))
    o.append(note(330, y2 + 18, "cross-section", 12, color=PURPLE))
    o.append(vec(250, 185, 410, 185, RED, 2.4))
    o.append(note(330, 205, "i = Δq / Δt   (charge Δq passes in time Δt)", 13, color=RED))
    o.append(note(330, 228, "Electrons really drift the other way; that changes nothing in circuit work.", 12, color=GRAY))
    return S(660, 242, o)


@reg("c1-charge-area")
def f_charge_area():
    o = []
    X, Y, p = axes(50, 50, 230, 125, 0, 40, 0, 3, "t (s)", "i (mA)")
    o += p
    o.append(shade([(X(0), Y(0)), (X(0), Y(2)), (X(30), Y(2)), (X(30), Y(0))], BLUE))
    o.append(poly([(X(0), Y(2)), (X(30), Y(2)), (X(30), Y(0)), (X(38), Y(0))], BLUE, 2.4))
    o.append(xtick(X, Y, 30, "30") + ytick(X, Y, 2, "2"))
    o.append(lines(X(15), Y(1.0), ["area = 2 mA × 30 s", "= 60 mC"], 12, color=BLUE))
    o.append(title(165, 16, "(a) constant current"))
    X, Y, p = axes(380, 50, 230, 125, 0, 4, 0, 7, "t (s)", "i (A)")
    o += p
    o.append(shade([(X(0), Y(0)), (X(3), Y(6)), (X(3), Y(0))], GREEN))
    o.append(poly([(X(0), Y(0)), (X(3.7), Y(7.4))], GREEN, 2.4))
    o.append(guide(X(3), Y(0), X(3), Y(6)))
    o.append(xtick(X, Y, 3, "3") + ytick(X, Y, 6, "6"))
    o.append(note(X(3.55), Y(5.2), "i = 2t", 12, color=GREEN, anchor="start"))
    o.append(lines(X(2.05), Y(1.6), ["½ × 3 × 6", "= 9 C"], 12, color=GREEN))
    o.append(title(495, 16, "(b) current rising as a ramp"))
    o.append(note(340, 222, "Charge that has passed = area under the current-time graph", 13, color=PURPLE))
    return S(680, 235, o)


@reg("c1-voltage-height")
def f_voltage_height():
    o = []
    o.append(title(340, 18, "Voltage is a difference in 'height' (potential) between two points"))

    def panel(ox, ground, hd):
        X0 = ox + 60
        lv = {"a": 5, "c": 3, "b": 0}
        g = lv[ground]
        Yp = lambda v: 228 - (v - g + 3) * 22  # noqa: E731
        q = [cline(X0, Yp(g - 3), X0, Yp(g + 5.4), GRAY, 1.2)]
        for v in range(g - 3, g + 6):
            q.append(cline(X0 - 3, Yp(v), X0 + 3, Yp(v), GRAY, 1))
            q.append(note(X0 - 8, Yp(v), f"{v - g:+d} V" if v != g else "0 V", 10, anchor="end", color=GRAY))
        cols = {"a": RED, "c": ORANGE, "b": BLUE}
        xs = {"a": X0 + 60, "c": X0 + 130, "b": X0 + 200}
        for k in "acb":
            q.append(cline(xs[k] - 22, Yp(lv[k]), xs[k] + 22, Yp(lv[k]), cols[k], 3))
            q.append(note(xs[k], Yp(lv[k]) - 12, f"{k}: {lv[k] - g:+d} V" if lv[k] != g else f"{k}: 0 V (ground)", 12, color=cols[k]))
        q.append(cline(X0, Yp(g), X0 + 240, Yp(g), GREEN, 1.2, "5 4"))
        q.append(note(ox + 160, 254, hd, 12, weight="600"))
        return q
    o += panel(10, "b", "ground at b")
    o += panel(350, "c", "ground at c")
    o.append(note(340, 276, "Moving the ground moves every number, but a - b is 5 V and a - c is 2 V in both pictures.", 12, color=PURPLE))
    return S(690, 288, o)


# =====================================================================
# Lesson 02: power and energy
# =====================================================================

def element_box(x, y, h=70, w=34, color=CC):
    return rbox(x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, color, op=0.08, r=4)


@reg("c1-psc-cases")
def f_psc_cases():
    o = []
    for ox, into, col, hd, rows in [
        (150, True, GREEN, "Current enters the + end",
         ["absorbed power = + v i", "(a resistor; a battery", "being charged)"]),
        (490, False, ORANGE, "Current leaves the + end",
         ["absorbed power = − v i", "= it DELIVERS v i", "(a battery driving a lamp)"])]:
        o.append(title(ox, 22, hd))
        yc = 115
        o.append(W((ox, 45), (ox, yc - 35)) + W((ox, yc + 35), (ox, 185)))
        o.append(element_box(ox, yc))
        o.append(pm(ox - 32, yc - 25, "+", BLUE) + pm(ox - 32, yc + 25, "−", BLUE))
        o.append(note(ox - 50, yc, "v", 14, anchor="end", color=BLUE))
        if into:
            o.append(iarrow(ox, 62, "down", RED, "i", 14, 0, anchor="start"))
        else:
            o.append(iarrow(ox, 62, "up", RED, "i", 14, 0, anchor="start"))
        o.append(lines(ox + 100, yc - 15, rows, 12, color=col))
    o.append(cline(330, 40, 330, 190, GRAY, 1, "4 4"))
    o.append(note(345, 210, "Same element, same v and i: only where the arrow sits decides the sign.", 12, color=PURPLE))
    return S(700, 222, o)


@reg("c1-why-vi")
def f_why_vi():
    o = []
    o.append(title(330, 18, "Why power = v × i"))
    hx, lx, ht, lt = 100, 470, 50, 170
    o.append(poly([(60, ht), (hx, ht), (lx, lt), (600, lt)], CC, 2))
    o.append(note(80, ht - 14, "+ end (high)", 12, color=BLUE))
    o.append(note(560, lt + 18, "− end (low)", 12, color=BLUE))
    for k in range(5):
        t = (k + 0.5) / 5
        x = hx + (lx - hx) * t
        y = ht + (lt - ht) * t - 11
        o.append(circle(x, y, 9, RED, RED, op=0.18))
        o.append(note(x, y, "1C", 9, color=RED))
    o.append(vec(610, ht, 610, lt, BLUE, 1.6) + vec(610, lt, 610, ht, BLUE, 1.6))
    o.append(note(618, (ht + lt) / 2, "v volts", 12, anchor="start", color=BLUE))
    o.append(lines(330, 218, ["each coulomb that goes down the 'hill' gives up v joules (that is what 1 V means: 1 J per C)",
                              "i coulombs go down every second",
                              "so the energy given up per second = v × i joules per second = v × i watts"], 12, color=CC, gap=17))
    return S(690, 270, o)


@reg("c1-power-balance")
def f_power_balance():
    o = []
    x1, x2, y1, y2 = 120, 330, 50, 170
    o.append(W((x1, 92), (x1, y1), (x2, y1), (x2, 80)))
    o.append(W((x2, 140), (x2, y2), (x1, y2), (x1, 128)))
    o.append(vsrc(x1, 110, 18, "top", label="10 V", lside="left"))
    o.append(resistor_v(x2, 80, 140))
    o.append(note(x2 + 14, 110, "5 Ω", 13, anchor="start"))
    o.append(pm(x2 - 16, 82, "+", BLUE) + pm(x2 - 16, 138, "−", BLUE))
    o.append(iarrow(225, y1, "right", RED, "i = 2 A", 0, -14))
    o.append(iarrow(225, y2, "left", RED))
    o.append(note(x1, 196, "i LEAVES its + end", 12, color=ORANGE))
    o.append(note(x1, 212, "absorbs −20 W (gives 20 W)", 12, color=ORANGE))
    o.append(note(x2, 196, "i ENTERS its + end", 12, color=GREEN))
    o.append(note(x2, 212, "absorbs +20 W", 12, color=GREEN))
    o.append(vec(420, 110, 560, 110, PURPLE, 6, head=16))
    o.append(note(490, 90, "20 W flows", 12, color=PURPLE))
    o.append(note(490, 135, "source -> resistor", 12, color=PURPLE))
    o.append(note(490, 170, "sum of absorbed powers", 12))
    o.append(note(490, 186, "−20 + 20 = 0", 13, weight="600"))
    return S(640, 228, o)


@reg("c1-energy-area")
def f_energy_area():
    o = []
    X, Y, p = axes(60, 40, 440, 140, 0, 34, 0, 80, "t (s)", "p (W)")
    o += p
    o.append(shade([(X(0), Y(0)), (X(10), Y(60)), (X(10), Y(0))], ORANGE))
    o.append(shade([(X(10), Y(0)), (X(10), Y(60)), (X(30), Y(60)), (X(30), Y(0))], BLUE))
    o.append(poly([(X(0), Y(0)), (X(10), Y(60)), (X(30), Y(60)), (X(30), Y(0)), (X(33), Y(0))], CC, 2.4))
    o.append(xtick(X, Y, 10, "10") + xtick(X, Y, 30, "30") + ytick(X, Y, 60, "60"))
    o.append(lines(X(6.8), Y(14), ["½×10×60", "= 300 J"], 11, color=ORANGE))
    o.append(lines(X(20), Y(30), ["60 × 20", "= 1200 J"], 12, color=BLUE))
    o.append(note(560, 80, "energy =", 13, anchor="middle"))
    o.append(note(560, 98, "area under", 13))
    o.append(note(560, 116, "the p-t graph", 13))
    o.append(note(560, 146, "= 1500 J", 13, weight="600", color=PURPLE))
    return S(650, 220, o)


# =====================================================================
# Lesson 03: kinds of elements
# =====================================================================

@reg("c1-vi-plane")
def f_vi_plane():
    o = []
    X, Y, p = axes(70, 30, 340, 220, -4, 4, -4, 4, "i", "v")
    o += p
    o.append(poly([(X(-4), Y(-2.8)), (X(4), Y(2.8))], BLUE, 2.4))
    o.append(note(X(4.1), Y(2.8), "resistor: v = R i", 12, color=BLUE, anchor="start"))
    o.append(cline(X(-4), Y(0), X(4), Y(0), GREEN, 3.5))
    o.append(note(X(-2), Y(0) + 14, "short circuit: v = 0", 12, color=GREEN))
    o.append(cline(X(0), Y(-4), X(0), Y(4), PURPLE, 3.5))
    o.append(note(X(0.15), Y(-2.6), "open circuit: i = 0", 12, color=PURPLE, anchor="start"))
    o.append(cline(X(-4), Y(3.4), X(4), Y(3.4), RED, 2.2, "7 4"))
    o.append(note(X(-3.95), Y(3.4) - 11, "ideal voltage source: v = Vs", 12, color=RED, anchor="start"))
    o.append(cline(X(3.0), Y(-4), X(3.0), Y(4), ORANGE, 2.2, "7 4"))
    o.append(note(X(3.1), Y(-3.2), "ideal current", 12, color=ORANGE, anchor="start"))
    o.append(note(X(3.1), Y(-3.2) + 14, "source: i = Is", 12, color=ORANGE, anchor="start"))
    o.append(lines(605, 90, ["Each element is ONE rule", "between v and i.", "On a v-i graph each rule",
                             "is a line or a curve.", "", "The circuit's job is to find",
                             "the one point (v, i) that", "obeys every rule at once."], 12, anchor="middle"))
    return S(710, 280, o)


@reg("c1-linear-test")
def f_linear_test():
    o = []
    specs = [
        (20, "v = 5i", BLUE, lambda i: 5 * i, "LINEAR", GREEN,
         ["i = 1 -> v = 5", "i = 2 -> v = 10  (double)"]),
        (245, "v = 5i + 2", ORANGE, lambda i: 5 * i + 2, "NOT linear", RED,
         ["i = 1 -> v = 7", "i = 2 -> v = 12, not 14"]),
        (470, "v = i²", PURPLE, lambda i: i * i * 2.5, "NOT linear", RED,
         ["curve: doubling i", "makes v four times"]),
    ]
    for ox, lab, col, f, verdict, vcol, rows in specs:
        X, Y, p = axes(ox + 30, 40, 160, 130, 0, 2.4, 0, 14, "i", "v")
        o += p
        o.append(poly(curve(f, 0, 2.3 if lab != "v = i²" else 2.35, X, Y), col, 2.4))
        o.append(note(ox + 110, 22, lab, 13, color=col, weight="600"))
        o.append(note(ox + 110, 200, verdict, 13, color=vcol, weight="700"))
        o.append(lines(ox + 110, 220, rows, 11, color=CC, gap=14))
        if lab == "v = 5i + 2":
            o.append(dot(X(0), Y(2), 4, RED))
            o.append(note(X(0) + 8, Y(2) + 8, "misses the origin", 11, anchor="start", color=RED))
    return S(690, 255, o)


@reg("c1-bilateral")
def f_bilateral():
    o = []
    X, Y, p = axes(50, 40, 240, 160, -2, 2, -8, 8, "i", "v")
    o += p
    o.append(poly(curve(lambda i: i ** 3, -2, 2, X, Y), BLUE, 2.4))
    o.append(note(170, 22, "v = i³ : non-linear but BILATERAL", 13, color=BLUE, weight="600"))
    o.append(dot(X(1.6), Y(1.6 ** 3), 4, BLUE) + dot(X(-1.6), Y(-1.6 ** 3), 4, BLUE))
    o.append(lines(X(0.6), Y(-5), ["same shape both ways:", "reverse i -> v just reverses"], 11, anchor="start", color=BLUE))
    X, Y, p = axes(400, 40, 240, 160, -2, 2, -1, 8, "v", "i")
    o += p
    o.append(poly([(X(-2), Y(0)), (X(0.5), Y(0))] + curve(lambda v: 0.5 * (math.exp(5 * (v - 0.5)) - 1), 0.5, 1.06, X, Y)[1:], RED, 2.4))
    o.append(note(520, 22, "diode: UNILATERAL", 13, color=RED, weight="600"))
    o.append(lines(X(-0.1), Y(6.5), ["conducts one way only:", "reverse v gives", "almost no i"], 11, color=RED, anchor="end"))
    o.append(note(345, 235, "Linear and bilateral are two separate questions: a curve can still be bilateral.", 12, color=PURPLE))
    return S(690, 248, o)


@reg("c1-energy-ways")
def f_energy_ways():
    o = []
    cols = [(110, "Resistor", ORANGE, ["takes energy", "turns it into heat", "never gives it back"], "one way"),
            (340, "Capacitor", BLUE, ["stores it in the", "electric field", "can give it all back"], "both ways"),
            (570, "Inductor", GREEN, ["stores it in the", "magnetic field", "can give it all back"], "both ways")]
    for x, name, col, rows, how in cols:
        o.append(tbox(x - 95, 40, x + 95, 150, [name] + rows, col, col, 12, weight="700"))
        o.append(vec(x - 30, 175, x - 30, 152, RED, 2.2))
        o.append(note(x - 36, 188, "in", 12, color=RED, anchor="end"))
        if how == "both ways":
            o.append(vec(x + 30, 152, x + 30, 175, GREEN, 2.2))
            o.append(note(x + 36, 188, "out", 12, color=GREEN, anchor="start"))
        else:
            o.append(path(f"M {x + 25} 152 q 8 10 0 18 q -8 8 0 18", GRAY, 1.6))
            o.append(note(x + 36, 188, "heat", 12, color=GRAY, anchor="start"))
    o.append(note(340, 22, "All three are PASSIVE: none can give out more than it took in", 13, weight="600"))
    o.append(note(340, 212, "An ideal L or C never dissipates: over a full AC cycle it gives back all it took.", 12, color=PURPLE))
    return S(690, 225, o)


@reg("c1-store-cycle")
def f_store_cycle():
    o = []
    X, Y, p = axes(50, 40, 260, 130, 0, 2 * math.pi, -1.2, 1.2, "ωt", "p")
    o += p
    pts = curve(lambda t: math.sin(2 * t), 0, 2 * math.pi, X, Y)
    for k in range(4):
        a, b = k * math.pi / 2, (k + 1) * math.pi / 2
        seg = curve(lambda t: math.sin(2 * t), a, b, X, Y, 40)
        o.append(shade([(X(a), Y(0))] + seg + [(X(b), Y(0))], GREEN if k % 2 == 0 else RED))
    o.append(poly(pts, BLUE, 2.2))
    o.append(note(180, 22, "Capacitor or inductor on AC", 13, weight="600", color=BLUE))
    o.append(note(X(0.785), Y(0.35), "stores", 11, color=GREEN))
    o.append(note(X(2.356), Y(-0.38), "returns", 11, color=RED))
    o.append(note(180, 200, "p goes + and − equally: net energy per cycle = 0", 12, color=BLUE))
    X, Y, p = axes(400, 40, 260, 130, 0, 2 * math.pi, -1.2, 1.2, "ωt", "p")
    o += p
    seg = curve(lambda t: 1.0 * math.sin(t) ** 2, 0, 2 * math.pi, X, Y)
    o.append(shade([(X(0), Y(0))] + seg + [(X(2 * math.pi), Y(0))], ORANGE))
    o.append(poly(seg, ORANGE, 2.2))
    o.append(note(530, 22, "Resistor on AC", 13, weight="600", color=ORANGE))
    o.append(note(530, 200, "p = i²R is never negative: it only takes", 12, color=ORANGE))
    return S(700, 215, o)


# =====================================================================
# Lesson 04: the resistor
# =====================================================================

def bar(x1, x2, y, h, color, label=None):
    o = [rbox(x1, y - h / 2, x2, y + h / 2, color, color, op=0.18, r=3)]
    if label:
        o.append(note((x1 + x2) / 2, y, label, 12, color=CC))
    return "\n".join(o)


@reg("c1-wire-rl")
def f_wire_rl():
    o = []
    o.append(title(345, 18, "Why R = ρ l / A: build a long or a thick wire from equal pieces"))
    # (a) one piece
    o.append(bar(40, 160, 90, 26, BLUE, "R"))
    o.append(note(100, 60, "length l, area A", 12))
    o.append(note(100, 125, "one piece: R", 12, weight="600"))
    # (b) two in a row
    o.append(bar(240, 360, 90, 26, BLUE, "R") + bar(360, 480, 90, 26, BLUE, "R"))
    o.append(note(360, 60, "length 2l: the current goes through both", 12))
    o.append(note(360, 125, "series: R + R = 2R", 12, weight="600", color=ORANGE))
    o.append(vec(220, 90, 238, 90, RED, 1.8, head=7))
    # (c) two side by side
    o.append(bar(535, 655, 78, 22, BLUE, "R") + bar(535, 655, 102, 22, BLUE, "R"))
    o.append(note(595, 52, "area 2A: side by side", 12))
    o.append(note(595, 135, "parallel: R/2", 12, weight="600", color=GREEN))
    o.append(vec(513, 90, 533, 90, RED, 1.8, head=7))
    o.append(note(345, 175, "Double the length: double R.     Double the area: half R.     So R grows as l and falls as A:", 12))
    o.append(note(345, 197, "R = ρ l / A,  where ρ (resistivity, Ω·m) depends only on the material", 13, color=PURPLE, weight="600"))
    return S(690, 212, o)


@reg("c1-cable-insulation")
def f_cable():
    o = []
    o.append(title(345, 18, "A cable has two different resistances"))
    # along view
    y0 = 105
    o.append(rbox(40, y0 - 40, 430, y0 + 40, GRAY, GRAY, op=0.12, r=4))
    o.append(rbox(40, y0 - 13, 430, y0 + 13, ORANGE, ORANGE, op=0.35, r=2))
    o.append(note(235, y0, "copper core", 11))
    o.append(note(240, y0 - 28, "insulation", 10, color=GRAY))
    o.append(cline(40, y0 - 44, 430, y0 - 44, CC, 2.4) + cline(40, y0 + 44, 430, y0 + 44, CC, 2.4))
    o.append(note(450, y0 - 44, "sheath", 11, anchor="start"))
    o.append(vec(60, y0 + 62, 410, y0 + 62, RED, 2))
    o.append(lines(235, y0 + 80, ["conductor resistance: current ALONG the core,", "slices in SERIES, so it grows with length"], 12, color=RED))
    for x in range(65, 420, 50):
        o.append(vec(x, y0 - 13, x, y0 - 42, BLUE, 1.4, head=6))
        o.append(vec(x, y0 + 13, x, y0 + 42, BLUE, 1.4, head=6))
    o.append(lines(235, y0 + 120, ["insulation resistance: leakage ACROSS the insulation from every slice,",
                                   "slices in PARALLEL, so a longer cable has LESS of it"], 12, color=BLUE))
    # end view
    cx, cy = 580, 100
    o.append(circle(cx, cy, 44, CC, width=2.4) + circle(cx, cy, 40, GRAY, GRAY, op=0.12) + circle(cx, cy, 14, ORANGE, ORANGE, op=0.35))
    for a in range(0, 360, 45):
        r = math.radians(a)
        o.append(vec(cx + 15 * math.cos(r), cy + 15 * math.sin(r), cx + 39 * math.cos(r), cy + 39 * math.sin(r), BLUE, 1.3, head=5))
    o.append(note(cx, cy + 62, "end view: leakage", 11))
    o.append(note(cx, cy + 76, "goes out radially", 11))
    return S(690, 260, o)


@reg("c1-rt-line")
def f_rt_line():
    o = []
    X, Y, p = axes(70, 30, 480, 190, -250, 90, 0, 13.5, "T (°C)", "R (Ω)")
    o += p
    o.append(poly([(X(-230), Y(0)), (X(20), Y(10))], GRAY, 1.6, "6 4"))
    o.append(poly([(X(20), Y(10)), (X(85), Y(12.6))], BLUE, 2.6))
    for t, r in [(20, 10), (30, 10.4), (40, 10.8), (70, 12)]:
        o.append(dot(X(t), Y(r), 4, BLUE))
    o.append(xtick(X, Y, 20, "20") + xtick(X, Y, 70, "70") + xtick(X, Y, -230, "−230"))
    o.append(dot(X(-230), Y(0), 5, RED))
    o.append(lines(X(-230) - 8, Y(0) + 32, ["the line extended hits R = 0 at −230 °C"], 11, anchor="start", color=RED))
    o.append(guide(X(20), Y(10), X(70), Y(10)) + guide(X(70), Y(10), X(70), Y(12)))
    o.append(note(X(45), Y(10) + 12, "50 °C", 11))
    o.append(note(X(70) + 6, Y(11), "+2 Ω", 11, anchor="start"))
    o.append(note(X(20) - 4, Y(10) + 30, "10 Ω at 20 °C", 11, anchor="start", color=BLUE))
    o.append(note(X(70) - 8, Y(12) - 12, "12 Ω at 70 °C", 11, anchor="end", color=BLUE))
    o.append(lines(600, 70, ["same slope:", "0.04 Ω per °C", "", "α20 = 0.04 / 10", "= 0.004 /°C", "",
                             "α70 = 0.04 / 12", "= 0.0033 /°C"], 12, color=PURPLE))
    o.append(note(340, 278, "Metals: a straight line over the working range. 1/α at any reference = distance (°C) from −230 °C.", 12))
    return S(690, 292, o)


@reg("c1-field-density")
def f_field_density():
    o = []
    o.append(title(345, 18, "Inside a conductor: field E, current density J, conductivity σ"))
    x1, x2, y1, y2 = 120, 470, 60, 150
    o.append(rbox(x1, y1, x2, y2, BLUE, BLUE, op=0.10))
    o.append(f'<ellipse cx="{x1}" cy="{(y1 + y2) / 2}" rx="14" ry="{(y2 - y1) / 2}" stroke="{PURPLE}" stroke-width="2" fill="{PURPLE}" fill-opacity="0.15"/>')
    o.append(note(x1 - 22, (y1 + y2) / 2, "area A", 12, anchor="end", color=PURPLE))
    for y in (72, 116, 138):
        o.append(vec(170, y, 420, y, RED, 1.6, head=8))
    o.append(note(295, 94, "J (A/m²): current through each m²", 11, color=RED))
    o.append(vec(x1, y2 + 22, x2, y2 + 22, CC, 1.2, head=7) + vec(x2, y2 + 22, x1, y2 + 22, CC, 1.2, head=7))
    o.append(note((x1 + x2) / 2, y2 + 36, "length l", 12))
    o.append(pm(x1 + 10, y1 - 14, "+", BLUE) + pm(x2 - 10, y1 - 14, "−", BLUE))
    o.append(note((x1 + x2) / 2, y1 - 14, "V across the whole length", 12, color=BLUE))
    o.append(lines(590, 70, ["E = V / l  (V/m)", "J = I / A  (A/m²)", "J = σ E", "(Ohm's law at a point)",
                             "", "R = V / I = El / JA", "= l / (σA) = ρ l / A"], 12, color=CC, gap=17))
    return S(700, 215, o)


@reg("c1-lamps-series")
def f_lamps_series():
    o = []
    # series
    o.append(title(170, 18, "In series (same current)"))
    y1, y2 = 60, 170
    o.append(W((70, 98), (70, y1), (115, y1)) + W((145, y1), (215, y1)) + W((245, y1), (300, y1), (300, y2), (70, y2), (70, 124)))
    o.append(vsrc(70, 111, 14, "top"))
    o.append(note(52, 111, "230 V", 11, anchor="end"))
    o.append(lamp(130, y1, 14) + lamp(230, y1, 14))
    o.append(note(130, y1 - 24, "25 W lamp", 11) + note(230, y1 - 24, "100 W lamp", 11))
    o.append(note(130, y1 + 28, "2116 Ω", 11, color=BLUE) + note(230, y1 + 28, "529 Ω", 11, color=BLUE))
    o.append(note(130, y1 + 46, "gets 16 W", 12, color=RED, weight="700") + note(230, y1 + 46, "gets 4 W", 12, color=GRAY))
    o.append(note(175, 195, "p = i²R: the BIGGER R (25 W lamp) glows brighter", 12, color=RED))
    o.append(note(175, 212, "total 20 W: less than either rating", 12))
    # parallel
    dx = 360
    o.append(title(dx + 160, 18, "In parallel (same voltage)"))
    o.append(W((dx + 30, 98), (dx + 30, y1), (dx + 220, y1)) + W((dx + 30, 124), (dx + 30, y2), (dx + 220, y2)))
    o.append(vsrc(dx + 30, 111, 14, "top"))
    for x, lab, pw in [(dx + 120, "25 W lamp", "25 W"), (dx + 220, "100 W lamp", "100 W")]:
        o.append(W((x, y1), (x, 101)) + W((x, 129), (x, y2)) + lamp(x, 115, 14))
        o.append(note(x + 20, 102, lab, 11, anchor="start"))
        o.append(note(x + 20, 131, "gets " + pw, 12, anchor="start", color=RED if pw == "100 W" else GRAY, weight="700"))
    o.append(note(dx + 160, 195, "p = v²/R: the SMALLER R (100 W lamp) glows brighter", 12, color=RED))
    o.append(note(dx + 160, 212, "each gets its rated power", 12))
    return S(720, 225, o)


@reg("c1-nonlinear-loadline")
def f_nl_loadline():
    o = []
    X, Y, p = axes(70, 30, 330, 200, 0, 3.2, 0, 7, "I (A)", "V (V)")
    o += p
    o.append(poly([(X(0), Y(6)), (X(3.2), Y(2.8))], BLUE, 2.4))
    o.append(poly(curve(lambda i: 2 * i * i, 0, 1.85, X, Y), RED, 2.4))
    o.append(guide(X(1.5), Y(0), X(1.5), Y(4.5)) + guide(X(0), Y(4.5), X(1.5), Y(4.5)))
    o.append(dot(X(1.5), Y(4.5), 5, PURPLE))
    o.append(xtick(X, Y, 1.5, "1.5") + ytick(X, Y, 4.5, "4.5") + ytick(X, Y, 6, "6"))
    o.append(note(X(2.2), Y(3.95), "source: V = 6 − 1·I", 12, color=BLUE, anchor="start"))
    o.append(note(X(1.3), Y(6.4), "element: V = 2I²", 12, color=RED, anchor="end"))
    o.append(note(X(1.62), Y(4.9), "operating point", 12, color=PURPLE, anchor="start"))
    o.append(lines(560, 80, ["The current must obey", "BOTH rules at once:", "", "6 − I = 2I²",
                             "-> I = 1.5 A, V = 4.5 V", "", "The other root, I = −2 A,", "is off the real graph:",
                             "reject it."], 12))
    return S(690, 268, o)


@reg("c1-sin-power")
def f_sin_power():
    o = []
    X, Y, p = axes(60, 30, 520, 170, 0, 4 * math.pi, -1.3, 1.3, "ωt", "")
    o += p
    o.append(poly(curve(lambda t: 0.55 * math.sin(t), 0, 4 * math.pi, X, Y), BLUE, 2.2))
    pp = curve(lambda t: math.sin(t) ** 2, 0, 4 * math.pi, X, Y)
    o.append(shade([(X(0), Y(0))] + pp + [(X(4 * math.pi), Y(0))], ORANGE, 0.15))
    o.append(poly(pp, ORANGE, 2.4))
    o.append(cline(X(0), Y(0.5), X(4 * math.pi), Y(0.5), PURPLE, 1.6, "6 4"))
    o.append(note(X(4 * math.pi) + 8, Y(1), "R·Im²", 11, anchor="start", color=ORANGE))
    o.append(note(X(4 * math.pi) + 8, Y(0.5), "average ½R·Im²", 11, anchor="start", color=PURPLE))
    o.append(note(X(1.57), Y(-0.75), "i = Im sin ωt", 12, color=BLUE))
    o.append(note(X(5.5), Y(1.15), "p = R·Im² sin² ωt", 12, color=ORANGE))
    o.append(note(330, 228, "p never goes below zero and pulses at TWICE the frequency of i", 12))
    return S(700, 240, o)


# =====================================================================
# Lesson 05: the capacitor
# =====================================================================

def capv(x, yc, w=22, gap=6, color=CC):
    """Capacitor plates on a vertical wire centred at (x, yc)."""
    return cline(x - w, yc - gap, x + w, yc - gap, color, 2.6) + cline(x - w, yc + gap, x + w, yc + gap, color, 2.6)


@reg("c1-cap-plates")
def f_cap_plates():
    o = []
    o.append(title(170, 18, "A capacitor: two plates, an insulator between"))
    px1, px2, ty, by = 90, 250, 70, 140
    o.append(rbox(px1, ty - 6, px2, ty, RED, RED, op=0.5, width=1.2) + rbox(px1, by, px2, by + 6, BLUE, BLUE, op=0.5, width=1.2))
    o.append(rbox(px1, ty, px2, by, GRAY, GRAY, op=0.10, width=0.6))
    o.append(note(170, 105, "dielectric (insulator)", 11, color=GRAY))
    for x in (100, 125, 150, 192, 217, 242):
        o.append(ctext(x, ty - 16, "+", RED, 14, weight="700") + ctext(x, by + 20, "−", BLUE, 16, weight="700"))
    o.append(note(px2 + 12, ty - 4, "+q", 13, color=RED, anchor="start", weight="600"))
    o.append(note(px2 + 12, by + 4, "−q", 13, color=BLUE, anchor="start", weight="600"))
    o.append(W((170, ty - 6), (170, 40), (40, 40), (40, 90)) + W((40, 122), (40, 190), (170, 190), (170, by + 6)))
    o.append(vsrc(40, 106, 15, "top", label="v", lside="right"))
    o.append(note(170, 212, "q = C v : more voltage, more charge, in proportion", 12, color=PURPLE))
    # tank analogy
    dx = 390
    o.append(title(dx + 140, 18, "Like a water tank"))
    tx1, tx2, tb, tt = dx + 60, dx + 220, 185, 45
    o.append(W((tx1, tt), (tx1, tb), (tx2, tb), (tx2, tt), width=2.2))
    lvl = 100
    o.append(rbox(tx1, lvl, tx2, tb, BLUE, BLUE, op=0.22, width=0))
    o.append(cline(tx1, lvl, tx2, lvl, BLUE, 2))
    o.append(vec(tx2 + 18, tb, tx2 + 18, lvl, ORANGE, 1.6, head=7) + vec(tx2 + 18, lvl, tx2 + 18, tb, ORANGE, 1.6, head=7))
    o.append(note(tx2 + 26, (lvl + tb) / 2, "level = v", 12, color=ORANGE, anchor="start"))
    o.append(note((tx1 + tx2) / 2, (lvl + tb) / 2, "water = q", 12, color=BLUE))
    o.append(vec(tx1, tb + 14, tx2, tb + 14, GREEN, 1.4, head=7) + vec(tx2, tb + 14, tx1, tb + 14, GREEN, 1.4, head=7))
    o.append(note((tx1 + tx2) / 2, tb + 28, "floor area = C", 12, color=GREEN))
    o.append(note(dx + 140, 232, "water = area × level, just as q = C × v", 12, color=PURPLE))
    return S(690, 245, o)


def small_axes(ox, oy, w, h, xmax, ymin, ymax, xl, yl):
    return axes(ox, oy, w, h, 0, xmax, ymin, ymax, xl, yl)


@reg("c1-cap-slope")
def f_cap_slope():
    o = []
    o.append(note(170, 16, "voltage across C", 13, weight="600", color=BLUE))
    o.append(note(520, 16, "current i = C × (slope of v)", 13, weight="600", color=RED))
    # row 1: ramp then flat
    X, Y, p = small_axes(50, 40, 240, 100, 7, 0, 24, "t (ms)", "v (V)")
    o += p
    o.append(poly([(X(0), Y(0)), (X(4), Y(20)), (X(6.8), Y(20))], BLUE, 2.4))
    o.append(xtick(X, Y, 4, "4") + ytick(X, Y, 20, "20"))
    o.append(note(X(2.9), Y(6), "slope 5000 V/s", 11, color=BLUE, anchor="start"))
    X, Y, p = small_axes(400, 40, 240, 100, 7, 0, 32, "t (ms)", "i (mA)")
    o += p
    o.append(poly([(X(0), Y(25)), (X(4), Y(25)), (X(4), Y(0)), (X(6.8), Y(0))], RED, 2.4))
    o.append(xtick(X, Y, 4, "4") + ytick(X, Y, 25, "25"))
    o.append(note(X(5.4), Y(12), "flat v -> zero i", 11, color=RED))
    o.append(note(345, 192, "C = 5 µF:  ramp -> constant current 25 mA;  flat -> zero current", 12))
    # row 2: triangle -> square
    X, Y, p = axes(50, 225, 240, 110, 0, 8.4, -7, 7, "t (s)", "v (V)")
    o += p
    o.append(poly([(X(0), Y(5)), (X(2), Y(-5)), (X(4), Y(5)), (X(6), Y(-5)), (X(8), Y(5))], BLUE, 2.4))
    o.append(xtick(X, Y, 2, "2") + xtick(X, Y, 4, "4") + ytick(X, Y, 5, "5") + ytick(X, Y, -5, "−5"))
    X, Y, p = axes(400, 225, 240, 110, 0, 8.4, -1.6, 1.6, "t (s)", "i (A)")
    o += p
    o.append(poly([(X(0), Y(-1)), (X(2), Y(-1)), (X(2), Y(1)), (X(4), Y(1)), (X(4), Y(-1)), (X(6), Y(-1)),
                   (X(6), Y(1)), (X(8), Y(1))], RED, 2.4))
    o.append(ytick(X, Y, 1, "1") + ytick(X, Y, -1, "−1"))
    o.append(note(345, 370, "C = 0.2 F:  triangle wave -> square wave; FALLING v gives NEGATIVE i", 12))
    return S(700, 385, o)


@reg("c1-cap-energy-area")
def f_cap_energy_area():
    o = []
    X, Y, p = axes(70, 30, 330, 200, 0, 1.15, 0, 1.15, "charge q", "voltage v")
    o += p
    o.append(shade([(X(0), Y(0)), (X(1), Y(1)), (X(1), Y(0))], BLUE, 0.2))
    o.append(poly([(X(0), Y(0)), (X(1.1), Y(1.1))], BLUE, 2.4))
    o.append(rbox(X(0.55), Y(0.58), X(0.6), Y(0), ORANGE, ORANGE, op=0.5, width=1))
    o.append(vec(X(0.75), Y(0.85), X(0.585), Y(0.45), ORANGE, 1.4, head=7))
    o.append(note(X(0.75), Y(0.92), "strip: v · dq", 12, color=ORANGE))
    o.append(guide(X(1), Y(0), X(1), Y(1)) + guide(X(0), Y(1), X(1), Y(1)))
    o.append(xtick(X, Y, 1, "Q") + ytick(X, Y, 1, "V"))
    o.append(note(X(0.78), Y(0.25), "area = ½ Q V", 13, color=BLUE, weight="600"))
    o.append(note(X(0.98), Y(1.07), "v = q / C", 12, color=BLUE, anchor="end"))
    o.append(lines(560, 70, ["To add a little charge dq", "when the voltage is v", "costs v · dq joules.", "",
                             "Add all the strips:", "the triangle's area", "½ Q V = ½ C V²", "",
                             "(the voltage starts at 0,", "so the average is V/2)"], 12))
    return S(690, 280, o)


@reg("c1-charging-loss")
def f_charging_loss():
    o = []
    X, Y, p = axes(70, 30, 330, 200, 0, 1.15, 0, 1.15, "charge q", "voltage v")
    o += p
    o.append(shade([(X(0), Y(0)), (X(1), Y(1)), (X(1), Y(0))], BLUE, 0.25))
    o.append(shade([(X(0), Y(0)), (X(0), Y(1)), (X(1), Y(1))], RED, 0.22))
    o.append(cline(X(0), Y(1), X(1), Y(1), ORANGE, 2.6))
    o.append(poly([(X(0), Y(0)), (X(1), Y(1))], BLUE, 2.4))
    o.append(cline(X(1), Y(0), X(1), Y(1), GRAY, 1, "4 3"))
    o.append(xtick(X, Y, 1, "Q = CV") + ytick(X, Y, 1, "V"))
    o.append(note(X(0.5), Y(1) - 12, "source voltage stays V", 11, color=ORANGE))
    o.append(note(X(0.32), Y(0.72), "lost in R", 12, color=RED, weight="600"))
    o.append(note(X(0.32), Y(0.72) + 15, "½ C V²", 12, color=RED))
    o.append(note(X(0.7), Y(0.25), "stored in C", 12, color=BLUE, weight="600"))
    o.append(note(X(0.7), Y(0.25) + 15, "½ C V²", 12, color=BLUE))
    o.append(lines(560, 75, ["Source gives every coulomb", "the full V: rectangle", "Q × V = C V².", "",
                             "The capacitor keeps", "only the triangle, ½ C V².", "",
                             "The other half is heat", "in R, for ANY value of R."], 12))
    return S(690, 280, o)


@reg("c1-cap-series-parallel")
def f_cap_sp():
    o = []
    o.append(title(160, 18, "Parallel: same v, charges add"))
    y1, y2 = 50, 180
    o.append(W((40, 98), (40, y1), (250, y1)) + W((40, 132), (40, y2), (250, y2)))
    o.append(vsrc(40, 115, 15, "top", label="V", lside="right"))
    for x, lab, q in [(140, "C1", "Q1 = C1 V"), (250, "C2", "Q2 = C2 V")]:
        o.append(W((x, y1), (x, 109)) + W((x, 121), (x, y2)) + capv(x, 115))
        o.append(note(x + 28, 115, lab, 12, anchor="start"))
        o.append(note(x + 28, 133, q, 11, color=BLUE, anchor="start"))
    o.append(note(160, 205, "Q = (C1 + C2) V   ->   C = C1 + C2", 12, color=PURPLE, weight="600"))
    dx = 360
    o.append(title(dx + 160, 18, "Series: same Q, voltages add"))
    o.append(W((dx + 40, 98), (dx + 40, y1), (dx + 260, y1), (dx + 260, 70)) + W((dx + 260, 82), (dx + 260, 148)) +
             W((dx + 260, 160), (dx + 260, y2), (dx + 40, y2), (dx + 40, 132)))
    o.append(vsrc(dx + 40, 115, 15, "top", label="V", lside="right"))
    o.append(capv(dx + 260, 76) + capv(dx + 260, 154))
    o.append(note(dx + 300, 64, "+Q", 11, color=RED, anchor="start") + note(dx + 300, 88, "−Q", 11, color=BLUE, anchor="start"))
    o.append(note(dx + 300, 142, "+Q", 11, color=RED, anchor="start") + note(dx + 300, 166, "−Q", 11, color=BLUE, anchor="start"))
    o.append(note(dx + 228, 70, "C1", 12, anchor="end") + note(dx + 228, 160, "C2", 12, anchor="end"))
    o.append(rbox(dx + 232, 78, dx + 290, 152, GREEN, None, dash="5 4", width=1.4))
    o.append(lines(dx + 140, 100, ["island: was neutral,", "has no way in or out,", "so −Q + Q = 0 stays"], 11, color=GREEN))
    o.append(note(dx + 160, 205, "V = Q/C1 + Q/C2   ->   1/C = 1/C1 + 1/C2", 12, color=PURPLE, weight="600"))
    return S(710, 220, o)


@reg("c1-charge-sharing")
def f_charge_sharing():
    o = []

    def panel(ox, closed, hd, rows):
        q = [title(ox + 150, 18, hd)]
        y1, y2 = 60, 160
        xa, xb = ox + 60, ox + 240
        q.append(W((xa, y1), (ox + 130, y1)))
        if closed:
            q.append(W((ox + 130, y1), (ox + 170, y1)))
        else:
            q.append(cline(ox + 130, y1, ox + 166, y1 - 18, CC, 1.8))
        q.append(dot(ox + 130, y1, 3) + dot(ox + 170, y1, 3))
        q.append(W((ox + 170, y1), (xb, y1)))
        q.append(W((xa, y1), (xa, 104)) + W((xa, 116), (xa, y2)) + W((xb, y1), (xb, 104)) + W((xb, 116), (xb, y2)))
        q.append(W((xa, y2), (xb, y2)))
        q.append(capv(xa, 110) + capv(xb, 110))
        q.append(note(xa - 28, 110, "4 µF", 12, anchor="end") + note(xb + 28, 110, "1 µF", 12, anchor="start"))
        q.append(lines(ox + 150, 190, rows, 12, color=PURPLE))
        return q
    o += panel(10, False, "Before: switch open", ["4 µF at 50 V: Q = 200 µC", "1 µF at 0 V: Q = 0",
                                                    "energy = ½·4µ·2500 = 5 mJ"])
    o += panel(360, True, "After: switch closed", ["same total Q = 200 µC on 5 µF", "common V = 200/5 = 40 V",
                                                    "energy = ½·5µ·1600 = 4 mJ"])
    o.append(vec(318, 110, 350, 110, GRAY, 2))
    o.append(note(345, 260, "Charge is kept (it has nowhere to go); 1 mJ of energy is lost on the way.", 12, weight="600"))
    return S(690, 275, o)


# =====================================================================
# Lesson 06: the inductor
# =====================================================================

def coilv(x, y1, y2, n=4, color=CC):
    """Inductor bumps on a vertical wire (bumps to the right)."""
    return coil_v(x, y1, y2, n, color)


@reg("c1-coil-flux")
def f_coil_flux():
    o = []
    o.append(title(190, 14, "A coil: current makes flux, flux links the turns"))
    cx, cy = 190, 125
    for rx, ry in [(150, 28), (168, 44)]:
        for sgn in (-1, 1):
            o.append(f'<ellipse cx="{cx}" cy="{cy + sgn * ry}" rx="{rx}" ry="{ry}" stroke="{GREEN}" stroke-width="1.4" fill="none" stroke-dasharray="6 4"/>')
    o.append(cline(30, cy, 350, cy, GREEN, 1.6, "6 4"))
    for k in range(6):
        x = 120 + k * 28
        o.append(f'<ellipse cx="{x}" cy="{cy}" rx="9" ry="30" stroke="{ORANGE}" stroke-width="2.4" fill="none"/>')
    o.append(W((92, cy + 30), (70, cy + 30), (70, cy + 58)) + W((268, cy - 30), (290, cy - 30), (290, cy - 58)))
    o.append(iarrow(70, cy + 48, "down", RED, "i", 10, 0, anchor="start"))
    o.append(vec(350, cy, 372, cy, GREEN, 2))
    o.append(note(376, cy, "flux φ", 12, color=GREEN, anchor="start"))
    o.append(note(190, 232, "N turns, each linked by φ:  λ = N φ = L i", 12, color=PURPLE, weight="600"))
    # flywheel
    fx, fy = 560, 110
    o.append(title(fx, 18, "Like a flywheel"))
    o.append(circle(fx, fy, 50, CC, GRAY, op=0.15, width=2.2) + circle(fx, fy, 8, CC))
    o.append(path(f"M {fx + 35} {fy - 50} A 62 62 0 0 1 {fx + 60} {fy - 10}", BLUE, 2))
    o.append(arrow_head(fx + 60, fy - 8, "down", 8).replace("currentColor", BLUE))
    o.append(lines(fx, 182, ["current is like its speed:", "it cannot change suddenly;", "a push (voltage) is needed", "only to CHANGE it"], 11, color=CC, gap=14))
    return S(700, 250, o)


@reg("c1-ind-pulse")
def f_ind_pulse():
    o = []
    X, Y, p = axes(60, 30, 260, 100, 0, 6, 0, 6.5, "t (s)", "v (V)")
    o += p
    o.append(shade([(X(0), Y(0)), (X(0), Y(5)), (X(3), Y(5)), (X(3), Y(0))], BLUE, 0.2))
    o.append(poly([(X(0), Y(5)), (X(3), Y(5)), (X(3), Y(0)), (X(5.8), Y(0))], BLUE, 2.4))
    o.append(xtick(X, Y, 3, "3") + ytick(X, Y, 5, "5"))
    o.append(note(X(1.5), Y(2.4), "area 15 V·s", 11, color=BLUE))
    o.append(note(190, 16, "5 V pulse across L = 2 H", 13, weight="600", color=BLUE))
    X, Y, p = axes(410, 30, 260, 100, 0, 6, 0, 9.5, "t (s)", "i (A)")
    o += p
    o.append(poly([(X(0), Y(0)), (X(3), Y(7.5)), (X(5.8), Y(7.5))], RED, 2.4))
    o.append(xtick(X, Y, 3, "3") + ytick(X, Y, 7.5, "7.5"))
    o.append(note(X(1.1), Y(6), "slope 5/2", 11, color=RED))
    o.append(note(X(4.5), Y(8.3), "stays!", 12, color=RED, weight="700"))
    o.append(note(540, 16, "current = area ÷ L", 13, weight="600", color=RED))
    o.append(note(345, 178, "While v = 5 V the current climbs 2.5 A every second. When v = 0, di/dt = 0: the current STAYS at 7.5 A.", 12))
    return S(700, 192, o)


@reg("c1-ind-energy-area")
def f_ind_energy_area():
    o = []
    X, Y, p = axes(70, 30, 330, 200, 0, 1.15, 0, 1.15, "current i", "flux linkage λ")
    o += p
    o.append(shade([(X(0), Y(0)), (X(1), Y(1)), (X(0), Y(1))], GREEN, 0.22))
    o.append(poly([(X(0), Y(0)), (X(1.1), Y(1.1))], GREEN, 2.4))
    o.append(rbox(X(0), Y(0.62), X(0.6), Y(0.57), ORANGE, ORANGE, op=0.5, width=1))
    o.append(vec(X(0.25), Y(0.85), X(0.3), Y(0.61), ORANGE, 1.4, head=7))
    o.append(note(X(0.25), Y(0.92), "strip: i · dλ", 12, color=ORANGE))
    o.append(guide(X(1), Y(0), X(1), Y(1)) + guide(X(0), Y(1), X(1), Y(1)))
    o.append(xtick(X, Y, 1, "I") + ytick(X, Y, 1, "Λ"))
    o.append(note(X(0.2), Y(0.4), "area = ½ Λ I", 13, color=GREEN, weight="600"))
    o.append(note(X(1.04), Y(0.93), "λ = L i", 12, color=GREEN, anchor="start"))
    o.append(lines(560, 70, ["Energy in: v i dt = i dλ", "(since v = dλ/dt).", "",
                             "Add the strips to the LEFT", "of the line: triangle", "½ Λ I = ½ L I² = Λ²/2L"], 12))
    return S(690, 280, o)


@reg("c1-real-coil")
def f_real_coil():
    o = []
    o.append(title(345, 18, "A real coil = its wire resistance R in series with an ideal L"))
    y = 90
    o.append(W((60, y), (150, y)) + resistor_h(150, 250, y) + W((250, y), (330, y)) + coil_h(330, 450, y, 5) + W((450, y), (560, y)))
    o.append(dot(60, y, 4) + dot(560, y, 4))
    o.append(rbox(130, y - 38, 475, y + 38, GRAY, None, dash="6 4", width=1.2))
    o.append(note(300, y - 48, "one real coil", 11, color=GRAY))
    o.append(iarrow(95, y, "right", RED, "i", 0, -14))
    o.append(note(200, y - 22, "R", 13) + note(390, y - 22, "L", 13))
    o.append(pm(150, y + 26, "+", BLUE) + pm(250, y + 26, "−", BLUE) + pm(330, y + 26, "+", BLUE) + pm(450, y + 26, "−", BLUE))
    o.append(note(200, y + 26, "R i", 12, color=BLUE) + note(390, y + 26, "L di/dt", 12, color=BLUE))
    o.append(pm(60, y + 40, "+", PURPLE) + pm(560, y + 40, "−", PURPLE))
    o.append(note(310, 160, "v = R i + L di/dt", 14, color=PURPLE, weight="600"))
    o.append(note(310, 182, "the R part makes heat i²R; the L part stores ½ L i²", 12))
    return S(690, 198, o)


@reg("c1-dc-steady")
def f_dc_steady():
    o = []

    def circuit(ox, steady):
        q = []
        y1, y2 = 50, 190
        xs, xn, xl, xc = ox + 40, ox + 160, ox + 160, ox + 260
        q.append(W((xs, 108), (xs, y1), (ox + 70, y1)) + resistor_h(ox + 70, ox + 130, y1) + W((ox + 130, y1), (xc, y1)))
        q.append(note(ox + 100, y1 - 16, "2 Ω", 12))
        q.append(W((xs, 132), (xs, y2), (xc, y2)))
        q.append(vsrc(xs, 120, 14, "top", label="12 V", lside="left"))
        q.append(dot(xn, y1, 3.5) + dot(xn, y2, 3.5))
        # L branch with 4 ohm
        q.append(W((xl, y1), (xl, 70)))
        if steady:
            q.append(W((xl, 70), (xl, 110), color=GREEN, width=3))
            q.append(note(xl - 8, 90, "L -> short", 11, color=GREEN, anchor="end"))
        else:
            q.append(coilv(xl, 70, 110))
            q.append(note(xl - 8, 90, "L", 12, anchor="end"))
        q.append(W((xl, 110), (xl, 125)) + resistor_v(xl, 125, 170) + W((xl, 170), (xl, y2)))
        q.append(note(xl - 12, 148, "4 Ω", 12, anchor="end"))
        # C branch
        q.append(W((xc, y1), (xc, 112)) + W((xc, 128), (xc, y2)))
        if steady:
            q.append(cline(xc - 14, 112, xc + 14, 112, GRAY, 1.4, "3 3") + cline(xc - 14, 128, xc + 14, 128, GRAY, 1.4, "3 3"))
            q.append(note(xc - 18, 112, "C -> open", 11, color=RED, anchor="end"))
            q.append(note(xc - 18, 128, "v_C = 8 V", 11, color=RED, anchor="end"))
        else:
            q.append(cline(xc - 14, 114, xc + 14, 114, CC, 2.6) + cline(xc - 14, 126, xc + 14, 126, CC, 2.6))
            q.append(note(xc + 18, 120, "C", 12, anchor="start"))
        return q
    o.append(title(175, 18, "The circuit"))
    o += circuit(10, False)
    o.append(title(525, 18, "Long after switching on (DC steady state)"))
    o += circuit(360, True)
    o.append(lines(345, 218, ["Nothing changes any more: C takes no current, L has no voltage.",
                              "i = 12 / (2 + 4) = 2 A,   v_C = voltage on the 4 Ω = 2 × 4 = 8 V"], 12, color=PURPLE))
    return S(700, 250, o)


@reg("c1-impulse-start")
def f_impulse_start():
    o = []
    X, Y, p = axes(60, 40, 240, 100, -1, 5, 0, 6, "t", "v(t)")
    o += p
    o.append(vec(X(0), Y(0), X(0), Y(5.6), BLUE, 2.6, head=9))
    o.append(note(X(0) + 10, Y(5.2), "L·I·δ(t)", 12, color=BLUE, anchor="start"))
    o.append(cline(X(0), Y(0), X(4.8), Y(0), BLUE, 2.4))
    o.append(note(X(2.8), Y(1.2), "then v = 0", 11, color=BLUE))
    o.append(note(180, 18, "the voltage the source must give", 12, weight="600", color=BLUE))
    X, Y, p = axes(400, 40, 240, 100, -1, 5, 0, 6, "t", "i(t)")
    o += p
    o.append(poly([(X(-1), Y(0)), (X(0), Y(0)), (X(0), Y(4)), (X(4.8), Y(4))], RED, 2.4))
    o.append(ytick(X, Y, 4, "I"))
    o.append(note(520, 18, "the constant current in L", 12, weight="600", color=RED))
    o.append(note(345, 196, "A jump of current needs an infinite di/dt: one impulse of voltage at t = 0, nothing afterwards.", 12))
    return S(700, 210, o)


# =====================================================================
# Lesson 07: mutual inductance (first look)
# =====================================================================

@reg("c1-mutual-flux")
def f_mutual_flux():
    o = []
    o.append(title(345, 14, "Part of coil 1's flux also passes through coil 2"))
    cy = 150
    for rx, ry in [(240, 40), (255, 58)]:
        for sgn in (-1, 1):
            o.append(f'<ellipse cx="340" cy="{cy + sgn * ry}" rx="{rx}" ry="{ry}" stroke="{GREEN}" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>')
    for sgn in (-1, 1):
        o.append(f'<ellipse cx="178" cy="{cy + sgn * 16}" rx="62" ry="16" stroke="{GRAY}" stroke-width="1.4" fill="none" stroke-dasharray="3 3"/>')
    o.append(cline(80, cy, 600, cy, GREEN, 1.6, "6 4"))
    for k in range(5):
        o.append(f'<ellipse cx="{130 + k * 24}" cy="{cy}" rx="7" ry="22" stroke="{ORANGE}" stroke-width="2.4" fill="none"/>')
        o.append(f'<ellipse cx="{440 + k * 24}" cy="{cy}" rx="7" ry="22" stroke="{BLUE}" stroke-width="2.4" fill="none"/>')
    o.append(note(178, cy + 50, "coil 1 (L1), current i1", 12, color=ORANGE))
    o.append(note(488, cy + 50, "coil 2 (L2)", 12, color=BLUE))
    o.append(note(178, cy - 48, "leakage: coil 1 only", 11, color=GRAY))
    o.append(note(345, cy + 132, "green: mutual flux, links BOTH coils", 12, color=GREEN))
    o.append(lines(345, cy + 156, ["A changing i1 changes the mutual flux, so a voltage v2 = M di1/dt appears in coil 2,",
                                   "with no wire between them. k = how much of the flux is shared (0 to 1)."], 12, color=PURPLE))
    return S(690, 330, o)


@reg("c1-dot-rule")
def f_dot_rule():
    o = []

    def pair(ox, dot2_top, hd):
        q = [title(ox + 150, 16, hd)]
        x1, x2, y1, y2 = ox + 90, ox + 210, 60, 150
        q.append(W((ox + 30, y1), (x1, y1), (x1, 75)) + coil_v(x1, 75, 135, 4, ORANGE) + W((x1, 135), (x1, y2), (ox + 30, y2)))
        q.append(W((ox + 270, y1), (x2, y1), (x2, 75)))
        q.append(f'<path d="M {x2:.1f} 75 ' + "".join("a 7.5 7.5 0 0 0 0 15 " for _ in range(4)) + f'" stroke="{BLUE}" stroke-width="1.6" fill="none"/>')
        q.append(W((x2, 135), (x2, y2), (ox + 270, y2)))
        q.append(dot(x1 + 16, 72, 4.5))
        q.append(dot(x2 - 16, 72 if dot2_top else 138, 4.5))
        q.append(iarrow(ox + 55, y1, "right", RED, "i1 into the dot", 0, -14))
        q.append(cline(x1 + 34, 70, x1 + 34, 140, GRAY, 3) + cline(x1 + 44, 70, x1 + 44, 140, GRAY, 3))
        if dot2_top:
            q.append(pm(ox + 270, y1 + 16, "+", BLUE) + pm(ox + 270, y2 - 16, "−", BLUE))
        else:
            q.append(pm(ox + 270, y1 + 16, "−", BLUE) + pm(ox + 270, y2 - 16, "+", BLUE))
        q.append(note(ox + 285, (y1 + y2) / 2, "v2 = M di1/dt", 12, color=BLUE, anchor="start"))
        return q
    o += pair(0, True, "Dots at the same end")
    o += pair(360, False, "Dot of coil 2 at the other end")
    o.append(note(350, 185, "Current INTO a dot makes the OTHER coil's dotted end + (while i1 is rising).", 12, color=PURPLE, weight="600"))
    return S(720, 200, o)


@reg("c1-series-aid-opp")
def f_series_aid_opp():
    o = []

    def row(y, second_dot_left, hd, res, col):
        q = [note(20, y - 34, hd, 13, anchor="start", weight="600", color=col)]
        q.append(W((40, y), (120, y)) + coil_h(120, 220, y, 5, ORANGE) + W((220, y), (330, y)) +
                 coil_h(330, 430, y, 5, BLUE) + W((430, y), (500, y)))
        q.append(dot(40, y, 4) + dot(500, y, 4))
        q.append(dot(124, y - 18, 4.5))
        q.append(dot(334 if second_dot_left else 426, y - 18, 4.5))
        q.append(iarrow(80, y, "right", RED, "i", 0, 14))
        q.append(note(170, y + 22, "L1", 12) + note(380, y + 22, "L2", 12))
        q.append(note(520, y, res, 14, color=col, anchor="start", weight="600"))
        return q
    o += row(60, True, "Aiding: i enters BOTH dotted ends (fluxes add)", "L1 + L2 + 2M", GREEN)
    o += row(150, False, "Opposing: i enters one dot, leaves by the other (fluxes fight)", "L1 + L2 − 2M", RED)
    o.append(note(345, 200, "Subtract the two readings: (L1 + L2 + 2M) − (L1 + L2 − 2M) = 4M", 12, color=PURPLE))
    return S(690, 215, o)


@reg("c1-coupling-k")
def f_coupling_k():
    o = []
    o.append(title(390, 16, "How much flux is shared decides k"))

    def coils(ox, gap, cy=110):
        q = []
        for k in range(4):
            q.append(f'<ellipse cx="{ox + k * 14}" cy="{cy}" rx="5" ry="18" stroke="{ORANGE}" stroke-width="2.2" fill="none"/>')
            q.append(f'<ellipse cx="{ox + 42 + gap + k * 14}" cy="{cy}" rx="5" ry="18" stroke="{BLUE}" stroke-width="2.2" fill="none"/>')
        return q

    # panel 1: far apart, k about 0
    cy = 110
    o += coils(40, 110, cy)
    for ry in (26, 40):
        for sg in (-1, 1):
            o.append(f'<ellipse cx="61" cy="{cy + sg * ry}" rx="46" ry="{ry}" stroke="{GRAY}" stroke-width="1.4" fill="none" stroke-dasharray="3 3"/>')
    o.append(note(125, 210, "far apart: no flux shared", 12))
    o.append(note(125, 230, "k ≈ 0, M ≈ 0", 13, color=RED, weight="700"))
    # panel 2: close, part shared
    o += coils(300, 30, cy)
    for sg in (-1, 1):
        o.append(f'<ellipse cx="321" cy="{cy + sg * 26}" rx="40" ry="26" stroke="{GRAY}" stroke-width="1.4" fill="none" stroke-dasharray="3 3"/>')
        o.append(f'<ellipse cx="357" cy="{cy + sg * 40}" rx="88" ry="40" stroke="{GREEN}" stroke-width="1.4" fill="none" stroke-dasharray="5 4"/>')
    o.append(note(360, 210, "side by side: part shared", 12))
    o.append(note(360, 230, "0 < k < 1", 13, color=ORANGE, weight="700"))
    # panel 3: common iron core
    o.append(rbox(540, 60, 740, 160, GRAY, width=8))
    for k in range(4):
        o.append(f'<ellipse cx="{540 + 3}" cy="{80 + k * 14}" rx="18" ry="5" stroke="{ORANGE}" stroke-width="2.2" fill="none"/>')
        o.append(f'<ellipse cx="{740 - 3}" cy="{80 + k * 14}" rx="18" ry="5" stroke="{BLUE}" stroke-width="2.2" fill="none"/>')
    o.append(f'<rect x="556" y="76" width="168" height="68" stroke="{GREEN}" stroke-width="1.4" fill="none" stroke-dasharray="5 4"/>')
    o.append(note(640, 115, "iron core", 12, color=GRAY))
    o.append(note(640, 210, "one iron core: almost all shared", 12))
    o.append(note(640, 230, "k close to 1", 13, color=GREEN, weight="700"))
    o.append(note(390, 266, "green dashed = flux that links both coils;  grey dotted = leakage (links one coil only)", 12, color=PURPLE))
    return S(780, 285, o)


# =====================================================================
# Lesson 08: independent sources
# =====================================================================

@reg("c1-ideal-vi")
def f_ideal_vi():
    o = []
    o.append(title(170, 16, "Ideal voltage source"))
    X, Y, p = axes(40, 40, 260, 150, -3, 3, -0.6, 4, "i", "v")
    o += p
    o.append(poly([(X(-3), Y(3)), (X(3), Y(3))], BLUE, 2.8))
    o.append(ytick(X, Y, 3, "Vs", x0=-3))
    o.append(note(X(0) + 8, Y(3) - 14, "v = Vs for EVERY current", 12, color=BLUE, anchor="start"))
    o.append(vec(X(-1.6), Y(2.35), X(-0.4), Y(2.35), RED, 1.4, head=7) + vec(X(0.6), Y(2.35), X(1.8), Y(2.35), RED, 1.4, head=7))
    o.append(note(X(0), Y(1.75), "i is set by the circuit", 12, color=RED))
    o.append(poly([(X(-3), Y(0)), (X(3), Y(0))], GRAY, 3, dash="6 4"))
    o.append(note(X(0), Y(0) + 50, "Vs = 0: the line lies on the i-axis = SHORT circuit", 12, color=GRAY))
    ox = 360
    o.append(title(ox + 150, 16, "Ideal current source"))
    X, Y, p = axes(ox + 20, 40, 260, 150, -1, 4, -2, 2, "i", "v")
    o += p
    o.append(poly([(X(2.5), Y(-2)), (X(2.5), Y(2))], RED, 2.8))
    o.append(note(X(2.5) + 6, Y(0) + 14, "Is", 12, color=RED, anchor="start"))
    o.append(note(X(2.5) + 10, Y(1.6), "i = Is for EVERY voltage", 12, color=RED, anchor="start"))
    o.append(vec(X(2.2), Y(0.3), X(2.2), Y(1.2), BLUE, 1.4, head=7) + vec(X(2.2), Y(-0.3), X(2.2), Y(-1.2), BLUE, 1.4, head=7))
    o.append(lines(X(2.7), Y(0.9), ["v is set", "by the circuit"], 12, color=BLUE, anchor="start"))
    o.append(poly([(X(0), Y(-2)), (X(0), Y(2))], GRAY, 3, dash="6 4"))
    o.append(note(ox + 150, Y(-2) + 22, "Is = 0: the line lies on the v-axis = OPEN circuit", 12, color=GRAY))
    return S(720, 255, o)


def two_loop(ox, oy, left, right, cap, ok, top=None):
    """A rectangular loop with an element on the left side, one on the right, optionally one on top."""
    q = []
    xl, xr, yt, yb, yc = ox + 50, ox + 170, oy + 30, oy + 130, oy + 80
    q.append(W((xl, yc - 18), (xl, yt), (xr, yt) if top is None else (ox + 92, yt)))
    if top is not None:
        q.append(W((ox + 128, yt), (xr, yt)))
        q.append(top(ox + 110, yt))
    q.append(W((xr, yt), (xr, yc - 18)) + W((xr, yc + 18), (xr, yb), (xl, yb), (xl, yc + 18)))
    q.append(left(xl, yc))
    q.append(right(xr, yc))
    col = GREEN if ok else RED
    q.append(note(ox + 110, oy + 152, "allowed" if ok else "NOT allowed", 12, color=col, weight="700"))
    q.append(lines(ox + 110, oy + 170, cap, 11, color=col))
    return q


@reg("c1-forbidden")
def f_forbidden():
    o = []
    o.append(title(345, 14, "Two ideal sources that demand different things cannot meet"))
    V = lambda val, side="left": (lambda x, y: vsrc(x, y, 17, "top", BLUE, val, side))
    I = lambda val, d="up", side="left": (lambda x, y: isrc(x, y, 17, d, RED, val, side))
    short = lambda x, y: W((x, y - 18), (x, y + 18))
    def open_(x, y):
        return circle(x, y - 18, 3) + circle(x, y + 18, 3) + note(x + 10, y, "open", 11, anchor="start", color=GRAY)
    R = lambda x, y: resistor_v(x, y - 18, y + 18)
    o += two_loop(0, 20, V("10 V"), V("5 V", "right"), ["10 V and 5 V side by side:", "one voltage, two demands"], False)
    o += two_loop(230, 20, V("10 V"), short, ["the short demands v = 0,", "the source demands 10 V"], False)
    o += two_loop(460, 20, I("2 A"), I("3 A", "down", "right"), ["one loop, so one current:", "2 A and 3 A cannot both flow"], False)
    o += two_loop(0, 230, I("2 A"), open_, ["the open end demands i = 0,", "the source demands 2 A"], False)
    o += two_loop(230, 230, V("10 V"), I("2 A", "down", "right"), ["V source fixes v, I source fixes i:", "no clash"], True)
    o += two_loop(460, 230, V("10 V"), R, ["V source, I source, R in series:", "the I source fixes the loop current"], True,
                  top=lambda x, y: isrc(x, y, 17, "right", RED, None))
    o.append(note(570, 236, "2 A", 12, color=RED))
    return S(690, 440, o)


@reg("c1-practical-pair")
def f_practical_pair():
    o = []
    # practical voltage source
    o.append(title(120, 16, "Practical voltage source"))
    xs, yt, yb = 40, 60, 160
    o.append(W((xs, 92), (xs, yt), (90, yt)) + resistor_h(90, 150, yt, ORANGE) + W((150, yt), (200, yt)))
    o.append(W((xs, 128), (xs, yb), (200, yb)))
    o.append(vsrc(xs, 110, 18, "top", BLUE, "E"))
    o.append(note(120, yt - 16, "r", 13, color=ORANGE))
    o.append(circle(200, yt, 3.5) + circle(200, yb, 3.5))
    o.append(note(212, yt, "a", 12, anchor="start") + note(212, yb, "b", 12, anchor="start"))
    o.append(note(120, yb + 26, "V = E − I r", 13, color=BLUE))
    # practical current source
    o.append(title(370, 16, "Practical current source"))
    x1, x2 = 300, 360
    o.append(W((x1, 92), (x1, yt), (440, yt)) + W((x1, 128), (x1, yb), (440, yb)))
    o.append(W((x2, yt), (x2, 85)) + resistor_v(x2, 85, 135, ORANGE) + W((x2, 135), (x2, yb)))
    o.append(isrc(x1, 110, 18, "up", RED, "Is"))
    o.append(note(x2 + 12, 110, "r", 13, color=ORANGE, anchor="start"))
    o.append(circle(440, yt, 3.5) + circle(440, yb, 3.5))
    o.append(note(452, yt, "a", 12, anchor="start") + note(452, yb, "b", 12, anchor="start"))
    o.append(note(370, yb + 26, "I = Is − V / r", 13, color=RED))
    # common graph
    X, Y, p = axes(510, 40, 170, 130, 0, 5, 0, 5, "I", "V")
    o += p
    o.append(poly([(X(0), Y(4)), (X(4), Y(0))], PURPLE, 2.6))
    o.append(ytick(X, Y, 4, "Voc") + xtick(X, Y, 4, "Isc"))
    o.append(note(X(2.3), Y(2.4), "one line", 12, color=PURPLE, anchor="start"))
    o.append(lines(250, 225, ["Same open-circuit voltage (E = Is r) and same short-circuit current (E / r = Is):",
                              "the two boxes are the same to anything joined at a–b."], 12, color=PURPLE))
    return S(720, 255, o)


@reg("c1-cv-cc")
def f_cv_cc():
    o = []
    o.append(title(170, 16, "r much smaller than the load"))
    X, Y, p = axes(50, 40, 250, 160, 0, 3, 0, 12, "I (A)", "V (V)")
    o += p
    o.append(poly([(X(0), Y(10)), (X(3), Y(9.4))], BLUE, 2.6))
    o.append(poly([(X(0), Y(0)), (X(2.3), Y(11.5))], GRAY, 1.6))
    o.append(poly([(X(0), Y(0)), (X(1.15), Y(11.5))], GRAY, 1.6))
    o.append(dot(X(10 / 5.2), Y(10 * 5 / 5.2), 4.5, PURPLE) + dot(X(10 / 10.2), Y(100 / 10.2), 4.5, PURPLE))
    o.append(ytick(X, Y, 10, "10"))
    o.append(note(X(1.15) + 4, Y(11.5), "RL = 10 Ω", 11, color=GRAY, anchor="start"))
    o.append(note(X(2.3) + 4, Y(11.5), "RL = 5 Ω", 11, color=GRAY, anchor="start"))
    o.append(note(X(1.5), Y(7), "source: 10 V, r = 0.2 Ω", 11, color=BLUE, anchor="start"))
    o.append(lines(175, 240, ["Halving the load doubles I,", "but V stays near 10 V:", "a CONSTANT-VOLTAGE source"], 12, color=BLUE))
    ox = 360
    o.append(title(ox + 165, 16, "r much larger than the load"))
    X, Y, p = axes(ox + 50, 40, 250, 160, 0, 2.4, 0, 22, "I (A)", "V (V)")
    o += p
    o.append(poly([(X(0), Y(20)), (X(2), Y(0))], RED, 2.6))
    o.append(poly([(X(0), Y(0)), (X(2.4), Y(2.4))], GRAY, 1.6))
    o.append(poly([(X(0), Y(0)), (X(2.4), Y(1.2))], GRAY, 1.6))
    o.append(dot(X(20 / 10.5), Y(10 / 10.5), 4.5, PURPLE) + dot(X(20 / 11), Y(20 / 11), 4.5, PURPLE))
    o.append(ytick(X, Y, 20, "20") + xtick(X, Y, 2, "2"))
    o.append(lines(X(0.25), Y(7), ["grey lines: loads", "RL = 1 Ω (upper)", "and 0.5 Ω (lower)"], 11, color=GRAY, anchor="start"))
    o.append(note(X(0.75), Y(16), "source: 20 V, r = 10 Ω", 11, color=RED, anchor="start"))
    o.append(lines(ox + 175, 240, ["Doubling the load changes I", "only from 1.90 A to 1.82 A:", "a CONSTANT-CURRENT source"], 12, color=RED))
    return S(740, 290, o)


@reg("c1-bench-supply")
def f_bench_supply():
    o = []
    o.append(title(260, 16, "A bench supply: 2 A limit below 12 V, 12 V limit above"))
    X, Y, p = axes(60, 40, 320, 190, 0, 16, 0, 4, "V (V)", "I (A)")
    o += p
    for P, col, lab in [(12, GRAY, "12 W"), (24, ORANGE, "24 W"), (36, GRAY, "36 W")]:
        pts = curve(lambda v: P / v, P / 3.9, 16, X, Y)
        o.append(poly(pts, col, 1.4, dash="5 4"))
        o.append(note(X(16) + 4, Y(P / 16), lab, 11, color=col, anchor="start"))
    o.append(poly([(X(0), Y(2)), (X(12), Y(2)), (X(12), Y(0))], BLUE, 3))
    o.append(dot(X(12), Y(2), 5.5, RED))
    o.append(xtick(X, Y, 12, "12") + ytick(X, Y, 2, "2"))
    o.append(note(X(5.5), Y(1.0), "along the 2 A line: P = 2V rises", 11, color=BLUE))
    o.append(note(X(12) - 6, Y(0.45), "along the 12 V line:", 11, color=BLUE, anchor="end"))
    o.append(note(X(12) - 6, Y(0.45) + 14, "P = 12 I rises", 11, color=BLUE, anchor="end"))
    o.append(lines(560, 90, ["Dashed curves: V × I = constant.", "", "The supply's graph touches", "the highest one at the",
                             "CORNER: 12 V, 2 A, 24 W,", "with RL = 12/2 = 6 Ω."], 12, color=RED))
    return S(700, 280, o)


# =====================================================================
# Lesson 09: dependent sources
# =====================================================================

@reg("c1-four-dependent")
def f_four_dependent():
    o = []
    o.append(title(345, 14, "Four dependent sources: a diamond whose value is set somewhere else"))
    cells = [(0, 30, "v", "v", "VCVS:  v = μ·vx", "μ has no unit (V per V)"),
             (350, 30, "i", "v", "CCVS:  v = r·ix", "r in ohms (V per A)"),
             (0, 210, "v", "i", "VCCS:  i = g·vx", "g in siemens (A per V)"),
             (350, 210, "i", "i", "CCCS:  i = β·ix", "β has no unit (A per A)")]
    for ox, oy, ctl, out, rule, unit in cells:
        o.append(rbox(ox + 8, oy + 4, ox + 338, oy + 172, GRAY, None, r=8, dash="4 4", width=1))
        xc, yt, yb = ox + 70, oy + 30, oy + 120
        if ctl == "v":
            o.append(W((xc, yt), (xc, oy + 50)) + resistor_v(xc, oy + 50, oy + 100, ORANGE) + W((xc, oy + 100), (xc, yb)))
            o.append(pm(xc - 22, oy + 55, "+", ORANGE) + pm(xc - 22, oy + 97, "−", ORANGE))
            o.append(note(xc - 22, oy + 76, "vx", 13, color=ORANGE))
        else:
            o.append(W((xc, yt), (xc, oy + 50)) + resistor_v(xc, oy + 50, oy + 100, ORANGE) + W((xc, oy + 100), (xc, yb)))
            o.append(iarrow(xc, oy + 40, "down", ORANGE, "ix", -16, 0))
        o.append(note(xc, oy + 140, "control (somewhere", 11, color=ORANGE))
        o.append(note(xc, oy + 154, "else in the circuit)", 11, color=ORANGE))
        xd = ox + 240
        o.append(W((xd, yt), (xd, oy + 56)) + W((xd, oy + 96), (xd, yb)))
        o.append(dep_v(xd, oy + 76, 20, "top", BLUE) if out == "v" else dep_i(xd, oy + 76, 20, "up", RED))
        o.append(path(f"M {xc + 16} {oy + 76} C {xc + 70} {oy + 40}, {xd - 80} {oy + 40}, {xd - 26} {oy + 70}", PURPLE, 1.4, dash="5 4"))
        o.append(arrow_head(xd - 25, oy + 70, "right", 7).replace("currentColor", PURPLE))
        o.append(note((xc + xd) / 2, oy + 38, "sets", 11, color=PURPLE))
        col = BLUE if out == "v" else RED
        o.append(note(xd, oy + 140, rule, 12, color=col, weight="700"))
        o.append(note(xd, oy + 156, unit, 11, color=col))
    return S(690, 390, o)


@reg("c1-amplifier-model")
def f_amplifier_model():
    o = []
    o.append(title(345, 16, "An amplifier drawn with a dependent source"))
    o.append(rbox(115, 40, 520, 190, GRAY, GRAY, op=0.06, r=8, dash="5 4", width=1.2))
    o.append(note(318, 56, "inside the amplifier", 11, color=GRAY))
    # input side
    o.append(vsrc(60, 115, 17, "top", CC, "vs", "left"))
    o.append(W((60, 98), (60, 75), (200, 75), (200, 90)) + resistor_v(200, 90, 140, ORANGE) + W((200, 140), (200, 155), (60, 155), (60, 132)))
    o.append(note(212, 115, "r_in", 12, color=ORANGE, anchor="start"))
    o.append(pm(180, 95, "+", ORANGE) + pm(180, 137, "−", ORANGE) + note(172, 116, "v_in", 12, color=ORANGE, anchor="end"))
    # output side
    o.append(dep_v(360, 115, 20, "top", BLUE))
    o.append(note(388, 132, "μ·v_in", 12, color=BLUE, anchor="start"))
    o.append(W((360, 95), (360, 75), (400, 75)) + resistor_h(400, 460, 75, TEAL) + W((460, 75), (600, 75), (600, 90)))
    o.append(note(430, 60, "r_out", 12, color=TEAL))
    o.append(W((360, 135), (360, 155), (600, 155), (600, 140)) + resistor_v(600, 90, 140))
    o.append(note(612, 115, "load RL", 12, anchor="start"))
    o.append(path("M 215 100 C 260 70, 300 80, 338 104", PURPLE, 1.4, dash="5 4"))
    o.append(note(275, 98, "sets", 11, color=PURPLE))
    o.append(lines(345, 215, ["No wire carries energy from the input to the output: the input only CONTROLS.",
                              "The output's energy comes from the amplifier's own power supply, which the diamond stands for."], 12, color=PURPLE))
    return S(690, 250, o)


@reg("c1-realizable")
def f_realizable():
    o = []
    o.append(title(345, 14, "Same connection rules as ideal sources: find the only gain that works"))
    V = lambda x, y: vsrc(x, y, 17, "top", BLUE, "5 V", "left")
    I = lambda x, y: isrc(x, y, 17, "up", RED, "2 A", "left")
    def dv(plus):
        return lambda x, y: dep_v(x, y, 19, plus, BLUE) + note(x + 26, y, "k·Vs", 12, color=BLUE, anchor="start")
    def di(d):
        return lambda x, y: dep_i(x, y, 19, d, RED) + note(x + 26, y, "β·Is", 12, color=RED, anchor="start")
    o += two_loop(0, 20, V, dv("top"), ["+ at the top on both:", "k·5 = 5, so k = 1"], True)
    o += two_loop(345, 20, V, dv("bottom"), ["+ at the bottom on the diamond:", "−k·5 = 5, so k = −1"], True)
    o += two_loop(0, 230, I, di("up"), ["both arrows up: one loop current", "goes up one and down the other: β = −1"], True)
    o += two_loop(345, 230, I, di("down"), ["arrows opposite: they agree", "round the loop, so β = +1"], True)
    return S(690, 440, o)


@reg("c1-dep-loop")
def f_dep_loop():
    o = []
    # loop with CCVS
    o.append(title(170, 16, "A loop with a CCVS"))
    xl, xr, yt, yb = 50, 270, 60, 180
    o.append(W((xl, 103), (xl, yt), (130, yt)) + resistor_h(130, 190, yt, ORANGE) + W((190, yt), (xr, yt), (xr, 100)))
    o.append(W((xr, 140), (xr, yb), (xl, yb), (xl, 137)))
    o.append(vsrc(xl, 120, 17, "top", CC, "12 V", "left"))
    o.append(dep_v(xr, 120, 20, "top", BLUE))
    o.append(note(xr + 28, 120, "4·ix", 12, color=BLUE, anchor="start"))
    o.append(note(160, yt - 18, "2 Ω", 12, color=ORANGE))
    o.append(iarrow(100, yt, "right", RED, "ix", 0, -14))
    o.append(lines(160, 212, ["KVL: 12 = 2·ix + 4·ix", "ix = 2 A"], 12, color=PURPLE))
    # node with VCCS
    ox = 380
    o.append(title(ox + 150, 16, "A node with a VCCS"))
    ya, yb2 = 60, 180
    xs = [ox + 40, ox + 150, ox + 260]
    o.append(W((xs[0], ya), (xs[2], ya)) + W((xs[0], yb2), (xs[2], yb2)))
    o.append(W((xs[0], ya), (xs[0], 103)) + W((xs[0], 137), (xs[0], yb2)))
    o.append(isrc(xs[0], 120, 17, "up", CC, "2 A", "left"))
    o.append(W((xs[1], ya), (xs[1], 95)) + resistor_v(xs[1], 95, 145, ORANGE) + W((xs[1], 145), (xs[1], yb2)))
    o.append(note(xs[1] + 12, 120, "5 Ω", 12, color=ORANGE, anchor="start"))
    o.append(pm(xs[1] - 16, 92, "+", ORANGE) + pm(xs[1] - 16, 148, "−", ORANGE) + note(xs[1] - 16, 120, "v", 13, color=ORANGE))
    o.append(W((xs[2], ya), (xs[2], 100)) + W((xs[2], 140), (xs[2], yb2)))
    o.append(dep_i(xs[2], 120, 20, "down", RED))
    o.append(note(xs[2] + 26, 120, "0.3·v", 12, color=RED, anchor="start"))
    o.append(lines(ox + 150, 212, ["KCL: 2 = v/5 + 0.3·v", "v = 4 V"], 12, color=PURPLE))
    return S(720, 245, o)


# =====================================================================
# Lesson 10: KCL and KVL, a first look
# =====================================================================

@reg("c1-kcl-node")
def f_kcl_node():
    o = []
    o.append(title(170, 16, "Water at a pipe junction"))
    cx, cy = 170, 130
    pipe = f'stroke="{BLUE}" stroke-width="12" stroke-opacity="0.28" fill="none" stroke-linecap="round"'
    for ang in (180, 90, 0, 300):
        r = math.radians(ang)
        o.append(f'<path d="M {cx} {cy} L {cx + 105 * math.cos(r):.1f} {cy - 105 * math.sin(r):.1f}" {pipe}/>')
    o.append(circle(cx, cy, 9, BLUE, BLUE, op=0.5))
    o.append(vec(cx - 95, cy - 18, cx - 40, cy - 18, BLUE, 2) + note(cx - 68, cy - 30, "5 L/s in", 11, color=BLUE))
    o.append(vec(cx - 18, cy - 95, cx - 18, cy - 40, BLUE, 2) + note(cx - 24, cy - 70, "3 L/s in", 11, color=BLUE, anchor="end"))
    o.append(vec(cx + 40, cy - 18, cx + 95, cy - 18, BLUE, 2) + note(cx + 68, cy - 30, "6 L/s out", 11, color=BLUE))
    o.append(vec(cx + 30, cy + 34, cx + 56, cy + 80, BLUE, 2) + note(cx + 64, cy + 64, "2 L/s out", 11, color=BLUE, anchor="start"))
    o.append(note(cx, 255, "nothing piles up at the joint: 5 + 3 = 6 + 2", 12, color=BLUE))
    ox = 380
    o.append(title(ox + 150, 16, "Current at a node"))
    nx, ny = ox + 150, 130
    ends = [(nx - 120, ny), (nx, ny - 100), (nx + 120, ny), (nx + 70, ny + 90)]
    for ex, ey in ends:
        o.append(W((nx, ny), (ex, ey)))
    o.append(dot(nx, ny, 6))
    o.append(iarrow(nx - 70, ny, "right", RED, "i1 = 5 A", 0, -14))
    o.append(iarrow(nx, ny - 60, "down", RED, "i2 = 3 A", -12, 0, anchor="end"))
    o.append(iarrow(nx + 70, ny, "right", GREEN, "i3 = 6 A", 0, -14))
    o.append(vec(nx + 28, ny + 36, nx + 47, ny + 60, GREEN, 2.4, head=10))
    o.append(note(nx + 62, ny + 50, "i4 = 2 A", 13, color=GREEN, anchor="start"))
    o.append(note(nx, 255, "a node stores no charge: in = out, 5 + 3 = 6 + 2", 12, color=PURPLE))
    return S(720, 270, o)


@reg("c1-kcl-surface")
def f_kcl_surface():
    o = []
    o.append(title(470, 16, "KCL for a closed surface: draw a boundary round any part"))
    o.append(rbox(60, 50, 230, 210, ORANGE, ORANGE, op=0.08, r=10))
    o.append(note(145, 130, "box A", 14, color=ORANGE, weight="700"))
    o.append(rbox(460, 50, 630, 210, TEAL, TEAL, op=0.08, r=10))
    o.append(note(545, 130, "box B", 14, color=TEAL, weight="700"))
    for y, lab in [(80, "wire 1: 2 A"), (130, "wire 2: −5 A"), (180, "wire 3: ?")]:
        o.append(W((230, y), (460, y)))
        o.append(iarrow(345, y, "right", RED))
        o.append(note(345, y - 12, lab, 12, color=RED))
    o.append(f'<ellipse cx="145" cy="130" rx="125" ry="110" stroke="{PURPLE}" stroke-width="1.8" fill="none" stroke-dasharray="7 5"/>')
    o.append(note(145, 262, "closed surface round box A", 12, color=PURPLE))
    o.append(lines(545, 245, ["total out of the surface = 0:", "2 + (−5) + i3 = 0, so i3 = 3 A"], 12, color=PURPLE))
    return S(690, 285, o)


@reg("c1-kvl-walk")
def f_kvl_walk():
    o = []
    o.append(title(180, 16, "Walk round a loop"))
    xl, xr, yt, yb = 70, 290, 60, 220
    o.append(W((xl, 123), (xl, yt), (150, yt)) + resistor_h(150, 210, yt, ORANGE) + W((210, yt), (xr, yt), (xr, 110)))
    o.append(resistor_v(xr, 110, 170, TEAL) + W((xr, 170), (xr, yb), (xl, yb), (xl, 157)))
    o.append(vsrc(xl, 140, 17, "top", BLUE, "12 V", "left"))
    o.append(pm(150, yt - 18, "+", ORANGE) + pm(210, yt - 18, "−", ORANGE) + note(180, yt - 18, "8 V", 12, color=ORANGE))
    o.append(pm(xr + 16, 112, "+", TEAL) + pm(xr + 16, 168, "−", TEAL) + note(xr + 26, 140, "4 V", 12, color=TEAL, anchor="start"))
    o.append(path(f"M 110 190 A 50 50 0 1 1 250 190", PURPLE, 1.6))
    o.append(arrow_head(250, 191, "down", 8).replace("currentColor", PURPLE))
    o.append(note(180, 140, "walk", 12, color=PURPLE))
    o.append(lines(180, 250, ["rise 12, drop 8, drop 4:", "+12 − 8 − 4 = 0"], 12, color=PURPLE))
    # height picture
    ox = 400
    o.append(title(ox + 140, 16, "Voltage is height: the walk ends where it began"))
    X0, Yb, sc = ox + 30, 230, 13
    steps = [("start|(bottom)", 0), ("after|12 V rise", 12), ("after|8 V drop", 4), ("after|4 V drop", 0)]
    for k, (lab, h) in enumerate(steps):
        x1 = X0 + k * 65
        o.append(rbox(x1, Yb - h * sc, x1 + 50, Yb, BLUE, BLUE, op=0.18, width=1.2))
        o.append(note(x1 + 25, Yb - h * sc - 10, f"{h} V", 12, color=BLUE))
        o.append(lines(x1 + 25, Yb + 16, lab.split("|"), 11))
    o.append(cline(X0 - 10, Yb, X0 + 270, Yb, CC, 1.2))
    return S(720, 290, o)


@reg("c1-loop-example")
def f_loop_example():
    o = []
    o.append(title(250, 16, "One loop: 6 V source, 3 Ω, 2 A current source"))
    xl, xr, yt, yb = 120, 380, 70, 220
    o.append(W((xl, 128), (xl, yt), (215, yt)) + resistor_h(215, 285, yt, ORANGE) + W((285, yt), (xr, yt), (xr, 128)))
    o.append(W((xr, 162), (xr, yb), (xl, yb), (xl, 162)))
    o.append(vsrc(xl, 145, 17, "top", BLUE, "6 V", "left"))
    o.append(isrc(xr, 145, 17, "up", RED, "2 A", "right"))
    o.append(note(250, yt - 20, "3 Ω", 12, color=ORANGE))
    o.append(iarrow(330, yt, "left", RED) + iarrow(170, yt, "left", RED))
    o.append(note(170, yt + 18, "2 A", 11, color=RED))
    o.append(pm(290, yt + 18, "+", ORANGE) + pm(210, yt + 18, "−", ORANGE))
    o.append(dot(xl, yt, 5, PURPLE) + dot(xr, yt, 5, PURPLE) + dot(250, yb, 5, PURPLE))
    o.append(note(xl - 10, yt - 14, "6 V", 13, color=PURPLE, anchor="end", weight="700"))
    o.append(note(xr + 10, yt - 14, "12 V", 13, color=PURPLE, anchor="start", weight="700"))
    o.append(note(250, yb + 20, "0 V (reference)", 12, color=PURPLE))
    o.append(lines(250, 268, ["The current source fixes the current; Ohm's law gives the 6 V drop;",
                              "KVL gives the current source's voltage: 6 + 6 = 12 V."], 12, color=PURPLE))
    return S(520, 300, o)


@reg("c1-series-parallel-laws")
def f_series_parallel_laws():
    o = []
    o.append(title(170, 16, "Series: same current (KCL)"))
    y = 90
    o.append(W((30, y), (80, y)) + resistor_h(80, 140, y, ORANGE) + W((140, y), (200, y)) + resistor_h(200, 260, y, TEAL) + W((260, y), (310, y)))
    o.append(dot(170, y, 5, PURPLE))
    o.append(iarrow(55, y, "right", RED, "i", 0, -14) + iarrow(290, y, "right", RED, "i", 0, -14))
    o.append(lines(170, 140, ["only two elements meet at the middle node:", "what enters from one must leave by the other"], 12, color=PURPLE))
    ox = 370
    o.append(title(ox + 160, 16, "Parallel: same voltage (KVL)"))
    o.append(W((ox + 60, 50), (ox + 260, 50)) + W((ox + 60, 150), (ox + 260, 150)))
    o.append(W((ox + 110, 50), (ox + 110, 75)) + resistor_v(ox + 110, 75, 125, ORANGE) + W((ox + 110, 125), (ox + 110, 150)))
    o.append(W((ox + 210, 50), (ox + 210, 75)) + resistor_v(ox + 210, 75, 125, TEAL) + W((ox + 210, 125), (ox + 210, 150)))
    o.append(pm(ox + 92, 80, "+", ORANGE) + pm(ox + 92, 122, "−", ORANGE) + note(ox + 88, 101, "v1", 12, color=ORANGE, anchor="end"))
    o.append(pm(ox + 228, 80, "+", TEAL) + pm(ox + 228, 122, "−", TEAL) + note(ox + 234, 101, "v2", 12, color=TEAL, anchor="start"))
    o.append(path(f"M {ox + 135} 120 A 22 22 0 1 1 {ox + 185} 120", PURPLE, 1.4))
    o.append(arrow_head(ox + 185, 121, "down", 7).replace("currentColor", PURPLE))
    o.append(lines(ox + 160, 180, ["the two form a loop: v1 − v2 = 0,", "so v1 = v2"], 12, color=PURPLE))
    return S(720, 215, o)


# =====================================================================
# Lesson 11: chapter summary
# =====================================================================

@reg("c1-chapter-map")
def f_chapter_map():
    o = []
    o.append(title(345, 16, "How the chapter fits together"))
    boxes = [
        (20, 40, 210, 100, ["charge q", "current i = dq/dt", "voltage v = dw/dq"], BLUE, "Lessons 1"),
        (250, 40, 440, 100, ["power p = v i", "energy w = ∫ p dt", "passive sign convention"], ORANGE, "Lesson 2"),
        (480, 40, 670, 100, ["kinds of elements:", "linear, bilateral,", "active, passive"], PURPLE, "Lesson 3"),
        (20, 140, 210, 215, ["element rules:", "v = Ri,  i = C dv/dt,", "v = L di/dt,  v2 = M di1/dt"], GREEN, "Lessons 4–7"),
        (250, 140, 440, 215, ["sources:", "independent V and I,", "practical, dependent"], RED, "Lessons 8–9"),
        (480, 140, 670, 215, ["connection rules:", "KCL (charge),", "KVL (energy)"], TEAL, "Lesson 10"),
    ]
    for x1, y1, x2, y2, rows, col, tag in boxes:
        o.append(tbox(x1, y1, x2, y2, rows, col, col, 12))
    o.append(vec(212, 70, 248, 70, CC, 1.6, head=8) + vec(442, 70, 478, 70, CC, 1.6, head=8))
    o.append(poly([(575, 102), (575, 120), (115, 120), (115, 128)], CC, 1.6) + vec(115, 127, 115, 138, CC, 1.6, head=8))
    o.append(vec(212, 177, 248, 177, CC, 1.6, head=8) + vec(442, 177, 478, 177, CC, 1.6, head=8))
    o.append(rbox(20, 240, 670, 285, PURPLE, PURPLE, op=0.08, r=8))
    o.append(note(345, 258, "element rules + source rules + KCL + KVL = enough equations to solve ANY circuit", 12, color=PURPLE, weight="600"))
    o.append(note(345, 276, "(Chapters 2–3 turn this into nodal and mesh analysis)", 11, color=PURPLE))
    return S(690, 300, o)


@reg("c1-summary-elements")
def f_summary_elements():
    o = []
    o.append(title(345, 16, "R, L and C on one page"))
    cols = [(120, "Resistor", ORANGE, ["v = R i", "uses energy: p = i²R", "DC: just R", "nothing stored"]),
            (345, "Capacitor", BLUE, ["i = C dv/dt", "stores ½ C v²", "DC steady state: OPEN", "v cannot jump"]),
            (570, "Inductor", GREEN, ["v = L di/dt", "stores ½ L i²", "DC steady state: SHORT", "i cannot jump"])]
    for x, name, col, rows in cols:
        o.append(rbox(x - 105, 35, x + 105, 225, col, col, op=0.06, r=8))
        o.append(note(x, 56, name, 14, color=col, weight="700"))
        if name == "Resistor":
            o.append(W((x - 50, 90), (x - 30, 90)) + resistor_h(x - 30, x + 30, 90, col) + W((x + 30, 90), (x + 50, 90)))
        elif name == "Capacitor":
            o.append(W((x - 50, 90), (x - 6, 90)) + cap_h(x, 90, col, 14, 6) + W((x + 6, 90), (x + 50, 90)))
        else:
            o.append(W((x - 50, 90), (x - 30, 90)) + coil_h(x - 30, x + 30, 90, 4, col) + W((x + 30, 90), (x + 50, 90)))
        for k, r in enumerate(rows):
            o.append(note(x, 128 + k * 24, r, 12, color=CC if k else col, weight="600" if k == 0 else None))
    o.append(note(345, 250, "Capacitor and inductor are duals: swap v with i and C with L, and one rule turns into the other.", 12, color=PURPLE))
    return S(690, 265, o)


@reg("c1-summary-sources")
def f_summary_sources():
    o = []
    o.append(title(345, 16, "The source graphs side by side (V up, I across; I out of the + end)"))
    panels = [(20, "ideal voltage source", "horizontal: V fixed", BLUE, lambda X, Y: [(X(0), Y(3)), (X(4), Y(3))]),
              (250, "ideal current source", "vertical: I fixed", RED, lambda X, Y: [(X(2.5), Y(0)), (X(2.5), Y(4))]),
              (480, "practical source", "V = E − I r", PURPLE, lambda X, Y: [(X(0), Y(3.4)), (X(3.4), Y(0))])]
    for ox, name, sub, col, fn in panels:
        X, Y, p = axes(ox + 30, 50, 140, 110, 0, 4.4, 0, 4.4, "I", "V")
        o += p
        o.append(poly(fn(X, Y), col, 2.8))
        o.append(note(ox + 100, 200, name, 12, color=col, weight="600"))
        o.append(note(ox + 100, 216, sub, 12, color=col))
    o.append(note(345, 246, "The practical line meets the axes at Voc = E and Isc = E / r; its slope is −r.", 12))
    return S(690, 260, o)


def run(keys=None):
    keys = keys or list(FIGS)
    for k in keys:
        write(k, FIGS[k]())
    print("wrote", len(keys), "figures")


if __name__ == "__main__":
    run(sys.argv[1:])
