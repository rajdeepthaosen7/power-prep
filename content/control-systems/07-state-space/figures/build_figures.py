"""Concept figures for Control Systems Ch 7 (state space).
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


BOX = 'stroke="currentColor" fill="none" stroke-width="1.6"'


def block(o, x, y, w, h, lab):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" {BOX}/>')
    o.append(ctext(x + w / 2, y + h / 2, lab, "currentColor", 15))


def summer(o, cx, cy):
    o.append(circle(cx, cy, 13))
    o.append(line(cx - 9, cy - 9, cx + 9, cy + 9, 'stroke="currentColor" stroke-width="1.2"'))
    o.append(line(cx - 9, cy + 9, cx + 9, cy - 9, 'stroke="currentColor" stroke-width="1.2"'))


def fig_state():
    o = []
    y = 130
    o.append(ctext(30, y - 14, "u", "currentColor", 15))
    o.append(vec(20, y, 90, y, "currentColor", 1.6, head=8))
    block(o, 90, y - 22, 60, 44, "B")
    o.append(vec(150, y, 207, y, "currentColor", 1.6, head=8))
    summer(o, 220, y)
    o.append(vec(233, y, 290, y, "currentColor", 1.6, head=8)); o.append(ctext(262, y - 14, "ẋ", "currentColor", 15))
    block(o, 290, y - 22, 60, 44, "∫")
    o.append(vec(350, y, 450, y, "currentColor", 1.6, head=8)); o.append(ctext(400, y - 14, "x", "currentColor", 15))
    block(o, 450, y - 22, 60, 44, "C")
    o.append(vec(510, y, 567, y, "currentColor", 1.6, head=8))
    summer(o, 580, y)
    o.append(vec(593, y, 650, y, "currentColor", 1.6, head=8)); o.append(ctext(640, y - 14, "y", "currentColor", 15))
    # A feedback
    o.append(circle(400, y, 3, 'fill="currentColor" stroke="none"'))
    o.append(line(400, y, 400, 220, L)); o.append(line(400, 220, 350, 220, L))
    block(o, 290, 198, 60, 44, "A")
    o.append(line(290, 220, 220, 220, L)); o.append(vec(220, 220, 220, y + 13, "currentColor", 1.6, head=8))
    # D feed-through
    o.append(circle(60, y, 3, 'fill="currentColor" stroke="none"'))
    o.append(line(60, y, 60, 45, L)); o.append(line(60, 45, 290, 45, L))
    block(o, 290, 23, 60, 44, "D")
    o.append(line(350, 45, 580, 45, L)); o.append(vec(580, 45, 580, y - 13, "currentColor", 1.6, head=8))
    o.append(ctext(330, 278, "ẋ = Ax + Bu says how the state changes; y = Cx + Du says what we measure", "currentColor", 13, italic=False))
    o.append(ctext(330, 300, "the loop through A holds the system's own dynamics: its eigenvalues are the poles", BLUE, 12, italic=False))
    write("ct7-state", svg(680, 315, "\n".join(o)))


# ---------------------------------------------------------------------------
# Concept figures added in the rewrite (figkit / bdkit helpers).
# ---------------------------------------------------------------------------
import figkit as fk  # noqa: E402
from bdkit import Diagram  # noqa: E402

import numpy as np  # noqa: E402


def _svg(w, h, parts):
    return svg(w, h, "\n".join(parts))


def _arrow_on(pts, k, color, size=8):
    """A small arrow head on a polyline at index k, pointing along the line."""
    (x1, y1), (x2, y2) = pts[k], pts[min(k + 1, len(pts) - 1)]
    if (x1, y1) == (x2, y2):
        return ""
    ang = math.atan2(y2 - y1, x2 - x1)
    a1, a2 = ang + math.pi - 0.45, ang + math.pi + 0.45
    tri = [(x2, y2), (x2 + size * math.cos(a1), y2 + size * math.sin(a1)), (x2 + size * math.cos(a2), y2 + size * math.sin(a2))]
    return '<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in tri) + f'" fill="{color}"/>'


# ---------------- lesson 1 ----------------
def fig_why_state():
    o = []
    gy = 290
    o.append(fk.cline(30, gy, 650, gy, fk.CC, 1.6))
    for x in range(40, 650, 20):
        o.append(fk.cline(x, gy, x - 8, gy + 8, fk.GRAY, 1))
    hy = 160
    o.append(fk.cline(60, hy, 620, hy, fk.GRAY, 1, dash="4 4"))
    o.append(fk.note(70, hy - 12, "height 5 m", 12, anchor="start", color=fk.GRAY))
    # ball A, going up
    ax = 220
    xs = np.linspace(0, 1.25, 60)
    pa = [(ax + 70 * t, hy - (4 * t - 4.9 * t * t) * 55) for t in xs]
    pa = [(x, y) for x, y in pa if y <= gy - 2]
    o.append(fk.poly(pa, fk.BLUE, 1.6, dash="5 4"))
    o.append(_arrow_on(pa, len(pa) - 2, fk.BLUE))
    o.append(fk.circle(ax, hy, 11, fk.BLUE, fill=fk.BLUE, op=0.35))
    o.append(fk.vec(ax, hy - 13, ax, hy - 70, fk.BLUE, 2.4))
    o.append(fk.note(ax - 14, hy - 60, "4 m/s up", 12, anchor="end", color=fk.BLUE))
    o.append(fk.lines(ax + 20, 40, ["Ball A", "rises 0.8 m more,", "lands after 1.5 s"], 12, color=fk.BLUE))
    # ball B, going down
    bx = 470
    pb = [(bx + 25 * t, hy + (4 * t + 4.9 * t * t) * 55 / 2.2) for t in np.linspace(0, 0.66, 40)]
    pb = [(x, y) for x, y in pb if y <= gy - 2]
    o.append(fk.poly(pb, fk.RED, 1.6, dash="5 4"))
    o.append(_arrow_on(pb, len(pb) - 2, fk.RED))
    o.append(fk.circle(bx, hy, 11, fk.RED, fill=fk.RED, op=0.35))
    o.append(fk.vec(bx, hy + 13, bx, hy + 66, fk.RED, 2.4))
    o.append(fk.note(bx - 14, hy + 52, "4 m/s down", 12, anchor="end", color=fk.RED))
    o.append(fk.lines(bx + 70, 60, ["Ball B", "falls at once,", "lands after 0.7 s"], 12, color=fk.RED))
    o.append(fk.note(340, 318, "Same position, different speed, different future.", 13, weight="bold"))
    o.append(fk.note(340, 338, "So the state of a ball is two numbers: position and speed.", 12, color=fk.PURPLE))
    write("ct7-why-state", _svg(680, 350, o))


def fig_rlc():
    o = []
    x0, x1 = 80, 420
    yt, yb = 70, 230
    # source
    o.append(fk.cline(x0, yt, x0, 132)); o.append(fk.source(x0, 150)); o.append(fk.cline(x0, 168, x0, yb))
    o.append(fk.note(x0 - 26, 150, "u(t)", 14, anchor="end", italic=True))
    o.append(fk.note(x0 + 6, 120, "+", 13, anchor="start"))
    # top wire: R then L
    o.append(fk.cline(x0, yt, 140, yt)); o.append(fk.resistor_h(140, 210, yt)); o.append(fk.cline(210, yt, 260, yt))
    o.append(fk.coil_h(260, 340, yt)); o.append(fk.cline(340, yt, x1, yt))
    o.append(fk.note(175, yt - 22, "R = 3 Ω", 13)); o.append(fk.note(300, yt - 26, "L = 1 H", 13))
    # current arrow
    o.append(fk.vec(355, yt + 16, 400, yt + 16, fk.ORANGE, 2.2))
    o.append(fk.note(378, yt + 32, "iL = x₂", 13, color=fk.ORANGE, italic=True))
    # capacitor branch
    o.append(fk.cline(x1, yt, x1, 145)); o.append(fk.cap_v(x1, 150, w=16)); o.append(fk.cline(x1, 155, x1, yb))
    o.append(fk.note(x1 - 26, 150, "C = 0.5 F", 13, anchor="end"))
    o.append(fk.vec(x1 + 45, 205, x1 + 45, 98, fk.BLUE, 2.2))
    o.append(fk.note(x1 + 56, 150, "vC = x₁ = y", 13, anchor="start", color=fk.BLUE, italic=True))
    o.append(fk.note(x1 + 14, 130, "+", 13, anchor="start")); o.append(fk.note(x1 + 14, 172, "−", 13, anchor="start"))
    o.append(fk.cline(x0, yb, x1, yb))
    # KVL loop arrow
    o.append(fk.path("M 220 175 A 34 34 0 1 1 268 175", fk.GRAY, 1.4))
    o.append(_arrow_on([(262, 181), (270, 173)], 0, fk.GRAY, 9))
    o.append(fk.note(245, 152, "KVL", 12, color=fk.GRAY))
    o.append(fk.note(330, 270, "Two energy stores, so two states: the capacitor remembers its voltage, the coil remembers its current.", 12))
    o.append(fk.note(330, 290, "KCL at the capacitor gives dvC/dt; KVL round the loop gives diL/dt.", 12, color=fk.PURPLE))
    write("ct7-rlc", _svg(660, 305, o))


def fig_rlc_sbd():
    d = Diagram(680, 250)
    s = d.sum(110, 80, {"l": "+", "b": "−"})
    i2 = d.block(230, 80, "∫", w=50)
    g = d.block(360, 80, "2", w=46)
    i1 = d.block(480, 80, "∫", w=50)
    d.wire([(30, 80), s["l"]]); d.text(40, 64, "u")
    d.wire([s["r"], i2["l"]]); d.text(168, 64, "ẋ₂")
    d.wire([i2["r"], g["l"]]); d.text(300, 64, "x₂")
    d.wire([g["r"], i1["l"]]); d.text(418, 64, "ẋ₁")
    d.wire([i1["r"], (640, 80)]); d.text(610, 64, "x₁ = y")
    d.dot(290, 80); f3 = d.block(230, 150, "3", w=46)
    d.wire([(290, 80), (290, 150), f3["r"]]); d.wire([f3["l"], (110, 150)], arrow=False); d.dot(110, 150)
    d.dot(560, 80); f1 = d.block(340, 205, "1", w=46)
    d.wire([(560, 80), (560, 205), f1["r"]]); d.wire([f1["l"], (110, 205), s["b"]])
    d.items.append(fk.note(230, 20, "ẋ₂ = −x₁ − 3x₂ + u (the KVL row)", 12, color=fk.ORANGE))
    d.items.append(fk.note(500, 20, "ẋ₁ = 2x₂ (the KCL row)", 12, color=fk.BLUE))
    d.items.append(fk.note(470, 240, "one integrator per state: its input is ẋ, its output is x", 12, color=fk.PURPLE))
    write("ct7-rlc-sbd", d.svg())


def fig_phase_sbd():
    d = Diagram(680, 250)
    s = d.sum(110, 80, {"l": "+", "b": "−"})
    i2 = d.block(250, 80, "∫", w=50)
    i1 = d.block(430, 80, "∫", w=50)
    d.wire([(30, 80), s["l"]]); d.text(40, 64, "u")
    d.wire([s["r"], i2["l"]]); d.text(172, 64, "ÿ = ẋ₂")
    d.wire([i2["r"], i1["l"]]); d.text(340, 64, "ẏ = x₂")
    d.wire([i1["r"], (640, 80)]); d.text(600, 64, "y = x₁")
    d.dot(340, 80); f3 = d.block(250, 150, "3", w=46)
    d.wire([(340, 80), (340, 150), f3["r"]]); d.wire([f3["l"], (110, 150)], arrow=False); d.dot(110, 150)
    d.dot(530, 80); f2 = d.block(330, 205, "2", w=46)
    d.wire([(530, 80), (530, 205), f2["r"]]); d.wire([f2["l"], (110, 205), s["b"]])
    d.items.append(fk.note(340, 22, "ÿ = −2y − 3ẏ + u : the equation, solved for the highest derivative", 12, color=fk.ORANGE))
    d.items.append(fk.note(400, 240, "a chain of integrators; the coefficients 3 and 2 come back as feedback", 12, color=fk.PURPLE))
    write("ct7-phase-sbd", d.svg())


def _cross(x, y, col, r=7):
    return fk.cline(x - r, y - r, x + r, y + r, col, 2.6) + fk.cline(x - r, y + r, x + r, y - r, col, 2.6)


def fig_ctrb():
    o = []

    def panel(x0, title, col, u_to_2, y_from_2):
        o.append(fk.note(x0 + 150, 22, title, 14, weight="bold", color=col))
        o.append(fk.tbox(x0 + 100, 50, x0 + 230, 100, ["mode 1", "ẋ₁ = −x₁ + u"], fill=fk.GREEN, size=12))
        o.append(fk.tbox(x0 + 100, 150, x0 + 230, 200, ["mode 2", "ẋ₂ = −2x₂" + (" + u" if u_to_2 else "")],
                         fill=(fk.GREEN if (u_to_2 and y_from_2) else fk.RED), size=12))
        o.append(fk.note(x0 + 18, 125, "u", 15, italic=True))
        o.append(fk.vec(x0 + 30, 120, x0 + 98, 80, fk.CC, 1.8))
        if u_to_2:
            o.append(fk.vec(x0 + 30, 130, x0 + 98, 170, fk.CC, 1.8))
        else:
            o.append(fk.cline(x0 + 30, 130, x0 + 98, 170, fk.RED, 1.4, dash="4 4"))
            o.append(_cross(x0 + 64, 150, fk.RED))
        o.append(fk.note(x0 + 290, 125, "y", 15, italic=True))
        o.append(fk.vec(x0 + 232, 80, x0 + 280, 118, fk.CC, 1.8))
        if y_from_2:
            o.append(fk.vec(x0 + 232, 170, x0 + 280, 132, fk.CC, 1.8))
        else:
            o.append(fk.cline(x0 + 232, 170, x0 + 280, 132, fk.RED, 1.4, dash="4 4"))
            o.append(_cross(x0 + 256, 151, fk.RED))

    panel(10, "Not controllable", fk.RED, False, True)
    panel(350, "Not observable", fk.RED, True, False)
    o.append(fk.note(160, 230, "The input has no road into mode 2.", 12))
    o.append(fk.note(160, 247, "Mode 2 just decays on its own.", 12, color=fk.GRAY))
    o.append(fk.note(500, 230, "Mode 2 has no road out to the output.", 12))
    o.append(fk.note(500, 247, "Watching y tells you nothing about x₂.", 12, color=fk.GRAY))
    o.append(fk.note(340, 280, "Diagonal form: a zero in B's row cuts the input road; a zero in C's column cuts the output road.", 12,
                     color=fk.PURPLE))
    write("ct7-ctrb", _svg(680, 295, o))


# ---------------- lesson 2 ----------------
def fig_scalar():
    o = []
    X, Y, parts = fk.axes(70, 30, 460, 220, 0, 3, 0, 4.2, "t (s)", "x(t)")
    o += parts
    o.append(fk.note(X(0) - 10, Y(1), "1", 12, anchor="end"))
    for t in (1, 2, 3):
        o.append(fk.note(X(t), Y(0) + 14, str(t), 12))
    o.append(fk.poly(fk.curve(lambda t: math.exp(-t), 0, 3, X, Y), fk.GREEN, 2.4))
    o.append(fk.poly(fk.curve(lambda t: 1.0, 0, 3, X, Y), fk.GRAY, 2.0, dash="6 4"))
    o.append(fk.poly(fk.curve(lambda t: math.exp(0.5 * t), 0, 2.85, X, Y), fk.RED, 2.4))
    o.append(fk.note(X(2.0), Y(0.135) - 16, "a = −1: dies away (x = e^(−t))", 12, anchor="start", color=fk.GREEN))
    o.append(fk.note(X(2.0), Y(1) - 12, "a = 0: stays put", 12, anchor="start", color=fk.GRAY))
    o.append(fk.note(X(1.75), Y(3.6), "a = +0.5: grows (x = e^(0.5t))", 12, anchor="end", color=fk.RED))
    o.append(fk.dot(X(1), Y(math.exp(-1)), 3.5, fk.GREEN))
    o.append(fk.note(X(1) + 6, Y(math.exp(-1)) - 14, "0.37 after one time constant (1 s)", 11, anchor="start", color=fk.GREEN))
    o.append(fk.note(300, 305, "ẋ = a x with x(0) = 1: the sign of a decides everything", 13, weight="bold"))
    write("ct7-scalar", _svg(600, 320, o))


def fig_stm_carry():
    o = []

    def P(t):
        r = 150 * math.exp(-0.35 * t)
        a = 0.9 * t + 0.6
        return 330 + r * math.cos(a) * 1.5, 160 - r * math.sin(a)

    pts = [P(t) for t in np.linspace(0, 5.2, 200)]
    o.append(fk.poly(pts, fk.GRAY, 1.4, dash="5 4"))
    p0, p1, p2 = P(0), P(1.4), P(3.4)
    o.append(fk.dot(*p0, 5, fk.CC)); o.append(fk.dot(*p1, 5, fk.CC)); o.append(fk.dot(*p2, 5, fk.CC))
    o.append(fk.note(p0[0] + 12, p0[1] + 4, "x(0)", 14, anchor="start", italic=True))
    o.append(fk.note(p1[0] + 4, p1[1] - 16, "x(t₁)", 14, anchor="start", italic=True))
    o.append(fk.note(p2[0] - 12, p2[1] + 2, "x(t₁ + t₂)", 14, anchor="end", italic=True))

    def bow(a, b, col, lab, h, dash=False, lx=0, ly=0):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = b[0] - a[0], b[1] - a[1]
        L_ = math.hypot(dx, dy)
        nx, ny = dy / L_, -dx / L_
        cx, cy = mx + nx * h, my + ny * h
        seg = [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * cx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * cy + t * t * b[1])
               for t in np.linspace(0, 0.96, 40)]
        o.append(fk.poly(seg, col, 2.0, dash="6 4" if dash else None))
        o.append(_arrow_on(seg, len(seg) - 2, col, 10))
        o.append(fk.note(mx + nx * h * 0.6 + lx, my + ny * h * 0.6 + ly, lab, 13, color=col, weight="bold"))

    bow(p0, p1, fk.BLUE, "Φ(t₁)", -40, lx=10, ly=-6)
    bow(p1, p2, fk.ORANGE, "Φ(t₂)", -40, lx=-14)
    bow(p0, p2, fk.PURPLE, "Φ(t₁ + t₂) = Φ(t₂)Φ(t₁)", 55, lx=30, ly=22)
    bow(p1, p0, fk.GREEN, "Φ(−t₁) runs back", -20, dash=True, lx=60, ly=10)
    o.append(fk.note(330, 245, "Φ(t) is a 'move the state forward by time t' machine. Two moves in a row = one longer move.", 12))
    write("ct7-stm-carry", _svg(660, 260, o))


def fig_zi_zs():
    o = []
    X, Y, parts = fk.axes(70, 30, 460, 220, 0, 3, 0, 3.3, "t (s)", "x(t)")
    o += parts
    for v in (1, 2, 3):
        o.append(fk.note(X(0) - 10, Y(v), str(v), 12, anchor="end"))
    for t in (1, 2, 3):
        o.append(fk.note(X(t), Y(0) + 14, str(t), 12))
    o.append(fk.poly(fk.curve(lambda t: 3 * math.exp(-2 * t), 0, 3, X, Y), fk.BLUE, 2.2))
    o.append(fk.poly(fk.curve(lambda t: 2 * (1 - math.exp(-2 * t)), 0, 3, X, Y), fk.ORANGE, 2.2))
    o.append(fk.poly(fk.curve(lambda t: 2 + math.exp(-2 * t), 0, 3, X, Y), fk.PURPLE, 3.0))
    o.append(fk.note(X(0.55), Y(1.05), "zero-input part 3e^(−2t)", 12, anchor="start", color=fk.BLUE))
    o.append(fk.note(X(1.3), Y(1.6), "zero-state part 2(1 − e^(−2t))", 12, anchor="start", color=fk.ORANGE))
    o.append(fk.note(X(1.3), Y(2.35), "total x = 2 + e^(−2t)", 13, anchor="start", color=fk.PURPLE, weight="bold"))
    o.append(fk.note(300, 305, "ẋ = −2x + 4u, x(0) = 3, unit step: total = what it remembers + what the input adds", 12, weight="bold"))
    write("ct7-zi-zs", _svg(600, 320, o))


def _traj(A, x0, t_end, n=400):
    A = np.array(A, float)
    h = t_end / n
    x = np.array(x0, float)
    out = [x.copy()]
    for _ in range(n):
        k1 = A @ x; k2 = A @ (x + h / 2 * k1); k3 = A @ (x + h / 2 * k2); k4 = A @ (x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(x.copy())
    return out


def fig_phase_plane():
    o = []
    cx, cy, sc = 300, 185, 14.5
    def M(p):
        return cx + p[0] * sc, cy - p[1] * sc
    o.append(fk.cline(cx - 170, cy, cx + 170, cy, fk.CC, 1.0)); o.append(arrow_head(cx + 172, cy, "right"))
    o.append(fk.cline(cx, cy + 170, cx, cy - 170, fk.CC, 1.0)); o.append(arrow_head(cx, cy - 172, "up"))
    o.append(fk.note(cx + 180, cy, "x₁", 13, anchor="start", italic=True)); o.append(fk.note(cx + 14, cy - 166, "x₂", 13, italic=True))
    # eigenvector lines
    o.append(fk.cline(cx - 165, cy, cx + 165, cy, fk.RED, 3.0))
    o.append(fk.cline(*M((-11, -11)), *M((11, 11)), fk.GREEN, 3.0))
    o.append(fk.note(cx + 160, cy + 30, "v₁ = [1, 0]: λ₁ = −3 (fast)", 12, anchor="end", color=fk.RED))
    o.append(fk.note(M((11, 11))[0] + 8, M((11, 11))[1] + 6, "v₂ = [1, 1]: λ₂ = −2 (slow)", 12, anchor="start", color=fk.GREEN))
    A = [[-3, 1], [0, -2]]
    starts = [((10, -10), fk.PURPLE, 2.6), ((-10, 10), fk.GRAY, 1.6), ((-4, -11), fk.GRAY, 1.6), ((4, 11), fk.GRAY, 1.6),
              ((10.5, 2), fk.GRAY, 1.6), ((-10.5, -2), fk.GRAY, 1.6)]
    for s, col, w in starts:
        tr = [M(p) for p in _traj(A, s, 4.0)]
        o.append(fk.poly(tr, col, w))
        o.append(_arrow_on(tr, 40, col, 9))
        o.append(fk.dot(*tr[0], 3.5, col))
    for s, col in (((9, 9), fk.GREEN), ((10, 0), fk.RED)):
        tr = [M(p) for p in _traj(A, s, 4.0)]
        o.append(_arrow_on(tr, 30, col, 10))
    o.append(fk.note(M((10, -10))[0] + 8, M((10, -10))[1] + 4, "x(0) = [10, −10]", 12, anchor="start", color=fk.PURPLE))
    o.append(fk.lines(575, 75, ["Start on an eigenvector:", "slide straight in along it.", "", "Start anywhere else:",
                                 "the fast part dies first,", "then you come in along", "the slow eigenvector."], 12, anchor="middle"))
    o.append(fk.note(330, 362, "ẋ = [−3 1; 0 −2] x : every path ends at the origin, finally along the slow direction", 12, weight="bold"))
    write("ct7-phase-plane", _svg(680, 375, o))


def fig_portraits():
    o = []
    cases = [
        ("λ = −1, −3", "stable: all paths come in", [[-1, 0], [0, -3]], fk.GREEN, [(1, 1), (-1, 1), (1, -1), (-1, -1), (0.3, 1), (-0.3, -1), (1, 0.2), (-1, -0.2)], 4),
        ("λ = −0.3 ± j1", "stable: spirals in", [[-0.3, 1], [-1, -0.3]], fk.GREEN, [(1, 0), (-1, 0)], 12),
        ("λ = ± j1", "marginal: circles for ever", [[0, 1], [-1, 0]], fk.ORANGE, [(0.3, 0), (0.6, 0), (0.9, 0)], 6.4),
        ("λ = +2, −2", "unstable: paths fly out", [[0, 2], [2, 0]], fk.RED, [(1, -0.95), (-1, 0.95), (0.95, -1), (-0.95, 1), (1, -0.8), (-1, 0.8), (0.8, -1), (-0.8, 1)], 2.0),
    ]
    W = 170
    for i, (ttl, sub, A, col, starts, T) in enumerate(cases):
        cx, cy, R = 15 + W * i + W / 2, 120, 62
        o.append(fk.rbox(cx - R - 6, cy - R - 6, cx + R + 6, cy + R + 6, fk.GRAY, r=6, width=1))
        o.append(f'<clipPath id="ct7p{i}"><rect x="{cx - R - 6:.1f}" y="{cy - R - 6:.1f}" width="{2 * R + 12:.1f}" height="{2 * R + 12:.1f}"/></clipPath>')
        o.append(fk.cline(cx - R, cy, cx + R, cy, fk.GRAY, 0.8)); o.append(fk.cline(cx, cy - R, cx, cy + R, fk.GRAY, 0.8))
        for s in starts:
            tr = [(cx + p[0] * R * 0.95, cy - p[1] * R * 0.95) for p in _traj(A, s, T, 500)]
            tr = [p for p in tr if abs(p[0] - cx) < R + 6 and abs(p[1] - cy) < R + 6]
            o.append(f'<g clip-path="url(#ct7p{i})">' + fk.poly(tr, col, 1.8) + "</g>")
            if len(tr) > 30:
                o.append(_arrow_on(tr, min(len(tr) - 2, 25 if T < 5 else 60), col, 8))
        o.append(fk.dot(cx, cy, 3, fk.CC))
        o.append(fk.note(cx, cy + R + 24, ttl, 13, weight="bold", color=col))
        o.append(fk.note(cx, cy + R + 42, sub, 11))
    o.append(fk.note(355, 252, "Real parts of the eigenvalues decide: all negative, stable; any positive, unstable; zero (simple), marginal.", 12, color=fk.PURPLE))
    write("ct7-portraits", _svg(710, 265, o))


# ---------------- lesson 3 ----------------
def fig_sampled():
    o = []
    X, Y, parts = fk.axes(60, 30, 470, 170, 0, 8.6, 0, 1.15, "t", "")
    o += parts
    f = lambda t: math.exp(-0.25 * t) * (1 - 0.0 * t) * (0.55 + 0.45 * math.cos(0.9 * t))  # noqa: E731
    o.append(fk.poly(fk.curve(f, 0, 8.5, X, Y), fk.GRAY, 1.6, dash="5 4"))
    o.append(fk.note(X(7.2), Y(f(7.2)) - 30, "the real signal x(t)", 12, color=fk.GRAY))
    for k in range(0, 9):
        o.append(fk.cline(X(k), Y(0), X(k), Y(f(k)), fk.BLUE, 2.0))
        o.append(fk.dot(X(k), Y(f(k)), 4, fk.BLUE))
        o.append(fk.note(X(k), Y(0) + 15, f"{k}T" if k else "0", 11))
    o.append(fk.note(X(0) + 8, Y(f(0)) - 8, "x[0]", 12, anchor="start", color=fk.BLUE, italic=True))
    o.append(fk.note(X(1) + 8, Y(f(1)) - 8, "x[1]", 12, anchor="start", color=fk.BLUE, italic=True))
    o.append(fk.note(X(2) + 8, Y(f(2)) - 10, "x[2]", 12, anchor="start", color=fk.BLUE, italic=True))
    o.append(fk.vec(X(4), Y(0) + 32, X(5), Y(0) + 32, fk.CC, 1.2, head=6)); o.append(fk.vec(X(5), Y(0) + 32, X(4), Y(0) + 32, fk.CC, 1.2, head=6))
    o.append(fk.note(X(4.5), Y(0) + 44, "T = sampling time", 11))
    o.append(fk.note(290, 18, "The computer sees only the dots: x[k] = x(kT)", 13, weight="bold", color=fk.BLUE))
    # loop strip below
    y0 = 300
    boxes = [(30, "error e[k]", None), (170, "computer", "difference eq."), (330, "hold", "keeps value for T"),
             (480, "plant", "continuous")]
    for x, a, b in boxes[1:]:
        o.append(fk.tbox(x, y0 - 24, x + 120, y0 + 24, [a] + ([b] if b else []), size=12))
    o.append(fk.vec(102, y0, 168, y0, fk.CC, 1.6))
    o.append(fk.vec(290, y0, 328, y0, fk.CC, 1.6)); o.append(fk.vec(450, y0, 478, y0, fk.CC, 1.6))
    o.append(fk.cline(600, y0, 640, y0)); o.append(fk.cline(640, y0, 640, y0 + 50)); o.append(fk.cline(640, y0 + 50, 380, y0 + 50))
    # sampler switch
    o.append(fk.cline(380, y0 + 50, 350, y0 + 40, fk.BLUE, 2)); o.append(fk.dot(350, y0 + 50, 3, fk.BLUE))
    o.append(fk.note(365, y0 + 70, "sampler: closes every T s", 11, color=fk.BLUE))
    o.append(fk.cline(350, y0 + 50, 90, y0 + 50)); o.append(fk.vec(90, y0 + 50, 90, y0 + 14, fk.CC, 1.6))
    o.append(fk.circle(90, y0, 12)); o.append(fk.vec(40, y0, 77, y0, fk.CC, 1.6))
    o.append(fk.note(48, y0 - 14, "r", 13, italic=True)); o.append(fk.note(80, y0 + 26, "−", 14))
    o.append(fk.note(620, y0 - 14, "y(t)", 13, italic=True))
    write("ct7-sampled", _svg(680, 385, o))


def fig_s_to_z():
    o = []
    # s-plane
    cx, cy = 170, 170
    o.append(fk.rbox(30, 40, cx, 300, fk.BLUE, fill=fk.BLUE, op=0.12, width=0))
    o.append(fk.cline(25, cy, 300, cy, fk.CC, 1.2)); o.append(arrow_head(302, cy, "right"))
    o.append(fk.cline(cx, 305, cx, 35, fk.GREEN, 3)); o.append(arrow_head(cx, 32, "up"))
    o.append(fk.note(296, cy + 16, "σ", 13, italic=True)); o.append(fk.note(cx + 12, 36, "jω", 13, anchor="start", italic=True))
    hy = 90  # j pi/T
    o.append(fk.cline(30, cy - hy, 290, cy - hy, fk.GRAY, 1, dash="4 4")); o.append(fk.cline(30, cy + hy, 290, cy + hy, fk.GRAY, 1, dash="4 4"))
    o.append(fk.note(288, cy - hy - 10, "+jπ/T", 11, anchor="end", color=fk.GRAY)); o.append(fk.note(288, cy + hy + 12, "−jπ/T", 11, anchor="end", color=fk.GRAY))
    o.append(fk.cline(110, cy - hy, 110, cy + hy, fk.PURPLE, 1.6, dash="5 3"))
    o.append(fk.note(110, cy + hy + 26, "σ = −a", 11, color=fk.PURPLE))
    o.append(fk.dot(cx, cy, 5, fk.ORANGE)); o.append(fk.note(cx + 8, cy + 14, "s = 0", 11, anchor="start", color=fk.ORANGE))
    o.append(fk.dot(cx, cy - hy, 5, fk.RED)); o.append(fk.note(cx + 8, cy - hy + 14, "s = jπ/T", 11, anchor="start", color=fk.RED))
    o.append(fk.note(65, 135, "stable", 13, color=fk.BLUE, weight="bold")); o.append(fk.note(65, 151, "left half", 11, color=fk.BLUE))
    o.append(fk.note(165, 330, "s-plane", 14, weight="bold"))
    # arrow
    o.append(fk.vec(320, cy, 390, cy, fk.CC, 2.2)); o.append(fk.note(355, cy - 18, "z = e^(sT)", 13, weight="bold"))
    # z-plane
    zx, zy, R = 540, 170, 100
    o.append(fk.circle(zx, zy, R, fk.GREEN, fill=fk.BLUE, op=0.12, width=3))
    o.append(fk.cline(415, zy, 670, zy, fk.CC, 1.2)); o.append(arrow_head(672, zy, "right"))
    o.append(fk.cline(zx, 290, zx, 50, fk.CC, 1.2)); o.append(arrow_head(zx, 47, "up"))
    o.append(fk.note(668, zy + 16, "Re z", 12)); o.append(fk.note(zx + 10, 52, "Im z", 12, anchor="start"))
    r_in = R * math.exp(-0.6)
    o.append(fk.circle(zx, zy, r_in, fk.PURPLE, width=1.6, dash="5 3"))
    o.append(fk.note(zx - r_in + 30, zy + 40, "radius e^(−aT)", 11, color=fk.PURPLE))
    o.append(fk.dot(zx + R, zy, 5, fk.ORANGE)); o.append(fk.note(zx + R + 6, zy - 12, "z = 1", 11, anchor="start", color=fk.ORANGE))
    o.append(fk.dot(zx - R, zy, 5, fk.RED)); o.append(fk.note(zx - R - 6, zy - 12, "z = −1", 11, anchor="end", color=fk.RED))
    o.append(fk.dot(zx, zy, 4, fk.CC)); o.append(fk.note(zx + 8, zy + 14, "0", 11, anchor="start"))
    o.append(fk.note(zx + 82, zy - 92, "|z| = 1", 12, anchor="start", color=fk.GREEN))
    o.append(fk.note(zx, 330, "z-plane", 14, weight="bold"))
    o.append(fk.note(350, 360, "Left half → inside the circle;  jω axis → the circle itself;  right half → outside.", 12, color=fk.PURPLE))
    write("ct7-s-to-z", _svg(700, 375, o))


def fig_z_poles():
    o = []
    cases = [
        ([(0.6, 0)], "z = 0.6", "dies away", fk.GREEN, lambda k: 0.6 ** k),
        ([(1, 0)], "z = 1", "stays constant", fk.ORANGE, lambda k: 1.0),
        ([(1.2, 0)], "z = 1.2", "grows", fk.RED, lambda k: 1.2 ** k),
        ([(1, 0), (1, 0)], "double pole z = 1", "grows like k", fk.RED, lambda k: float(k)),
        ([(-0.6, 0)], "z = −0.6", "flips sign, dies away", fk.GREEN, lambda k: (-0.6) ** k),
        ([(-1, 0)], "z = −1", "flips sign for ever", fk.ORANGE, lambda k: (-1.0) ** k),
        ([(0.8 * math.cos(math.pi / 4), 0.8 * math.sin(math.pi / 4)), (0.8 * math.cos(math.pi / 4), -0.8 * math.sin(math.pi / 4))],
         "z = 0.8 at ±45°", "oscillation dies away", fk.GREEN, lambda k: 0.8 ** k * math.cos(k * math.pi / 4)),
        ([(math.cos(math.pi / 4), math.sin(math.pi / 4)), (math.cos(math.pi / 4), -math.sin(math.pi / 4))],
         "z = 1 at ±45°", "oscillates for ever", fk.ORANGE, lambda k: math.cos(k * math.pi / 4)),
    ]
    W, H = 172, 146
    for i, (poles, ttl, sub, col, f) in enumerate(cases):
        c, r = i % 4, i // 4
        x0, y0 = 10 + c * W, 10 + r * H
        o.append(fk.rbox(x0 + 2, y0 + 2, x0 + W - 4, y0 + H - 6, fk.GRAY, r=6, width=0.8))
        # tiny z-plane
        zx, zy, R = x0 + 36, y0 + 42, 20
        o.append(fk.cline(zx - 30, zy, zx + 30, zy, fk.GRAY, 0.8)); o.append(fk.cline(zx, zy - 30, zx, zy + 30, fk.GRAY, 0.8))
        o.append(fk.circle(zx, zy, R, fk.CC, width=1.1))
        for j, (a, b) in enumerate(poles):
            px, py = zx + a * R, zy - b * R
            off = 4 * j if len(poles) == 2 and b == 0 else 0
            o.append(fk.cline(px - 4 + off, py - 4, px + 4 + off, py + 4, col, 2.2) + fk.cline(px - 4 + off, py + 4, px + 4 + off, py - 4, col, 2.2))
        # stem plot
        vals = [f(k) for k in range(10)]
        vmax = max(1.0, max(abs(v) for v in vals))
        sx, sy, sh = x0 + 74, y0 + 42, 27
        o.append(fk.cline(sx - 2, sy, sx + 92, sy, fk.CC, 0.9))
        for k, v in enumerate(vals):
            xx = sx + k * 9.5
            yy = sy - v / vmax * sh
            o.append(fk.cline(xx, sy, xx, yy, col, 1.6)); o.append(fk.dot(xx, yy, 2.4, col))
        o.append(fk.note(x0 + W / 2 - 1, y0 + 92, ttl, 12, weight="bold", color=col))
        o.append(fk.note(x0 + W / 2 - 1, y0 + 109, sub, 11))
        o.append(fk.note(x0 + W / 2 - 1, y0 + 125, {fk.GREEN: "stable", fk.ORANGE: "marginal", fk.RED: "unstable"}[col], 11, color=col))
    o.append(fk.note(350, 313, "The sequence is (pole)^k: its size is |z|^k, its sign or rotation comes from the angle of z.", 12, color=fk.PURPLE))
    write("ct7-z-poles", _svg(700, 326, o))


def fig_jury_triangle():
    o = []
    X, Y, parts = fk.axes(80, 40, 440, 250, -2.6, 2.6, -1.4, 1.5, "a₁", "a₀")
    o += parts
    tri = [(X(-2), Y(1)), (X(2), Y(1)), (X(0), Y(-1))]
    o.append(fk.polygon(tri, fk.GREEN, fill=fk.GREEN, op=0.18, width=2.2))
    par = [(X(a), Y(a * a / 4)) for a in np.linspace(-2, 2, 80)]
    o.append(fk.poly(par, fk.PURPLE, 1.6, dash="5 4"))
    for v, s in ((1, "1"), (-1, "−1")):
        o.append(fk.note(X(0) - 8, Y(v) + (10 if v < 0 else -8), s, 12, anchor="end"))
    for v, s in ((-2, "−2"), (2, "2")):
        o.append(fk.note(X(v), Y(0) + 14, s, 12))
    o.append(fk.note(X(1.15), Y(1) - 14, "a₀ < 1 along the top (|a₀| < 1)", 12, color=fk.RED))
    o.append(fk.note(X(-1.45), Y(-0.35), "F(1) > 0", 12, anchor="end", color=fk.BLUE))
    o.append(fk.note(X(-1.45), Y(-0.35) + 16, "1 + a₁ + a₀ > 0", 11, anchor="end", color=fk.BLUE))
    o.append(fk.note(X(1.45), Y(-0.35), "F(−1) > 0", 12, anchor="start", color=fk.ORANGE))
    o.append(fk.note(X(1.45), Y(-0.35) + 16, "1 − a₁ + a₀ > 0", 11, anchor="start", color=fk.ORANGE))
    o.append(fk.note(X(0), Y(0.5), "complex roots", 11, color=fk.PURPLE))
    o.append(fk.note(X(0), Y(-0.3), "real roots", 11, color=fk.PURPLE))
    o.append(fk.note(X(-0.6), Y(0.8), "stable", 13, color=fk.GREEN, weight="bold"))
    o.append(fk.note(300, 330, "F(z) = z² + a₁z + a₀ has both roots inside |z| = 1 only inside this triangle", 12, weight="bold"))
    write("ct7-jury-triangle", _svg(600, 345, o))


def fig_bilinear():
    o = []
    zx, zy, R = 160, 165, 95
    o.append(fk.circle(zx, zy, R, fk.GREEN, fill=fk.BLUE, op=0.14, width=2.6))
    o.append(fk.cline(40, zy, 285, zy, fk.CC, 1.1)); o.append(arrow_head(287, zy, "right"))
    o.append(fk.cline(zx, 285, zx, 45, fk.CC, 1.1)); o.append(arrow_head(zx, 42, "up"))
    pts_z = [((zx + R, zy), "z = 1", fk.ORANGE, "start", 6, -12), ((zx - R, zy), "z = −1", fk.RED, "end", -6, -12),
             ((zx, zy), "z = 0", fk.PURPLE, "start", 8, 14), ((zx, zy - R), "z = j", fk.TEAL, "start", 8, -12)]
    for (x, y), s, col, anc, dx, dy in pts_z:
        o.append(fk.dot(x, y, 5, col)); o.append(fk.note(x + dx, y + dy, s, 12, anchor=anc, color=col))
    o.append(fk.note(zx, 305, "z-plane: inside |z| = 1", 13, weight="bold"))
    o.append(fk.vec(300, zy, 380, zy, fk.CC, 2.2)); o.append(fk.note(340, zy - 30, "w = (z − 1)/(z + 1)", 12, weight="bold"))
    o.append(fk.note(340, zy + 22, "z = (1 + w)/(1 − w)", 11))
    wx, wy = 540, 165
    o.append(fk.rbox(395, 45, wx, 285, fk.BLUE, fill=fk.BLUE, op=0.14, width=0))
    o.append(fk.cline(395, wy, 680, wy, fk.CC, 1.1)); o.append(arrow_head(682, wy, "right"))
    o.append(fk.cline(wx, 285, wx, 45, fk.GREEN, 2.6)); o.append(arrow_head(wx, 42, "up"))
    sc = 70
    pts_w = [((wx, wy), "w = 0", fk.ORANGE, "start", 8, 14), ((wx - sc, wy), "w = −1", fk.PURPLE, "middle", 0, 16),
             ((wx, wy - sc), "w = j", fk.TEAL, "start", 8, 0)]
    for (x, y), s, col, anc, dx, dy in pts_w:
        o.append(fk.dot(x, y, 5, col)); o.append(fk.note(x + dx, y + dy, s, 12, anchor=anc, color=col))
    o.append(fk.note(wx + 10, 60, "z = −1 goes off to w = ∞", 11, anchor="start", color=fk.RED))
    o.append(fk.note(540, 305, "w-plane: left half", 13, weight="bold"))
    o.append(fk.note(350, 335, "Circle → imaginary axis; inside → left half. So Routh's left-half test now works.", 12, color=fk.PURPLE))
    write("ct7-bilinear", _svg(700, 350, o))


NEW_FIGS = {
    "ct7-why-state": fig_why_state, "ct7-rlc": fig_rlc, "ct7-rlc-sbd": fig_rlc_sbd, "ct7-phase-sbd": fig_phase_sbd,
    "ct7-ctrb": fig_ctrb, "ct7-scalar": fig_scalar, "ct7-stm-carry": fig_stm_carry, "ct7-zi-zs": fig_zi_zs,
    "ct7-phase-plane": fig_phase_plane, "ct7-portraits": fig_portraits, "ct7-sampled": fig_sampled,
    "ct7-s-to-z": fig_s_to_z, "ct7-z-poles": fig_z_poles, "ct7-jury-triangle": fig_jury_triangle, "ct7-bilinear": fig_bilinear,
}


FIGS = {"ct7-state": fig_state, **NEW_FIGS}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
