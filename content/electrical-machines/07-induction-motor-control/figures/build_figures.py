"""Concept figures for Electrical Machines Ch 7 (starting and speed control of induction motors).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode); colours carry meaning.
Colours: BLUE = current/supply, ORANGE = torque, PURPLE = voltage/flux, RED = loss or trouble, GREEN = the good case.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import (BLUE, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, CC, axes, circle, cline, coil_h,  # noqa: E402
                    coil_v, curve, dot, lines, note, path, poly, polygon, rbox, resistor_h, resistor_v,
                    svg, tbox, vec, writer)

OUT = os.path.dirname(os.path.abspath(__file__))
write = writer(OUT)


def kloss(s, sm, tm=1.0):
    """Kloss torque formula: T/Tmax = 2 / (s/sm + sm/s)."""
    if abs(s) < 1e-9:
        return 0.0
    return 2 * tm / (s / sm + sm / s)


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def zig(x1, y1, x2, y2, color=CC, n=5, amp=7):
    """A winding drawn as a zig-zag along a straight line."""
    pts = [(x1, y1)]
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy)
    px, py = -dy / ln, dx / ln
    m = 2 * n
    for i in range(1, m):
        t = i / m
        s = amp if i % 2 else -amp
        pts.append((x1 + dx * t + px * s, y1 + dy * t + py * s))
    pts.append((x2, y2))
    return poly(pts, color, 1.8)


def switch_v(x, y1, y2, color=CC, label=None):
    """An open contact (switch) in a vertical wire between y1 and y2."""
    o = [dot(x, y1, 2.6, color), dot(x, y2, 2.6, color), cline(x, y2, x - 11, y1 + 3, color, 1.8)]
    if label:
        o.append(note(x + 9, (y1 + y2) / 2, label, 11, anchor="start", color=color, weight="600"))
    return "\n".join(o)


def switch_h(x1, x2, y, color=CC, label=None):
    o = [dot(x1, y, 2.6, color), dot(x2, y, 2.6, color), cline(x1, y, x2 - 3, y - 11, color, 1.8)]
    if label:
        o.append(note((x1 + x2) / 2, y - 20, label, 11, color=color, weight="600"))
    return "\n".join(o)


def motor(cx, cy, r=30, label="M 3~"):
    return circle(cx, cy, r, CC, None, width=1.8) + note(cx, cy, label, 12, weight="600")


def first_speed_below(f, target, start, step=0.0005):
    """Walk down in speed from start until f(n) reaches target (stable side of a torque curve)."""
    n = start
    while n > 0 and f(n) < target:
        n -= step
    return n


# =====================================================================
# Lesson 1: starting
# =====================================================================

def fig_blocked_rotor():
    o = []
    panels = [(0, "(a) Running, slip 0.04", "R2'/s = 25 R2'", "large: it stands for the shaft load", False),
              (420, "(b) At the instant of start, slip 1", "R2'/s = R2'", "tiny: the load part is a short circuit", True)]
    for x0, title, rlab, rnote, start in panels:
        yt, yb = 80, 210
        o.append(note(x0 + 200, 26, title, 13, weight="600"))
        o.append(circle(x0 + 45, 145, 18, CC))
        o.append(path(f"M {x0 + 36} 145 q 4.5 -8 9 0 t 9 0", CC))
        o.append(cline(x0 + 45, yt, x0 + 45, 127)); o.append(cline(x0 + 45, 163, x0 + 45, yb))
        o.append(note(x0 + 16, 145, "V", 13, color=PURPLE, weight="600"))
        o.append(cline(x0 + 45, yt, x0 + 80, yt))
        o.append(resistor_h(x0 + 80, x0 + 125, yt, n=4)); o.append(note(x0 + 102, yt - 20, "R1", 12))
        o.append(cline(x0 + 125, yt, x0 + 140, yt))
        o.append(coil_h(x0 + 140, x0 + 190, yt, 3)); o.append(note(x0 + 165, yt - 20, "X1", 12))
        o.append(cline(x0 + 190, yt, x0 + 205, yt))
        o.append(coil_h(x0 + 205, x0 + 255, yt, 3)); o.append(note(x0 + 230, yt - 20, "X2'", 12))
        o.append(cline(x0 + 255, yt, x0 + 320, yt))
        if start:
            o.append(cline(x0 + 320, yt, x0 + 320, 130))
            o.append(resistor_v(x0 + 320, 130, 160, ORANGE, n=3))
            o.append(cline(x0 + 320, 160, x0 + 320, yb))
        else:
            o.append(cline(x0 + 320, yt, x0 + 320, 95))
            o.append(rbox(x0 + 305, 95, x0 + 335, 195, ORANGE, ORANGE, 0.15))
            o.append(cline(x0 + 320, 195, x0 + 320, yb))
        o.append(note(x0 + 343, 145, rlab, 12, anchor="start", color=ORANGE, weight="600"))
        o.append(cline(x0 + 45, yb, x0 + 320, yb))
        w = 5.0 if start else 1.8
        o.append(vec(x0 + 255, yt + 18, x0 + 300, yt + 18, BLUE, w, head=11 if start else 8))
        o.append(note(x0 + 200, yt + 40, "I about 6 × rated" if start else "I = rated", 12, color=BLUE, weight="600"))
        o.append(note(x0 + 200, 236, rnote, 12, color=ORANGE))
    o.append(note(420, 266, "At start only the small leakage impedances limit the current: a transformer with its secondary shorted.", 12))
    o.append(note(420, 285, "(Magnetising branch left out: it carries little current and does not change the story.)", 11, color=GRAY))
    write("em7-blocked-rotor", svg(840, 300, "\n".join(o)))


def fig_dol():
    o = []
    xs = [70, 110, 150]
    o.append(note(110, 18, "3-phase supply", 12, weight="600"))
    for k, x in enumerate(xs):
        o.append(note(x, 36, f"L{k + 1}", 12))
        o.append(cline(x, 46, x, 70))
        o.append(rbox(x - 5, 70, x + 5, 92, CC))
        o.append(cline(x, 92, x, 112))
        o.append(switch_v(x, 112, 140, BLUE))
        o.append(cline(x, 140, x, 160))
        o.append(resistor_v(x, 160, 190, RED, amp=4, n=3))
        o.append(cline(x, 190, x, 236))
    o.append(note(178, 81, "fuses", 11, anchor="start"))
    o.append(note(178, 126, "main contactor", 11, anchor="start", color=BLUE))
    o.append(note(178, 175, "overload relay", 11, anchor="start", color=RED))
    o.append(motor(110, 266, 32))
    o.append(note(110, 314, "full line voltage from the first instant", 12, color=PURPLE))
    X, Y, parts = axes(360, 60, 340, 200, 0, 10, 0, 7.5, "time", "line current (× rated)")
    o += parts

    def cur(t):
        if t < 6:
            return 6.2 - 0.04 * t * t
        return 1.0 + 3.76 * math.exp(-(t - 6) * 2.2)
    o.append(poly(curve(cur, 0, 10, X, Y, 200), BLUE, 2.4))
    o.append(cline(X(0), Y(1), X(10), Y(1), GRAY, 1, "4 3"))
    o.append(note(X(0) - 6, Y(1), "1", 12, anchor="end")); o.append(note(X(0) - 6, Y(6), "6", 12, anchor="end"))
    o.append(cline(X(0) - 3, Y(6), X(0) + 3, Y(6)))
    o.append(note(X(3), Y(6.8), "stays high while the rotor is slow", 12, color=BLUE))
    o.append(note(X(7.2), Y(3.6), "falls as speed", 12, color=BLUE, anchor="start"))
    o.append(note(X(7.2), Y(3.0), "comes up", 12, color=BLUE, anchor="start"))
    o.append(note(X(5), 300, "The current only falls when the motor gets near full speed.", 11, color=GRAY))
    write("em7-dol", svg(740, 325, "\n".join(o)))


def fig_star_delta():
    o = []
    o.append(note(410, 18, "Same motor, same line voltage V(L), same winding impedance Z at standstill", 12, weight="600"))
    cols = [BLUE, RED, GREEN]
    for (cx, cy, r, star, title, rows) in [
            (190, 172, 78, True, "(a) Start in STAR", ["winding voltage = V(L) / √3", "winding current = V(L) / (√3 Z)",
                                                       "line current = V(L) / (√3 Z)"]),
            (630, 180, 86, False, "(b) Run (or DOL) in DELTA", ["winding voltage = V(L)", "winding current = V(L) / Z",
                                                                "line current = √3 × V(L) / Z"])]:
        pts = [pol(cx, cy, r, a) for a in (90, 210, 330)]
        if star:
            for (px, py), c in zip(pts, cols):
                o.append(zig(cx, cy, px, py, c, 5, 7))
            o.append(dot(cx, cy, 4))
        else:
            for i, c in enumerate(cols):
                (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 3]
                o.append(zig(x1, y1, x2, y2, c, 6, 7))
        for (px, py), lab in zip(pts, "ABC"):
            o.append(circle(px, py, 4, CC))
            ang = math.degrees(math.atan2(cy - py, px - cx))
            ex, ey = pol(px, py, 34, ang)
            o.append(vec(ex, ey, *pol(px, py, 7, ang), BLUE, 1.8 if star else 3.4, head=7 if star else 10))
            lx, ly = pol(px, py, 48, ang)
            o.append(note(lx, ly, lab, 13, weight="600"))
        o.append(note(cx, 290, title, 13, weight="600"))
        o.append(lines(cx, 312, rows, 12, gap=17))
    o.append(vec(360, 172, 460, 172, CC, 2))
    o.append(note(410, 152, "switch over", 12)); o.append(note(410, 192, "near full speed", 12))
    o.append(rbox(250, 365, 570, 425, PURPLE, PURPLE, 0.08, r=6))
    o.append(note(410, 378, "line current, star ÷ delta: (1/√3) ÷ √3 = 1/3", 12, color=PURPLE, weight="600"))
    o.append(note(410, 395, "torque, star ÷ delta: (1/√3)² = 1/3", 12, color=PURPLE, weight="600"))
    o.append(note(410, 413, "blue arrows = line current (thick = big)", 11, color=BLUE))
    write("em7-star-delta", svg(820, 435, "\n".join(o)))


def fig_star_delta_circuit():
    o = []
    xs = [200, 330, 460]
    names = ["A", "B", "C"]
    cols = [BLUE, RED, GREEN]
    o.append(note(330, 14, "Star-delta starter: six winding ends brought out", 13, weight="600"))
    for k, x in enumerate(xs):
        o.append(note(x, 34, f"L{k + 1}", 12))
        o.append(cline(x, 42, x, 60))
        o.append(switch_v(x, 60, 86, CC))
        o.append(cline(x, 86, x, 132))
        o.append(dot(x, 112, 3))
        o.append(note(x - 12, 136, names[k] + "1", 11, anchor="end"))
        o.append(zig(x, 132, x, 210, cols[k], 5, 7))
        o.append(note(x - 12, 206, names[k] + "2", 11, anchor="end"))
        o.append(dot(x, 232, 3))
        o.append(cline(x, 210, x, 262))
        o.append(switch_v(x, 262, 286, ORANGE, "S"))
        o.append(cline(x, 286, x, 300, ORANGE))
    o.append(cline(xs[0], 300, xs[2], 300, ORANGE, 2.2))
    o.append(note(330, 318, "star contactor S (orange): joins A2, B2, C2 into a star point. Closed at start.", 12, color=ORANGE))
    o.append(note(150, 73, "main", 11, anchor="end", weight="600"))
    for k in range(2):
        xa, xb = xs[k], xs[k + 1]
        xm = xa + 60
        o.append(cline(xa, 232, xm, 232, PURPLE))
        o.append(cline(xm, 232, xm, 190, PURPLE))
        o.append(switch_v(xm, 166, 190, PURPLE, "D"))
        o.append(cline(xm, 166, xm, 112, PURPLE))
        o.append(cline(xm, 112, xb, 112, PURPLE))
    xc = xs[2]
    o.append(cline(xc, 232, xc + 60, 232, PURPLE))
    o.append(cline(xc + 60, 232, xc + 60, 190, PURPLE))
    o.append(switch_v(xc + 60, 166, 190, PURPLE, "D"))
    o.append(cline(xc + 60, 166, xc + 60, 100, PURPLE))
    o.append(cline(xc + 60, 100, 160, 100, PURPLE))
    o.append(cline(160, 100, 160, 112, PURPLE))
    o.append(cline(160, 112, xs[0], 112, PURPLE))
    o.append(note(330, 340, "delta contactor D (purple): joins A2 to B1, B2 to C1, C2 to A1. Closed for running.", 12, color=PURPLE))
    o.append(note(330, 360, "S and D are interlocked: never both closed, or the supply is short-circuited.", 12, color=RED))
    write("em7-star-delta-circuit", svg(660, 375, "\n".join(o)))


def fig_autotransformer():
    o = []
    o.append(note(350, 18, "Autotransformer starter (one phase shown; the other two are the same)", 13, weight="600"))
    o.append(note(40, 90, "supply V", 12, anchor="start", color=PURPLE, weight="600"))
    o.append(cline(40, 110, 240, 110))
    o.append(vec(90, 124, 150, 124, BLUE, 1.8, head=7))
    o.append(note(120, 142, "line current = x² I(DOL)", 12, color=BLUE, weight="600"))
    o.append(coil_v(240, 110, 270, 6, ORANGE))
    o.append(cline(240, 270, 240, 290)); o.append(cline(40, 290, 470, 290))
    o.append(note(40, 302, "neutral", 11, anchor="start"))
    o.append(note(226, 236, "auto-", 11, anchor="end", color=ORANGE)); o.append(note(226, 251, "transformer", 11, anchor="end", color=ORANGE))
    ytap = 270 - 0.6 * 160
    o.append(dot(240, ytap, 3.5, ORANGE))
    o.append(cline(240, ytap, 300, ytap))
    o.append(switch_h(300, 340, ytap, CC, "start"))
    o.append(cline(340, ytap, 400, ytap)); o.append(cline(400, ytap, 400, 200)); o.append(cline(400, 200, 440, 200))
    o.append(note(254, ytap + 18, "tap x", 12, anchor="start", color=ORANGE, weight="600"))
    o.append(vec(330, ytap + 14, 390, ytap + 14, BLUE, 2.8, head=8))
    o.append(note(330, ytap + 34, "motor current = x I(DOL)", 12, color=BLUE, weight="600"))
    o.append(cline(240, 110, 240, 60)); o.append(cline(240, 60, 300, 60)); o.append(switch_h(300, 340, 60, CC, "run"))
    o.append(cline(340, 60, 470, 60)); o.append(cline(470, 60, 470, 170))
    o.append(motor(470, 200, 30))
    o.append(note(470, 245, "motor voltage = x V", 12, color=PURPLE, weight="600"))
    o.append(cline(470, 230, 470, 235)); o.append(cline(470, 258, 470, 290))
    o.append(tbox(530, 70, 700, 170, ["Power in = power out", "(ideal autotransformer)", "V × I(line) = xV × xI(DOL)", "so I(line) = x² I(DOL)"],
                  PURPLE, PURPLE, 12, "600"))
    o.append(tbox(530, 190, 700, 250, ["Torque goes as V²", "so T = x² T(DOL)"], ORANGE, ORANGE, 12, "600"))
    write("em7-autotransformer", svg(720, 315, "\n".join(o)))


def fig_stator_reactor():
    o = []
    o.append(note(330, 18, "Stator resistance or reactance starter (one phase shown)", 13, weight="600"))
    o.append(note(40, 92, "supply V", 12, anchor="start", color=PURPLE, weight="600"))
    o.append(cline(40, 110, 170, 110))
    o.append(coil_h(170, 290, 110, 5, ORANGE))
    o.append(note(230, 136, "series reactor", 12, color=ORANGE, weight="600"))
    o.append(cline(290, 110, 440, 110))
    o.append(cline(150, 110, 150, 60)); o.append(cline(150, 60, 210, 60))
    o.append(switch_h(210, 250, 60, CC, "run: shorts it out")); o.append(cline(250, 60, 310, 60)); o.append(cline(310, 60, 310, 110))
    o.append(dot(150, 110, 3)); o.append(dot(310, 110, 3))
    o.append(vec(60, 126, 120, 126, BLUE, 2.4, head=8))
    o.append(note(90, 144, "line current", 12, color=BLUE, weight="600"))
    o.append(vec(340, 126, 400, 126, BLUE, 2.4, head=8))
    o.append(note(370, 144, "motor current", 12, color=BLUE, weight="600"))
    o.append(note(220, 172, "one series path: both are the SAME current = x I(DOL)", 12, color=BLUE))
    o.append(cline(440, 110, 440, 150))
    o.append(motor(440, 180, 30))
    o.append(note(480, 180, "motor voltage = x V", 12, anchor="start", color=PURPLE, weight="600"))
    o.append(cline(440, 210, 440, 240)); o.append(cline(40, 240, 440, 240))
    o.append(rbox(60, 262, 600, 318, RED, RED, 0.07, r=6))
    o.append(note(330, 278, "torque = x² T(DOL), line current = x I(DOL)", 12, color=RED, weight="600"))
    o.append(note(330, 300, "torque per line ampere = x² / x = x of DOL: the poorest of all starters", 12, color=RED, weight="600"))
    write("em7-stator-reactor", svg(660, 330, "\n".join(o)))


def fig_slipring_starter():
    o = []
    o.append(note(345, 16, "Rotor resistance starter: only a slip-ring (wound-rotor) motor lets us reach the rotor", 13, weight="600"))
    o.append(circle(140, 165, 70, CC, None, 1.8)); o.append(circle(140, 165, 42, CC, None, 1.4))
    o.append(note(140, 110, "stator", 11)); o.append(note(140, 165, "rotor", 11))
    for k, x in enumerate([110, 140, 170]):
        o.append(cline(x, 48, x, 98, BLUE))
        o.append(note(x, 38, f"L{k + 1}", 11, color=BLUE))
    o.append(cline(182, 165, 330, 165, CC, 3))
    for k, x in enumerate([240, 270, 300]):
        o.append(rbox(x - 5, 145, x + 5, 185, GRAY, GRAY, 0.3))
        yk = 125 - 22 * k
        o.append(cline(x, 145, x, yk, ORANGE))
        o.append(cline(x, yk, 440 + 60 * k, yk, ORANGE))
    o.append(note(270, 203, "slip rings and brushes", 11))
    rx = [440, 500, 560]
    for k, x in enumerate(rx):
        yk = 125 - 22 * k
        o.append(cline(x, yk, x, 130, ORANGE))
        o.append(resistor_v(x, 130, 250, RED, amp=6, n=7))
    o.append(note(500, 266, "three equal resistors, one per rotor phase", 11, color=RED))
    ys = 175
    o.append(cline(rx[0] - 14, ys, rx[2] + 14, ys, GREEN, 3))
    for x in rx:
        o.append(dot(x, ys, 4, GREEN))
    o.append(vec(rx[2] + 34, ys + 40, rx[2] + 34, 137, GREEN, 2, head=8))
    o.append(lines(rx[2] + 46, 150, ["ganged slider =", "star point; moves", "up as speed rises:", "less resistance"], 11, anchor="start", color=GREEN))
    o.append(note(345, 294, "Start: all resistance in. Full speed: resistance shorted out (brushes often lifted).", 12))
    write("em7-slipring-starter", svg(770, 310, "\n".join(o)))


def fig_rotor_start():
    o = []
    X, Y, parts = axes(80, 40, 540, 230, 0, 1.0, 0, 1.15, "speed N", "torque")
    o += parts
    sms = [1.0, 0.55, 0.3, 0.12]
    cols = [RED, ORANGE, PURPLE, BLUE]
    for sm, c in zip(sms, cols):
        o.append(poly(curve(lambda n, sm=sm: kloss(1 - n, sm), 0, 0.999, X, Y, 240), c, 2.0))
    o.append(cline(X(0), Y(1.0), X(1.0), Y(1.0), GRAY, 1, "4 3"))
    o.append(note(X(0) - 6, Y(1.0), "T(max)", 12, anchor="end"))
    o.append(note(X(1.0), Y(0) + 14, "Ns", 12))
    tlow = 0.62
    pts = [(X(0), Y(kloss(1.0, sms[0])))]
    n = 0.0
    for k, sm in enumerate(sms):
        while n < 0.999:
            if k + 1 < len(sms) and (1 - n) < sm and kloss(1 - n, sm) <= tlow:
                break
            if k + 1 == len(sms) and n >= 0.97:
                break
            n += 0.001
            pts.append((X(n), Y(kloss(1 - n, sm))))
        if k + 1 < len(sms):
            pts.append((X(n), Y(kloss(1 - n, sms[k + 1]))))
    o.append(poly(pts, GREEN, 5, None).replace('stroke="#1f9d55"', 'stroke="#1f9d55" stroke-opacity="0.45"'))
    o.append(note(X(0.02), Y(1.09), "red: all resistance in, T(max) right at start", 12, color=RED, weight="600", anchor="start"))
    o.append(note(X(0.98), Y(1.09), "blue: all cut out", 12, color=BLUE, weight="600", anchor="end"))
    o.append(note(X(0.42), Y(0.36), "thick green path: the torque the motor actually gives", 12, color=GREEN, weight="600"))
    o.append(note(X(0.42), Y(0.28), "as each step of resistance is cut out", 12, color=GREEN, weight="600"))
    o.append(note(X(0.42), Y(0.14), "every curve has the same peak; only the speed of the peak moves", 12, color=GRAY))
    write("em7-rotor-start", svg(700, 305, "\n".join(o)))


def fig_starter_compare():
    o = []
    o.append(note(350, 18, "Each method set to give 1/3 of DOL starting torque. How much line current does it draw?", 13, weight="600"))
    X0, Yb, H = 110, 260, 200
    o.append(cline(X0 - 20, Yb, 680, Yb))
    o.append(cline(X0 - 20, Yb, X0 - 20, Yb - H - 10))
    for v, lab in [(1, "1 (DOL)"), (1 / 3, "1/3"), (0.577, "0.58")]:
        o.append(cline(X0 - 24, Yb - v * H, X0 - 16, Yb - v * H))
        o.append(note(X0 - 28, Yb - v * H, lab, 11, anchor="end"))
        o.append(cline(X0 - 16, Yb - v * H, 680, Yb - v * H, GRAY, 0.8, "3 4"))
    groups = [("DOL (reference)", 1.0, 1.0), ("Star-delta", 1 / 3, 1 / 3), ("Autotransformer x = 0.58", 1 / 3, 1 / 3),
              ("Series reactor x = 0.58", 1 / 3, 0.577)]
    for k, (name, tq, il) in enumerate(groups):
        gx = X0 + 15 + k * 145
        o.append(rbox(gx, Yb - tq * H, gx + 40, Yb, ORANGE, ORANGE, 0.55, width=1.2))
        o.append(rbox(gx + 46, Yb - il * H, gx + 86, Yb, BLUE, BLUE, 0.55, width=1.2))
        o.append(note(gx + 43, Yb + 16, name, 11, weight="600"))
    o.append(rbox(110, 298, 130, 310, ORANGE, ORANGE, 0.55, width=1.2)); o.append(note(136, 304, "starting torque (× DOL)", 12, anchor="start"))
    o.append(rbox(350, 298, 370, 310, BLUE, BLUE, 0.55, width=1.2)); o.append(note(376, 304, "line current (× DOL)", 12, anchor="start"))
    o.append(note(360, 332, "Same torque, but the reactor starter draws 0.58 of DOL current instead of 0.33: worst torque per ampere.", 12, color=RED))
    write("em7-starter-compare", svg(720, 345, "\n".join(o)))


def fig_soft_starter():
    o = []
    o.append(note(170, 18, "(a) One phase of a soft starter", 13, weight="600"))
    y = 120
    o.append(note(30, y - 14, "supply", 12, anchor="start", color=PURPLE))
    o.append(cline(30, y, 110, y)); o.append(cline(110, y - 30, 110, y + 30))
    o.append(cline(230, y - 30, 230, y + 30))
    for yy, fwd in [(y - 30, True), (y + 30, False)]:
        if fwd:
            o.append(cline(110, yy, 150, yy)); o.append(cline(180, yy, 230, yy))
            o.append(polygon([(150, yy - 11), (150, yy + 11), (180, yy)], BLUE, BLUE, 0.4))
            o.append(cline(180, yy - 11, 180, yy + 11, BLUE, 2)); o.append(cline(178, yy + 8, 188, yy + 20, BLUE, 1.4))
        else:
            o.append(cline(110, yy, 160, yy)); o.append(cline(190, yy, 230, yy))
            o.append(polygon([(190, yy - 11), (190, yy + 11), (160, yy)], BLUE, BLUE, 0.4))
            o.append(cline(160, yy - 11, 160, yy + 11, BLUE, 2)); o.append(cline(162, yy - 8, 152, yy - 20, BLUE, 1.4))
    o.append(note(170, y + 58, "two thyristors back to back", 12, color=BLUE, weight="600"))
    o.append(cline(230, y, 282, y))
    o.append(motor(310, y, 28))
    o.append(cline(80, y, 80, 58)); o.append(cline(80, 58, 150, 58)); o.append(switch_h(150, 190, 58, CC)); o.append(cline(190, 58, 260, 58)); o.append(cline(260, 58, 260, y))
    o.append(dot(80, y, 3)); o.append(dot(260, y, 3))
    o.append(note(170, 36, "bypass contactor (closes at full speed)", 11))
    o.append(note(560, 18, "(b) Firing late cuts away part of each half-cycle", 13, weight="600"))
    X, Y, parts = axes(400, 50, 300, 120, 0, 2 * math.pi, -1.1, 1.1, "", "")
    o += parts
    alpha = 1.9
    o.append(poly(curve(math.sin, 0, 2 * math.pi, X, Y, 160), GRAY, 1.2, "4 3"))
    for a0 in (0, math.pi):
        pts = [(X(a0 + alpha), Y(0))] + curve(math.sin, a0 + alpha, a0 + math.pi, X, Y, 60)
        o.append(polygon(pts, PURPLE, PURPLE, 0.25, 2.2))
    o.append(cline(X(alpha), Y(-1.1), X(alpha), Y(1.1), RED, 1, "3 3"))
    o.append(note(X(alpha) + 4, Y(1.05), "fire at α", 11, anchor="start", color=RED))
    o.append(note(560, 192, "shaded = voltage reaching the motor (smaller rms)", 12, color=PURPLE))
    o.append(note(360, 228, "(c) The controller makes α smaller second by second: the motor voltage ramps up smoothly", 12, weight="600"))
    X2, Y2, parts2 = axes(120, 250, 480, 90, 0, 10, 0, 1.1, "time", "motor voltage")
    o += parts2
    o.append(poly([(X2(0), Y2(0.35)), (X2(6), Y2(1.0)), (X2(10), Y2(1.0))], PURPLE, 2.4))
    o.append(note(X2(0) - 6, Y2(0.35), "30 %", 11, anchor="end")); o.append(note(X2(0) - 6, Y2(1.0), "100 %", 11, anchor="end"))
    o.append(note(X2(7.8), Y2(0.84), "bypass closes", 11))
    write("em7-soft-starter", svg(730, 385, "\n".join(o)))


def fig_plugging():
    o = []
    X, Y, parts = axes(70, 40, 560, 230, 0, 2.0, -0.2, 1.15, "slip s", "torque")
    o += parts
    sm = 0.2
    o.append(poly(curve(lambda s: kloss(s, sm), 0.001, 1.0, X, Y, 200), BLUE, 2.4))
    o.append(poly(curve(lambda s: kloss(s, sm), 1.0, 2.0, X, Y, 200), RED, 2.4))
    for v, lab in [(1.0, "1 (standstill)"), (2.0, "2")]:
        o.append(cline(X(v), Y(0) - 3, X(v), Y(0) + 3)); o.append(note(X(v), Y(0) + 14, lab, 12))
    o.append(cline(X(1.0), Y(0), X(1.0), Y(1.1), GRAY, 1, "4 3"))
    o.append(note(X(0.5), Y(1.1), "motoring: slip 0 to 1", 12, color=BLUE, weight="600"))
    o.append(note(X(1.5), Y(1.1), "plugging: slip 1 to 2", 12, color=RED, weight="600"))
    s0 = 0.04
    o.append(dot(X(s0), Y(kloss(s0, sm)), 5, BLUE)); o.append(note(X(s0) + 8, Y(kloss(s0, sm)) - 6, "running", 11, anchor="start", color=BLUE))
    s1 = 1.96
    o.append(dot(X(s1), Y(kloss(s1, sm)), 5, RED)); o.append(note(X(s1) - 4, Y(kloss(s1, sm)) - 18, "just after swapping two lines", 11, anchor="end", color=RED))
    o.append(path(f"M {X(s0) + 6:.1f} {Y(kloss(s0, sm)) + 14:.1f} Q {X(1.0):.1f} {Y(-0.12):.1f} {X(s1) - 6:.1f} {Y(kloss(s1, sm)) + 10:.1f}", RED, 1.4, dash="5 4"))
    o.append(note(X(1.0), Y(-0.14), "slip jumps from about 0 to about 2", 12, color=RED))
    o.append(note(X(1.5), Y(0.58), "braking torque until the rotor stops (s = 1):", 11, color=RED))
    o.append(note(X(1.5), Y(0.50), "switch off there, or it runs backwards", 11, color=RED))
    write("em7-plugging", svg(700, 300, "\n".join(o)))


# =====================================================================
# Lesson 2: speed control
# =====================================================================

def fig_speed_handles():
    o = []
    o.append(tbox(250, 15, 470, 68, ["N = (120 f / P) × (1 − s)", "rotor speed in rpm"], PURPLE, PURPLE, 13, "600"))
    boxes = [(20, BLUE, "change f (frequency)", ["V/f drive (VFD)", "smooth, efficient", "cage motor"]),
             (255, GREEN, "change P (poles)", ["pole changing (cage)", "cascade (two motors)", "speed in steps"]),
             (490, ORANGE, "change s (slip)", ["stator voltage", "rotor resistance", "slip-power recovery"])]
    for x, c, head, rows in boxes:
        o.append(vec(360, 70, x + 105, 116, c, 2))
        o.append(tbox(x, 120, x + 210, 210, [head] + rows, c, c, 12, "600"))
    o.append(note(360, 232, "f and P move the synchronous speed Ns itself; s only decides how far the rotor falls below it.", 12))
    write("em7-speed-handles", svg(720, 245, "\n".join(o)))


def fig_saturation():
    o = []
    X, Y, parts = axes(80, 40, 440, 220, 0, 10, 0, 2.2, "magnetising current", "flux")
    o += parts

    def mag(i):
        return 1.8 * (1 - math.exp(-i / 1.9))
    o.append(poly(curve(mag, 0, 10, X, Y, 200), CC, 2.2))
    i1 = 1.8
    p1 = mag(i1)
    p2 = 1.5 * p1
    i2 = -1.9 * math.log(1 - p2 / 1.8)
    o.append(cline(X(i1), Y(0), X(i1), Y(p1), GREEN, 1, "4 3"))
    o.append(cline(X(0), Y(p2), X(i2), Y(p2), RED, 1, "4 3")); o.append(cline(X(i2), Y(0), X(i2), Y(p2), RED, 1, "4 3"))
    o.append(dot(X(i1), Y(p1), 6, GREEN))
    o.append(dot(X(i2), Y(p2), 6, RED))
    o.append(note(X(i1) + 12, Y(p1) + 14, "rated V and f: just below the knee", 12, anchor="start", color=GREEN, weight="600"))
    o.append(note(X(i2), Y(p2) - 18, "f lowered, V kept: 1.5 × flux, deep in saturation", 12, anchor="end", color=RED, weight="600"))
    o.append(note(X(i1), Y(0) + 14, "small", 11, color=GREEN)); o.append(note(X(i2), Y(0) + 14, "huge", 11, color=RED))
    o.append(note(300, 318, "Flux is set by V/f. A little more flux past the knee needs a lot more current: heating.", 12))
    write("em7-saturation", svg(600, 332, "\n".join(o)))


def fig_vf_family():
    o = []
    X, Y, parts = axes(70, 40, 560, 230, 0, 1.08, 0, 1.2, "speed N", "torque")
    o += parts
    cols = [TEAL, GREEN, ORANGE, BLUE]
    fr = [0.25, 0.5, 0.75, 1.0]
    sd = 0.12
    tl = 0.55
    for f, c in zip(fr, cols):
        sm = sd / f

        def T(n, f=f, sm=sm):
            return kloss(1 - n / f, sm)
        o.append(poly(curve(T, 0, f * 0.9995, X, Y, 300), c, 2.2))
        o.append(cline(X(f), Y(0) - 3, X(f), Y(0) + 3))
        n = first_speed_below(T, tl, f)
        o.append(dot(X(n), Y(tl), 4.5, c))
        o.append(cline(X(n), Y(tl) - 10, X(f), Y(tl) - 10, c, 2))
        o.append(cline(X(f), Y(tl) - 10, X(f), Y(0), c, 0.8, "2 3"))
    for f, lab in zip(fr, ["f/4", "f/2", "3f/4", "rated f"]):
        o.append(note(X(f), Y(0) + 14, lab, 12))
    o.append(cline(X(0), Y(tl), X(1.04), Y(tl), RED, 1.4, "6 4"))
    o.append(note(X(0.5), Y(1.13) + 18, "red dashed line = a constant load torque; dots = where the motor settles", 11, color=RED))
    o.append(cline(X(0), Y(1.0), X(1.04), Y(1.0), GRAY, 1, "4 3"))
    o.append(note(X(0) - 6, Y(1.0), "T(max)", 12, anchor="end"))
    o.append(note(X(0.5), Y(1.13) - 6, "V/f constant: every curve has the same peak and shape, just shifted", 12, weight="600"))
    o.append(note(X(0.52), Y(0.25), "the short bars above the dots are all the same length:", 12))
    o.append(note(X(0.52), Y(0.17), "same torque needs the same slip speed (Ns − N) at every frequency", 12))
    write("em7-vf-family", svg(700, 310, "\n".join(o)))


def fig_vf_regions():
    o = []
    X, Y, parts = axes(80, 60, 540, 220, 0, 2.1, 0, 1.3, "", "")
    o += parts
    o.append(note(X(1.05), Y(0) + 32, "speed (frequency) ÷ base", 12))
    o.append(cline(X(1.0), Y(0), X(1.0), Y(1.28), GRAY, 1, "4 3"))
    o.append(note(X(1.0), Y(0) + 14, "1 (base)", 12)); o.append(note(X(2.0), Y(0) + 14, "2", 12))
    o.append(cline(X(2.0), Y(0) - 3, X(2.0), Y(0) + 3))
    o.append(note(X(0) - 6, Y(1.0), "rated", 12, anchor="end"))
    o.append(cline(X(0) - 3, Y(1.0), X(0) + 3, Y(1.0)))
    o.append(poly([(X(0), Y(1.0)), (X(1.0), Y(1.0))] + curve(lambda f: 1 / f, 1.0, 2.0, X, Y, 60), ORANGE, 5).replace(
        'stroke="#d9822b"', 'stroke="#d9822b" stroke-opacity="0.5"'))
    o.append(poly([(X(0), Y(1.0)), (X(1.0), Y(1.0))] + curve(lambda f: 1 / f, 1.0, 2.0, X, Y, 60), GREEN, 1.8, "3 3"))
    o.append(poly([(X(0), Y(0.0)), (X(1.0), Y(1.0)), (X(2.0), Y(1.0))], BLUE, 5).replace(
        'stroke="#2f6bff"', 'stroke="#2f6bff" stroke-opacity="0.45"'))
    o.append(poly([(X(0), Y(0.0)), (X(1.0), Y(1.0)), (X(2.0), Y(1.0))], PURPLE, 1.8, "7 4"))
    o.append(note(X(0.5), Y(1.24), "CONSTANT TORQUE region", 12, weight="600"))
    o.append(note(X(0.5), Y(1.14), "V and f raised together", 11))
    o.append(note(X(1.55), Y(1.24), "CONSTANT POWER region", 12, weight="600"))
    o.append(note(X(1.55), Y(1.14), "V stuck at rated, f raised", 11))
    lx, ly = 655, 100
    for k, (c, w, dash, op, lab) in enumerate([(ORANGE, 5, None, 0.5, "torque at rated current"), (GREEN, 1.8, "3 3", 1, "flux, set by V/f"),
                                               (BLUE, 5, None, 0.45, "power = torque × speed"), (PURPLE, 1.8, "7 4", 1, "voltage V")]):
        o.append(cline(lx, ly + 24 * k, lx + 30, ly + 24 * k, c, w, dash).replace("/>", f' stroke-opacity="{op}"/>'))
        o.append(note(lx + 38, ly + 24 * k, lab, 12, anchor="start", color=c, weight="600"))
    o.append(note(X(1.62), Y(0.36), "torque and flux fall as 1/f", 11, color=ORANGE, weight="600"))
    o.append(note(X(0.56), Y(0.42), "power and V rise", 11, color=BLUE, anchor="start", weight="600"))
    o.append(note(X(0.56), Y(0.34), "in step with speed", 11, color=BLUE, anchor="start", weight="600"))
    write("em7-vf-regions", svg(860, 330, "\n".join(o)))


def fig_low_f_boost():
    o = []
    X, Y, parts = axes(80, 40, 460, 210, 0, 1.25, 0, 1.15, "f ÷ rated", "V ÷ rated")
    o += parts
    o.append(cline(X(0), Y(0), X(1.0), Y(1.0), GRAY, 1.6, "6 4"))
    o.append(poly([(X(0), Y(0.12)), (X(0.25), Y(0.32)), (X(1.0), Y(1.0)), (X(1.22), Y(1.0))], PURPLE, 2.6))
    o.append(note(X(0.6), Y(0.42), "pure V/f line", 12, color=GRAY, anchor="start"))
    o.append(note(X(0.04), Y(0.22), "boost", 12, color=PURPLE, anchor="start", weight="600"))
    o.append(vec(X(0.02), Y(0.0), X(0.02), Y(0.12), RED, 1.6, head=6))
    o.append(note(X(0.55), Y(0.85), "the drive's real V-f setting", 12, color=PURPLE, weight="600", anchor="end"))
    o.append(cline(X(1.0), Y(0), X(1.0), Y(1.0), GRAY, 1, "3 3"))
    o.append(note(X(1.0), Y(0) + 14, "1", 12))
    o.append(note(310, 305, "At low f, V is small but the stator drop I1·R1 is not: extra volts make up for it.", 12))
    write("em7-low-f-boost", svg(620, 318, "\n".join(o)))


def fig_voltage_control():
    o = []
    X, Y, parts = axes(70, 40, 560, 240, 0, 1.0, 0, 1.15, "speed N", "torque")
    o += parts
    sm = 0.3
    for v, c, lab, nx in [(1.0, BLUE, "full V", 0.4), (0.8, PURPLE, "0.8 V", 0.4), (0.6, TEAL, "0.6 V", 0.4)]:
        o.append(poly(curve(lambda n, v=v: v * v * kloss(1 - n, sm), 0, 0.999, X, Y, 240), c, 2.2))
        o.append(note(X(nx), Y(v * v * kloss(1 - nx, sm)) - 12, lab, 12, color=c, weight="600"))
    o.append(poly(curve(lambda n: 0.85 * n * n, 0, 1.0, X, Y, 100), GREEN, 2, "6 4"))
    o.append(note(X(0.22), Y(0.13), "fan load: torque grows as speed²", 12, color=GREEN, weight="600"))
    o.append(cline(X(0), Y(0.5), X(1.0), Y(0.5), RED, 2, "6 4"))
    o.append(note(X(1.0) + 8, Y(0.5) - 8, "constant-", 12, color=RED, weight="600", anchor="start"))
    o.append(note(X(1.0) + 8, Y(0.5) + 8, "torque load", 12, color=RED, weight="600", anchor="start"))
    for v, c in [(1.0, BLUE), (0.8, PURPLE), (0.6, TEAL)]:
        n = first_speed_below(lambda n, v=v: v * v * kloss(1 - n, sm) - 0.85 * n * n, 0, 0.999)
        o.append(dot(X(n), Y(0.85 * n * n), 5, GREEN))
    o.append(note(X(0.99), Y(1.12), "fan: three well-spread speeds (green dots)", 12, color=GREEN, anchor="end", weight="600"))
    o.append(note(X(0.99), Y(1.05), "constant torque: the 0.6 V peak is below the red line: it stalls", 12, color=RED, anchor="end", weight="600"))
    o.append(note(X(1.0), Y(0) + 14, "Ns", 12))
    write("em7-voltage-control", svg(740, 322, "\n".join(o)))


def fig_rotor_resistance_speed():
    o = []
    X, Y, parts = axes(70, 40, 430, 230, 0, 1.0, 0, 1.15, "speed N", "torque")
    o += parts
    tl = 0.5
    for sm, c, lab in [(0.1, BLUE, "R2"), (0.2, PURPLE, "2 R2"), (0.4, ORANGE, "4 R2")]:
        o.append(poly(curve(lambda n, sm=sm: kloss(1 - n, sm), 0, 0.999, X, Y, 240), c, 2.2))
        n = first_speed_below(lambda n, sm=sm: kloss(1 - n, sm), tl, 0.999)
        o.append(dot(X(n), Y(tl), 5, c))
        o.append(cline(X(n), Y(tl), X(n), Y(0), c, 1, "3 3"))
        o.append(note(X(1 - sm), Y(1.0) - 12, lab, 12, color=c, weight="600"))
    o.append(cline(X(0), Y(tl), X(1.0), Y(tl), RED, 1.8, "6 4"))
    o.append(note(X(0.02), Y(tl) - 10, "load torque", 12, color=RED, anchor="start"))
    o.append(note(X(1.0), Y(0) + 14, "Ns", 12))
    o.append(note(X(0.4), Y(0.2), "double R2: double the slip", 12, weight="600"))
    o.append(note(X(0.4), Y(0.12), "at the same torque", 12, weight="600"))
    bx = 590
    o.append(note(bx + 62, 34, "Where the air-gap power Pg goes", 12, weight="600"))
    for k, s in enumerate([0.05, 0.5]):
        x0 = bx + k * 80
        H = 200
        o.append(rbox(x0, 60, x0 + 45, 60 + (1 - s) * H, GREEN, GREEN, 0.5, width=1.2))
        o.append(rbox(x0, 60 + (1 - s) * H, x0 + 45, 60 + H, RED, RED, 0.5, width=1.2))
        o.append(note(x0 + 22, 274, f"s = {s}", 12, weight="600"))
    o.append(note(bx + 62, 296, "green: shaft, (1 − s) Pg", 11, color=GREEN, weight="600"))
    o.append(note(bx + 62, 312, "red: heat in rotor circuit, s Pg", 11, color=RED, weight="600"))
    write("em7-rotor-resistance-speed", svg(750, 325, "\n".join(o)))


def fig_slip_power():
    o = []
    o.append(note(380, 16, "Static Kramer drive: the slip power goes back to the supply instead of into resistors", 13, weight="600"))
    o.append(cline(30, 50, 720, 50, PURPLE, 3)); o.append(note(200, 38, "3-phase supply bus", 12, anchor="start", color=PURPLE, weight="600"))
    o.append(cline(90, 50, 90, 100, PURPLE, 2))
    o.append(circle(90, 140, 40, CC, None, 1.8)); o.append(note(90, 134, "slip-ring", 11)); o.append(note(90, 148, "motor", 11))
    o.append(vec(70, 58, 70, 96, BLUE, 2, head=7)); o.append(note(62, 78, "Pg", 12, anchor="end", color=BLUE, weight="600"))
    o.append(cline(90, 180, 90, 222, CC, 3)); o.append(note(98, 214, "shaft: (1 − s) Pg", 12, anchor="start", color=GREEN, weight="600"))
    o.append(cline(130, 140, 200, 140, ORANGE, 2)); o.append(note(165, 128, "slip rings", 11, color=ORANGE))
    o.append(vec(140, 156, 195, 156, ORANGE, 2, head=7)); o.append(note(168, 172, "s Pg", 12, color=ORANGE, weight="600"))
    o.append(tbox(200, 115, 320, 165, ["diode", "rectifier"], ORANGE, ORANGE, 12, "600"))
    o.append(cline(320, 140, 360, 140, ORANGE, 2)); o.append(coil_h(360, 420, 140, 3, ORANGE)); o.append(cline(420, 140, 450, 140, ORANGE, 2))
    o.append(note(390, 118, "DC link", 11, color=ORANGE))
    o.append(tbox(450, 115, 570, 165, ["thyristor", "inverter"], ORANGE, ORANGE, 12, "600"))
    o.append(cline(570, 140, 620, 140, ORANGE, 2))
    o.append(tbox(620, 115, 700, 165, ["trans-", "former"], ORANGE, ORANGE, 12, "600"))
    o.append(cline(660, 115, 660, 50, ORANGE, 2)); o.append(vec(680, 108, 680, 60, ORANGE, 2, head=7))
    o.append(note(688, 86, "back", 11, anchor="start", color=ORANGE))
    o.append(note(450, 192, "Power flows one way only (rotor to supply), so speed can only go BELOW Ns.", 12))
    o.append(rbox(200, 220, 720, 268, TEAL, TEAL, 0.08, r=6))
    o.append(note(460, 236, "Static Scherbius drive: a two-way converter in place of rectifier + inverter.", 12, color=TEAL, weight="600"))
    o.append(note(460, 254, "Power can also flow into the rotor: speed above or below Ns (as in a wind-turbine DFIG).", 12, color=TEAL))
    write("em7-slip-power", svg(740, 280, "\n".join(o)))


def fig_pole_change():
    o = []
    o.append(note(380, 16, "Consequent-pole idea: reverse the current in half the coils of each phase", 13, weight="600"))
    for k, (title, dirs) in enumerate([("(a) Coil currents opposite: N, S", ["N", "S"]),
                                       ("(b) Coil currents the same way: N, N", ["N", "N"])]):
        x0 = 30 + k * 380
        o.append(note(x0 + 160, 44, title, 12, weight="600"))
        o.append(rbox(x0, 150, x0 + 320, 166, GRAY, GRAY, 0.2, width=1))
        o.append(note(x0 + 160, 182, "air gap, opened out flat", 11, color=GRAY))
        for j, pole in enumerate(dirs):
            cx = x0 + 80 + j * 160
            c = RED if pole == "N" else BLUE
            o.append(rbox(cx - 30, 72, cx + 30, 140, c, c, 0.12, r=4))
            o.append(note(cx, 88, "coil " + str(j + 1), 11))
            o.append(note(cx, 116, pole, 18, color=c, weight="700"))
            if pole == "N":
                o.append(vec(cx, 150, cx, 132, c, 2.2, head=8))
            else:
                o.append(vec(cx, 132, cx, 150, c, 2.2, head=8))
        if dirs == ["N", "N"]:
            for cx in (x0 + 160,):
                o.append(note(cx, 104, "S", 18, color=BLUE, weight="700"))
                o.append(note(cx, 124, "consequent", 10, color=BLUE))
                o.append(vec(cx, 130, cx, 148, BLUE, 1.6, head=6))
            o.append(note(x0 + 12, 110, "S", 14, color=BLUE, weight="700"))
            o.append(note(x0 + 308, 110, "S", 14, color=BLUE, weight="700"))
            o.append(note(x0 + 160, 206, "the flux of two N poles must come back somewhere:", 11))
            o.append(note(x0 + 160, 222, "S poles form in the gaps. Twice the poles, half the speed.", 11))
        else:
            o.append(note(x0 + 160, 206, "one N and one S per coil pair: P poles", 11))
            o.append(note(x0 + 160, 222, "Ns = 120f / P", 11))
    o.append(note(380, 250, "Example: 50 Hz, 4 poles → 8 poles: Ns from 1500 rpm to 750 rpm (2 : 1). A cage rotor follows any pole number.", 12, color=PURPLE))
    write("em7-pole-change", svg(760, 265, "\n".join(o)))


def fig_cascade():
    o = []
    o.append(note(350, 16, "Cascade (concatenation): two slip-ring motors on one shaft", 13, weight="600"))
    o.append(note(60, 44, "supply f", 12, color=PURPLE, weight="600"))
    o.append(cline(60, 54, 60, 140, PURPLE, 2)); o.append(cline(60, 140, 100, 140, PURPLE, 2))
    o.append(circle(150, 140, 50, CC, None, 1.8)); o.append(note(150, 132, "motor 1", 12, weight="600")); o.append(note(150, 148, "P1 poles", 11))
    o.append(circle(480, 140, 50, CC, None, 1.8)); o.append(note(480, 132, "motor 2", 12, weight="600")); o.append(note(480, 148, "P2 poles", 11))
    o.append(cline(150, 190, 150, 215, CC)); o.append(cline(480, 190, 480, 215, CC))
    o.append(cline(120, 215, 640, 215, CC, 4)); o.append(note(600, 230, "common shaft: one speed N", 11))
    o.append(cline(200, 140, 255, 140, ORANGE, 2)); o.append(rbox(255, 128, 270, 152, GRAY, GRAY, 0.3))
    o.append(cline(270, 140, 430, 140, ORANGE, 2))
    o.append(vec(300, 126, 400, 126, ORANGE, 2, head=8))
    o.append(note(350, 108, "rotor 1 output at frequency s1·f", 12, color=ORANGE, weight="600"))
    o.append(note(350, 158, "feeds the stator of motor 2", 11, color=ORANGE))
    o.append(cline(530, 140, 600, 140, CC)); o.append(resistor_v(600, 140, 190, RED, n=4))
    o.append(note(612, 160, "rotor 2: starting", 11, anchor="start", color=RED)); o.append(note(612, 175, "resistance", 11, anchor="start", color=RED))
    o.append(note(350, 258, "Motor 2's field turns at 120·s1·f / P2 rpm. At no load the shaft runs at that speed.", 12))
    o.append(note(350, 278, "Solving gives N = 120 f / (P1 + P2): as if one motor had P1 + P2 poles.", 12, color=PURPLE, weight="600"))
    write("em7-cascade", svg(730, 292, "\n".join(o)))


FIGS = {
    "em7-blocked-rotor": fig_blocked_rotor,
    "em7-dol": fig_dol,
    "em7-star-delta": fig_star_delta,
    "em7-star-delta-circuit": fig_star_delta_circuit,
    "em7-autotransformer": fig_autotransformer,
    "em7-stator-reactor": fig_stator_reactor,
    "em7-slipring-starter": fig_slipring_starter,
    "em7-rotor-start": fig_rotor_start,
    "em7-starter-compare": fig_starter_compare,
    "em7-soft-starter": fig_soft_starter,
    "em7-plugging": fig_plugging,
    "em7-speed-handles": fig_speed_handles,
    "em7-saturation": fig_saturation,
    "em7-vf-family": fig_vf_family,
    "em7-vf-regions": fig_vf_regions,
    "em7-low-f-boost": fig_low_f_boost,
    "em7-voltage-control": fig_voltage_control,
    "em7-rotor-resistance-speed": fig_rotor_resistance_speed,
    "em7-slip-power": fig_slip_power,
    "em7-pole-change": fig_pole_change,
    "em7-cascade": fig_cascade,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
