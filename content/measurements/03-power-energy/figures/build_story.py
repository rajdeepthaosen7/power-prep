"""Figures of Measurements Ch 3 (power and energy), drawn fresh and narrow enough for a phone.
Run: python3 build_story.py [keys]
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import *  # noqa: E402,F401,F403

write = writer(os.path.dirname(os.path.abspath(__file__)))


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def arc(cx, cy, r, a0, a1, color=CC, width=1.4):
    n = 30
    return poly([pol(cx, cy, r, a0 + (a1 - a0) * k / n) for k in range(n + 1)], color, width)


def phasor(cx, cy, r, deg, lab, color, dl=14, size=13, dash=False):
    x, y = pol(cx, cy, r, deg)
    lx, ly = pol(cx, cy, r + dl, deg)
    return vec(cx, cy, x, y, color, 2.2, dash) + note(lx, ly, lab, size, color=color)


def wattmeter():
    W, H = 420, 250
    o = [cline(30, 60, 90, 60, CC, 2), coil_h(90, 190, 60, 4, RED), cline(190, 60, 340, 60, CC, 2)]
    o.append(cline(340, 60, 340, 90, CC, 2) + tbox(306, 90, 374, 150, ["load"], CC, GREEN, 13) + cline(340, 150, 340, 190, CC, 2) + cline(340, 190, 30, 190, CC, 2))
    o.append(dot(236, 60) + dot(236, 190) + cline(236, 60, 236, 72, BLUE, 1.6) + coil_v(236, 72, 112, 3, BLUE)
             + resistor_v(236, 116, 172, BLUE) + cline(236, 112, 236, 116, BLUE) + cline(236, 172, 236, 190, BLUE))
    o.append(note(140, 16, "current coil (CC)", 13, color=RED, weight="bold"))
    o.append(note(140, 34, "fixed, thick wire, in series", 11.5, color=RED))
    o.append(note(224, 92, "pressure coil (PC)", 12, "end", BLUE, "bold"))
    o.append(note(224, 108, "moving, fine wire", 11.5, "end", BLUE))
    o.append(note(224, 144, "big series resistor", 11.5, "end", BLUE))
    o.append(note(24, 125, "supply", 12, "start"))
    o.append(note(210, 222, "The CC feels the load current i, the PC feels the load voltage v.", 11.5))
    o.append(note(210, 240, "Torque ∝ v × i: the pointer shows the average power.", 11.5, weight="bold"))
    write("me3-wattmeter", svg(W, H, *o))


def pc_sides():
    W, H = 420, 400
    o = []
    for k, (ttl, side) in enumerate((("1. PC on the supply side", 0), ("2. PC on the load side", 1))):
        y = 28 + 196 * k
        o.append(note(210, y - 12, ttl, 13, weight="bold"))
        o.append(cline(30, y + 24, 130, y + 24, CC, 2) + coil_h(130, 210, y + 24, 4, RED) + cline(210, y + 24, 350, y + 24, CC, 2))
        o.append(cline(350, y + 24, 350, y + 44, CC, 2) + tbox(320, y + 44, 380, y + 90, ["load"], CC, GREEN, 13) + cline(350, y + 90, 350, y + 112, CC, 2)
                 + cline(350, y + 112, 30, y + 112, CC, 2))
        x = 90 if side == 0 else 256
        o.append(dot(x, y + 24) + dot(x, y + 112) + cline(x, y + 24, x, y + 40, BLUE) + resistor_v(x, y + 40, y + 96, BLUE) + cline(x, y + 96, x, y + 112, BLUE))
        o.append(note(170, y + 42, "CC", 12, color=RED) + note(x + 14, y + 68, "PC", 12, "start", BLUE))
        if side == 0:
            o.append(lines(210, y + 134, ["PC voltage = load + the small drop in the CC.", "Extra reading: the CC's own loss I²R."], 12))
        else:
            o.append(lines(210, y + 134, ["CC current = load + the small PC current.", "Extra reading: the PC's own loss V²/R."], 12))
    write("me3-pc-sides", svg(W, H, *o))


def pc_phasor():
    W, H = 420, 228
    cx, cy = 60, 60
    o = [phasor(cx, cy, 250, 0, "V", CC), phasor(cx, cy, 210, -12, "", BLUE), phasor(cx, cy, 130, -52, "I", RED)]
    x, y = pol(cx, cy, 218, -12)
    o.append(note(x + 4, y + 8, "current of the PC", 12, "start", BLUE))
    o.append(arc(cx, cy, 130, 0, -12, ORANGE, 2) + note(cx + 146, cy + 16, "β", 14, color=ORANGE))
    o.append(arc(cx, cy, 70, 0, -52, CC, 1.6) + note(cx + 64, cy + 48, "φ", 14, "start"))
    o.append(arc(cx, cy, 100, -12, -52, GREEN, 1.8) + note(cx + 90, cy + 58, "φ − β", 13, "start", GREEN))
    o.append(note(210, 196, "The coil lags V by β, so it is closer to I than V is.", 12))
    o.append(note(210, 214, "Smaller angle, bigger cosine: the meter reads high.", 12, weight="bold"))
    write("me3-pc-phasor", svg(W, H, *o))


def two_circuit():
    W, H = 420, 265
    o = []
    ys = {"R": 50, "Y": 120, "B": 190}
    for k, y in ys.items():
        o.append(note(24, y, k, 14, weight="bold"))
        if k == "B":
            o.append(cline(40, y, 330, y, CC, 2))
        else:
            o.append(cline(40, y, 90, y, CC, 2) + coil_h(90, 150, y, 3, RED) + cline(150, y, 330, y, CC, 2))
    o.append(tbox(330, 34, 396, 206, ["3-phase", "load", "(any)"], CC, GREEN, 13))
    for x, y, lab in ((190, 50, "W1"), (270, 120, "W2")):
        o.append(dot(x, y) + dot(x, 190) + cline(x, y, x, y + 16, BLUE))
        y2 = 174
        y1 = y + 16
        # hop over line Y for W1
        if lab == "W1":
            o.append(cline(x, y1, x, 112, BLUE) + path(f"M {x} 112 a 8 8 0 0 1 0 16", BLUE) + resistor_v(x, 128, y2, BLUE) + cline(x, y2, x, 190, BLUE))
        else:
            o.append(resistor_v(x, y1, y2, BLUE) + cline(x, y2, x, 190, BLUE))
    o.append(note(120, 28, "W1 current coil", 12, color=RED) + note(120, 98, "W2 current coil", 12, color=RED))
    o.append(note(180, 78, "W1 PC", 12, "end", BLUE) + note(280, 152, "W2 PC", 12, "start", BLUE))
    o.append(note(210, 224, "Line B has no current coil; both pressure coils end on it.", 12))
    o.append(note(210, 244, "W1 + W2 = total power, balanced load or not.", 12, weight="bold"))
    write("me3-two-circuit", svg(W, H, *o))


def two_phasor():
    W, H = 420, 372
    cx, cy = 200, 160
    phi = 20
    o = []
    for a, lab in ((90, "V_R"), (-30, "V_Y"), (210, "V_B")):
        o.append(phasor(cx, cy, 100, a, lab.replace("_", ""), CC, 14, 12))
    # reference turned so that V_R points up: V_RB lags V_R by 30, V_YB lags V_R by 90
    o.append(phasor(cx, cy, 150, 60, "", BLUE))
    x, y = pol(cx, cy, 150, 60)
    o.append(note(x + 6, y - 6, "VRB", 13, "start", BLUE, "bold"))
    o.append(phasor(cx, cy, 150, 0, "", BLUE))
    o.append(note(cx + 158, cy, "VYB", 13, "start", BLUE, "bold"))
    o.append(phasor(cx, cy, 74, 90 - phi, "", RED) + phasor(cx, cy, 74, -30 - phi, "", RED))
    x, y = pol(cx, cy, 74, 90 - phi)
    o.append(note(x + 4, y - 9, "IR", 12, color=RED, weight="bold"))
    x, y = pol(cx, cy, 74, -30 - phi)
    o.append(note(x + 10, y + 10, "IY", 12, color=RED, weight="bold"))
    o.append(arc(cx, cy, 50, 90 - phi, 60, GREEN, 3) + arc(cx, cy, 40, 0, -30 - phi, ORANGE, 3))
    o.append(note(210, 288, "W1 uses VRB and IR: angle 30° − φ", 12, color=GREEN, weight="bold"))
    o.append(note(210, 306, "W2 uses VYB and IY: angle 30° + φ", 12, color=ORANGE, weight="bold"))
    o.append(note(210, 332, "Each current lags its own phase voltage by φ.", 12))
    o.append(note(210, 348, "VRB = VR − VB lags VR by 30°; VYB = VY − VB leads VY by 30°.", 11.5))
    write("me3-two-phasor", svg(W, H, *o))


def two_curve():
    W, H = 420, 265
    X, Y, p = axes(48, 26, 310, 180, 0, 90, -0.62, 1.12)
    o = list(p)
    o.append(note(56, 14, "reading ÷ (VL IL)", 12, "start") + note(384, Y(0), "φ", 14))
    o.append(poly(curve(lambda d: math.cos(math.radians(30 - d)), 0, 90, X, Y), GREEN, 2.6))
    o.append(poly(curve(lambda d: math.cos(math.radians(30 + d)), 0, 90, X, Y), ORANGE, 2.6))
    for d, lab in ((30, "30°"), (60, "60°"), (90, "90°")):
        o.append(cline(X(d), Y(0) - 3, X(d), Y(0) + 3, CC, 1.2) + cline(X(d), Y(-0.55), X(d), Y(1.02), GRAY, 1, "3 4"))
    o.append(note(X(75), Y(0.92), "W1", 13, color=GREEN, weight="bold") + note(X(20), Y(0.42), "W2", 13, color=ORANGE, weight="bold"))
    o.append(note(X(62), Y(0) - 12, "W2 = 0", 12, "start", ORANGE))
    for d, a, b in ((2, "φ = 0", "pf 1"), (30, "30°", "pf 0.866"), (60, "60°", "pf 0.5"), (88, "90°", "pf 0")):
        o.append(lines(X(d), 216, [a, b], 12))
    o.append(note(210, 252, "equal          2 : 1          one zero          equal, opposite", 12) if False else
             note(X(2) + 4, 250, "equal", 12, weight="bold") + note(X(30), 250, "2 : 1", 12, weight="bold")
             + note(X(60), 250, "one zero", 12, weight="bold") + note(X(86), 250, "opposite", 12, weight="bold"))
    write("me3-twowatt", svg(W, H, *o))


def energy_build():
    W, H = 440, 420
    o = [note(220, 14, "Induction energy meter, seen from the front", 13, weight="bold")]
    f = lambda x: 142 + (x - 180) * 0.82          # squeeze the electromagnets to the left of the spindle
    # shunt magnet (E shape, on top)
    o.append(polygon([(f(x), y) for x, y in ((110, 40), (250, 40), (250, 150), (226, 150), (226, 66), (192, 66), (192, 178), (168, 178), (168, 66),
                                              (134, 66), (134, 150), (110, 150))], CC, BLUE, 0.25))
    for k in range(6):
        y = 82 + 13 * k
        o.append(cline(f(162), y, f(198), y + 4, BLUE, 3))
    o.append(rbox(f(160), 160, f(200), 170, ORANGE, ORANGE, 0.5) + cline(f(200), 165, 226, 148, ORANGE, 1.2))
    o.append(lines(230, 134, ["copper shading band:", "sets the 90° lag"], 12, "start", ORANGE))
    o.append(lines(222, 56, ["shunt magnet: many fine", "turns across the supply", "(flux ∝ V, 90° behind V)"], 12, "start", BLUE))
    # disc, seen edge-on, with its spindle in the middle
    o.append(f'<rect x="66" y="190" width="332" height="7" fill="{GRAY}" stroke="{CC}" stroke-width="1"/>')
    o.append(note(20, 176, "aluminium", 12, "start") + note(20, 210, "disc", 12, "start"))
    # series magnet (U, below)
    o.append(polygon([(f(x), y) for x, y in ((130, 210), (156, 210), (156, 272), (204, 272), (204, 210), (230, 210), (230, 298), (130, 298))], CC, RED, 0.25))
    for x in (128, 202):
        for k in range(3):
            y = 230 + 12 * k
            o.append(cline(f(x), y, f(x + 30), y + 4, RED, 5))
    o.append(lines(40, 322, ["series magnet: few thick turns", "in the load line (flux ∝ I)"], 12, "start", RED))
    o.append(polygon([(336, 184), (336, 172), (420, 172), (420, 216), (336, 216), (336, 204), (406, 204), (406, 184)], CC, PURPLE, 0.35))
    o.append(lines(378, 234, ["brake magnet", "(permanent)"], 12, color=PURPLE))
    o.append(cline(232, 197, 232, 268, CC, 3) + tbox(196, 268, 268, 300, ["register", "(kWh)"], CC, None, 11))
    o.append(note(242, 234, "spindle", 12, "start"))
    o.append(note(220, 368, "The two fluxes drag the disc round: push ∝ power.", 12, weight="bold"))
    o.append(note(220, 386, "The brake magnet holds it back: drag ∝ speed.", 12, weight="bold"))
    o.append(note(220, 404, "So speed ∝ power, and turns counted ∝ energy.", 12, weight="bold"))
    write("me3-energy-build", svg(W, H, *o))


def energy_phasor():
    W, H = 420, 222
    cx, cy = 90, 60
    phi = 35
    o = [phasor(cx, cy, 230, 0, "V", CC), phasor(cx, cy, 170, -phi, "", RED), phasor(cx, cy, 120, -90, "", BLUE)]
    x, y = pol(cx, cy, 176, -phi)
    o.append(note(x + 4, y + 6, "I and its flux", 12, "start", RED))
    o.append(note(cx + 8, cy + 122, "flux of the shunt magnet, 90° behind V", 12, "start", BLUE))
    o.append(arc(cx, cy, 60, 0, -phi, CC, 1.6) + note(cx + 72, cy + 20, "φ", 14))
    o.append(arc(cx, cy, 44, -phi, -90, GREEN, 3) + note(cx + 12, cy + 62, "90° − φ", 13, "start", GREEN))
    o.append(note(210, 212, "torque ∝ V × I × sin(90° − φ) = V I cos φ", 13, weight="bold"))
    write("me3-energy-phasor", svg(W, H, *o))


def pf_meter():
    W, H = 440, 400
    cx, cy = 210, 170
    o = [note(220, 14, "Power factor meter: two crossed coils, no spring", 13, weight="bold")]
    for s in (-1, 1):
        x = cx + s * 104
        for k in range(6):
            o.append(circle(x - 7, cy - 50 + 20 * k, 6, RED, RED, 0.4) + circle(x + 7, cy - 50 + 20 * k, 6, RED, RED, 0.4))
    o.append(lines(48, cy - 14, ["fixed coils:", "carry the", "load current"], 12, color=RED))
    for yy in (cy - 40, cy + 40):
        o.append(vec(cx - 84, yy, cx + 84, yy, PURPLE, 1.2, True, head=7))
    for a, c, lab in ((60, BLUE, "A"), (150, GREEN, "B")):
        ax, ay = pol(cx, cy, 58, a)
        bx, by = pol(cx, cy, 58, a + 180)
        o.append(cline(ax, ay, bx, by, c, 6) + f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="7" fill="{c}"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="7" fill="{c}"/>')
        lx, ly = pol(cx, cy, 76, a)
        o.append(note(lx, ly, lab, 15, color=c, weight="bold"))
    px, py = pol(cx, cy, 112, 105)
    o.append(vec(cx, cy, px, py, CC, 2, head=10) + dot(cx, cy, 4.5))
    pts = [pol(cx, cy, 116, 145 - 110 * k / 40) for k in range(41)]
    o.append(poly(pts, CC, 1.4))
    for a, lab in ((90, "1"), (53, "0.8"), (127, "0.8")):
        x1, y1 = pol(cx, cy, 116, a); x2, y2 = pol(cx, cy, 123, a); x3, y3 = pol(cx, cy, 133, a)
        o.append(cline(x1, y1, x2, y2, CC, 1.4) + note(x3, y3, lab, 11))
    o.append(note(cx - 128, 72, "lead", 12, "end") + note(cx + 128, 72, "lag", 12, "start"))
    y = 290
    o.append(dot(40, y) + cline(40, y, 90, y, BLUE) + resistor_h(90, 150, y, BLUE) + cline(150, y, 180, y, BLUE) + coil_h(180, 230, y, 3, BLUE) + cline(230, y, 262, y, BLUE))
    o.append(dot(40, y + 34) + cline(40, y + 34, 90, y + 34, GREEN) + coil_h(90, 150, y + 34, 5, GREEN) + cline(150, y + 34, 180, y + 34, GREEN) + coil_h(180, 230, y + 34, 3, GREEN) + cline(230, y + 34, 262, y + 34, GREEN))
    o.append(note(270, y, "A: through R, in step with V", 12, "start", BLUE) + note(270, y + 34, "B: through L, 90° behind V", 12, "start", GREEN))
    o.append(note(24, y + 17, "V", 14, italic=True))
    o.append(note(220, 362, "Their pushes are opposite. The pair turns until they are equal,", 12))
    o.append(note(220, 380, "and that happens at the angle θ = φ of the load.", 12, weight="bold"))
    write("me3-pf-meter", svg(W, H, *o))


def three_volt():
    W, H = 420, 400
    o = [note(210, 14, "The circuit", 13, weight="bold")]
    o.append(source(50, 110, 18) + cline(50, 92, 50, 50, CC, 2) + cline(50, 50, 130, 50, CC, 2) + resistor_h(130, 210, 50) + cline(210, 50, 330, 50, CC, 2)
             + cline(330, 50, 330, 80, CC, 2) + tbox(296, 80, 364, 134, ["load"], CC, GREEN, 13) + cline(330, 134, 330, 170, CC, 2) + cline(330, 170, 50, 170, CC, 2) + cline(50, 170, 50, 128, CC, 2))
    o.append(note(170, 72, "known R", 12) + note(170, 32, "V2", 14, color=BLUE, weight="bold") + note(98, 110, "V1", 14, color=CC, weight="bold") + note(276, 108, "V3", 14, color=ORANGE, weight="bold"))
    o.append(vec(238, 40, 270, 40, RED, 1.8) + note(284, 40, "I", 13, color=RED, italic=True))
    o.append(note(210, 196, "Its phasors: I is the reference", 13, weight="bold"))
    x0, y0 = 70, 330
    f = 48
    v2, v3 = 120, 130
    x1 = x0 + v2
    x2, y2 = pol(x1, y0, v3, f)
    o.append(vec(x0, y0, 386, y0, RED, 1.2, True) + note(394, y0, "I", 13, color=RED, italic=True))
    o.append(vec(x0, y0, x1, y0, BLUE, 2.6) + note((x0 + x1) / 2, y0 + 16, "V2 = I R", 13, color=BLUE, weight="bold"))
    o.append(vec(x1, y0, x2, y2, ORANGE, 2.6) + note((x1 + x2) / 2 + 14, (y0 + y2) / 2 + 6, "V3", 13, "start", ORANGE, "bold"))
    o.append(vec(x0, y0, x2, y2, CC, 2.6) + note((x0 + x2) / 2 - 12, (y0 + y2) / 2 - 12, "V1", 13, "end", weight="bold"))
    o.append(arc(x1, y0, 34, 0, f, GREEN, 2) + note(x1 + 46, y0 - 14, "φ", 14, color=GREEN))
    o.append(note(210, 374, "V1² = V2² + V3² + 2 V2 V3 cos φ", 13, weight="bold"))
    write("me3-three-volt", svg(W, H, *o))


FIGS = {f.__name__: f for f in (wattmeter, pc_sides, pc_phasor, two_circuit, two_phasor, two_curve, energy_build, energy_phasor, pf_meter, three_volt)}

if __name__ == "__main__":
    for k in sys.argv[1:] or FIGS:
        FIGS[k]()
