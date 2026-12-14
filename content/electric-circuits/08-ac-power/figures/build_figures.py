"""Concept figures for Electric Circuits Ch 8 (AC power).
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


def fig_power():
    o = []
    x0, y0, P, Qv = 80, 210, 260, 150
    o.append(f'<polygon points="{x0},{y0} {x0 + P},{y0} {x0 + P},{y0 - Qv}" stroke="currentColor" fill="{GREEN}" fill-opacity="0.08" stroke-width="2"/>')
    o.append(ctext(x0 + P / 2, y0 + 18, "P = VI cos φ (W): real work done", "currentColor", 12, italic=False))
    o.append(ctext(x0 + P + 10, y0 - Qv / 2 - 10, "Q = VI sin φ (VAR)", "currentColor", 12, italic=False, anchor="start"))
    o.append(ctext(x0 + P + 10, y0 - Qv / 2 + 8, "goes back and forth", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(x0 + P / 2 - 24, y0 - Qv / 2 - 22, "S = VI (VA)", BLUE, 13, italic=False, anchor="end"))
    a = math.atan2(Qv, P)
    o.append(f'<path d="M{x0 + 50},{y0} A50,50 0 0,0 {x0 + 50 * math.cos(a):.1f},{y0 - 50 * math.sin(a):.1f}" {L}/>')
    o.append(ctext(x0 + 60, y0 - 14, "φ", "currentColor", 14, anchor="start"))
    o.append(ctext(560, 70, "S² = P² + Q²", "currentColor", 13, italic=False))
    o.append(ctext(560, 94, "power factor = cos φ = P / S", "currentColor", 12, italic=False))
    o.append(ctext(560, 118, "inductive load: Q > 0 (lagging)", "currentColor", 12, italic=False))
    o.append(ctext(560, 142, "a capacitor supplies Q and", "currentColor", 12, italic=False))
    o.append(ctext(560, 160, "shrinks the triangle's height", "currentColor", 12, italic=False))
    write("ec8-power", svg(680, 240, "\n".join(o)))


# ---------------------------------------------------------------- new concept figures (Dec 2026 rewrite)
import figkit as fk  # noqa: E402

GRAY = fk.GRAY
TEAL = fk.TEAL
D2R = math.pi / 180


def shade(f, a, b, X, Y, color, positive=True, op=0.22, n=240):
    """Shade the area between f and the time axis where f > 0 (positive=True) or f < 0."""
    pts = [(X(a), Y(0))]
    for k in range(n + 1):
        x = a + (b - a) * k / n
        v = f(x)
        v = max(v, 0) if positive else min(v, 0)
        pts.append((X(x), Y(v)))
    pts.append((X(b), Y(0)))
    return fk.polygon(pts, color="none", fill=color, op=op, width=0)


def deg_ticks(X, Y, vals, y=None):
    o = []
    for v in vals:
        yy = Y(0) if y is None else y
        o.append(fk.cline(X(v), yy - 3, X(v), yy + 3, CC, 1.1))
        o.append(fk.note(X(v), yy + 13, f"{v}°", 11))
    return "\n".join(o)


CC = "currentColor"


def battery_v(x, y):
    """A DC cell drawn across a vertical wire, centred at (x, y): long plate on top (+)."""
    return (fk.cline(x - 12, y - 4, x + 12, y - 4, CC, 2) + fk.cline(x - 6, y + 4, x + 6, y + 4, CC, 3))


def fig_rms_sine():
    o = []
    # left: the equal-heating idea, two loops
    for k, (x0, lab, src) in enumerate([(30, "DC: steady V", "dc"), (235, "AC: v = Vm sin ωt", "ac")]):
        top, bot, right = 70, 170, x0 + 110
        o.append(fk.cline(x0, top, right, top))
        o.append(fk.cline(x0, bot, right, bot))
        o.append(fk.cline(x0, top, x0, 103) + fk.cline(x0, 137, x0, bot) if src == "ac" else
                 fk.cline(x0, top, x0, 116) + fk.cline(x0, 124, x0, bot))
        if src == "ac":
            o.append(fk.source(x0, 120, 17))
        else:
            o.append(battery_v(x0, 120))
            o.append(fk.note(x0 - 16, 108, "+", 12))
        o.append(fk.cline(right, top, right, 95) + fk.resistor_v(right, 95, 145) + fk.cline(right, 145, right, bot))
        o.append(fk.note(right + 14, 120, "R", 13, anchor="start"))
        # heat wiggles
        for j in range(3):
            xx = right + 30 + 9 * j
            o.append(fk.path(f"M {xx} 140 q 5 -7 0 -14 q -5 -7 0 -14", ORANGE, 1.4))
        o.append(fk.note((x0 + right) / 2 + 10, 192, lab, 12, color=BLUE if src == "dc" else RED))
    o.append(fk.note(195, 222, "same R, same time, same heat", 12, weight="bold"))
    o.append(fk.note(195, 240, "then the steady V is the RMS value of v", 12))
    # right: v and v^2 over one cycle
    X, Y, parts = fk.axes(440, 40, 300, 170, 0, 360, -1.15, 1.15, "ωt", "")
    o += parts
    f_v = lambda d: math.sin(d * D2R)  # noqa: E731
    f_v2 = lambda d: math.sin(d * D2R) ** 2  # noqa: E731
    o.append(shade(f_v2, 0, 360, X, Y, RED, True, 0.18))
    o.append(fk.poly(fk.curve(f_v, 0, 360, X, Y), BLUE, 2))
    o.append(fk.poly(fk.curve(f_v2, 0, 360, X, Y), RED, 2))
    o.append(fk.cline(X(0), Y(0.5), X(360), Y(0.5), PURPLE, 1.6, "6 4"))
    o.append(fk.note(X(360) + 4, Y(0.5), "Vm²/2", 12, anchor="start", color=PURPLE))
    o.append(fk.note(X(360) + 4, Y(0.5) + 15, "(mean of v²)", 11, anchor="start", color=PURPLE))
    o.append(fk.note(X(250), Y(-0.6) - 2, "v", 13, color=BLUE, italic=True))
    o.append(fk.note(X(118), Y(1.02) - 10, "v²: never negative", 12, color=RED))
    o.append(fk.note(X(0) - 8, Y(1), "Vm²", 11, anchor="end"))
    o.append(fk.cline(X(0) - 3, Y(1), X(0) + 3, Y(1), CC, 1.1))
    o.append(deg_ticks(X, Y, [90, 180, 270]))
    o.append(fk.note(X(180), 238, "the humps above the dashed line exactly fill the dips below it", 11))
    write("ec8-rms-sine", svg(840, 252, "\n".join(o)))


def fig_rms_waves():
    o = []
    W, H = 245, 150
    specs = [
        ("sine", lambda x: math.sin(2 * math.pi * x), 1 / math.sqrt(2), "RMS = Vm/√2 = 0.707 Vm"),
        ("square", lambda x: 1.0 if (x % 1) < 0.5 else -1.0, 1.0, "RMS = Vm"),
        ("triangle", lambda x: (4 * (x % 1) - 1) if (x % 1) < 0.5 else (3 - 4 * (x % 1)), 1 / math.sqrt(3),
         "RMS = Vm/√3 = 0.577 Vm"),
        ("sawtooth", lambda x: 2 * (x % 1) - 1, 1 / math.sqrt(3), "RMS = Vm/√3 (same as triangle)"),
        ("half-wave rectified", lambda x: max(math.sin(2 * math.pi * x), 0), 0.5, "RMS = Vm/2"),
        ("pulse, on for fraction D", lambda x: 1.0 if (x % 1) < 0.3 else 0.0, math.sqrt(0.3), "RMS = Vm √D"),
    ]
    for k, (name, f, rms, lab) in enumerate(specs):
        r, c = divmod(k, 3)
        ox, oy = 20 + c * W, 30 + r * H
        X, Y, parts = fk.axes(ox + 12, oy, W - 60, 80, 0, 2, -1.1, 1.1, "", "")
        o += parts
        pts = []
        n = 400
        for j in range(n + 1):
            x = 2 * j / n
            pts.append((X(x), Y(f(x))))
        o.append(fk.poly(pts, BLUE, 2))
        o.append(fk.cline(X(0), Y(rms), X(2), Y(rms), PURPLE, 1.5, "6 4"))
        o.append(fk.note(X(0) - 4, Y(1), "Vm", 11, anchor="end"))
        o.append(fk.note(ox + (W - 40) / 2, oy - 14, name, 12, weight="bold"))
        o.append(fk.note(ox + (W - 40) / 2, oy + 98, lab, 11, color=PURPLE))
    write("ec8-rms-waves", svg(760, 300, "\n".join(o)))


def fig_inst_power():
    o = []
    phi = 50
    X, Y, parts = fk.axes(60, 30, 560, 230, 0, 360, -1.15, 1.6, "ωt", "")
    o += parts
    f_v = lambda d: math.cos(d * D2R)  # noqa: E731
    f_i = lambda d: 0.8 * math.cos((d - phi) * D2R)  # noqa: E731
    sc = 1.6
    f_p = lambda d: sc * f_v(d) * f_i(d)  # noqa: E731
    Pavg = sc * 0.4 * math.cos(phi * D2R)
    o.append(shade(f_p, 0, 360, X, Y, GREEN, True, 0.18))
    o.append(shade(f_p, 0, 360, X, Y, RED, False, 0.35))
    o.append(fk.poly(fk.curve(f_v, 0, 360, X, Y), BLUE, 1.6))
    o.append(fk.poly(fk.curve(f_i, 0, 360, X, Y), RED, 1.6))
    o.append(fk.poly(fk.curve(f_p, 0, 360, X, Y, 300), PURPLE, 2.6))
    o.append(fk.cline(X(0), Y(Pavg), X(360), Y(Pavg), CC, 1.4, "6 4"))
    o.append(fk.note(X(360) + 6, Y(Pavg), "P (average)", 12, anchor="start", weight="bold"))
    xm = 205
    pk = Pavg + sc * 0.4
    o.append(fk.vec(X(xm), Y(Pavg), X(xm), Y(pk), ORANGE, 1.8, head=7))
    o.append(fk.note(X(xm) + 10, Y(1.5), "ripple of size VI about P,", 11, anchor="start", color=ORANGE))
    o.append(fk.note(X(xm) + 10, Y(1.5) + 14, "at twice the frequency of v", 11, anchor="start", color=ORANGE))
    o.append(fk.note(X(168), Y(-1.1), "v", 13, color=BLUE, italic=True))
    o.append(fk.note(X(268), Y(-0.98), "i (lags v by φ)", 12, color=RED))
    o.append(fk.note(X(25), Y(1.38), "p = v i", 13, color=PURPLE, weight="bold"))
    o.append(fk.note(X(80), Y(-0.28), "p < 0: energy", 11, color=RED, anchor="end"))
    o.append(fk.note(X(80), Y(-0.28) + 13, "goes back →", 11, color=RED, anchor="end"))
    o.append(deg_ticks(X, Y, [90, 180, 270]))
    o.append(fk.note(340, 288, "green area (energy in) is larger than red area (energy back): the difference is the work done", 11))
    write("ec8-inst-power", svg(700, 302, "\n".join(o)))


def fig_rlc_power():
    o = []
    cases = [("pure R: i in step with v", 0, "average = VI = I²R", GREEN),
             ("pure L: i lags v by 90°", 90, "average = 0", RED),
             ("pure C: i leads v by 90°", -90, "average = 0", RED)]
    W = 250
    for k, (title, phi, lab, col) in enumerate(cases):
        ox = 25 + k * W
        X, Y, parts = fk.axes(ox, 40, W - 60, 130, 0, 360, -1.1, 1.6, "ωt" if k == 2 else "", "")
        o += parts
        f_v = lambda d: math.cos(d * D2R)  # noqa: E731
        f_i = (lambda ph: (lambda d: 0.75 * math.cos((d - ph) * D2R)))(phi)
        f_p = (lambda fi: (lambda d: 2 * f_v(d) * fi(d)))(f_i)
        o.append(shade(f_p, 0, 360, X, Y, GREEN, True, 0.2))
        o.append(shade(f_p, 0, 360, X, Y, RED, False, 0.3))
        o.append(fk.poly(fk.curve(f_v, 0, 360, X, Y), BLUE, 1.3))
        o.append(fk.poly(fk.curve(f_i, 0, 360, X, Y), RED, 1.3))
        o.append(fk.poly(fk.curve(f_p, 0, 360, X, Y, 300), PURPLE, 2.3))
        pav = 2 * 0.375 * math.cos(phi * D2R)
        o.append(fk.cline(X(0), Y(pav), X(360), Y(pav), CC, 1.2, "5 4"))
        o.append(fk.note(ox + (W - 60) / 2, 22, title, 12, weight="bold"))
        o.append(fk.note(ox + (W - 60) / 2, 192, lab, 12, color=col))
    o.append(fk.note(390, 214, "blue v, red i, purple p = v i (green: energy into the element, red: energy back to the source)", 11))
    write("ec8-rlc-power", svg(780, 228, "\n".join(o)))


def fig_slosh():
    o = []
    X, Y, parts = fk.axes(60, 30, 520, 240, 0, 360, -1.15, 1.5, "ωt", "")
    o += parts
    f_i = lambda d: math.cos(d * D2R)  # noqa: E731
    f_w = lambda d: math.cos(d * D2R) ** 2  # noqa: E731   stored energy (scaled)
    f_pl = lambda d: -math.sin(2 * d * D2R)  # noqa: E731  power into the coil (scaled)
    f_pc = lambda d: math.sin(2 * d * D2R)  # noqa: E731   power into a capacitor on the same voltage
    o.append(shade(f_w, 0, 360, X, Y, GREEN, True, 0.15))
    o.append(fk.poly(fk.curve(f_w, 0, 360, X, Y), GREEN, 1.8))
    o.append(fk.poly(fk.curve(f_i, 0, 360, X, Y), RED, 1.4, "4 3"))
    o.append(fk.poly(fk.curve(f_pl, 0, 360, X, Y, 300), PURPLE, 2.6))
    o.append(fk.poly(fk.curve(f_pc, 0, 360, X, Y, 300), ORANGE, 1.8, "7 4"))
    o.append(fk.note(X(2), Y(1.2), "stored energy ½Li²", 12, anchor="start", color=GREEN))
    o.append(fk.note(X(178), Y(-1.08), "current i", 12, color=RED))
    o.append(fk.note(X(135), Y(1.36), "coil takes energy (field builds up);", 11, color=PURPLE))
    o.append(fk.note(X(135), Y(1.36) + 13, "the peak of this curve is Q", 11, color=PURPLE, weight="bold"))
    o.append(fk.note(X(45), Y(-1.08), "coil gives it back", 11, color=PURPLE))
    o.append(fk.note(X(360) + 6, Y(-1) + 2, "power into L", 11, anchor="start", color=PURPLE))
    o.append(fk.note(X(360) + 6, Y(1) - 2, "power into C", 11, anchor="start", color=ORANGE))
    o.append(fk.note(X(360) + 6, Y(1) + 12, "(same voltage)", 11, anchor="start", color=ORANGE))
    o.append(deg_ticks(X, Y, [90, 180, 270]))
    o.append(fk.note(340, 308, "when the coil takes energy, a capacitor on the same voltage gives energy out, and the other way round", 11))
    write("ec8-slosh", svg(690, 322, "\n".join(o)))


def fig_conjugate():
    o = []
    cx, cy = 310, 215
    o.append(fk.cline(cx - 40, cy, cx + 250, cy, CC, 1.1, "4 3"))
    o.append(fk.note(cx + 252, cy + 14, "reference (0°)", 11, anchor="end"))

    def tip(r, deg):
        return pol(cx, cy, r, deg)
    vx, vy = tip(160, 75)
    o.append(fk.vec(cx, cy, vx, vy, BLUE, 2.4))
    o.append(fk.note(vx + 8, vy - 4, "V at θv = 75°", 13, anchor="start", color=BLUE, weight="bold"))
    ix, iy = tip(115, 30)
    o.append(fk.vec(cx, cy, ix, iy, RED, 2.2))
    o.append(fk.note(ix + 8, iy + 8, "I at θi = 30°", 13, anchor="start", color=RED, weight="bold"))
    jx, jy = tip(115, -30)
    o.append(fk.vec(cx, cy, jx, jy, RED, 2.0, dash=True))
    o.append(fk.note(jx + 8, jy + 6, "I* at −30° (mirror image of I)", 12, anchor="start", color=RED))
    gx, gy = tip(150, 105)
    o.append(fk.vec(cx, cy, gx, gy, GRAY, 1.8, dash=True))
    o.append(fk.note(gx - 6, gy - 10, "V·I at 75° + 30° = 105° (wrong)", 12, anchor="end", color=GRAY))
    sx, sy = tip(215, 45)
    o.append(fk.vec(cx, cy, sx, sy, PURPLE, 2.8))
    o.append(fk.note(sx + 8, sy - 2, "S = V I* at 75° − 30° = 45°", 13, anchor="start", color=PURPLE, weight="bold"))
    a1, a2, r = 30 * D2R, 75 * D2R, 52
    o.append(fk.path(f"M{cx + r * math.cos(a1):.1f},{cy - r * math.sin(a1):.1f} A{r},{r} 0 0,0 "
                     f"{cx + r * math.cos(a2):.1f},{cy - r * math.sin(a2):.1f}", CC, 1.3))
    o.append(fk.note(cx + 64 * math.cos(55 * D2R), cy - 64 * math.sin(55 * D2R), "φ", 14, italic=True))
    o.append(fk.dot(cx, cy, 3))
    o.append(fk.lines(790, 150, ["S must point at φ = θv − θi,", "the gap between V and I.",
                                 "Turn V and I together by any angle:",
                                 "θv − θi stays the same,", "θv + θi does not. So conjugate I."], 12, gap=17))
    write("ec8-conjugate", svg(930, 300, "\n".join(o)))


def fig_conservation():
    o = []
    left, right2, top, bot = 130, 480, 50, 250
    xb1, xb2 = 310, 480
    # source
    o.append(fk.cline(left, top, left, 128) + fk.source(left, 150, 20) + fk.cline(left, 172, left, bot))
    o.append(fk.note(left - 28, 150, "V = 100 V at 0°", 12, anchor="end", color=BLUE))
    o.append(fk.cline(left, top, right2, top))
    o.append(fk.cline(left, bot, right2, bot))
    o.append(fk.vec(left + 50, top, left + 100, top, RED, 1.8))
    o.append(fk.note(left + 75, top - 14, "I = 6 − j3 A", 12, color=RED))
    # branch 1: R then L
    o.append(fk.cline(xb1, top, xb1, 80) + fk.resistor_v(xb1, 80, 130) + fk.cline(xb1, 130, xb1, 160) +
             fk.coil_v(xb1, 160, 215) + fk.cline(xb1, 215, xb1, bot))
    o.append(fk.note(xb1 - 14, 105, "6 Ω", 12, anchor="end"))
    o.append(fk.note(xb1 - 14, 188, "j8 Ω", 12, anchor="end"))
    o.append(fk.note(xb1 + 22, 105, "absorbs 600 W", 12, anchor="start", color=GREEN, weight="bold"))
    o.append(fk.note(xb1 + 22, 188, "absorbs +800 VAR", 12, anchor="start", color=ORANGE, weight="bold"))
    o.append(fk.dot(xb1, top) + fk.dot(xb1, bot))
    # branch 2: C
    o.append(fk.cline(xb2, top, xb2, 145) + fk.cap_v(xb2, 150) + fk.cline(xb2, 155, xb2, bot))
    o.append(fk.note(xb2 + 20, 140, "−j20 Ω", 12, anchor="start"))
    o.append(fk.note(xb2 + 20, 160, "absorbs −500 VAR", 12, anchor="start", color=ORANGE, weight="bold"))
    o.append(fk.note(xb2 + 20, 176, "(it supplies 500 VAR)", 11, anchor="start", color=ORANGE))
    o.append(fk.lines(350, 282, ["sum of the elements: 600 W + j(800 − 500) VAR = 600 + j300 VA",
                                 "source delivers V I* = 100 × (6 + j3) = 600 + j300 VA: the two agree"], 12, gap=17))
    write("ec8-conservation", svg(700, 312, "\n".join(o)))


def fig_pf_correction():
    o = []
    # left: circuit
    left, top, bot = 50, 70, 230
    xc, xl = 190, 310
    o.append(fk.cline(left, top, left, 128) + fk.source(left, 150, 20) + fk.cline(left, 172, left, bot))
    o.append(fk.note(left - 26, 150, "V", 13, anchor="end", italic=True, color=BLUE))
    o.append(fk.cline(left, top, xl, top) + fk.cline(left, bot, xl, bot))
    o.append(fk.vec(left + 25, top, left + 80, top, RED, 1.8))
    o.append(fk.note(left + 55, top - 16, "line current (smaller after)", 11, color=RED, anchor="start"))
    o.append(fk.dot(xc, top) + fk.dot(xc, bot))
    o.append(fk.cline(xc, top, xc, 145) + fk.cap_v(xc, 150) + fk.cline(xc, 155, xc, bot))
    o.append(fk.note(xc - 18, 150, "C", 13, anchor="end", italic=True, color=ORANGE))
    o.append(fk.note(xc, 252, "added capacitor", 11, color=ORANGE))
    o.append(fk.tbox(xl - 32, 105, xl + 32, 195, ["load", "R + jX", "P, φ1"], color=CC))
    o.append(fk.cline(xl, top, xl, 105) + fk.cline(xl, 195, xl, bot))
    o.append(fk.note(xl, 252, "load unchanged", 11))
    # right: triangles
    x0, y0, P = 430, 255, 175
    t1, t2 = 50, 25
    q1 = P * math.tan(t1 * D2R)
    q2 = P * math.tan(t2 * D2R)
    o.append(fk.polygon([(x0, y0), (x0 + P, y0), (x0 + P, y0 - q1)], CC, fill=GRAY, op=0.08, width=1.2))
    o.append(fk.polygon([(x0, y0), (x0 + P, y0), (x0 + P, y0 - q2)], CC, fill=GREEN, op=0.15, width=1.6))
    o.append(fk.vec(x0, y0, x0 + P, y0 - q1, GRAY, 1.8, dash=True))
    o.append(fk.vec(x0, y0, x0 + P, y0 - q2, BLUE, 2.4))
    o.append(fk.cline(x0 + P + 6, y0 - q2, x0 + P + 6, y0 - q1, ORANGE, 5))
    o.append(fk.note(x0 + P + 16, y0 - (q1 + q2) / 2 - 8, "QC taken off", 12, anchor="start", color=ORANGE, weight="bold"))
    o.append(fk.note(x0 + P + 16, y0 - (q1 + q2) / 2 + 8, "by the capacitor", 11, anchor="start", color=ORANGE))
    o.append(fk.note(x0 + P + 16, y0 - q2 / 2, "Q2 = P tan φ2", 12, anchor="start"))
    o.append(fk.note(x0 + P + 16, y0 - q1 + 2, "Q1 = P tan φ1", 12, anchor="start"))
    o.append(fk.note(x0 + P / 2, y0 + 16, "P (unchanged)", 12, color=GREEN))
    o.append(fk.note(x0 + 58, y0 - q1 / 2 - 14, "S1 before", 12, color=GRAY, anchor="end"))
    o.append(fk.note(x0 + P - 6, y0 - 30, "S2 after", 12, color=BLUE, anchor="end"))
    for t, r in [(t1, 55), (t2, 82)]:
        a = t * D2R
        o.append(fk.path(f"M{x0 + r},{y0} A{r},{r} 0 0,0 {x0 + r * math.cos(a):.1f},{y0 - r * math.sin(a):.1f}", CC, 1.1))
    o.append(fk.note(x0 + 68 * math.cos(40 * D2R), y0 - 68 * math.sin(40 * D2R), "φ1", 12, italic=True))
    o.append(fk.note(x0 + 95 * math.cos(11 * D2R), y0 - 95 * math.sin(11 * D2R), "φ2", 12, italic=True))
    write("ec8-pf-correction", svg(760, 280, "\n".join(o)))


def fig_mpt():
    o = []
    left, top, bot = 50, 60, 200
    o.append(fk.cline(left, top, left, 108) + fk.source(left, 130, 20) + fk.cline(left, 152, left, bot))
    o.append(fk.note(left - 26, 130, "Vth", 13, anchor="end", italic=True, color=BLUE))
    o.append(fk.cline(left, top, 75, top) + fk.resistor_h(75, 125, top) + fk.cline(125, top, 140, top) +
             fk.coil_h(140, 190, top) + fk.cline(190, top, 250, top))
    o.append(fk.note(132, top - 22, "Zth = Rth + jXth", 12, color=PURPLE))
    o.append(fk.rbox(30, 30, 215, 220, CC, dash="5 4", width=1))
    o.append(fk.note(122, 236, "Thevenin source", 11))
    o.append(fk.vec(205, top, 245, top, RED, 1.8))
    o.append(fk.note(225, top + 14, "I", 13, italic=True, color=RED))
    o.append(fk.cline(250, top, 250, 95) + fk.cline(250, 165, 250, bot) + fk.cline(left, bot, 250, bot))
    o.append(fk.tbox(222, 95, 278, 165, ["ZL", "RL + jXL"], color=GREEN))
    o.append(fk.note(250, 236, "load", 11, color=GREEN))
    # right: P versus RL
    X, Y, parts = fk.axes(360, 40, 330, 170, 0, 20, 0, 28, "RL (Ω)", "P (W)")
    o += parts
    f1 = lambda r: 400 * r / (4 + r) ** 2  # noqa: E731
    f2 = lambda r: 400 * r / ((4 + r) ** 2 + 9)  # noqa: E731
    o.append(fk.poly(fk.curve(f1, 0, 20, X, Y), GREEN, 2.2))
    o.append(fk.poly(fk.curve(f2, 0, 20, X, Y), ORANGE, 2.2, "7 4"))
    for rr, ff, col, lab in [(4, f1, GREEN, "25 W at RL = Rth = 4"), (5, f2, ORANGE, "22.2 W at RL = |Zth| = 5")]:
        o.append(fk.cline(X(rr), Y(0), X(rr), Y(ff(rr)), col, 1, "3 3"))
        o.append(fk.dot(X(rr), Y(ff(rr)), 3.5, col))
    o.append(fk.note(X(4) + 6, Y(25) - 12, "25 W at RL = 4 Ω (XL = −3 Ω)", 11, anchor="start", color=GREEN))
    o.append(fk.note(X(9), Y(15) + 30, "22.2 W at RL = |Zth| = 5 Ω", 11, anchor="start", color=ORANGE))
    o.append(fk.note(X(9), Y(15) + 44, "(load must be pure R)", 11, anchor="start", color=ORANGE))
    for v in [4, 5, 10, 20]:
        o.append(fk.note(X(v), Y(0) + 13, str(v), 11))
    o.append(fk.note(525, 262, "example: Vth = 20 V rms, Zth = 4 + j3 Ω", 11))
    write("ec8-mpt", svg(760, 276, "\n".join(o)))


FIGS = {"ec8-power": fig_power, "ec8-rms-sine": fig_rms_sine, "ec8-rms-waves": fig_rms_waves,
        "ec8-inst-power": fig_inst_power, "ec8-rlc-power": fig_rlc_power, "ec8-slosh": fig_slosh,
        "ec8-conjugate": fig_conjugate, "ec8-conservation": fig_conservation,
        "ec8-pf-correction": fig_pf_correction, "ec8-mpt": fig_mpt}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
