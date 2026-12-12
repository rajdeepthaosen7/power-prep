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
