"""Concept figures for Power Systems (HVDC and FACTS).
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




def fig_hvdc():
    o = []
    y = 90
    o.append(circle(40, y, 20)); o.append(ctext(40, y, "~", "currentColor", 16, italic=False)); o.append(ctext(40, y + 38, "AC grid 1", "currentColor", 11, italic=False))
    o.append(line(60, y, 110, y))
    for cx in (120, 136):
        o.append(circle(cx, y, 14))
    o.append(line(150, y, 180, y))
    o.append(f'<rect x="180" y="{y - 30}" width="90" height="60" rx="6" stroke="{RED}" fill="{RED}" fill-opacity="0.12" stroke-width="1.6"/>')
    o.append(ctext(225, y - 6, "rectifier", RED, 12, italic=False)); o.append(ctext(225, y + 12, "AC → DC", RED, 11, italic=False))
    o.append(line(270, y - 18, 470, y - 18, 'stroke="currentColor" stroke-width="2.4"')); o.append(line(270, y + 18, 470, y + 18, 'stroke="currentColor" stroke-width="2.4"'))
    o.append(ctext(370, y - 32, "+ DC line", "currentColor", 12, italic=False)); o.append(ctext(370, y + 34, "− (bipolar link)", "currentColor", 12, italic=False))
    o.append(vec(330, y, 410, y, GREEN, 2)); o.append(ctext(370, y + 2 - 14 + 14, "", GREEN, 1))
    o.append(f'<rect x="470" y="{y - 30}" width="90" height="60" rx="6" stroke="{BLUE}" fill="{BLUE}" fill-opacity="0.12" stroke-width="1.6"/>')
    o.append(ctext(515, y - 6, "inverter", BLUE, 12, italic=False)); o.append(ctext(515, y + 12, "DC → AC", BLUE, 11, italic=False))
    o.append(line(560, y, 590, y))
    for cx in (600, 616):
        o.append(circle(cx, y, 14))
    o.append(line(630, y, 680, y)); o.append(circle(700, y, 20)); o.append(ctext(700, y, "~", "currentColor", 16, italic=False)); o.append(ctext(700, y + 38, "AC grid 2", "currentColor", 11, italic=False))
    o.append(ctext(370, 160, "only the long-distance link is DC; generation and use stay AC", "currentColor", 12, italic=False))
    o.append(ctext(370, 180, "converters need reactive power and filters; no charging current, no stability limit on the DC line", "currentColor", 12, italic=False))
    write("c-ps17-hvdc", svg(740, 195, "\n".join(o)))


FIGS = {"c-ps17-hvdc": fig_hvdc}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, cline,  # noqa: E402,F811
                    dot, lines, note, poly, polygon, rbox, tbox)
from figkit import vec as fvec  # noqa: E402

save = write
RAD = math.radians


def frame(ox, oy, W, H, xl, yl):
    return [fvec(ox, oy, ox + W + 16, oy, CC, 1.4), fvec(ox, oy + 6, ox, oy - H - 14, CC, 1.4),
            note(ox + W + 20, oy + 4, xl, 12, anchor="start", italic=True),
            note(ox + 6, oy - H - 16, yl, 12, anchor="start", italic=True)]


def trace(f, a, b, ox, oy, sx, sy, color, width=2.2, n=300, dash=None):
    pts = [(ox + (a + (b - a) * i / n) * sx, oy - f(a + (b - a) * i / n) * sy) for i in range(n + 1)]
    return poly(pts, color, width, dash=dash)


# AC vs DC: insulation is set by the peak voltage
g = []
for ox, title, col, dc in ((40, "AC: works at rms, insulated for the peak", BLUE, False),
                           (370, "DC: always at its peak", RED, True)):
    oy, W, A = 140, 260, 70
    g.append(note(ox + W / 2, 30, title, 13, weight="bold"))
    g.append(fvec(ox, oy, ox + W + 10, oy, CC, 1.2))
    g.append(cline(ox, oy - A, ox + W, oy - A, GRAY, 1.4, dash="6 4"))
    g.append(note(ox + W, oy - A - 8, "insulation level", 11, color=GRAY, anchor="end"))
    if dc:
        g.append(cline(ox, oy - A, ox + W, oy - A, col, 3))
        g.append(note(ox + W / 2, oy - A + 22, "Vd = peak, all the time", 12, color=col))
    else:
        g.append(trace(lambda t: math.sin(2 * math.pi * t), 0, 2, ox, oy, W / 2, A, col, 2.4))
        g.append(cline(ox, oy - A * 0.707, ox + W, oy - A * 0.707, col, 1.6, dash="3 3"))
        g.append(note(ox + W + 4, oy - A * 0.707 + 4, "rms = 0.707 × peak", 11, color=col, anchor="start"))
save("c-ps17-peak", svg(760, 240, *g))


# Break-even distance
g = []
ox, oy, W, H = 80, 280, 500, 230
g += frame(ox, oy, W, H, "distance", "total cost")
g.append(poly([(ox, oy - 40), (ox + W, oy - 40 - 0.36 * W)], BLUE, 2.6))
g.append(poly([(ox, oy - 100), (ox + W, oy - 100 - 0.18 * W)], RED, 2.6))
xb = 60 / 0.18
g.append(dot(ox + xb, oy - 40 - 0.36 * xb, 6, CC))
g.append(cline(ox + xb, oy - 40 - 0.36 * xb, ox + xb, oy, GRAY, 1.2, dash="5 4"))
g.append(note(ox + xb, oy + 18, "break-even distance", 12, weight="bold"))
g.append(note(ox + W - 4, oy - 40 - 0.36 * W - 10, "AC", 13, color=BLUE, anchor="end", weight="bold"))
g.append(note(ox + W - 4, oy - 100 - 0.18 * W + 20, "DC", 13, color=RED, anchor="end", weight="bold"))
g.append(note(ox + 8, oy - 176, "DC starts high:", 11, color=RED, anchor="start"))
g.append(note(ox + 8, oy - 162, "converter stations", 11, color=RED, anchor="start"))
g.append(note(ox + 8, oy - 16, "AC starts low", 11, color=BLUE, anchor="start"))
g.append(note(ox + xb + 20, oy - 30, "beyond it, DC's cheaper line wins", 11, anchor="start"))
save("c-ps17-breakeven", svg(720, 310, *g))


# Six-pulse bridge output with firing delay
g = []
ox, oy, W, H = 50, 200, 560, 120
g.append(fvec(ox, oy, ox + W + 16, oy, CC, 1.4))
g.append(fvec(ox, oy + 30, ox, oy - H - 14, CC, 1.4))
g.append(note(ox + W + 20, oy + 4, "θ", 13, anchor="start", italic=True))
span = 2 * math.pi
sx = W / span
for k in range(6):
    g.append(trace(lambda t, k=k: math.sin(t - k * math.pi / 3), 0, span, ox, oy, sx, H, GRAY, 1.0, n=200))
alpha = RAD(40)
pts = []
for i in range(601):
    t = span * i / 600
    seg = math.floor((t - alpha - math.pi / 3) / (math.pi / 3))
    k = seg
    pts.append((ox + t * sx, oy - math.sin(t - k * math.pi / 3) * H))
g.append(poly(pts, RED, 2.6))
g.append(trace(lambda t: max(math.sin(t - k * math.pi / 3) for k in range(6)), 0, span, ox, oy, sx, H, BLUE, 1.6, dash="5 4"))
g.append(note(ox + 4, 26, "α = 0: top of the line voltages (average 1.35 VL)", 11, color=BLUE, anchor="start"))
g.append(note(ox + 4, 44, "firing delayed by α: each step starts later, so the average drops to 1.35 VL cos α", 11, color=RED, anchor="start"))
save("c-ps17-bridge", svg(680, 240, *g))


# Power reversal: current keeps its direction, voltage flips
g = []
for y0, title, lpol, rpol, lname, rname in ((70, "power from A to B", "+", "+", "rectifier", "inverter"),
                                             (200, "power from B to A", "−", "−", "inverter", "rectifier")):
    g.append(note(330, y0 - 44, title, 13, weight="bold"))
    g.append(tbox(60, y0 - 20, 170, y0 + 40, ["A", lname], BLUE, fill=BLUE, size=12))
    g.append(tbox(490, y0 - 20, 600, y0 + 40, ["B", rname], GREEN, fill=GREEN, size=12))
    g.append(cline(170, y0, 490, y0, CC, 2.2))
    g.append(cline(170, y0 + 20, 490, y0 + 20, CC, 2.2))
    g.append(fvec(280, y0 - 8, 380, y0 - 8, ORANGE, 2.4))
    g.append(note(330, y0 - 24, "Id (same way both times)", 11, color=ORANGE))
    g.append(note(182, y0 + 6, lpol, 15, color=RED, weight="bold"))
    g.append(note(478, y0 + 6, rpol, 15, color=RED, weight="bold"))
    g.append(note(330, y0 + 40, "upper line " + ("positive" if lpol == "+" else "negative"), 11, color=RED))
save("c-ps17-reversal", svg(660, 260, *g))


# AC-side current: 6-pulse block versus 12-pulse steps
g = []
for oy, title, steps, col in ((90, "6-pulse: 120° blocks (5th, 7th, 11th, 13th ...)", None, BLUE),
                              (230, "12-pulse: steps closer to a sine (11th, 13th, 23rd ...)", True, GREEN)):
    ox, W, A = 60, 540, 50
    g.append(fvec(ox, oy, ox + W + 14, oy, CC, 1.2))
    g.append(note(ox, oy - A - 18, title, 12, color=col, anchor="start", weight="bold"))
    g.append(trace(lambda t: math.sin(2 * math.pi * t), 0, 2, ox, oy, W / 2, A, GRAY, 1.2, dash="4 4"))

    def f6(t):
        d = (t % 1) * 360
        if 30 <= d < 150:
            return 0.85
        if 210 <= d < 330:
            return -0.85
        return 0.0

    if steps:
        def fsum(t):
            d = (t % 1) * 360
            v = 0.0
            for lo, hi, h in ((0, 30, 0.23), (30, 60, 0.62), (60, 120, 0.85), (120, 150, 0.62), (150, 180, 0.23)):
                if lo <= d < hi:
                    v = h
            for lo, hi, h in ((180, 210, -0.23), (210, 240, -0.62), (240, 300, -0.85), (300, 330, -0.62), (330, 360, -0.23)):
                if lo <= d < hi:
                    v = h
            return v
        g.append(trace(fsum, 0, 2, ox, oy, W / 2, A, col, 2.4, n=1440))
    else:
        g.append(trace(f6, 0, 2, ox, oy, W / 2, A, col, 2.4, n=1440))
save("c-ps17-harmonics", svg(660, 300, *g))
