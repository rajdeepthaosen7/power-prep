"""Concept figures for Electric Circuits Ch 6 (sinusoidal steady state).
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


def phasor_panel(o, cx, cy, title, iang, note):
    o.append(line(cx - 70, cy, cx + 80, cy, 'stroke="currentColor" stroke-width="0.8" stroke-dasharray="3 3"'))
    o.append(vec(cx, cy, cx + 75, cy, BLUE, 2.4, head=9))
    o.append(ctext(cx + 80, cy - 12, "V", BLUE, 13, anchor="start"))
    dy = 12 if iang == 0 else 0
    x2, y2 = pol(cx, cy + dy, 55, iang)
    o.append(vec(cx, cy + dy, x2, y2, RED, 2.4, head=9))
    o.append(ctext(x2 + (12 if iang >= 0 else 12), y2 + (0 if iang == 0 else (-6 if iang > 0 else 8)), "I", RED, 13, anchor="start"))
    o.append(ctext(cx, cy - 95, title, "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(cx, cy + 90, note, "currentColor", 11, italic=False))


def fig_phasors():
    o = []
    phasor_panel(o, 110, 130, "Resistor", 0, "I in phase with V")
    phasor_panel(o, 340, 130, "Inductor", -90, "I lags V by 90°")
    phasor_panel(o, 570, 130, "Capacitor", 90, "I leads V by 90°")
    o.append(ctext(340, 250, "memory aid: ELI the ICE man (E before I in L; I before E in C)", "currentColor", 12, italic=False))
    write("ec6-phasors", svg(680, 265, "\n".join(o)))


def fig_triangle():
    o = []
    x0, y0 = 80, 200
    R, X = 220, 130
    o.append(f'<polygon points="{x0},{y0} {x0 + R},{y0} {x0 + R},{y0 - X}" stroke="currentColor" fill="{BLUE}" fill-opacity="0.08" stroke-width="2"/>')
    o.append(ctext(x0 + R / 2, y0 + 18, "R (ohms)", "currentColor", 13, italic=False))
    o.append(ctext(x0 + R + 10, y0 - X / 2, "X = XL − XC", "currentColor", 13, italic=False, anchor="start"))
    o.append(ctext(x0 + R / 2 - 30, y0 - X / 2 - 16, "|Z| = √(R² + X²)", BLUE, 13, italic=False, anchor="end"))
    o.append(f'<path d="M{x0 + 45},{y0} A45,45 0 0,0 {x0 + 45 * math.cos(math.atan2(X, R)):.1f},{y0 - 45 * math.sin(math.atan2(X, R)):.1f}" {L}/>')
    o.append(ctext(x0 + 56, y0 - 12, "φ", "currentColor", 14, anchor="start"))
    o.append(ctext(530, 70, "impedance triangle", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(530, 96, "cos φ = R / |Z| = power factor", "currentColor", 12, italic=False))
    o.append(ctext(530, 118, "multiply every side by I²:", "currentColor", 12, italic=False))
    o.append(ctext(530, 140, "R → P (W), X → Q (VAR), Z → S (VA)", GREEN, 12, italic=False))
    o.append(ctext(530, 162, "the same shape is the power triangle", "currentColor", 12, italic=False))
    write("ec6-triangle", svg(680, 230, "\n".join(o)))


FIGS = {"ec6-phasors": fig_phasors, "ec6-triangle": fig_triangle}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
