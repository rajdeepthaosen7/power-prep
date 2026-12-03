"""Figures for Power Systems, Chapter 3 (underground cables).
Run: python3 build_figures.py   (writes the .svg files next to this script)
Hand-made SVG with svgkit helpers.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, plot, svg, text  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
W = 'stroke="currentColor" stroke-width="1.4"'


def save(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, dashed=False):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {W}{da}/>'


def circ(cx, cy, r, fill="none", dashed=False, width=1.4):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="currentColor" stroke-width="{width}"{da}/>'


def cap(x1, y1, x2, y2, label, lx, ly, gap=5, plate=14):
    """capacitor between two points: plates at the middle, perpendicular to the line."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    g = [line(x1, y1, mx - ux * gap / 2, my - uy * gap / 2), line(mx + ux * gap / 2, my + uy * gap / 2, x2, y2)]
    for s in (-1, 1):
        cx, cy = mx + s * ux * gap / 2, my + s * uy * gap / 2
        g.append(f'<line x1="{cx - px * plate / 2:.1f}" y1="{cy - py * plate / 2:.1f}" x2="{cx + px * plate / 2:.1f}" '
                 f'y2="{cy + py * plate / 2:.1f}" stroke="currentColor" stroke-width="2.2"/>')
    g.append(text(lx, ly, label, size=12, italic=True))
    return "\n".join(g)


# ---------- layers of a single-core cable ----------
g = []
cx, cy = 140, 140
radii = [(118, "serving"), (104, "armouring"), (90, "bedding"), (76, "metallic sheath"), (66, "insulation"), (26, "core")]
for r, _ in radii:
    g.append(circ(cx, cy, r))
g.append(circ(cx, cy, 26, fill="currentColor").replace('fill="currentColor"', 'fill="currentColor" fill-opacity="0.25"'))
for k in range(12):          # armour wires
    a = 2 * math.pi * k / 12
    g.append(circ(cx + 97 * math.cos(a), cy + 97 * math.sin(a), 6))
labels = [(111, "serving (jute)", -0.95), (97, "armouring (steel wires)", -0.78), (83, "bedding (jute + compound)", -0.55),
          (71, "metallic sheath (lead / aluminium)", -0.33), (46, "insulation (paper / PVC / XLPE)", -0.05),
          (12, "core (Cu / Al)", 0.3)]
for k, (r, s_, a) in enumerate(labels):   # each leader starts in the middle of its own layer
    x0, y0 = cx + r * math.cos(a), cy + r * math.sin(a)
    y1 = 20 + k * 46
    g.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2" fill="currentColor"/>')
    g.append(line(x0, y0, 292, y1))
    g.append(line(292, y1, 300, y1))
    g.append(text(304, y1 + 4, s_, size=12, anchor="start"))
save("c-ps3-layers", svg(520, 290, *g))

# ---------- stress inside a single-core cable: g = V / (x ln(R/r)) ----------
r_, R_ = 1.0, 2.718
xs = [r_ + (R_ - r_) * k / 60 for k in range(61)]
pts = [(x, 1 / x) for x in xs]
g = [plot([pts], xmax=3.0, ymin=0, ymax=1.2, w=300, h=150, xlabel="x", ylabel="g",
          xticks=[(1.0, "r"), (2.718, "R")], yticks=[(1.0, "gmax"), (1 / 2.718, "gmin")])]
save("c-ps3-stress", svg(380, 210, *g))


# ---------- three-core cable: core-to-core Cc and core-to-sheath Cs ----------
def three_core(name, cc, cs):
    g = []
    cx, cy, R = 150, 130, 110
    g.append(circ(cx, cy, R, width=2))
    g.append(text(cx + 82, cy + 108, "sheath (earthed)", size=12, anchor="start"))
    pos = {"R": (cx, cy - 48), "Y": (cx + 46, cy + 30), "B": (cx - 46, cy + 30)}
    for k, (x, y) in pos.items():
        g.append(circ(x, y, 14))
        g.append(text(x, y + 4, k, size=13))
    pairs = [("R", "Y"), ("Y", "B"), ("B", "R")]
    gx, gy = cx, cy + 4                       # centre of the triangle of cores
    for a, b in pairs:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ox, oy = mx - gx, my - gy; o = math.hypot(ox, oy); ox, oy = ox / o, oy / o
        g.append(cap(x1 + ux * 14, y1 + uy * 14, x2 - ux * 14, y2 - uy * 14, cc, mx + ox * 20, my + oy * 20 + 4))
    for k, (x, y) in pos.items():
        dx, dy = x - cx, y - cy; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        g.append(cap(x + ux * 14, y + uy * 14, cx + ux * R, cy + uy * R, cs, x + ux * 38 + uy * 16, y + uy * 38 - ux * 16))
    save(name, svg(330, 260, *g))


three_core("c-ps3-three-core", "Cc", "Cs")
three_core("q-gate2010-q43", "C1", "C2")
