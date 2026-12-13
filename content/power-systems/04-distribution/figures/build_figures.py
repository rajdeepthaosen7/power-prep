"""Concept figures for Power Systems Ch 4 (distribution).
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




def fig_schemes():
    o = []
    # radial
    o.append(ctext(150, 20, "Radial: fed from one end", "currentColor", 14, italic=False, weight="600"))
    o.append(f'<rect x="20" y="95" width="40" height="30" {L}/>'); o.append(ctext(40, 110, "SS", "currentColor", 12, italic=False))
    o.append(line(60, 110, 280, 110))
    for x in (110, 170, 230, 280):
        o.append(line(x, 110, x, 150)); o.append(vec(x, 150, x, 170, BLUE, 2))
    o.append(line(170, 110, 170, 60)); o.append(line(170, 60, 240, 60)); o.append(vec(240, 60, 260, 60, BLUE, 2))
    o.append(line(122, 102, 138, 118, f'stroke="{RED}" stroke-width="2.5"')); o.append(line(122, 118, 138, 102, f'stroke="{RED}" stroke-width="2.5"')); o.append(ctext(150, 196, "a fault at the cross cuts off every load beyond it", RED, 12, italic=False)) if False else None; o.append(ctext(205, 196, "a fault here cuts off every load beyond it", RED, 12, italic=False))
    # ring
    cx = 520
    o.append(ctext(cx, 20, "Ring main: each load fed from two sides", "currentColor", 14, italic=False, weight="600"))
    o.append(f'<rect x="{cx-140}" y="55" width="280" height="110" rx="6" {L}/>')
    o.append(f'<rect x="{cx-170}" y="95" width="40" height="30" stroke="currentColor" stroke-width="1.6" fill="white"/>'); o.append(ctext(cx-150, 110, "SS", "currentColor", 12, italic=False))
    for x, y, dx, dy in [(cx-60, 55, 0, -1), (cx+40, 55, 0, -1), (cx+140, 110, 1, 0), (cx+40, 165, 0, 1), (cx-60, 165, 0, 1)]:
        o.append(vec(x, y, x + 22 * dx, y + 22 * dy, BLUE, 2))
    o.append(vec(cx-100, 70, cx-40, 70, GREEN, 1.6)); o.append(vec(cx-100, 150, cx-40, 150, GREEN, 1.6))
    o.append(ctext(cx, 210, "any one section can be lost without losing supply", GREEN, 12, italic=False))
    write("c-ps4-schemes", svg(700, 225, "\n".join(o)))


def fig_one_end():
    o = []
    y = 70
    o.append(f'<rect x="20" y="{y-15}" width="40" height="30" {L}/>'); o.append(ctext(40, y, "A", "currentColor", 13, italic=False))
    o.append(line(60, y, 560, y))
    loads = [(200, "50 A"), (340, "30 A"), (480, "20 A")]
    for x, lab in loads:
        o.append(vec(x, y, x, y + 45, BLUE, 2)); o.append(ctext(x, y + 60, lab, BLUE, 12, italic=False))
    for (x1, x2, cur) in [(60, 200, "100 A"), (200, 340, "50 A"), (340, 480, "20 A")]:
        o.append(ctext((x1 + x2) / 2, y - 18, cur, RED, 12, italic=False))
    o.append(ctext(300, 20, "current in each section = sum of all loads beyond it", RED, 12, italic=False))
    o.append(ctext(300, y + 92, "so the first section carries the most current and has the biggest drop", "currentColor", 12, italic=False))
    write("c-ps4-one-end", svg(600, 180, "\n".join(o)))


def fig_profile():
    xs = [i / 100 for i in range(101)]
    one = [(x, 1 - 0.5 * (2 * x - x * x)) for x in xs]
    both = [(x, 1 - 0.5 * (x - x * x)) for x in xs]
    a = plot([one, both], xmax=1.05, ymin=0.4, ymax=1.05, w=640, h=300, xlabel="distance", ylabel="voltage", left=60,
             xticks=[(0.5, "middle"), (1.0, "far end")], yticks=[(1.0, "V")],
             notes=[(0.35, 0.47, "fed at one end: lowest at the far end", "start"),
                    (0.3, 0.83, "fed at both ends: lowest in the middle, drop only a quarter", "start")])
    write("c-ps4-profile", svg(690, 310, a))


FIGS = {"c-ps4-schemes": fig_schemes, "c-ps4-one-end": fig_one_end, "c-ps4-profile": fig_profile}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, circle, cline, curve,  # noqa: E402
                    dot, lines, note, path, poly, polygon, rbox, tbox, vec)

save = write

# Feeder, distributor, service mains
g = []
g.append(tbox(10, 70, 100, 120, ["substation", "11 kV / 400 V"], CC, fill=GRAY, size=11))
g.append(cline(100, 95, 240, 95, RED, 3.5))
g.append(note(170, 84, "feeder: no taps", 11, color=RED, weight="bold"))
g.append(note(170, 114, "same current all along", 10, color=RED))
g.append(dot(240, 95, 5))
g.append(cline(240, 95, 520, 95, BLUE, 2.6))
g.append(note(380, 84, "distributor: taps all along", 11, color=BLUE, weight="bold"))
for k, x in enumerate(range(270, 520, 50)):
    g.append(cline(x, 95, x, 140, GREEN, 1.4))
    g.append(rbox(x - 10, 140, x + 10, 158, GREEN, fill=GREEN, op=0.2))
g.append(note(395, 180, "service mains into each house", 11, color=GREEN))
g.append(lines(380, 210, ["feeder: sized for current (heating)", "distributor: sized for voltage drop at the far end"], 11))
save("c-ps4-tree", svg(540, 240, *g))

# 400 / 230 V: line voltage is the difference of two phase voltages
g = []
ox, oy = 150, 140
L = 100
pts = {}
for lab, a in (("R", 90), ("Y", -30), ("B", 210)):
    x, y = ox + L * math.cos(math.radians(a)), oy - L * math.sin(math.radians(a))
    pts[lab] = (x, y)
    g.append(vec(ox, oy, x, y, BLUE, 2))
    g.append(note(x + (12 if x > ox else -12 if x < ox else 0), y + (-6 if y < oy else 16), "V" + lab + " = 230", 11, color=BLUE))
g.append(vec(pts["Y"][0], pts["Y"][1], pts["R"][0], pts["R"][1], RED, 2.2))
g.append(note((pts["Y"][0] + pts["R"][0]) / 2 + 16, (pts["Y"][1] + pts["R"][1]) / 2, "VRY = √3 × 230 = 400", 12, color=RED, anchor="start", weight="bold"))
g.append(dot(ox, oy, 4))
g.append(note(ox - 10, oy - 4, "neutral", 11, anchor="end"))
g.append(note(210, 240, "phases 120° apart: the gap between two tips is √3 times one arm", 11))
save("c-ps4-400-230", svg(420, 255, *g))

# Transformer losses against load: core loss flat, copper loss rising as x^2
X, Y, P = axes(55, 25, 290, 160, 0, 1.25, 0, 3.2, "load (fraction of full load) x", "loss (kW)")
g = list(P)
g.append(poly([(X(0), Y(1)), (X(1.25), Y(1))], ORANGE, 2.2))
g.append(poly(curve(lambda x: 2 * x * x, 0, 1.25, X, Y), BLUE, 2.2))
xm = math.sqrt(0.5)
g.append(dot(X(xm), Y(1), 4, RED))
g.append(cline(X(xm), Y(1), X(xm), Y(0), GRAY, 1, "4 3"))
g.append(note(X(xm), Y(0) + 15, "x = 0.71", 11, color=RED))
g.append(note(X(1.24), Y(1) + 16, "core loss 1 kW (all day)", 11, color=ORANGE, anchor="end"))
g.append(note(X(1.0) - 4, Y(2.6), "copper loss 2x² kW", 11, color=BLUE, anchor="end"))
g.append(note(X(xm) - 8, Y(1.25), "equal: best efficiency", 11, color=RED, anchor="end"))
save("c-ps4-losses-load", svg(390, 240, *g))

# Uniform load fed at one end: current falls in a straight line; drop grows as a parabola
g = []
X, Y, P = axes(55, 25, 280, 90, 0, 1, 0, 1.1, "", "section current")
g += P
g.append(polygon([(X(0), Y(0)), (X(0), Y(1)), (X(1), Y(0))], BLUE, fill=BLUE, op=0.15))
g.append(poly([(X(0), Y(1)), (X(1), Y(0))], BLUE, 2.4))
g.append(note(X(0) + 8, Y(1) + 50, "i ℓ at the fed end", 11, color=BLUE, anchor="start"))
g.append(note(X(1), Y(0) + 15, "0 at the far end", 11, color=BLUE, anchor="end"))
X2, Y2, P2 = axes(55, 165, 280, 90, 0, 1, 0, 0.55, "distance from the fed end", "voltage drop")
g += P2
g.append(poly(curve(lambda s: s - s * s / 2, 0, 1, X2, Y2), RED, 2.4))
g.append(dot(X2(1), Y2(0.5), 4, RED))
g.append(note(X2(1) - 6, Y2(0.5) - 10, "i r ℓ² / 2 = IR/2", 11, color=RED, anchor="end"))
g.append(note(X2(0.45), Y2(0.12), "steep where the current is big,", 10, anchor="start"))
g.append(note(X2(0.45), Y2(0.12) + 14, "flat where it is small", 10, anchor="start"))
save("c-ps4-uniform", svg(390, 300, *g))

# Two ends at different voltages: the lowest point moves towards the lower end
X, Y, P = axes(55, 25, 300, 150, 0, 300, 220, 231, "distance from A (m)", "voltage (V)")
g = list(P)
pts = [(0, 230), (100, 224.67), (200, 223.33), (300, 228)]
g.append(poly([(X(a), Y(b)) for a, b in pts], RED, 2.4))
for (a, b), lab in zip(pts, ("A 230", "C", "D (lowest)", "B 228")):
    g.append(dot(X(a), Y(b), 4, RED if lab.startswith("D") else CC))
    g.append(note(X(a) + (8 if a == 0 else 0), Y(b) + (18 if b < 226 else -10), lab, 11, anchor="start" if a == 0 else "middle"))
for a in (100, 200):
    g.append(note(X(a), Y(220) + 15, f"{a}", 10))
g.append(note(X(185), Y(229.2), "current from A runs out at D;", 10, color=BLUE))
g.append(note(X(185), Y(229.2) + 13, "beyond D it comes from B", 10, color=BLUE))
save("c-ps4-two-end", svg(400, 225, *g))

# A ring: open the branch that carries the least current
g = []
A, B, C = (80, 150), (300, 60), (300, 210)
g.append(cline(*A, *B, CC, 2.2))
g.append(cline(*B, *C, RED, 2.2, "6 4"))
g.append(cline(*C, *A, CC, 2.2))
for (x, y), lab in ((A, "A (supply)"), (B, "B: 60 A load"), (C, "C: 40 A load")):
    g.append(dot(x, y, 5))
    g.append(note(x + (10 if x > 100 else -10), y + 4, lab, 11, anchor="start" if x > 100 else "end", weight="bold"))
g.append(note(170, 80, "AB: 65 A (0.1 Ω)", 11, color=BLUE))
g.append(note(185, 205, "AC: 35 A (0.2 Ω)", 11, color=BLUE))
g.append(note(312, 140, "BC: 5 A (0.1 Ω)", 11, color=RED, anchor="start"))
g.append(note(312, 156, "least: open here", 11, color=RED, anchor="start", weight="bold"))
save("c-ps4-ring", svg(460, 240, *g))

# Kelvin's law: annual cost against cross-section
X, Y, P = axes(55, 25, 300, 170, 0, 500, 0, 30, "cross-section a (mm²)", "annual cost (thousand ₹)")
g = list(P)
g.append(poly(curve(lambda a: 0.04 * a, 0, 500, X, Y), ORANGE, 2.2))
g.append(poly(curve(lambda a: 1600 / a, 55, 500, X, Y), BLUE, 2.2))
g.append(poly(curve(lambda a: 0.04 * a + 1600 / a, 70, 500, X, Y), RED, 2.6))
g.append(dot(X(200), Y(16), 4, RED))
g.append(dot(X(200), Y(8), 4, PURPLE))
g.append(cline(X(200), Y(16), X(200), Y(0), GRAY, 1, "4 3"))
g.append(note(X(200), Y(0) + 15, "200", 11, color=RED))
g.append(lines(X(495), Y(9.5), ["interest +", "depreciation"], 11, anchor="end", color=ORANGE))
g.append(note(X(115), Y(28), "energy lost", 11, color=BLUE, anchor="start"))
g.append(lines(X(270), Y(29), ["total is least where", "the two are equal"], 11, anchor="start", color=RED))
save("c-ps4-kelvin", svg(400, 250, *g))
