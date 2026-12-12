"""Concept figures for CRO and digital instruments.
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


def poly(pts, col, w=2.2):
    return '<polyline points="%s" stroke="%s" fill="none" stroke-width="%s"/>' % (" ".join("%.1f,%.1f" % p for p in pts), col, w)


def lissa(cx, cy, r, fx, fy, ph, col):
    pts = []
    for i in range(361):
        t = 2 * math.pi * i / 360
        pts.append((cx + r * math.sin(fx * t + math.radians(ph)), cy - r * math.sin(fy * t)))
    return poly(pts, col)


def me5():
    o = []
    panels = [(0, 1, 1, "same freq, 0°", "straight line"),
              (45, 1, 1, "same freq, 45°", "tilted ellipse"),
              (90, 1, 1, "same freq, 90°", "circle"),
              (0, 2, 1, "fx : fy = 2 : 1", "figure of eight")]
    cols = [BLUE, GREEN, PURPLE, RED]
    for i, (ph, fx, fy, top, bot) in enumerate(panels):
        cx = 85 + i * 160
        o.append('<rect x="%d" y="40" width="130" height="130" %s/>' % (cx - 65, DASH))
        o.append(lissa(cx, 105, 55, fx, fy, ph, cols[i]))
        o.append(ctext(cx, 28, top, "currentColor", 12, italic=False))
        o.append(ctext(cx, 192, bot, cols[i], 12, italic=False))
    o.append(ctext(330, 225, "for any ellipse: sin(phase) = Y0 / Ymax (where the figure cuts the Y axis, over its full height)", "currentColor", 12, italic=False))
    o.append(ctext(330, 247, "frequency ratio fy / fx = (times it touches a horizontal side) / (times it touches a vertical side)", "currentColor", 12, italic=False))
    write("me5-lissajous", svg(660, 262, "\n".join(o)))


FIGS = {"me5-lissajous": me5}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
