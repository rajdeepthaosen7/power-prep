"""Concept figures for LTI systems and convolution.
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
def ss2():
    kw = dict(ymin=-0.2, ymax=1.4, w=200, h=150, oy=30, xlabel="t", label_origin=True)
    g1, X1, Y1 = cplot([([(-0.5, 0), (0, 0), (0, 1), (1, 1), (1, 0), (1.6, 0)], BLUE, False)], xmin=-0.5, xmax=1.6, ox=0, xticks=[(1, "1")], **kw)
    g2, X2, Y2 = cplot([([(-0.5, 0), (0, 0), (0, 1), (1, 1), (1, 0), (1.6, 0)], GREEN, False)], xmin=-0.5, xmax=1.6, ox=215, xticks=[(1, "1")], **kw)
    g3, X3, Y3 = cplot([([(-0.3, 0), (0, 0), (1, 1), (2, 0), (2.4, 0)], RED, False)], xmin=-0.3, xmax=2.4, ox=440, xticks=[(1, "1"), (2, "2")], yticks=[(1, "1")], **kw)
    o = [g1, g2, g3]
    o.append(ctext(100, 22, "x(t): pulse of width 1", BLUE, 12, italic=False))
    o.append(ctext(315, 22, "h(t): pulse of width 1", GREEN, 12, italic=False))
    o.append(ctext(540, 22, "y(t) = x(t) * h(t): triangle", RED, 12, italic=False))
    o.append(ctext(207, 105, "*", "currentColor", 22, italic=False))
    o.append(ctext(428, 105, "=", "currentColor", 22, italic=False))
    o.append(ctext(330, 205, "flip one pulse, slide it across the other, and add up the overlap: the area grows, peaks, then shrinks", "currentColor", 12, italic=False))
    o.append(ctext(330, 223, "width of the result = sum of the widths; area of the result = product of the areas", "currentColor", 12, italic=False))
    write("ss2-conv", svg(680, 235, "\n".join(o)))


def ss2p():
    o = []
    cx, cy = 170, 150
    o.append(vec(cx - 140, cy, cx + 140, cy, "currentColor", 1.3, head=8))
    o.append(vec(cx, cy + 110, cx, cy - 115, "currentColor", 1.3, head=8))
    o.append(ctext(cx + 146, cy + 4, "σ", "currentColor", 14, anchor="start"))
    o.append(ctext(cx + 8, cy - 112, "jω", "currentColor", 14, anchor="start"))
    o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" opacity="0.10"/>' % (cx - 140, cy - 110, 140, 220, GREEN))
    o.append(ctext(cx - 70, cy + 128, "stable side", GREEN, 12, italic=False))
    o.append(ctext(cx + 70, cy + 128, "unstable side", RED, 12, italic=False))
    pts = [(-80, 0, GREEN, "decays"), (-60, -60, GREEN, "decaying wobble"), (-60, 60, GREEN, ""), (0, -70, ORANGE, "steady wobble"), (0, 70, ORANGE, ""), (70, 0, RED, "grows")]
    for dx, dy, c, lab in pts:
        x, y = cx + dx, cy + dy
        o.append(line(x - 6, y - 6, x + 6, y + 6, 'stroke="%s" stroke-width="2.4"' % c))
        o.append(line(x - 6, y + 6, x + 6, y - 6, 'stroke="%s" stroke-width="2.4"' % c))
        o.append(ctext(x, y - 12, lab, c, 12, italic=False))
    o.append(ctext(330, 60, "poles of H(s), for a causal system:", "currentColor", 13, anchor="start", italic=False))
    o.append(ctext(330, 86, "all poles in the left half → BIBO stable", GREEN, 13, anchor="start", italic=False))
    o.append(ctext(330, 110, "simple poles on the jω axis → marginal", ORANGE, 13, anchor="start", italic=False))
    o.append(ctext(330, 128, "(a bounded input at that frequency", ORANGE, 12, anchor="start", italic=False))
    o.append(ctext(330, 144, "gives an unbounded output)", ORANGE, 12, anchor="start", italic=False))
    o.append(ctext(330, 170, "any pole in the right half → unstable", RED, 13, anchor="start", italic=False))
    o.append(ctext(330, 200, "complex poles always come in mirror pairs", "currentColor", 12, anchor="start", italic=False))
    write("ss2-poles", svg(640, 292, "\n".join(o)))


# ---------------------------------------------------------------------------
# New concept figures (Dec 2026 rewrite). They use the shared figkit helpers.
# ---------------------------------------------------------------------------
import figkit as fk  # noqa: E402
from bdkit import Diagram  # noqa: E402
from svgkit import arrow_head as _ah  # noqa: E402

GRAY = "#8a8f98"
TEAL = "#0f9d9a"
CC = "currentColor"


def ax(ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel="t", ylabel="", origin=True):
    """Axes with the plotting box (ox, oy, w, h). Returns X, Y, parts. The y axis sits at x = 0 if in range."""
    def X(x):
        return ox + (x - xmin) / (xmax - xmin) * w

    def Y(y):
        return oy + (ymax - y) / (ymax - ymin) * h
    yb = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    xl = X(0) if xmin <= 0 <= xmax else X(xmin)
    p = [fk.cline(X(xmin), yb, X(xmax) + 10, yb, CC, 1.2), _ah(X(xmax) + 12, yb, "right"),
         fk.cline(xl, Y(ymin), xl, Y(ymax) - 8, CC, 1.2), _ah(xl, Y(ymax) - 10, "up")]
    if xlabel:
        p.append(fk.ctext(X(xmax) + 16, yb, xlabel, CC, 13, anchor="start", italic=True))
    if ylabel:
        p.append(fk.ctext(xl + 7, Y(ymax) - 8, ylabel, CC, 13, anchor="start", italic=True))
    if origin:
        p.append(fk.ctext(xl - 7, yb + 11, "0", CC, 12))
    return X, Y, p


def xt(X, Y, v, lab, y0=0.0, size=12, color=CC):
    return (fk.cline(X(v), Y(y0) - 3, X(v), Y(y0) + 3, CC, 1.2) +
            fk.ctext(X(v), Y(y0) + 13, lab, color, size))


def yt(X, Y, v, lab, x0=0.0, size=12):
    return fk.cline(X(x0) - 3, Y(v), X(x0) + 3, Y(v), CC, 1.2) + fk.ctext(X(x0) - 6, Y(v), lab, CC, size, anchor="end")


def crv(f, a, b, X, Y, color=CC, width=2.2, dash=None, n=160):
    return fk.poly(fk.curve(f, a, b, X, Y, n), color, width, dash)


def area(f, a, b, X, Y, color, op=0.25, n=120):
    pts = [(X(a), Y(0))] + fk.curve(f, a, b, X, Y, n) + [(X(b), Y(0))]
    return fk.polygon(pts, color, color, op, 0.6)


def stem(X, Y, n, v, color=CC, r=3.6, hollow=False, base=0.0):
    out = fk.cline(X(n), Y(base), X(n), Y(v), color, 2.0)
    if hollow:
        return out + fk.circle(X(n), Y(v), r, color, None, 0, 1.8)
    return out + fk.dot(X(n), Y(v), r, color)


def imp(X, Y, x, hgt, color=CC, lab=None, width=2.2):
    tip = Y(hgt)
    out = [fk.cline(X(x), Y(0), X(x), tip + 8, color, width),
           f'<polygon points="{X(x):.1f},{tip:.1f} {X(x) - 5:.1f},{tip + 10:.1f} {X(x) + 5:.1f},{tip + 10:.1f}" fill="{color}"/>']
    if lab:
        out.append(fk.ctext(X(x) + 8, tip + 4, lab, color, 12, anchor="start"))
    return "".join(out)


def T(x, y, s, color=CC, size=12, anchor="middle", italic=False, weight=None):
    return fk.ctext(x, y, s, color, size, anchor=anchor, italic=italic, weight=weight)


# ---------------- lesson 1 ----------------

def f_impulse_response():
    o = []
    X, Y, p = ax(30, 40, 150, 100, -0.6, 2.0, -0.3, 1.3, "t", "x(t) = δ(t)")
    o += p
    o.append(imp(X, Y, 0, 1.1, BLUE, "(1)"))
    o.append(T(105, 168, "input: one kick, area 1", BLUE))
    o.append(fk.vec(205, 95, 262, 95, CC, 1.6))
    o.append(fk.tbox(268, 68, 392, 122, ["LTI system", "at rest"], CC, None, 13, "bold"))
    o.append(fk.vec(398, 95, 455, 95, CC, 1.6))
    X, Y, p = ax(475, 40, 220, 100, -0.3, 6.0, -1.0, 1.2, "t", "y(t) = h(t)")
    o += p
    o.append(crv(lambda t: math.exp(-0.55 * t) * math.cos(4.2 * t), 0, 6.0, X, Y, RED, 2.2))
    o.append(fk.cline(X(-0.3), Y(0), X(0), Y(0), RED, 2.2))
    o.append(T(585, 168, "output: the impulse response (the ring)", RED))
    write("ss2-impulse-response", svg(740, 182, "\n".join(o)))


def f_dt_superpose():
    o = []
    cols = [BLUE, GREEN, ORANGE]
    xs = [2, 1, 3]
    hh = [1, 0.5, 0.25]
    # row 1: input and h
    X, Y, p = ax(40, 28, 210, 80, -0.8, 5.5, 0, 3.4, "n", "x[n]")
    o += p
    for k in range(3):
        o.append(stem(X, Y, k, xs[k], cols[k]))
        o.append(T(X(k) + 9, Y(xs[k]) - 4, str(xs[k]), cols[k], 12, "start"))
    for k in range(1, 6):
        o.append(xt(X, Y, k, str(k)))
    o.append(T(380, 50, "each sample is one kick:", CC, 13, "start"))
    o.append(T(380, 72, "2δ[n]  +  1δ[n − 1]  +  3δ[n − 2]", CC, 13, "start", True))
    X, Y, p = ax(620, 28, 120, 80, -0.8, 3.5, 0, 1.3, "n", "h[n]")
    o += p
    for k in range(3):
        o.append(stem(X, Y, k, hh[k], CC))
    for k in range(1, 4):
        o.append(xt(X, Y, k, str(k)))
    o.append(T(608, 100, "h = 1, 0.5, 0.25", CC, 12, "end"))
    # row 2: three copies
    labels = ["2·h[n]", "1·h[n − 1]", "3·h[n − 2]"]
    for j in range(3):
        X, Y, p = ax(40 + 255 * j, 160, 200, 80, -0.8, 5.5, 0, 3.4, "n", labels[j])
        o += p
        for m in range(3):
            o.append(stem(X, Y, j + m, xs[j] * hh[m], cols[j]))
        for k in range(1, 6):
            o.append(xt(X, Y, k, str(k)))
    # row 3: the sum, stacked
    X, Y, p = ax(220, 300, 300, 100, -0.8, 5.5, 0, 4.5, "n", "y[n] = sum of the three copies")
    o += p
    tot = [0.0] * 6
    for j in range(3):
        for m in range(3):
            n = j + m
            v = xs[j] * hh[m]
            o.append(fk.cline(X(n), Y(tot[n]), X(n), Y(tot[n] + v), cols[j], 5.0))
            tot[n] += v
    for n in range(5):
        o.append(fk.dot(X(n), Y(tot[n]), 3.6, CC))
        o.append(T(X(n) + 9, Y(tot[n]) - 5, f"{tot[n]:g}", CC, 12, "start"))
    for k in range(1, 6):
        o.append(xt(X, Y, k, str(k)))
    o.append(T(580, 345, "colours show which kick", CC, 12, "start"))
    o.append(T(580, 361, "each part of y came from", CC, 12, "start"))
    write("ss2-dt-superpose", svg(780, 430, "\n".join(o)))


def f_step_running_area():
    o = []
    X, Y, p = ax(40, 30, 240, 120, -0.5, 4.0, 0, 1.25, "t", "h(t) = e^(−t) u(t)")
    o += p
    o.append(area(lambda t: math.exp(-t), 0, 1, X, Y, BLUE, 0.25))
    o.append(crv(lambda t: math.exp(-t), 0, 4, X, Y, BLUE))
    o.append(fk.cline(X(-0.5), Y(0), X(0), Y(0), BLUE, 2.2))
    o.append(xt(X, Y, 1, "1"))
    o.append(yt(X, Y, 1, "1"))
    o.append(T(X(1.1), Y(0.55), "shaded area = 0.63", BLUE, 12, "start"))
    o.append(T(X(1.1), Y(0.42), "(water let in up to t = 1)", BLUE, 12, "start"))
    X, Y, p = ax(400, 30, 240, 120, -0.5, 4.0, 0, 1.25, "t", "s(t) = 1 − e^(−t)")
    o += p
    o.append(fk.cline(X(0), Y(1), X(4), Y(1), GRAY, 1.0, "4 3"))
    o.append(crv(lambda t: 1 - math.exp(-t), 0, 4, X, Y, GREEN))
    o.append(fk.cline(X(-0.5), Y(0), X(0), Y(0), GREEN, 2.2))
    o.append(fk.cline(X(1), Y(0), X(1), Y(0.632), GRAY, 1.0, "4 3"))
    o.append(fk.dot(X(1), Y(0.632), 4, GREEN))
    o.append(T(X(1.12), Y(0.56), "s(1) = 0.63", GREEN, 12, "start"))
    o.append(xt(X, Y, 1, "1"))
    o.append(yt(X, Y, 1, "1"))
    o.append(T(340, 190, "the step response is the running area of the impulse response (level of a tank fed at the rate h)", CC, 12))
    write("ss2-step-running-area", svg(700, 205, "\n".join(o)))


def f_two_kicks():
    o = []
    X, Y, p = ax(40, 30, 230, 110, -0.5, 4.5, 0, 2.4, "t", "h(t)")
    o += p
    o.append(imp(X, Y, 1, 1.4, BLUE, "(1)"))
    o.append(imp(X, Y, 3, 1.4, BLUE, "(1)"))
    for v in (1, 2, 3, 4):
        o.append(xt(X, Y, v, str(v)))
    X, Y, p = ax(380, 30, 230, 110, -0.5, 4.5, 0, 2.4, "t", "s(t) = u(t − 1) + u(t − 3)")
    o += p
    o.append(fk.poly([(X(-0.5), Y(0)), (X(1), Y(0)), (X(1), Y(1)), (X(3), Y(1)), (X(3), Y(2)), (X(4.5), Y(2))], GREEN, 2.4))
    o.append(fk.cline(X(2), Y(0), X(2), Y(1), RED, 1.2, "4 3"))
    o.append(fk.dot(X(2), Y(1), 4.2, RED))
    o.append(T(X(2), Y(1) - 14, "s(2) = 1", RED, 12))
    for v in (1, 2, 3, 4):
        o.append(xt(X, Y, v, str(v)))
    o.append(yt(X, Y, 1, "1"))
    o.append(yt(X, Y, 2, "2"))
    o.append(T(325, 182, "each kick of h adds a step of height 1 to s; by t = 2 only the first kick has arrived", CC, 12))
    write("ss2-two-kicks-staircase", svg(670, 196, "\n".join(o)))


# ---------------- lesson 2 ----------------

def f_staircase():
    o = []
    xf = lambda t: 0.35 + 1.1 * math.sin(math.pi * t / 3.4)
    X, Y, p = ax(40, 30, 300, 130, -0.3, 3.6, 0, 1.95, "τ", "x(τ)")
    o += p
    d = 0.2
    k0 = 5
    for k in range(17):
        a = k * d
        v = xf(a)
        col = RED if k == k0 else BLUE
        op = 0.45 if k == k0 else 0.12
        o.append(fk.rbox(X(a), Y(v), X(a + d), Y(0), col, col, op, 0, None, 1.0 if k != k0 else 1.8))
    o.append(crv(xf, 0, 3.4, X, Y, BLUE, 2.0))
    o.append(fk.vec(X(1.1), Y(1.75), X(1.1), Y(xf(1.0)) - 4, RED, 1.4, head=7))
    o.append(T(X(0.95), Y(1.82), "one strip: width Δ, height x(kΔ)", RED, 12, "start"))
    o.append(xt(X, Y, 1.0, "kΔ", color=RED))
    o.append(fk.vec(352, 95, 402, 95, CC, 1.6))
    o.append(T(377, 80, "acts like", CC, 12))
    o.append(T(377, 112, "x(kΔ)Δ·δ(τ − kΔ)", CC, 11))
    X, Y, p = ax(440, 30, 260, 130, -0.3, 4.6, 0, 1.6, "t", "its response")
    o += p
    for kk in (0.4, 1.6, 2.2):
        a = kk
        o.append(crv(lambda t, a=a: 0.55 * xf(a) * math.exp(-1.3 * (t - a)), a, 4.6, X, Y, GRAY, 1.2, "4 3"))
        o.append(fk.cline(X(a), Y(0), X(a), Y(0.55 * xf(a)), GRAY, 1.2, "4 3"))
    a = 1.0
    o.append(crv(lambda t: 0.55 * xf(a) * math.exp(-1.3 * (t - a)), a, 4.6, X, Y, RED, 2.4))
    o.append(fk.cline(X(a), Y(0), X(a), Y(0.55 * xf(a)), RED, 2.4))
    o.append(xt(X, Y, 1.0, "kΔ", color=RED))
    o.append(T(X(1.25), Y(1.0), "x(kΔ)Δ · h(t − kΔ)", RED, 12, "start"))
    o.append(T(X(1.25), Y(1.25), "copy of h, started at kΔ", RED, 12, "start"))
    o.append(T(370, 200, "every strip starts its own copy (grey); the output is the sum of all copies. Let Δ → 0: the sum becomes an integral", CC, 12))
    write("ss2-staircase", svg(760, 214, "\n".join(o)))


def f_flip_slide_ct():
    o = []
    ts = [-0.5, 0.5, 1.0, 1.5, 2.5]
    for j, t in enumerate(ts):
        ox = 20 + 152 * j
        X, Y, p = ax(ox, 40, 118, 80, -2.0, 3.0, 0, 1.5, "τ", "", origin=False)
        o += p
        o.append(fk.poly([(X(-2), Y(0)), (X(0), Y(0)), (X(0), Y(1)), (X(1), Y(1)), (X(1), Y(0)), (X(3), Y(0))], BLUE, 2.2))
        a, b = t - 1, t
        o.append(fk.poly([(X(max(a, -2)), Y(1)), (X(min(b, 3)), Y(1))], GREEN, 2.2, "5 3"))
        for e in (a, b):
            if -2 <= e <= 3:
                o.append(fk.cline(X(e), Y(0), X(e), Y(1), GREEN, 2.0, "5 3"))
        lo, hi = max(a, 0), min(b, 1)
        ov = max(0.0, hi - lo)
        if ov > 0:
            o.append(fk.rbox(X(lo), Y(1), X(hi), Y(0), PURPLE, PURPLE, 0.35, 0, None, 0.6))
        o.append(xt(X, Y, 0, "0"))
        o.append(xt(X, Y, 1, "1"))
        o.append(T(ox + 60, 22, f"t = {t:g}".replace("-", "−"), CC, 13, weight="bold"))
        o.append(T(ox + 60, 150, f"overlap area = {ov:g}", PURPLE, 12))
    o.append(T(20, 178, "blue: x(τ), a pulse on 0 to 1.   green dashed: h(t − τ), the flipped pulse, now on t − 1 to t.   purple: the overlap", CC, 12, "start"))
    X, Y, p = ax(200, 210, 330, 95, -1.0, 3.2, 0, 1.25, "t", "y(t) = x(t) * h(t)")
    o += p
    o.append(fk.poly([(X(-1), Y(0)), (X(0), Y(0)), (X(1), Y(1)), (X(2), Y(0)), (X(3.2), Y(0))], RED, 2.4))
    for t in ts:
        v = max(0.0, 1 - abs(t - 1)) if 0 <= t <= 2 else 0.0
        o.append(fk.dot(X(t), Y(v), 4.2, PURPLE))
    for v in (1, 2):
        o.append(xt(X, Y, v, str(v)))
    o.append(yt(X, Y, 1, "1"))
    o.append(T(565, 245, "each frame gives one point", CC, 12, "start"))
    o.append(T(565, 262, "of y(t): the triangle", CC, 12, "start"))
    o.append(T(565, 279, "first touch at t = 0 + 0,", CC, 12, "start"))
    o.append(T(565, 296, "last touch at t = 1 + 1", CC, 12, "start"))
    write("ss2-flip-slide-ct", svg(780, 340, "\n".join(o)))


def f_flip_exp():
    o = []
    t = 1.2
    X, Y, p = ax(50, 30, 420, 140, -1.5, 3.5, 0, 1.25, "τ", "")
    o += p
    o.append(area(lambda s: math.exp(-s) * math.exp(-2 * (t - s)), 0, t, X, Y, PURPLE, 0.35))
    o.append(crv(lambda s: math.exp(-s), 0, 3.5, X, Y, BLUE))
    o.append(fk.cline(X(-1.5), Y(0), X(0), Y(0), BLUE, 2.2))
    o.append(crv(lambda s: math.exp(-2 * (t - s)), -1.5, t, X, Y, GREEN, 2.2, "6 4"))
    o.append(fk.cline(X(t), Y(1), X(t), Y(0), GREEN, 1.6, "6 4"))
    o.append(xt(X, Y, t, "t", color=GREEN))
    o.append(yt(X, Y, 1, "1"))
    o.append(T(X(1.7), Y(0.30), "x(τ) = e^(−τ) u(τ)", BLUE, 12, "start"))
    o.append(T(X(-0.1), Y(0.80), "h(t − τ) =", GREEN, 12, "end"))
    o.append(T(X(-0.1), Y(0.68), "e^(−2(t − τ))", GREEN, 12, "end"))
    o.append(T(X(-0.1), Y(0.56), "zero for τ > t", GREEN, 12, "end"))
    o.append(T(X(0.12), Y(1.17), "product non-zero only on 0 < τ < t", PURPLE, 12, "start"))
    o.append(T(270, 205, "the shaded area is z(t); its limits 0 and t come straight from the picture", CC, 12))
    write("ss2-flip-exp", svg(540, 218, "\n".join(o)))


def f_moving_window():
    o = []
    X, Y, p = ax(40, 30, 460, 190, -0.6, 5.0, -2.3, 3.4, "τ", "y(τ)")
    o += p
    yf = lambda s: s - 2
    # good window 3..4
    o.append(fk.rbox(X(3), Y(2.35), X(4), Y(-2.1), GREEN, None, 0, 0, "5 3", 1.4))
    o.append(area(yf, 3, 4, X, Y, GREEN, 0.35))
    # poor window 1..2
    o.append(fk.rbox(X(1), Y(2.35), X(2), Y(-2.1), RED, None, 0, 0, "5 3", 1.4))
    o.append(area(yf, 1, 2, X, Y, RED, 0.3))
    o.append(fk.poly([(X(-0.6), Y(0)), (X(0), Y(0)), (X(0), Y(-2)), (X(4), Y(2)), (X(4), Y(0)), (X(5), Y(0))], BLUE, 2.2))
    for v in (1, 2, 3, 4):
        o.append(xt(X, Y, v, str(v)))
    o.append(yt(X, Y, 2, "2"))
    o.append(yt(X, Y, -2, "−2"))
    o.append(T(X(3.5), Y(3.1), "window at t = 3.5", GREEN, 12))
    o.append(T(X(3.5), Y(2.7), "area +1.5 (largest)", GREEN, 12))
    o.append(T(X(1.5), Y(3.1), "window at t = 1.5", RED, 12))
    o.append(T(X(1.5), Y(2.7), "area −0.5", RED, 12))
    o.append(T(270, 252, "z(t) = area of y inside a window of width 1 centred at t", CC, 12))
    write("ss2-moving-window", svg(560, 266, "\n".join(o)))


def f_flip_slide_dt():
    o = []
    xs = {0: 1, 1: 2, 2: 3}
    ys = [1, 3, 5, 3]
    for n in range(4):
        ox = 25 + 190 * n
        X, Y, p = ax(ox, 40, 150, 90, -2.5, 4.5, 0, 3.4, "k", "", origin=False)
        o += p
        for k, v in xs.items():
            o.append(stem(X, Y, k, v, BLUE))
        for k in (n - 1, n):
            o.append(stem(X, Y, k + 0.22, 1, GREEN, 3.4, True))
        for k in (-2, -1, 0, 1, 2, 3, 4):
            o.append(xt(X, Y, k, str(k).replace("-", "−"), size=11))
        terms = " + ".join(f"{xs[k]}·1" for k in (n - 1, n) if k in xs)
        o.append(T(ox + 80, 22, f"n = {n}", CC, 13, weight="bold"))
        o.append(T(ox + 80, 160, f"y[{n}] = {terms} = {ys[n]}", PURPLE, 12))
    o.append(T(25, 188, "blue: x[k] = 1, 2, 3.   green rings: flipped h, h[n − k], two stems of height 1 at k = n − 1 and k = n (drawn a little to the right)", CC, 12, "start"))
    X, Y, p = ax(250, 220, 250, 95, -1.5, 5.0, 0, 5.8, "n", "y[n]")
    o += p
    for n, v in enumerate(ys):
        o.append(stem(X, Y, n, v, RED))
        o.append(T(X(n) + 9, Y(v) - 4, str(v), RED, 12, "start"))
    for k in range(1, 5):
        o.append(xt(X, Y, k, str(k)))
    o.append(T(540, 255, "y = 1, 3, 5, 3", RED, 13, "start"))
    o.append(T(540, 274, "same digits as 123 × 11 = 1353", CC, 12, "start"))
    o.append(T(540, 292, "length 3 + 2 − 1 = 4", CC, 12, "start"))
    write("ss2-flip-slide-dt", svg(790, 345, "\n".join(o)))


def f_cascade_parallel():
    d = Diagram(720, 250)
    d.text(20, 22, "Cascade (one after the other)", "start", 13, False)
    d.wire([(30, 65), (80, 65)])
    d.text(30, 50, "x(t)", "start")
    a = d.block(125, 65, "h₁(t)", 80)
    d.wire([a["r"], (205, 65)])
    b = d.block(250, 65, "h₂(t)", 80)
    d.wire([b["r"], (330, 65)])
    d.text(320, 50, "y(t)", "end")
    d.text(370, 65, "=", "middle", 20, False)
    d.wire([(400, 65), (450, 65)])
    c = d.block(520, 65, "h₁(t) * h₂(t)", 130)
    d.wire([c["r"], (640, 65)])
    d.text(520, 98, "transfer functions multiply: H₁(s)·H₂(s)", "middle", 12, False)
    d.text(20, 135, "Parallel (side by side, outputs added)", "start", 13, False)
    d.wire([(30, 195), (90, 195)], arrow=False)
    d.text(30, 180, "x(t)", "start")
    d.dot(90, 195)
    d.wire([(90, 195), (90, 165), (135, 165)])
    d.wire([(90, 195), (90, 225), (135, 225)])
    p1 = d.block(175, 165, "h₁(t)", 80)
    p2 = d.block(175, 225, "h₂(t)", 80)
    s = d.sum(270, 195, {"t": "+", "b": "+"})
    d.wire([p1["r"], (270, 165), s["t"]])
    d.wire([p2["r"], (270, 225), s["b"]])
    d.wire([s["r"], (330, 195)])
    d.text(320, 180, "y(t)", "end")
    d.text(370, 195, "=", "middle", 20, False)
    d.wire([(400, 195), (450, 195)])
    e = d.block(520, 195, "h₁(t) + h₂(t)", 130)
    d.wire([e["r"], (640, 195)])
    d.text(520, 228, "transfer functions add: H₁(s) + H₂(s)", "middle", 12, False)
    write("ss2-cascade-parallel", d.svg())


# ---------------- lesson 3 ----------------

def f_causal_h():
    o = []
    specs = [("e^(−t) u(t): causal", GREEN, lambda t: math.exp(-t) if t >= 0 else 0.0, True),
             ("e^(−|t|): non-causal", RED, lambda t: math.exp(-abs(t)), False),
             ("1 + e^(−t) u(t): non-causal", RED, lambda t: 1 + (math.exp(-t) if t >= 0 else 0.0), False)]
    for j, (lab, col, f, causal) in enumerate(specs):
        ox = 30 + 240 * j
        X, Y, p = ax(ox, 35, 190, 105, -2.5, 2.5, 0, 2.2, "t", "h(t)")
        o.append(fk.rbox(X(-2.5), Y(2.2), X(0), Y(0), GRAY, GRAY, 0.10, 0, None, 0.1))
        o += p
        o.append(crv(f, -2.5, -0.001, X, Y, col, 2.3))
        o.append(crv(f, 0.0, 2.5, X, Y, col, 2.3))
        if lab.startswith("1 +"):
            o.append(fk.cline(X(0), Y(1), X(0), Y(2), col, 1.4, "3 3"))
        o.append(yt(X, Y, 1, "1"))
        o.append(T(ox + 95, 168, lab, col, 12))
        o.append(T(X(-1.25), Y(2.05), "t < 0", GRAY, 12))
    o.append(T(370, 195, "grey band = before the kick. A causal h is exactly zero there: the bell cannot ring before it is hit", CC, 12))
    write("ss2-causal-h", svg(740, 208, "\n".join(o)))


def f_worst_input():
    o = []
    hf = lambda s: math.exp(-0.35 * s) * math.cos(2.2 * s)
    X, Y, p = ax(60, 25, 460, 70, -0.3, 6.0, -1.1, 1.1, "τ", "h(τ)")
    o += p
    o.append(crv(hf, 0, 6, X, Y, BLUE))
    o.append(T(560, 60, "an impulse response", BLUE, 12, "start"))
    o.append(T(560, 76, "with + and − parts", BLUE, 12, "start"))
    X2, Y2, p = ax(60, 135, 460, 60, -0.3, 6.0, -1.3, 1.3, "τ", "x(t − τ)")
    o += p
    pts = []
    prev = 1 if hf(0) >= 0 else -1
    pts.append((X2(0), Y2(prev)))
    n = 600
    for i in range(1, n + 1):
        tt = 6.0 * i / n
        sg = 1 if hf(tt) >= 0 else -1
        if sg != prev:
            pts.append((X2(tt), Y2(prev)))
            pts.append((X2(tt), Y2(sg)))
            prev = sg
    pts.append((X2(6), Y2(prev)))
    o.append(fk.poly(pts, ORANGE, 2.0))
    o.append(T(560, 160, "chosen input: +1 where h > 0,", ORANGE, 12, "start"))
    o.append(T(560, 176, "−1 where h < 0 (bounded by 1)", ORANGE, 12, "start"))
    X3, Y3, p = ax(60, 240, 460, 55, -0.3, 6.0, 0, 1.1, "τ", "product")
    o += p
    o.append(area(lambda s: abs(hf(s)), 0, 6, X3, Y3, PURPLE, 0.35, 300))
    o.append(crv(lambda s: abs(hf(s)), 0, 6, X3, Y3, PURPLE, 1.8, n=300))
    o.append(T(560, 262, "product = |h(τ)|, never negative:", PURPLE, 12, "start"))
    o.append(T(560, 278, "y(t) = area under |h|", PURPLE, 12, "start"))
    write("ss2-worst-input", svg(770, 318, "\n".join(o)))


def f_abs_area():
    o = []
    X, Y, p = ax(40, 30, 230, 115, -0.5, 4.0, 0, 1.3, "t", "h(t) = e^(−2t) u(t)")
    o += p
    o.append(area(lambda t: math.exp(-2 * t), 0, 4, X, Y, GREEN, 0.3))
    o.append(crv(lambda t: math.exp(-2 * t), 0, 4, X, Y, GREEN))
    o.append(yt(X, Y, 1, "1"))
    o.append(T(X(1.6), Y(0.55), "total area = 0.5", GREEN, 12, "start"))
    o.append(T(X(1.6), Y(0.40), "finite: STABLE", GREEN, 12, "start", weight="bold"))
    X, Y, p = ax(390, 30, 230, 115, -0.5, 4.0, 0, 1.3, "t", "h(t) = u(t)")
    o += p
    o.append(area(lambda t: 1.0, 0, 3.2, X, Y, RED, 0.25))
    o.append(crv(lambda t: 1.0, 0, 4, X, Y, RED))
    o.append(fk.vec(X(3.25), Y(0.5), X(3.95), Y(0.5), RED, 1.6, head=7))
    o.append(xt(X, Y, 3.2, "t"))
    o.append(yt(X, Y, 1, "1"))
    o.append(T(X(1.6), Y(0.58), "area from 0 to t is t", RED, 12))
    o.append(T(X(1.6), Y(0.42), "grows for ever: UNSTABLE", RED, 12, weight="bold"))
    o.append(T(330, 190, "BIBO stable exactly when the total area under |h| is a finite number", CC, 12))
    write("ss2-abs-area", svg(680, 204, "\n".join(o)))


def f_dt_poles():
    o = []
    cx, cy, R = 130, 130, 75
    o.append(fk.cline(cx - 110, cy, cx + 120, cy, CC, 1.2))
    o.append(_ah(cx + 122, cy, "right"))
    o.append(fk.cline(cx, cy + 105, cx, cy - 108, CC, 1.2))
    o.append(_ah(cx, cy - 110, "up"))
    o.append(T(cx + 126, cy + 14, "Re z", CC, 12, "start", True))
    o.append(T(cx + 8, cy - 108, "Im z", CC, 12, "start", True))
    o.append(fk.circle(cx, cy, R, CC, GREEN, 0.10, 1.6))
    o.append(T(cx - 52, cy + 92, "|z| = 1", CC, 12))
    for v, col, lab in ((0.6, GREEN, "0.6"), (1.0, ORANGE, "1"), (1.3, RED, "1.3")):
        x = cx + v * R
        o.append(fk.cline(x - 6, cy - 6, x + 6, cy + 6, col, 2.4))
        o.append(fk.cline(x - 6, cy + 6, x + 6, cy - 6, col, 2.4))
        o.append(T(x + (6 if v == 1.0 else 0), cy + (18 if v == 1.0 else -16), lab, col, 12))
    o.append(T(cx - 30, cy - 40, "inside:", GREEN, 12))
    o.append(T(cx - 30, cy - 25, "stable", GREEN, 12))
    rows = [(0.6, GREEN, "p = 0.6: 0.6^n dies (stable)"), (1.0, ORANGE, "p = 1: 1^n stays (marginal)"),
            (1.3, RED, "p = 1.3: 1.3^n grows (unstable)")]
    for j, (pv, col, lab) in enumerate(rows):
        X, Y, p = ax(320, 20 + 80 * j, 250, 50, -0.5, 7.5, 0, 6.5 if pv > 1.1 else 1.3, "n", "", origin=False)
        o += p
        for n in range(8):
            o.append(stem(X, Y, n, pv ** n, col, 3.0))
        o.append(T(600, 50 + 80 * j, lab, col, 12, "start"))
    write("ss2-dt-poles", svg(800, 262, "\n".join(o)))


# ---------------- lesson 4 ----------------

def f_eigen_shape():
    o = []
    X, Y, p = ax(40, 30, 250, 130, -1.0, 3.0, 0, 4.6, "t", "")
    o += p
    o.append(crv(lambda t: math.exp(0.5 * t), -1, 3, X, Y, BLUE))
    o.append(crv(lambda t: math.exp(0.5 * (t - 1)), -1, 3, X, Y, RED, 2.2, "6 4"))
    o.append(T(X(1.2), Y(4.3), "e^(0.5t)", BLUE, 12, "end"))
    o.append(T(X(2.9), Y(1.0), "delayed by 1", RED, 12, "end"))
    o.append(T(165, 190, "red = 0.61 × blue at every t: same shape", GREEN, 12))
    o.append(T(165, 206, "an exponential IS an eigen-signal of a delay", GREEN, 12))
    X, Y, p = ax(390, 30, 250, 130, -1.0, 3.0, 0, 4.6, "t", "")
    o += p
    o.append(crv(lambda t: t * t, -1, 2.1, X, Y, BLUE))
    o.append(crv(lambda t: (t - 1) ** 2, -1, 3, X, Y, RED, 2.2, "6 4"))
    o.append(T(X(1.65), Y(4.3), "t²", BLUE, 12, "end"))
    o.append(T(X(2.35), Y(0.9), "(t − 1)²", RED, 12, "start"))
    o.append(fk.dot(X(0), Y(1), 4, RED))
    o.append(fk.dot(X(0), Y(0), 4, BLUE))
    o.append(T(515, 190, "at t = 0 blue is 0 but red is 1: no constant fits", RED, 12))
    o.append(T(515, 206, "t² is NOT an eigen-signal of a delay", RED, 12))
    write("ss2-eigen-shape", svg(690, 218, "\n".join(o)))


def f_phasor_rotate():
    o = []
    cx, cy, R = 170, 150, 105
    o.append(fk.cline(cx - 130, cy, cx + 135, cy, CC, 1.2))
    o.append(_ah(cx + 137, cy, "right"))
    o.append(fk.cline(cx, cy + 125, cx, cy - 128, CC, 1.2))
    o.append(_ah(cx, cy - 130, "up"))
    o.append(T(cx + 140, cy + 14, "real", CC, 12, "start"))
    o.append(T(cx + 8, cy - 128, "imaginary", CC, 12, "start"))
    o.append(fk.circle(cx, cy, R, GRAY, None, 0, 1.0, "4 3"))
    a1 = math.radians(60)
    a2 = math.radians(15)
    r2 = 0.707 * R
    x1, y1 = cx + R * math.cos(a1), cy - R * math.sin(a1)
    x2, y2 = cx + r2 * math.cos(a2), cy - r2 * math.sin(a2)
    o.append(fk.vec(cx, cy, x1, y1, BLUE, 2.6))
    o.append(fk.vec(cx, cy, x2, y2, RED, 2.6))
    o.append(T(x1 + 6, y1 - 10, "input e^(jωt)", BLUE, 12, "start"))
    o.append(T(x2 + 8, y2 - 10, "output H·e^(jωt)", RED, 12, "start"))
    # angle arc between them
    pts = [(cx + 45 * math.cos(math.radians(a)), cy - 45 * math.sin(math.radians(a))) for a in range(15, 61, 3)]
    o.append(fk.poly(pts, PURPLE, 1.6))
    o.append(T(cx + 58, cy - 38, "45°", PURPLE, 12, "start"))
    # rotation arrow outside circle
    pts = [(cx + (R + 14) * math.cos(math.radians(a)), cy - (R + 14) * math.sin(math.radians(a))) for a in range(95, 141, 3)]
    o.append(fk.poly(pts, CC, 1.4))
    ex, ey = pts[-1]
    o.append(fk.vec(pts[-3][0], pts[-3][1], ex, ey, CC, 1.4, head=7))
    o.append(T(cx - 92, cy - 112, "both spin at ω", CC, 12))
    # shadows
    o.append(fk.cline(x1, y1, x1, cy, BLUE, 1.1, "4 3"))
    o.append(fk.cline(x2, y2, x2, cy, RED, 1.1, "4 3"))
    o.append(fk.dot(x1, cy, 3.5, BLUE))
    o.append(fk.dot(x2, cy, 3.5, RED))
    tx = 345
    o.append(T(tx, 50, "Multiplying by H(jω): size 0.707, angle −45°", CC, 13, "start", weight="bold"))
    o.append(T(tx, 74, "• the arrow gets shorter (× 0.707)", CC, 12, "start"))
    o.append(T(tx, 92, "• it is turned back by 45°", CC, 12, "start"))
    o.append(T(tx, 110, "• it keeps spinning at the same ω", CC, 12, "start"))
    o.append(T(tx, 140, "So e^(jωt) comes out as a scaled copy", GREEN, 12, "start"))
    o.append(T(tx, 156, "of itself: an eigen-signal.", GREEN, 12, "start"))
    o.append(T(tx, 186, "cos ωt is the arrow's shadow on the real", RED, 12, "start"))
    o.append(T(tx, 202, "axis (dots). The turned arrow's shadow is", RED, 12, "start"))
    o.append(T(tx, 218, "0.707 cos(ωt − 45°): shifted, not just scaled.", RED, 12, "start"))
    write("ss2-phasor-rotate", svg(650, 290, "\n".join(o)))


def f_H_mag_phase():
    o = []
    X, Y, p = ax(70, 30, 400, 110, 0, 6.0, 0, 1.15, "ω", "|H(jω)|", origin=True)
    o += p
    o.append(crv(lambda w: 1 / math.sqrt(1 + w * w), 0, 6, X, Y, BLUE))
    o.append(fk.cline(X(1), Y(0), X(1), Y(0.707), GRAY, 1.0, "4 3"))
    o.append(fk.cline(X(0), Y(0.707), X(1), Y(0.707), GRAY, 1.0, "4 3"))
    o.append(fk.dot(X(1), Y(0.707), 4, BLUE))
    o.append(yt(X, Y, 1, "1"))
    o.append(yt(X, Y, 0.707, "0.707"))
    for v in range(1, 7):
        o.append(xt(X, Y, v, str(v)))
    o.append(T(X(2.4), Y(0.55), "gain falls as ω rises", BLUE, 12, "start"))
    X, Y, p = ax(70, 200, 400, 110, 0, 6.0, -100, 10, "ω", "phase of H(jω)", origin=False)
    o += p
    o.append(crv(lambda w: -math.degrees(math.atan(w)), 0, 6, X, Y, RED))
    o.append(fk.cline(X(0), Y(-90), X(6), Y(-90), GRAY, 1.0, "4 3"))
    o.append(fk.cline(X(1), Y(0), X(1), Y(-45), GRAY, 1.0, "4 3"))
    o.append(fk.cline(X(0), Y(-45), X(1), Y(-45), GRAY, 1.0, "4 3"))
    o.append(fk.dot(X(1), Y(-45), 4, RED))
    o.append(yt(X, Y, -45, "−45°"))
    o.append(yt(X, Y, -90, "−90°"))
    o.append(T(X(2.4), Y(-30), "lag grows towards 90°", RED, 12, "start"))
    o.append(T(270, 345, "H(jω) = 1/(1 + jω): at ω = 1 the gain is 0.707 and the phase is −45°", CC, 12))
    write("ss2-H-mag-phase", svg(540, 358, "\n".join(o)))


def f_sine_in_out():
    o = []
    X, Y, p = ax(40, 30, 520, 160, 0, 4 * math.pi, -2.3, 3.3, "t", "")
    o += p
    o.append(crv(lambda t: 2 * math.cos(t), 0, 4 * math.pi, X, Y, BLUE, 2.2, n=300))
    o.append(crv(lambda t: 1.414 * math.cos(t - math.pi / 4), 0, 4 * math.pi, X, Y, RED, 2.2, n=300))
    a, b = 2 * math.pi, 2 * math.pi + math.pi / 4
    o.append(fk.cline(X(a), Y(2), X(a), Y(-2.2), BLUE, 1.0, "4 3"))
    o.append(fk.cline(X(b), Y(1.414), X(b), Y(-2.2), RED, 1.0, "4 3"))
    o.append(fk.vec(X(a), Y(-2.05), X(b), Y(-2.05), PURPLE, 1.6, head=6))
    o.append(T(X(b) + 6, Y(-2.05), "0.785 s late", PURPLE, 12, "start"))
    o.append(yt(X, Y, 2, "2"))
    o.append(yt(X, Y, 1.414, "1.414"))
    o.append(T(X(0.3), Y(2.95), "input 2 cos t", BLUE, 12, "start"))
    o.append(T(X(4.2), Y(2.95), "output 1.414 cos(t − 45°)", RED, 12, "start"))
    o.append(T(310, 225, "same frequency; amplitude × 0.707; every peak 45° (0.785 s at ω = 1) later", CC, 12))
    write("ss2-sine-in-out", svg(620, 238, "\n".join(o)))


def f_filter_sum():
    o = []
    X, Y, p = ax(60, 30, 460, 150, 0, 12, 0, 1.2, "ω", "size", origin=True)
    o += p
    o.append(crv(lambda w: 1 / math.sqrt(1 + w * w), 0, 12, X, Y, GRAY, 1.6, "6 4"))
    o.append(T(X(3.0), Y(0.56), "gain |H(jω)| = 1/√(1 + ω²)", GRAY, 12, "start"))
    for w, vin, vout in ((0, 1, 1), (1, 1, 0.707), (10, 1, 0.0995)):
        o.append(fk.cline(X(w) - 4, Y(0), X(w) - 4, Y(vin), BLUE, 3.0))
        o.append(fk.cline(X(w) + 4, Y(0), X(w) + 4, Y(vout), RED, 3.0))
    o.append(T(X(1) + 10, Y(0.707), "0.707", RED, 12, "start"))
    o.append(T(X(10) + 10, Y(0.24), "0.0995", RED, 12, "start"))
    for v in (1, 5, 10):
        o.append(xt(X, Y, v, str(v)))
    o.append(yt(X, Y, 1, "1"))
    o.append(T(X(4.8), Y(1.12), "blue: input lines (each of size 1)", BLUE, 12, "end"))
    o.append(T(X(5.6), Y(1.12), "red: output lines", RED, 12, "start"))
    o.append(T(290, 215, "each frequency is multiplied by the gain at its own ω: the line at 10 rad/s almost vanishes", CC, 12))
    write("ss2-filter-sum", svg(590, 228, "\n".join(o)))


FIGS_NEW = {"ss2-impulse-response": f_impulse_response, "ss2-dt-superpose": f_dt_superpose,
            "ss2-step-running-area": f_step_running_area, "ss2-two-kicks-staircase": f_two_kicks,
            "ss2-staircase": f_staircase, "ss2-flip-slide-ct": f_flip_slide_ct, "ss2-flip-exp": f_flip_exp,
            "ss2-moving-window": f_moving_window, "ss2-flip-slide-dt": f_flip_slide_dt,
            "ss2-cascade-parallel": f_cascade_parallel, "ss2-causal-h": f_causal_h, "ss2-worst-input": f_worst_input,
            "ss2-abs-area": f_abs_area, "ss2-dt-poles": f_dt_poles, "ss2-eigen-shape": f_eigen_shape,
            "ss2-phasor-rotate": f_phasor_rotate, "ss2-H-mag-phase": f_H_mag_phase, "ss2-sine-in-out": f_sine_in_out,
            "ss2-filter-sum": f_filter_sum}


FIGS = {"ss2-conv": ss2, "ss2-poles": ss2p}
FIGS.update(FIGS_NEW)


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
