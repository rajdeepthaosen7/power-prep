"""Concept figures for Fourier series.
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


def cplot(cser, **kw):
    """plot() axes plus coloured series. cser: [(points, colour, dashed?)]"""
    g = plot([], **kw)
    xmin = kw.get("xmin", 0.0); xmax = kw["xmax"]; ymin = kw["ymin"]; ymax = kw["ymax"]
    w = kw.get("w", 240); h = kw.get("h", 130); ox = kw.get("ox", 0); oy = kw.get("oy", 0)
    Lm = kw.get("left", 40); Rm = 26 + 7.5 * len(kw.get("xlabel", "t") or ""); T, B = 18, 26
    pw, ph = w - Lm - Rm, h - T - B
    X = lambda x: ox + Lm + (x - xmin) / (xmax - xmin) * pw
    Y = lambda y: oy + T + (ymax - y) / (ymax - ymin) * ph
    out = [g]
    for pts, col, d in cser:
        p = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
        extra = ' stroke-dasharray="5 4" opacity="0.8"' if d else ""
        out.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{1.3 if d else 2.2}" stroke-linejoin="round"{extra}/>')
    return "\n".join(out), X, Y


def rng(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


PI = math.pi
def ss3():
    xs = rng(0, 2, 600)
    sq = [(0, 0), (0, 1), (0.5, 1), (0.5, -1), (1, -1), (1, 1), (1.5, 1), (1.5, -1), (2, -1), (2, 0)]
    def part(n):
        return [(x, sum(4 / (PI * k) * math.sin(2 * PI * k * x) for k in range(1, n + 1, 2))) for x in xs]
    g, X, Y = cplot([(sq, "currentColor", True), (part(1), BLUE, False), (part(3), GREEN, False), (part(15), RED, False)],
                    xmax=2, ymin=-1.5, ymax=1.5, w=540, h=230, ox=10, oy=10, xlabel="t / T", label_origin=False,
                    xticks=[(1, "T"), (2, "2T")], yticks=[(1, "A")], xtick_y=-1.45)
    o = [g]
    o.append(ctext(570, 50, "fundamental only", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(570, 70, "+ 3rd harmonic", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(570, 90, "up to the 15th", RED, 12, anchor="start", italic=False))
    o.append(ctext(330, 262, "square wave = (4A / π)[sin ωt + (1/3) sin 3ωt + (1/5) sin 5ωt + …]: odd harmonics only, falling as 1/n", "currentColor", 12, italic=False))
    o.append(ctext(330, 280, "the overshoot near each jump stays about 9% however many terms you add (Gibbs effect)", "currentColor", 12, italic=False))
    write("ss3-square", svg(700, 292, "\n".join(o)))


# ---------------------------------------------------------------------------
# Concept figures added in the Dec 2026 rewrite (figkit helpers).
import figkit as fk  # noqa: E402

GRAY = fk.GRAY
TEAL = fk.TEAL


def panel(ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel="", ylabel=""):
    X, Y, parts = fk.axes(ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel, ylabel)
    if xmin < 0 < xmax and ymin <= 0 <= ymax:
        parts.append(fk.cline(X(xmin), Y(0), X(0), Y(0), "currentColor", 1.2))
    return X, Y, parts


def fc(f, a, b, X, Y, color="currentColor", width=2.2, n=300, dash=None):
    return fk.poly(fk.curve(f, a, b, X, Y, n), color, width, dash)


def pl(pts, X, Y, color="currentColor", width=2.2, dash=None):
    return fk.poly([(X(a), Y(b)) for a, b in pts], color, width, dash)


def xt(X, Y, v, lab, y0=0.0, dy=14, size=12, color="currentColor"):
    return (fk.cline(X(v), Y(y0) - 3, X(v), Y(y0) + 3, "currentColor", 1.2) +
            fk.note(X(v), Y(y0) + dy, lab, size, color=color))


def yt(X, Y, v, lab, x0=0.0, size=12):
    return (fk.cline(X(x0) - 3, Y(v), X(x0) + 3, Y(v), "currentColor", 1.2) +
            fk.note(X(x0) - 6, Y(v), lab, size, anchor="end"))


def stem(X, Y, x, v, color="currentColor", width=2.2, r=3.2):
    return fk.cline(X(x), Y(0), X(x), Y(v), color, width) + fk.dot(X(x), Y(v), r, color)


def vguide(X, Y, x, y1, y2, color="currentColor"):
    return fk.cline(X(x), Y(y1), X(x), Y(y2), color, 1, "4 3")


def fill_between(f, a, b, X, Y, color, positive=True, n=200, op=0.28):
    pts = [(X(a), Y(0))]
    for k in range(n + 1):
        t = a + (b - a) * k / n
        v = f(t)
        v = max(v, 0) if positive else min(v, 0)
        pts.append((X(t), Y(v)))
    pts.append((X(b), Y(0)))
    return fk.polygon(pts, "none", fill=color, op=op, width=0)


def sqw(t, d=0.5, lo=-1.0, hi=1.0):
    return hi if (t % 1.0) < d else lo


def square_pts(a, b, edges_hi, lo, hi):
    """Point list for a square wave between a and b; edges_hi: list of (start, end) of high parts."""
    pts = []
    t = a
    events = []
    for s0, e0 in edges_hi:
        events.append((s0, "up"))
        events.append((e0, "down"))
    events = sorted(e for e in events if a < e[0] < b)
    level = hi if any(s0 <= a < e0 for s0, e0 in edges_hi) else lo
    pts.append((a, level))
    for tt, kind in events:
        pts.append((tt, level))
        level = hi if kind == "up" else lo
        pts.append((tt, level))
    pts.append((b, level))
    return pts


def eq_sign(x, y, s):
    return fk.note(x, y, s, 22)


# ---- lesson 1 ----
def f_periodic_def():
    f = lambda t: 0.55 * math.sin(2 * PI * t) + 0.35 * math.sin(4 * PI * t + 1.0) + 0.1
    X, Y, parts = panel(40, 40, 600, 130, -0.35, 3.35, -1.1, 1.1, "t")
    o = parts
    o.append(fc(f, -0.35, 0, X, Y, "currentColor", 1.8))
    o.append(fc(f, 0, 1, X, Y, BLUE, 2.6))
    o.append(fc(f, 1, 3.35, X, Y, "currentColor", 1.8))
    for k in range(0, 4):
        o.append(vguide(X, Y, k, -1.1, 1.0))
    for k, lab in [(1, "T0"), (2, "2T0"), (3, "3T0")]:
        o.append(fk.note(X(k) + 4, Y(-1.05), lab, 12, anchor="start"))
    o.append(fk.note(X(0) + 4, Y(-1.05), "0", 12, anchor="start"))
    # brackets
    yb = 22
    o.append(fk.vec(X(0.5), yb, X(0), yb, BLUE, 1.6, head=7) + fk.vec(X(0.5), yb, X(1), yb, BLUE, 1.6, head=7))
    o.append(fk.note(X(0.5), yb - 11, "one period T0 (the smallest)", 12, color=BLUE))
    yb2 = 205
    o.append(fk.vec(X(1), yb2, X(0), yb2, GRAY, 1.4, head=7) + fk.vec(X(1), yb2, X(2), yb2, GRAY, 1.4, head=7))
    o.append(fk.note(X(1), yb2 + 13, "2T0 is also a period (the shape repeats twice)", 12))
    o.append(fk.note(X(2.6), 22, "same shape again and again", 12))
    write("ss3-periodic-def", svg(700, 230, "\n".join(o)))


def f_lcm_sum():
    o = []
    rows = [(lambda t: math.sin(2 * PI * t / 2), BLUE, "x1: period 2 s", 30),
            (lambda t: math.sin(2 * PI * t / 3), GREEN, "x2: period 3 s", 125),
            (lambda t: math.sin(2 * PI * t / 2) + math.sin(2 * PI * t / 3), RED, "x1 + x2: period 6 s = LCM(2, 3)", 220)]
    for f, col, lab, oy in rows:
        rng_y = 2.1 if col == RED else 1.15
        X, Y, parts = panel(50, oy, 560, 70, 0, 12.4, -rng_y, rng_y, "t (s)" if col == RED else "")
        o += parts
        o.append(fc(f, 0, 12.4, X, Y, col, 2.2, 500))
        o.append(fk.note(X(12.4) + 20, oy + 35, lab, 12, anchor="start", color=col))
        for k in (6, 12):
            o.append(vguide(X, Y, k, -rng_y, rng_y, RED))
        if col == BLUE:
            for k in (2, 4, 8, 10):
                o.append(fk.dot(X(k), Y(0), 3, BLUE))
        if col == GREEN:
            for k in (3, 9):
                o.append(fk.dot(X(k), Y(0), 3, GREEN))
        for k in (6, 12):
            o.append(fk.dot(X(k), Y(0), 4, RED))
        if col == RED:
            for k in (2, 3, 4, 6, 8, 9, 10, 12):
                o.append(xt(X, Y, k, str(k), y0=-rng_y, dy=12))
    o.append(fk.note(355, 18, "both are back at their start together only at t = 6 s, 12 s, ...", 12, color=RED))
    write("ss3-lcm-sum", svg(860, 315, "\n".join(o)))


def f_not_periodic():
    f = lambda t: math.sin(t) + math.sin(math.sqrt(2) * t)
    X, Y, parts = panel(40, 40, 620, 120, 0, 60, -2.2, 2.2, "t (s)")
    o = parts
    o.append(fc(f, 0, 60, X, Y, PURPLE, 2.0, 1200))
    for k in (10, 20, 30, 40, 50, 60):
        o.append(xt(X, Y, k, str(k), y0=-2.2, dy=12))
    o.append(fk.note(350, 20, "sin t + sin(√2 t): frequency ratio √2 is irrational", 13, color=PURPLE))
    o.append(fk.note(350, 200, "parts look alike, but no stretch ever repeats exactly: not periodic", 12))
    write("ss3-not-periodic", svg(720, 215, "\n".join(o)))


def f_harmonics():
    o = []
    specs = [(1, BLUE, "fundamental: 1 cycle in T0", 20, 30, False),
             (2, GREEN, "2nd harmonic: 2 cycles in T0", 380, 30, False),
             (3, ORANGE, "3rd harmonic: 3 cycles in T0", 20, 170, False),
             (1.5, RED, "1.5 cycles: does not fit", 380, 170, True)]
    for n, col, lab, ox, oy, bad in specs:
        X, Y, parts = panel(ox + 20, oy + 20, 260, 80, 0, 1.0, -1.2, 1.2, "t")
        o += parts
        o.append(fc(lambda t, n=n: math.sin(2 * PI * n * t + 0.0001) if not bad else math.cos(2 * PI * n * t),
                    0, 1, X, Y, col, 2.2, 300, "6 4" if bad else None))
        o.append(vguide(X, Y, 1, -1.2, 1.2))
        o.append(fk.note(X(1) + 2, Y(-1.2) + 10, "T0", 12, anchor="start"))
        o.append(fk.note(ox + 150, oy + 6, lab, 12, color=col))
        if bad:
            o.append(fk.dot(X(0), Y(1), 4, col) + fk.dot(X(1), Y(-1), 4, col))
            o.append(fk.note(X(1) - 12, Y(-1) - 12, "ends at −1, started at +1", 11, anchor="end", color=col))
        else:
            o.append(fk.dot(X(0), Y(0), 4, col) + fk.dot(X(1), Y(0), 4, col))
    write("ss3-harmonics", svg(720, 300, "\n".join(o)))


def f_timbre():
    o = []
    mixes = [("soft tone (flute-like)", BLUE, [1, 0.12, 0.05, 0, 0, 0], 20),
             ("bright tone (violin-like)", RED, [1, 0.55, 0.45, 0.33, 0.25, 0.18], 165)]
    for lab, col, amps, oy in mixes:
        f = lambda t, a=amps: sum(a[k] * math.sin(2 * PI * (k + 1) * t) for k in range(len(a)))
        X, Y, parts = panel(50, oy + 25, 330, 90, 0, 2, -1.9, 1.9, "t")
        o += parts
        o.append(fc(f, 0, 2, X, Y, col, 2.0, 500))
        o.append(fk.note(215, oy + 10, lab, 13, color=col))
        X2, Y2, parts2 = panel(470, oy + 25, 200, 90, 0, 6.6, 0, 1.15, "n")
        o += parts2
        for k, a in enumerate(amps):
            if a > 0:
                o.append(stem(X2, Y2, k + 1, a, col, 6, 0.1))
            o.append(fk.note(X2(k + 1), Y2(0) + 12, str(k + 1), 11))
        o.append(fk.note(570, oy + 10, "size of each harmonic", 12))
    o.append(fk.note(360, 330, "same fundamental (same note), different mix of harmonics: different shape and sound", 12))
    write("ss3-timbre", svg(720, 342, "\n".join(o)))


def f_prism():
    o = []
    # prism
    A, B, C = (150, 40), (90, 190), (210, 190)
    o.append(fk.polygon([A, B, C], "currentColor", fill=TEAL, op=0.12, width=1.6))
    o.append(fk.vec(10, 140, 118, 120, "currentColor", 3, head=10))
    o.append(fk.note(40, 160, "white light", 12))
    cols = [RED, ORANGE, "#e0b000", GREEN, BLUE, PURPLE]
    for k, c in enumerate(cols):
        ang = -10 + k * 7
        x2, y2 = 300, 115 + ang * 2.2
        o.append(fk.cline(182, 118, x2, y2, c, 2.4))
    o.append(fk.note(150, 215, "a prism separates the colours", 12))
    # Fourier box
    X, Y, parts = panel(345, 90, 90, 60, 0, 2, -1.3, 1.3, "")
    o.append(pl(square_pts(0, 2, [(0, 0.5), (1, 1.5)], -1, 1), X, Y, "currentColor", 2))
    o.append(fk.note(390, 175, "periodic wave", 12))
    o.append(fk.vec(450, 120, 480, 120, "currentColor", 2))
    o.append(fk.tbox(485, 95, 575, 145, ["Fourier", "series"], PURPLE, fill=PURPLE, size=12, weight="bold"))
    o.append(fk.vec(580, 120, 605, 120, "currentColor", 2))
    X2, Y2, parts2 = panel(612, 60, 95, 100, 0, 6, 0, 1.4, "")
    o += parts2
    for n in (1, 3, 5):
        o.append(stem(X2, Y2, n, 1.27 / n, PURPLE, 5, 0.1))
    for n in range(1, 6):
        o.append(fk.note(X2(n), Y2(0) + 11, str(n), 10))
    o.append(fk.note(655, 195, "one bar per harmonic", 12))
    o.append(fk.note(530, 215, "the Fourier series separates the harmonics", 12))
    write("ss3-prism", svg(740, 230, "\n".join(o)))


# ---- lesson 2 ----
def f_orthogonality():
    o = []
    f1 = lambda t: math.cos(2 * PI * t) * math.cos(4 * PI * t)
    X, Y, parts = panel(40, 40, 280, 130, 0, 1, -1.15, 1.15, "t")
    o += parts
    o.append(fill_between(f1, 0, 1, X, Y, GREEN, True))
    o.append(fill_between(f1, 0, 1, X, Y, RED, False))
    o.append(fc(f1, 0, 1, X, Y, "currentColor", 2))
    o.append(xt(X, Y, 1, "T0", y0=-1.15, dy=12))
    o.append(fk.note(180, 22, "cos(ω0t) · cos(2ω0t)", 13))
    o.append(fk.note(180, 205, "green area = red area: integral = 0", 12))
    f2 = lambda t: math.cos(2 * PI * t) ** 2
    X2, Y2, parts2 = panel(410, 40, 280, 130, 0, 1, -1.15, 1.15, "t")
    o += parts2
    o.append(fill_between(f2, 0, 1, X2, Y2, GREEN, True))
    o.append(fc(f2, 0, 1, X2, Y2, "currentColor", 2))
    o.append(fk.cline(X2(0), Y2(0.5), X2(1), Y2(0.5), BLUE, 1.6, "6 4"))
    o.append(fk.note(X2(1) + 4, Y2(0.5) - 10, "average ½", 12, anchor="end", color=BLUE))
    o.append(xt(X2, Y2, 1, "T0", y0=-1.15, dy=12))
    o.append(fk.note(550, 22, "cos²(ω0t)  (same harmonic)", 13))
    o.append(fk.note(550, 205, "never negative: integral = T0/2", 12))
    write("ss3-orthogonality", svg(720, 220, "\n".join(o)))


def f_phasors():
    o = []
    cx, cy, r = 170, 130, 90
    o.append(fk.cline(cx - 120, cy, cx + 215, cy, "currentColor", 1.2))
    o.append(fk.cline(cx, cy - 115, cx, cy + 115, "currentColor", 1.2))
    o.append(fk.note(cx + 222, cy, "Re", 12, anchor="start"))
    o.append(fk.note(cx + 8, cy - 112, "Im (j)", 12, anchor="start"))
    o.append(fk.circle(cx, cy, r, GRAY, width=1, dash="4 3"))
    th = math.radians(40)
    x1, y1 = cx + r * math.cos(th), cy - r * math.sin(th)
    x2, y2 = cx + r * math.cos(th), cy + r * math.sin(th)
    o.append(fk.vec(cx, cy, x1, y1, BLUE, 2.4))
    o.append(fk.vec(cx, cy, x2, y2, GREEN, 2.4))
    # parallelogram completion
    o.append(fk.cline(x1, y1, cx + 2 * r * math.cos(th), cy, BLUE, 1, "4 3"))
    o.append(fk.cline(x2, y2, cx + 2 * r * math.cos(th), cy, GREEN, 1, "4 3"))
    o.append(fk.vec(cx, cy + 2, cx + 2 * r * math.cos(th), cy + 2, RED, 3))
    o.append(fk.note(x1 + 6, y1 - 10, "e^(jθ): turns anticlockwise", 12, anchor="start", color=BLUE))
    o.append(fk.note(x2 + 6, y2 + 12, "e^(−jθ): turns clockwise", 12, anchor="start", color=GREEN))
    o.append(fk.note(cx + 2 * r * math.cos(th) + 8, cy + 16, "sum = 2 cos θ", 12, anchor="start", color=RED))
    o.append(fk.path(f"M {cx + 30:.1f} {cy:.1f} A 30 30 0 0 0 {cx + 30 * math.cos(th):.1f} {cy - 30 * math.sin(th):.1f}", BLUE, 1.2))
    o.append(fk.note(cx + 40, cy - 12, "θ", 12, color=BLUE))
    o.append(fk.note(cx + 40, cy + 14, "−θ", 12, color=GREEN))
    o.append(fk.lines(530, 70, ["the up-down (j) parts cancel,", "the left-right parts add:",
                                "cos θ = (e^(jθ) + e^(−jθ)) / 2", "",
                                "the clockwise arrow is the", "'negative frequency' half"], 12))
    write("ss3-phasors", svg(680, 260, "\n".join(o)))


def f_pulse_spectrum():
    o = []
    d = 0.25
    X, Y, parts = panel(50, 30, 600, 70, -1.6, 1.6, -0.2, 1.2, "t")
    o += parts
    hi = [(k - d / 2, k + d / 2) for k in (-2, -1, 0, 1, 2)]
    o.append(pl(square_pts(-1.6, 1.6, hi, 0, 1), X, Y, BLUE, 2.2))
    o.append(xt(X, Y, 1, "T0", dy=13) + xt(X, Y, -1, "−T0", dy=13))
    o.append(fk.vec(X(0), Y(0.5), X(-d / 2), Y(0.5), "currentColor", 1.2, head=6) +
             fk.vec(X(0), Y(0.5), X(d / 2), Y(0.5), "currentColor", 1.2, head=6))
    o.append(fk.note(X(-d / 2) - 6, Y(0.5), "τ = T0/4", 12, anchor="end"))
    o.append(fk.note(X(0.6), Y(1) - 6, "height A = 1", 12, anchor="start"))
    X2, Y2, parts2 = panel(50, 150, 600, 130, -12.8, 12.8, -0.08, 0.3, "n")
    o += parts2
    env = lambda n: d * (math.sin(PI * n * d) / (PI * n * d) if abs(n) > 1e-9 else 1.0)
    o.append(fc(env, -12.8, 12.8, X2, Y2, GRAY, 1.3, 400, "5 4"))
    for n in range(-12, 13):
        v = env(n)
        if abs(v) < 1e-9:
            o.append(fk.circle(X2(n), Y2(0), 3.5, RED))
        else:
            o.append(stem(X2, Y2, n, v, PURPLE, 2.2, 3.2))
        if n % 4 == 0:
            o.append(fk.note(X2(n), Y2(0) + 14 if n != 0 else Y2(0) + 14, str(n), 11))
    o.append(fk.note(X2(0) + 8, Y2(0.25) - 4, "C0 = A d = 0.25", 12, anchor="start"))
    o.append(fk.note(X2(8), Y2(0.2), "dashed: envelope A d · sin(nπd)/(nπd)", 12, color=GRAY))
    o.append(fk.note(X2(-7), Y2(0.2), "zeros at n = ±4, ±8, ±12 (red rings)", 12, color=RED))
    write("ss3-pulse-spectrum", svg(720, 300, "\n".join(o)))


def f_dirichlet():
    o = []
    # (a) 1/t repeating
    X, Y, parts = panel(30, 40, 190, 110, 0, 2, -0.2, 6, "t")
    o += parts
    for k in (0, 1):
        o.append(fc(lambda t, k=k: 1 / (t - k), k + 1 / 6, k + 1, X, Y, RED, 2, 200))
        o.append(fk.cline(X(k + 1 / 6), Y(6), X(k + 1 / 6), Y(6) - 8, RED, 2, "2 3"))
    o.append(fk.note(125, 22, "1/t: area under it is infinite", 12, color=RED))
    o.append(fk.note(125, 180, "fails condition 1", 12))
    # (b) sin(2π/t)
    X, Y, parts = panel(270, 40, 190, 110, 0, 2, -1.3, 1.3, "t")
    o += parts
    for k in (0, 1):
        o.append(fc(lambda t, k=k: math.sin(2 * PI / max(t - k, 1e-4)), k + 0.004, k + 1, X, Y, ORANGE, 1.3, 1500))
    o.append(fk.note(365, 22, "sin(2π/t): endless wiggles near 0", 12, color=ORANGE))
    o.append(fk.note(365, 180, "fails condition 2", 12))
    # (c) infinitely many jumps
    X, Y, parts = panel(510, 40, 190, 110, 0, 2, -0.3, 1.3, "t")
    o += parts
    for k in (0, 1):
        pts = []
        for m in range(8, -1, -1):
            a, b = 1 / 2 ** (m + 1), 1 / 2 ** m
            v = 1.0 if m % 2 == 0 else 0.0
            pts += [(k + a, v), (k + b, v)]
        o.append(pl(pts, X, Y, PURPLE, 1.8))
    o.append(fk.note(605, 22, "jumps at 1/2, 1/4, 1/8, ...", 12, color=PURPLE))
    o.append(fk.note(605, 180, "fails condition 3", 12))
    write("ss3-dirichlet", svg(720, 195, "\n".join(o)))


def f_gibbs():
    o = []
    def ps(N):
        return lambda t: sum(4 / (PI * k) * math.sin(2 * PI * k * t) for k in range(1, N + 1, 2))
    X, Y, parts = panel(60, 30, 560, 200, -0.12, 0.36, -1.35, 1.35, "t / T0")
    o += parts
    o.append(pl([(-0.12, -1), (0, -1), (0, 1), (0.36, 1)], X, Y, "currentColor", 1.3, "5 4"))
    for N, col in ((5, BLUE), (21, GREEN), (81, RED)):
        o.append(fc(ps(N), -0.12, 0.36, X, Y, col, 1.8, 900))
    peak = 1.179
    o.append(fk.cline(X(-0.12), Y(peak), X(0.36), Y(peak), "currentColor", 1, "3 3"))
    o.append(fk.note(X(0.36) + 6, Y(peak), "about 1.18 A", 12, anchor="start"))
    o.append(fk.note(X(0.36) + 6, Y(peak) + 15, "(9 % of the jump 2A)", 11, anchor="start"))
    o.append(fk.dot(X(0), Y(0), 4.5, PURPLE))
    o.append(fk.note(X(0) + 10, Y(0) + 14, "at the jump: midpoint 0", 12, anchor="start", color=PURPLE))
    o.append(fk.note(X(-0.12) - 6, Y(1), "A", 12, anchor="end") + fk.note(X(-0.12) - 6, Y(-1), "−A", 12, anchor="end"))
    o.append(fk.note(640, 100, "up to 5th", 12, anchor="start", color=BLUE))
    o.append(fk.note(640, 118, "up to 21st", 12, anchor="start", color=GREEN))
    o.append(fk.note(640, 136, "up to 81st", 12, anchor="start", color=RED))
    o.append(fk.note(360, 255, "more terms: the ripples get narrower, but the first peak stays the same height", 12))
    write("ss3-gibbs", svg(740, 268, "\n".join(o)))


def f_line_spectrum():
    o = []
    # (a) one-sided c_n
    X, Y, parts = panel(50, 40, 260, 110, 0, 9.8, 0, 1.4, "n")
    o += parts
    for n in (1, 3, 5, 7, 9):
        o.append(stem(X, Y, n, 4 / (PI * n), BLUE))
        o.append(fk.note(X(n), Y(0) + 12, str(n), 11))
    o.append(fk.note(X(1) + 8, Y(4 / PI), "1.27", 11, anchor="start"))
    o.append(fk.note(X(3) + 8, Y(4 / (3 * PI)) - 4, "0.42", 11, anchor="start"))
    o.append(fk.note(180, 22, "(a) one-sided amplitude c_n = 4/(nπ)", 12, color=BLUE))
    # (b) two-sided |C_n|
    X, Y, parts = panel(380, 40, 300, 110, -9.8, 9.8, 0, 0.75, "n")
    o += parts
    for n in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9):
        o.append(stem(X, Y, n, 2 / (PI * abs(n)), GREEN))
        o.append(fk.note(X(n), Y(0) + 12, str(n), 10))
    o.append(fk.note(X(1) + 6, Y(2 / PI) - 2, "0.64", 11, anchor="start"))
    o.append(fk.note(530, 22, "(b) two-sided |C_n|: even, half as tall", 12, color=GREEN))
    # (c) phase
    X, Y, parts = panel(50, 220, 260, 120, -9.8, 9.8, -110, 110, "n")
    o += parts
    for n in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9):
        o.append(stem(X, Y, n, -90 if n > 0 else 90, ORANGE, 2))
    for v, lab in ((90, "+90°"), (-90, "−90°")):
        o.append(fk.cline(X(-9.8), Y(v), X(9.8), Y(v), GRAY, 1, "3 3"))
        o.append(fk.note(X(-9.8) - 6, Y(v), lab, 11, anchor="end"))
    o.append(fk.note(180, 205, "(c) phase of C_n: odd", 12, color=ORANGE))
    # (d) power
    X, Y, parts = panel(380, 220, 300, 120, -9.8, 9.8, 0, 0.45, "n")
    o += parts
    for n in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9):
        o.append(stem(X, Y, n, (2 / (PI * abs(n))) ** 2, PURPLE))
        o.append(fk.note(X(n), Y(0) + 12, str(n), 10))
    o.append(fk.note(X(1) + 6, Y(0.405), "0.405", 11, anchor="start"))
    o.append(fk.note(530, 205, "(d) power |C_n|²: all lines add up to 1", 12, color=PURPLE))
    write("ss3-line-spectrum", svg(730, 390, "\n".join(o)))


# ---- lesson 3 ----
def f_even_odd():
    o = []
    fe = lambda t: 0.75 * math.cos(t) + 0.3 * math.cos(2 * t)
    X, Y, parts = panel(40, 40, 280, 120, -2 * PI, 2 * PI, -1.2, 1.2, "t")
    o += parts
    o.append(fc(fe, -2 * PI, 2 * PI, X, Y, BLUE, 2.2))
    t0 = 1.9
    o.append(fk.cline(X(-t0), Y(fe(t0)), X(t0), Y(fe(t0)), GRAY, 1, "3 3"))
    o.append(fk.dot(X(-t0), Y(fe(t0)), 3.5, BLUE) + fk.dot(X(t0), Y(fe(t0)), 3.5, BLUE))
    o.append(fk.note(180, 22, "even: x(−t) = x(t)", 13, color=BLUE))
    o.append(fk.note(180, 190, "mirror image about t = 0", 12))
    fo = lambda t: 0.75 * math.sin(t) + 0.3 * math.sin(2 * t)
    X, Y, parts = panel(400, 40, 280, 120, -2 * PI, 2 * PI, -1.2, 1.2, "t")
    o += parts
    o.append(fc(fo, -2 * PI, 2 * PI, X, Y, RED, 2.2))
    o.append(fk.cline(X(-t0), Y(fo(-t0)), X(t0), Y(fo(t0)), GRAY, 1, "3 3"))
    o.append(fk.dot(X(-t0), Y(fo(-t0)), 3.5, RED) + fk.dot(X(t0), Y(fo(t0)), 3.5, RED))
    o.append(fk.dot(X(0), Y(0), 3, "currentColor"))
    o.append(fk.note(540, 22, "odd: x(−t) = −x(t)", 13, color=RED))
    o.append(fk.note(540, 190, "turn 180° about the origin; x(0) = 0", 12))
    write("ss3-even-odd", svg(720, 205, "\n".join(o)))


def f_odd_area():
    o = []
    fo = lambda t: t * math.exp(-t * t / 1.2)
    X, Y, parts = panel(40, 40, 280, 120, -3, 3, -0.8, 0.8, "t")
    o += parts
    o.append(fill_between(fo, -2.6, 2.6, X, Y, GREEN, True))
    o.append(fill_between(fo, -2.6, 2.6, X, Y, RED, False))
    o.append(fc(fo, -3, 3, X, Y, "currentColor", 2))
    o.append(xt(X, Y, -2.6, "−a", dy=-14) + xt(X, Y, 2.6, "a", dy=14))
    o.append(fk.note(X(-1.1), Y(-0.15), "−", 16, color=RED))
    o.append(fk.note(X(1.1), Y(0.18), "+", 16, color=GREEN))
    o.append(fk.note(180, 22, "odd function", 13, color=RED))
    o.append(fk.note(180, 190, "the two areas cancel: integral = 0", 12))
    fe = lambda t: math.exp(-t * t / 1.5) * 0.7
    X, Y, parts = panel(400, 40, 280, 120, -3, 3, -0.8, 0.8, "t")
    o += parts
    o.append(fill_between(fe, -2.6, 2.6, X, Y, GREEN, True))
    o.append(fc(fe, -3, 3, X, Y, "currentColor", 2))
    o.append(xt(X, Y, -2.6, "−a", dy=14) + xt(X, Y, 2.6, "a", dy=14))
    o.append(fk.note(540, 22, "even function", 13, color=BLUE))
    o.append(fk.note(540, 190, "equal areas add: integral = 2 × right half", 12))
    write("ss3-odd-area", svg(720, 205, "\n".join(o)))


def f_half_wave():
    o = []
    f = lambda t: math.sin(2 * PI * t) + 0.4 * math.sin(6 * PI * t + 0.7)
    X, Y, parts = panel(50, 40, 560, 120, 0, 2, -1.5, 1.5, "t")
    o += parts
    o.append(fc(f, 0, 0.5, X, Y, BLUE, 2.4))
    o.append(fc(f, 0.5, 1, X, Y, RED, 2.4))
    o.append(fc(f, 1, 1.5, X, Y, BLUE, 2.4))
    o.append(fc(f, 1.5, 2, X, Y, RED, 2.4))
    o.append(fc(lambda t: -f(t - 0.5), 0.5, 1, X, Y, GRAY, 1.2, 200, "4 3"))
    for k, lab in ((0.5, "T0/2"), (1, "T0"), (1.5, "3T0/2"), (2, "2T0")):
        o.append(vguide(X, Y, k, -1.5, 1.5))
        o.append(fk.note(X(k) + 3, Y(-1.5) + 8, lab, 11, anchor="start"))
    o.append(fk.note(330, 22, "blue half, then the same half flipped (red): x(t + T0/2) = −x(t)", 12))
    X2, Y2, parts2 = panel(50, 200, 560, 70, 0, 2, -1.2, 1.2, "t")
    o += parts2
    o.append(fc(lambda t: math.sin(4 * PI * t), 0, 2, X2, Y2, GREEN, 1.8, 400, "6 4"))
    for k in (0.5, 1, 1.5, 2):
        o.append(vguide(X2, Y2, k, -1.2, 1.2))
    o.append(fk.note(330, 190, "2nd harmonic: each half-period looks the same, it never flips, so it cannot be in the wave", 12, color=GREEN))
    write("ss3-half-wave", svg(720, 290, "\n".join(o)))


def f_hidden():
    o = []
    X, Y, parts = panel(40, 50, 175, 100, -0.6, 1.6, -1.3, 2.3, "t")
    o += parts
    o.append(pl(square_pts(-0.6, 1.6, [(-1, -0.5), (0, 0.5), (1, 1.5)], 0, 2), X, Y, BLUE, 2.2))
    o.append(fk.note(X(-0.6) - 5, Y(2), "2", 12, anchor="end") + fk.note(X(-0.6) - 5, Y(1), "1", 12, anchor="end"))
    o.append(fk.cline(X(-0.6), Y(1), X(1.6), Y(1), GRAY, 1, "4 3"))
    o.append(fk.note(130, 25, "0-to-2 square wave", 12, color=BLUE))
    o.append(fk.note(130, 175, "no half-wave symmetry", 12))
    o.append(fk.vec(232, 100, 272, 100, "currentColor", 2))
    o.append(fk.note(252, 85, "− DC 1", 12))
    X, Y, parts = panel(285, 50, 180, 100, -0.6, 1.6, -1.3, 2.3, "t")
    o += parts
    o.append(pl(square_pts(-0.6, 1.6, [(-1, -0.5), (0, 0.5), (1, 1.5)], -1, 1), X, Y, GREEN, 2.2))
    o.append(fk.note(X(-0.6) - 5, Y(1), "1", 12, anchor="end") + fk.note(X(-0.6) - 5, Y(-1), "−1", 12, anchor="end"))
    o.append(fk.note(385, 25, "±1 square wave", 12, color=GREEN))
    o.append(fk.note(385, 175, "odd + half-wave: odd sines", 12))
    o.append(fk.vec(487, 100, 527, 100, "currentColor", 2))
    o.append(fk.note(507, 85, "shift T/4", 12))
    X, Y, parts = panel(540, 50, 180, 100, -0.6, 1.6, -1.3, 2.3, "t")
    o += parts
    o.append(pl(square_pts(-0.6, 1.6, [(-1.25, -0.75), (-0.25, 0.25), (0.75, 1.25)], -1, 1), X, Y, ORANGE, 2.2))
    o.append(fk.note(640, 25, "same wave, moved", 12, color=ORANGE))
    o.append(fk.note(640, 175, "even + half-wave: odd cosines", 12))
    o.append(fk.note(380, 205, "the sizes of the harmonics (4/nπ for odd n) are the same in all three", 12))
    write("ss3-hidden", svg(750, 220, "\n".join(o)))


def f_waveforms():
    o = []
    tri = lambda t: 1 - 4 * abs(((t + 0.5) % 1.0) - 0.5)
    saw = lambda t: 2 * (((t + 0.5) % 1.0) - 0.5)
    fwr = lambda t: abs(math.sin(PI * t))
    hwr = lambda t: max(math.sin(PI * t), 0)
    specs = [(tri, BLUE, "triangle", "even + half-wave: odd cosines, 1/n²", 20, 30, -1.2, 1.2, None),
             (saw, RED, "sawtooth", "odd: all sines, 1/n", 380, 30, -1.2, 1.2, "saw"),
             (fwr, GREEN, "full-wave rectified A|sin ωt|", "even, period halved: DC + cos 2kωt", 20, 190, -0.4, 1.2, None),
             (hwr, ORANGE, "half-wave rectified", "hidden: DC, sin ωt, even harmonics", 380, 190, -0.4, 1.2, None)]
    for f, col, name, sym, ox, oy, ymin, ymax, kind in specs:
        X, Y, parts = panel(ox + 30, oy + 22, 270, 85, -1.5, 2.6, ymin, ymax, "t")
        o += parts
        if kind == "saw":
            for k in (-1, 0, 1, 2):
                a, b = max(k - 0.5, -1.5), min(k + 0.5, 2.6)
                if a < b:
                    o.append(pl([(a, saw(a + 1e-9)), (b, saw(b - 1e-9))], X, Y, col, 2.2))
                    if b < 2.6:
                        o.append(fk.cline(X(b), Y(1), X(b), Y(-1), col, 1, "2 3"))
        else:
            o.append(fc(f, -1.5, 2.6, X, Y, col, 2.2, 600))
        o.append(fk.note(ox + 165, oy + 8, name, 13, color=col))
        o.append(fk.note(ox + 165, oy + 135, sym, 12))
    write("ss3-waveforms", svg(720, 340, "\n".join(o)))


def f_rectified_split():
    o = []
    hwr = lambda t: max(math.sin(2 * PI * t), 0)
    X, Y, parts = panel(20, 45, 190, 100, 0, 2, -1.1, 1.1, "t")
    o += parts
    o.append(fc(hwr, 0, 2, X, Y, ORANGE, 2.4, 400))
    o.append(fk.note(115, 25, "half-wave rectified", 12, color=ORANGE))
    o.append(eq_sign(240, 95, "="))
    X, Y, parts = panel(265, 45, 190, 100, 0, 2, -1.1, 1.1, "t")
    o += parts
    o.append(fc(lambda t: 0.5 * math.sin(2 * PI * t), 0, 2, X, Y, BLUE, 2.4, 400))
    o.append(fk.note(360, 25, "(A/2) sin ωt", 12, color=BLUE))
    o.append(eq_sign(485, 95, "+"))
    X, Y, parts = panel(510, 45, 190, 100, 0, 2, -1.1, 1.1, "t")
    o += parts
    o.append(fc(lambda t: 0.5 * abs(math.sin(2 * PI * t)), 0, 2, X, Y, GREEN, 2.4, 400))
    o.append(fk.note(605, 25, "(A/2) |sin ωt|", 12, color=GREEN))
    o.append(fk.note(360, 175, "positive half: A/2 + A/2 = A;  negative half: −A/2 + A/2 = 0", 12))
    write("ss3-rectified-split", svg(740, 190, "\n".join(o)))


FIGS = {"ss3-square": ss3,
        "ss3-periodic-def": f_periodic_def, "ss3-lcm-sum": f_lcm_sum, "ss3-not-periodic": f_not_periodic,
        "ss3-harmonics": f_harmonics, "ss3-timbre": f_timbre, "ss3-prism": f_prism,
        "ss3-orthogonality": f_orthogonality, "ss3-phasors": f_phasors, "ss3-pulse-spectrum": f_pulse_spectrum,
        "ss3-dirichlet": f_dirichlet, "ss3-gibbs": f_gibbs, "ss3-line-spectrum": f_line_spectrum,
        "ss3-even-odd": f_even_odd, "ss3-odd-area": f_odd_area, "ss3-half-wave": f_half_wave,
        "ss3-hidden": f_hidden, "ss3-waveforms": f_waveforms, "ss3-rectified-split": f_rectified_split}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
