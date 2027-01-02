"""Concept figures for Power Systems Ch 7 (power flow and compensation).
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




def fig_two_bus():
    o = []
    y = 60
    o.append(line(60, y - 30, 60, y + 30, 'stroke="currentColor" stroke-width="4"')); o.append(line(380, y - 30, 380, y + 30, 'stroke="currentColor" stroke-width="4"'))
    o.append(line(60, y, 160, y)); o.append(coil_zig(160, y, 280, y, n=5)); o.append(line(280, y, 380, y))
    o.append(ctext(220, y - 22, "jX", "currentColor", 13))
    o.append(ctext(60, y + 48, "V_S at angle δ", RED, 13)); o.append(ctext(380, y + 48, "V_R at angle 0", BLUE, 13))
    o.append(vec(140, y + 22, 300, y + 22, GREEN, 2)); o.append(ctext(220, y + 40, "P flows from leading angle to lagging", GREEN, 12, italic=False))
    ts = [i * 1.8 for i in range(101)]
    a = plot([[(t, math.sin(math.radians(t))) for t in ts]], xmax=190, ymin=0, ymax=1.25, w=380, h=200, xlabel="δ", left=50, oy=110, ox=420,
             xticks=[(90, "90°"), (180, "180°")], yticks=[(1.0, "Pmax")], guides=[((90, 0), (90, 1.0))],
             notes=[(8, 1.15, "P = (V_S V_R / X) sin δ", "start")])
    o.append(a)
    o.append(ctext(220, 150, "P depends mainly on δ;", "currentColor", 12, italic=False))
    o.append(ctext(220, 170, "Q depends mainly on |V_S| − |V_R|", "currentColor", 12, italic=False))
    write("c-ps7-two-bus", svg(830, 320, "\n".join(o)))


def fig_pf():
    o = []
    ox, oy, s = 60, 250, 14
    P, Q1, Q2 = 12, 16, 9
    o.append(vec(ox, oy, ox + P * s, oy, "currentColor", 2.4)); o.append(ctext(ox + P * s / 2, oy + 18, "P = 12 MW (unchanged)", "currentColor", 12, italic=False))
    o.append(vec(ox + P * s, oy, ox + P * s, oy - Q1 * s, RED, 2)); o.append(ctext(ox + P * s + 8, oy - Q1 * s + 14, "Q1 = 16 MVAr", RED, 12, anchor="start", italic=False))
    o.append(vec(ox, oy, ox + P * s, oy - Q1 * s, RED, 1.8, dash=True)); o.append(ctext(ox + 40, oy - 150, "before: pf 0.6", RED, 12, italic=False))
    o.append(vec(ox, oy, ox + P * s, oy - Q2 * s, GREEN, 2.2)); o.append(ctext(ox + 110, oy - 60, "after: pf 0.8", GREEN, 12, italic=False))
    o.append(line(ox + P * s + 120, oy - Q1 * s, ox + P * s + 120, oy - Q2 * s, f'stroke="{BLUE}" stroke-width="3"'))
    o.append(ctext(ox + P * s + 130, oy - (Q1 + Q2) * s / 2, "capacitor Qc = 16 − 9 = 7 MVAr", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(ox + P * s + 40, oy - Q2 * s / 2, "Q2 = 9 MVAr still from the supply", GREEN, 12, anchor="start", italic=False))
    write("c-ps7-pf", svg(640, 280, "\n".join(o)))


def fig_compensation():
    o = []
    y1, y2 = 70, 170
    o.append(line(20, y1, 120, y1)); o.append(coil_zig(120, y1, 230, y1, n=5)); o.append(ctext(175, y1 - 22, "line X_L", "currentColor", 12, italic=False))
    o.append(line(230, y1, 290, y1)); o.append(line(290, y1 - 14, 290, y1 + 14)); o.append(line(300, y1 - 14, 300, y1 + 14)); o.append(line(300, y1, 580, y1))
    o.append(ctext(295, y1 - 26, "series C", BLUE, 12, italic=False))
    o.append(ctext(295, y1 + 30, "cancels part of X_L", BLUE, 11, italic=False))
    o.append(line(20, y2, 580, y2))
    o.append(line(430, y1, 430, 110)); o.append(coil_zig(430, 110, 430, 150, n=3)); o.append(line(430, 150, 430, y2))
    o.append(ctext(418, 130, "shunt reactor (light load)", ORANGE, 12, anchor="end", italic=False))
    o.append(line(540, y1, 540, 115)); o.append(line(528, 115, 552, 115)); o.append(line(528, 125, 552, 125)); o.append(line(540, 125, 540, y2))
    o.append(ctext(540, 192, "shunt capacitor (heavy load)", RED, 12, anchor="middle", italic=False))
    write("c-ps7-compensation", svg(620, 215, "\n".join(o)))


FIGS = {"c-ps7-two-bus": fig_two_bus, "c-ps7-pf": fig_pf, "c-ps7-compensation": fig_compensation}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, circle, cline, curve,  # noqa: E402,F811
                    dot, lines, note, path, poly, polygon, rbox, tbox, vec)

save = write

# Phasor diagram of a lossless line: VS = VR + jXI
g = []
ox, oy, s = 50, 190, 220
phi = math.radians(25)
xi = 0.45
vs = (1 + xi * math.cos(math.pi / 2 - phi), xi * math.sin(math.pi / 2 - phi))
P = lambda x, y: (ox + x * s, oy - y * s)  # noqa: E731
vrx, vry = P(1, 0)
vsx, vsy = P(*vs)
ix, iy = P(0.6 * math.cos(-phi), 0.6 * math.sin(-phi))
g.append(vec(ox, oy, vrx, vry, BLUE, 2.6))
g.append(vec(ox, oy, vsx, vsy, RED, 2.6))
g.append(vec(vrx, vry, vsx, vsy, PURPLE, 2.4))
g.append(vec(ox, oy, ix, iy, GREEN, 2.2))
g.append(cline(vsx, vsy, vsx, oy, GRAY, 1.2, "4 3"))
g.append(cline(vrx, oy, vsx, oy, ORANGE, 3))
g.append(note(vrx - 30, oy + 18, "V_R", 13, color=BLUE, weight="600"))
g.append(note(vsx - 110, vsy - 2, "V_S", 13, color=RED, weight="600"))
g.append(note((vrx + vsx) / 2 - 22, (vry + vsy) / 2, "jXI", 13, color=PURPLE, weight="600", anchor="end"))
g.append(note(ix + 6, iy + 16, "I (lags by φ)", 12, color=GREEN, anchor="start"))
g.append(path(f"M {ox + 70:.1f} {oy:.1f} A 70 70 0 0 0 {ox + 70 * math.cos(math.atan2(vs[1], vs[0])):.1f} {oy - 70 * math.sin(math.atan2(vs[1], vs[0])):.1f}", RED, 1.4))
g.append(note(ox + 80, oy - 10, "δ", 13, color=RED, italic=True, anchor="start"))
g.append(lines(vsx + 10, (vsy + oy) / 2 - 8, ["height: V_S sin δ = X I cos φ", "(goes with real power)"], 11, anchor="start"))
g.append(lines(vsx + 10, oy + 22, ["step: V_S cos δ − V_R = X I sin φ", "(goes with reactive power)"], 11, anchor="start", color=ORANGE))
g.append(note(260, 30, "jXI is at right angles to I", 12, weight="600"))
save("c-ps7-phasor", svg(560, 270, *g))

# Decoupling: an angle moves P, a voltage difference moves Q
g = []
X, Y, Pp = axes(60, 60, 340, 150, 0, 4.4, 0, 0.4, "", "per unit (X = 0.5 pu)")
g += Pp
bars = [(0.4, 0.347, BLUE, "P 0.35"), (1.2, 0.030, RED, "Q 0.03"), (2.6, 0.0, BLUE, "P 0"), (3.4, 0.10, RED, "Q 0.10")]
for xb, h, col, lab in bars:
    g.append(rbox(X(xb), Y(h), X(xb + 0.6), Y(0), col, fill=col, op=0.6, width=0))
    g.append(note(X(xb + 0.3), Y(h) - 6, lab, 11, color=col, weight="600"))
g.append(lines(X(1.0), Y(0) + 20, ["V_S 10° ahead,", "both voltages 1.0"], 11))
g.append(lines(X(3.0), Y(0) + 20, ["V_S 5 % higher,", "no angle"], 11))
g.append(note(230, 20, "the angle moves real power; the voltage gap moves reactive power", 12, weight="600"))
save("c-ps7-decouple", svg(460, 275, *g))

# Power-angle curve with and without series compensation
g = []
X, Y, Pp = axes(60, 35, 330, 170, 0, 180, 0, 3200, "δ (degrees)", "P (MW)")
g += Pp
g.append(poly(curve(lambda d: 1600 * math.sin(math.radians(d)), 0, 180, X, Y), BLUE, 2.4))
g.append(poly(curve(lambda d: 2667 * math.sin(math.radians(d)), 0, 180, X, Y), GREEN, 2.4))
g.append(cline(X(0), Y(800), X(180), Y(800), GRAY, 1.2, "5 4"))
g.append(note(X(100), Y(800) + 15, "800 MW", 11, color=GRAY))
for d, col in [(30, BLUE), (17.46, GREEN)]:
    g.append(dot(X(d), Y(800), 4, col))
    g.append(cline(X(d), Y(800), X(d), Y(0), col, 1.1, "3 3"))
g.append(note(X(30) + 4, Y(0) + 15, "30°", 10, color=BLUE, anchor="start"))
g.append(note(X(17.46) - 2, Y(0) + 15, "17.5°", 10, color=GREEN, anchor="end"))
g.append(note(X(90), Y(1720), "X = 100 Ω: max 1600 MW", 11, color=BLUE))
g.append(note(X(90), Y(2667) - 8, "40 % series compensation, X = 60 Ω: max 2667 MW", 11, color=GREEN))
save("c-ps7-pmax-comp", svg(440, 250, *g))

# Reactive balance of a line against load
g = []
X, Y, Pp = axes(60, 40, 320, 160, 0, 1.8, 0, 3.3, "load as a multiple of SIL", "reactive power (share of line charging)")
g += Pp
g.append(cline(X(0), Y(1), X(1.8), Y(1), GREEN, 2.4))
g.append(poly(curve(lambda x: x * x, 0, 1.8, X, Y), RED, 2.4))
g.append(dot(X(1), Y(1), 4.5, PURPLE))
g.append(note(X(1) - 8, Y(1) - 8, "SIL: balanced", 11, color=PURPLE, anchor="end"))
g.append(note(X(0.05), Y(1) + 16, "made by C: V²ωC", 11, color=GREEN, anchor="start"))
g.append(note(X(1.62), Y(3.0), "used by L: I²X", 11, color=RED, anchor="end"))
g.append(lines(X(0.45), Y(2.3), ["light load: surplus Q,", "voltage rises:", "shunt reactor"], 11, color=ORANGE))
g.append(lines(X(1.15), Y(0.75), ["heavy load: shortage,", "voltage sags:", "shunt capacitor"], 11, color=BLUE, anchor="start"))
save("c-ps7-q-balance", svg(440, 255, *g))

# Approximate voltage drop: IR cos(phi) + IX sin(phi)
g = []
ox, oy, s = 40, 130, 250
phi = math.radians(30)
ir, ixx = 0.12, 0.30
a = (1, 0)
b = (1 + ir * math.cos(-phi), ir * math.sin(-phi))
c = (b[0] + ixx * math.cos(math.pi / 2 - phi), b[1] + ixx * math.sin(math.pi / 2 - phi))
Pt = lambda p: (ox + p[0] * s, oy - p[1] * s)  # noqa: E731
A, B, C = Pt(a), Pt(b), Pt(c)
g.append(vec(ox, oy, A[0], A[1], BLUE, 2.6))
g.append(vec(A[0], A[1], B[0], B[1], ORANGE, 2.4, head=7))
g.append(vec(B[0], B[1], C[0], C[1], PURPLE, 2.4))
g.append(vec(ox, oy, C[0], C[1], RED, 2.2))
g.append(cline(C[0], C[1], C[0], oy + 52, GRAY, 1.1, "4 3"))
g.append(cline(A[0], oy, A[0], oy + 52, GRAY, 1.1, "4 3"))
g.append(vec(A[0], oy + 46, C[0], oy + 46, CC, 1.6, head=7))
g.append(note((A[0] + C[0]) / 2, oy + 66, "drop ≈ IR cos φ + IX sin φ", 12, weight="600"))
g.append(note(A[0] - 120, oy + 18, "V_R", 13, color=BLUE, weight="600"))
g.append(note(C[0] + 8, B[1] + 14, "IR (along I)", 11, color=ORANGE, anchor="start"))
g.append(note(C[0] + 8, (B[1] + C[1]) / 2, "IX (at right angles to I)", 11, color=PURPLE, anchor="start"))
g.append(note(ox + (C[0] - ox) * 0.55, oy + (C[1] - oy) * 0.55 - 10, "V_S", 13, color=RED, weight="600"))
g.append(note(250, 24, "only the part along V_R matters for the size of the drop", 12, weight="600"))
save("c-ps7-drop", svg(520, 215, *g))

# Shunt capacitor against series capacitor: which one helps when it is needed
g = []
X, Y, Pp = axes(55, 55, 170, 130, 0.8, 1.05, 0, 1.2, "bus voltage (pu)", "Q (share of rated)")
g += Pp
g.append(poly(curve(lambda v: v * v, 0.8, 1.05, X, Y), BLUE, 2.4))
g.append(dot(X(0.9), Y(0.81), 4, RED))
g.append(lines(X(0.9) + 6, Y(0.81) + 26, ["V down 10 %:", "Q down 19 %"], 11, color=RED, anchor="start"))
g.append(note(X(0.925), 20, "shunt capacitor: Q = V²/Xc", 12, color=BLUE, weight="600"))
X2, Y2, P2 = axes(320, 55, 170, 130, 0, 1.5, 0, 2.3, "line current (pu)", "Q (share of rated)")
g += P2
g.append(poly(curve(lambda i: i * i, 0, 1.5, X2, Y2), GREEN, 2.4))
g.append(dot(X2(1.3), Y2(1.69), 4, GREEN))
g.append(lines(X2(1.3) - 22, Y2(1.69) - 6, ["more load,", "more support"], 11, color=GREEN, anchor="end"))
g.append(note(X2(0.75), 20, "series capacitor: Q = I²Xc", 12, color=GREEN, weight="600"))
save("c-ps7-shunt-series", svg(540, 250, *g))

# Sub-synchronous resonance: the electrical resonance lies below 50 Hz
g = []
X, Y, Pp = axes(60, 35, 320, 160, 0, 1, 0, 62, "degree of series compensation k", "resonant frequency (Hz)")
g += Pp
g.append(poly(curve(lambda k: 50 * math.sqrt(k), 0, 1, X, Y), PURPLE, 2.4))
g.append(cline(X(0), Y(50), X(1), Y(50), GRAY, 1.2, "5 4"))
g.append(note(X(0.02), Y(50) + 15, "50 Hz (synchronous)", 11, color=GRAY, anchor="start"))
g.append(dot(X(0.5), Y(35.36), 4.5, RED))
g.append(cline(X(0.5), Y(35.36), X(0.5), Y(0), RED, 1.1, "3 3"))
g.append(note(X(0.5) + 8, Y(35.36) + 16, "k = 0.5: 35.4 Hz", 11, color=RED, anchor="start"))
g.append(lines(X(0.56), Y(18), ["the rotor feels 50 − 35.4 = 14.6 Hz;", "if a shaft mode sits there, it grows"], 11, color=RED, anchor="start"))
g.append(note(X(0.17), Y(33), "f = 50 √k", 12, color=PURPLE, weight="600"))
save("c-ps7-ssr", svg(440, 250, *g))
