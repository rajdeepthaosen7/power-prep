"""Concept figures for Power Systems Ch 5 (line parameters).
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




def fig_flux():
    o = []
    cx, cy = 170, 130
    for r in (55, 80, 105):
        o.append(circle(cx, cy, r, f'stroke="{BLUE}" fill="none" stroke-width="1.4" stroke-dasharray="6 4"'))
    o.append(circle(cx, cy, 30, f'stroke="currentColor" fill="{ORANGE}" fill-opacity="0.25" stroke-width="1.8"'))
    for r in (12, 22):
        o.append(circle(cx, cy, r, f'stroke="{RED}" fill="none" stroke-width="1.2" stroke-dasharray="3 3"'))
    o.append(circle(cx, cy, 3, 'fill="currentColor" stroke="none"'))
    o.append(ctext(cx, 252, "current out of the page", "currentColor", 12, italic=False))
    o.append(ctext(330, 70, "flux inside the conductor (red):", RED, 12, anchor="start", italic=False))
    o.append(ctext(330, 90, "links only part of the current; adds μ0/8π", RED, 12, anchor="start", italic=False))
    o.append(ctext(330, 130, "flux outside (blue): links all of it;", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(330, 150, "adds 2×10⁻⁷ ln(D/r)", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(330, 195, "Both together = a hollow tube of radius", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(330, 215, "r′ = 0.7788 r with no inside flux", "currentColor", 12, anchor="start", italic=False, weight="600"))
    write("c-ps5-flux", svg(640, 265, "\n".join(o)))


def fig_transposition():
    o = []
    ys = [50, 100, 150]
    xs = [40, 200, 360, 520]
    order = [["a", "b", "c"], ["c", "a", "b"], ["b", "c", "a"]]
    col = {"a": RED, "b": GREEN, "c": BLUE}
    for k in range(3):
        for i, ph in enumerate(order[k]):
            x1, x2 = xs[k], xs[k + 1] - 20
            o.append(line(x1, ys[i], x2, ys[i], f'stroke="{col[ph]}" stroke-width="2.4"'))
            o.append(ctext(x1 + 70, ys[i] - 12, ph, col[ph], 13))
        if k < 2:
            for i, ph in enumerate(order[k]):
                j = order[k + 1].index(ph)
                o.append(line(xs[k + 1] - 20, ys[i], xs[k + 1], ys[j], f'stroke="{col[ph]}" stroke-width="2.4"'))
    for k in range(3):
        o.append(ctext((xs[k] + xs[k + 1] - 20) / 2, 185, "one third of the length", "currentColor", 12, italic=False))
    o.append(ctext(290, 215, "each phase sits in each position for a third of the line, so all three see the same L and C", "currentColor", 12, italic=False))
    write("c-ps5-transposition", svg(580, 230, "\n".join(o)))


def fig_bundle():
    o = []
    def sub(x, y):
        return circle(x, y, 9, f'stroke="currentColor" fill="{ORANGE}" fill-opacity="0.35" stroke-width="1.6"')
    # single
    o.append(sub(70, 100)); o.append(ctext(70, 160, "single conductor", "currentColor", 12, italic=False))
    # twin
    o.append(sub(190, 100)); o.append(sub(250, 100)); o.append(line(199, 100, 241, 100, DASH)); o.append(ctext(220, 88, "d", "currentColor", 12))
    o.append(ctext(220, 160, "2-bundle: Ds = √(r′d)", "currentColor", 12, italic=False))
    # triple
    o.append(sub(360, 75)); o.append(sub(335, 118)); o.append(sub(385, 118))
    o.append(ctext(360, 160, "3-bundle: (r′d²)^(1/3)", "currentColor", 12, italic=False))
    # quad
    for x, y in [(480, 75), (530, 75), (480, 125), (530, 125)]:
        o.append(sub(x, y))
    o.append(ctext(550, 160, "4-bundle: 1.09 (r′d³)^(1/4)", "currentColor", 12, italic=False))
    o.append(ctext(300, 30, "Bundling makes the phase look like one fat conductor", "currentColor", 14, italic=False, weight="600"))
    o.append(ctext(300, 195, "bigger effective radius → lower L, higher C, lower surge impedance, less corona", GREEN, 12, italic=False))
    write("c-ps5-bundle", svg(660, 210, "\n".join(o)))


FIGS = {"c-ps5-flux": fig_flux, "c-ps5-transposition": fig_transposition, "c-ps5-bundle": fig_bundle}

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

# Skin effect: current density falls with depth below the surface
g = []
X, Y, P = axes(55, 55, 300, 150, 0, 30, 0, 1.05, "depth below the surface (mm)", "current density (share of surface value)")
g += P
g.append(poly(curve(lambda d: math.exp(-d / 11.9), 0, 30, X, Y), BLUE, 2.6))
g.append(cline(X(11.9), Y(0), X(11.9), Y(math.exp(-1)), GRAY, 1.2, "4 3"))
g.append(dot(X(11.9), Y(math.exp(-1)), 4, RED))
g.append(note(X(11.9) + 8, Y(math.exp(-1)) - 8, "skin depth δ = 11.9 mm (aluminium, 50 Hz)", 11, color=RED, anchor="start"))
g.append(note(X(11.9), Y(0) + 16, "11.9", 10, color=RED))
g.append(note(X(0.8), Y(1.0), "full density at the surface", 11, color=BLUE, anchor="start"))
g.append(note(205, 20, "current crowds to the surface; deep inside it thins out", 12, weight="600"))
save("c-ps5-skin", svg(420, 255, *g))

# Ampere's law: flux ring at radius x outside the conductor
g = []
cx, cy = 150, 140
g.append(circle(cx, cy, 30, ORANGE, fill=ORANGE, op=0.3, width=2))
g.append(note(cx, cy + 5, "I", 14, weight="600"))
g.append(circle(cx, cy, 80, BLUE, width=2.2))
g.append(circle(cx, cy, 92, BLUE, width=1.2, dash="4 3"))
for k in range(4):
    a = k * math.pi / 2 + math.pi / 4
    x, y = cx + 80 * math.cos(a), cy + 80 * math.sin(a)
    g.append(vec(x, y, x - 14 * math.sin(a), y + 14 * math.cos(a), BLUE, 2))
g.append(vec(cx + 30, cy, cx + 80, cy, CC, 1.4, head=7))
g.append(note(cx + 55, cy - 6, "x", 13, italic=True))
g.append(note(cx + 108, cy - 55, "dx", 12, italic=True))
g.append(lines(300, 70, ["path of length 2πx", "encloses all of I:"], 12, anchor="start"))
g.append(note(300, 108, "H × 2πx = I", 13, color=BLUE, anchor="start", weight="600"))
g.append(note(300, 128, "B = μ0 I / (2πx)", 13, color=BLUE, anchor="start", weight="600"))
g.append(lines(300, 160, ["flux in the thin ring dx", "per metre of line = B dx"], 12, anchor="start"))
save("c-ps5-ampere", svg(480, 250, *g))

# B against distance: rises inside, falls as 1/x outside
g = []
X, Y, P = axes(55, 40, 300, 140, 0, 4, 0, 1.15, "distance from the centre (in radii)", "flux density B")
g += P
g.append(rbox(X(0), Y(1.15), X(1), Y(0), ORANGE, fill=ORANGE, op=0.12, width=0))
g.append(poly([(X(0), Y(0)), (X(1), Y(1))], RED, 2.6))
g.append(poly(curve(lambda x: 1 / x, 1, 4, X, Y), BLUE, 2.6))
g.append(cline(X(1), Y(0), X(1), Y(1), GRAY, 1.2, "4 3"))
g.append(note(X(1), Y(0) + 16, "r", 12, italic=True))
g.append(lines(X(0.6), Y(0.3), ["inside:", "grows with x"], 11, color=RED, anchor="start"))
g.append(lines(X(2.4), Y(0.62), ["outside: falls as 1/x"], 11, color=BLUE, anchor="start"))
g.append(note(X(0.5), Y(1.08), "conductor", 11, color=ORANGE))
save("c-ps5-b-profile", svg(400, 230, *g))

# r' trick: solid conductor with inside flux = thin tube of radius 0.7788 r
g = []
for cx, lab in [(110, "solid conductor, radius r"), (330, "thin tube, radius 0.7788 r")]:
    g.append(note(cx, 30, lab, 12, weight="600"))
g.append(circle(110, 120, 60, ORANGE, fill=ORANGE, op=0.3, width=2))
for rr in (18, 34, 50):
    g.append(circle(110, 120, rr, BLUE, width=1.3, dash="3 3"))
g.append(note(110, 205, "flux inside too, linking part of I", 11, color=BLUE))
g.append(circle(330, 120, 60 * 0.7788, ORANGE, width=3))
g.append(note(330, 125, "no flux inside", 11, color=GRAY))
g.append(note(330, 205, "the outside flux from 0.7788 r to r", 11, color=BLUE))
g.append(note(330, 220, "makes up for the missing inside flux", 11, color=BLUE))
g.append(note(220, 120, "=", 26, weight="600"))
g.append(note(220, 250, "same flux linkage, so the same inductance, but only one formula", 12, color=GREEN))
save("c-ps5-rprime", svg(440, 265, *g))

# Single-phase loop: beyond the return wire the two currents cancel
g = []
ax, bx, cy = 150, 270, 120
g.append(circle(ax, cy, 14, ORANGE, fill=ORANGE, op=0.35, width=2))
g.append(circle(bx, cy, 14, ORANGE, fill=ORANGE, op=0.35, width=2))
g.append(note(ax, cy + 5, "+I", 12, weight="600"))
g.append(note(bx, cy + 5, "−I", 12, weight="600"))
g.append(circle(ax, cy, 120, BLUE, width=1.8))
g.append(circle(ax, cy, 150, GRAY, width=1.4, dash="5 4"))
g.append(cline(ax, cy - 30, bx, cy - 30, CC, 1.2))
g.append(note((ax + bx) / 2, cy - 36, "D", 12, italic=True))
g.append(lines(ax, cy + 45, ["circles up to D", "enclose only +I"], 11, color=BLUE))
g.append(lines(ax + 150, cy + 175, ["a circle bigger than D encloses +I and −I:", "net current 0, so no flux out there"], 11, color=GRAY))
save("c-ps5-loop", svg(440, 360, *g).replace('viewBox="0 0 440 360"', 'viewBox="0 -40 440 360"'))

# Seven-strand conductor with its distances
g = []
cx, cy, rr = 160, 140, 34
centres = [(cx, cy)] + [(cx + 2 * rr * math.cos(k * math.pi / 3), cy + 2 * rr * math.sin(k * math.pi / 3)) for k in range(6)]
for (x, y) in centres:
    g.append(circle(x, y, rr, ORANGE, fill=ORANGE, op=0.25, width=1.6))
p1, p2, p3, p4 = centres[1], centres[0], centres[4], centres[2]
g.append(cline(p1[0], p1[1], p3[0], p3[1], RED, 2))
g.append(cline(p1[0], p1[1], centres[5][0], centres[5][1], BLUE, 2))
g.append(cline(p1[0], p1[1], p4[0], p4[1], GREEN, 2))
for (x, y) in centres:
    g.append(dot(x, y, 3))
g.append(lines(330, 80, ["from one outer strand:", "itself: r′ = 0.7788 r", "2 neighbours and the centre: 2r"], 12, anchor="start"))
g.append(note(330, 140, "2 strands: 2√3 r", 12, color=BLUE, anchor="start"))
g.append(note(330, 160, "opposite strand: 4r", 12, color=RED, anchor="start"))
g.append(note(330, 195, "GMR = 2.177 r", 13, color=PURPLE, anchor="start", weight="600"))
g.append(note(345, 232, "(green: 2r to a neighbour)", 11, color=GREEN))
save("c-ps5-seven", svg(570, 260, *g))

# Gauss: charge on a conductor, cylinder of radius x
g = []
cx, cy = 150, 135
g.append(circle(cx, cy, 30, ORANGE, fill=ORANGE, op=0.3, width=2))
g.append(note(cx, cy + 5, "+q", 13, weight="600"))
g.append(circle(cx, cy, 85, PURPLE, width=1.8, dash="6 4"))
for k in range(8):
    a = k * math.pi / 4
    g.append(vec(cx + 34 * math.cos(a), cy + 34 * math.sin(a), cx + 112 * math.cos(a), cy + 112 * math.sin(a), RED, 1.8, head=8))
g.append(note(cx + 70, cy - 90, "imaginary cylinder, radius x", 11, color=PURPLE, anchor="start"))
g.append(lines(300, 100, ["charge q per metre inside it:", "E × 2πx = q / ε0"], 12, anchor="start"))
g.append(note(300, 145, "E = q / (2π ε0 x)", 13, color=RED, anchor="start", weight="600"))
g.append(lines(300, 175, ["field lines leave the surface;", "there is no field inside the metal"], 11, anchor="start", color=GRAY))
save("c-ps5-gauss", svg(500, 260, *g))

# Neutral plane halfway: line-to-line = two line-to-neutral in series
g = []
ay, ax, bx = 80, 80, 380
g.append(circle(ax, ay, 16, ORANGE, fill=ORANGE, op=0.35, width=2))
g.append(circle(bx, ay, 16, ORANGE, fill=ORANGE, op=0.35, width=2))
g.append(note(ax, ay + 5, "+q", 12, weight="600"))
g.append(note(bx, ay + 5, "−q", 12, weight="600"))
g.append(cline(230, 30, 230, 130, GREEN, 2, "6 4"))
g.append(note(230, 150, "neutral plane: halfway, at zero volts", 11, color=GREEN))
y2 = 200
g.append(cline(ax, ay + 16, ax, y2, CC))
g.append(cline(bx, ay + 16, bx, y2, CC))
g.append(cline(ax, y2, 140, y2, CC))
g.append(cline(155, y2 - 14, 155, y2 + 14, CC, 2.2))
g.append(cline(165, y2 - 14, 165, y2 + 14, CC, 2.2))
g.append(cline(165, y2, 295, y2, CC))
g.append(cline(295, y2 - 14, 295, y2 + 14, CC, 2.2))
g.append(cline(305, y2 - 14, 305, y2 + 14, CC, 2.2))
g.append(cline(305, y2, bx, y2, CC))
g.append(dot(230, y2, 4, GREEN))
g.append(note(160, y2 + 32, "Cn", 12))
g.append(note(300, y2 + 32, "Cn", 12))
g.append(note(230, y2 + 60, "two equal capacitors in series: Cab = Cn / 2, so Cn = 2 Cab", 12, color=BLUE, weight="600"))
save("c-ps5-neutral", svg(460, 275, *g))

# Earth as an image conductor
g = []
cx, top = 200, 60
h = 70
g.append(circle(cx, top, 14, ORANGE, fill=ORANGE, op=0.35, width=2))
g.append(note(cx, top + 5, "+q", 12, weight="600"))
g.append(circle(cx, top + 2 * h, 14, GRAY, width=1.6, dash="4 3"))
g.append(note(cx, top + 2 * h + 5, "−q", 12, color=GRAY))
g.append(rbox(40, top + h, 360, top + h + 6, GREEN, fill=GREEN, op=0.35, width=0))
g.append(note(370, top + h + 6, "ground", 11, color=GREEN, anchor="start"))
g.append(vec(cx, top + 16, cx, top + h - 2, RED, 1.8, head=8))
for dx in (-1, 1):
    g.append(path(f"M {cx + dx * 10:.1f} {top + 10:.1f} Q {cx + dx * 60:.1f} {top + h / 2:.1f} {cx + dx * 40:.1f} {top + h - 2:.1f}", RED, 1.6))
g.append(cline(cx + 40, top, cx + 40, top + h, CC, 1.2))
g.append(note(cx + 48, top + h / 2 + 4, "h", 12, italic=True, anchor="start"))
g.append(lines(cx, top + 2 * h + 40, ["the field above ground is the same as if a mirror charge −q sat at depth h:",
                                      "the 'other plate' is closer, so C rises a little"], 11, color=BLUE))
save("c-ps5-image", svg(440, 285, *g))
