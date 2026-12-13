"""Concept figures for Power Systems (unsymmetrical faults).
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




def fig_sequences():
    o = []
    def star(cx, cy, angs, cols, labs, title, r=60):
        o.append(ctext(cx, 22, title, "currentColor", 13, italic=False, weight="600"))
        for a, c, lb in zip(angs, cols, labs):
            x, y = pol(cx, cy, r, a)
            o.append(vec(cx, cy, x, y, c, 2.2))
            lx, ly = pol(cx, cy, r + 16, a)
            o.append(ctext(lx, ly, lb, c, 12))
    star(110, 120, [90, -30, 210], [RED, GREEN, BLUE], ["a1", "b1", "c1"], "Positive: a-b-c")
    star(330, 120, [90, 210, -30], [RED, GREEN, BLUE], ["a2", "b2", "c2"], "Negative: a-c-b")
    o.append(ctext(550, 22, "Zero: all in phase", "currentColor", 13, italic=False, weight="600"))
    for k, (c, lb) in enumerate(zip([RED, GREEN, BLUE], ["a0", "b0", "c0"])):
        x = 530 + k * 20
        o.append(vec(x, 160, x, 100, c, 2.2)); o.append(ctext(x, 88, lb, c, 12))
    o.append(ctext(330, 215, "any unbalanced set = positive + negative + zero sequence sets", "currentColor", 12, italic=False))
    write("c-ps14-sequences", svg(660, 230, "\n".join(o)))


def fig_lg():
    o = []
    def net(y, name, z, col):
        o.append(f'<rect x="120" y="{y}" width="200" height="44" rx="6" stroke="{col}" fill="{col}" fill-opacity="0.1" stroke-width="1.6"/>')
        o.append(ctext(220, y + 22, f"{name} network ({z})", col, 12, italic=False))
    net(30, "positive", "Z1, source E", RED); net(110, "negative", "Z2", GREEN); net(190, "zero", "Z0", BLUE)
    o.append(line(320, 52, 380, 52)); o.append(line(380, 52, 380, 132)); o.append(line(320, 132, 380, 132))
    o.append(line(380, 132, 380, 212)); o.append(line(320, 212, 380, 212))
    o.append(line(120, 52, 80, 52)); o.append(line(80, 52, 80, 212)); o.append(line(80, 212, 120, 212))
    o.append(f'<rect x="66" y="120" width="28" height="26" stroke="currentColor" fill="white" stroke-width="1.6"/>'); o.append(ctext(60, 133, "3Zf", "currentColor", 12, anchor="end", italic=False))
    o.append(ctext(395, 132, "all three in series:", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(395, 152, "Ia1 = Ia2 = Ia0 = E / (Z1 + Z2 + Z0 + 3Zf)", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(395, 172, "fault current If = 3 Ia0", "currentColor", 12, anchor="start", italic=False, weight="600"))
    o.append(ctext(395, 210, "(one loop: positive → negative → zero → 3Zf)", "currentColor", 11, anchor="start", italic=False))
    write("c-ps14-lg", svg(700, 260, "\n".join(o)))


FIGS = {"c-ps14-sequences": fig_sequences, "c-ps14-lg": fig_lg}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, cap_v, cline, coil_h, coil_v,  # noqa: E402,F811
                    dot, ground, lines, note, path, poly, rbox, tbox)
from figkit import vec as fvec  # noqa: E402

save = write
RAD = math.radians


def ph(cx, cy, mag, deg, color, width=2.4):
    """Phasor from (cx, cy), angle measured anticlockwise from straight up (phase a reference)."""
    a = RAD(90 + deg)
    return fvec(cx, cy, cx + mag * math.cos(a), cy - mag * math.sin(a), color, width)


def tip(cx, cy, mag, deg, k=1.18):
    a = RAD(90 + deg)
    return cx + k * mag * math.cos(a), cy - k * mag * math.sin(a) + 4


def bolt(x, y1, y2, color=RED):
    m = (y1 + y2) / 2
    return poly([(x, y1), (x - 10, m - 4), (x + 8, m + 4), (x, y2)], color, 2.6)


# Splitting a single-phase load current into three balanced sets
g = []
cy = 150
g.append(note(90, 40, "the actual currents", 13, weight="bold"))
g.append(ph(90, cy, 90, 0, RED, 3))
g.append(note(98, cy - 70, "Ia = 30", 12, color=RED, anchor="start", weight="bold"))
g.append(note(90, cy + 50, "Ib = Ic = 0", 12, color=GRAY))
for cx, title, signs, col in ((250, "positive (a-b-c)", (0, -120, 120), RED),
                              (410, "negative (a-c-b)", (0, 120, -120), GREEN),
                              (570, "zero (all in phase)", None, BLUE)):
    g.append(note(cx, 40, title, 13, color=col, weight="bold"))
    if signs:
        for d, lab in zip(signs, ("a", "b", "c")):
            g.append(ph(cx, cy, 30, d, col))
            g.append(note(*tip(cx, cy, 30, d, 1.55), lab, 12, color=col))
    else:
        for dx, lab in ((-14, "a"), (0, "b"), (14, "c")):
            g.append(fvec(cx + dx, cy, cx + dx, cy - 30, col, 2.4))
            g.append(note(cx + dx, cy - 38, lab, 12, color=col))
    g.append(note(cx, cy + 50, "each 10", 12, color=col))
for x in (170, 330, 490):
    g.append(note(x, cy + 4, "=" if x == 170 else "+", 20, color=GRAY, weight="bold"))
g.append(lines(330, 245, ["phase a: 10 + 10 + 10 = 30 (all three point the same way)",
                          "phase b: 10 at −120°, 10 at +120°, 10 at 0° cancel to 0; phase c the same"], 12, color=PURPLE))
save("c-ps14-split", svg(660, 275, *g))

# The operator a, and why 1 + a + a² = 0
g = []
cx, cy, r = 130, 150, 80
for deg, lab, col in ((0, "1", CC), (120, "a: turned 120°", RED), (240, "a²: turned 240°", BLUE)):
    t = RAD(deg)
    g.append(fvec(cx, cy, cx + r * math.cos(t), cy - r * math.sin(t), col, 2.4))
    g.append(note(cx + 1.3 * r * math.cos(t), cy - 1.3 * r * math.sin(t) + 4, lab, 12, color=col, weight="bold"))
g.append(note(150, 30, "multiplying by a turns a phasor 120° anticlockwise", 12, color=GRAY))
x0, y0, s = 340, 205, 110
p1 = (x0 + s, y0)
p2 = (p1[0] + s * math.cos(RAD(120)), p1[1] - s * math.sin(RAD(120)))
g.append(fvec(x0, y0, *p1, CC, 2.4))
g.append(fvec(*p1, *p2, RED, 2.4))
g.append(fvec(*p2, x0, y0, BLUE, 2.4))
g.append(note((x0 + p1[0]) / 2, y0 + 18, "1", 13, weight="bold"))
g.append(note((p1[0] + p2[0]) / 2 + 18, (p1[1] + p2[1]) / 2, "a", 13, color=RED, weight="bold"))
g.append(note((p2[0] + x0) / 2 - 18, (p2[1] + y0) / 2, "a²", 13, color=BLUE, weight="bold"))
g.append(note(x0 + s / 2, 70, "head to tail they close a triangle:", 12, color=PURPLE))
g.append(note(x0 + s / 2, 86, "1 + a + a² = 0", 13, color=PURPLE, weight="bold"))
save("c-ps14-aop", svg(540, 250, *g))

# Why a line offers more impedance to zero sequence
g = []
for k, (ox, title, col) in enumerate(((30, "positive sequence: X1 = Xs − Xm", RED), (320, "zero sequence: X0 = Xs + 2Xm", BLUE))):
    g.append(note(ox + 120, 40, title, 13, color=col, weight="bold"))
    for j, (y, lab) in enumerate(((75, "a"), (105, "b"), (135, "c"))):
        g.append(cline(ox, y, ox + 240, y, CC, 2))
        g.append(note(ox - 8, y + 4, lab, 12, anchor="end"))
    if k == 0:
        g.append(fvec(ox + 80, 75, ox + 160, 75, RED, 2.6))
        g.append(fvec(ox + 160, 105, ox + 120, 105, GRAY, 2))
        g.append(fvec(ox + 160, 135, ox + 120, 135, GRAY, 2))
        g.append(lines(ox + 120, 175, ["b and c together carry −Ia:", "their field fights a's own field"], 12, color=RED))
    else:
        for y in (75, 105, 135):
            g.append(fvec(ox + 80, y, ox + 160, y, BLUE, 2.4))
        g.append(cline(ox, 160, ox + 240, 160, GRAY, 1.4, "5 4"))
        g.append(fvec(ox + 160, 160, ox + 80, 160, ORANGE, 2.4))
        g.append(note(ox + 240, 178, "earth: 3I0 back", 11, color=ORANGE, anchor="end"))
        g.append(lines(ox + 120, 202, ["all three push the same way:", "each sees two helping neighbours"], 12, color=BLUE))
g.append(note(300, 252, "so on a line Z1 = Z2 is smaller than Z0, which is typically 2 to 3.5 times Z1", 12, color=PURPLE))
save("c-ps14-mutual", svg(600, 268, *g))

# A star-grounded / delta transformer traps zero-sequence current
g = []
nx, ny = 130, 140
legs = ((nx, 70), (nx - 60, 180), (nx + 60, 180))
for x, y in legs:
    g.append(cline(nx, ny, x, y, CC, 2))
g.append(cline(nx, ny, nx, 205, CC, 1.6)); g.append(ground(nx, 205))
g.append(fvec(nx + 14, 175, nx + 14, 205, ORANGE, 2))
g.append(note(nx + 20, 196, "3I0 to earth", 11, color=ORANGE, anchor="start"))
for x, y in legs:
    g.append(fvec(x - 0.25 * (x - nx) + (x - nx) * 0.0, y - 0.25 * (y - ny), x - 0.75 * (x - nx), y - 0.75 * (y - ny), BLUE, 2))
g.append(note(nx, 40, "star, grounded (side P)", 13, color=BLUE, weight="bold"))
A, B, C = (400, 70), (340, 180), (460, 180)
g.append(poly([A, B, C, A], CC, 2))
g.append(path("M 386 150 A 18 18 0 1 1 414 150", GREEN, 2))
g.append(fvec(414, 150, 411, 157, GREEN, 2, head=7))
g.append(note(400, 202, "I0 goes round inside the Δ", 11, color=GREEN))
for (x, y), (dx, dy) in ((A, (0, -12)), (B, (-30, 15)), (C, (30, 15))):
    g.append(cline(x, y, x + dx, y + dy, GRAY, 1.6))
g.append(note(400, 40, "delta (side S)", 13, color=GREEN, weight="bold"))
g.append(note(400, 220, "but none leaves into the lines", 11, color=GRAY))
g.append(cline(240, 125, 300, 125, GRAY, 1.2, "4 4"))
g.append(note(270, 115, "coupled", 10, color=GRAY))
g.append(dot(70, 265, 4)); g.append(note(62, 269, "P", 13, anchor="end", weight="bold"))
g.append(cline(70, 265, 110, 265)); g.append(coil_h(110, 170, 265, 3, BLUE)); g.append(cline(170, 265, 210, 265))
g.append(cline(210, 265, 210, 275)); g.append(ground(210, 275))
g.append(note(140, 247, "Z0", 12, color=BLUE, weight="bold"))
g.append(dot(340, 265, 4)); g.append(note(332, 269, "S", 13, anchor="end", weight="bold"))
g.append(note(352, 269, "open: no path out", 12, color=GRAY, anchor="start"))
g.append(note(270, 318, "zero-sequence equivalent circuit", 12, color=PURPLE))
save("c-ps14-delta", svg(540, 330, *g))

# LL and LLG: how the sequence networks are joined at the fault
g = []


def netbox(x, label, col):
    return [tbox(x, 70, x + 110, 170, label, col, fill=col), cline(x + 55, 50, x + 55, 70), cline(x + 55, 170, x + 55, 190)]


g.append(note(150, 20, "LL fault (b to c)", 13, color=PURPLE, weight="bold"))
g += netbox(40, ["positive", "Z1, source E"], RED)
g += netbox(200, ["negative", "Z2"], GREEN)
g.append(cline(95, 50, 255, 50)); g.append(cline(95, 190, 255, 190))
g.append(fvec(130, 50, 220, 50, RED, 2.2))
g.append(note(175, 42, "I1 = −I2", 12, color=RED, weight="bold"))
g.append(lines(150, 222, ["zero network left out: no earth, I0 = 0", "I1 = E / (Z1 + Z2)"], 12, color=PURPLE))
g.append(note(500, 20, "LLG fault (b and c to earth)", 13, color=PURPLE, weight="bold"))
g += netbox(330, ["positive", "Z1, source E"], RED)
g += netbox(450, ["negative", "Z2"], GREEN)
g += netbox(570, ["zero", "Z0"], BLUE)
g.append(cline(385, 50, 625, 50)); g.append(cline(385, 190, 625, 190))
g.append(lines(500, 222, ["all three in parallel: I1 + I2 + I0 = 0", "I1 = E / (Z1 + Z2·Z0 / (Z2 + Z0))"], 12, color=PURPLE))
save("c-ps14-connect", svg(700, 255, *g))

# Ungrounded system: an earth fault on c lifts the healthy phases to line voltage
g = []
N = (160, 150)
R = 85
P = {k: (N[0] + R * math.cos(RAD(90 + d)), N[1] - R * math.sin(RAD(90 + d))) for k, d in (("a", 0), ("b", -120), ("c", 120))}
for k in "abc":
    g.append(cline(*N, *P[k], GRAY, 1.6, "5 4"))
    g.append(note(P[k][0] + (8 if k == "b" else -8 if k == "c" else 0), P[k][1] + (18 if k != "a" else -8), k, 13,
                  anchor="start" if k == "b" else "end" if k == "c" else "middle", weight="bold"))
g.append(dot(*N, 4)); g.append(note(N[0] + 8, N[1] - 4, "N", 12, color=GRAY, anchor="start"))
g.append(fvec(*P["c"], *P["a"], RED, 2.6)); g.append(fvec(*P["c"], *P["b"], RED, 2.6))
g.append(dot(*P["c"], 6, ORANGE))
g.append(note(P["c"][0] - 10, P["c"][1] + 36, "earth is now here", 11, color=ORANGE, anchor="start"))
g.append(lines(430, 80, ["dashed: normal phase voltages, 1 pu", "red: healthy phases to earth after", "c touches earth: √3 = 1.73 pu"],
               12, color=RED, gap=16))
g.append(lines(430, 170, ["their charging currents are √3 times", "normal and 60° apart, so together", "they add to 3 times one normal one"],
               12, color=BLUE, gap=16))
save("c-ps14-ungrounded", svg(560, 270, *g))

# Peterson coil: the coil's lagging current cancels the leading charging current
g = []
g.append(rbox(40, 45, 110, 135, CC, r=6)); g.append(lines(75, 82, ["star", "winding"], 11, gap=14))
for y, lab in ((60, "a"), (90, "b"), (120, "c")):
    g.append(cline(110, y, 500, y, CC, 2)); g.append(note(508, y + 4, lab, 12, anchor="start"))
g.append(cline(75, 135, 75, 160)); g.append(coil_v(75, 160, 210, 4, ORANGE)); g.append(cline(75, 210, 75, 225)); g.append(ground(75, 225))
g.append(note(90, 190, "coil L", 12, color=ORANGE, anchor="start", weight="bold"))
for x, y in ((240, 60), (290, 90), (340, 120)):
    g.append(dot(x, y, 3)); g.append(cline(x, y, x, 200)); g.append(cap_v(x, 205)); g.append(cline(x, 210, x, 225)); g.append(ground(x, 225))
g.append(note(290, 260, "line capacitance to earth, C per phase", 11, color=GREEN))
g.append(bolt(440, 120, 215)); g.append(ground(440, 215))
g.append(note(452, 170, "fault on c", 12, color=RED, anchor="start", weight="bold"))
g.append(lines(270, 290, ["in the fault: IC from the healthy phases (leading) + IL from the coil (lagging)",
                          "choose L so they are equal: the net current is near zero and the arc goes out by itself"], 12, color=PURPLE))
save("c-ps14-peterson", svg(560, 320, *g))
