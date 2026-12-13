"""Concept figures for Control Systems Ch 4 (root locus).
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


import numpy as np


def cross(o, px, py, col="currentColor"):
    o.append(line(px - 6, py - 6, px + 6, py + 6, f'stroke="{col}" stroke-width="2"')); o.append(line(px - 6, py + 6, px + 6, py - 6, f'stroke="{col}" stroke-width="2"'))


def branches(den, kmax, n=1500):
    """Track the closed-loop roots of den(s) + K = 0 as K rises; return one list of points per branch."""
    ks = np.concatenate([np.linspace(0, 1, n // 3) ** 3 * kmax * 0.05, np.linspace(kmax * 0.05, kmax, n)])
    prev = np.sort_complex(np.roots(den))
    out = [[r] for r in prev]
    for k in ks[1:]:
        p = list(den); p[-1] += k
        r = list(np.roots(p))
        cur = []
        for q in prev:
            j = min(range(len(r)), key=lambda i: abs(r[i] - q))
            cur.append(r.pop(j))
        for b, q in zip(out, cur):
            b.append(q)
        prev = cur
    return out


def axes(o, X, Y, xmin, xmax, ymin, ymax, ticks):
    o.append(vec(X(xmin), Y(0), X(xmax), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(ymin), X(0), Y(ymax), "currentColor", 1.2, head=7))
    o.append(ctext(X(xmax) + 6, Y(0), "σ", "currentColor", 13, anchor="start")); o.append(ctext(X(0) + 8, Y(ymax) + 4, "jω", "currentColor", 13, anchor="start"))
    for v in ticks:
        o.append(line(X(v), Y(0) - 3, X(v), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"'))
        o.append(ctext(X(v), Y(0) + 14, f"{v:g}".replace("-", "−"), "currentColor", 11, italic=False))


def draw(o, X, Y, bs):
    for b in bs:
        pts = " ".join(f"{X(z.real):.1f},{Y(z.imag):.1f}" for z in b)
        o.append(f'<polyline points="{pts}" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')


def fig_simple():
    o = []
    X = lambda x: 300 + x * 110
    Y = lambda y: 170 - y * 60
    axes(o, X, Y, -2.6, 1.0, -2.6, 2.6, [-2, -1])
    draw(o, X, Y, branches([1, 2, 0], 8))
    cross(o, X(0), Y(0)); cross(o, X(-2), Y(0))
    o.append(circle(X(-1), Y(0), 4, f'fill="{RED}" stroke="none"'))
    o.append(ctext(X(-1) + 8, Y(0) + 26, "breakaway at s = −1 (K = 1)", RED, 11, italic=False, anchor="start"))
    o.append(ctext(X(-1) - 8, Y(2.3), "K grows ↑", BLUE, 11, italic=False, anchor="end"))
    o.append(ctext(X(-1) - 8, Y(-2.3), "K grows ↓", BLUE, 11, italic=False, anchor="end"))
    o.append(ctext(X(-2), Y(0) - 16, "pole", "currentColor", 11, italic=False))
    o.append(ctext(X(0) - 22, Y(0) - 16, "pole", "currentColor", 11, italic=False))
    o.append(ctext(470, 40, "G(s)H(s) = K / (s(s + 2))", "currentColor", 13, italic=False, anchor="start"))
    o.append(ctext(470, 62, "stable for every K > 0,", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(470, 78, "but more K gives more overshoot", "currentColor", 11, italic=False, anchor="start"))
    write("ct4-simple", svg(680, 340, "\n".join(o)))


def fig_third():
    o = []
    X = lambda x: 360 + x * 95
    Y = lambda y: 190 - y * 52
    axes(o, X, Y, -3.4, 1.6, -3.2, 3.2, [-3, -2, -1, 1])
    bs = branches([1, 3, 2, 0], 40)
    bs = [[z for z in b if abs(z.imag) < 3.1 and z.real > -3.3] for b in bs]
    draw(o, X, Y, bs)
    for p in (0, -1, -2):
        cross(o, X(p), Y(0))
    # asymptotes from the centroid -1 at ±60° and 180°
    for ang in (60, -60):
        a = math.radians(ang)
        o.append(line(X(-1), Y(0), X(-1 + 3.4 * math.cos(a)), Y(3.4 * math.sin(a)), f'stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="6 4"'))
    o.append(circle(X(-1), Y(0), 4, f'fill="{ORANGE}" stroke="none"'))
    o.append(ctext(X(-1) - 10, Y(0) + 30, "centroid −1", ORANGE, 11, italic=False, anchor="end"))
    o.append(ctext(X(-0.5) - 4, Y(1.25), "asymptote 60°", ORANGE, 11, italic=False, anchor="end"))
    bx = -1 + 1 / math.sqrt(3)
    o.append(circle(X(bx), Y(0), 4, f'fill="{RED}" stroke="none"'))
    o.append(line(X(bx), Y(0), X(-1.25), Y(0.5), f'stroke="{RED}" stroke-width="1"'))
    o.append(ctext(X(-1.3), Y(0.55), "breakaway −0.42", RED, 11, italic=False, anchor="end"))
    w = math.sqrt(2)
    for s_ in (1, -1):
        o.append(circle(X(0), Y(s_ * w), 4, f'fill="{GREEN}" stroke="none"'))
    o.append(ctext(X(0) + 10, Y(w) - 2, "crosses at ±j1.41 when K = 6", GREEN, 11, italic=False, anchor="start"))
    o.append(ctext(30, 30, "G(s)H(s) = K / (s(s + 1)(s + 2))", "currentColor", 13, italic=False, anchor="start"))
    o.append(ctext(30, 52, "stable only for 0 < K < 6", "currentColor", 11, italic=False, anchor="start"))
    write("ct4-third", svg(680, 380, "\n".join(o)))


# ---------------------------------------------------------------- new concept figures (Dec 2026 rewrite)
from bdkit import Diagram  # noqa: E402

GRAY = "#8a8f98"
TEAL = "#0f9d9a"


def pt(s, x, y, color, size=11, anchor="middle"):
    """Plain (not italic) label."""
    return ctext(x, y, s, color, size, anchor=anchor, italic=False)


def zero_mark(o, px, py, col="currentColor"):
    o.append(circle(px, py, 6, f'stroke="{col}" stroke-width="2" fill="none"'))


def fdot(o, px, py, col, r=4):
    o.append(circle(px, py, r, f'fill="{col}" stroke="none"'))


def locus(num, den, kmax, n=4000, crit=()):
    """Closed-loop roots of den(s) + K num(s) = 0 for K from 0 to kmax, one list of points per branch.
    crit = K values where two roots meet (breakaway / break-in): sampled very finely near them."""
    den = np.array(den, float)
    num = np.concatenate([np.zeros(len(den) - len(num)), np.array(num, float)])
    ks = list(kmax * np.linspace(0, 1, n) ** 3)
    for k0 in crit:
        d = np.linspace(0, 1, 400) ** 2 * 0.05 * max(k0, 0.05)
        ks += list(k0 - d) + list(k0 + d)
    ks = np.array(sorted(k for k in ks if 0 <= k <= kmax))
    prev = list(np.roots(den))
    out = [[r] for r in prev]
    for k in ks[1:]:
        r = list(np.roots(den + k * num))
        cur = []
        for q in prev:
            if not r:
                break
            j = min(range(len(r)), key=lambda i: abs(r[i] - q))
            cur.append(r.pop(j))
        for b, q in zip(out, cur):
            b.append(q)
        prev = cur
    return out


def draw_clip(o, X, Y, bs, box, color=BLUE, width=2.4):
    """Draw each branch, cut where it leaves the window box = (xmin, xmax, ymin, ymax)."""
    xmin, xmax, ymin, ymax = box
    for b in bs:
        seg = []
        last = None
        for z in b:
            if xmin <= z.real <= xmax and ymin <= z.imag <= ymax:
                px, py = X(z.real), Y(z.imag)
                if last is None or math.hypot(px - last[0], py - last[1]) > 2.0:
                    seg.append(f"{px:.1f},{py:.1f}")
                    last = (px, py)
            else:
                last = None
                if len(seg) > 1:
                    o.append(f'<polyline points="{" ".join(seg)}" stroke="{color}" fill="none" stroke-width="{width}"/>')
                seg = []
        if len(seg) > 1:
            o.append(f'<polyline points="{" ".join(seg)}" stroke="{color}" fill="none" stroke-width="{width}"/>')


def arc(o, cx, cy, r, a1, a2, color, width=1.4):
    """Arc of radius r (px) round (cx, cy) from angle a1 to a2 (degrees, counter-clockwise, maths sense)."""
    pts = []
    n = max(8, int(abs(a2 - a1) / 4))
    for i in range(n + 1):
        a = math.radians(a1 + (a2 - a1) * i / n)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy - r * math.sin(a):.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" stroke="{color}" fill="none" stroke-width="{width}"/>')


def seg_axis(o, X, Y, a, b, color=BLUE, width=5):
    o.append(f'<line x1="{X(a):.1f}" y1="{Y(0):.1f}" x2="{X(b):.1f}" y2="{Y(0):.1f}" stroke="{color}" stroke-width="{width}" stroke-opacity="0.55"/>')


def ray(o, X, Y, x0, ang, length, color=ORANGE, width=1.3):
    a = math.radians(ang)
    o.append(line(X(x0), Y(0), X(x0 + length * math.cos(a)), Y(length * math.sin(a)),
                  f'stroke="{color}" stroke-width="{width}" stroke-dasharray="6 4"'))


# ---------------- lesson 1 ----------------
def fig_loop():
    d = Diagram(660, 215)
    s = d.sum(110, 70, {"l": "+", "b": "−"})
    k = d.block(220, 70, "K", w=60)
    g = d.block(360, 70, "G(s)", w=80)
    h = d.block(360, 150, "H(s)", w=80)
    d.wire([(30, 70), s["l"]]); d.text(42, 55, "R(s)")
    d.wire([s["r"], k["l"]]); d.wire([k["r"], g["l"]])
    d.wire([g["r"], (520, 70)]); d.text(530, 55, "C(s)")
    d.dot(470, 70); d.wire([(470, 70), (470, 150), h["r"]]); d.wire([h["l"], (110, 150), s["b"]])
    # a knob drawn on the K block
    d.items.append(circle(220, 22, 13, f'stroke="{RED}" stroke-width="2" fill="none"'))
    d.items.append(line(220, 22, 229, 12, f'stroke="{RED}" stroke-width="2.4"'))
    d.items.append(ctext(245, 18, "turn up K", RED, 12, anchor="start", italic=False))
    d.items.append(ctext(220, 98, "gain knob", RED, 11, italic=False))
    d.items.append(ctext(30, 195, "Loop (open-loop) transfer function = K·G(s)H(s) = K·G0(s).  Closed-loop poles: roots of 1 + K·G0(s) = 0.",
                         "currentColor", 12, anchor="start", italic=False))
    write("ct4-loop", d.svg())


def fig_moving():
    o = []
    X = lambda x: 330 + x * 115
    Y = lambda y: 200 - y * 52
    axes(o, X, Y, -2.6, 0.8, -3.5, 3.5, [])
    draw_clip(o, X, Y, locus([1], [1, 2, 0], 13, crit=(1,)), (-2.6, 0.8, -3.4, 3.4), BLUE, 1.6)
    cross(o, X(0), Y(0)); cross(o, X(-2), Y(0))
    o.append(pt("−2", X(-2), Y(0) + 16, "currentColor", 11))
    o.append(pt("0", X(0) + 8, Y(0) + 16, "currentColor", 11))
    # real-axis roots: K = 0 and 0.75 above the axis, 0.5 below
    rl = [(-2, 0, "K = 0", 1), (0, 0, "K = 0", 1), (-1.707, 0.5, "0.5", -1), (-0.293, 0.5, "0.5", -1),
          (-1.5, 0.75, "0.75", 1), (-0.5, 0.75, "0.75", 1)]
    for x, k, lab, side in rl:
        if k > 0:
            fdot(o, X(x), Y(0), PURPLE)
        if x == 0:
            o.append(pt(lab, X(x) + 8, Y(0) - 17, PURPLE, 11, anchor="start"))
        else:
            o.append(pt(lab, X(x), Y(0) - side * 17, PURPLE, 11))
    fdot(o, X(-1), Y(0), RED, 5)
    for k in (2, 5, 10):
        w = math.sqrt(k - 1)
        for sg in (1, -1):
            fdot(o, X(-1), Y(sg * w), PURPLE)
        o.append(pt(f"K = {k}:  −1 ± j{w:g}" if w == int(w) else f"K = {k}", X(-1) + 12, Y(w), PURPLE, 11, anchor="start"))
    o.append(pt("K = 1: both poles meet at −1", X(-1) - 12, Y(0) + 40, RED, 11, anchor="end"))
    o.append(pt("s² + 2s + K = 0", 470, 40, "currentColor", 13, anchor="start"))
    o.append(pt("K below 1: two real poles,", 470, 66, "currentColor", 11, anchor="start"))
    o.append(pt("sliding towards each other", 470, 82, "currentColor", 11, anchor="start"))
    o.append(pt("K above 1: a complex pair,", 470, 106, "currentColor", 11, anchor="start"))
    o.append(pt("moving up and down the line σ = −1", 470, 122, "currentColor", 11, anchor="start"))
    write("ct4-moving", svg(700, 400, "\n".join(o)))


def fig_steps():
    o = []
    ox, oy, w, h = 60, 30, 480, 230
    tmax, ymax = 8.0, 1.5
    X = lambda t: ox + t / tmax * w
    Y = lambda y: oy + h - y / ymax * h
    o.append(vec(X(0), Y(0), X(tmax) + 14, Y(0), "currentColor", 1.2, head=7))
    o.append(vec(X(0), Y(0), X(0), Y(ymax) - 10, "currentColor", 1.2, head=7))
    o.append(pt("t (s)", X(tmax) + 30, Y(0), "currentColor", 12, anchor="start"))
    o.append(pt("c(t)", X(0) - 6, Y(ymax) - 14, "currentColor", 12, anchor="end"))
    o.append(line(X(0), Y(1), X(tmax), Y(1), DASH))
    o.append(pt("1", X(0) - 8, Y(1), "currentColor", 11, anchor="end"))
    for t in (2, 4, 6, 8):
        o.append(line(X(t), Y(0) - 3, X(t), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"'))
        o.append(pt(str(t), X(t), Y(0) + 14, "currentColor", 11))
    cols = {0.5: GREEN, 2: BLUE, 10: RED}
    for K, col in cols.items():
        dt = 0.0005
        y = v = 0.0
        pts = []
        for i in range(int(tmax / dt) + 1):
            if i % 40 == 0:
                pts.append(f"{X(i * dt):.1f},{Y(y):.1f}")
            a = K * 1.0 - 2 * v - K * y
            v += a * dt
            y += v * dt
        o.append(f'<polyline points="{" ".join(pts)}" stroke="{col}" fill="none" stroke-width="2.2"/>')
    o.append(pt("K = 10: fast, but overshoots about 35 %", 560, 60, RED, 12, anchor="start"))
    o.append(pt("K = 2: quick, small overshoot (4 %)", 560, 90, BLUE, 12, anchor="start"))
    o.append(pt("K = 0.5: slow, no overshoot", 560, 120, GREEN, 12, anchor="start"))
    o.append(pt("Closed loop: K / (s² + 2s + K), unit step input", 560, 160, "currentColor", 11, anchor="start"))
    write("ct4-steps", svg(860, 290, "\n".join(o)))


def fig_vectors():
    o = []
    X = lambda x: 360 + x * 75
    Y = lambda y: 230 - y * 75
    axes(o, X, Y, -5.2, 1.0, -0.8, 2.9, [-4, -3, -2, -1])
    P = (-2, 2)
    cross(o, X(0), Y(0)); cross(o, X(-4), Y(0))
    # helper rays to the right from each pole
    for p in (0, -4):
        o.append(line(X(p), Y(0), X(p) + 70, Y(0), f'stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3"'))
    o.append(vec(X(-4), Y(0), X(P[0]), Y(P[1]), ORANGE, 2.4))
    o.append(vec(X(0), Y(0), X(P[0]), Y(P[1]), PURPLE, 2.4))
    arc(o, X(-4), Y(0), 34, 0, 45, ORANGE, 1.6)
    o.append(pt("45°", X(-4) + 46, Y(0) - 14, ORANGE, 12))
    arc(o, X(0), Y(0), 26, 0, 135, PURPLE, 1.6)
    o.append(pt("135°", X(0) + 10, Y(0) - 38, PURPLE, 12, anchor="start"))
    fdot(o, X(P[0]), Y(P[1]), RED, 5)
    o.append(pt("test point s = −2 + j2", X(P[0]), Y(P[1]) - 18, RED, 12))
    o.append(pt("length 2.83", X(-3) - 14, Y(1) + 4, ORANGE, 11, anchor="end"))
    o.append(pt("length 2.83", X(-1) + 14, Y(1) + 4, PURPLE, 11, anchor="start"))
    o.append(pt("pole at −4", X(-4), Y(0) + 32, "currentColor", 11))
    o.append(pt("pole at 0", X(0) + 4, Y(0) + 32, "currentColor", 11))
    tx = 520
    o.append(pt("G0(s) = 1 / (s(s + 4))", tx, 40, "currentColor", 13, anchor="start"))
    o.append(pt("Each factor (s − pole) is an arrow", tx, 70, "currentColor", 11, anchor="start"))
    o.append(pt("from that pole to the test point.", tx, 86, "currentColor", 11, anchor="start"))
    o.append(pt("Angle of G0 = − (135° + 45°) = −180°", tx, 116, RED, 12, anchor="start"))
    o.append(pt("so the point IS on the root locus.", tx, 134, RED, 11, anchor="start"))
    o.append(pt("K = 2.83 × 2.83 = 8 (product of lengths)", tx, 164, GREEN, 12, anchor="start"))
    write("ct4-vectors", svg(820, 300, "\n".join(o)))


def fig_start_end():
    o = []
    X = lambda x: 560 + x * 52
    Y = lambda y: 190 - y * 52
    box = (-8.6, 0.9, -3.2, 3.2)
    axes(o, X, Y, -8.6, 1.0, -3.3, 3.3, [-8, -7, -6, -5, -4, -3, -2, -1])
    draw_clip(o, X, Y, locus([1, 4], [1, 3, 2], 400, crit=(0.101, 9.899)), box)
    cross(o, X(-1), Y(0)); cross(o, X(-2), Y(0)); zero_mark(o, X(-4), Y(0))
    o.append(pt("start (K = 0):", X(-1.3), Y(0.75), GREEN, 11, anchor="start"))
    o.append(pt("the poles −1, −2", X(-1.3), Y(0.75) + 15, GREEN, 11, anchor="start"))
    o.append(pt("end (K → ∞): the zero −4", X(-4), Y(0) + 30, RED, 11))
    o.append(vec(X(-7.4), Y(0) + 46, X(-8.5), Y(0) + 46, RED, 1.6))
    o.append(pt("second branch runs off to −∞", X(-7.3), Y(0) + 46, RED, 11, anchor="start"))
    w1 = math.sqrt(2)
    for sg in (1, -1):
        fdot(o, X(-2), Y(sg * w1), PURPLE)
    o.append(pt("K = 1: −2 ± j1.41", X(-2) + 10, Y(w1) - 10, PURPLE, 11, anchor="start"))
    fdot(o, X(-6), Y(0), PURPLE); fdot(o, X(-7), Y(0), PURPLE)
    o.append(pt("K = 10: −6 and −7", X(-7.15), Y(0) - 16, PURPLE, 11, anchor="end"))
    o.append(pt("G(s)H(s) = K(s + 4) / ((s + 1)(s + 2))", 20, 24, "currentColor", 13, anchor="start"))
    o.append(pt("K = 100: roots −4.06 and −98.9", 20, 44, "currentColor", 11, anchor="start"))
    write("ct4-start-end", svg(660, 370, "\n".join(o)))


# ---------------- lesson 2 ----------------
def fig_real_axis():
    o = []
    X = lambda x: 560 + x * 80
    Y = lambda y: 175 - y * 60
    axes(o, X, Y, -6.6, 1.0, -2.6, 2.6, [-6, -5, -4, -3])
    T = -2
    cross(o, X(0), Y(0)); cross(o, X(-5), Y(0)); cross(o, X(-3), Y(2)); cross(o, X(-3), Y(-2)); zero_mark(o, X(-6), Y(0))
    fdot(o, X(T), Y(0), RED, 5)
    o.append(vec(X(-3), Y(2), X(T) - 3, Y(0) - 5, TEAL, 2))
    o.append(vec(X(-3), Y(-2), X(T) - 3, Y(0) + 5, TEAL, 2))
    o.append(pt("+θ", X(-2.5) + 8, Y(1) - 4, TEAL, 12, anchor="start"))
    o.append(pt("−θ", X(-2.5) + 8, Y(-1) + 4, TEAL, 12, anchor="start"))
    o.append(pt("complex pair: +θ and −θ cancel", X(-3), Y(2) - 20, TEAL, 11))
    o.append(vec(X(-5), Y(0) - 10, X(T) - 4, Y(0) - 10, GREEN, 2, head=8))
    o.append(pt("from the left: 0°", X(-3.9), Y(0) - 24, GREEN, 11))
    o.append(vec(X(0), Y(0) + 12, X(T) + 4, Y(0) + 12, ORANGE, 2, head=8))
    o.append(pt("from the right: 180°", X(-1), Y(0) + 28, ORANGE, 11))
    o.append(pt("zero on the left: 0°", X(-6), Y(0) + 28, GREEN, 11))
    o.append(pt("test point σ = −2", X(T) + 10, Y(-0.75), RED, 12, anchor="start"))
    o.append(pt("Total = 0 + 0 + (θ − θ) + 180° = 180°  (one real pole to the right: odd) → on the locus", 20, 330, "currentColor", 12, anchor="start"))
    write("ct4-real-axis", svg(700, 350, "\n".join(o)))


def fig_far_away():
    o = []
    # left: a far point sees the poles almost from one direction
    X = lambda x: 70 + (x + 3) * 24
    Y = lambda y: 270 - y * 24
    o.append(line(X(-3.5), Y(0), X(12), Y(0), 'stroke="currentColor" stroke-width="1.1"'))
    for p in (0, -1, -2):
        cross(o, X(p), Y(0))
    F = (-1 + 9.5 * math.cos(math.radians(60)), 9.5 * math.sin(math.radians(60)))
    for p, col in ((0, PURPLE), (-1, ORANGE), (-2, TEAL)):
        o.append(vec(X(p), Y(0), X(F[0]), Y(F[1]), col, 1.6, head=8))
    arc(o, X(0), Y(0), 34, 0, 63, PURPLE, 1.4)
    o.append(pt("θ", X(0) + 40, Y(0) - 16, PURPLE, 12))
    fdot(o, X(F[0]), Y(F[1]), RED, 5)
    o.append(pt("far-away test point", X(F[0]) + 10, Y(F[1]) - 4, RED, 12, anchor="start"))
    o.append(pt("poles 0, −1, −2", X(-1), Y(0) + 18, "currentColor", 11))
    o.append(pt("seen from far, the arrows are almost parallel:", 20, 304, "currentColor", 11, anchor="start"))
    o.append(pt("every arrow makes about the same angle θ", 20, 320, "currentColor", 11, anchor="start"))
    # right: asymptote stars
    cx0 = 470
    for i, n in enumerate((1, 2, 3, 4)):
        cx = cx0 + (i % 2) * 150
        cy = 85 + (i // 2) * 150
        o.append(line(cx - 55, cy, cx + 55, cy, f'stroke="{GRAY}" stroke-width="1"'))
        for q in range(n):
            a = (2 * q + 1) * 180 / n
            ax, ay = cx + 50 * math.cos(math.radians(a)), cy - 50 * math.sin(math.radians(a))
            o.append(vec(cx, cy, ax, ay, ORANGE, 1.8, head=7))
        fdot(o, cx, cy, ORANGE, 3.5)
        ang = {1: "180°", 2: "±90°", 3: "±60°, 180°", 4: "±45°, ±135°"}[n]
        o.append(pt(f"P − Z = {n}: {ang}", cx, cy + 62, "currentColor", 11))
    o.append(pt("Asymptote directions", cx0 + 75, 18, "currentColor", 12))
    write("ct4-far-away", svg(720, 340, "\n".join(o)))


def fig_k_along():
    o = []
    # panel 1: hill between two poles
    ox, oy, w, h = 50, 40, 260, 190
    X = lambda x: ox + (x + 7) / 8 * w
    Y = lambda y: oy + h - y / 11 * h
    o.append(vec(X(-7), Y(0), X(1) + 12, Y(0), "currentColor", 1.2, head=7))
    o.append(vec(X(0), Y(0), X(0), Y(11) - 8, "currentColor", 1.2, head=7))
    o.append(pt("σ", X(1) + 16, Y(0) + 14, "currentColor", 12))
    o.append(pt("K", X(0) + 8, Y(11) - 6, "currentColor", 12, anchor="start"))
    pts = " ".join(f"{X(s):.1f},{Y(-s * (s + 6)):.1f}" for s in np.linspace(-6, 0, 121))
    o.append(f'<polyline points="{pts}" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    cross(o, X(0), Y(0)); cross(o, X(-6), Y(0))
    for v in (-6, -3):
        o.append(pt(f"{v}".replace("-", "−"), X(v), Y(0) + 16, "currentColor", 11))
    fdot(o, X(-3), Y(9), RED, 5)
    o.append(line(X(-3), Y(9), X(-3), Y(0), f'stroke="{RED}" stroke-width="1" stroke-dasharray="3 3"'))
    o.append(line(X(-4.3), Y(9), X(-1.7), Y(9), f'stroke="{RED}" stroke-width="1.4"'))
    o.append(pt("top of the hill: K = 9, slope 0", X(-3), Y(9) - 16, RED, 11))
    o.append(pt("K/(s(s + 6)): K = −σ(σ + 6)", ox + w / 2, oy + h + 38, "currentColor", 12))
    o.append(pt("between two poles: a hill → breakaway", ox + w / 2, oy + h + 56, RED, 12))
    # panel 2: valley between a zero and minus infinity
    ox2 = 420
    X2 = lambda x: ox2 + (x + 13) / 13.5 * w
    Y2 = lambda y: oy + h - y / 32 * h
    o.append(vec(X2(-13), Y2(0), X2(0.5) + 12, Y2(0), "currentColor", 1.2, head=7))
    o.append(vec(X2(0), Y2(0), X2(0), Y2(32) - 8, "currentColor", 1.2, head=7))
    o.append(pt("σ", X2(0.5) + 16, Y2(0) + 14, "currentColor", 12))
    o.append(pt("K", X2(0) + 8, Y2(32) - 6, "currentColor", 12, anchor="start"))
    f = lambda s: -s * (s + 1) / (s + 3)
    ss = [s for s in np.linspace(-13, -3.25, 200)]
    pts = " ".join(f"{X2(s):.1f},{Y2(f(s)):.1f}" for s in ss)
    o.append(f'<polyline points="{pts}" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    zero_mark(o, X2(-3), Y2(0))
    cross(o, X2(0), Y2(0)); cross(o, X2(-1), Y2(0))
    for v in (-12, -9, -6, -3):
        o.append(pt(f"{v}".replace("-", "−"), X2(v), Y2(0) + 16, "currentColor", 11))
    bi = -3 - math.sqrt(6)
    fdot(o, X2(bi), Y2(f(bi)), GREEN, 5)
    o.append(line(X2(bi), Y2(f(bi)), X2(bi), Y2(0), f'stroke="{GREEN}" stroke-width="1" stroke-dasharray="3 3"'))
    o.append(pt("bottom of the valley:", X2(bi) + 6, Y2(f(bi)) + 22, GREEN, 11))
    o.append(pt("σ = −5.45, K = 9.9", X2(bi) + 6, Y2(f(bi)) + 37, GREEN, 11))
    o.append(pt("K(s + 3)/(s(s + 1)): segment left of −3", ox2 + w / 2, oy + h + 38, "currentColor", 12))
    o.append(pt("between a zero and −∞: a valley → break-in", ox2 + w / 2, oy + h + 56, GREEN, 12))
    write("ct4-k-along", svg(760, 310, "\n".join(o)))


def fig_departure():
    o = []
    X = lambda x: 470 + x * 150
    Y = lambda y: 205 - y * 150
    axes(o, X, Y, -2.6, 0.6, -1.25, 1.35, [-2])
    o.append(pt("−1", X(-1) - 12, Y(0) + 14, "currentColor", 11))
    p = (-1, 1)
    cross(o, X(0), Y(0)); cross(o, X(-1), Y(1)); cross(o, X(-1), Y(-1))
    o.append(circle(X(-1), Y(1), 22, f'stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3" fill="none"'))
    o.append(vec(X(0), Y(0), X(-1) + 6, Y(1) + 6, PURPLE, 1.6, dash=True))
    o.append(vec(X(-1), Y(-1), X(-1), Y(1) + 9, TEAL, 2))
    for xx in (0, -1):
        yy = 0 if xx == 0 else -1
        o.append(line(X(xx), Y(yy), X(xx) + 60, Y(yy), f'stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3"'))
    arc(o, X(0), Y(0), 30, 0, 135, PURPLE, 1.6)
    o.append(pt("135°", X(0) + 14, Y(0) - 40, PURPLE, 12, anchor="start"))
    arc(o, X(-1), Y(-1), 26, 0, 90, TEAL, 1.6)
    o.append(pt("90°", X(-1) + 32, Y(-1) - 24, TEAL, 12, anchor="start"))
    a = math.radians(-45)
    o.append(vec(X(-1), Y(1), X(-1) + 95 * math.cos(a), Y(1) - 95 * math.sin(a), RED, 2.6))
    o.append(line(X(-1), Y(1), X(-1) + 70, Y(1), f'stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 3"'))
    arc(o, X(-1), Y(1), 40, -45, 0, RED, 1.6)
    o.append(pt("θd = −45°", X(-1) + 76, Y(1) + 6, RED, 12, anchor="start"))
    o.append(pt("tiny circle: test point very close to the pole", X(-1) - 20, Y(1) - 34, GRAY, 11, anchor="middle"))
    o.append(pt("pole −1 + j1", X(-1) - 28, Y(1) + 4, "currentColor", 11, anchor="end"))
    o.append(pt("pole −1 − j1", X(-1) - 14, Y(-1), "currentColor", 11, anchor="end"))
    o.append(pt("G0 = 1 / (s(s² + 2s + 2))", 20, 300, "currentColor", 13, anchor="start"))
    o.append(pt("θd = 180° − 135° − 90° = −45°", 20, 322, RED, 12, anchor="start"))
    o.append(pt("(here the branch happens to leave", 20, 344, RED, 11, anchor="start"))
    o.append(pt("pointing at the origin)", 20, 359, RED, 11, anchor="start"))
    write("ct4-departure", svg(640, 420, "\n".join(o)))


def _panel_axes(o, X, Y, xmin, xmax, ymin, ymax, ticks):
    o.append(vec(X(xmin), Y(0), X(xmax), Y(0), "currentColor", 1.1, head=6))
    o.append(vec(X(0), Y(ymin), X(0), Y(ymax), "currentColor", 1.1, head=6))
    for v in ticks:
        o.append(line(X(v), Y(0) - 3, X(v), Y(0) + 3, 'stroke="currentColor" stroke-width="1"'))
        o.append(pt(f"{v:g}".replace("-", "−"), X(v), Y(0) + 13, "currentColor", 10))


def fig_third_steps():
    o = []
    titles = ["Step 1: poles and real-axis parts", "Step 2: asymptotes and centroid", "Step 3: breakaway and jω crossing"]
    for i in range(3):
        cx = 170 + i * 255
        X = (lambda c: (lambda x: c + x * 52))(cx)
        Y = lambda y: 175 - y * 52
        _panel_axes(o, X, Y, -3.4, 1.3, -2.4, 2.4, [-3, -2, -1, 1])
        o.append(pt(titles[i], X(-1), 22, "currentColor", 12))
        if i >= 0:
            seg_axis(o, X, Y, -1, 0); seg_axis(o, X, Y, -3.35, -2)
        for p in (0, -1, -2):
            cross(o, X(p), Y(0))
        if i == 0:
            o.append(pt("odd count to the right:", X(-1), 320, BLUE, 11))
            o.append(pt("(−1, 0) and left of −2", X(-1), 336, BLUE, 11))
        if i >= 1:
            for ang in (60, -60):
                ray(o, X, Y, -1, ang, 2.6)
            fdot(o, X(-1), Y(0), ORANGE)
            if i == 1:
                o.append(pt("centroid (0 − 1 − 2)/3 = −1", X(-1), 320, ORANGE, 11))
                o.append(pt("angles 60°, 180°, 300°", X(-1), 336, ORANGE, 11))
        if i == 2:
            bx = -1 + 1 / math.sqrt(3)
            fdot(o, X(bx), Y(0), RED)
            o.append(pt("−0.42", X(bx) + 2, Y(0) - 14, RED, 10))
            for sg in (1, -1):
                fdot(o, X(0), Y(sg * math.sqrt(2)), GREEN)
            o.append(pt("±j1.41", X(0) + 8, Y(math.sqrt(2)), GREEN, 10, anchor="start"))
            o.append(pt("breakaway −0.42 (K = 0.38)", X(-1), 320, RED, 11))
            o.append(pt("crossing ±j1.41 at K = 6", X(-1), 336, GREEN, 11))
    write("ct4-third-steps", svg(790, 350, "\n".join(o)))


def fig_zero_circle():
    o = []
    X = lambda x: 500 + x * 62
    Y = lambda y: 200 - y * 62
    box = (-7.3, 0.8, -2.9, 2.9)
    axes(o, X, Y, -7.3, 1.0, -3.0, 3.0, [-7, -6, -5, -4, -3, -2, -1])
    o.append(circle(X(-3), Y(0), math.sqrt(6) * 62, f'stroke="{GRAY}" stroke-width="1" stroke-dasharray="3 4" fill="none"'))
    draw_clip(o, X, Y, locus([1, 3], [1, 1, 0], 300, crit=(0.101, 9.899)), box)
    cross(o, X(0), Y(0)); cross(o, X(-1), Y(0)); zero_mark(o, X(-3), Y(0))
    ba, bi = -3 + math.sqrt(6), -3 - math.sqrt(6)
    fdot(o, X(ba), Y(0), RED); fdot(o, X(bi), Y(0), GREEN)
    o.append(pt("breakaway −0.55", X(0) + 10, Y(0) + 26, RED, 11, anchor="start"))
    o.append(pt("(K = 0.10)", X(0) + 10, Y(0) + 41, RED, 11, anchor="start"))
    o.append(pt("break-in −5.45 (K = 9.9)", X(bi), Y(0) + 34, GREEN, 11))
    w = math.sqrt(6 - 2.25)
    fdot(o, X(-1.5), Y(w), PURPLE)
    o.append(pt("K = 2: −1.5 + j1.94", X(-1.5) + 8, Y(w) - 12, PURPLE, 11, anchor="start"))
    o.append(line(X(-3), Y(0), X(-1.5), Y(w), f'stroke="{PURPLE}" stroke-width="1" stroke-dasharray="3 3"'))
    o.append(pt("radius √6 = 2.45", X(-2.6), Y(0.75), PURPLE, 11, anchor="end"))
    o.append(pt("zero −3", X(-3), Y(0) - 16, "currentColor", 11))
    o.append(pt("G(s)H(s) = K(s + 3) / (s(s + 1))", 20, 22, "currentColor", 13, anchor="start"))
    o.append(pt("circle centred at the zero; stable for every K", 20, 42, "currentColor", 11, anchor="start"))
    write("ct4-zero-circle", svg(660, 400, "\n".join(o)))


def fig_complex():
    o = []
    X = lambda x: 400 + x * 72
    Y = lambda y: 240 - y * 72
    box = (-3.4, 1.6, -3.2, 3.2)
    axes(o, X, Y, -3.4, 1.7, -3.3, 3.3, [-3, -2, -1, 1])
    for ang in (60, -60):
        ray(o, X, Y, -2 / 3, ang, 3.9)
    draw_clip(o, X, Y, locus([1], [1, 2, 2, 0], 60), box)
    cross(o, X(0), Y(0)); cross(o, X(-1), Y(1)); cross(o, X(-1), Y(-1))
    fdot(o, X(-2 / 3), Y(0), ORANGE)
    o.append(pt("centroid −0.67", X(-2 / 3) - 6, Y(0) + 26, ORANGE, 11, anchor="end"))
    a = math.radians(-45)
    o.append(vec(X(-1), Y(1), X(-1) + 45 * math.cos(a), Y(1) - 45 * math.sin(a), RED, 2.2, head=8))
    o.append(pt("leaves at −45°", X(-1) - 12, Y(1) - 14, RED, 11, anchor="end"))
    w = math.sqrt(2)
    for sg in (1, -1):
        fdot(o, X(0), Y(sg * w), GREEN)
    o.append(pt("crosses at ±j1.41", X(0) + 12, Y(w) + 8, GREEN, 11, anchor="start"))
    o.append(pt("when K = 4", X(0) + 12, Y(w) + 23, GREEN, 11, anchor="start"))
    o.append(pt("G(s)H(s) = K / (s(s² + 2s + 2))", 20, 22, "currentColor", 13, anchor="start"))
    o.append(pt("no breakaway point; stable for 0 < K < 4", 20, 42, "currentColor", 11, anchor="start"))
    write("ct4-complex", svg(560, 490, "\n".join(o)))


def fig_add_pole_zero():
    o = []
    cases = [
        ("K / (s(s + 2))", [1], [1, 2, 0], 12, "before: straight up at σ = −1", BLUE, (1,)),
        ("add a pole at −4", [1], [1, 6, 8, 0], 120, "bends RIGHT, unstable for K > 48", RED, (3.08,)),
        ("add a zero at −3 instead", [1, 3], [1, 2, 0], 200, "bends LEFT, stable for all K", GREEN, (0.536, 7.464)),
    ]
    for i, (title, num, den, km, msg, col, crit) in enumerate(cases):
        cx = 195 + i * 250
        X = (lambda c: (lambda x: c + x * 32))(cx)
        Y = lambda y: 175 - y * 32
        box = (-5.4, 1.2, -4.2, 4.2)
        _panel_axes(o, X, Y, -5.5, 1.5, -4.4, 4.4, [-4, -2])
        draw_clip(o, X, Y, locus(num, den, km, crit=crit), box, col, 2.2)
        for p in np.roots(den):
            cross(o, X(p.real), Y(p.imag))
        if len(num) > 1:
            zero_mark(o, X(-3), Y(0))
        o.append(pt(title, X(-2), 22, "currentColor", 12))
        o.append(pt(msg, X(-2), 330, col, 11))
        if i == 1:
            for sg in (1, -1):
                fdot(o, X(0), Y(sg * math.sqrt(8)), RED, 3.5)
            o.append(pt("±j2.83", X(0) + 8, Y(math.sqrt(8)) + 14, RED, 10, anchor="start"))
    write("ct4-add-pole-zero", svg(760, 350, "\n".join(o)))


def fig_zeta_line():
    o = []
    # left: K/(s(s+2))
    X = lambda x: 230 + x * 60
    Y = lambda y: 210 - y * 60
    axes(o, X, Y, -2.8, 0.7, -0.6, 3.0, [-2])
    o.append(pt("−1", X(-1) - 10, Y(0) + 14, "currentColor", 11))
    draw_clip(o, X, Y, locus([1], [1, 2, 0], 9, crit=(1,)), (-2.8, 0.7, -0.5, 2.8))
    cross(o, X(0), Y(0)); cross(o, X(-2), Y(0))
    o.append(line(X(0), Y(0), X(-1.5), Y(1.5 * math.sqrt(3)), f'stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="6 4"'))
    arc(o, X(0), Y(0), 30, 120, 180, ORANGE, 1.6)
    o.append(pt("60°", X(0) - 40, Y(0) - 14, ORANGE, 11))
    fdot(o, X(-1), Y(math.sqrt(3)), RED, 5)
    o.append(pt("−1 + j1.73, K = 4", X(-1) + 10, Y(math.sqrt(3)) - 4, RED, 11, anchor="start"))
    o.append(pt("K / (s(s + 2)), ζ = 0.5", X(-1), 22, "currentColor", 12))
    # right: K/(s(s+1)(s+2))
    X2 = lambda x: 610 + x * 85
    Y2 = lambda y: 210 - y * 85
    axes(o, X2, Y2, -2.6, 1.0, -0.6, 2.0, [-2, -1])
    draw_clip(o, X2, Y2, locus([1], [1, 3, 2, 0], 30, crit=(0.385,)), (-2.6, 0.9, -0.5, 1.95))
    for p in (0, -1, -2):
        cross(o, X2(p), Y2(0))
    o.append(line(X2(0), Y2(0), X2(-1.1), Y2(1.1 * math.sqrt(3)), f'stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="6 4"'))
    arc(o, X2(0), Y2(0), 18, 120, 180, ORANGE, 1.6)
    o.append(pt("60°", X2(0) - 62, Y2(0) - 14, ORANGE, 11))
    fdot(o, X2(-0.334), Y2(0.578), RED, 5)
    o.append(pt("−0.33 + j0.58, K = 1.04", X2(-0.334) - 12, Y2(0.578) + 2, RED, 11, anchor="end"))
    o.append(pt("K / (s(s + 1)(s + 2)), ζ = 0.5", X2(-0.8), 22, "currentColor", 12))
    o.append(pt("ζ line: a ray from the origin at angle θ from the negative real axis, cos θ = ζ (ζ = 0.5 → θ = 60°)",
                20, 272, "currentColor", 12, anchor="start"))
    write("ct4-zeta-line", svg(840, 290, "\n".join(o)))


FIGS_NEW = {
    "ct4-loop": fig_loop, "ct4-moving": fig_moving, "ct4-steps": fig_steps, "ct4-vectors": fig_vectors,
    "ct4-start-end": fig_start_end, "ct4-real-axis": fig_real_axis, "ct4-far-away": fig_far_away,
    "ct4-k-along": fig_k_along, "ct4-departure": fig_departure, "ct4-third-steps": fig_third_steps,
    "ct4-zero-circle": fig_zero_circle, "ct4-complex": fig_complex, "ct4-add-pole-zero": fig_add_pole_zero,
    "ct4-zeta-line": fig_zeta_line,
}


FIGS = {"ct4-simple": fig_simple, "ct4-third": fig_third}
FIGS.update(FIGS_NEW)


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
