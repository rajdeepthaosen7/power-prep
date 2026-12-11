"""Concept figures for z-transform.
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


def zpanel(o, cx, cy, title, mode, col):
    R = 70
    if mode == "out":
        o.append('<path d="M%d %d h220 v220 h-220 Z M%d %d a40 40 0 1 0 80 0 a40 40 0 1 0 -80 0 Z" fill="%s" fill-rule="evenodd" opacity="0.12"/>' % (cx - 110, cy - 110, cx - 40, cy, col))
    else:
        o.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity="0.12" stroke="none"/>' % (cx, cy, 40, col))
    o.append(circle(cx, cy, R, DASH))
    o.append(line(cx - 110, cy, cx + 110, cy, 'stroke="currentColor" stroke-width="1.2"'))
    o.append(line(cx, cy - 110, cx, cy + 110, 'stroke="currentColor" stroke-width="1.2"'))
    o.append(circle(cx, cy, 40, 'stroke="%s" fill="none" stroke-width="1.6"' % col))
    x = cx + 40
    o.append(line(x - 6, cy - 6, x + 6, cy + 6, 'stroke="%s" stroke-width="2.4"' % col))
    o.append(line(x - 6, cy + 6, x + 6, cy - 6, 'stroke="%s" stroke-width="2.4"' % col))
    o.append(ctext(cx, cy - 122, title, col, 13, italic=False))
    o.append(ctext(cx + R * 0.72 + 4, cy - R * 0.72 - 4, "|z| = 1", "currentColor", 11, anchor="start", italic=False))


def ss7():
    o = []
    zpanel(o, 160, 150, "right-sided (causal): ROC |z| > |a|", "out", GREEN)
    zpanel(o, 470, 150, "left-sided: ROC |z| < |a|", "in", PURPLE)
    o.append(ctext(315, 285, "pole at z = a (here |a| < 1). Stable means the ROC contains the unit circle (dashed).", "currentColor", 12, italic=False))
    o.append(ctext(315, 303, "causal and stable: every pole inside the unit circle", "currentColor", 12, italic=False))
    write("ss7-roc", svg(630, 315, "\n".join(o)))


FIGS = {"ss7-roc": ss7}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
