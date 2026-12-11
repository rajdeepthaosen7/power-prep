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
