"""Concept figures for Control Systems Ch 3 (stability and Routh).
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


def cross(o, px, py, col="currentColor"):
    o.append(line(px - 6, py - 6, px + 6, py + 6, f'stroke="{col}" stroke-width="2"')); o.append(line(px - 6, py + 6, px + 6, py - 6, f'stroke="{col}" stroke-width="2"'))


def fig_regions():
    o = []
    ox, oy = 320, 170
    o.append(f'<rect x="30" y="20" width="{ox - 30}" height="300" fill="{GREEN}" fill-opacity="0.08" stroke="none"/>')
    o.append(f'<rect x="{ox}" y="20" width="{610 - ox}" height="300" fill="{RED}" fill-opacity="0.08" stroke="none"/>')
    o.append(vec(30, oy, 610, oy, "currentColor", 1.2, head=7)); o.append(vec(ox, 320, ox, 20, "currentColor", 1.2, head=7))
    o.append(line(ox, 25, ox, 315, f'stroke="{ORANGE}" stroke-width="4" stroke-opacity="0.5"'))
    o.append(ctext(616, oy, "σ", "currentColor", 13, anchor="start")); o.append(ctext(ox + 8, 26, "jω", "currentColor", 13, anchor="start"))
    o.append(ctext(150, 40, "all poles here: STABLE", GREEN, 13, italic=False, weight="bold"))
    o.append(ctext(470, 40, "any pole here: UNSTABLE", RED, 13, italic=False, weight="bold"))
    for px, py in [(110, oy), (200, 110), (200, 230), (250, oy)]:
        cross(o, px, py, GREEN)
    for px, py in [(540, oy), (480, 125), (480, 215)]:
        cross(o, px, py, RED)
    cross(o, ox, 100, ORANGE); cross(o, ox, 240, ORANGE)
    o.append(ctext(ox + 12, 92, "simple poles on the jω axis:", ORANGE, 11, italic=False, anchor="start"))
    o.append(ctext(ox + 12, 108, "MARGINALLY stable (steady oscillation)", ORANGE, 11, italic=False, anchor="start"))
    o.append(circle(ox, oy, 9, f'stroke="{RED}" fill="none" stroke-width="1.6"'))
    o.append(ctext(ox + 14, oy + 20, "a repeated pole on the axis (like 1/s²): UNSTABLE", RED, 11, italic=False, anchor="start"))
    o.append(ctext(ox - 10, 300, "the jω axis is the border", ORANGE, 11, italic=False, anchor="end"))
    write("ct3-regions", svg(640, 330, "\n".join(o)))


def fig_routh():
    o = []
    rows = [("s³", ["1", "2"]), ("s²", ["1", "8"]), ("s¹", ["(1·2 − 1·8)/1 = −6", "0"]), ("s⁰", ["8", ""])]
    x0, y0, rh = 60, 70, 40
    o.append(ctext(320, 25, "Routh array for s³ + s² + 2s + 8 = 0", "currentColor", 14, italic=False, weight="bold"))
    o.append(line(x0 + 40, y0 - 20, x0 + 40, y0 + rh * 4 - 20, 'stroke="currentColor" stroke-width="1.2"'))
    o.append(f'<rect x="{x0 + 48}" y="{y0 - 18}" width="200" height="{rh * 4 - 4}" fill="{BLUE}" fill-opacity="0.08" stroke="{BLUE}" stroke-width="1.2"/>')
    for i, (p, vals) in enumerate(rows):
        y = y0 + i * rh
        o.append(ctext(x0 + 20, y, p, "currentColor", 14))
        o.append(ctext(x0 + 148, y, vals[0], RED if vals[0].endswith("−6") else "currentColor", 14, italic=False))
        o.append(ctext(x0 + 310, y, vals[1], "currentColor", 14, italic=False))
    o.append(ctext(x0 + 148, y0 + rh * 4 + 4, "first column", BLUE, 12, italic=False))
    o.append(vec(x0 + 400, y0 + rh + 8, x0 + 400, y0 + rh * 2 - 8, RED, 1.6, head=7))
    o.append(vec(x0 + 400, y0 + rh * 2 + 8, x0 + 400, y0 + rh * 3 - 8, RED, 1.6, head=7))
    o.append(ctext(x0 + 412, y0 + rh * 1.5, "+ to −  (1st change)", RED, 12, italic=False, anchor="start"))
    o.append(ctext(x0 + 412, y0 + rh * 2.5, "− to +  (2nd change)", RED, 12, italic=False, anchor="start"))
    o.append(ctext(320, y0 + rh * 4 + 34, "2 sign changes in the first column → 2 roots in the right half → unstable", "currentColor", 13, italic=False))
    write("ct3-routh", svg(640, 285, "\n".join(o)))


# ---------------------------------------------------------------------------------------------------------------
# Figures added in the Dec 2026 rewrite. They use the shared helpers in content/tools/figkit.py (imported as fk),
# so the two original figures above stay byte-identical.
# ---------------------------------------------------------------------------------------------------------------
import numpy as np  # noqa: E402
import figkit as fk  # noqa: E402

GRAY = fk.GRAY
CC = "currentColor"


def fk_cross(x, y, col, s=5.5, w=2.2):
    return (fk.cline(x - s, y - s, x + s, y + s, col, w) + fk.cline(x - s, y + s, x + s, y - s, col, w))


def fk_zero(x, y, col, r=5.5):
    return fk.circle(x, y, r, col, width=2.2)


def mini_plane(cx, cy, half, poles, col):
    """A small s-plane centred at (cx, cy). poles: (re, im) in plane units (2.5 units = half)."""
    sc = half / 2.5
    o = [fk.cline(cx - half, cy, cx + half, cy, CC, 1.0), fk.cline(cx, cy + half, cx, cy - half, CC, 1.0),
         fk.note(cx + half + 2, cy + 10, "σ", 10, anchor="end", italic=True),
         fk.note(cx + 4, cy - half + 4, "jω", 10, anchor="start", italic=True)]
    for re, im in poles:
        o.append(fk_cross(cx + re * sc, cy - im * sc, col))
    return "\n".join(o)


def mini_resp(x0, y0, w, h, f, tmax, ymax, col):
    """A small response sketch: time axis along the middle of the box (x0, y0, w, h)."""
    ym = y0 + h / 2
    o = [fk.cline(x0, ym, x0 + w + 6, ym, CC, 1.0), fk.cline(x0, y0 + h, x0, y0, CC, 1.0),
         fk.note(x0 + w + 8, ym + 9, "t", 10, anchor="end", italic=True)]
    pts = []
    for k in range(161):
        t = tmax * k / 160
        v = max(-ymax, min(ymax, f(t)))
        pts.append((x0 + t / tmax * w, ym - v / ymax * h / 2))
    o.append(fk.poly(pts, col, 2.0))
    return "\n".join(o)


def big_plane(ox, oy, sc, xmin, xmax, ymin, ymax, o, xticks=(), yticks=()):
    """Draw s-plane axes into o; return the mapper (re, im) -> (x, y). ox, oy = pixel position of the origin."""
    def P(re, im):
        return ox + re * sc, oy - im * sc
    o.append(fk.vec(P(xmin, 0)[0], oy, P(xmax, 0)[0] + 12, oy, CC, 1.2, head=7))
    o.append(fk.vec(ox, P(0, ymin)[1], ox, P(0, ymax)[1] - 12, CC, 1.2, head=7))
    o.append(fk.note(P(xmax, 0)[0] + 16, oy, "σ", 13, anchor="start", italic=True))
    o.append(fk.note(ox + 8, P(0, ymax)[1] - 12, "jω", 13, anchor="start", italic=True))
    for v, s in xticks:
        o.append(fk.cline(P(v, 0)[0], oy - 3, P(v, 0)[0], oy + 3, CC, 1.2))
        o.append(fk.note(P(v, 0)[0], oy + 14, s, 11))
    for v, s in yticks:
        o.append(fk.cline(ox - 3, P(0, v)[1], ox + 3, P(0, v)[1], CC, 1.2))
        o.append(fk.note(ox - 6, P(0, v)[1], s, 11, anchor="end"))
    return P


# ----------------------------- lesson 1 figures -----------------------------

def fig_ball():
    o = []
    # bowl
    o.append(fk.path("M 40 120 Q 115 200 190 120", CC, 2))
    o.append(fk.circle(115, 148, 11, GREEN, fill=GREEN, op=0.35))
    o.append(fk.circle(72, 128, 11, GREEN, dash="3 3", width=1.2))
    o.append(fk.path("M 84 116 Q 100 112 106 132", GREEN, 1.4))
    o.append(fk.note(115, 40, "Ball in a bowl", 13, weight="bold"))
    o.append(fk.lines(115, 190, ["push it: it rolls back", "and settles again"], 11))
    o.append(fk.note(115, 228, "STABLE", 13, color=GREEN, weight="bold"))
    # hill
    o.append(fk.path("M 250 170 Q 325 80 400 170", CC, 2))
    o.append(fk.circle(325, 114, 11, RED, fill=RED, op=0.35))
    o.append(fk.circle(372, 140, 11, RED, dash="3 3", width=1.2))
    o.append(fk.vec(340, 110, 378, 124, RED, 1.6, head=7))
    o.append(fk.note(325, 40, "Ball on a hill top", 13, weight="bold"))
    o.append(fk.lines(325, 190, ["a tiny push: it runs away", "and never comes back"], 11))
    o.append(fk.note(325, 228, "UNSTABLE", 13, color=RED, weight="bold"))
    # flat table
    o.append(fk.cline(460, 140, 610, 140, CC, 2))
    o.append(fk.circle(510, 129, 11, ORANGE, fill=ORANGE, op=0.35))
    o.append(fk.circle(560, 129, 11, ORANGE, dash="3 3", width=1.2))
    o.append(fk.vec(522, 110, 550, 110, ORANGE, 1.6, head=7))
    o.append(fk.note(535, 40, "Ball on a flat table", 13, weight="bold"))
    o.append(fk.lines(535, 190, ["push it: it moves, then stays", "wherever it stops"], 11))
    o.append(fk.note(535, 228, "MARGINALLY STABLE", 13, color=ORANGE, weight="bold"))
    write("ct3-ball", fk.svg(650, 245, "\n".join(o)))


def fig_bounded():
    o = []
    for x0, title, col, curves in [
        (45, "Bounded outputs: they stay inside a band", GREEN,
         [(lambda t: 1.6 * math.exp(-0.9 * t), GREEN, "dies out"),
          (lambda t: 1.6 * math.exp(-0.35 * t) * math.cos(2.6 * t), BLUE, "dying wave"),
          (lambda t: 0.75 * math.sin(2.2 * t), ORANGE, "steady wave")]),
        (380, "Unbounded outputs: they leave every band", RED,
         [(lambda t: 0.08 * math.exp(0.55 * t), RED, "growing e^(at)"),
          (lambda t: 0.42 * t * math.sin(2.6 * t), PURPLE, "growing wave"),
          (lambda t: 0.33 * t, ORANGE, "ramp t")])]:
        X, Y, parts = fk.axes(x0, 55, 250, 170, 0, 6, -2.2, 2.2, "time", "output")
        o += parts
        o.append(fk.note(x0 + 130, 22, title, 13, color=col, weight="bold"))
        o.append(fk.cline(X(0), Y(1.7), X(6), Y(1.7), GRAY, 1.2, "5 4"))
        o.append(fk.cline(X(0), Y(-1.7), X(6), Y(-1.7), GRAY, 1.2, "5 4"))
        o.append(fk.note(X(0) - 4, Y(1.7), "+M", 11, anchor="end", color=GRAY))
        o.append(fk.note(X(0) - 4, Y(-1.7), "−M", 11, anchor="end", color=GRAY))
        for k, (f, c, lab) in enumerate(curves):
            pts = []
            for t in np.linspace(0, 6, 400):
                if abs(f(t)) > 2.2:
                    break
                pts.append((X(t), Y(f(t))))
            o.append(fk.poly(pts, c, 2.2))
            o.append(fk.cline(x0 + k * 100, 262, x0 + 18 + k * 100, 262, c, 3))
            o.append(fk.note(x0 + 22 + k * 100, 262, lab, 10.5, anchor="start"))
    write("ct3-bounded", fk.svg(690, 278, "\n".join(o)))


def fig_pole_responses():
    o = []
    W, H = 220, 112
    for x, t, c in [(15, "LEFT half: the term dies out", GREEN), (240, "ON the jω axis", ORANGE),
                    (465, "RIGHT half: the term grows", RED)]:
        o.append(fk.note(x + W / 2, 18, t, 13, color=c, weight="bold"))
    cells = [
        (0, 0, [(-1.4, 0)], lambda t: 1.4 * math.exp(-0.8 * t), "real pole at −a: e^(−at)", GREEN),
        (1, 0, [(0, 0)], lambda t: 1.0, "single pole at 0: constant", ORANGE),
        (2, 0, [(1.4, 0)], lambda t: 0.12 * math.exp(0.6 * t), "real pole at +a: e^(at)", RED),
        (0, 1, [(-1.0, 1.6), (-1.0, -1.6)], lambda t: 1.4 * math.exp(-0.45 * t) * math.cos(3 * t),
         "pair −σ ± jω: dying wave", GREEN),
        (1, 1, [(0, 1.6), (0, -1.6)], lambda t: math.cos(3 * t), "single pair ± jω: steady wave", ORANGE),
        (2, 1, [(1.0, 1.6), (1.0, -1.6)], lambda t: 0.25 * math.exp(0.35 * t) * math.cos(3 * t),
         "pair +σ ± jω: growing wave", RED),
        (0, 2, [(-1.4, 0)], lambda t: 3.2 * t * math.exp(-1.1 * t), "DOUBLE pole at −a: t·e^(−at)", GREEN),
        (1, 2, [(0, 0)], lambda t: 0.27 * t, "DOUBLE pole at 0: ramp t", RED),
        (2, 2, [(0, 1.6), (0, -1.6)], lambda t: 0.27 * t * math.sin(3 * t), "DOUBLE pair ± jω: t·sin ωt", RED),
    ]
    for ci, ri, poles, f, lab, c in cells:
        x = 15 + ci * 225
        y = 34 + ri * (H + 10)
        o.append(fk.rbox(x, y, x + W, y + H, c, fill=c, op=0.06, r=6, width=1.2))
        o.append(mini_plane(x + 42, y + 48, 32, poles, c))
        if lab.startswith("DOUBLE"):
            for re, im in poles:
                o.append(fk.note(x + 42 + re * 32 / 2.5 + 13, y + 48 - im * 32 / 2.5 - 8, "×2", 10, color=c, weight="bold"))
        o.append(mini_resp(x + 90, y + 12, 112, 72, f, 6, 1.6, c))
        o.append(fk.note(x + W / 2, y + H - 11, lab, 11))
    write("ct3-pole-responses", fk.svg(700, 34 + 3 * (H + 10) + 2, "\n".join(o)))


def fig_resonance():
    o = []
    X, Y, parts = fk.axes(50, 75, 250, 160, 0, 6, -0.2, 3.2, "t (s)", "")
    o += parts
    o.append(fk.note(175, 20, "G(s) = 1/s (a pole at 0), input = unit step", 12, weight="bold"))
    o.append(fk.note(175, 42, "a bounded input, an unbounded output", 11, color=RED))
    o.append(fk.poly([(X(0), Y(1)), (X(6), Y(1))], GRAY, 2, "6 4"))
    o.append(fk.poly([(X(0), Y(0)), (X(6), Y(3.0))], RED, 2.4))
    o.append(fk.note(X(6), Y(1) + 14, "input: 1 (bounded)", 11, anchor="end", color=GRAY))
    o.append(fk.note(X(2.6), Y(2.2), "output = t, keeps rising", 11, anchor="end", color=RED))
    X, Y, parts = fk.axes(395, 75, 255, 160, 0, 19, -9, 9, "t (s)", "")
    o += parts
    o.append(fk.note(522, 20, "G(s) = 1/(s² + 1) (poles at ± j1), input = sin t", 12, weight="bold"))
    o.append(fk.note(522, 42, "like pushing a swing in time with itself", 11, color=RED))
    o.append(fk.poly(fk.curve(lambda t: math.sin(t), 0, 19, X, Y, 300), GRAY, 1.6, "5 3"))
    o.append(fk.poly(fk.curve(lambda t: 0.5 * (math.sin(t) - t * math.cos(t)), 0, 19, X, Y, 400), RED, 2.2))
    o.append(fk.poly(fk.curve(lambda t: 0.5 * t, 0, 18, X, Y, 20), RED, 1, "3 3"))
    o.append(fk.poly(fk.curve(lambda t: -0.5 * t, 0, 18, X, Y, 20), RED, 1, "3 3"))
    o.append(fk.note(X(19), Y(-9) + 22, "output = (sin t − t cos t)/2", 11, anchor="end", color=RED))
    o.append(fk.note(X(0.3), Y(-9) + 22, "grey: input sin t", 11, anchor="start", color=GRAY))
    write("ct3-resonance", fk.svg(690, 280, "\n".join(o)))


def fig_coeff_counter():
    o = []
    P = big_plane(330, 165, 52, -3.2, 2.0, -2.6, 2.6, o, xticks=[(-2, "−2"), (-1, "−1"), (1, "1")],
                  yticks=[(1.936, "j1.94"), (-1.936, "−j1.94")])
    bg = [f'<rect x="{P(-3.2, 0)[0]:.1f}" y="20" width="{330 - P(-3.2, 0)[0]:.1f}" height="290" fill="{GREEN}" fill-opacity="0.07"/>',
          f'<rect x="330" y="20" width="{P(2.0, 0)[0] - 330:.1f}" height="290" fill="{RED}" fill-opacity="0.07"/>']
    o = bg + o
    x, y = P(-2, 0)
    o.append(fk_cross(x, y, GREEN, 7))
    o.append(fk.note(x, y - 18, "s = −2", 12, color=GREEN))
    for im in (1.936, -1.936):
        x, y = P(0.5, im)
        o.append(fk_cross(x, y, RED, 7))
        o.append(fk.note(x + 12, y, "0.5 " + ("+" if im > 0 else "−") + " j1.94", 12, anchor="start", color=RED))
    o.append(fk.lines(108, 40, ["s³ + s² + 2s + 8 = 0", "every coefficient positive,", "no term missing ..."], 12))
    o.append(fk.lines(530, 150, ["... yet two roots sit", "in the right half:", "UNSTABLE"], 12, color=RED))
    o.append(fk.lines(108, 262, ["= (s + 2)(s² − s + 4)", "the −s inside is hidden", "after multiplying out"], 12))
    write("ct3-coeff-counter", fk.svg(620, 330, "\n".join(o)))


def fig_cancel():
    from bdkit import Diagram
    d = Diagram(700, 400)
    d.text(20, 18, "Order 1: the unstable pole comes first (unit step input u)", anchor="start", italic=False)
    a = d.block(230, 62, "1/(s − 1)", w=100)
    b = d.block(470, 62, "(s − 1)/(s + 2)", w=130)
    d.wire([(60, 62), a["l"]]); d.text(70, 47, "u")
    d.wire([a["r"], b["l"]]); d.text(350, 47, "x")
    d.wire([b["r"], (640, 62)]); d.text(650, 47, "y")
    d.text(20, 268, "Order 2: the zero comes first; a small disturbance d enters between the blocks", anchor="start", italic=False)
    c = d.block(220, 320, "(s − 1)/(s + 2)", w=130)
    s = d.sum(370, 320, {"l": "+", "t": "+"})
    e = d.block(490, 320, "1/(s − 1)", w=100)
    d.wire([(60, 320), c["l"]]); d.text(70, 305, "u")
    d.wire([c["r"], s["l"]]); d.wire([s["r"], e["l"]])
    d.wire([(370, 285), s["t"]]); d.text(382, 287, "d", anchor="start")
    d.wire([e["r"], (640, 320)]); d.text(650, 305, "y")
    d.text(350, 368, "from u: y/u = 1/(s + 2), stable.   From d: y/d = 1/(s − 1), UNSTABLE.", italic=False, size=12)
    body = d.svg().split("\n", 1)[1].rsplit("</svg>", 1)[0]
    o = [body]
    X, Y, parts = fk.axes(140, 112, 190, 90, 0, 4, 0, 16, "t", "x")
    o += parts
    o.append(fk.poly(fk.curve(lambda t: math.exp(t) - 1, 0, math.log(17), X, Y, 80), RED, 2.2))
    o.append(fk.cline(X(0), Y(15), X(4), Y(15), GRAY, 1, "4 3"))
    o.append(fk.note(X(0) - 4, Y(15), "15", 10, anchor="end", color=GRAY))
    o.append(fk.note(X(4.0), Y(15) - 9, "amplifier limit", 10, anchor="end", color=GRAY))
    o.append(fk.note(X(2.2), Y(4), "x = eᵗ − 1: runs away", 11, anchor="start", color=RED))
    o.append(fk.note(X(0) + 95, 232, "inside signal x", 11, color=RED))
    X, Y, parts = fk.axes(440, 112, 190, 90, 0, 4, 0, 0.8, "t", "y")
    o += parts
    o.append(fk.poly(fk.curve(lambda t: 0.5 * (1 - math.exp(-2 * t)), 0, 4, X, Y, 80), GREEN, 2.2))
    o.append(fk.note(X(4.0), Y(0.35), "y = 0.5(1 − e^(−2t))", 11, anchor="end", color=GREEN))
    o.append(fk.note(X(0) + 95, 232, "output y: looks fine", 11, color=GREEN))
    write("ct3-cancel", fk.svg(700, 385, "\n".join(o)))


def fig_allpass():
    o = []
    a = 1.6
    P = big_plane(170, 170, 55, -2.6, 2.6, -2.6, 2.6, o, xticks=[(-a, "−a"), (a, "+a")], yticks=[])
    xp, yp = P(-a, 0)
    xz, yz = P(a, 0)
    xw, yw = P(0, 2.0)
    o.append(fk.cline(xp, yp, xw, yw, BLUE, 2.2))
    o.append(fk.cline(xz, yz, xw, yw, PURPLE, 2.2, "6 4"))
    o.append(fk_cross(xp, yp, BLUE, 7))
    o.append(fk_zero(xz, yz, PURPLE, 7))
    o.append(fk.dot(xw, yw, 4.5))
    o.append(fk.note(xw - 8, yw - 14, "s = jω", 12, anchor="end", italic=True))
    o.append(fk.note(xp, yp + 32, "pole at −a", 12, color=BLUE))
    o.append(fk.note(xz, yz + 32, "zero at +a", 12, color=PURPLE))
    o.append(fk.note((xp + xw) / 2 - 12, (yp + yw) / 2, "√(a² + ω²)", 11, anchor="end", color=BLUE))
    o.append(fk.note((xz + xw) / 2 + 12, (yz + yw) / 2, "√(a² + ω²)", 11, anchor="start", color=PURPLE))
    o.append(fk.lines(170, 328, ["mirror images about the jω axis:", "both arrows always have the SAME length"], 12))
    X, Y, parts = fk.axes(420, 55, 220, 75, 0, 5, 0, 1.6, "ω", "|G(jω)|")
    o += parts
    o.append(fk.poly([(X(0), Y(1)), (X(5), Y(1))], GREEN, 2.6))
    o.append(fk.note(X(0) - 4, Y(1), "1", 11, anchor="end"))
    o.append(fk.note(X(2.5), Y(1) - 12, "flat: every frequency passes at full size", 11, color=GREEN))
    X, Y, parts = fk.axes(420, 195, 220, 115, 0, 5, -190, 10, "ω", "phase")
    o += parts
    o.append(fk.poly(fk.curve(lambda w: -2 * math.degrees(math.atan(w / 0.6)), 0, 5, X, Y), RED, 2.4))
    o.append(fk.cline(X(0), Y(-180), X(5), Y(-180), GRAY, 1, "4 3"))
    o.append(fk.note(X(0) - 4, Y(-180), "−180°", 11, anchor="end"))
    o.append(fk.note(X(0) - 4, Y(0) + 2, "0°", 11, anchor="end"))
    o.append(fk.note(X(1.4), Y(-110), "phase = −2 tan⁻¹(ω/a)", 11, color=RED, anchor="start"))
    o.append(fk.note(530, 20, "G(s) = (a − s)/(a + s)", 13, weight="bold"))
    write("ct3-allpass", fk.svg(680, 360, "\n".join(o)))


def fig_relative():
    o = []
    P = big_plane(290, 150, 50, -4.6, 1.0, -2.6, 2.6, o, xticks=[(-3, "−3")], yticks=[])
    xs = P(-1, 0)[0]
    o = [f'<rect x="{P(-4.6, 0)[0]:.1f}" y="15" width="{xs - P(-4.6, 0)[0]:.1f}" height="270" fill="{GREEN}" fill-opacity="0.08"/>'] + o
    o.append(fk.cline(xs, 18, xs, 282, BLUE, 1.6, "6 4"))
    o.append(fk.note(xs + 6, 292, "line s = −σ (here σ = 1)", 11, anchor="start", color=BLUE))
    for im in (2, -2):
        x, y = P(-0.3, im)
        o.append(fk_cross(x, y, ORANGE, 7))
        x, y = P(-3, im)
        o.append(fk_cross(x, y, GREEN, 7))
    o.append(fk.note(P(-0.3, 2)[0] + 10, P(-0.3, 2)[1] - 16, "A: −0.3 ± j2", 12, anchor="start", color=ORANGE))
    o.append(fk.note(P(-3, 2)[0], P(-3, 2)[1] - 18, "B: −3 ± j2", 12, color=GREEN))
    o.append(fk.note(P(-2.6, 0)[0], 185, "poles left of the line", 11, color=BLUE))
    o.append(fk.note(P(-2.6, 0)[0], 199, "die at least as fast as e^(−σt)", 11, color=BLUE))
    X, Y, parts = fk.axes(440, 35, 210, 85, 0, 8, -1.2, 1.2, "t", "")
    o += parts
    o.append(fk.poly(fk.curve(lambda t: math.exp(-0.3 * t) * math.cos(2 * t), 0, 8, X, Y, 300), ORANGE, 2))
    o.append(fk.note(550, 22, "A: dies slowly (settles in about 13 s)", 11, color=ORANGE))
    X, Y, parts = fk.axes(440, 175, 210, 85, 0, 8, -1.2, 1.2, "t", "")
    o += parts
    o.append(fk.poly(fk.curve(lambda t: math.exp(-3 * t) * math.cos(2 * t), 0, 8, X, Y, 300), GREEN, 2))
    o.append(fk.note(550, 162, "B: dies fast (settles in about 1.3 s)", 11, color=GREEN))
    write("ct3-relative", fk.svg(680, 300, "\n".join(o)))


# ----------------------------- lesson 2 figures -----------------------------

def fig_array_build():
    o = []
    x0, y0, rh = 40, 70, 40
    colx = [130, 220, 310]
    rows = [("s⁴", ["a₀", "a₂", "a₄"]), ("s³", ["a₁", "a₃", "0"]), ("s²", ["b₁", "b₂", ""]),
            ("s¹", ["c₁", "", ""]), ("s⁰", ["d₁", "", ""])]
    o.append(fk.note(345, 22, "Building the array for a₀s⁴ + a₁s³ + a₂s² + a₃s + a₄ = 0", 13, weight="bold"))
    o.append(fk.cline(x0 + 50, y0 - 18, x0 + 50, y0 + rh * 5 - 20, CC, 1.2))
    for i, (p, vals) in enumerate(rows):
        y = y0 + i * rh
        o.append(fk.note(x0 + 25, y, p, 14, italic=True))
        for j, v in enumerate(vals):
            col = BLUE if i < 2 else (GREEN if i == 2 else CC)
            o.append(fk.note(colx[j], y, v, 15, color=col))
    o.append(fk.rbox(colx[0] - 22, y0 - 16, colx[1] + 22, y0 + rh + 16, BLUE, fill=BLUE, op=0.08, r=6))
    o.append(fk.rbox(colx[0] - 27, y0 - 21, colx[0] + 22, y0 + rh + 21, ORANGE, r=8, dash="5 3"))
    o.append(fk.vec(colx[1], y0 + rh + 18, colx[0] + 16, y0 + 2 * rh - 8, GREEN, 1.6, head=7))
    tx = 380
    o.append(fk.note(tx, 62, "Rows 1 and 2: the coefficients, taken", 12, anchor="start", color=BLUE))
    o.append(fk.note(tx, 78, "alternately (a₀ a₂ a₄ ... / a₁ a₃ ...)", 12, anchor="start", color=BLUE))
    o.append(fk.note(tx, 108, "Each new number: a 2 × 2 cross product", 12, anchor="start", color=GREEN))
    o.append(fk.note(tx, 124, "of the two rows just above it, divided", 12, anchor="start", color=GREEN))
    o.append(fk.note(tx, 140, "by the first number of the row above:", 12, anchor="start", color=GREEN))
    o.append(fk.note(tx + 10, 170, "b₁ = (a₁a₂ − a₀a₃)/a₁", 14, anchor="start", italic=True))
    o.append(fk.note(tx + 10, 194, "b₂ = (a₁a₄ − a₀·0)/a₁ = a₄", 14, anchor="start", italic=True))
    o.append(fk.note(tx + 10, 218, "c₁ = (b₁a₃ − a₁b₂)/b₁", 14, anchor="start", italic=True))
    o.append(fk.note(tx + 10, 242, "d₁ = b₂ (= a₄)", 14, anchor="start", italic=True))
    o.append(fk.note(tx, 274, "orange: the divisor is always in the FIRST column", 11, anchor="start", color=ORANGE))
    write("ct3-array-build", fk.svg(690, 290, "\n".join(o)))


def fig_sign_count():
    o = []
    cases = [("(s + 1)(s + 2)(s + 3)", "s³ + 6s² + 11s + 6", [-1, -2, -3], ["1", "6", "10", "6"], 0),
             ("(s − 1)(s + 2)(s + 3)", "s³ + 4s² + s − 6", [1, -2, -3], ["1", "4", "2.5", "−6"], 1),
             ("(s − 1)(s − 2)(s + 5)", "s³ + 2s² − 13s + 10", [1, 2, -5], ["1", "2", "−18", "10"], 2)]
    for k, (fac, poly_, roots, colvals, n) in enumerate(cases):
        x = 15 + k * 228
        c = GREEN if n == 0 else RED
        o.append(fk.rbox(x, 10, x + 215, 320, c, fill=c, op=0.05, r=8, width=1.2))
        o.append(fk.note(x + 107, 30, fac, 12, weight="bold"))
        o.append(fk.note(x + 107, 48, "= " + poly_, 11))
        cx, cy = x + 107, 105
        o.append(fk.cline(x + 12, cy, x + 203, cy, CC, 1.0))
        o.append(fk.cline(cx, cy - 38, cx, cy + 38, CC, 1.0))
        o.append(fk.note(cx + 4, cy - 34, "jω", 10, anchor="start", italic=True))
        for re in roots:
            col = RED if re > 0 else GREEN
            o.append(fk_cross(cx + re * 17, cy, col, 5.5))
            o.append(fk.note(cx + re * 17, cy + 17, f"{re:+d}".replace("-", "−"), 10, color=col))
        o.append(fk.note(x + 107, 160, "first column of the array", 11, color=BLUE))
        for i, v in enumerate(colvals):
            y = 185 + i * 26
            col = RED if v.startswith("−") else CC
            o.append(fk.note(x + 80, y, ["s³", "s²", "s¹", "s⁰"][i], 12, italic=True))
            o.append(fk.note(x + 125, y, v, 13, color=col, weight="bold"))
            if i > 0 and (colvals[i - 1].startswith("−") != v.startswith("−")):
                o.append(fk.vec(x + 160, y - 22, x + 160, y - 4, RED, 1.6, head=6))
                o.append(fk.note(x + 167, y - 13, "change", 10, anchor="start", color=RED))
        o.append(fk.note(x + 107, 300, f"{n} sign change{'s' if n != 1 else ''}: {n} root{'s' if n != 1 else ''} on the right",
                         11, color=c, weight="bold"))
    write("ct3-sign-count", fk.svg(700, 330, "\n".join(o)))


def _track_roots(coeffs_of_k, ks):
    prev, out = None, []
    for k in ks:
        r = np.roots(coeffs_of_k(k))
        if prev is None:
            r = np.array(sorted(r, key=lambda z: (z.real, z.imag)))
        else:
            order, used = [], set()
            for p in prev:
                j = min((i for i in range(len(r)) if i not in used), key=lambda i: abs(r[i] - p))
                used.add(j)
                order.append(r[j])
            r = np.array(order)
        out.append(r)
        prev = r
    return np.array(out)


def fig_k_range():
    o = []
    P = big_plane(330, 178, 55, -4.8, 1.6, -2.4, 2.4, o, xticks=[(-3, "−3"), (-2, "−2"), (-1, "−1"), (1, "1")])
    ks = np.concatenate([np.linspace(0, 0.385, 300), np.linspace(0.3851, 20, 800)])
    R = _track_roots(lambda k: [1, 3, 2, k], ks)
    for b in range(3):
        seg_s = [P(z.real, z.imag) for z, k in zip(R[:, b], ks) if k <= 6]
        seg_u = [P(z.real, z.imag) for z, k in zip(R[:, b], ks) if k >= 6]
        o.append(fk.poly(seg_s, GREEN, 2.4))
        o.append(fk.poly(seg_u, RED, 2.4))
        xe, ye = P(R[-1, b].real, R[-1, b].imag)
        xb, yb = P(R[-12, b].real, R[-12, b].imag)
        o.append(fk.vec(xb, yb, xe, ye, RED if R[-1, b].real > 0 else GREEN, 2, head=9))
    for re in (0, -1, -2):
        x, y = P(re, 0)
        o.append(fk_cross(x, y, CC, 6))
    for im in (1.414, -1.414):
        x, y = P(0, im)
        o.append(fk.circle(x, y, 7, ORANGE, fill=ORANGE, op=0.4, width=2))
    x, y = P(-3, 0)
    o.append(fk.circle(x, y, 6, ORANGE, fill=ORANGE, op=0.4, width=2))
    o.append(fk.note(P(0, 1.414)[0] + 14, P(0, 1.414)[1] + 2, "K = 6: the pair crosses at ± j1.41", 12, anchor="start", color=ORANGE))
    o.append(fk.note(345, 18, "s³ + 3s² + 2s + K = 0: where the three roots go as K rises", 13, weight="bold"))
    o.append(fk.note(P(-4.7, 0)[0], P(0, 0)[1] + 40, "× = roots at K = 0: 0, −1, −2", 11, anchor="start"))
    o.append(fk.note(P(-4.7, 0)[0], 286, "green: 0 < K < 6, all roots on the left", 11, anchor="start", color=GREEN))
    o.append(fk.note(P(-4.7, 0)[0], 302, "red: K > 6, one pair has crossed to the right", 11, anchor="start", color=RED))
    yk = 352

    def KX(k):
        return 80 + (k + 3) / 15 * 540
    o.append(fk.vec(KX(-3), yk, KX(12) + 14, yk, CC, 1.2, head=7))
    o.append(fk.note(KX(12) + 20, yk, "K", 13, anchor="start", italic=True))
    for k1, k2, c, op in [(-3, 0, RED, 0.25), (0, 6, GREEN, 0.3), (6, 12, RED, 0.25)]:
        o.append(f'<rect x="{KX(k1):.1f}" y="{yk - 9}" width="{KX(k2) - KX(k1):.1f}" height="18" fill="{c}" fill-opacity="{op}"/>')
    for k, s in [(0, "0"), (6, "6")]:
        o.append(fk.dot(KX(k), yk, 5, ORANGE))
        o.append(fk.note(KX(k), yk - 19, s, 12, weight="bold"))
    o.append(fk.lines(KX(-1.5), yk + 24, ["K < 0: one real root", "on the right"], 11, color=RED))
    o.append(fk.lines(KX(3), yk + 24, ["0 < K < 6", "STABLE"], 11, color=GREEN))
    o.append(fk.lines(KX(9), yk + 24, ["K > 6: two roots", "on the right"], 11, color=RED))
    write("ct3-k-range", fk.svg(700, 398, "\n".join(o)))


def fig_symmetric():
    o = []
    o.append(fk.note(350, 18, "A zero row means a factor A(s) whose roots are mirror images through the origin", 13, weight="bold"))
    pats = [("± jω pair (the usual case)", [(0, 1.5), (0, -1.5)], ORANGE, "steady oscillation at ω"),
            ("± σ pair (real)", [(1.5, 0), (-1.5, 0)], RED, "one root on the right"),
            ("quadruplet ± σ ± jω", [(1.2, 1.2), (1.2, -1.2), (-1.2, 1.2), (-1.2, -1.2)], RED, "two roots on the right")]
    for k, (t, roots, c, res) in enumerate(pats):
        cx, cy = 115 + k * 235, 125
        o.append(fk.cline(cx - 80, cy, cx + 80, cy, CC, 1.1))
        o.append(fk.cline(cx, cy - 80, cx, cy + 80, CC, 1.1))
        o.append(fk.note(cx + 82, cy + 12, "σ", 11, anchor="end", italic=True))
        o.append(fk.note(cx + 5, cy - 76, "jω", 11, anchor="start", italic=True))
        r0 = roots[0]
        o.append(fk.cline(cx + r0[0] * 40, cy - r0[1] * 40, cx - r0[0] * 40, cy + r0[1] * 40, GRAY, 1, "4 3"))
        for re, im in roots:
            col = RED if re > 0 else (ORANGE if re == 0 else GREEN)
            o.append(fk_cross(cx + re * 40, cy - im * 40, col, 6.5))
        o.append(fk.dot(cx, cy, 3))
        o.append(fk.note(cx, 225, t, 12, weight="bold"))
        o.append(fk.note(cx, 243, res, 11, color=c))
    o.append(fk.note(350, 272, "If s₀ is a root of A(s), so is −s₀, because A(s) has only even powers of s.", 12))
    write("ct3-symmetric", fk.svg(700, 290, "\n".join(o)))


def fig_shift():
    o = []
    P = big_plane(470, 150, 70, -3.6, 1.2, -1.8, 1.8, o, xticks=[(-3, "−3"), (-2, "−2"), (-1, "−1")], yticks=[])
    xs = P(-0.5, 0)[0]
    o.append(fk.vec(xs, 275, xs, 30, BLUE, 1.6, head=7))
    o.append(fk.note(xs - 6, 22, "new 'jω axis' at s = −0.5", 12, anchor="end", color=BLUE))
    for re in (-1, -2, -3):
        x, y = P(re, 0)
        o.append(fk_cross(x, y, GREEN, 7))
        o.append(fk.note(x, y - 18, f"z = {re + 0.5:g}".replace("-", "−"), 11, color=GREEN))
    o.append(fk.vec(xs, 240, P(0, 0)[0], 240, BLUE, 1.4, head=6))
    o.append(fk.note(P(0, 0)[0] + 6, 240, "0.5", 11, anchor="start", color=BLUE))
    o.append(fk.lines(150, 60, ["Roots of s³ + 6s² + 11s + 6: −1, −2, −3.", "Put s = z − 0.5 and run Routh in z.",
                                "No sign change: every root lies left", "of s = −0.5 (dies faster than e^(−0.5t))."], 12))
    write("ct3-shift", fk.svg(610, 290, "\n".join(o)))


FIGS = {"ct3-regions": fig_regions, "ct3-routh": fig_routh,
        "ct3-ball": fig_ball, "ct3-bounded": fig_bounded, "ct3-pole-responses": fig_pole_responses,
        "ct3-resonance": fig_resonance, "ct3-coeff-counter": fig_coeff_counter, "ct3-cancel": fig_cancel,
        "ct3-allpass": fig_allpass, "ct3-relative": fig_relative,
        "ct3-array-build": fig_array_build, "ct3-sign-count": fig_sign_count, "ct3-k-range": fig_k_range,
        "ct3-symmetric": fig_symmetric, "ct3-shift": fig_shift}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
