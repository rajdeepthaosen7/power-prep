"""Concept figures for Electric Circuits Ch 6 (sinusoidal steady state).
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


def phasor_panel(o, cx, cy, title, iang, note):
    o.append(line(cx - 70, cy, cx + 80, cy, 'stroke="currentColor" stroke-width="0.8" stroke-dasharray="3 3"'))
    o.append(vec(cx, cy, cx + 75, cy, BLUE, 2.4, head=9))
    o.append(ctext(cx + 80, cy - 12, "V", BLUE, 13, anchor="start"))
    dy = 12 if iang == 0 else 0
    x2, y2 = pol(cx, cy + dy, 55, iang)
    o.append(vec(cx, cy + dy, x2, y2, RED, 2.4, head=9))
    o.append(ctext(x2 + (12 if iang >= 0 else 12), y2 + (0 if iang == 0 else (-6 if iang > 0 else 8)), "I", RED, 13, anchor="start"))
    o.append(ctext(cx, cy - 95, title, "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(cx, cy + 90, note, "currentColor", 11, italic=False))


def fig_phasors():
    o = []
    phasor_panel(o, 110, 130, "Resistor", 0, "I in phase with V")
    phasor_panel(o, 340, 130, "Inductor", -90, "I lags V by 90°")
    phasor_panel(o, 570, 130, "Capacitor", 90, "I leads V by 90°")
    o.append(ctext(340, 250, "memory aid: ELI the ICE man (E before I in L; I before E in C)", "currentColor", 12, italic=False))
    write("ec6-phasors", svg(680, 265, "\n".join(o)))


def fig_triangle():
    o = []
    x0, y0 = 80, 200
    R, X = 220, 130
    o.append(f'<polygon points="{x0},{y0} {x0 + R},{y0} {x0 + R},{y0 - X}" stroke="currentColor" fill="{BLUE}" fill-opacity="0.08" stroke-width="2"/>')
    o.append(ctext(x0 + R / 2, y0 + 18, "R (ohms)", "currentColor", 13, italic=False))
    o.append(ctext(x0 + R + 10, y0 - X / 2, "X = XL − XC", "currentColor", 13, italic=False, anchor="start"))
    o.append(ctext(x0 + R / 2 - 30, y0 - X / 2 - 16, "|Z| = √(R² + X²)", BLUE, 13, italic=False, anchor="end"))
    o.append(f'<path d="M{x0 + 45},{y0} A45,45 0 0,0 {x0 + 45 * math.cos(math.atan2(X, R)):.1f},{y0 - 45 * math.sin(math.atan2(X, R)):.1f}" {L}/>')
    o.append(ctext(x0 + 56, y0 - 12, "φ", "currentColor", 14, anchor="start"))
    o.append(ctext(530, 70, "impedance triangle", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(530, 96, "cos φ = R / |Z| = power factor", "currentColor", 12, italic=False))
    o.append(ctext(530, 118, "multiply every side by I²:", "currentColor", 12, italic=False))
    o.append(ctext(530, 140, "R → P (W), X → Q (VAR), Z → S (VA)", GREEN, 12, italic=False))
    o.append(ctext(530, 162, "the same shape is the power triangle", "currentColor", 12, italic=False))
    write("ec6-triangle", svg(680, 230, "\n".join(o)))



# ---------------------------------------------------------------- new figures (Dec 2026 rewrite)
import figkit as fk  # noqa: E402

TEAL = "#0f9d9a"
GRAY = "#8a8f98"
CC = "currentColor"


def D():
    return schemdraw.Drawing(show=False, unit=2.6)


def save_d(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(drawing_svg(d))


def arc(cx, cy, r, a1, a2, color=CC):
    """Arc (screen coords, y down) from angle a1 to a2 in degrees, maths sense (anticlockwise positive)."""
    x1, y1 = pol(cx, cy, r, a1)
    x2, y2 = pol(cx, cy, r, a2)
    sweep = 0 if a2 > a1 else 1
    large = 1 if abs(a2 - a1) > 180 else 0
    return fk.path(f"M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} {sweep} {x2:.1f} {y2:.1f}", color, 1.3)


def fig_shape_keeps():
    o = []

    def panel(ox, title, fi, fv, ilab, vlab, vcol):
        o.append(fk.note(ox + 150, 18, title, 13, weight="600"))
        X, Y, parts = fk.axes(ox + 20, 40, 260, 90, 0, 2, -1.2, 1.2, "t", "")
        o.extend(parts)
        o.append(fk.poly(fk.curve(fi, 0, 2, X, Y), BLUE, 2.2))
        o.append(fk.note(ox + 26, 36, ilab, 12, anchor="start", color=BLUE))
        X2, Y2, parts2 = fk.axes(ox + 20, 175, 260, 90, 0, 2, -1.2, 1.2, "t", "")
        o.extend(parts2)
        o.append(fk.poly(fk.curve(fv, 0, 2, X2, Y2, n=400), vcol, 2.2))
        o.append(fk.note(ox + 26, 171, vlab, 12, anchor="start", color=vcol))
        o.append(fk.vec(ox + 150, 145, ox + 150, 165, CC, 1.6, head=7))
        o.append(fk.note(ox + 160, 155, "through an inductor: v = L di/dt", 11, anchor="start"))

    def tri(t):
        x = t % 1.0
        return 4 * x - 1 if x < 0.5 else 3 - 4 * x

    def sq(t):
        x = t % 1.0
        return 0.9 if x < 0.5 else -0.9

    panel(0, "sine in, sine out", lambda t: math.sin(2 * math.pi * t), lambda t: 0.9 * math.cos(2 * math.pi * t),
          "current: a sine", "voltage: still a sine (90° earlier)", GREEN)
    panel(350, "triangle in, square out", tri, sq, "current: a triangle", "voltage: a square (shape lost)", RED)
    write("ec6-shape-keeps", svg(690, 300, "\n".join(o)))


def fig_rms():
    o = []
    X, Y, parts = fk.axes(50, 30, 480, 220, 0, 2 * math.pi, -1.1, 1.15, "ωt", "")
    o.extend(parts)
    o.append(fk.poly(fk.curve(math.sin, 0, 2 * math.pi, X, Y), BLUE, 2.2))
    o.append(fk.poly(fk.curve(lambda x: math.sin(x) ** 2, 0, 2 * math.pi, X, Y), RED, 2.2))
    o.append(fk.cline(X(0), Y(0.5), X(2 * math.pi), Y(0.5), GREEN, 1.6, dash="6 4"))
    o.append(fk.cline(X(0), Y(0.707), X(2 * math.pi), Y(0.707), PURPLE, 1.4, dash="3 3"))
    o.append(fk.note(X(0) - 6, Y(1), "Vm", 12, anchor="end"))
    o.append(fk.note(X(0) - 6, Y(-1), "−Vm", 12, anchor="end"))
    o.append(fk.cline(X(0) - 3, Y(1), X(0) + 3, Y(1)))
    o.append(fk.cline(X(0) - 3, Y(-1), X(0) + 3, Y(-1)))
    o.append(fk.note(X(4.0), Y(-0.85), "v = Vm sin ωt", 12, color=BLUE))
    o.append(fk.note(X(1.57) + 4, Y(1.08), "v² (never negative)", 12, color=RED))
    x0 = X(2 * math.pi) + 22
    o.append(fk.note(x0, Y(0.707) - 8, "rms = Vm/√2 = 0.707 Vm", 12, anchor="start", color=PURPLE))
    o.append(fk.note(x0, Y(0.5) + 8, "mean of v² = Vm²/2", 12, anchor="start", color=GREEN))
    o.append(fk.note(x0, Y(0.2), "(the red hills fill the gaps", 11, anchor="start"))
    o.append(fk.note(x0, Y(0.2) + 15, "below the green line exactly)", 11, anchor="start"))
    write("ec6-rms", svg(720, 280, "\n".join(o)))


def fig_rotating():
    o = []
    cx, cy, r = 170, 125, 85
    th = 50
    o.append(fk.cline(cx - r - 25, cy, cx + r + 25, cy, CC, 1.0))
    o.append(fk.cline(cx, cy - r - 20, cx, cy + r + 15, CC, 1.0, dash="3 3"))
    o.append(fk.circle(cx, cy, r, GRAY, width=1.0, dash="4 4"))
    tx, ty = pol(cx, cy, r, th)
    o.append(fk.vec(cx, cy, tx, ty, BLUE, 2.6))
    o.append(fk.note(tx + 8, ty - 8, "length Vm", 12, anchor="start", color=BLUE))
    o.append(fk.cline(tx, ty, tx, cy, CC, 1.2, dash="4 3"))
    o.append(fk.cline(cx, cy + 3, tx, cy + 3, RED, 4))
    o.append(fk.note((cx + tx) / 2, cy + 18, "shadow", 12, color=RED))
    o.append(arc(cx, cy, 30, 0, th))
    o.append(fk.note(tx + 6, cy - 12, "ωt + θ", 12, anchor="start"))
    # turning direction
    o.append(arc(cx, cy, r + 12, 70, 110, GRAY))
    ax, ay = pol(cx, cy, r + 12, 112)
    o.append(fk.vec(ax + 6, ay - 2, ax, ay, GRAY, 1.3, head=7))
    o.append(fk.note(cx, cy - r - 30, "turns anticlockwise at ω rad/s", 12, color=GRAY))
    # the wave traced below, time going down
    top = cy + r + 40
    o.append(fk.cline(cx, top - 6, cx, top + 190, CC, 1.0))
    o.append(fk.arrow_head(cx, top + 194, "down"))
    o.append(fk.note(cx + 8, top + 192, "time", 12, anchor="start"))
    pts = [(cx + r * math.cos(math.radians(th) + 2 * math.pi * k / 120 * 1.5), top + 180 * k / 120) for k in range(121)]
    o.append(fk.poly(pts, RED, 2.2))
    o.append(fk.cline(tx, cy + 6, tx, top, RED, 1.0, dash="3 3"))
    # explanation
    x = 330
    o.extend([fk.note(x, 70, "The arrow turns; its shadow on the", 12, anchor="start"),
              fk.note(x, 88, "horizontal axis is Vm cos(ωt + θ).", 12, anchor="start"),
              fk.note(x, 124, "Plot the shadow as time goes on", 12, anchor="start"),
              fk.note(x, 142, "(downwards here): it traces the", 12, anchor="start"),
              fk.note(x, 160, "cosine wave in red.", 12, anchor="start"),
              fk.note(x, 210, "All arrows of one circuit turn at the", 12, anchor="start"),
              fk.note(x, 228, "same ω, so the angles between them", 12, anchor="start"),
              fk.note(x, 246, "never change. A photo at t = 0", 12, anchor="start"),
              fk.note(x, 264, "is the phasor diagram.", 12, anchor="start", weight="600"),
              fk.note(x, 300, "phasor = Vm e^(jθ), written with the", 12, anchor="start", color=BLUE),
              fk.note(x, 318, "rms length: V = Vm/√2 at angle θ", 12, anchor="start", color=BLUE)])
    write("ec6-rotating", svg(620, 455, "\n".join(o)))


def _series_panel(o, ox, oy, title, vl, vc, R=80):
    """Series phasor diagram: I along +x; VR along I, VL up, VC down (screen y down)."""
    o.append(fk.note(ox + 85, oy - 130, title, 13, weight="600"))
    o.append(fk.vec(ox, oy, ox + 150, oy, GREEN, 2.0))
    o.append(fk.note(ox + 154, oy + 14, "I", 13, anchor="start", color=GREEN))
    o.append(fk.vec(ox, oy, ox + R, oy, ORANGE, 2.6))
    o.append(fk.note(ox + R / 2 + 10, oy + (16 if vl >= vc else -12), "VR", 12, color=ORANGE))
    x, y = ox + R, oy
    if vl:
        o.append(fk.vec(x, y, x, y - vl, PURPLE, 2.4))
        if vc:
            o.append(fk.note(x - 8, y - vl + 18, "VL", 12, anchor="end", color=PURPLE))
        else:
            o.append(fk.note(x + 8, y - vl / 2, "VL", 12, anchor="start", color=PURPLE))
    if vc:
        sx = x + (14 if vl else 0)
        sy = y - vl if vl else y
        if vl:
            o.append(fk.cline(x, y - vl, sx, y - vl, GRAY, 1, dash="3 3"))
        o.append(fk.vec(sx, sy, sx, sy + vc, TEAL, 2.4))
        o.append(fk.note(sx + 8, sy + vc / 2 + (0 if not vl else 10), "VC", 12, anchor="start", color=TEAL))
    ny = oy - vl + vc
    o.append(fk.vec(ox, oy, x, ny, RED, 2.6))
    ang = math.degrees(math.atan2(oy - ny, R))
    o.append(arc(ox, oy, 30, min(0, ang), max(0, ang)))
    o.append(fk.note(ox + 36, oy + (-10 if ang > 0 else 12), "φ", 13, anchor="start"))
    o.append(fk.note(ox + R / 2 - 14, (oy + ny) / 2 + (-12 if ang > 0 else 12), "V", 13, anchor="end", color=RED))


def fig_series_diagrams():
    o = []
    _series_panel(o, 30, 140, "series RL", 90, 0)
    _series_panel(o, 260, 140, "series RC", 0, 90)
    _series_panel(o, 490, 140, "series RLC (VL > VC)", 115, 55)
    o.append(fk.note(115, 262, "I lags V by φ = tan⁻¹(XL/R)", 12, color=RED))
    o.append(fk.note(345, 262, "I leads V by tan⁻¹(XC/R)", 12, color=RED))
    o.append(fk.note(575, 262, "VL and VC partly cancel:", 12, color=RED))
    o.append(fk.note(575, 280, "V = √(VR² + (VL − VC)²)", 12, color=RED))
    write("ec6-series-diagrams", svg(700, 300, "\n".join(o)))


def fig_parallel_diagram():
    o = []
    # small circuit
    y1, y2 = 50, 190
    xs = 50
    o.append(fk.source(xs, 120))
    o.append(fk.cline(xs, y1, xs, 102)); o.append(fk.cline(xs, 138, xs, y2))
    o.append(fk.cline(xs, y1, 290, y1)); o.append(fk.cline(xs, y2, 290, y2))
    o.append(fk.note(xs - 24, 120, "V", 13, anchor="end", color=BLUE))
    for x, kind, lab, col in ((130, "R", "IR", ORANGE), (210, "L", "IL", PURPLE), (290, "C", "IC", TEAL)):
        if kind == "R":
            o.append(fk.cline(x, y1, x, 95)); o.append(fk.resistor_v(x, 95, 145)); o.append(fk.cline(x, 145, x, y2))
        elif kind == "L":
            o.append(fk.cline(x, y1, x, 95)); o.append(fk.coil_v(x, 95, 145)); o.append(fk.cline(x, 145, x, y2))
        else:
            o.append(fk.cline(x, y1, x, 115)); o.append(fk.cap_v(x, 120)); o.append(fk.cline(x, 125, x, y2))
        o.append(fk.vec(x, 62, x, 84, col, 1.8, head=7))
        o.append(fk.note(x + 8, 72, lab, 12, anchor="start", color=col))
        o.append(fk.note(x + 16, 120, kind, 12, anchor="start"))
    o.append(fk.dot(130, y1)); o.append(fk.dot(210, y1)); o.append(fk.dot(130, y2)); o.append(fk.dot(210, y2))
    # phasor diagram
    ox, oy = 380, 140
    o.append(fk.vec(ox, oy, ox + 250, oy, BLUE, 2.0))
    o.append(fk.note(ox + 254, oy + 14, "V (reference)", 12, anchor="start", color=BLUE))
    o.append(fk.vec(ox, oy, ox + 140, oy, ORANGE, 2.6))
    o.append(fk.note(ox + 70, oy + 16, "IR", 12, color=ORANGE))
    o.append(fk.vec(ox + 140, oy, ox + 140, oy - 100, TEAL, 2.4))
    o.append(fk.note(ox + 132, oy - 75, "IC (90° ahead)", 12, anchor="end", color=TEAL))
    o.append(fk.vec(ox + 154, oy - 100, ox + 154, oy - 40, PURPLE, 2.4))
    o.append(fk.cline(ox + 140, oy - 100, ox + 154, oy - 100, GRAY, 1, dash="3 3"))
    o.append(fk.note(ox + 162, oy - 30, "IL (90° behind)", 12, anchor="start", color=PURPLE))
    o.append(fk.vec(ox, oy, ox + 154, oy - 40, RED, 2.6))
    o.append(fk.note(ox + 60, oy - 34, "I", 13, color=RED))
    o.append(fk.note(ox + 130, 215, "I = √(IR² + (IC − IL)²)", 12, color=RED))
    o.append(fk.note(ox + 130, 233, "here IC > IL, so I leads V", 12))
    write("ec6-parallel-diagram", svg(740, 250, "\n".join(o)))


def fig_node_circuit():
    d = D()
    d += (s := elm.SourceSin().up().label("10 V at 0°"))
    d += elm.Resistor().right().label("2 Ω")
    d += (a := elm.Dot().label("a", loc="top"))
    d += elm.Capacitor().down().label("−j4 Ω", loc="bottom")
    d += (b := elm.Dot())
    d += elm.Line().left().tox(s.start)
    d += elm.Line().at(a.center).right().length(2.6)
    d += elm.Resistor().down().label("4 Ω (load)", loc="bottom")
    d += elm.Line().left().tox(b.center)
    d += elm.Ground().at(b.center)
    save_d("ec6-node-circuit", d)


def fig_mesh_circuit():
    d = D()
    d += (s := elm.SourceSin().up().label("10 V at 0°"))
    d += elm.Resistor().right().label("2 Ω")
    d += (a := elm.Dot())
    d += elm.Inductor2().down().label("j2 Ω", loc="top")
    d += (b := elm.Dot())
    d += elm.Line().left().tox(s.start)
    d += elm.Capacitor().at(a.center).right().label("−j2 Ω")
    d += elm.Resistor().down().label("2 Ω (load)", loc="bottom")
    d += elm.Line().left().tox(b.center)
    d += elm.Label().at((1.3, 1.3)).label("I1 ↻")
    d += elm.Label().at((3.95, 1.3)).label("I2 ↻")
    save_d("ec6-mesh-circuit", d)


def _open_pair(d, n, b, lab):
    d += elm.Line().at(n.center).right().length(1.4)
    d += (t1 := elm.Dot(open=True))
    d += elm.Line().at(b.center).right().length(1.4)
    d += (t2 := elm.Dot(open=True))
    d += elm.Label().at((t1.center[0] + 0.15, (t1.center[1] + t2.center[1]) / 2)).label(lab, halign="left")


def fig_thevenin_steps():
    d = D()
    # panel 1: load removed, open-circuit voltage
    d += (s := elm.SourceSin().up().label("10 V at 0°"))
    d += elm.Resistor().right().label("2 Ω")
    d += (n := elm.Dot())
    d += elm.Capacitor().down().label("−j4", loc="bottom")
    d += (b := elm.Dot())
    d += elm.Line().left().tox(s.start)
    _open_pair(d, n, b, "Vth")
    d += elm.Label().at((2.0, -1.0)).label("1. remove load: Vth = 8 − j4 V", halign="center", valign="center")
    # panel 2: source killed
    x0 = 9.2
    d += elm.Line().at((x0, 0)).up().length(2.6)
    d += elm.Resistor().right().label("2 Ω")
    d += (n2 := elm.Dot())
    d += elm.Capacitor().down().label("−j4", loc="bottom")
    d += (b2 := elm.Dot())
    d += elm.Line().left().tox(x0)
    _open_pair(d, n2, b2, "Zth")
    d += elm.Label().at((x0 - 0.2, 1.3)).label("source shorted", halign="right")
    d += elm.Label().at((x0 + 2.0, -1.0)).label("2. kill source: Zth = 1.6 − j0.8 Ω", halign="center", valign="center")
    # panel 3: Thevenin equivalent with load
    x1 = 17.2
    d += elm.SourceSin().at((x1, 0)).up().label("8 − j4 V")
    d += elm.ResistorIEC().right().label("1.6 − j0.8 Ω")
    d += elm.Dot()
    d += elm.Resistor().down().label("4 Ω", loc="bottom")
    d += elm.Line().left().tox(x1)
    d += elm.Label().at((x1 + 1.3, -0.8)).label("3. reconnect: Va = 6 − j2 V", halign="center", valign="center")
    save_d("ec6-thevenin-steps", d)


def fig_power_wave():
    o = []
    phi = math.radians(60)
    vm, im = 1.0, 0.8
    X, Y, parts = fk.axes(50, 30, 520, 230, 0, 2.5 * math.pi, -1.1, 1.1, "ωt", "")
    o.extend(parts)

    def p(x):
        return vm * math.cos(x) * im * math.cos(x - phi)
    # shade negative parts of p
    n = 400
    seg = []
    for k in range(n + 1):
        x = 2.5 * math.pi * k / n
        if p(x) < 0:
            seg.append((X(x), Y(p(x))))
        elif seg:
            o.append(fk.polygon([(seg[0][0], Y(0))] + seg + [(seg[-1][0], Y(0))], RED, RED, 0.25, 0.5))
            seg = []
    if seg:
        o.append(fk.polygon([(seg[0][0], Y(0))] + seg + [(seg[-1][0], Y(0))], RED, RED, 0.25, 0.5))
    o.append(fk.poly(fk.curve(lambda x: vm * math.cos(x), 0, 2.5 * math.pi, X, Y), BLUE, 1.6))
    o.append(fk.poly(fk.curve(lambda x: im * math.cos(x - phi), 0, 2.5 * math.pi, X, Y), ORANGE, 1.6))
    o.append(fk.poly(fk.curve(p, 0, 2.5 * math.pi, X, Y, n=300), PURPLE, 2.8))
    avg = vm * im / 2 * math.cos(phi)
    o.append(fk.cline(X(0), Y(avg), X(2.5 * math.pi), Y(avg), GREEN, 1.6, dash="6 4"))
    x0 = X(2.5 * math.pi) + 24
    o.append(fk.note(x0, Y(0.95), "v", 13, anchor="start", color=BLUE))
    o.append(fk.note(x0, Y(0.75), "i (lags v by φ = 60°)", 12, anchor="start", color=ORANGE))
    o.append(fk.note(x0, Y(0.5), "p = v·i", 13, anchor="start", color=PURPLE))
    o.append(fk.note(x0, Y(0.3), "average P = VI cos φ", 12, anchor="start", color=GREEN))
    o.append(fk.note(x0, Y(-0.25), "shaded: p < 0,", 12, anchor="start", color=RED))
    o.append(fk.note(x0, Y(-0.25) + 16, "energy goes back", 12, anchor="start", color=RED))
    o.append(fk.note(x0, Y(-0.25) + 32, "to the source", 12, anchor="start", color=RED))
    o.append(fk.note(X(math.pi), 282, "p repeats twice for every one cycle of v", 12))
    write("ec6-power-wave", svg(760, 298, "\n".join(o)))


def fig_power_rlc():
    o = []
    cases = [("pure R (φ = 0)", 0.0, "average = VI"), ("pure L (φ = 90°, i lags)", 90.0, "average = 0"),
             ("pure C (φ = −90°, i leads)", -90.0, "average = 0")]
    for k, (title, ph, avgtxt) in enumerate(cases):
        ox = 15 + k * 235
        phi = math.radians(ph)
        o.append(fk.note(ox + 105, 16, title, 12, weight="600"))
        X, Y, parts = fk.axes(ox + 10, 36, 190, 150, 0, 2 * math.pi, -1.1, 1.1, "ωt", "")
        o.extend(parts)

        def p(x, phi=phi):
            return math.cos(x) * 0.75 * math.cos(x - phi)
        o.append(fk.poly(fk.curve(math.cos, 0, 2 * math.pi, X, Y), BLUE, 1.2))
        o.append(fk.poly(fk.curve(lambda x, phi=phi: 0.75 * math.cos(x - phi), 0, 2 * math.pi, X, Y), ORANGE, 1.2))
        o.append(fk.poly(fk.curve(p, 0, 2 * math.pi, X, Y), PURPLE, 2.6))
        avg = 0.375 * math.cos(phi)
        o.append(fk.cline(X(0), Y(avg), X(2 * math.pi), Y(avg), GREEN, 1.6, dash="6 4"))
        o.append(fk.note(ox + 105, 212, avgtxt, 12, color=GREEN))
    o.append(fk.note(352, 238, "blue v, orange i, purple p = v·i; dashed green = average power", 12))
    write("ec6-power-rlc", svg(710, 252, "\n".join(o)))


def fig_current_split():
    o = []
    ox, oy = 70, 70
    phi = 40
    il = 220
    o.append(fk.vec(ox, oy, ox + 330, oy, BLUE, 2.4))
    o.append(fk.note(ox + 334, oy, "V (reference)", 12, anchor="start", color=BLUE))
    ix, iy = pol(ox, oy, il, -phi)
    o.append(fk.vec(ox, oy, ix, iy, RED, 2.6))
    o.append(fk.note(ix + 8, iy + 6, "I", 13, anchor="start", color=RED))
    o.append(fk.cline(ix, iy, ix, oy, GRAY, 1.2, dash="4 3"))
    o.append(fk.vec(ox, oy + 4, ix, oy + 4, GREEN, 3.0))
    o.append(fk.note((ox + ix) / 2, oy - 12, "I cos φ: in step with V (working part)", 12, color=GREEN))
    o.append(fk.vec(ix + 18, oy, ix + 18, iy, ORANGE, 3.0))
    o.append(fk.note(ix + 26, (oy + iy) / 2, "I sin φ: 90° behind V", 12, anchor="start", color=ORANGE))
    o.append(fk.note(ix + 26, (oy + iy) / 2 + 16, "(reactive part)", 12, anchor="start", color=ORANGE))
    o.append(arc(ox, oy, 50, -phi, 0))
    o.append(fk.note(ox + 58, oy + 18, "φ", 13, anchor="start"))
    o.append(fk.note(300, 236, "Multiply each part by V:", 12))
    o.append(fk.note(300, 256, "P = VI cos φ (W);  Q = VI sin φ (VAR);  S = VI (VA)", 13, weight="600"))
    write("ec6-current-split", svg(640, 275, "\n".join(o)))


def fig_pf_correction():
    o = []
    ox, oy = 60, 275
    P = 300
    q1 = P * 4 / 3 * 0.55
    q2 = P * 0.4843 * 0.55
    # before
    o.append(fk.polygon([(ox, oy), (ox + P, oy), (ox + P, oy - q1)], RED, RED, 0.06, 1.6))
    o.append(fk.polygon([(ox, oy), (ox + P, oy), (ox + P, oy - q2)], GREEN, GREEN, 0.12, 1.6))
    o.append(fk.note(ox + P / 2, oy + 16, "P (unchanged)", 12))
    o.append(fk.vec(ox + P + 26, oy - q2, ox + P + 26, oy - q1, TEAL, 2.4))
    o.append(fk.note(ox + P + 34, oy - (q1 + q2) / 2, "QC = P(tan φ1 − tan φ2)", 12, anchor="start", color=TEAL))
    o.append(fk.note(ox + P + 34, oy - (q1 + q2) / 2 + 16, "supplied by the capacitor", 12, anchor="start", color=TEAL))
    o.append(fk.note(ox + P + 10, oy - q2 / 2, "Q2", 12, anchor="start", color=GREEN))
    o.append(fk.note(ox + P - 8, oy - q1 * 0.72, "Q1", 12, anchor="end", color=RED))
    o.append(fk.note(ox + P / 2 - 20, oy - q1 / 2 - 22, "S1 (before)", 12, anchor="end", color=RED))
    o.append(fk.note(ox + P / 2 + 40, oy - q2 / 2 + 2, "S2 (after)", 12, anchor="start", color=GREEN))
    a1 = math.degrees(math.atan2(q1, P))
    a2 = math.degrees(math.atan2(q2, P))
    o.append(arc(ox, oy, 70, 0, a1, RED)); o.append(arc(ox, oy, 50, 0, a2, GREEN))
    o.append(fk.note(ox + 76, oy - 34, "φ1", 12, anchor="start", color=RED))
    o.append(fk.note(ox + 56, oy - 10, "φ2", 12, anchor="start", color=GREEN))
    o.append(fk.note(360, 22, "Same P, smaller Q, so smaller S and a smaller line current", 13, weight="600"))
    write("ec6-pf-correction", svg(700, 305, "\n".join(o)))


def fig_star_vl():
    o = []
    ox, oy, r = 200, 170, 120
    van = pol(ox, oy, r, 0)
    vbn = pol(ox, oy, r, -120)
    vcn = pol(ox, oy, r, 120)
    mvb = pol(ox, oy, r, 60)
    vab = pol(ox, oy, r * math.sqrt(3), 30)
    o.append(fk.vec(ox, oy, *van, BLUE, 2.4)); o.append(fk.note(van[0] + 6, van[1] + 14, "VAN", 12, anchor="start", color=BLUE))
    o.append(fk.vec(ox, oy, *vbn, BLUE, 2.4)); o.append(fk.note(vbn[0] - 6, vbn[1] + 8, "VBN", 12, anchor="end", color=BLUE))
    o.append(fk.vec(ox, oy, *vcn, GRAY, 1.6)); o.append(fk.note(vcn[0] - 6, vcn[1] - 6, "VCN", 12, anchor="end", color=GRAY))
    o.append(fk.vec(ox, oy, *mvb, ORANGE, 2.0, dash=True)); o.append(fk.note(mvb[0] - 8, mvb[1] - 6, "−VBN", 12, anchor="end", color=ORANGE))
    o.append(fk.cline(van[0], van[1], vab[0], vab[1], ORANGE, 1.2, dash="4 3"))
    o.append(fk.cline(mvb[0], mvb[1], vab[0], vab[1], GRAY, 1.0, dash="4 3"))
    o.append(fk.vec(ox, oy, *vab, RED, 2.8)); o.append(fk.note(vab[0] + 8, vab[1] - 4, "VAB = VAN − VBN", 12, anchor="start", color=RED))
    o.append(arc(ox, oy, 40, 0, 30)); o.append(fk.note(ox + 46, oy - 12, "30°", 11, anchor="start"))
    o.append(arc(ox, oy, 26, 30, 60)); o.append(fk.note(ox + 18, oy - 36, "30°", 11, anchor="start"))
    x = 560
    o.extend([fk.note(x, 60, "Each phase arrow has length Vph.", 12, anchor="start"),
              fk.note(x, 80, "−VBN is 60° from VAN.", 12, anchor="start"),
              fk.note(x, 100, "Each adds Vph cos 30° along", 12, anchor="start"),
              fk.note(x, 120, "the red diagonal:", 12, anchor="start"),
              fk.note(x, 146, "VL = 2 Vph cos 30° = √3 Vph", 13, anchor="start", color=RED, weight="600"),
              fk.note(x, 176, "VAB leads VAN by 30°.", 12, anchor="start")])
    write("ec6-star-vl", svg(800, 300, "\n".join(o)))


def fig_ac_maxpower():
    o = []
    y1, y2 = 60, 180
    o.append(fk.source(60, 120)); o.append(fk.note(30, 120, "Vth", 13, anchor="end", color=BLUE))
    o.append(fk.cline(60, y1, 60, 102)); o.append(fk.cline(60, 138, 60, y2))
    o.append(fk.cline(60, y1, 110, y1))
    o.append(fk.tbox(110, y1 - 16, 250, y1 + 16, ["Rth + jXth"], ORANGE))
    o.append(fk.cline(250, y1, 330, y1)); o.append(fk.cline(60, y2, 330, y2))
    o.append(fk.dot(330, y1)); o.append(fk.dot(330, y2))
    o.append(fk.rbox(90, 30, 280, 200, GRAY, dash="5 4", r=8))
    o.append(fk.note(185, 215, "the rest of the circuit (Thevenin)", 11, color=GRAY))
    o.append(fk.cline(330, y1, 400, y1)); o.append(fk.cline(330, y2, 400, y2))
    o.append(fk.cline(400, y1, 400, 98)); o.append(fk.cline(400, 142, 400, y2))
    o.append(fk.tbox(355, 98, 445, 142, ["RL + jXL"], GREEN))
    o.append(fk.note(400, 215, "load", 11, color=GREEN))
    o.append(fk.vec(290, y1 - 12, 320, y1 - 12, RED, 1.8, head=7)); o.append(fk.note(305, y1 - 26, "I", 12, color=RED))
    x = 480
    o.extend([fk.note(x, 60, "Step 1: cancel the reactance", 12, anchor="start", weight="600"),
              fk.note(x, 78, "XL = −Xth  (smallest bottom)", 12, anchor="start"),
              fk.note(x, 110, "Step 2: match the resistance", 12, anchor="start", weight="600"),
              fk.note(x, 128, "RL = Rth  (the DC result)", 12, anchor="start"),
              fk.note(x, 162, "ZL = Zth*  (conjugate)", 13, anchor="start", color=GREEN, weight="600"),
              fk.note(x, 182, "Pmax = |Vth|² / (4 Rth)", 13, anchor="start", color=GREEN)])
    write("ec6-ac-maxpower", svg(720, 230, "\n".join(o)))


def lamp(x, y, r=14, glow=0, color=CC):
    out = []
    if glow:
        out.append(fk.circle(x, y, r + glow, ORANGE, ORANGE, 0.22, 0.5))
    out.append(fk.circle(x, y, r, color))
    d = r * 0.7
    out.append(fk.cline(x - d, y - d, x + d, y + d, color, 1.4))
    out.append(fk.cline(x - d, y + d, x + d, y - d, color, 1.4))
    return "\n".join(out)


def fig_lamps():
    o = []
    # left: two lamps in series
    o.append(fk.note(170, 18, "40 W and 60 W lamps in series", 13, weight="600"))
    y1, y2 = 60, 170
    o.append(fk.source(40, 115)); o.append(fk.note(14, 115, "V", 13, anchor="end"))
    o.append(fk.cline(40, y1, 40, 97)); o.append(fk.cline(40, 133, 40, y2))
    o.append(fk.cline(40, y1, 110, y1)); o.append(lamp(130, y1, glow=12)); o.append(fk.cline(144, y1, 220, y1))
    o.append(lamp(240, y1, glow=4)); o.append(fk.cline(254, y1, 300, y1))
    o.append(fk.cline(300, y1, 300, y2)); o.append(fk.cline(40, y2, 300, y2))
    o.append(fk.note(130, 96, "40 W: R = V²/40", 11, color=ORANGE)); o.append(fk.note(130, 111, "(larger R) brighter", 11, color=ORANGE))
    o.append(fk.note(240, 96, "60 W: R = V²/60", 11)); o.append(fk.note(240, 111, "(smaller R) dimmer", 11))
    o.append(fk.note(170, 192, "same current I in both, so P = I²R is bigger in the bigger R", 11))
    o.append(fk.note(170, 210, "total = 40×60/(40+60) = 24 W", 12, color=RED, weight="600"))
    # right: lamp + choke and its phasor triangle
    bx = 380
    o.append(fk.note(bx + 150, 18, "100 V, 60 W lamp + choke on 230 V", 13, weight="600"))
    o.append(fk.source(bx + 20, 115)); o.append(fk.note(bx - 4, 115, "230 V", 12, anchor="end"))
    o.append(fk.cline(bx + 20, y1, bx + 20, 97)); o.append(fk.cline(bx + 20, 133, bx + 20, y2))
    o.append(fk.cline(bx + 20, y1, bx + 70, y1)); o.append(lamp(bx + 84, y1, glow=6)); o.append(fk.cline(bx + 98, y1, bx + 130, y1))
    o.append(fk.coil_h(bx + 130, bx + 190, y1)); o.append(fk.cline(bx + 190, y1, bx + 210, y1))
    o.append(fk.cline(bx + 210, y1, bx + 210, y2)); o.append(fk.cline(bx + 20, y2, bx + 210, y2))
    o.append(fk.note(bx + 84, 90, "100 V", 11, color=ORANGE)); o.append(fk.note(bx + 160, 90, "207 V", 11, color=PURPLE))
    # triangle
    tx, ty = bx + 240, 175
    o.append(fk.vec(tx, ty, tx + 60, ty, ORANGE, 2.4)); o.append(fk.note(tx + 30, ty + 14, "100 (lamp)", 11, color=ORANGE))
    o.append(fk.vec(tx + 60, ty, tx + 60, ty - 124, PURPLE, 2.4)); o.append(fk.note(tx + 66, ty - 60, "207 (choke)", 11, anchor="start", color=PURPLE))
    o.append(fk.vec(tx, ty, tx + 60, ty - 124, RED, 2.4)); o.append(fk.note(tx + 20, ty - 80, "230", 11, anchor="end", color=RED))
    o.append(fk.note(bx + 120, 210, "√(230² − 100²) = 207 V, not 130 V", 12, color=RED, weight="600"))
    write("ec6-lamps", svg(770, 225, "\n".join(o)))


FIGS = {"ec6-phasors": fig_phasors, "ec6-triangle": fig_triangle}
FIGS.update({
    "ec6-shape-keeps": fig_shape_keeps, "ec6-rms": fig_rms, "ec6-rotating": fig_rotating,
    "ec6-series-diagrams": fig_series_diagrams, "ec6-parallel-diagram": fig_parallel_diagram,
    "ec6-node-circuit": fig_node_circuit, "ec6-mesh-circuit": fig_mesh_circuit, "ec6-thevenin-steps": fig_thevenin_steps,
    "ec6-power-wave": fig_power_wave, "ec6-power-rlc": fig_power_rlc, "ec6-current-split": fig_current_split,
    "ec6-pf-correction": fig_pf_correction, "ec6-star-vl": fig_star_vl, "ec6-ac-maxpower": fig_ac_maxpower,
    "ec6-lamps": fig_lamps,
})



if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
