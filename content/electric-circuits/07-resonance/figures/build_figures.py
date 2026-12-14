"""Concept figures for Electric Circuits Ch 7 (resonance).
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


def fig_curve():
    o = []
    X = lambda w: 100 + w * 250
    Y = lambda y: 230 - y * 180
    o.append(vec(X(0), Y(0), X(2.2), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(0), X(0), Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(2.2) + 6, Y(0), "ω", "currentColor", 13, anchor="start")); o.append(ctext(X(0) + 8, Y(1.15), "current I", "currentColor", 13, anchor="start"))
    Q = 4.0
    f = lambda w: 1 / math.sqrt(1 + Q * Q * (w - 1 / w) ** 2)
    ws = [0.02 + i * 0.01 for i in range(214)]
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Y(f(w)):.1f}" for w in ws) + f'" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    w1 = (-1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2; w2 = w1 + 1 / Q
    o.append(line(X(1), Y(0), X(1), Y(1), DASH)); o.append(line(X(0), Y(1), X(1), Y(1), DASH))
    o.append(line(X(0), Y(0.707), X(w2), Y(0.707), DASH))
    for w in (w1, w2):
        o.append(line(X(w), Y(0), X(w), Y(0.707), DASH))
    o.append(ctext(X(0) - 6, Y(1), "Imax = V/R", "currentColor", 11, italic=False, anchor="end"))
    o.append(ctext(X(0) - 6, Y(0.707), "0.707 Imax", "currentColor", 11, italic=False, anchor="end"))
    o.append(ctext(X(1), Y(0) + 14, "ω0", "currentColor", 12)); o.append(ctext(X(w1) - 4, Y(0) + 14, "ω1", "currentColor", 12, anchor="end")); o.append(ctext(X(w2) + 4, Y(0) + 14, "ω2", "currentColor", 12, anchor="start"))
    o.append(vec(X(w1), Y(0.5), X(w2), Y(0.5), RED, 1.4, head=6)); o.append(vec(X(w2), Y(0.5), X(w1), Y(0.5), RED, 1.4, head=6))
    o.append(ctext(X(1.3), Y(0.6), "bandwidth = ω2 − ω1 = ω0 / Q", RED, 12, italic=False, anchor="start"))
    o.append(ctext(X(1.35), Y(1) - 4, "ω0 = 1/√(LC): XL = XC, Z = R (smallest)", BLUE, 12, italic=False, anchor="start"))
    o.append(ctext(X(1.35), Y(0.85), "ω1 and ω2 are the half-power points", "currentColor", 11, italic=False, anchor="start"))
    write("ec7-curve", svg(700, 260, "\n".join(o)))


FIGS = {"ec7-curve": fig_curve}

# ---------------------------------------------------------------------------
# Concept figures added in the Dec 2026 rewrite (figkit helpers, prefix ec7-).
# ---------------------------------------------------------------------------
import figkit as fk  # noqa: E402

TEAL = fk.TEAL
GRAY = fk.GRAY
CC = "currentColor"


def clip_curve(f, a, b, ylo, yhi, X, Y, n=400):
    """Sample f on [a, b]; return a list of polylines that stay inside [ylo, yhi]."""
    segs, cur = [], []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        try:
            y = f(x)
        except ZeroDivisionError:
            y = float("inf")
        if ylo <= y <= yhi:
            cur.append((X(x), Y(y)))
        else:
            if len(cur) > 1:
                segs.append(cur)
            cur = []
    if len(cur) > 1:
        segs.append(cur)
    return segs


def fig_series_circuit():
    o = []
    yt, yb = 70, 200
    o.append(fk.note(330, 20, "Series RLC circuit: one current flows through all three parts", 13, weight="600"))
    o.append(fk.source(70, 135))
    o.append(fk.cline(70, yt, 70, 117)); o.append(fk.cline(70, 153, 70, yb))
    o.append(fk.note(40, 135, "V", 14, color=RED, weight="600", anchor="end"))
    o.append(fk.lines(70, 228, ["supply V, its", "frequency ω can be varied"], 11))
    o.append(fk.cline(70, yt, 150, yt)); o.append(fk.resistor_h(150, 220, yt, ORANGE))
    o.append(fk.note(185, yt - 22, "R", 14, color=ORANGE, weight="600"))
    o.append(fk.cline(220, yt, 280, yt)); o.append(fk.coil_h(280, 360, yt, 4, PURPLE))
    o.append(fk.note(320, yt - 26, "L   (X_L = ωL)", 13, color=PURPLE, weight="600"))
    o.append(fk.cline(360, yt, 560, yt)); o.append(fk.cline(560, yt, 560, 130))
    o.append(fk.cap_v(560, 135, TEAL)); o.append(fk.cline(560, 140, 560, yb))
    o.append(fk.note(582, 135, "C", 14, color=TEAL, weight="600", anchor="start"))
    o.append(fk.note(582, 155, "(X_C = 1/ωC)", 12, color=TEAL, anchor="start"))
    o.append(fk.cline(70, yb, 560, yb))
    o.append(fk.vec(410, yt - 14, 490, yt - 14, GREEN, 2.0, head=8))
    o.append(fk.note(450, yt - 30, "I (the same everywhere)", 12, color=GREEN))
    o.append(fk.note(185, yt + 24, "+  V_R  −", 12, color=ORANGE))
    o.append(fk.note(320, yt + 24, "+  V_L  −", 12, color=PURPLE))
    o.append(fk.note(536, 118, "+", 12, color=TEAL)); o.append(fk.note(522, 135, "V_C", 12, color=TEAL)); o.append(fk.note(536, 154, "−", 12, color=TEAL))
    o.append(fk.note(330, 150, "KVL:  V = V_R + V_L + V_C   (added as phasors)", 12))
    o.append(fk.note(330, 170, "Z = R + j(X_L − X_C)", 12, color=BLUE))
    write("ec7-series-circuit", svg(660, 250, "\n".join(o)))


def fig_reactance():
    o = []
    R, Lh, Ch = 0.8, 1.0, 1.0
    X, Y, parts = fk.axes(80, 40, 470, 220, 0, 3, 0, 3.5, "ω", "ohms")
    o += parts
    o.append(fk.poly(fk.curve(lambda w: Lh * w, 0, 3, X, Y), PURPLE, 2.0))
    o.append(fk.poly(fk.curve(lambda w: 1 / (w * Ch), 1 / 3.5, 3, X, Y), TEAL, 2.0))
    o.append(fk.cline(X(0), Y(R), X(3), Y(R), ORANGE, 1.4, "6 4"))
    zf = lambda w: math.sqrt(R * R + (Lh * w - 1 / (Ch * w)) ** 2)
    for seg in clip_curve(zf, 0.05, 3, 0, 3.5, X, Y):
        o.append(fk.poly(seg, BLUE, 2.8))
    o.append(fk.cline(X(1), Y(0), X(1), Y(3.3), GRAY, 1.2, "4 4"))
    o.append(fk.dot(X(1), Y(1), 4, CC)); o.append(fk.dot(X(1), Y(R), 4.5, BLUE))
    o.append(fk.note(X(1), Y(0) + 16, "ω0", 13, weight="600"))
    o.append(fk.note(X(3) - 4, Y(3) - 14, "X_L = ωL (rises)", 12, color=PURPLE, anchor="end"))
    o.append(fk.note(X(0.36) + 8, Y(3.2), "X_C = 1/(ωC) (falls)", 12, color=TEAL, anchor="start"))
    o.append(fk.note(X(2.35), Y(R) - 12, "R (does not change with ω)", 12, color=ORANGE))
    o.append(fk.note(X(2.62), Y(2.15), "|Z|", 13, color=BLUE, weight="600"))
    o.append(fk.note(X(1) + 8, Y(2.6), "X_L = X_C here (dot)", 11, anchor="start"))
    o.append(fk.note(X(1) + 10, Y(R) + 26, "|Z| smallest = R", 11, color=BLUE, anchor="start"))
    o.append(fk.note(X(1) - 30, Y(0) + 16, "← capacitive (X_C > X_L)", 11, color=TEAL, anchor="end"))
    o.append(fk.note(X(1) + 30, Y(0) + 16, "inductive (X_L > X_C) →", 11, color=PURPLE, anchor="start"))
    write("ec7-reactance", svg(640, 300, "\n".join(o)))


def fig_energy_swap():
    o = []
    X, Y, parts = fk.axes(60, 50, 400, 170, 0, 2 * math.pi, 0, 1.25, "time (one cycle)", "energy stored")
    o += parts
    o.append(fk.note(310, 20, "At resonance the energy swings between L and C; the total stays the same", 13, weight="600"))
    o.append(fk.poly(fk.curve(lambda t: math.sin(t) ** 2, 0, 2 * math.pi, X, Y), PURPLE, 2.2))
    o.append(fk.poly(fk.curve(lambda t: math.cos(t) ** 2, 0, 2 * math.pi, X, Y), TEAL, 2.2))
    o.append(fk.cline(X(0), Y(1), X(2 * math.pi), Y(1), RED, 2.4))
    o.append(fk.note(X(math.pi / 2), Y(1) - 14, "total = ½ L Im²  (flat)", 12, color=RED))
    o.append(fk.note(X(math.pi / 2), Y(0.62), "in L: ½ L i²", 12, color=PURPLE))
    o.append(fk.note(X(math.pi) + 2, Y(0.62), "in C: ½ C v²", 12, color=TEAL))
    o.append(fk.tbox(480, 60, 680, 200, ["Like a swing", "speed (energy in L)", "turns into height (energy in C)", "and back again.",
                                         "The source only pays for", "what R burns as heat."], GREEN, GREEN, 12, "600"))
    write("ec7-energy-swap", svg(700, 260, "\n".join(o)))


def _series_panel(o, x0, vl, vc, title, cap1, cap2):
    ox, oy, vr = x0 + 30, 150, 80
    o.append(fk.note(x0 + 100, 26, title, 13, weight="600"))
    o.append(fk.vec(ox, oy, ox + vr, oy, ORANGE, 2.2, head=8))
    if vl != vc:
        o.append(fk.note(ox + 40, oy - 10, "V_R", 11, color=ORANGE))
    o.append(fk.vec(ox, oy + 14, ox + 45, oy + 14, GREEN, 1.6, head=7))
    o.append(fk.note(ox + 22, oy + 26, "I", 11, color=GREEN))
    tx = ox + vr
    o.append(fk.vec(tx + 6, oy, tx + 6, oy - vl, PURPLE, 2.0, head=7))
    o.append(fk.note(tx + 12, oy - vl + 8, "V_L", 11, color=PURPLE, anchor="start"))
    o.append(fk.vec(tx - 6, oy, tx - 6, oy + vc, TEAL, 2.0, head=7))
    o.append(fk.note(tx - 12, oy + vc - 6, "V_C", 11, color=TEAL, anchor="end"))
    net = vl - vc
    if abs(net) > 1:
        o.append(fk.vec(ox, oy, tx, oy - net, RED, 2.4, head=9))
        o.append(fk.note(ox + 28, oy - net / 2 - (10 if net > 0 else -12), "V", 12, color=RED, weight="600"))
    else:
        o.append(fk.vec(ox, oy - 2, tx, oy - 2, RED, 2.4, head=9))
        o.append(fk.note(ox + 40, oy - 14, "V = V_R", 12, color=RED, weight="600"))
    o.append(fk.note(x0 + 100, 262, cap1, 11))
    o.append(fk.note(x0 + 100, 278, cap2, 11))


def fig_series_phasors():
    o = []
    _series_panel(o, 0, 40, 95, "Below ω0", "V_C > V_L: V lags I", "capacitive")
    _series_panel(o, 215, 95, 95, "At ω0 (resonance)", "V_L = V_C cancel: V = V_R, in phase", "each is bigger than V!")
    _series_panel(o, 430, 95, 40, "Above ω0", "V_L > V_C: V leads I", "inductive")
    write("ec7-series-phasors", svg(650, 290, "\n".join(o)))


def fig_phase():
    o = []
    Q = 2.0
    X, Y, parts = fk.axes(90, 30, 470, 220, 0, 3, -100, 100, "ω", "phase of Z (how far V leads I)")
    o += parts
    phi = lambda w: math.degrees(math.atan(Q * (w - 1 / w)))
    o.append(fk.poly(fk.curve(phi, 0.03, 3, X, Y, 300), BLUE, 2.6))
    for d in (90, -90):
        o.append(fk.cline(X(0), Y(d), X(3), Y(d), GRAY, 1.0, "3 4"))
    for d in (45, -45):
        o.append(fk.cline(X(0), Y(d), X(3), Y(d), RED, 1.0, "5 4"))
    w1 = (-1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2
    w2 = w1 + 1 / Q
    for w, d, lab in ((w1, -45, "ω1"), (w2, 45, "ω2")):
        o.append(fk.cline(X(w), Y(0), X(w), Y(d), RED, 1.2, "4 3"))
        o.append(fk.dot(X(w), Y(d), 3.5, RED))
        o.append(fk.note(X(w), Y(0) + (14 if d > 0 else -12), lab, 12, color=RED))
    o.append(fk.dot(X(1), Y(0), 4, BLUE))
    o.append(fk.note(X(1) + 6, Y(0) + 14, "ω0", 12, anchor="start", weight="600"))
    for d, s in ((90, "+90°"), (45, "+45°"), (-45, "−45°"), (-90, "−90°")):
        o.append(fk.note(X(0) - 8, Y(d), s, 11, anchor="end"))
    o.append(fk.note(X(2.3), Y(57), "inductive: V leads I", 12, color=PURPLE))
    o.append(fk.note(X(0.72), Y(-22), "capacitive: V lags I", 12, color=TEAL, anchor="end"))
    o.append(fk.note(X(2.25), Y(-40), "at the half-power points", 11, color=RED))
    o.append(fk.note(X(2.25), Y(-55), "X = ±R, so the angle is ±45°", 11, color=RED))
    write("ec7-phase", svg(640, 290, "\n".join(o)))


def fig_selectivity():
    o = []
    X, Y, parts = fk.axes(80, 40, 480, 200, 0.3, 2.0, 0, 1.12, "ω / ω0", "I / Imax")
    o += parts
    for Q, col, lx, ly, lab in ((10, BLUE, 1.18, 0.36, "Q = 10 (sharp)"),
                                (3, PURPLE, 1.42, 0.56, "Q = 3"),
                                (1, ORANGE, 1.62, 0.84, "Q = 1 (broad)")):
        f = lambda u, Q=Q: 1 / math.sqrt(1 + Q * Q * (u - 1 / u) ** 2)
        o.append(fk.poly(fk.curve(f, 0.3, 2.0, X, Y, 400), col, 2.4))
        o.append(fk.note(X(lx), Y(ly), lab, 12, color=col, anchor="start"))
    o.append(fk.cline(X(0.3), Y(0.707), X(2.0), Y(0.707), RED, 1.0, "5 4"))
    o.append(fk.note(X(0.3) - 6, Y(0.707), "0.707", 11, color=RED, anchor="end"))
    o.append(fk.note(X(0.3) - 6, Y(1), "1", 11, anchor="end"))
    o.append(fk.cline(X(1), Y(0), X(1), Y(1), GRAY, 1.0, "3 4"))
    o.append(fk.note(X(1), Y(0) + 16, "1", 11))
    o.append(fk.note(320, 20, "Same ω0, different Q: higher Q picks out a narrower band", 13, weight="600"))
    write("ec7-selectivity", svg(640, 290, "\n".join(o)))


def fig_element_voltages():
    o = []
    Q = 2.0
    X, Y, parts = fk.axes(80, 40, 480, 210, 0, 2.6, 0, 2.4, "ω / ω0", "voltage ÷ V")
    o += parts
    g = lambda u: 1 / math.sqrt(1 + Q * Q * (u - 1 / u) ** 2)
    o.append(fk.poly(fk.curve(lambda u: g(u), 0.01, 2.6, X, Y, 400), ORANGE, 2.2))
    o.append(fk.poly(fk.curve(lambda u: g(u) * Q * u, 0.01, 2.6, X, Y, 400), PURPLE, 2.4))
    o.append(fk.poly(fk.curve(lambda u: g(u) * Q / u, 0.02, 2.6, X, Y, 400), TEAL, 2.4))
    o.append(fk.cline(X(0), Y(1), X(2.6), Y(1), GRAY, 1.0, "3 4"))
    o.append(fk.note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    o.append(fk.note(X(0) - 6, Y(2), "Q = 2", 11, anchor="end"))
    o.append(fk.cline(X(0), Y(2), X(1), Y(2), GRAY, 1.0, "3 4"))
    o.append(fk.cline(X(1), Y(0), X(1), Y(2), GRAY, 1.0, "3 4"))
    o.append(fk.note(X(1), Y(0) + 16, "1", 11))
    uc = math.sqrt(1 - 1 / (2 * Q * Q))
    vmax = Q / math.sqrt(1 - 1 / (4 * Q * Q))
    o.append(fk.dot(X(uc), Y(vmax), 4, TEAL)); o.append(fk.dot(X(1 / uc), Y(vmax), 4, PURPLE))
    o.append(fk.note(X(uc) - 6, Y(2.28), "V_C peaks just below ω0", 11, color=TEAL, anchor="end"))
    o.append(fk.note(X(1 / uc) + 6, Y(2.28), "V_L peaks just above ω0", 11, color=PURPLE, anchor="start"))
    o.append(fk.note(X(0.25), Y(1.18), "V_C", 12, color=TEAL, weight="600"))
    o.append(fk.note(X(2.45), Y(1.36), "V_L", 12, color=PURPLE, weight="600"))
    o.append(fk.note(X(2.3), Y(0.08), "V_R (= I R)", 12, color=ORANGE, weight="600"))
    o.append(fk.note(X(1.55), Y(1.78), "at ω0: V_L = V_C = QV", 11, anchor="start"))
    o.append(fk.note(320, 18, "Voltages across R, L and C as ω changes (Q = 2)", 13, weight="600"))
    write("ec7-element-voltages", svg(640, 300, "\n".join(o)))


def fig_parallel_circuit():
    o = []
    yt, yb = 70, 220
    o.append(fk.note(350, 22, "Parallel RLC: one voltage across all three branches", 13, weight="600"))
    o.append(fk.source(70, 145)); o.append(fk.cline(70, yt, 70, 127)); o.append(fk.cline(70, 163, 70, yb))
    o.append(fk.note(42, 145, "V", 14, color=RED, weight="600", anchor="end"))
    o.append(fk.cline(70, yt, 440, yt)); o.append(fk.cline(70, yb, 440, yb))
    o.append(fk.vec(100, yt - 13, 170, yt - 13, GREEN, 2.0, head=8))
    o.append(fk.note(135, yt - 28, "line current I", 12, color=GREEN))
    for x in (220, 330, 440):
        o.append(fk.dot(x, yt, 3)); o.append(fk.dot(x, yb, 3))
    o.append(fk.cline(220, yt, 220, 115)); o.append(fk.resistor_v(220, 115, 175, ORANGE)); o.append(fk.cline(220, 175, 220, yb))
    o.append(fk.note(206, 145, "R", 13, color=ORANGE, weight="600", anchor="end"))
    o.append(fk.vec(236, 92, 236, 122, ORANGE, 1.6, head=6)); o.append(fk.note(242, 100, "I_R", 11, color=ORANGE, anchor="start"))
    o.append(fk.cline(330, yt, 330, 115)); o.append(fk.coil_v(330, 115, 175, 4, PURPLE)); o.append(fk.cline(330, 175, 330, yb))
    o.append(fk.note(314, 145, "L", 13, color=PURPLE, weight="600", anchor="end"))
    o.append(fk.vec(312, 88, 312, 118, PURPLE, 1.6, head=6)); o.append(fk.note(306, 96, "I_L", 11, color=PURPLE, anchor="end"))
    o.append(fk.cline(440, yt, 440, 140)); o.append(fk.cap_v(440, 145, TEAL)); o.append(fk.cline(440, 150, 440, yb))
    o.append(fk.note(458, 145, "C", 13, color=TEAL, weight="600", anchor="start"))
    o.append(fk.vec(456, 92, 456, 122, TEAL, 1.6, head=6)); o.append(fk.note(462, 100, "I_C", 11, color=TEAL, anchor="start"))
    o.append(fk.rbox(352, 98, 422, 192, RED, None, r=22, dash="5 3", width=1.6))
    o.append(fk.vec(422, 160, 422, 128, RED, 1.6, head=7)); o.append(fk.vec(352, 130, 352, 162, RED, 1.6, head=7))
    o.append(fk.lines(600, 110, ["KCL: I = I_R + I_L + I_C", "(added as phasors)", "", "At resonance a large current",
                                 "swings round the L–C loop", "(red), while the line", "brings in only I = I_R."],
                      12, color=CC, gap=17))
    o.append(fk.note(600, 230, "Y = 1/R + j(ωC − 1/ωL)", 12, color=BLUE))
    write("ec7-parallel-circuit", svg(720, 255, "\n".join(o)))


def _parallel_panel(o, x0, il, ic, title, cap1, cap2):
    ox, oy, ir = x0 + 30, 150, 70
    o.append(fk.note(x0 + 100, 26, title, 13, weight="600"))
    o.append(fk.vec(ox, oy + 14, ox + 150, oy + 14, BLUE, 1.6, head=7))
    o.append(fk.note(ox + 150, oy + 27, "V", 11, color=BLUE, anchor="end"))
    o.append(fk.vec(ox, oy, ox + ir, oy, ORANGE, 2.2, head=8))
    if il != ic:
        o.append(fk.note(ox + 35, oy - 10, "I_R", 11, color=ORANGE))
    tx = ox + ir
    o.append(fk.vec(tx + 6, oy, tx + 6, oy - ic, TEAL, 2.0, head=7))
    o.append(fk.note(tx + 12, oy - ic + 8, "I_C", 11, color=TEAL, anchor="start"))
    o.append(fk.vec(tx - 6, oy, tx - 6, oy + il, PURPLE, 2.0, head=7))
    o.append(fk.note(tx - 12, oy + il - 6, "I_L", 11, color=PURPLE, anchor="end"))
    net = ic - il
    if abs(net) > 1:
        o.append(fk.vec(ox, oy, tx, oy - net, GREEN, 2.4, head=9))
        o.append(fk.note(ox + 26, oy - net / 2 - (10 if net > 0 else -12), "I", 12, color=GREEN, weight="600"))
    else:
        o.append(fk.vec(ox, oy - 2, tx, oy - 2, GREEN, 2.4, head=9))
        o.append(fk.note(ox + 35, oy - 14, "I = I_R", 12, color=GREEN, weight="600"))
    o.append(fk.note(x0 + 100, 262, cap1, 11))
    o.append(fk.note(x0 + 100, 278, cap2, 11))


def fig_parallel_phasors():
    o = []
    _parallel_panel(o, 0, 95, 40, "Below ω0", "I_L > I_C: I lags V", "inductive")
    _parallel_panel(o, 215, 95, 95, "At ω0 (resonance)", "I_L = I_C cancel: I = I_R, in phase", "each is bigger than I!")
    _parallel_panel(o, 430, 40, 95, "Above ω0", "I_C > I_L: I leads V", "capacitive")
    write("ec7-parallel-phasors", svg(650, 290, "\n".join(o)))


def fig_parallel_curves():
    o = []
    Q = 3.0
    g = lambda u: 1 / math.sqrt(1 + Q * Q * (u - 1 / u) ** 2)
    X, Y, parts = fk.axes(60, 50, 250, 180, 0, 2.5, 0, 1.2, "ω", "|Z|")
    o += parts
    o.append(fk.note(175, 22, "Impedance: a peak at ω0", 13, weight="600"))
    o.append(fk.poly(fk.curve(g, 0.02, 2.5, X, Y, 300), BLUE, 2.6))
    o.append(fk.cline(X(0), Y(1), X(1), Y(1), GRAY, 1, "3 4")); o.append(fk.note(X(0) - 6, Y(1), "R", 11, anchor="end"))
    o.append(fk.cline(X(0), Y(0.707), X(2.5), Y(0.707), RED, 1, "5 4")); o.append(fk.note(X(0) - 6, Y(0.707), "0.707R", 10, color=RED, anchor="end"))
    w1 = (-1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2
    w2 = w1 + 1 / Q
    for w, lab, anc in ((w1, "ω1", "end"), (w2, "ω2", "start")):
        o.append(fk.cline(X(w), Y(0), X(w), Y(0.707), RED, 1, "4 3"))
        o.append(fk.note(X(w) + (-3 if anc == "end" else 3), Y(0) + 14, lab, 11, color=RED, anchor=anc))
    o.append(fk.cline(X(1), Y(0), X(1), Y(1), GRAY, 1, "3 4")); o.append(fk.note(X(1) + 0, Y(0) + 28, "ω0", 11, weight="600"))
    o.append(fk.note(X(1.75), Y(1.05), "Z = R, the largest", 11, color=BLUE))
    X2, Y2, parts2 = fk.axes(420, 50, 250, 180, 0, 2.5, 0, 4.0, "ω", "line current I")
    o += parts2
    o.append(fk.note(535, 22, "Line current: a dip at ω0", 13, weight="600"))
    for seg in clip_curve(lambda u: 1 / g(u), 0.02, 2.5, 0, 4.0, X2, Y2):
        o.append(fk.poly(seg, GREEN, 2.6))
    o.append(fk.cline(X2(0), Y2(1), X2(1), Y2(1), GRAY, 1, "3 4")); o.append(fk.note(X2(0) - 6, Y2(1), "V/R", 11, anchor="end"))
    o.append(fk.cline(X2(1), Y2(0), X2(1), Y2(1), GRAY, 1, "3 4")); o.append(fk.note(X2(1), Y2(0) + 14, "ω0", 11, weight="600"))
    o.append(fk.note(X2(1) + 8, Y2(1) + 14, "smallest", 11, color=GREEN, anchor="start"))
    o.append(fk.note(X2(0) + 6, Y2(2.3), "L takes", 11, color=PURPLE, anchor="start")); o.append(fk.note(X2(0) + 6, Y2(2.3) + 14, "big current", 11, color=PURPLE, anchor="start"))
    o.append(fk.note(X2(2.15), Y2(3.4), "C takes", 11, color=TEAL)); o.append(fk.note(X2(2.15), Y2(3.4) + 14, "a big current", 11, color=TEAL))
    write("ec7-parallel-curves", svg(720, 280, "\n".join(o)))


def fig_lc_reactance():
    o = []
    lim = 4.0
    X, Y, parts = fk.axes(60, 50, 250, 200, 0, 3, -lim, lim, "ω", "reactance")
    o += parts
    o.append(fk.note(180, 20, "Series L and C (no R)", 13, weight="600"))
    for seg in clip_curve(lambda u: u - 1 / u, 0.01, 3, -lim, lim, X, Y):
        o.append(fk.poly(seg, BLUE, 2.6))
    o.append(fk.dot(X(1), Y(0), 4, BLUE)); o.append(fk.note(X(1), Y(0) + 16, "ω0", 12, weight="600"))
    o.append(fk.note(X(1.5), Y(2.8), "inductive (+)", 11, color=PURPLE))
    o.append(fk.note(X(2.0), Y(-2.6), "capacitive (−)", 11, color=TEAL))
    o.append(fk.note(180, 275, "Z = 0 at ω0: a short circuit", 12, color=BLUE))
    X2, Y2, parts2 = fk.axes(420, 50, 250, 200, 0, 3, -lim, lim, "ω", "reactance")
    o += parts2
    o.append(fk.note(540, 20, "Parallel L and C (no R)", 13, weight="600"))
    for seg in clip_curve(lambda u: u / (1 - u * u), 0.0, 0.985, -lim, lim, X2, Y2) + \
            clip_curve(lambda u: u / (1 - u * u), 1.015, 3, -lim, lim, X2, Y2):
        o.append(fk.poly(seg, RED, 2.6))
    o.append(fk.cline(X2(1), Y2(lim), X2(1), Y2(-lim), GRAY, 1, "4 4"))
    o.append(fk.note(X2(1) + 4, Y2(0) + 14, "ω0", 12, weight="600", anchor="start"))
    o.append(fk.note(X2(1.1), Y2(2.8), "← inductive (+)", 11, color=PURPLE, anchor="start"))
    o.append(fk.note(X2(2.1), Y2(-2.8), "capacitive (−)", 11, color=TEAL))
    o.append(fk.note(540, 275, "Z → ∞ at ω0: an open circuit", 12, color=RED))
    write("ec7-lc-reactance", svg(720, 290, "\n".join(o)))


def fig_practical_tank():
    o = []
    yt, yb = 70, 220
    o.append(fk.note(360, 20, "Practical tank: a real coil (R with L) in parallel with C", 13, weight="600"))
    o.append(fk.source(60, 145)); o.append(fk.cline(60, yt, 60, 127)); o.append(fk.cline(60, 163, 60, yb))
    o.append(fk.note(34, 145, "V", 14, color=BLUE, weight="600", anchor="end"))
    o.append(fk.cline(60, yt, 310, yt)); o.append(fk.cline(60, yb, 310, yb))
    o.append(fk.dot(190, yt, 3)); o.append(fk.dot(190, yb, 3))
    o.append(fk.vec(80, yt - 13, 140, yt - 13, GREEN, 2.0, head=8)); o.append(fk.note(110, yt - 27, "I", 12, color=GREEN, weight="600"))
    o.append(fk.cline(190, yt, 190, 90)); o.append(fk.resistor_v(190, 90, 135, ORANGE))
    o.append(fk.cline(190, 135, 190, 145)); o.append(fk.coil_v(190, 145, 200, 4, PURPLE)); o.append(fk.cline(190, 200, 190, yb))
    o.append(fk.note(174, 112, "R", 13, color=ORANGE, weight="600", anchor="end"))
    o.append(fk.note(170, 172, "L", 13, color=PURPLE, weight="600", anchor="end"))
    o.append(fk.rbox(160, 82, 222, 208, GRAY, None, r=8, dash="4 3", width=1.0))
    o.append(fk.note(191, 236, "the coil", 11, color=GRAY))
    o.append(fk.vec(214, 140, 214, 170, PURPLE, 1.6, head=6)); o.append(fk.note(226, 156, "I_coil", 11, color=PURPLE, anchor="start"))
    o.append(fk.cline(310, yt, 310, 140)); o.append(fk.cap_v(310, 145, TEAL)); o.append(fk.cline(310, 150, 310, yb))
    o.append(fk.note(330, 145, "C", 13, color=TEAL, weight="600", anchor="start"))
    o.append(fk.vec(326, 95, 326, 122, TEAL, 1.6, head=6)); o.append(fk.note(332, 104, "I_C", 11, color=TEAL, anchor="start"))
    ox, oy = 420, 140
    phi = 60
    ic = 70
    icoil = ic / math.sin(math.radians(phi))
    cx, cy = ox + icoil * math.cos(math.radians(phi)), oy + icoil * math.sin(math.radians(phi))
    o.append(fk.vec(ox, oy, ox + 250, oy, BLUE, 2.0, head=8)); o.append(fk.note(ox + 250, oy - 12, "V (reference)", 11, color=BLUE, anchor="end"))
    o.append(fk.vec(ox, oy, ox, oy - ic, TEAL, 2.2, head=8)); o.append(fk.note(ox - 6, oy - ic + 4, "I_C", 12, color=TEAL, anchor="end"))
    o.append(fk.vec(ox, oy, cx, cy, PURPLE, 2.2, head=8)); o.append(fk.note(cx + 6, cy + 4, "I_coil", 12, color=PURPLE, anchor="start"))
    o.append(fk.cline(cx, cy, cx, oy, PURPLE, 1.2, "4 3"))
    o.append(fk.note(cx + 6, (cy + oy) / 2 + 6, "I_coil sin φ", 11, color=PURPLE, anchor="start"))
    o.append(fk.vec(ox, oy + 3, cx, oy + 3, GREEN, 2.6, head=8))
    o.append(fk.note((ox + cx) / 2, oy - 12, "I", 12, color=GREEN, weight="600"))
    arc = [(ox + 34 * math.cos(math.radians(a)), oy + 34 * math.sin(math.radians(a))) for a in range(4, phi, 3)]
    o.append(fk.poly(arc, CC, 1.1)); o.append(fk.note(ox + 46, oy + 26, "φ", 12))
    o.append(fk.lines(560, 200, ["Resonance (unity pf):", "I_C = I_coil sin φ,", "so I = I_coil cos φ", "is in phase with V"], 11, gap=15))
    write("ec7-practical-tank", svg(700, 260, "\n".join(o)))


FIGS.update({
    "ec7-series-circuit": fig_series_circuit,
    "ec7-reactance": fig_reactance,
    "ec7-energy-swap": fig_energy_swap,
    "ec7-series-phasors": fig_series_phasors,
    "ec7-phase": fig_phase,
    "ec7-selectivity": fig_selectivity,
    "ec7-element-voltages": fig_element_voltages,
    "ec7-parallel-circuit": fig_parallel_circuit,
    "ec7-parallel-phasors": fig_parallel_phasors,
    "ec7-parallel-curves": fig_parallel_curves,
    "ec7-lc-reactance": fig_lc_reactance,
    "ec7-practical-tank": fig_practical_tank,
})


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
