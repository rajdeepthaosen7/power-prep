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


# ---------------------------------------------------------------- new concept figures (ss7-*)
import figkit as fk  # noqa: E402

GRAY = fk.GRAY
TEAL = fk.TEAL


def zplane(cx, cy, ext=95, unit=60, label=True, unit_col="currentColor"):
    """Axes and the dashed unit circle of a small z-plane."""
    o = [fk.cline(cx - ext, cy, cx + ext, cy, width=1.1), arrow_head(cx + ext + 2, cy, "right"),
         fk.cline(cx, cy + ext, cx, cy - ext, width=1.1), arrow_head(cx, cy - ext - 2, "up"),
         fk.circle(cx, cy, unit, unit_col, dash="5 4", width=1.3)]
    if label:
        o.append(fk.note(cx + ext - 4, cy + 13, "Re", 11, anchor="end", italic=True))
        o.append(fk.note(cx + 6, cy - ext + 4, "Im", 11, anchor="start", italic=True))
    return o


def xmark(x, y, col=RED, s=6):
    return (fk.cline(x - s, y - s, x + s, y + s, col, 2.4) + fk.cline(x - s, y + s, x + s, y - s, col, 2.4))


def omark(x, y, col=BLUE, r=5.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{col}" stroke-width="2.2" fill="none"/>'


def shade_out(cx, cy, r, ext, col):
    return (f'<path d="M{cx - ext:.1f} {cy - ext:.1f} h{2 * ext:.1f} v{2 * ext:.1f} h{-2 * ext:.1f} Z '
            f'M{cx - r:.1f} {cy:.1f} a{r:.1f} {r:.1f} 0 1 0 {2 * r:.1f} 0 a{r:.1f} {r:.1f} 0 1 0 {-2 * r:.1f} 0 Z" '
            f'fill="{col}" fill-rule="evenodd" opacity="0.16"/>')


def shade_in(cx, cy, r, col):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" opacity="0.16" stroke="none"/>'


def shade_ring(cx, cy, r1, r2, col):
    return (f'<path d="M{cx - r2:.1f} {cy:.1f} a{r2:.1f} {r2:.1f} 0 1 0 {2 * r2:.1f} 0 a{r2:.1f} {r2:.1f} 0 1 0 {-2 * r2:.1f} 0 Z '
            f'M{cx - r1:.1f} {cy:.1f} a{r1:.1f} {r1:.1f} 0 1 0 {2 * r1:.1f} 0 a{r1:.1f} {r1:.1f} 0 1 0 {-2 * r1:.1f} 0 Z" '
            f'fill="{col}" fill-rule="evenodd" opacity="0.16"/>')


def stems_panel(vals, ox, oy, w, h, ymin, ymax, ylabel, xmin=0.0, xmax=None, col=None, ticks=(), tick_above=False):
    """A stem plot (discrete-time signal) with a full n-axis. vals: [(n, value)]."""
    col = col or "currentColor"
    xmax = xmax if xmax is not None else max(n for n, _ in vals) + 0.6
    L, R, T, B = 14, 26, 20, 22
    pw, ph = w - L - R, h - T - B

    def X(x):
        return ox + L + (x - xmin) / (xmax - xmin) * pw

    def Y(y):
        return oy + T + (ymax - y) / (ymax - ymin) * ph
    y0 = Y(0)
    xa = X(0) if xmin <= 0 <= xmax else X(xmin)
    o = [fk.cline(X(xmin), y0, X(xmax) + 10, y0, width=1.2), arrow_head(X(xmax) + 12, y0, "right"),
         fk.cline(xa, Y(ymin), xa, Y(ymax) - 8, width=1.2), arrow_head(xa, Y(ymax) - 10, "up"),
         fk.note(X(xmax) + 16, y0, "n", 13, anchor="start", italic=True)]
    if ylabel:
        o.append(fk.note(xa + 6, Y(ymax) - 8, ylabel, 13, anchor="start", italic=True))
    for v, lab in ticks:
        o.append(fk.cline(X(v), y0 - 3, X(v), y0 + 3, width=1.2))
        o.append(fk.note(X(v), y0 + (-11 if tick_above else 13), lab, 12))
    for n, v in vals:
        if abs(v) > 1e-9:
            o.append(fk.cline(X(n), y0, X(n), Y(v), col, 1.6))
        o.append(fk.dot(X(n), Y(v), 3.6, col))
    return "\n".join(o)


def f_taming():
    o = []
    a = [(n, 1.2 ** n) for n in range(9)]
    b = [(n, 1.5 ** -n) for n in range(9)]
    c = [(n, 0.8 ** n) for n in range(9)]
    o.append(stems_panel(a, 0, 20, 240, 170, 0, 4.6, "x[n] = (1.2)^n", col=RED, ticks=[(0, "0"), (4, "4"), (8, "8")]))
    o.append(stems_panel(b, 255, 20, 240, 170, 0, 1.25, "weight r^(-n), r = 1.5", col=PURPLE,
                         ticks=[(0, "0"), (4, "4"), (8, "8")]))
    o.append(stems_panel(c, 510, 20, 240, 170, 0, 1.25, "x[n] r^(-n) = (0.8)^n", col=GREEN,
                         ticks=[(0, "0"), (4, "4"), (8, "8")]))
    o.append(fk.note(250, 105, "×", 22))
    o.append(fk.note(505, 105, "=", 22))
    o.append(fk.note(130, 212, "grows: its sum blows up", 12, color=RED))
    o.append(fk.note(385, 212, "taming weight: shrinks fast", 12, color=PURPLE))
    o.append(fk.note(640, 212, "decays: sum = 1/(1 − 0.8) = 5", 12, color=GREEN))
    write("ss7-taming", svg(770, 228, "\n".join(o)))


def f_zplane():
    o = []
    cx, cy, U = 250, 185, 95
    o += zplane(cx, cy, ext=150, unit=U, unit_col=GREEN, label=False)
    o.append(fk.note(cx + 150, cy - 12, "Re", 11, anchor="end", italic=True))
    o.append(fk.note(cx + 6, cy - 146, "Im", 11, anchor="start", italic=True))
    o.append(fk.circle(cx, cy, U, GREEN, width=2.2))
    ang = math.radians(48)
    r = 1.45 * U
    px, py = cx + r * math.cos(ang), cy - r * math.sin(ang)
    o.append(fk.vec(cx, cy, px, py, BLUE, 2.2))
    o.append(fk.dot(px, py, 4.5, BLUE))
    o.append(fk.note(px + 8, py - 8, "z = r e^(jω)", 13, anchor="start", color=BLUE, italic=True))
    o.append(fk.note(cx + 0.45 * r * math.cos(ang) - 12, cy - 0.45 * r * math.sin(ang) - 8, "r", 14, color=BLUE,
                     italic=True))
    o.append(fk.path(f"M{cx + 32:.1f} {cy:.1f} A32 32 0 0 0 {cx + 32 * math.cos(ang):.1f} {cy - 32 * math.sin(ang):.1f}",
                     ORANGE, 1.8))
    o.append(fk.note(cx + 44, cy - 15, "ω", 13, color=ORANGE, italic=True))
    for (x, y, lab, anc, dx, dy) in [(U, 0, "z = 1: ω = 0 (DC)", "start", 6, 16),
                                      (-U, 0, "z = −1: ω = π (fastest)", "end", -6, 16),
                                      (0, U, "z = j: ω = π/2", "start", 8, -4)]:
        o.append(fk.dot(cx + x, cy - y, 4, GREEN))
        o.append(fk.note(cx + x + dx, cy - y + dy, lab, 11, anchor=anc))
    o.append(fk.note(cx - 40, cy + 45, "inside: r < 1", 11, color=GRAY))
    o.append(fk.note(cx - 108, cy + 128, "outside: r > 1", 11, color=GRAY))
    o.append(fk.note(cx + 80, cy + 96, "unit circle r = 1", 12, anchor="start", color=GREEN))
    tx = 455
    o.append(fk.lines(tx, 80, ["r = |z|: distance from the centre", "(how fast the weight r^(-n) shrinks)",
                               "", "ω: the angle, in radians per sample", "(the frequency of the wave)", "",
                               "on the unit circle (r = 1):", "X(z) becomes the DTFT X(e^(jω))"], 12,
                      anchor="start", gap=17))
    write("ss7-z-plane", svg(760, 350, "\n".join(o)))


def f_same_formula():
    o = []
    a = 0.8
    right = [(n, (a ** n if n >= 0 else 0.0)) for n in range(-4, 7)]
    left = [(n, (-(a ** n) if n <= -1 else 0.0)) for n in range(-5, 5)]
    o.append(stems_panel(right, 10, 10, 330, 150, -0.2, 1.25, "a^n u[n]", xmin=-4.5, xmax=6.6, col=GREEN,
                         ticks=[(-4, "−4"), (0, "0"), (4, "4")]))
    o.append(stems_panel(left, 370, 10, 330, 150, -2.6, 0.6, "−a^n u[−n−1]", xmin=-5.5, xmax=4.6, col=PURPLE,
                         ticks=[(-4, "−4"), (0, "0"), (4, "4")]))
    o.append(fk.note(175, 172, "right-sided: starts at n = 0, runs to +∞", 12, color=GREEN))
    o.append(fk.note(535, 172, "left-sided: lives at n ≤ −1, runs to −∞", 12, color=PURPLE))
    U, P = 62, 50
    for cx, mode, col, lab in [(175, "out", GREEN, "ROC |z| > 0.8 (outside the pole)"),
                               (535, "in", PURPLE, "ROC |z| < 0.8 (inside the pole)")]:
        cy = 318
        if mode == "out":
            o.append(shade_out(cx, cy, P, 90, col))
        else:
            o.append(shade_in(cx, cy, P, col))
        o += zplane(cx, cy, ext=90, unit=U)
        o.append(fk.circle(cx, cy, P, col, width=1.6))
        o.append(xmark(cx + P, cy, col))
        o.append(omark(cx, cy, col))
        o.append(fk.note(cx + P - 8, cy - 13, "0.8", 11, anchor="end"))
        o.append(fk.note(cx, cy + 104, lab, 12, color=col))
    o.append(fk.note(355, 197, "both have the same X(z) = z / (z − 0.8)", 13, weight="bold"))
    o.append(fk.note(355, 214, "(a = 0.8; dashed circle = unit circle; x = pole, o = zero)", 11))
    write("ss7-same-formula", svg(720, 440, "\n".join(o)))


def f_cos_poles():
    o = []
    w0 = math.pi / 3
    vals = [(n, math.cos(w0 * n)) for n in range(13)]
    o.append(stems_panel(vals, 0, 20, 380, 190, -1.25, 1.25, "cos(πn/3) u[n]", col=BLUE,
                         ticks=[(0, "0"), (6, "6"), (12, "12")]))
    o.append(fk.note(190, 222, "repeats every 6 samples; never dies out", 12))
    cx, cy, U = 560, 120, 80
    o += zplane(cx, cy, ext=105, unit=U)
    for s in (1, -1):
        px, py = cx + U * math.cos(w0), cy - s * U * math.sin(w0)
        o.append(xmark(px, py, RED))
    o.append(fk.note(cx + U * math.cos(w0) + 10, cy - U * math.sin(w0) - 8, "pole e^(jπ/3)", 11, anchor="start",
                     color=RED))
    o.append(fk.note(cx + U * math.cos(w0) + 10, cy + U * math.sin(w0) + 10, "pole e^(−jπ/3)", 11, anchor="start",
                     color=RED))
    o.append(omark(cx, cy, BLUE))
    o.append(omark(cx + 0.5 * U, cy, BLUE))
    o.append(fk.note(cx - 8, cy + 16, "zero 0", 11, anchor="end", color=BLUE))
    o.append(fk.note(cx + 0.5 * U, cy + 18, "zero 0.5", 11, color=BLUE))
    o.append(fk.note(cx, cy + 118, "poles ON the unit circle, at angle ±ω₀", 12))
    write("ss7-cos-poles", svg(700, 250, "\n".join(o)))


def f_shift():
    o = []
    x = [(0, 1), (1, 2), (2, 1)]
    y = [(2, 1), (3, 2), (4, 1)]
    tk = [(0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")]
    o.append(stems_panel(x, 0, 20, 300, 150, 0, 2.4, "x[n]", xmin=-0.5, xmax=5.6, col=BLUE, ticks=tk))
    o.append(stems_panel(y, 390, 20, 300, 150, 0, 2.4, "y[n] = x[n − 2]", xmin=-0.5, xmax=5.6, col=GREEN, ticks=tk))
    o.append(fk.vec(305, 95, 380, 95, ORANGE, 2.2))
    o.append(fk.note(342, 80, "delay 2", 12, color=ORANGE))
    o.append(fk.note(150, 192, "X(z) = 1 + 2z⁻¹ + z⁻²", 13, color=BLUE))
    o.append(fk.note(540, 192, "Y(z) = z⁻² + 2z⁻³ + z⁻⁴ = z⁻² X(z)", 13, color=GREEN))
    o.append(fk.note(345, 218, "every sample moves 2 places right, so every power of z⁻¹ goes up by 2", 12))
    write("ss7-shift", svg(720, 232, "\n".join(o)))


def f_ivt_fvt():
    o = []
    vals = [(n, 2 * (1 - 0.5 ** n)) for n in range(11)]
    g = stems_panel(vals, 0, 10, 520, 190, 0, 2.4, "x[n] = 2(1 − 0.5^n) u[n]", col=BLUE,
                    ticks=[(0, "0"), (2, "2"), (4, "4"), (6, "6"), (8, "8"), (10, "10")])
    o.append(g)
    # guide at 2: plot area: L=40, T=18, pw = 520-40-(26+7.5)=446.5, ph = 190-18-26 = 146
    X = lambda n: 14 + (n - 0) / 10.6 * 480  # noqa: E731
    Y = lambda v: 10 + 20 + (2.4 - v) / 2.4 * 148  # noqa: E731
    o.append(fk.cline(X(0), Y(2), X(10.4), Y(2), GREEN, 1.4, dash="6 4"))
    o.append(fk.note(X(10.4), Y(2) - 12, "final value 2 = lim (z − 1)X(z) as z → 1", 12, anchor="end", color=GREEN))
    o.append(fk.vec(X(1.0), Y(0) + 34, X(0.08), Y(0) + 6, ORANGE, 1.8))
    o.append(fk.note(X(1.1), Y(0) + 38, "start: x[0] = 0 = lim X(z) as z → ∞", 12, anchor="start", color=ORANGE))
    write("ss7-ivt-fvt", svg(560, 250, "\n".join(o)))


def f_long_division():
    o = []
    x0 = 210
    o.append(fk.note(x0 + 10, 30, "z⁻¹  +  1.5z⁻²  +  1.75z⁻³  +  ...", 15, anchor="start", color=GREEN, weight="bold"))
    o.append(fk.cline(x0, 46, x0 + 360, 46, width=1.4))
    o.append(fk.path(f"M{x0 - 8:.1f} 78 Q {x0 + 4:.1f} 62 {x0:.1f} 46", width=1.4))
    o.append(fk.note(x0 - 14, 66, "z² − 1.5z + 0.5", 15, anchor="end", color=PURPLE))
    rows = [
        (66, "z", "currentColor", ""),
        (96, "− ( z  −  1.5  +  0.5z⁻¹ )", RED, "z⁻¹ × divisor"),
        (130, "1.5  −  0.5z⁻¹", "currentColor", "what is left"),
        (160, "− ( 1.5  −  2.25z⁻¹  +  0.75z⁻² )", RED, "1.5z⁻² × divisor"),
        (194, "1.75z⁻¹  −  0.75z⁻²", "currentColor", "what is left"),
        (224, "− ( 1.75z⁻¹ − 2.625z⁻² + 0.875z⁻³ )", RED, "1.75z⁻³ × divisor"),
        (258, "1.875z⁻²  −  0.875z⁻³    ...", "currentColor", "and so on"),
    ]
    for y, s, col, side in rows:
        o.append(fk.note(x0 + 14, y, s, 14, anchor="start", color=col))
        if side:
            o.append(fk.note(x0 + 420, y, side, 11, anchor="start", color=GRAY))
    for y in (113, 177, 241):
        o.append(fk.cline(x0 + 10, y, x0 + 300, y, width=1.0))
    o.append(fk.note(x0 - 14, 88, "(the divisor)", 11, anchor="end", color=PURPLE))
    o.append(fk.note(x0 + 380, 22, "quotient = the samples:", 12, anchor="start", color=GREEN))
    o.append(fk.note(x0 + 380, 40, "x[1] = 1, x[2] = 1.5, x[3] = 1.75", 12, anchor="start", color=GREEN))
    write("ss7-long-division", svg(790, 275, "\n".join(o)))


# ---------------- lesson 2 ----------------

def f_roc_rules():
    o = []
    cols = [
        ("right-sided", "outside a circle", GREEN, "out", [(n, 0.75 ** n if n >= 0 else 0) for n in range(-3, 7)]),
        ("left-sided", "inside a circle", PURPLE, "in", [(n, 1.4 ** n if n < 0 else 0) for n in range(-6, 4)]),
        ("two-sided", "a ring between", ORANGE, "ring", [(n, 0.7 ** abs(n)) for n in range(-5, 6)]),
        ("finite length", "the whole plane*", TEAL, "all", [(n, v) for n, v in [(0, 1), (1, 0.6), (2, 0.9)]]),
    ]
    for k, (name, roc, col, mode, vals) in enumerate(cols):
        ox = k * 190
        cx = ox + 95
        o.append(stems_panel(vals, ox, 22, 185, 110, -0.1, 1.1, "", xmin=-6.5, xmax=6.6, col=col,
                             ticks=[(0, "0")]))
        o.append(fk.note(cx, 12, name, 13, color=col, weight="bold"))
        cy, E = 230, 80
        if mode == "out":
            o.append(shade_out(cx, cy, 40, E, col))
        elif mode == "in":
            o.append(shade_in(cx, cy, 40, col))
        elif mode == "ring":
            o.append(shade_ring(cx, cy, 28, 62, col))
        else:
            o.append(f'<rect x="{cx - E}" y="{cy - E}" width="{2 * E}" height="{2 * E}" fill="{col}" opacity="0.16"/>')
        o += zplane(cx, cy, ext=E, unit=50, label=False)
        if mode in ("out", "in"):
            o.append(fk.circle(cx, cy, 40, col, width=1.6))
            o.append(xmark(cx + 40, cy, col, 5))
        elif mode == "ring":
            o.append(fk.circle(cx, cy, 28, col, width=1.6))
            o.append(fk.circle(cx, cy, 62, col, width=1.6))
            o.append(xmark(cx + 28, cy, col, 5))
            o.append(xmark(cx + 62, cy, col, 5))
        else:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="white" stroke="{col}" stroke-width="2"/>')
        o.append(fk.note(cx, cy + E + 16, "ROC: " + roc, 12, color=col))
    o.append(fk.note(380, 345, "x = pole;  dashed circle = unit circle;  * except perhaps z = 0 and/or z = ∞", 11))
    write("ss7-roc-rules", svg(760, 355, "\n".join(o)))


def f_four_rocs():
    o = []
    radii = [(14, "0.2"), (34, "2/3"), (50, None), (76, "3")]
    names = [("|z| < 0.2", "in", 14, None), ("0.2 < |z| < 2/3", "ring", 14, 34), ("2/3 < |z| < 3", "ring", 34, 76),
             ("|z| > 3", "out", 76, None)]
    for k, (lab, mode, r1, r2) in enumerate(names):
        cx, cy, E = 95 + k * 190, 110, 88
        good = k == 2
        col = GREEN if good else GRAY
        if mode == "in":
            o.append(shade_in(cx, cy, r1, col))
        elif mode == "out":
            o.append(shade_out(cx, cy, r1, E, col))
        else:
            o.append(shade_ring(cx, cy, r1, r2, col))
        o += zplane(cx, cy, ext=E, unit=50, label=False, unit_col=BLUE)
        for r, t in radii:
            if t:
                o.append(xmark(cx + r, cy, RED, 4))
        o.append(fk.note(cx + 76, cy + 16, "3", 10, color=RED))
        o.append(fk.note(cx + 14, cy - 14, "0.2", 10, color=RED))
        o.append(fk.note(cx + 34, cy + 16, "2/3", 10, color=RED))
        o.append(fk.note(cx, cy + E + 16, lab, 12, color=col, weight="bold" if good else None))
        o.append(fk.note(cx, cy + E + 33, "contains |z| = 1: DTFT exists" if good else "misses the unit circle", 11,
                         color=col))
    o.append(fk.note(380, 260, "poles at 0.2, 2/3 and 3 (not to scale); blue dashed circle = unit circle", 11))
    write("ss7-four-rocs", svg(760, 272, "\n".join(o)))


def f_causal_stable():
    o = []
    cases = [
        ("causal, pole 0.6", "ROC |z| > 0.6 holds |z| = 1", "STABLE", GREEN, "out", 30,
         [(n, 0.6 ** n if n >= 0 else 0) for n in range(-3, 8)], -0.1, 1.1, "h[n] = 0.6^n u[n]: dies away"),
        ("causal, pole 1.5", "ROC |z| > 1.5 misses |z| = 1", "UNSTABLE", RED, "out", 75,
         [(n, 1.5 ** n if n >= 0 else 0) for n in range(-3, 8)], -1, 18, "h[n] = 1.5^n u[n]: grows"),
        ("anti-causal, pole 1.5", "ROC |z| < 1.5 holds |z| = 1", "STABLE", GREEN, "in", 75,
         [(n, -(1.5 ** n) if n <= -1 else 0) for n in range(-7, 4)], -0.75, 0.1, "h[n] = −1.5^n u[−n−1]: dies leftwards"),
    ]
    for k, (title, roc, verdict, col, mode, pr, vals, ymin, ymax, cap) in enumerate(cases):
        cx, cy, E = 130 + k * 250, 125, 92
        o.append(fk.note(cx, 14, title, 13, weight="bold"))
        if mode == "out":
            o.append(shade_out(cx, cy, pr, E, col))
        else:
            o.append(shade_in(cx, cy, pr, col))
        o += zplane(cx, cy, ext=E, unit=50, label=False, unit_col=BLUE)
        o.append(fk.circle(cx, cy, pr, col, width=1.6))
        o.append(xmark(cx + pr, cy, RED, 5))
        o.append(fk.note(cx, cy + E + 14, roc, 11))
        o.append(fk.note(cx, cy + E + 31, verdict, 13, color=col, weight="bold"))
        o.append(stems_panel(vals, cx - 120, 270, 240, 120, ymin, ymax, "", xmin=-7.5, xmax=7.6, col=col,
                             ticks=[] if ymax < 0.5 else [(0, "0")]))
        o.append(fk.note(cx, 402, cap, 11))
    write("ss7-causal-stable", svg(760, 415, "\n".join(o)))


def f_diff_block():
    o = []
    o.append(fk.vec(20, 60, 152, 60, width=1.8))
    o.append(fk.note(30, 44, "x[n]", 13, anchor="start", italic=True))
    o.append(fk.circle(170, 60, 17))
    o.append(fk.note(170, 60, "+", 16))
    o.append(fk.vec(187, 60, 430, 60, width=1.8))
    o.append(fk.note(440, 60, "y[n]", 13, anchor="start", italic=True))
    o.append(fk.dot(330, 60, 4))
    o.append(fk.cline(330, 60, 330, 125, width=1.8))
    o.append(fk.tbox(290, 125, 370, 165, ["z⁻¹", "delay 1"], ORANGE, fill=ORANGE, size=12))
    o.append(fk.cline(290, 145, 245, 145, width=1.8))
    o.append(fk.tbox(185, 128, 245, 162, ["−a₁"], PURPLE, fill=PURPLE, size=13))
    o.append(fk.cline(185, 145, 170, 145, width=1.8))
    o.append(fk.vec(170, 145, 170, 79, width=1.8))
    o.append(fk.note(376, 112, "y[n − 1]", 12, anchor="start", italic=True))
    o.append(fk.note(160, 112, "−a₁ y[n − 1]", 12, anchor="end", italic=True))
    o.append(fk.note(260, 195, "y[n] = x[n] − a₁ y[n − 1]: the output is fed back through one delay", 12))
    write("ss7-diff-eq-block", svg(520, 210, "\n".join(o)))


def f_pz_geometry():
    o = []
    cx, cy, U = 160, 130, 90
    o += zplane(cx, cy, ext=115, unit=U, unit_col=GREEN)
    o.append(fk.circle(cx, cy, U, GREEN, width=2))
    ang = math.radians(65)
    px, py = cx + U * math.cos(ang), cy - U * math.sin(ang)
    o.append(fk.cline(cx - U, cy, px, py, BLUE, 2.2))
    o.append(fk.cline(cx, cy, px, py, RED, 2.2))
    o.append(omark(cx - U, cy, BLUE, 6))
    o.append(xmark(cx, cy, RED))
    o.append(fk.dot(px, py, 4.5, GREEN))
    o.append(fk.note(px + 8, py - 10, "e^(jω)", 12, anchor="start", color=GREEN, italic=True))
    o.append(fk.note(cx - U - 8, cy + 16, "zero −1", 11, anchor="end", color=BLUE))
    o.append(fk.note(cx + 6, cy + 16, "pole 0", 11, anchor="start", color=RED))
    o.append(fk.note(cx - 30, cy - 50, "zero distance", 11, anchor="end", color=BLUE))
    o.append(fk.note(cx + 22, cy - 44, "pole", 11, anchor="start", color=RED))
    o.append(fk.note(cx + 22, cy - 30, "distance 1", 11, anchor="start", color=RED))
    o.append(fk.note(cx + U + 6, cy - 12, "ω = 0", 11, anchor="start"))
    o.append(fk.note(cx, cy + 135, "|H| = (zero distance) ÷ (pole distance)", 12))
    # magnitude plot
    X, Y, parts = fk.axes(380, 40, 280, 160, 0, math.pi, 0, 2.2, "ω", "|H(e^(jω))|")
    o += parts
    pts = fk.curve(lambda w: 2 * abs(math.cos(w / 2)), 0, math.pi, X, Y)
    o.append(fk.poly(pts, BLUE, 2.4))
    o.append(fk.note(X(math.pi), Y(0) + 14, "π", 12))
    o.append(fk.note(X(0) - 8, Y(2), "2", 12, anchor="end"))
    o.append(fk.note(X(0.2), Y(1.55), "ω = 0: distance 2, |H| = 2", 11, anchor="start"))
    o.append(fk.note(X(math.pi) - 6, Y(0.35), "ω = π: on the zero, |H| = 0", 11, anchor="end"))
    o.append(fk.note(520, 265, "H(z) = (z + 1)/z: a low-pass filter", 12))
    write("ss7-pz-geometry", svg(700, 280, "\n".join(o)))


def f_s_to_z():
    o = []
    # s-plane
    sx, sy = 170, 165
    E = 120
    s_half = 70  # pixel height of pi/T
    o.append(f'<rect x="{sx - E}" y="{sy - s_half}" width="{E}" height="{2 * s_half}" fill="{BLUE}" opacity="0.16"/>')
    o.append(fk.cline(sx - E, sy, sx + E, sy, width=1.1))
    o.append(arrow_head(sx + E + 2, sy, "right"))
    o.append(fk.cline(sx, sy + E, sx, sy - E, width=1.1))
    o.append(arrow_head(sx, sy - E - 2, "up"))
    o.append(fk.cline(sx, sy - s_half, sx, sy + s_half, GREEN, 3))
    for yy in (sy - s_half, sy + s_half):
        o.append(fk.cline(sx - E, yy, sx + E, yy, GRAY, 1.1, dash="4 3"))
    o.append(fk.note(sx + 6, sy - s_half - 9, "jπ/T", 11, anchor="start"))
    o.append(fk.note(sx + 6, sy + s_half + 11, "−jπ/T", 11, anchor="start"))
    o.append(fk.note(sx + E - 6, sy + 14, "σ", 12, anchor="end", italic=True))
    o.append(fk.note(sx + 6, sy - E + 4, "jΩ", 12, anchor="start", italic=True))
    o.append(fk.cline(sx - 45, sy - s_half, sx - 45, sy + s_half, PURPLE, 2, dash="5 3"))
    o.append(fk.note(sx - 45, sy + s_half + 24, "σ = −1/T", 11, color=PURPLE))
    o.append(fk.note(sx - 83, sy - 40, "left half", 12, color=BLUE))
    o.append(fk.note(sx, 18, "s-plane", 14, weight="bold"))
    o.append(fk.dot(sx, sy, 4, ORANGE))
    o.append(fk.note(sx + 8, sy - 10, "s = 0", 11, anchor="start", color=ORANGE))
    # arrow
    o.append(fk.vec(320, 165, 420, 165, ORANGE, 2.4))
    o.append(fk.note(370, 148, "z = e^(sT)", 13, color=ORANGE, weight="bold"))
    # z-plane
    zx, zy, U = 560, 165, 95
    o.append(shade_in(zx, zy, U, BLUE))
    o += zplane(zx, zy, ext=125, unit=U, label=False)
    o.append(fk.circle(zx, zy, U, GREEN, width=3))
    o.append(fk.circle(zx, zy, U * math.exp(-1), PURPLE, width=2, dash="5 3"))
    o.append(fk.note(zx, zy + U * math.exp(-1) + 13, "radius e^(−1) = 0.37", 11, color=PURPLE))
    o.append(fk.dot(zx + U, zy, 4.5, ORANGE))
    o.append(fk.note(zx + U + 6, zy - 10, "z = 1", 11, anchor="start", color=ORANGE))
    o.append(fk.note(zx - U - 6, zy - 10, "z = −1", 11, anchor="end"))
    o.append(fk.note(zx, 18, "z-plane", 14, weight="bold"))
    o.append(fk.note(zx + 70, zy + 105, "unit circle", 12, anchor="start", color=GREEN))
    o.append(fk.note(zx - 50, zy - 55, "inside", 12, color=BLUE))
    o.append(fk.note(380, 318, "left half → inside the unit circle;  jΩ axis (green) → the unit circle;  "
                     "right half → outside", 12))
    o.append(fk.note(380, 336, "the strip from −π/T to +π/T fills the plane once; the next strip lands on top of it "
                     "(aliasing)", 12))
    write("ss7-s-to-z", svg(760, 350, "\n".join(o)))


FIGS = {"ss7-roc": ss7, "ss7-taming": f_taming, "ss7-z-plane": f_zplane, "ss7-same-formula": f_same_formula,
        "ss7-cos-poles": f_cos_poles, "ss7-shift": f_shift, "ss7-ivt-fvt": f_ivt_fvt,
        "ss7-long-division": f_long_division, "ss7-roc-rules": f_roc_rules, "ss7-four-rocs": f_four_rocs,
        "ss7-causal-stable": f_causal_stable, "ss7-diff-eq-block": f_diff_block, "ss7-pz-geometry": f_pz_geometry,
        "ss7-s-to-z": f_s_to_z}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
