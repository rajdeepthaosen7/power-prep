"""Figures for Power Systems, Chapter 2 (overhead lines, insulators and corona).
Run: python3 build_figures.py   (writes the .svg files next to this script)
Hand-made SVG with svgkit helpers.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, svg, text  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
W = 'stroke="currentColor" stroke-width="1.4"'


def save(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, dashed=False):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {W}{da}/>'


def dim_v(x, y1, y2, label, side=1):
    """vertical dimension arrow between y1 and y2 at x, label to the right (side=1) or left."""
    return "\n".join([line(x, y1, x, y2), arrow_head(x, y1, "up"), arrow_head(x, y2, "down"),
                      text(x + 8 * side, (y1 + y2) / 2, label, size=13, anchor="start" if side > 0 else "end",
                           italic=True)])


def dim_h(x1, x2, y, label):
    return "\n".join([line(x1, y, x2, y), arrow_head(x1, y, "left"), arrow_head(x2, y, "right"),
                      text((x1 + x2) / 2, y + 13, label, size=13, italic=True)])


def cap_v(x, y, gap=6, plate=22):
    """vertical capacitor: plates horizontal, centred at (x, y)."""
    return "\n".join([f'<line x1="{x - plate / 2}" y1="{y - gap / 2}" x2="{x + plate / 2}" y2="{y - gap / 2}" stroke="currentColor" stroke-width="2.2"/>',
                      f'<line x1="{x - plate / 2}" y1="{y + gap / 2}" x2="{x + plate / 2}" y2="{y + gap / 2}" stroke="currentColor" stroke-width="2.2"/>'])


def cap_h(x, y, gap=6, plate=20):
    """horizontal capacitor: plates vertical, centred at (x, y)."""
    return "\n".join([f'<line x1="{x - gap / 2}" y1="{y - plate / 2}" x2="{x - gap / 2}" y2="{y + plate / 2}" stroke="currentColor" stroke-width="2.2"/>',
                      f'<line x1="{x + gap / 2}" y1="{y - plate / 2}" x2="{x + gap / 2}" y2="{y + plate / 2}" stroke="currentColor" stroke-width="2.2"/>'])


# ---------- sag between two supports at the same level ----------
g = []
xa, xb, ytop, S = 50, 330, 40, 70
g.append(line(xa, ytop - 10, xa, 200))
g.append(line(xb, ytop - 10, xb, 200))
g.append(line(30, 200, 350, 200))
pts = []
for k in range(41):
    x = xa + (xb - xa) * k / 40
    u = (x - (xa + xb) / 2) / ((xb - xa) / 2)
    pts.append(f"{x:.1f},{ytop + S * (1 - u * u):.1f}")
g.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="currentColor" stroke-width="2"/>')
g.append(line(xa, ytop, xb, ytop, dashed=True))
xm = (xa + xb) / 2
g.append(dim_v(xm + 30, ytop, ytop + S, "S (sag)"))
g.append(f'<circle cx="{xm}" cy="{ytop + S}" r="3" fill="currentColor"/>')
g.append(text(xm, ytop + S + 14, "O (lowest point)", size=12))
g.append(dim_h(xa, xb, 222, "l (span)"))
g.append(text(xa - 6, ytop - 18, "A", size=13, anchor="end"))
g.append(text(xb + 6, ytop - 18, "B", size=13, anchor="start"))
g.append(line(xm, ytop + S, xb + 14, ytop + S, dashed=True))
g.append(dim_v(xb + 14, ytop + S, 200, "ground clearance"))
save("c-ps2-sag", svg(470, 240, *g))

# ---------- equivalent circuit of a 3-disc string ----------
g = []
tower_x, sx = 40, 200
y0 = 30                      # cross-arm
ys = [30, 110, 190, 270]     # top of unit 1, link 1, link 2, conductor
g.append(line(20, y0, sx, y0))
g.append(line(tower_x, y0, tower_x, 300))
g.append(text(tower_x + 6, 296, "tower", size=12, anchor="start", italic=True))
g.append(text((20 + sx) / 2, y0 - 12, "cross-arm (earthed)", size=12))
for k in range(3):
    ya, yb = ys[k], ys[k + 1]
    ym = (ya + yb) / 2
    g.append(line(sx, ya, sx, ym - 3))
    g.append(line(sx, ym + 3, sx, yb))
    g.append(cap_v(sx, ym))
    g.append(text(sx + 18, ym, "C", size=13, anchor="start", italic=True))
    g.append(dim_v(sx + 70, ya + 4, yb - 4, f"V{k + 1}"))
for k in (1, 2):
    y = ys[k]
    g.append(f'<circle cx="{sx}" cy="{y}" r="3" fill="currentColor"/>')
    g.append(line(tower_x, y, sx - 60 - 3, y))
    g.append(line(sx - 60 + 3, y, sx, y))
    g.append(cap_h(sx - 60, y))
    g.append(text(sx - 60, y - 16, "mC", size=13, italic=True))
g.append(f'<circle cx="{sx}" cy="{ys[3]}" r="5" fill="none" {W}/>')
g.append(text(sx, ys[3] + 18, "line conductor", size=12))
g.append(text(sx + 110, 140, "V = V1 + V2 + V3", size=13, anchor="start"))
g.append(text(sx + 110, 162, "V3, next to the line,", size=12, anchor="start"))
g.append(text(sx + 110, 180, "is the largest", size=12, anchor="start"))
save("c-ps2-string", svg(470, 310, *g))


# ---------------- concept figures for the full notes (figkit) ----------------
import math  # noqa: E402

from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, circle, cline, curve,  # noqa: E402
                    dot, lines, note, path, poly, polygon, rbox, tbox, vec)

# ACSR cross-section: 1 steel + 6 steel, then 12 + 18 aluminium; layer counts 1, 6, 12, 18
g = []
cx, cy, rr = 120, 120, 14
layers = [(0, 1, GRAY), (1, 6, GRAY), (2, 12, BLUE), (3, 18, BLUE)]
for k, n, col in layers:
    for j in range(n):
        a = 2 * math.pi * j / n + (0.26 if k % 2 else 0)
        R = 2 * rr * k
        g.append(circle(cx + R * math.cos(a), cy + R * math.sin(a), rr, col, fill=col, op=0.35, width=1.2))
g.append(note(270, 55, "steel core (grey):", 12, anchor="start", weight="bold"))
g.append(note(270, 72, "7 strands, strength", 12, anchor="start"))
g.append(note(270, 110, "aluminium (blue):", 12, anchor="start", weight="bold"))
g.append(note(270, 127, "12 + 18 = 30 strands,", 12, anchor="start"))
g.append(note(270, 144, "carry the current", 12, anchor="start"))
g.append(note(270, 190, "layers 1, 6, 12, 18:", 12, anchor="start"))
g.append(note(270, 207, "each adds 6 more", 12, anchor="start"))
save("c-ps2-acsr", svg(420, 240, *g))

# Free body of half a span: tension T at the lowest point, weight w x at x/2, tension at P
g = []
X0, Y0, sc = 60, 190, 1.0
a2 = 0.0028
pts = [(X0 + x, Y0 - a2 * x * x) for x in range(0, 221, 5)]
g.append(poly(pts, CC, 2.4))
xP, yP = pts[-1]
g.append(dot(X0, Y0, 4, CC))
g.append(note(X0 - 4, Y0 + 16, "O (lowest point)", 11, anchor="start"))
g.append(vec(X0, Y0, X0 - 50, Y0, RED, 2))
g.append(note(X0 - 50, Y0 - 12, "T", 14, color=RED, weight="bold"))
g.append(dot(xP, yP, 4, CC))
g.append(note(xP + 8, yP + 6, "P", 13, anchor="start", weight="bold"))
ang = math.atan(2 * a2 * 220)
g.append(vec(xP, yP, xP + 45 * math.cos(ang), yP - 45 * math.sin(ang), RED, 2))
g.append(note(xP + 40, yP - 52, "tension at P", 11, color=RED))
xm = X0 + 110
g.append(vec(xm, Y0 - a2 * 110 * 110 - 30, xm, Y0 - a2 * 110 * 110 + 26, BLUE, 2))
g.append(note(xm - 6, Y0 - a2 * 12100 - 34, "weight w x, acting at x/2", 11, color=BLUE, anchor="end"))
g.append(cline(X0, Y0 + 30, xP, Y0 + 30, GRAY, 1))
g.append(note((X0 + xP) / 2, Y0 + 42, "x", 13, italic=True))
g.append(cline(xP + 30, yP, xP + 30, Y0, GRAY, 1, "4 3"))
g.append(cline(X0, Y0, xP + 34, Y0, GRAY, 1, "4 3"))
g.append(note(xP + 38, (yP + Y0) / 2, "y", 13, italic=True, anchor="start"))
g = ['<g transform="translate(0,40)">'] + g + ['</g>']
g.append(note(195, 18, "take moments about P:  T · y = (w x) · x/2", 12, weight="bold"))
save("c-ps2-sag-fbd", svg(390, 280, *g))

# Supports at different levels: lowest point O shifts towards the lower support
g = []
A, B = (40, 150), (340, 70)
x1, x2 = 105, 195          # drawing distances from O to the two supports (scaled)
k = (A[1] - 0) / 1
# parabola y = c (x - xo)^2 with c chosen so both supports fit
xo = A[0] + 110
c1 = (230 - A[1]) / (xo - A[0]) ** 2
yo = 230
pts = []
for i in range(0, 101):
    x = A[0] + (B[0] - A[0]) * i / 100
    pts.append((x, yo - c1 * (x - xo) ** 2 if False else yo - (yo - A[1]) * ((x - xo) / (xo - A[0])) ** 2))
yB = yo - (yo - A[1]) * ((B[0] - xo) / (xo - A[0])) ** 2
B = (B[0], yB)
g.append(poly(pts, CC, 2.4))
g.append(cline(A[0], A[1] - 20, A[0], 270))
g.append(cline(B[0], B[1] - 20, B[0], 270))
g.append(dot(xo, yo, 4, RED))
g.append(note(xo, yo + 16, "O", 13, color=RED, weight="bold"))
g.append(cline(A[0], yo, B[0] + 30, yo, GRAY, 1, "4 3"))
g.append(cline(A[0], A[1], A[0] + 30, A[1], GRAY, 1, "4 3"))
g.append(cline(B[0], B[1], B[0] + 30, B[1], GRAY, 1, "4 3"))
g.append(vec(A[0] + 20, (A[1] + yo) / 2, A[0] + 20, A[1] + 2, BLUE, 1.4, head=7))
g.append(vec(A[0] + 20, (A[1] + yo) / 2, A[0] + 20, yo - 2, BLUE, 1.4, head=7))
g.append(note(A[0] + 26, yo - 12, "S1", 12, color=BLUE, anchor="start"))
g.append(vec(B[0] + 22, (B[1] + yo) / 2, B[0] + 22, B[1] + 2, BLUE, 1.4, head=7))
g.append(vec(B[0] + 22, (B[1] + yo) / 2, B[0] + 22, yo - 2, BLUE, 1.4, head=7))
g.append(note(B[0] + 28, (B[1] + yo) / 2, "S2", 12, color=BLUE, anchor="start"))
g.append(cline(A[0], 255, xo, 255, GRAY, 1))
g.append(note((A[0] + xo) / 2, 267, "x1", 12, italic=True))
g.append(cline(xo, 255, B[0], 255, GRAY, 1))
g.append(note((xo + B[0]) / 2, 267, "x2", 12, italic=True))
g.append(note(A[0] - 6, A[1] - 26, "lower support", 11, anchor="start"))
g.append(note(B[0] + 6, B[1] - 26, "higher support", 11, anchor="end"))
g.append(note(200, 290, "S2 − S1 = h, and x1 + x2 = l", 12, weight="bold"))
save("c-ps2-unequal", svg(400, 340, '<g transform="translate(0 35)">', *g, "</g>"))

# Wind and ice: cross-section with ice ring, and the force triangle
g = []
g.append(circle(90, 110, 50, TEAL, fill=TEAL, op=0.15))
g.append(circle(90, 110, 22, CC, fill=GRAY, op=0.5))
g.append(note(90, 110, "d", 12, italic=True))
g.append(note(90, 172, "ice of thickness t", 11, color=TEAL))
g.append(note(90, 186, "outer diameter d + 2t", 11))
for yy in (80, 100, 120, 140):
    g.append(vec(-5 + 10, yy, 34, yy, PURPLE, 1.4, head=7))
g.append(note(20, 60, "wind", 11, color=PURPLE))
# force triangle
ox, oy = 230, 40
g.append(vec(ox, oy, ox, oy + 140, BLUE, 2.4))
g.append(note(ox - 6, oy + 70, "w + wi", 12, color=BLUE, anchor="end"))
g.append(vec(ox, oy + 140, ox + 90, oy + 140, PURPLE, 2.4))
g.append(note(ox + 45, oy + 156, "ww (wind)", 12, color=PURPLE))
g.append(vec(ox, oy, ox + 90, oy + 140, RED, 2.6))
g.append(note(ox + 56, oy + 56, "wt", 13, color=RED, weight="bold", anchor="start"))
g.append(path(f"M {ox} {oy + 34} A 34 34 0 0 0 {ox + 34 * math.sin(math.atan(90 / 140)):.1f} {oy + 34 * math.cos(math.atan(90 / 140)):.1f}", CC, 1.2))
g.append(note(ox + 8, oy + 48, "θ", 12, anchor="start"))
g.append(note(275, 212, "wt = √((w + wi)² + ww²)", 12, weight="bold"))
save("c-ps2-wind-ice", svg(400, 225, *g))

# Pin insulator and a suspension string
g = []
g.append(cline(20, 50, 170, 50, CC, 5))
g.append(note(95, 34, "cross-arm", 11))
g.append(cline(95, 50, 95, 90, GRAY, 4))
g.append(polygon([(60, 140), (130, 140), (115, 110), (108, 90), (82, 90), (75, 110)], CC, fill=ORANGE, op=0.3))
g.append(circle(95, 82, 5, RED, fill=RED, op=0.8))
g.append(note(95, 160, "pin type: conductor", 11))
g.append(note(95, 174, "on top; up to 33 kV", 11))
g.append(cline(210, 30, 380, 30, CC, 5))
g.append(note(295, 16, "cross-arm", 11))
for i in range(6):
    y = 46 + i * 26
    g.append(cline(295, y - 10, 295, y - 4, CC, 2))
    g.append(path(f"M 270 {y + 6} Q 295 {y - 8} 320 {y + 6} Z", CC, 1.4, fill=ORANGE, op=0.3))
g.append(cline(295, 30, 295, 36, CC, 2))
g.append(circle(295, 46 + 6 * 26 - 4, 6, RED, fill=RED, op=0.8))
g.append(note(345, 100, "one disc", 11, anchor="start"))
g.append(note(345, 114, "≈ 11 kV", 11, anchor="start"))
g.append(note(295, 220, "suspension string: conductor", 11))
g.append(note(295, 234, "hangs below; above 33 kV", 11))
save("c-ps2-insulators", svg(400, 245, *g))

# Flashover (outside, through air) and puncture (through the body)
g = []
g.append(polygon([(80, 160), (240, 160), (215, 100), (200, 60), (120, 60), (105, 100)], CC, fill=ORANGE, op=0.25))
g.append(circle(160, 50, 8, RED, fill=RED, op=0.8))
g.append(note(160, 30, "live conductor", 11))
g.append(cline(160, 160, 160, 200, GRAY, 4))
g.append(note(160, 215, "earthed pin", 11))
g.append(path("M 168 54 Q 230 60 230 100 Q 258 140 245 165 Q 220 178 166 190", PURPLE, 2.2, dash="5 3"))
g.append(note(262, 110, "flashover:", 12, color=PURPLE, anchor="start", weight="bold"))
g.append(note(262, 126, "arc through the air,", 11, anchor="start"))
g.append(note(262, 140, "insulator survives", 11, anchor="start"))
g.append(path("M 156 58 L 150 90 L 162 110 L 152 140 L 158 160", RED, 2))
g.append(note(60, 90, "puncture:", 12, color=RED, anchor="end", weight="bold"))
g.append(note(60, 106, "through the body,", 11, anchor="end"))
g.append(note(60, 120, "insulator destroyed", 11, anchor="end"))
g = ['<g transform="translate(60,0)">'] + g + ['</g>']
g.append(note(230, 236, "design: puncture strength much higher than flashover voltage", 12, weight="bold"))
save("c-ps2-flashover", svg(460, 248, *g))

# How the voltage is shared in a 3-disc string with m = 0.1 (33 kV line)
g = []
vals = [5.59, 6.15, 7.32]
for i, v in enumerate(vals):
    y = 40 + i * 50
    g.append(rbox(120, y, 120 + v * 30, y + 30, BLUE if i < 2 else RED, fill=BLUE if i < 2 else RED, op=0.3))
    g.append(note(112, y + 15, f"disc {i + 1}", 12, anchor="end"))
    g.append(note(126 + v * 30, y + 15, f"{v} kV", 12, anchor="start", weight="bold"))
g.append(note(60, 22, "cross-arm end", 11, color=GRAY))
g.append(note(60, 205, "line end", 11, color=GRAY))
g.append(cline(120, 32, 120, 180, GRAY, 1))
g.append(cline(120 + 6.35 * 30, 32, 120 + 6.35 * 30, 180, GRAY, 1, "4 3"))
g.append(note(120 + 6.35 * 30, 195, "equal share 6.35 kV", 11))
save("c-ps2-disc-share", svg(400, 215, *g))

# Field around a conductor: falls as 1/x; corona where it is above the breakdown strength
X, Y, P = axes(55, 25, 290, 170, 0, 6, 0, 60, "distance x from the centre (cm)", "field (kV/cm)")
g = list(P)
r0 = 1.0
g.append(polygon([(X(0), Y(0)), (X(r0), Y(0)), (X(r0), Y(60)), (X(0), Y(60))], GRAY, fill=GRAY, op=0.3, width=0))
g.append(note(X(0.5), Y(42), "metal", 11))
g.append(poly(curve(lambda x: 45 / x, r0, 6, X, Y), BLUE, 2.4))
g.append(cline(X(0), Y(30), X(6), Y(30), RED, 1.2, "5 3"))
g.append(note(X(6), Y(30) - 10, "breakdown of air ≈ 30 kV/cm (peak)", 11, color=RED, anchor="end"))
g.append(polygon([(X(1), Y(0)), (X(1.5), Y(0)), (X(1.5), Y(30)), (X(1), Y(45))], PURPLE, fill=PURPLE, op=0.25, width=0))
g.append(note(X(1.6), Y(48), "corona: air ionised here", 11, color=PURPLE, anchor="start"))
g.append(note(X(1), Y(0) + 13, "r", 11, italic=True))
g.append(note(X(4), Y(18), "E = V / (x ln(d/r))", 12, color=BLUE))
save("c-ps2-field", svg(380, 250, *g))

# r ln(d/r) for fixed d: largest at r = d/e
X, Y, P = axes(55, 25, 290, 160, 0, 1, 0, 0.42, "r / d", "Vd rises as r ln(d/r)")
g = list(P)
g.append(poly(curve(lambda u: -u * math.log(u) if u > 0 else 0, 0.001, 1, X, Y), BLUE, 2.4))
e1 = 1 / math.e
g.append(cline(X(e1), Y(0), X(e1), Y(e1), GRAY, 1, "4 3"))
g.append(dot(X(e1), Y(e1), 4, RED))
g.append(note(X(e1), Y(0) + 13, "1/e ≈ 0.37", 11))
g.append(note(X(e1) + 8, Y(e1) - 12, "largest when r = d/e", 11, anchor="start"))
g.append(note(X(1), Y(0) + 13, "1", 11))
save("c-ps2-vd-max", svg(380, 240, *g))

# Bundle: four sub-conductors act like one conductor of much bigger radius
g = []
g.append(circle(90, 100, 9, CC, fill=GRAY, op=0.6))
g.append(note(90, 170, "one conductor", 11))
g.append(note(90, 184, "radius r", 11))
for dx, dy in [(-30, -30), (30, -30), (-30, 30), (30, 30)]:
    g.append(circle(280 + dx, 100 + dy, 9, CC, fill=GRAY, op=0.6))
g.append(circle(280, 100, 52, BLUE, width=1.4, dash="5 4"))
g.append(note(280, 170, "four-conductor bundle", 11))
g.append(note(280, 184, "acts like a big radius (dashed)", 11, color=BLUE))
g.append(note(195, 18, "bigger effective radius → lower surface field → less corona", 12, weight="bold"))
save("c-ps2-bundle", svg(400, 200, *g))

# Corona loss against voltage: nothing below Vd, then rising as (V - Vd)^2
X, Y, P = axes(55, 25, 290, 160, 0, 2, 0, 1.1, "line voltage V", "corona loss")
g = list(P)
g.append(poly([(X(0), Y(0)), (X(1), Y(0))] + curve(lambda v: (v - 1) ** 2, 1, 2, X, Y), RED, 2.4))
g.append(cline(X(1), Y(0), X(1), Y(0.9), GRAY, 1, "4 3"))
g.append(note(X(1), Y(0) + 13, "Vd", 12))
g.append(note(X(1), Y(0.96), "corona starts", 11))
g.append(lines(X(1.52), Y(0.2), ["rises as", "(V − Vd)²"], 12, anchor="start", color=RED))
g.append(note(X(0.5), Y(0.12), "no loss", 11))
save("c-ps2-corona-loss", svg(380, 240, *g))
