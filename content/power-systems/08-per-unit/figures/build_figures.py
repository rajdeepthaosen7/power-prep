"""Concept figures for Power Systems (per unit).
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




def fig_zones():
    o = []
    y = 80
    o.append(circle(50, y, 22)); o.append(ctext(50, y, "G", "currentColor", 14, italic=False))
    o.append(line(72, y, 110, y))
    for cx in (130, 150):
        o.append(circle(cx, y, 18))
    o.append(line(168, y, 330, y))
    for cx in (350, 370):
        o.append(circle(cx, y, 18))
    o.append(line(388, y, 450, y)); o.append(vec(450, y, 450, y + 30, "currentColor", 2)); o.append(ctext(470, y + 30, "load", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(140, y - 34, "T1 11/132 kV", "currentColor", 12, italic=False)); o.append(ctext(360, y - 34, "T2 132/33 kV", "currentColor", 12, italic=False))
    o.append(ctext(250, y - 14, "line", "currentColor", 12, italic=False))
    for x1, x2, lab, col in [(15, 138, "zone 1: base 11 kV", RED), (142, 358, "zone 2: base 132 kV", BLUE), (362, 520, "zone 3: base 33 kV", GREEN)]:
        o.append(f'<rect x="{x1}" y="{y + 50}" width="{x2 - x1}" height="26" rx="4" stroke="{col}" fill="{col}" fill-opacity="0.12" stroke-width="1.4"/>')
        o.append(ctext((x1 + x2) / 2, y + 63, lab, col, 12, italic=False))
    o.append(ctext(268, y + 105, "one MVA base everywhere; the kV base changes by each transformer's ratio", "currentColor", 12, italic=False))
    write("c-ps8-zones", svg(540, 200, "\n".join(o)))


FIGS = {"c-ps8-zones": fig_zones}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, circle, cline, curve,  # noqa: E402,F811
                    coil_v, dot, lines, note, path, poly, polygon, rbox, tbox, vec)

save = write

# Pick two bases, the others follow
g = []
g.append(tbox(30, 40, 200, 90, ["S_B: 3-phase MVA", "(one value everywhere)"], BLUE, fill=BLUE, size=12))
g.append(tbox(30, 130, 200, 180, ["V_B: line-to-line kV", "(one zone; others by ratio)"], BLUE, fill=BLUE, size=12))
g.append(tbox(320, 40, 510, 90, ["I_B = S_B / (√3 V_B)"], GREEN, fill=GREEN, size=12))
g.append(tbox(320, 130, 510, 180, ["Z_B = V_B² / S_B"], GREEN, fill=GREEN, size=12))
g.append(vec(200, 65, 318, 65, CC, 1.8))
g.append(vec(200, 155, 318, 155, CC, 1.8))
g.append(vec(200, 80, 318, 145, GRAY, 1.4))
g.append(vec(200, 140, 318, 80, GRAY, 1.4))
g.append(note(115, 25, "you choose", 12, weight="600", color=BLUE))
g.append(note(415, 25, "they follow", 12, weight="600", color=GREEN))
save("c-ps8-bases", svg(540, 200, *g))

# A transformer's pu impedance is the same from either side
g = []
cx = 260
g.append(circle(cx - 14, 120, 32, CC, width=2))
g.append(circle(cx + 14, 120, 32, CC, width=2))
g.append(note(cx, 70, "10 MVA, 11 kV / 132 kV", 12, weight="600"))
g.append(cline(60, 120, cx - 46, 120, CC, 2))
g.append(cline(cx + 46, 120, 460, 120, CC, 2))
g.append(lines(130, 160, ["LV side: Z = 1.21 Ω", "base 11² / 10 = 12.1 Ω", "1.21 / 12.1 = 0.1 pu"], 12, color=BLUE))
g.append(lines(390, 160, ["HV side: Z = 1.21 × 12² = 174.24 Ω", "base 132² / 10 = 1742.4 Ω", "174.24 / 1742.4 = 0.1 pu"], 12, color=RED))
g.append(lines(cx, 230, ["ohms and base both grow by the turns ratio squared (12² = 144),", "so their ratio does not change"], 12, color=GREEN))
save("c-ps8-both-sides", svg(540, 260, *g))

# A small system reduced to one per-unit chain
g = []
y = 60
g.append(circle(50, y, 18, CC, width=2))
g.append(note(50, y + 5, "G", 13, weight="600"))
pts = [(68, 110), (130, 140), (170, 300), (340, 380), (420, 480)]
g.append(cline(68, y, 112, y, CC, 2))
g.append(circle(122, y, 12, CC, width=1.8)); g.append(circle(138, y, 12, CC, width=1.8))
g.append(cline(150, y, 330, y, CC, 2))
g.append(circle(342, y, 12, CC, width=1.8)); g.append(circle(358, y, 12, CC, width=1.8))
g.append(cline(370, y, 480, y, CC, 2))
g.append(vec(480, y, 500, y + 20, CC, 1.6))
g.append(note(505, y + 34, "load bus", 11, anchor="end"))
for x, lab, col in [(90, "11 kV zone", BLUE), (240, "132 kV zone", RED), (430, "33 kV zone", GREEN)]:
    g.append(note(x, y - 26, lab, 11, color=col, weight="600"))
g.append(lines(50, y + 38, ["50 MVA, 11 kV", "X = 0.2"], 10))
g.append(lines(130, y + 38, ["50 MVA", "11/132 kV", "X = 0.1"], 10))
g.append(lines(240, y + 38, ["line 50 Ω"], 10))
g.append(lines(350, y + 38, ["40 MVA", "132/33 kV", "X = 0.08"], 10))
yy = 200
xs = [40, 140, 240, 340, 440]
labs = [("G 0.4", BLUE), ("T1 0.2", BLUE), ("line 0.287", RED), ("T2 0.2", GREEN)]
g.append(cline(20, yy, 40, yy, CC, 2))
for i, (lab, col) in enumerate(labs):
    x1, x2 = xs[i] + 10, xs[i + 1] - 10
    g.append(rbox(x1, yy - 12, x2, yy + 12, col, fill=col, op=0.15))
    g.append(note((x1 + x2) / 2, yy + 5, lab, 12, color=col, weight="600"))
    g.append(cline(xs[i], yy, x1, yy, CC, 2))
    g.append(cline(x2, yy, xs[i + 1], yy, CC, 2))
g.append(note(270, yy + 40, "on 100 MVA: one series chain, no transformers, total j1.087 pu", 12, weight="600"))
g.append(note(270, 160, "↓ per unit on 100 MVA, 11 / 132 / 33 kV bases", 12, color=PURPLE))
save("c-ps8-system", svg(540, 260, *g))

# Same pu, very different ohms
g = []
X, Y, Pp = axes(70, 55, 300, 130, 0, 4, 0, 0.6, "", "ohms")
g += Pp
for xb, h, col, lab in [(0.5, 0.484, BLUE, "0.484 Ω"), (2.5, 0.176, RED, "0.176 Ω")]:
    g.append(rbox(X(xb), Y(h), X(xb + 1), Y(0), col, fill=col, op=0.55, width=0))
    g.append(note(X(xb + 0.5), Y(h) - 6, lab, 12, color=col, weight="600"))
g.append(lines(X(1), Y(0) + 20, ["50 MVA, 11 kV", "X = 0.2 pu"], 11))
g.append(lines(X(3), Y(0) + 20, ["500 MVA, 21 kV", "X = 0.2 pu"], 11))
g.append(note(220, 20, "in ohms the machines look nothing alike; in pu they are the same", 12, weight="600"))
save("c-ps8-range", svg(440, 255, *g))
