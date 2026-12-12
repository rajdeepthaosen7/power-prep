"""Concept figures for Electric Circuits Ch 10 (two-port networks).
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


def fig_box():
    o = []
    o.append(f'<rect x="230" y="40" width="200" height="140" rx="8" stroke="currentColor" fill="{BLUE}" fill-opacity="0.08" stroke-width="1.8"/>')
    o.append(ctext(330, 110, "linear network", "currentColor", 13, italic=False))
    o.append(ctext(330, 130, "(no independent sources)", "currentColor", 11, italic=False))
    for x1, x2, xt in [(110, 230, 100), (430, 550, 560)]:
        o.append(line(x1, 60, x2, 60)); o.append(line(x1, 160, x2, 160))
        o.append(circle(xt + (6 if xt < 300 else -6), 60, 4)); o.append(circle(xt + (6 if xt < 300 else -6), 160, 4))
    o.append(vec(150, 60, 190, 60, RED, 2, head=8)); o.append(ctext(170, 44, "I1", RED, 13))
    o.append(vec(510, 60, 470, 60, RED, 2, head=8)); o.append(ctext(490, 44, "I2", RED, 13))
    o.append(ctext(120, 85, "+", "currentColor", 14, italic=False)); o.append(ctext(120, 140, "−", "currentColor", 14, italic=False)); o.append(ctext(135, 112, "V1", BLUE, 13, anchor="start"))
    o.append(ctext(540, 85, "+", "currentColor", 14, italic=False)); o.append(ctext(540, 140, "−", "currentColor", 14, italic=False)); o.append(ctext(525, 112, "V2", BLUE, 13, anchor="end"))
    o.append(ctext(70, 112, "port 1", "currentColor", 12, italic=False)); o.append(ctext(600, 112, "port 2", "currentColor", 12, italic=False))
    o.append(ctext(330, 215, "both currents flow INTO the network; pick any two of V1, I1, V2, I2 as inputs", "currentColor", 12, italic=False))
    o.append(ctext(330, 237, "Z: V from I; Y: I from V; h: V1, I2 from I1, V2; ABCD: V1, I1 from V2, −I2", BLUE, 12, italic=False))
    write("ec10-box", svg(660, 250, "\n".join(o)))


FIGS = {"ec10-box": fig_box}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
