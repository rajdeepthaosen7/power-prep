"""Concept figures for Fourier transform.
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
def sinc(f):
    return 1.0 if abs(f) < 1e-9 else math.sin(PI * f) / (PI * f)


def ss4():
    g1, X1, Y1 = cplot([([(-1.2, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1.2, 0)], BLUE, False)],
                       xmin=-1.2, xmax=1.2, ymin=-0.3, ymax=1.3, w=240, h=170, ox=0, oy=30, xlabel="t", label_origin=False,
                       xticks=[(-0.5, "−τ/2"), (0.5, "τ/2")], yticks=[(1, "A")])
    fs = rng(-4, 4, 400)
    g2, X2, Y2 = cplot([([(f, sinc(f)) for f in fs], RED, False)], xmin=-4, xmax=4, ymin=-0.3, ymax=1.3, w=380, h=170, ox=270, oy=30,
                       xlabel="f", label_origin=False, xticks=[(1, "1/τ"), (2, "2/τ"), (-1, "−1/τ")], yticks=[(1, "Aτ")])
    o = [g1, g2]
    o.append(ctext(120, 22, "rectangular pulse, width τ", BLUE, 13, italic=False))
    o.append(ctext(460, 22, "its spectrum: Aτ sinc(fτ)", RED, 13, italic=False))
    o.append(ctext(330, 222, "first zeros at f = ±1/τ: a narrower pulse has a wider spectrum (time width × bandwidth = constant)", "currentColor", 12, italic=False))
    write("ss4-sinc", svg(680, 235, "\n".join(o)))


# ---------------------------------------------------------------------------
# Concept figures added in the Dec 2026 rewrite (keys start with ss4-).
# ---------------------------------------------------------------------------
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
import figkit as fk  # noqa: E402

GRAY = "#8a8f98"
TEAL = "#0f9d9a"


def panel(ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel, ylabel="", xticks=(), yticks=(), origin=False, xlab_dy=13):
    """Axes with the x axis drawn over the full range (both sides of 0) and the data->pixel maps."""
    Lm, Rm, Tm, Bm = 40, 26 + 7.5 * len(xlabel or ""), 18, 26
    pw, ph = w - Lm - Rm, h - Tm - Bm

    def X(x):
        return ox + Lm + (x - xmin) / (xmax - xmin) * pw

    def Y(y):
        return oy + Tm + (ymax - y) / (ymax - ymin) * ph
    y0 = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    x0 = X(0) if xmin <= 0 <= xmax else X(xmin)
    two = xmin < 0
    out = [fk.cline(X(xmin), y0, X(xmax) + 14, y0, "currentColor", 1.2), arrow_head(X(xmax) + 16, y0, "right"),
           fk.cline(x0, Y(ymin) + 4, x0, Y(ymax) - 10, "currentColor", 1.2), arrow_head(x0, Y(ymax) - 12, "up")]
    if xlabel:
        out.append(ctext(X(xmax) + 22, y0, xlabel, "currentColor", 13, anchor="start", italic=True))
    if ylabel:
        out.append(ctext(x0 + 6, Y(ymax) - 10, ylabel, "currentColor", 13, anchor="start", italic=True))
    if origin:
        out.append(ctext(x0 - 7, y0 + 11, "0", "currentColor", 12, italic=False))
    for v, lab in xticks:
        out.append(fk.cline(X(v), y0 - 3, X(v), y0 + 3, "currentColor", 1.2))
        out.append(ctext(X(v), y0 + xlab_dy, lab, "currentColor", 12, italic=False))
    for v, lab in yticks:
        out.append(fk.cline(x0 - 3, Y(v), x0 + 3, Y(v), "currentColor", 1.2))
        out.append(ctext(x0 - 6, Y(v) - (9 if two else 0), lab, "currentColor", 12, anchor="end", italic=False))
    return "\n".join(out), X, Y


def curve_pts(f, a, b, X, Y, n=300, ylim=None):
    pts = []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        y = f(x)
        if ylim is not None:
            y = max(ylim[0], min(ylim[1], y))
        pts.append((X(x), Y(y)))
    return pts


def draw(f, a, b, X, Y, color, width=2.2, dash=None, n=300, ylim=None):
    return fk.poly(curve_pts(f, a, b, X, Y, n, ylim), color, width, dash)


def seg(pts, X, Y, color, width=2.2, dash=None):
    return fk.poly([(X(a), Y(b)) for a, b in pts], color, width, dash)


def stem(X, Y, x, v, color):
    return fk.cline(X(x), Y(0), X(x), Y(v), color, 1.8) + fk.dot(X(x), Y(v), 3.2, color)


def imp(X, Y, x, hgt, color, label=None, dx=8, anchor="start"):
    out = fk.vec(X(x), Y(0), X(x), Y(hgt), color, 2.2, head=9)
    if label:
        out += ctext(X(x) + dx, Y(hgt) + 2, label, color, 12, anchor=anchor, italic=False)
    return out


def T(x, y, s, color="currentColor", size=12, anchor="middle", italic=False, weight=None):
    return ctext(x, y, s, color, size, anchor=anchor, italic=italic, weight=weight)


def X_rect(w):
    """Spectrum of a height-1 pulse on |t| < 1/2 (width 1): sin(w/2)/(w/2)."""
    return 1.0 if abs(w) < 1e-9 else math.sin(w / 2) / (w / 2)


# ---------- lesson 1 ----------

def period_grow():
    o = []
    rows = [(2, "T0 = 2τ"), (4, "T0 = 4τ"), (8, "T0 = 8τ")]
    for k, (T0, lab) in enumerate(rows):
        oy = 28 + k * 128
        g1, X1, Y1 = panel(0, oy, 330, 120, -9, 9, -0.2, 1.3, "t")
        o.append(g1)
        # pulse train, width 1 (tau = 1), height 1
        pts = [(-9, 0)]
        c = -math.floor(9 / T0) * T0
        while c <= 9:
            a, b = c - 0.5, c + 0.5
            if b > -9 and a < 9:
                pts += [(max(a, -9), 0), (max(a, -9), 1), (min(b, 9), 1), (min(b, 9), 0)]
            c += T0
        pts.append((9, 0))
        o.append(seg(pts, X1, Y1, BLUE, 2.0))
        o.append(T(X1(-9) - 4, Y1(1.15), lab, BLUE, 12, anchor="start", weight="600"))
        g2, X2, Y2 = panel(350, oy, 340, 120, -14, 14, -0.35, 1.25, "ω")
        o.append(g2)
        o.append(draw(X_rect, -14, 14, X2, Y2, RED, 1.3, "5 4"))
        w0 = 2 * PI / T0
        n = 0
        while n * w0 <= 14:
            for s in ([n] if n == 0 else [n, -n]):
                o.append(stem(X2, Y2, s * w0, X_rect(s * w0), BLUE))
            n += 1
        sp = {2: "π/τ", 4: "π/(2τ)", 8: "π/(4τ)"}[T0]
        o.append(T(X2(14) - 2, Y2(1.12), "spacing ω0 = " + sp, BLUE, 12, anchor="end"))
    o.append(T(165, 14, "one pulse (width τ) repeated every T0", BLUE, 13))
    o.append(T(520, 14, "lines T0·Cn sit on the same curve (dashed)", RED, 13))
    o.append(T(345, 416, "as T0 grows the lines crowd together (spacing ω0 = 2π/T0); in the limit they fill the curve: X(ω)",
               "currentColor", 12))
    write("ss4-period-grow", svg(700, 430, "\n".join(o)))


def exp_pair():
    a = 1.0
    o = []
    g, X, Y = panel(0, 30, 220, 140, -1.5, 4, -0.2, 1.25, "t", yticks=[(1, "1")])
    o.append(g)
    o.append(seg([(-1.5, 0), (0, 0)], X, Y, BLUE))
    o.append(draw(lambda t: math.exp(-a * t), 0, 4, X, Y, BLUE))
    o.append(T(110, 18, "e^(−at) u(t)", BLUE, 13))
    g, X, Y = panel(235, 30, 230, 140, -5, 5, -0.1, 1.25, "ω", yticks=[(1, "1/a")], xticks=[(1, "a"), (-1, "−a")])
    o.append(g)
    o.append(draw(lambda w: 1 / math.sqrt(a * a + w * w), -5, 5, X, Y, RED))
    o.append(T(350, 18, "|X| = 1/√(a² + ω²)", RED, 13))
    g, X, Y = panel(480, 30, 230, 140, -5, 5, -1.8, 1.8, "ω", yticks=[(PI / 2, "+90°"), (-PI / 2, "−90°")])
    o.append(g)
    o.append(draw(lambda w: -math.atan(w / a), -5, 5, X, Y, PURPLE))
    o.append(fk.cline(X(-5), Y(PI / 2), X(5), Y(PI / 2), GRAY, 1, "4 3"))
    o.append(fk.cline(X(-5), Y(-PI / 2), X(5), Y(-PI / 2), GRAY, 1, "4 3"))
    o.append(fk.dot(X(1), Y(-PI / 4), 3.5, PURPLE))
    o.append(T(X(1) + 8, Y(-PI / 4) + 4, "−45° at ω = a", PURPLE, 11, anchor="start"))
    o.append(T(595, 18, "phase = −tan⁻¹(ω/a)", PURPLE, 13))
    # row 2: two-sided
    g, X, Y = panel(0, 205, 330, 140, -4, 4, -0.2, 1.25, "t", yticks=[(1, "1")])
    o.append(g)
    o.append(draw(lambda t: math.exp(-a * abs(t)), -4, 4, X, Y, GREEN))
    o.append(T(165, 195, "e^(−a|t|): even, both sides", GREEN, 13))
    g, X, Y = panel(360, 205, 340, 140, -5, 5, -0.2, 2.3, "ω", yticks=[(2, "2/a")], xticks=[(1, "a"), (-1, "−a")])
    o.append(g)
    o.append(draw(lambda w: 2 * a / (a * a + w * w), -5, 5, X, Y, GREEN))
    o.append(T(530, 195, "X = 2a/(a² + ω²): real, even, phase zero", GREEN, 13))
    write("ss4-exp-pair", svg(720, 360, "\n".join(o)))


def impulse_pairs():
    o = []
    rows = [("δ(t)", "1 (flat: every frequency)"), ("1 (constant)", "2π δ(ω)"),
            ("cos ω0t", "π[δ(ω − ω0) + δ(ω + ω0)]")]
    for k in range(3):
        oy = 30 + k * 125
        g1, X1, Y1 = panel(0, oy, 290, 115, -4, 4, -1.3, 1.5, "t")
        g2, X2, Y2 = panel(330, oy, 330, 115, -4, 4, -0.3, 1.5, "ω")
        o += [g1, g2]
        if k == 0:
            o.append(imp(X1, Y1, 0, 1.2, BLUE, "area 1"))
            o.append(seg([(-4, 0.6), (4, 0.6)], X2, Y2, RED))
            o.append(T(X2(2.2), Y2(0.6) - 12, "1", RED, 12))
        elif k == 1:
            o.append(seg([(-4, 0.7), (4, 0.7)], X1, Y1, BLUE))
            o.append(T(X1(2.5), Y1(0.7) - 12, "1", BLUE, 12))
            o.append(imp(X2, Y2, 0, 1.2, RED, "area 2π"))
        else:
            o.append(draw(lambda t: math.cos(2.4 * t), -4, 4, X1, Y1, BLUE))
            o.append(imp(X2, Y2, 2.4, 1.0, RED, "π"))
            o.append(imp(X2, Y2, -2.4, 1.0, RED, "π"))
            o.append(T(X2(2.4), Y2(0) + 13, "ω0", "currentColor", 12))
            o.append(T(X2(-2.4), Y2(0) + 13, "−ω0", "currentColor", 12))
        o.append(T(310, oy + 55, "↔", "currentColor", 18))
        o.append(T(X1(0) - 12, oy + 12, rows[k][0], BLUE, 13, anchor="end"))
        o.append(T(X2(0) + 12, oy + 12, rows[k][1], RED, 13, anchor="start"))
    write("ss4-impulse-pairs", svg(705, 410, "\n".join(o)))


def sign_step():
    o = []
    g, X, Y = panel(0, 30, 330, 150, -4, 4, -1.3, 1.3, "t")
    o.append(g)
    for aa, col, d in [(1.2, ORANGE, "5 4"), (0.35, PURPLE, "5 4")]:
        o.append(draw(lambda t, aa=aa: math.exp(-aa * t) if t > 0 else -math.exp(aa * t), -4, -0.001, X, Y, col, 1.6, d))
        o.append(draw(lambda t, aa=aa: math.exp(-aa * t), 0.001, 4, X, Y, col, 1.6, d))
    o.append(seg([(-4, -1), (0, -1)], X, Y, BLUE))
    o.append(seg([(0, 1), (4, 1)], X, Y, BLUE))
    o.append(T(X(3.6), Y(1) - 10, "+1", BLUE, 12))
    o.append(T(X(-3.6), Y(-1) + 12, "−1", BLUE, 12))
    o.append(T(165, 18, "sgn(t) (blue) as the limit of two-sided exponentials", "currentColor", 12))
    o.append(T(X(2.2), Y(0.25), "a = 1.2", ORANGE, 11))
    o.append(T(X(2.9), Y(0.62), "a = 0.35", PURPLE, 11))
    g, X, Y = panel(360, 30, 340, 150, -5, 5, -2.6, 2.6, "ω")
    o.append(g)
    for aa, col, d in [(1.2, ORANGE, "5 4"), (0.35, PURPLE, "5 4")]:
        o.append(draw(lambda w, aa=aa: -2 * w / (aa * aa + w * w), -5, 5, X, Y, col, 1.6, d))
    o.append(draw(lambda w: -2 / w, 0.78, 5, X, Y, BLUE))
    o.append(draw(lambda w: -2 / w, -5, -0.78, X, Y, BLUE))
    o.append(T(530, 18, "imaginary part of the spectrum: −2ω/(a² + ω²) → −2/ω", "currentColor", 12))
    o.append(T(X(2.5), Y(-1.4), "−2/ω", BLUE, 12))
    # row 2: step = 1/2 + sgn/2
    oy = 215
    g, X, Y = panel(0, oy, 200, 110, -3, 3, -0.7, 1.3, "t", yticks=[(1, "1")])
    o.append(g)
    o.append(seg([(-3, 0), (0, 0), (0, 1), (3, 1)], X, Y, BLUE))
    o.append(T(100, oy - 6, "u(t)", BLUE, 13))
    o.append(T(215, oy + 55, "=", "currentColor", 18))
    g, X, Y = panel(230, oy, 200, 110, -3, 3, -0.7, 1.3, "t", yticks=[(0.5, "½")])
    o.append(g)
    o.append(seg([(-3, 0.5), (3, 0.5)], X, Y, GREEN))
    o.append(T(330, oy - 6, "½ (a constant)", GREEN, 13))
    o.append(T(445, oy + 55, "+", "currentColor", 18))
    g, X, Y = panel(460, oy, 220, 110, -3, 3, -0.7, 1.3, "t", yticks=[(0.5, "½")])
    o.append(g)
    o.append(seg([(-3, -0.5), (0, -0.5), (0, 0.5), (3, 0.5)], X, Y, ORANGE))
    o.append(T(570, oy - 6, "½ sgn(t)", ORANGE, 13))
    o.append(T(100, oy + 122, "U(ω) =", BLUE, 13))
    o.append(T(330, oy + 122, "π δ(ω)", GREEN, 13))
    o.append(T(445, oy + 122, "+", "currentColor", 14))
    o.append(T(570, oy + 122, "1/(jω)", ORANGE, 13))
    write("ss4-sign-step", svg(710, 355, "\n".join(o)))


def sinc_lpf():
    o = []
    W1, W2 = 1.0, 3.0
    g, X, Y = panel(0, 30, 300, 160, -4, 4, -0.2, 1.4, "ω", yticks=[(1, "1")],
                    xticks=[(W1, "W"), (W2, "3W"), (-W1, "−W"), (-W2, "−3W")])
    o.append(g)
    o.append(seg([(-4, 0.02), (-W2, 0.02), (-W2, 1), (W2, 1), (W2, 0.02), (4, 0.02)], X, Y, RED, 2.0))
    o.append(seg([(-4, 0), (-W1, 0), (-W1, 0.97), (W1, 0.97), (W1, 0), (4, 0)], X, Y, BLUE, 2.4))
    o.append(T(150, 18, "box spectra: width 2W (blue), 6W (red)", "currentColor", 12))
    g, X, Y = panel(330, 30, 370, 160, -12, 12, -0.3, 1.05, "t")
    o.append(g)
    f1 = lambda t: W1 / PI if abs(t) < 1e-9 else math.sin(W1 * t) / (PI * t)
    f2 = lambda t: W2 / PI if abs(t) < 1e-9 else math.sin(W2 * t) / (PI * t)
    o.append(draw(f2, -12, 12, X, Y, RED, 2.0, n=600))
    o.append(draw(f1, -12, 12, X, Y, BLUE, 2.4, n=600))
    o.append(T(515, 18, "x(t) = sin(Wt)/(πt): wider box → taller, narrower pulse", "currentColor", 12))
    o.append(T(X(PI / W1), Y(0) + 14, "π/W", BLUE, 11))
    o.append(T(X(0) + 10, Y(W2 / PI), "3W/π", RED, 12, anchor="start"))
    o.append(T(X(1.2), Y(W1 / PI) - 8, "W/π", BLUE, 12, anchor="start"))
    o.append(T(350, 212, "As W → ∞ the box covers every frequency (flat 1) and the pulse becomes δ(t).", "currentColor", 12))
    write("ss4-sinc-lpf", svg(710, 225, "\n".join(o)))


# ---------- lesson 2 ----------

def bump(t):
    return math.exp(-t * t)


def time_shift():
    t0 = 1.8
    o = []
    g, X, Y = panel(0, 30, 250, 150, -2.5, 4.5, -0.2, 1.3, "t", xticks=[(t0, "t0")])
    o.append(g)
    o.append(draw(bump, -2.5, 4.5, X, Y, BLUE, 1.6, "5 4"))
    o.append(draw(lambda t: bump(t - t0), -2.5, 4.5, X, Y, RED))
    o.append(T(125, 18, "x(t) (dashed) and x(t − t0)", "currentColor", 12))
    g, X, Y = panel(265, 30, 210, 150, -4, 4, -0.2, 1.3, "ω")
    o.append(g)
    o.append(draw(lambda w: math.exp(-w * w / 4), -4, 4, X, Y, PURPLE))
    o.append(T(370, 18, "|X(ω)|: the same for both", PURPLE, 12))
    g, X, Y = panel(490, 30, 220, 150, -2, 2, -4.2, 4.2, "ω")
    o.append(g)
    o.append(seg([(-2, 0), (2, 0)], X, Y, BLUE, 2.4, "6 4"))
    o.append(seg([(-2, 2 * t0), (2, -2 * t0)], X, Y, RED))
    o.append(T(X(1.0) + 4, Y(-t0) - 14, "slope −t0", RED, 11, anchor="start"))
    o.append(T(600, 18, "phase: 0 (blue) and −ωt0 (red)", "currentColor", 12))
    o.append(T(355, 205, "A delay leaves the magnitude alone; it only adds a phase that falls in a straight line.", "currentColor", 12))
    write("ss4-time-shift", svg(720, 218, "\n".join(o)))


def tri(w, W=1.0):
    return max(0.0, 1 - abs(w) / W)


def modulation():
    o = []
    w0 = 6.0
    g, X, Y = panel(0, 30, 330, 140, -6, 6, -1.3, 1.3, "t")
    o.append(g)
    m = lambda t: 0.75 * math.exp(-t * t / 6)
    o.append(draw(lambda t: m(t) * math.cos(w0 * t), -6, 6, X, Y, RED, 1.6, n=800))
    o.append(draw(m, -6, 6, X, Y, BLUE, 2.0, "6 4"))
    o.append(draw(lambda t: -m(t), -6, 6, X, Y, BLUE, 1.2, "6 4"))
    o.append(T(165, 18, "x(t) (dashed envelope) times cos ω0t", "currentColor", 12))
    g, X, Y = panel(360, 30, 340, 140, -10, 10, -0.15, 1.25, "ω", xticks=[(w0, "ω0"), (-w0, "−ω0")])
    o.append(g)
    o.append(fk.polygon([(X(-2), Y(0)), (X(0), Y(1)), (X(2), Y(0))], BLUE, BLUE, 0.12))
    for c in (w0, -w0):
        o.append(fk.polygon([(X(c - 2), Y(0)), (X(c), Y(0.5)), (X(c + 2), Y(0))], RED, RED, 0.15, 2.0))
    o.append(T(X(0), Y(1) - 10, "X(ω)", BLUE, 12))
    o.append(T(X(w0), Y(0.5) - 12, "½X(ω − ω0)", RED, 12))
    o.append(T(X(-w0), Y(0.5) - 12, "½X(ω + ω0)", RED, 12))
    o.append(T(530, 18, "spectrum: two half-height copies at ±ω0", "currentColor", 12))
    o.append(T(350, 195, "Highest frequency after modulation = ω0 + (highest frequency of x).", "currentColor", 12))
    write("ss4-modulation", svg(710, 208, "\n".join(o)))


def scaling():
    o = []
    g, X, Y = panel(0, 30, 270, 160, -2, 2, -0.2, 1.3, "t", yticks=[(1, "1")], xticks=[(1, "1"), (-1, "−1"), (0.5, "½")])
    o.append(g)
    o.append(seg([(-2, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (2, 0)], X, Y, BLUE, 2.4))
    o.append(seg([(-2, 0.02), (-0.5, 0.02), (-0.5, 0.95), (0.5, 0.95), (0.5, 0.02), (2, 0.02)], X, Y, RED, 2.0))
    o.append(T(135, 18, "x(t) (blue) and x(2t) (red)", "currentColor", 12))
    g, X, Y = panel(300, 30, 410, 160, -14, 14, -0.6, 2.3, "ω", yticks=[(2, "2"), (1, "1")],
                    xticks=[(PI, "π"), (2 * PI, "2π")], xlab_dy=-11)
    o.append(g)
    o.append(draw(lambda w: 2.0 if abs(w) < 1e-9 else 2 * math.sin(w) / w, -14, 14, X, Y, BLUE, 2.4, n=500))
    o.append(draw(lambda w: 1.0 if abs(w) < 1e-9 else 2 * math.sin(w / 2) / w, -14, 14, X, Y, RED, 2.0, n=500))
    o.append(T(505, 18, "2 sin ω/ω (blue) and ½X(ω/2) = 2 sin(ω/2)/ω (red)", "currentColor", 12))
    o.append(T(355, 215, "Half the duration → twice the bandwidth (first zero moves from π to 2π) and half the height.",
               "currentColor", 12))
    write("ss4-scaling", svg(720, 228, "\n".join(o)))


def symmetry():
    o = []
    g, X, Y = panel(0, 30, 300, 130, -4, 4, -0.3, 1.25, "t")
    o.append(g)
    o.append(draw(lambda t: math.exp(-abs(t)), -4, 4, X, Y, BLUE))
    o.append(T(150, 18, "real and even: e^(−|t|)", BLUE, 13))
    g, X, Y = panel(340, 30, 360, 130, -5, 5, -0.3, 2.3, "ω")
    o.append(g)
    o.append(draw(lambda w: 2 / (1 + w * w), -5, 5, X, Y, BLUE))
    o.append(T(520, 18, "spectrum real and even: 2/(1 + ω²)", BLUE, 13))
    o.append(T(320, 95, "↔", "currentColor", 18))
    g, X, Y = panel(0, 205, 300, 130, -3, 3, -0.8, 0.8, "t", yticks=[(0.5, "½")],
                    xticks=[(1, "T/2"), (-1, "−T/2")])
    o.append(g)
    o.append(seg([(-3, 0), (-1, 0), (-1, -0.5), (0, -0.5), (0, 0.5), (1, 0.5), (1, 0), (3, 0)], X, Y, RED))
    o.append(T(X(-0.5), Y(-0.5) + 12, "−½", RED, 12))
    o.append(T(150, 193, "real and odd: ±½ pulse pair", RED, 13))
    g, X, Y = panel(340, 205, 360, 130, -12, 12, -1.0, 1.0, "ω")
    o.append(g)
    o.append(draw(lambda w: 0.0 if abs(w) < 1e-9 else -(1 - math.cos(w)) / w, -12, 12, X, Y, RED, n=500))
    o.append(T(520, 193, "real part 0; imaginary part (drawn) is odd", RED, 13))
    o.append(T(320, 270, "↔", "currentColor", 18))
    write("ss4-symmetry", svg(720, 350, "\n".join(o)))


def parseval():
    o = []
    g, X, Y = panel(0, 30, 280, 150, -1, 4, -0.15, 1.25, "t", yticks=[(1, "1")])
    o.append(g)
    pts = [(X(0), Y(0))] + curve_pts(lambda t: math.exp(-2 * t), 0, 4, X, Y) + [(X(4), Y(0))]
    o.append(fk.polygon(pts, BLUE, BLUE, 0.18, 1.0))
    o.append(draw(lambda t: math.exp(-2 * t), 0, 4, X, Y, BLUE))
    o.append(T(140, 18, "|x(t)|² = e^(−2t): area = 1/2", BLUE, 13))
    g, X, Y = panel(310, 30, 400, 150, -6, 6, -0.15, 1.25, "ω", yticks=[(1, "1")], xticks=[(1, "a"), (-1, "−a")])
    o.append(g)
    pts = [(X(-1), Y(0))] + curve_pts(lambda w: 1 / (1 + w * w), -1, 1, X, Y) + [(X(1), Y(0))]
    o.append(fk.polygon(pts, RED, RED, 0.25, 1.0))
    o.append(draw(lambda w: 1 / (1 + w * w), -6, 6, X, Y, RED))
    o.append(T(510, 18, "|X(ω)|² = 1/(1 + ω²)  (a = 1)", RED, 13))
    o.append(T(X(2.6), Y(0.75), "shaded band |ω| < a", RED, 11, anchor="start"))
    o.append(T(X(2.6), Y(0.6), "holds half the energy", RED, 11, anchor="start"))
    o.append(T(355, 205, "Same energy counted two ways: area in time = (1/2π) × area in frequency = 1/2.", "currentColor", 12))
    write("ss4-parseval", svg(720, 218, "\n".join(o)))


# ---------- lesson 3 ----------

def eigen():
    o = []
    o.append(fk.tbox(250, 20, 410, 80, ["LTI system", "h(t)  ↔  H(jω)"], PURPLE, PURPLE, 13, "600"))
    o.append(fk.vec(150, 50, 248, 50, BLUE))
    o.append(fk.vec(412, 50, 510, 50, RED))
    o.append(T(80, 50, "e^(jωt)", BLUE, 14))
    o.append(T(590, 50, "H(jω) e^(jωt)", RED, 14))
    o.append(fk.tbox(250, 110, 410, 170, ["same system", "(real h)"], PURPLE, PURPLE, 13, "600"))
    o.append(fk.vec(150, 140, 248, 140, BLUE))
    o.append(fk.vec(412, 140, 510, 140, RED))
    o.append(T(80, 140, "A cos(ωt + θ)", BLUE, 14))
    o.append(T(590, 132, "A|H| cos(ωt + θ + φ)", RED, 14))
    o.append(T(590, 152, "same ω; size × |H|; phase + φ", RED, 11))
    o.append(T(590, 167, "(φ = angle of H(jω))", RED, 11))
    write("ss4-eigen", svg(690, 185, "\n".join(o)))


def rc_response():
    o = []
    # small RC circuit
    o.append(fk.circle(30, 95, 14))
    o.append(T(30, 95, "~", "currentColor", 16))
    o.append(fk.cline(30, 81, 30, 50) + fk.cline(30, 50, 55, 50))
    o.append(fk.resistor_h(55, 105, 50))
    o.append(fk.cline(105, 50, 140, 50) + fk.cline(140, 50, 140, 88))
    o.append(fk.cap_v(140, 93))
    o.append(fk.cline(140, 98, 140, 140) + fk.cline(30, 109, 30, 140) + fk.cline(30, 140, 175, 140))
    o.append(fk.cline(140, 50, 175, 50))
    o.append(fk.dot(175, 50) + fk.dot(175, 140))
    o.append(T(80, 33, "R", "currentColor", 13))
    o.append(T(160, 93, "C", "currentColor", 13))
    o.append(T(30, 160, "x(t)", BLUE, 13))
    o.append(T(175, 160, "y(t)", RED, 13))
    o.append(T(100, 185, "H = 1/(1 + jωRC)", PURPLE, 12))
    g, X, Y = panel(200, 30, 250, 160, 0, 5, 0, 1.15, "ω/ωc", yticks=[(1, "1"), (1 / math.sqrt(2), "0.707")],
                    xticks=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], origin=True)
    o.append(g)
    o.append(draw(lambda u: 1 / math.sqrt(1 + u * u), 0, 5, X, Y, RED))
    o.append(fk.cline(X(1), Y(0), X(1), Y(1 / math.sqrt(2)), GRAY, 1, "4 3"))
    o.append(fk.cline(X(0), Y(1 / math.sqrt(2)), X(1), Y(1 / math.sqrt(2)), GRAY, 1, "4 3"))
    o.append(fk.dot(X(1), Y(1 / math.sqrt(2)), 3.5, RED))
    o.append(T(325, 18, "magnitude |H|", RED, 13))
    g, X, Y = panel(470, 30, 250, 160, 0, 5, -100, 8, "ω/ωc", yticks=[(-45, "−45°"), (-90, "−90°")],
                    xticks=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], origin=True)
    o.append(g)
    o.append(draw(lambda u: -math.degrees(math.atan(u)), 0, 5, X, Y, PURPLE))
    o.append(fk.cline(X(0), Y(-90), X(5), Y(-90), GRAY, 1, "4 3"))
    o.append(fk.cline(X(1), Y(0), X(1), Y(-45), GRAY, 1, "4 3"))
    o.append(fk.dot(X(1), Y(-45), 3.5, PURPLE))
    o.append(T(595, 18, "phase of H", PURPLE, 13))
    write("ss4-rc-response", svg(740, 215, "\n".join(o)))


def ideal_filters():
    o = []
    specs = [
        ("ideal low-pass (LPF)", [(-1.5, 1.5)]),
        ("ideal high-pass (HPF)", [(-5, -1.5), (1.5, 5)]),
        ("ideal band-pass (BPF)", [(-3.5, -1.8), (1.8, 3.5)]),
        ("ideal band-stop (BSF)", [(-5, -3.5), (-1.8, 1.8), (3.5, 5)]),
    ]
    ticks = [[(1.5, "ωc"), (-1.5, "−ωc")], [(1.5, "ωc"), (-1.5, "−ωc")],
             [(1.8, "ω1"), (3.5, "ω2"), (-1.8, "−ω1"), (-3.5, "−ω2")], [(1.8, "ω1"), (3.5, "ω2"), (-1.8, "−ω1"), (-3.5, "−ω2")]]
    cols = [BLUE, RED, GREEN, ORANGE]
    for k, (title, bands) in enumerate(specs):
        ox = (k % 2) * 355
        oy = 28 + (k // 2) * 160
        g, X, Y = panel(ox, oy, 340, 130, -5, 5, -0.15, 1.35, "ω", yticks=[(1, "1")], xticks=ticks[k])
        o.append(g)
        for a, b in bands:
            o.append(fk.polygon([(X(a), Y(0)), (X(a), Y(1)), (X(b), Y(1)), (X(b), Y(0))], cols[k], cols[k], 0.2, 2.2))
        o.append(T(ox + 170, oy - 8, title, cols[k], 13, weight="600"))
    o.append(T(355, 345, "|H| = 1 in the passband (shaded), 0 in the stopband, with vertical walls at the cut-offs.",
               "currentColor", 12))
    write("ss4-ideal-filters", svg(710, 358, "\n".join(o)))


def ideal_lpf_h():
    o = []
    W = 2.0
    g, X, Y = panel(0, 30, 700, 180, -8, 8, -0.25, 0.8, "t", yticks=[(W / PI, "W/π")],
                    xticks=[(PI / W, "π/W"), (-PI / W, "−π/W"), (2 * PI / W, "2π/W")], xlab_dy=30)
    o.append(g)
    f = lambda t: W / PI if abs(t) < 1e-9 else math.sin(W * t) / (PI * t)
    pts = [(X(-8), Y(0))] + curve_pts(f, -8, 0, X, Y, 400) + [(X(0), Y(0))]
    o.append(fk.polygon(pts, RED, RED, 0.18, 0.8))
    o.append(draw(f, -8, 8, X, Y, PURPLE, 2.2, n=800))
    o.append(T(X(-4.6), Y(0.55), "h(t) ≠ 0 for t < 0:", RED, 13))
    o.append(T(X(-4.6), Y(0.45), "the output starts before the impulse arrives", RED, 12))
    o.append(T(X(4.5), Y(0.55), "h(t) = sin(Wt)/(πt)", PURPLE, 13))
    o.append(T(X(4.5), Y(0.45), "ripples go on forever on both sides", PURPLE, 12))
    o.append(fk.vec(X(0) + 60, Y(0.68), X(0) + 4, Y(0.68), BLUE, 1.6))
    o.append(T(X(0) + 66, Y(0.68), "impulse applied at t = 0", BLUE, 12, anchor="start"))
    write("ss4-ideal-lpf-h", svg(720, 225, "\n".join(o)))


def filter_shapes():
    o = []

    def mag(num):
        def f(w):
            s = complex(0, w)
            d = s * s + s + 1
            return abs(num(s) / d)
        return f

    specs = [
        ("N(s) = 1", "low-pass", lambda s: 1, BLUE),
        ("N(s) = s²", "high-pass", lambda s: s * s, RED),
        ("N(s) = s", "band-pass", lambda s: s, GREEN),
        ("N(s) = s² + 1", "notch (band-stop)", lambda s: s * s + 1, ORANGE),
        ("N(s) = s² − s + 1", "all-pass", lambda s: s * s - s + 1, PURPLE),
    ]
    for k, (nlab, kind, num, col) in enumerate(specs):
        ox = (k % 3) * 240
        oy = 40 + (k // 3) * 170
        g, X, Y = panel(ox, oy, 225, 120, 0, 4, 0, 1.4, "ω", yticks=[(1, "1")], xticks=[(1, "1"), (2, "2"), (3, "3")],
                        origin=True)
        o.append(g)
        o.append(draw(mag(num), 0, 4, X, Y, col, ylim=(0, 1.4), n=400))
        o.append(T(ox + 112, oy - 18, nlab, col, 12, weight="600"))
        o.append(T(ox + 112, oy - 3, kind, col, 12))
    o.append(T(600, 255, "Denominator in every case:", "currentColor", 12))
    o.append(T(600, 272, "D(s) = s² + s + 1", "currentColor", 12))
    o.append(T(600, 292, "Read |H| at ω = 0", "currentColor", 12))
    o.append(T(600, 308, "and as ω → ∞.", "currentColor", 12))
    write("ss4-filter-shapes", svg(720, 345, "\n".join(o)))


def distortion():
    o = []
    x = lambda t: math.cos(t) + math.cos(3 * t) / 3
    td = 0.8
    rows = [
        ("input x(t) = cos t + (1/3) cos 3t", lambda t: x(t), BLUE),
        ("linear phase (every part delayed by the same td): same shape, shifted", lambda t: x(t - td), GREEN),
        ("constant phase −90° (each part shifted by a different time): shape changed", lambda t: math.sin(t) + math.sin(3 * t) / 3, RED),
    ]
    for k, (lab, f, col) in enumerate(rows):
        oy = 25 + k * 115
        g, X, Y = panel(0, oy, 700, 100, -1, 13, -1.5, 1.5, "t")
        o.append(g)
        if k > 0:
            o.append(draw(x, -1, 13, X, Y, GRAY, 1.2, "5 4"))
        o.append(draw(f, -1, 13, X, Y, col, 2.2, n=600))
        o.append(T(360, oy - 6, lab, col, 12, weight="600"))
    write("ss4-distortion", svg(720, 365, "\n".join(o)))


FIGS = {"ss4-sinc": ss4, "ss4-period-grow": period_grow, "ss4-exp-pair": exp_pair, "ss4-impulse-pairs": impulse_pairs,
        "ss4-sign-step": sign_step, "ss4-sinc-lpf": sinc_lpf, "ss4-time-shift": time_shift, "ss4-modulation": modulation,
        "ss4-scaling": scaling, "ss4-symmetry": symmetry, "ss4-parseval": parseval, "ss4-eigen": eigen,
        "ss4-rc-response": rc_response, "ss4-ideal-filters": ideal_filters, "ss4-ideal-lpf-h": ideal_lpf_h,
        "ss4-filter-shapes": filter_shapes, "ss4-distortion": distortion}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
