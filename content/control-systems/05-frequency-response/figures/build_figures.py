"""Concept figures for Control Systems Ch 5 (frequency response).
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


import cmath


def G3(w, K=3.0):
    s = 1j * w
    return K / (s * (s + 1) * (s + 2))


def fig_sine():
    o = []
    X = lambda t: 60 + t * 38
    Y = lambda y: 120 - y * 70
    o.append(vec(X(0), Y(0), X(14.2), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(-1.35), X(0), Y(1.45), "currentColor", 1.2, head=7))
    o.append(ctext(X(14.2) + 8, Y(0), "t", "currentColor", 13, anchor="start"))
    ts = [i * 0.05 for i in range(281)]
    pin = " ".join(f"{X(t):.1f},{Y(math.sin(t)):.1f}" for t in ts)
    pout = " ".join(f"{X(t):.1f},{Y(0.707 * math.sin(t - math.pi / 4)):.1f}" for t in ts)
    o.append(f'<polyline points="{pin}" stroke="{BLUE}" fill="none" stroke-width="2"/>')
    o.append(f'<polyline points="{pout}" stroke="{RED}" fill="none" stroke-width="2"/>')
    pk_in, pk_out = math.pi / 2 + 2 * math.pi, math.pi / 2 + math.pi / 4 + 2 * math.pi
    o.append(line(X(pk_in), Y(1), X(pk_in), Y(-1.2), DASH)); o.append(line(X(pk_out), Y(0.707), X(pk_out), Y(-1.2), DASH))
    o.append(vec(X(pk_in), Y(-1.15), X(pk_out), Y(-1.15), "currentColor", 1.2, head=6))
    o.append(ctext((X(pk_in) + X(pk_out)) / 2, Y(-1.32), "phase lag 45°", "currentColor", 11, italic=False))
    o.append(ctext(X(14), 22, "input: sin t (amplitude 1)", BLUE, 12, italic=False, anchor="end"))
    o.append(ctext(X(14), 40, "output: 0.707 sin(t − 45°), same frequency", RED, 12, italic=False, anchor="end"))
    write("ct5-sine", svg(640, 230, "\n".join(o)))


LW = lambda w: math.log10(w)


def fig_bode():
    o = []
    X = lambda w: 70 + (LW(w) + 1) * 150
    Y = lambda db: 50 + (40 - db) * 3.0
    o.append(vec(X(0.1), Y(0), X(100) + 20, Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0.1), Y(-85), X(0.1), Y(50), "currentColor", 1.2, head=7))
    o.append(ctext(X(100) + 26, Y(0), "ω (log)", "currentColor", 12, anchor="start"))
    o.append(ctext(X(0.1) + 8, Y(50) + 2, "dB", "currentColor", 12, anchor="start"))
    for w, lab in [(0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")]:
        o.append(line(X(w), Y(0) - 3, X(w), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"'))
        o.append(ctext(X(w), Y(0) + 14, lab, "currentColor", 11, italic=False))
    for db in (40, 20, -20, -40, -60, -80):
        o.append(line(X(0.1) - 3, Y(db), X(0.1) + 3, Y(db), 'stroke="currentColor" stroke-width="1.2"'))
        o.append(ctext(X(0.1) - 6, Y(db), str(db).replace("-", "−"), "currentColor", 11, italic=False, anchor="end"))
    pts = [(0.1, 40), (1, 20), (10, -20), (100, -80)]
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Y(d):.1f}" for w, d in pts) + f'" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    ex = []
    for i in range(301):
        w = 10 ** (-1 + i / 100)
        s = 1j * w
        ex.append((w, 20 * math.log10(abs(10 / (s * (1 + s) * (1 + s / 10))))))
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Y(d):.1f}" for w, d in ex) + f'" stroke="{RED}" fill="none" stroke-width="1.4" stroke-dasharray="5 4"/>')
    for w in (1, 10):
        o.append(circle(X(w), Y(dict(pts)[w]), 4, f'fill="{BLUE}" stroke="none"'))
    o.append(ctext(X(0.3) + 6, Y(30) - 12, "−20 dB/dec (the 1/s)", BLUE, 11, italic=False, anchor="start"))
    o.append(ctext(X(3.2) + 8, Y(0) - 18, "−40 dB/dec", BLUE, 11, italic=False, anchor="start"))
    o.append(ctext(X(30) + 8, Y(-50), "−60 dB/dec", BLUE, 11, italic=False, anchor="start"))
    o.append(ctext(X(1), Y(20) - 16, "corner 1", "currentColor", 11, italic=False))
    o.append(ctext(X(10) + 10, Y(-20) - 8, "corner 10", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(390, 40, "G(s) = 10 / (s(1 + s)(1 + s/10))", "currentColor", 13, italic=False, anchor="start"))
    o.append(line(390, 62, 418, 62, f'stroke="{BLUE}" stroke-width="2.4"')); o.append(ctext(424, 62, "straight-line (asymptotic)", "currentColor", 11, italic=False, anchor="start"))
    o.append(line(390, 80, 418, 80, f'stroke="{RED}" stroke-width="1.4" stroke-dasharray="5 4"')); o.append(ctext(424, 80, "exact (3 dB below at a corner)", "currentColor", 11, italic=False, anchor="start"))
    write("ct5-bode", svg(680, 450, "\n".join(o)))


def fig_nyquist():
    o = []
    sc = 250
    ox, oy = 430, 70
    X = lambda re: ox + re * sc
    Y = lambda im: oy - im * sc
    o.append(vec(X(-1.35), Y(0), X(0.3), Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(-0.9), X(0), Y(0.1) - 10, "currentColor", 1.2, head=7))
    o.append(ctext(X(0.3) + 6, Y(0), "Re", "currentColor", 12, anchor="start")); o.append(ctext(X(0) + 8, Y(0.1) - 6, "Im", "currentColor", 12, anchor="start"))
    pts = []
    for i in range(400):
        w = 0.42 * (1.02 ** i)
        z = G3(w)
        if abs(z) < 0.002:
            break
        if z.imag > -1.0:
            pts.append(z)
    o.append('<polyline points="' + " ".join(f"{X(z.real):.1f},{Y(z.imag):.1f}" for z in pts) + f'" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    mid = pts[25]
    o.append(vec(X(pts[22].real), Y(pts[22].imag), X(mid.real), Y(mid.imag), BLUE, 2.4, head=10))
    o.append(circle(X(-1), Y(0), 5, f'fill="{RED}" stroke="none"'))
    o.append(ctext(X(-1), Y(0) + 18, "−1 (the danger point)", RED, 12, italic=False))
    o.append(circle(X(-0.5), Y(0), 4, f'fill="{GREEN}" stroke="none"'))
    o.append(ctext(X(-0.45), Y(0) + 18, "crosses at −0.5 when ω = √2", GREEN, 12, italic=False, anchor="start"))
    o.append(vec(X(-0.5), Y(0) - 30, X(-1), Y(0) - 30, "currentColor", 1.2, head=6))
    o.append(ctext(X(-0.75), Y(0) - 44, "GM = 1/0.5 = 2 (6 dB)", "currentColor", 11, italic=False))
    o.append(ctext(X(pts[0].real) + 12, Y(pts[0].imag) - 4, "comes in from far below as ω → 0", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(330, 250, "G(s)H(s) = 3 / (s(s + 1)(s + 2))", "currentColor", 13, italic=False, anchor="start"))
    o.append(ctext(330, 270, "−1 is not enclosed, so the closed loop is stable", "currentColor", 11, italic=False, anchor="start"))
    write("ct5-nyquist", svg(600, 340, "\n".join(o)))


def fig_margins():
    o = []
    X = lambda w: 80 + (LW(w) + 1) * 170
    Ym = lambda db: 40 + (30 - db) * 3.2
    Yp = lambda ph: 270 + (-90 - ph) * 0.9
    ws = [10 ** (-1 + i / 150) for i in range(301)]
    mag = [(w, 20 * math.log10(abs(G3(w)))) for w in ws]
    ph = [(w, math.degrees(cmath.phase(G3(w))) - (360 if math.degrees(cmath.phase(G3(w))) > 0 else 0)) for w in ws]
    for Y, lo, hi, lab in [(Ym, -40, 30, "dB"), (Yp, -270, -90, "phase")]:
        o.append(line(X(0.1), Y(lo), X(0.1), Y(hi), 'stroke="currentColor" stroke-width="1.2"'))
        o.append(ctext(X(0.1) - 8, Y(hi), lab, "currentColor", 12, anchor="end"))
    o.append(line(X(0.1), Ym(0), X(10) + 10, Ym(0), 'stroke="currentColor" stroke-width="1.2"'))
    o.append(ctext(X(0.1) - 6, Ym(0), "0 dB", "currentColor", 11, italic=False, anchor="end"))
    o.append(line(X(0.1), Yp(-180), X(10) + 10, Yp(-180), 'stroke="currentColor" stroke-width="1.2"'))
    o.append(ctext(X(0.1) - 6, Yp(-180), "−180°", "currentColor", 11, italic=False, anchor="end"))
    o.append(ctext(X(10) + 16, Ym(0), "ω (log)", "currentColor", 11, anchor="start"))
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Ym(d):.1f}" for w, d in mag) + f'" stroke="{BLUE}" fill="none" stroke-width="2.2"/>')
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Yp(p):.1f}" for w, p in ph) + f'" stroke="{PURPLE}" fill="none" stroke-width="2.2"/>')
    wgc = min(ws, key=lambda w: abs(abs(G3(w)) - 1))
    wpc = math.sqrt(2)
    pgc = math.degrees(cmath.phase(G3(wgc)))
    o.append(line(X(wgc), Ym(0), X(wgc), Yp(pgc), DASH)); o.append(line(X(wpc), Ym(20 * math.log10(0.5)), X(wpc), Yp(-180), DASH))
    o.append(vec(X(wgc) - 12, Yp(-180), X(wgc) - 12, Yp(pgc), GREEN, 1.8, head=7))
    o.append(ctext(X(wgc) - 18, (Yp(-180) + Yp(pgc)) / 2, f"PM ≈ {180 + pgc:.0f}°", GREEN, 12, italic=False, anchor="end"))
    o.append(vec(X(wpc) + 12, Ym(20 * math.log10(0.5)), X(wpc) + 12, Ym(0), ORANGE, 1.8, head=7))
    o.append(ctext(X(wpc) + 18, Ym(5), "GM = 6 dB", ORANGE, 12, italic=False, anchor="start"))
    o.append(ctext(X(wgc), Ym(0) - 12, "ωgc", "currentColor", 11, italic=False, anchor="end"))
    o.append(ctext(X(wpc) + 4, Yp(-180) + 14, "ωpc = 1.41", "currentColor", 11, italic=False, anchor="start"))
    o.append(ctext(X(0.12), Ym(25) - 18, "magnitude", BLUE, 11, italic=False, anchor="start"))
    o.append(ctext(X(0.12), Yp(-96) + 14, "phase", PURPLE, 11, italic=False, anchor="start"))
    o.append(ctext(420, 30, "G(s)H(s) = 3 / (s(s + 1)(s + 2))", "currentColor", 13, italic=False, anchor="start"))
    write("ct5-margins", svg(640, 440, "\n".join(o)))


# ---------------------------------------------------------------------------
# Concept figures added in the rewrite (helpers from figkit; keys start with ct5-).
# ---------------------------------------------------------------------------
import figkit as fk  # noqa: E402

CC = "currentColor"
GRAY = fk.GRAY
TEAL = fk.TEAL
FAINT = 'stroke="currentColor" stroke-width="0.8" stroke-opacity="0.25"'


def T(x, y, s, color=CC, size=12, anchor="middle", weight=None):
    return fk.ctext(x, y, s, color, size, anchor=anchor, weight=weight)


def P(pts, color=CC, width=2.0, dash=None):
    return fk.poly(pts, color, width, dash)


def clip_segments(pts, x1, y1, x2, y2):
    """Split a pixel polyline into the pieces that lie inside the box."""
    segs, cur = [], []
    for (a, b) in pts:
        if x1 <= a <= x2 and y1 <= b <= y2:
            cur.append((a, b))
        else:
            if len(cur) > 1:
                segs.append(cur)
            cur = []
    if len(cur) > 1:
        segs.append(cur)
    return segs


def PC(pts, box, color=CC, width=2.0, dash=None):
    return "\n".join(P(s, color, width, dash) for s in clip_segments(pts, *box))


def arrow_on(pts, i, color=CC, head=10, width=2.0):
    i = max(2, min(i, len(pts) - 1))
    (a, b), (c, d) = pts[i - 2], pts[i]
    return fk.vec(a, b, c, d, color, width, head=head)


def arrow_frac(pts, frac, color=CC, head=10, width=2.0):
    """Arrow head on a pixel polyline at the given fraction of its length."""
    acc = [0.0]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        acc.append(acc[-1] + math.hypot(c - a, d - b))
    target = acc[-1] * frac
    i = next(k for k, v in enumerate(acc) if v >= target)
    j = i
    while j > 0 and acc[i] - acc[j] < 6:
        j -= 1
    (a, b), (c, d) = pts[j], pts[max(i, j + 1)]
    return fk.vec(a, b, c, d, color, width, head=head)


def logframe(ox, oy, W, H, wlo, whi, ylo, yhi, yticks=(), xaxis=None, wticks=None, xlab="ω (log scale)", ylab="",
             grid=True, xlab_dy=14):
    lo, hi = math.log10(wlo), math.log10(whi)

    def X(w):
        return ox + (math.log10(w) - lo) / (hi - lo) * W

    def Y(v):
        return oy + (yhi - v) / (yhi - ylo) * H
    xa = ylo if xaxis is None else xaxis
    o = []
    if wticks is None:
        wticks = []
        k = math.ceil(lo - 1e-9)
        while k <= hi + 1e-9:
            v = 10 ** k
            wticks.append((v, f"{v:g}"))
            k += 1
    for v, lab in yticks:
        if grid:
            o.append(f'<line x1="{ox:.1f}" y1="{Y(v):.1f}" x2="{ox + W:.1f}" y2="{Y(v):.1f}" {FAINT}/>')
        o.append(fk.cline(ox - 3, Y(v), ox + 3, Y(v), CC, 1.2))
        o.append(T(ox - 6, Y(v), lab, CC, 10, anchor="end"))
    for v, lab in wticks:
        if grid:
            o.append(f'<line x1="{X(v):.1f}" y1="{oy:.1f}" x2="{X(v):.1f}" y2="{oy + H:.1f}" {FAINT}/>')
        o.append(fk.cline(X(v), Y(xa) - 3, X(v), Y(xa) + 3, CC, 1.2))
        if lab and abs(math.log10(v) - lo) > 1e-9:
            o.append(T(X(v), Y(xa) + xlab_dy, lab, CC, 10))
    o.append(fk.cline(ox, oy + H, ox, oy - 6, CC, 1.2))
    o.append(arrow_head(ox, oy - 8, "up"))
    o.append(fk.cline(ox, Y(xa), ox + W + 8, Y(xa), CC, 1.2))
    o.append(arrow_head(ox + W + 10, Y(xa), "right"))
    if xlab:
        o.append(T(ox + W + 14, Y(xa), xlab, CC, 11, anchor="start"))
    if ylab:
        o.append(T(ox + 8, oy - 8, ylab, CC, 11, anchor="start"))
    return X, Y, o


def cplane(cx, cy, sc, xlo, xhi, ylo, yhi, re="Re", im="Im"):
    """Complex plane with origin at pixel (cx, cy) and sc pixels per unit."""
    def X(r):
        return cx + r * sc

    def Y(i):
        return cy - i * sc
    o = [fk.cline(X(xlo), cy, X(xhi), cy, CC, 1.2), arrow_head(X(xhi) + 2, cy, "right"),
         fk.cline(cx, Y(ylo), cx, Y(yhi), CC, 1.2), arrow_head(cx, Y(yhi) - 2, "up")]
    if re:
        o.append(T(X(xhi) + 4, cy + 13, re, CC, 11, anchor="end"))
    if im:
        o.append(T(cx + 6, Y(yhi) + 4, im, CC, 11, anchor="start"))
    return X, Y, o


def xmark(x, y, color=CC, r=6, w=2.2):
    return fk.cline(x - r, y - r, x + r, y + r, color, w) + fk.cline(x - r, y + r, x + r, y - r, color, w)


def omark(x, y, color=CC, r=6):
    return fk.circle(x, y, r, color, None, width=2.2)


def logspace(a, b, n):
    la, lb = math.log10(a), math.log10(b)
    return [10 ** (la + (lb - la) * k / (n - 1)) for k in range(n)]


def db(z):
    return 20 * math.log10(abs(z))


def phase_deg(z, prev=None):
    p = math.degrees(cmath.phase(z))
    if prev is not None:
        while p - prev > 180:
            p -= 360
        while p - prev < -180:
            p += 360
    return p


def unwrap(zs, start=None):
    out, prev = [], start
    for z in zs:
        p = phase_deg(z, prev)
        out.append(p)
        prev = p
    return out


# ---------------------------------------------------------------- lesson 1

def fig_transient_dies():
    o = []
    X, Y, parts = fk.axes(60, 46, 540, 200, 0, 10, -1, 1, "t (s)", "")
    o += parts
    for v in (1, 0.5, -0.5, -1):
        o.append(fk.cline(X(0) - 3, Y(v), X(0) + 3, Y(v), CC, 1.2))
        o.append(T(X(0) - 6, Y(v), f"{v:g}".replace("-", "−"), CC, 10, anchor="end"))
    tot = fk.curve(lambda t: 0.5 * math.exp(-t) + 0.7071 * math.sin(t - math.pi / 4), 0, 10, X, Y, 300)
    ss = fk.curve(lambda t: 0.7071 * math.sin(t - math.pi / 4), 0, 10, X, Y, 300)
    tr = fk.curve(lambda t: 0.5 * math.exp(-t), 0, 10, X, Y, 200)
    o.append(P(ss, RED, 2.0, "6 4"))
    o.append(P(tr, ORANGE, 2.0))
    o.append(P(tot, BLUE, 2.6))
    o.append(T(X(4.3), Y(0.6), "total output c(t)", BLUE, 12, anchor="start"))
    o.append(T(X(1.2), Y(0.3), "transient 0.5e^(−t)", ORANGE, 12, anchor="start"))
    o.append(T(X(5.2), Y(0.08), "transient has died away", ORANGE, 11, anchor="start"))
    o.append(T(X(10), Y(1.0), "steady part 0.707 sin(t − 45°)", RED, 12, anchor="end"))
    o.append(fk.cline(X(4), Y(-1), X(4), Y(1), CC, 1.0, "4 4"))
    o.append(T(X(4) + 6, Y(-0.92), "t = 4 s: transient below 0.01", CC, 11, anchor="start"))
    o.append(T(330, 285, "Input sin t switched on at t = 0 to G(s) = 1/(1 + s). After the start-up dies, only the sine is left.", CC, 12))
    write("ct5-transient-dies", svg(660, 305, "\n".join(o)))


def fig_pole_vectors():
    o = []
    # panel a: zeros on the jw axis (notch)
    X, Y, parts = cplane(190, 192, 38, -3.6, 1.6, -3.7, 3.9, "σ", "jω")
    o += parts
    zs = [(0, 3), (0, -3)]
    ps = [(-2, 0)]
    pt = (0, 2.3)
    for z in zs:
        o.append(fk.vec(X(z[0]), Y(z[1]), X(pt[0]), Y(pt[1]), GREEN, 1.8, head=8))
    for p in ps:
        o.append(fk.vec(X(p[0]), Y(p[1]), X(pt[0]), Y(pt[1]), RED, 1.8, head=8))
    for z in zs:
        o.append(omark(X(z[0]), Y(z[1]), GREEN))
    for p in ps:
        o.append(xmark(X(p[0]), Y(p[1]), RED))
    o.append(fk.dot(X(pt[0]), Y(pt[1]), 4.5, BLUE))
    o.append(T(X(0) + 10, Y(pt[1]) + 2, "s = jω", BLUE, 12, anchor="start"))
    o.append(T(X(0) + 12, Y(3) - 6, "zero at +j3", GREEN, 11, anchor="start"))
    o.append(T(X(0) + 12, Y(-3), "zero at −j3", GREEN, 11, anchor="start"))
    o.append(T(X(-2), Y(0) + 18, "pole", RED, 11))
    o.append(T(190, 22, "(a) a zero on the jω axis: a notch", CC, 13, weight="bold"))
    o.append(fk.lines(190, 362, ["As jω climbs to j3, the green arrow from +j3", "shrinks to zero length, so |G(j3)| = 0."], 11))
    # panel b: lightly damped poles (peak)
    X, Y, parts = cplane(540, 192, 38, -3.6, 1.6, -3.7, 3.9, "σ", "jω")
    o += parts
    ps = [(-0.6, 3), (-0.6, -3)]
    pt = (0, 2.7)
    for p in ps:
        o.append(fk.vec(X(p[0]), Y(p[1]), X(pt[0]), Y(pt[1]), RED, 1.8, head=8))
        o.append(xmark(X(p[0]), Y(p[1]), RED))
    o.append(fk.dot(X(pt[0]), Y(pt[1]), 4.5, BLUE))
    o.append(T(X(0) + 10, Y(pt[1]) + 4, "s = jω", BLUE, 12, anchor="start"))
    o.append(T(X(-0.6) - 10, Y(3) - 4, "pole −0.6 + j3", RED, 11, anchor="end"))
    o.append(T(X(-0.6) - 10, Y(-3), "pole −0.6 − j3", RED, 11, anchor="end"))
    o.append(T(540, 22, "(b) a pole close to the jω axis: a peak", CC, 13, weight="bold"))
    o.append(fk.lines(540, 362, ["As jω passes near the upper pole, that red arrow", "becomes very short. Dividing by it makes |T| peak."], 11))
    o.append(T(365, 408, "|G(jω)| = K × (lengths of arrows from zeros) ÷ (lengths of arrows from poles)", CC, 12, weight="bold"))
    write("ct5-pole-vectors", svg(730, 425, "\n".join(o)))


def fig_resonance_curves():
    o = []
    X, Y, parts = fk.axes(70, 40, 520, 260, 0, 2.5, 0, 3, "ω/ωn", "|T(jω)|")
    o += parts
    for v in (0.5, 1, 1.5, 2, 2.5):
        o.append(fk.cline(X(v), Y(0) - 3, X(v), Y(0) + 3, CC, 1.2))
        o.append(T(X(v), Y(0) + 13, f"{v:g}", CC, 10))
    for v in (1, 2, 3):
        o.append(fk.cline(X(0) - 3, Y(v), X(0) + 3, Y(v), CC, 1.2))
        o.append(T(X(0) - 6, Y(v), f"{v:g}", CC, 10, anchor="end"))
    o.append(fk.cline(X(0), Y(0.707), X(2.5), Y(0.707), GRAY, 1.2, "5 4"))
    o.append(T(X(2.5), Y(0.707) - 10, "0.707 (−3 dB): bandwidth line", GRAY, 11, anchor="end"))
    o.append(fk.cline(X(1), Y(0), X(1), Y(3), GRAY, 1.0, "3 4"))
    o.append(T(X(1) + 4, Y(3) + 2, "ω = ωn: |T| = 1/(2ζ)", GRAY, 11, anchor="start"))
    zetas = [(0.2, RED), (0.3, ORANGE), (0.5, PURPLE), (0.707, GREEN), (1.0, BLUE)]
    peaks = []
    for z, col in zetas:
        f = lambda u, z=z: 1 / math.sqrt((1 - u * u) ** 2 + (2 * z * u) ** 2)
        o.append(P(fk.curve(f, 0, 2.5, X, Y, 300), col, 2.2))
        if z < 0.7:
            ur = math.sqrt(1 - 2 * z * z)
            mr = 1 / (2 * z * math.sqrt(1 - z * z))
            peaks.append((X(ur), Y(mr)))
            o.append(fk.dot(X(ur), Y(mr), 4, col))
            o.append(T(X(ur) + 8, Y(mr) - 6, f"ζ = {z:g}: Mr = {mr:.2f}", col, 11, anchor="start"))
        else:
            o.append(T(X(0.1), Y(0.55 if z < 0.9 else 0.4), f"ζ = {z:g}: no peak", col, 11, anchor="start"))
    o.append(P(peaks + [(X(0), Y(1))], GRAY, 1.2, "2 3"))
    o.append(T(330, 352, "As ζ rises the peak gets lower and moves left (ωr = ωn√(1 − 2ζ²)); at ζ = 0.707 it is gone.", CC, 12))
    write("ct5-resonance-curves", svg(660, 370, "\n".join(o)))


def fig_bandwidth_risetime():
    o = []
    X, Y, parts = fk.axes(55, 48, 270, 190, 0, 8, 0, 1.1, "ω (rad/s)", "|T(jω)|")
    o += parts
    for v in (2, 4, 6, 8):
        o.append(fk.cline(X(v), Y(0) - 3, X(v), Y(0) + 3, CC, 1.2))
        o.append(T(X(v), Y(0) + 13, str(v), CC, 10))
    o.append(fk.cline(X(0), Y(0.707), X(8), Y(0.707), GRAY, 1.1, "5 4"))
    o.append(T(X(8), Y(0.707) - 9, "0.707", GRAY, 10, anchor="end"))
    for Tc, col in ((1.0, BLUE), (0.25, RED)):
        o.append(P(fk.curve(lambda w: 1 / math.sqrt(1 + (w * Tc) ** 2), 0, 8, X, Y, 200), col, 2.2))
        wb = 1 / Tc
        o.append(fk.cline(X(wb), Y(0.707), X(wb), Y(0), col, 1.1, "3 3"))
        o.append(fk.dot(X(wb), Y(0.707), 4, col))
    o.append(T(X(4.4), Y(0.1), "T = 1 s: ωb = 1", BLUE, 11, anchor="start"))
    o.append(T(X(4) + 6, Y(0.95), "T = 0.25 s: ωb = 4", RED, 11, anchor="start"))
    o.append(T(190, 22, "Bandwidth (how far up in ω it passes)", CC, 12, weight="bold"))
    X, Y, parts = fk.axes(410, 48, 260, 190, 0, 5, 0, 1.1, "t (s)", "step response")
    o += parts
    for v in (1, 2, 3, 4, 5):
        o.append(fk.cline(X(v), Y(0) - 3, X(v), Y(0) + 3, CC, 1.2))
        o.append(T(X(v), Y(0) + 13, str(v), CC, 10))
    for v in (0.1, 0.9):
        o.append(fk.cline(X(0), Y(v), X(5), Y(v), GRAY, 1.0, "4 4"))
        o.append(T(X(0) - 5, Y(v), f"{v:g}", GRAY, 10, anchor="end"))
    for Tc, col in ((1.0, BLUE), (0.25, RED)):
        o.append(P(fk.curve(lambda t: 1 - math.exp(-t / Tc), 0, 5, X, Y, 250), col, 2.2))
    o.append(T(X(2.3) + 6, Y(0.55), "tr = 2.2 s", BLUE, 11, anchor="start"))
    o.append(T(X(0.55) + 6, Y(1.04), "tr = 0.55 s", RED, 11, anchor="start"))
    o.append(T(540, 22, "Rise time (how fast it climbs)", CC, 12, weight="bold"))
    o.append(T(365, 285, "4 times the bandwidth gives one quarter of the rise time: ωb × tr = 2.2 for any first-order system.", CC, 12))
    write("ct5-bandwidth-risetime", svg(730, 305, "\n".join(o)))


def fig_minphase():
    o = []
    X, Y, parts = cplane(165, 200, 36, -3.5, 3.4, -1.0, 4.0, "σ", "jω")
    o += parts
    pt = (0, 3)
    o.append(fk.vec(X(-2), Y(0), X(0), Y(3), BLUE, 2.0, head=9))
    o.append(fk.vec(X(2), Y(0), X(0), Y(3), RED, 2.0, head=9))
    o.append(omark(X(-2), Y(0), BLUE))
    o.append(omark(X(2), Y(0), RED))
    o.append(fk.dot(X(0), Y(3), 4.5, CC))
    o.append(T(X(0) + 8, Y(3) - 10, "s = j3", CC, 11, anchor="start"))
    o.append(T(X(-2), Y(0) + 18, "zero at −2", BLUE, 11))
    o.append(T(X(2), Y(0) + 18, "zero at +2", RED, 11))
    o.append(T(X(-1.5) - 6, Y(1.6), "√13", BLUE, 11, anchor="end"))
    o.append(T(X(1.5) + 6, Y(1.6), "√13", RED, 11, anchor="start"))
    o.append(fk.lines(165, 252, ["Mirror images: the two arrows are", "always the same length, so the", "magnitude plots are identical."], 11))
    o.append(T(165, 22, "Two zeros, mirror images", CC, 12, weight="bold"))
    X2, Y2, parts = logframe(360, 50, 320, 220, 0.1, 100, -180, 60, [(60, "60°"), (0, "0°"), (-90, "−90°"), (-180, "−180°")],
                             xaxis=0, xlab="")
    o += parts
    o.append(T(680, 300, "ω (log scale)", CC, 11, anchor="end"))
    ws = logspace(0.1, 100, 250)
    g1 = [(X2(w), Y2(math.degrees(math.atan(w / 2) - math.atan(w / 10)))) for w in ws]
    g2 = [(X2(w), Y2(math.degrees(-math.atan(w / 2) - math.atan(w / 10)))) for w in ws]
    o.append(P(g1, BLUE, 2.4))
    o.append(P(g2, RED, 2.4))
    o.append(T(X2(0.12), Y2(55), "(1 + s/2)/(1 + s/10): minimum phase", BLUE, 11, anchor="start"))
    o.append(T(X2(0.15), Y2(-150), "(1 − s/2)/(1 + s/10): extra lag", RED, 11, anchor="start"))
    o.append(T(520, 22, "Same magnitude, different phase", CC, 12, weight="bold"))
    write("ct5-minphase", svg(720, 320, "\n".join(o)))


def fig_allpass_delay():
    o = []
    X, Y, parts = cplane(150, 190, 60, -2.0, 2.0, -0.6, 2.3, "σ", "jω")
    o += parts
    o.append(fk.vec(X(-1), Y(0), X(0), Y(1.5), BLUE, 2.0, head=9))
    o.append(fk.vec(X(1), Y(0), X(0), Y(1.5), GREEN, 2.0, head=9))
    o.append(xmark(X(-1), Y(0), BLUE))
    o.append(omark(X(1), Y(0), GREEN))
    o.append(fk.dot(X(0), Y(1.5), 4.5, CC))
    o.append(T(X(0) + 8, Y(1.5) - 10, "s = jω", CC, 11, anchor="start"))
    o.append(T(X(-1), Y(0) + 18, "pole at −a", BLUE, 11))
    o.append(T(X(1), Y(0) + 18, "zero at +a", GREEN, 11))
    o.append(fk.lines(150, 245, ["Arrow from the zero ÷ arrow from the", "pole: equal lengths, so |G| = 1", "at every frequency."], 11))
    o.append(T(150, 22, "All-pass (1 − s/a)/(1 + s/a)", CC, 12, weight="bold"))
    # right: magnitude strip and phase
    ox, W = 360, 320
    Xl = lambda w: ox + w / 6 * W
    ym = 70
    o.append(fk.cline(ox, ym, ox + W + 8, ym, CC, 1.2))
    o.append(arrow_head(ox + W + 10, ym, "right"))
    o.append(fk.cline(ox, ym - 22, ox, ym + 10, CC, 1.2))
    o.append(T(ox - 6, ym, "0 dB", CC, 10, anchor="end"))
    o.append(fk.cline(ox, ym, ox + W, ym, PURPLE, 3.0))
    o.append(T(ox + W / 2, ym - 13, "magnitude of both: 0 dB at every ω", PURPLE, 11))
    X2, Y2, parts = fk.axes(ox, 110, W, 175, 0, 6, -360, 0, "ω (rad/s)", "")
    o += parts
    for v in (-90, -180, -270, -360):
        o.append(fk.cline(X2(0) - 3, Y2(v), X2(0) + 3, Y2(v), CC, 1.2))
        o.append(T(X2(0) - 6, Y2(v), f"{v}°".replace("-", "−"), CC, 10, anchor="end"))
    for v in (2, 4, 6):
        o.append(T(X2(v), Y2(0) - 10, str(v), CC, 10))
    o.append(fk.cline(X2(0), Y2(-180), X2(6), Y2(-180), GRAY, 1.0, "5 4"))
    o.append(P(fk.curve(lambda w: -2 * math.degrees(math.atan(w)), 0, 6, X2, Y2, 200), BLUE, 2.4))
    o.append(P(fk.curve(lambda w: -math.degrees(w * 1.0), 0, 6, X2, Y2, 100), RED, 2.4))
    o.append(T(X2(6), Y2(-200), "all-pass, a = 1:", BLUE, 11, anchor="end"))
    o.append(T(X2(6), Y2(-222), "stops at −180°", BLUE, 11, anchor="end"))
    o.append(T(X2(0.2), Y2(-300), "delay e^(−s), T = 1 s:", RED, 11, anchor="start"))
    o.append(T(X2(0.2), Y2(-325), "−57.3ω degrees, no limit", RED, 11, anchor="start"))
    write("ct5-allpass-delay", svg(720, 310, "\n".join(o)))


# ---------------------------------------------------------------- lesson 2

def fig_bode_blocks():
    o = []
    panels = [
        ("Constant K (K = 10)", lambda w: 20.0, None, "phase 0° (−180° if K < 0)"),
        ("Pole at origin 1/s", lambda w: -20 * math.log10(w), None, "phase −90° at every ω"),
        ("Zero at origin s", lambda w: 20 * math.log10(w), None, "phase +90° at every ω"),
        ("Simple pole 1/(1 + s/a)", lambda w: min(0.0, -20 * math.log10(w)), lambda w: db(1 / (1 + 1j * w)),
         "phase 0 → −90°, −45° at a"),
        ("Simple zero 1 + s/a", lambda w: max(0.0, 20 * math.log10(w)), lambda w: db(1 + 1j * w),
         "phase 0 → +90°, +45° at a"),
        ("Quadratic pole (ωn, ζ = 0.2)", lambda w: min(0.0, -40 * math.log10(w)),
         lambda w: db(1 / (1 - w * w + 0.4j * w)), "phase 0 → −180°, −90° at ωn"),
    ]
    for k, (title, asym, exact, ph) in enumerate(panels):
        col, row = k % 3, k // 3
        ox, oy = 50 + col * 240, 50 + row * 225
        X, Y, parts = logframe(ox, oy, 180, 130, 0.1, 100, -40, 40, [(40, "40"), (20, "20"), (-20, "−20"), (-40, "−40")],
                               xaxis=0, wticks=[(0.1, ""), (1, "1"), (10, "10"), (100, "")], xlab="", grid=True,
                               xlab_dy=-9)
        o += parts
        o.append(T(ox + 90, oy - 22, title, CC, 12, weight="bold"))
        ws = logspace(0.1, 100, 200)
        if exact:
            o.append(PC([(X(w), Y(exact(w))) for w in ws], (ox - 1, oy - 1, ox + 181, oy + 131), RED, 1.4, "4 3"))
        o.append(PC([(X(w), Y(asym(w))) for w in ws], (ox - 1, oy - 1, ox + 181, oy + 131), BLUE, 2.6))
        o.append(T(ox + 90, oy + 150, ph, PURPLE, 11))
        if k == 1:
            o.append(T(X(1) + 4, Y(0) + 14, "0 dB at ω = 1", BLUE, 10, anchor="start"))
            o.append(T(X(0.12), Y(26), "−20 dB/dec", BLUE, 10, anchor="start"))
        if k == 2:
            o.append(T(X(10) - 4, Y(30), "+20 dB/dec", BLUE, 10, anchor="end"))
        if k == 3:
            o.append(T(X(4), Y(-34), "−20 dB/dec", BLUE, 10, anchor="start"))
            o.append(T(X(1), Y(10), "corner a = 1", CC, 10))
        if k == 4:
            o.append(T(X(5), Y(30), "+20 dB/dec", BLUE, 10, anchor="end"))
            o.append(T(X(1), Y(-10), "corner a = 1", CC, 10))
        if k == 5:
            o.append(T(X(3), Y(-34), "−40 dB/dec", BLUE, 10, anchor="start"))
            o.append(T(X(1) + 6, Y(14), "peak (small ζ)", RED, 10, anchor="start"))
    o.append(fk.cline(250, 468, 278, 468, BLUE, 2.6))
    o.append(T(284, 468, "straight-line (asymptote)", CC, 11, anchor="start"))
    o.append(fk.cline(450, 468, 478, 468, RED, 1.4, "4 3"))
    o.append(T(484, 468, "exact curve", CC, 11, anchor="start"))
    o.append(T(40, 468, "ω on a log scale", CC, 11, anchor="start"))
    write("ct5-bode-blocks", svg(760, 480, "\n".join(o)))


def fig_pole_corner():
    o = []
    wt = [(0.01, "0.01a"), (0.1, "0.1a"), (1, "a"), (10, "10a"), (100, "100a")]
    X, Y, parts = logframe(80, 45, 540, 170, 0.01, 100, -40, 6, [(0, "0 dB"), (-3, ""), (-20, "−20"), (-40, "−40")],
                           xaxis=0, wticks=wt, xlab="ω", xlab_dy=-10)
    o += parts
    ws = logspace(0.01, 100, 300)
    o.append(P([(X(w), Y(min(0, -20 * math.log10(w)))) for w in ws], BLUE, 2.6))
    o.append(P([(X(w), Y(db(1 / (1 + 1j * w)))) for w in ws], RED, 1.8, "5 3"))
    o.append(fk.dot(X(1), Y(-3.01), 4, RED))
    o.append(fk.vec(X(0.8), Y(-12), X(1) - 4, Y(-4), CC, 1.2, head=6))
    o.append(T(X(0.78), Y(-12), "at ω = a: exact is −3 dB, line says 0", CC, 11, anchor="end"))
    for w in (0.5, 2):
        o.append(fk.dot(X(w), Y(db(1 / (1 + 1j * w))), 3.5, RED))
    o.append(T(X(0.5) - 6, Y(-1) + 14, "−1 dB off at a/2", RED, 10, anchor="end"))
    o.append(T(X(2) + 22, Y(-5), "−1 dB off at 2a", RED, 10, anchor="start"))
    o.append(T(X(10) + 10, Y(-28), "−20 dB/decade", BLUE, 11, anchor="start"))
    o.append(T(350, 22, "Magnitude of 1/(1 + s/a)", CC, 13, weight="bold"))
    X, Y, parts = logframe(80, 285, 540, 170, 0.01, 100, -100, 6, [(0, "0°"), (-45, "−45°"), (-90, "−90°")],
                           xaxis=0, wticks=wt, xlab="ω", xlab_dy=-10)
    o += parts

    def sl(w):
        if w <= 0.1:
            return 0.0
        if w >= 10:
            return -90.0
        return -45 - 45 * math.log10(w)
    o.append(P([(X(w), Y(sl(w))) for w in ws], PURPLE, 2.6))
    o.append(P([(X(w), Y(-math.degrees(math.atan(w)))) for w in ws], RED, 1.8, "5 3"))
    for w in (0.1, 1, 10):
        o.append(fk.dot(X(w), Y(-math.degrees(math.atan(w))), 4, RED))
    o.append(T(X(0.1) - 4, Y(-5.7) + 16, "exact −5.7°", RED, 10, anchor="end"))
    o.append(T(X(1) + 8, Y(-45) - 8, "−45° at a (exact)", RED, 10, anchor="start"))
    o.append(T(X(10) + 6, Y(-84.3) - 12, "exact −84.3°", RED, 10, anchor="start"))
    o.append(T(X(0.012), Y(-62), "straight line: 0° up to 0.1a, then", PURPLE, 11, anchor="start"))
    o.append(T(X(0.012), Y(-74), "−45° per decade, −90° from 10a", PURPLE, 11, anchor="start"))
    o.append(T(350, 262, "Phase of 1/(1 + s/a)", CC, 13, weight="bold"))
    write("ct5-pole-corner", svg(700, 470, "\n".join(o)))


def fig_quad_peak():
    o = []
    wt = [(0.1, "0.1ωn"), (1, "ωn"), (10, "10ωn")]
    X, Y, parts = logframe(80, 45, 540, 210, 0.1, 10, -40, 16, [(15, "15"), (10, "10"), (5, "5"), (0, "0 dB"), (-20, "−20"),
                                                                 (-40, "−40")], xaxis=0, wticks=wt, xlab="ω", xlab_dy=-10)
    o += parts
    ws = logspace(0.1, 10, 300)
    cols = [(0.1, RED), (0.2, ORANGE), (0.3, PURPLE), (0.5, TEAL), (0.707, GREEN), (1.0, BLUE)]
    for z, col in cols:
        o.append(P([(X(w), Y(db(1 / (1 - w * w + 2j * z * w)))) for w in ws], col, 1.8))
    o.append(P([(X(w), Y(min(0, -40 * math.log10(w)))) for w in ws], CC, 2.6))
    labels = [(0.1, "ζ = 0.1: +14 dB"), (0.2, "ζ = 0.2: +8 dB"), (0.3, "ζ = 0.3: +4.4 dB")]
    for (z, lab), (_, col) in zip(labels, cols):
        mr = 20 * math.log10(1 / (2 * z * math.sqrt(1 - z * z)))
        o.append(T(X(1.25) + 4, Y(mr), lab, col, 11, anchor="start"))
    o.append(T(X(0.12), Y(-8), "ζ = 0.5: 0 dB at ωn", TEAL, 11, anchor="start"))
    o.append(T(X(0.12), Y(-15), "ζ = 0.707: −3 dB, no peak", GREEN, 11, anchor="start"))
    o.append(T(X(0.12), Y(-22), "ζ = 1: −6 dB", BLUE, 11, anchor="start"))
    o.append(T(X(1.2), Y(-30), "asymptote:", CC, 11, anchor="start"))
    o.append(T(X(1.2), Y(-35.5), "0 dB, then −40 dB/dec", CC, 11, anchor="start"))
    o.append(T(350, 22, "Magnitude of the quadratic pole: the error at ωn is −20 log(2ζ)", CC, 13, weight="bold"))
    X, Y, parts = logframe(80, 335, 540, 150, 0.1, 10, -180, 0, [(0, "0°"), (-90, "−90°"), (-180, "−180°")],
                           xaxis=0, wticks=wt, xlab="ω", xlab_dy=-10)
    o += parts
    for z, col in cols:
        if z in (0.2, 0.5):
            continue
        o.append(P([(X(w), Y(-math.degrees(math.atan2(2 * z * w, 1 - w * w)))) for w in ws], col, 1.8))
    o.append(T(X(1) + 8, Y(-90) - 8, "every ζ: −90° at ωn", CC, 11, anchor="start"))
    o.append(T(X(0.12), Y(-130), "small ζ: phase drops almost as a step at ωn", RED, 11, anchor="start"))
    o.append(T(350, 300, "Phase of the quadratic pole", CC, 13, weight="bold"))
    write("ct5-quad-peak", svg(700, 500, "\n".join(o)))


def fig_bode_build():
    o = []
    X, Y, parts = logframe(80, 45, 500, 230, 0.1, 100, -80, 50,
                           [(40, "40"), (20, "20"), (0, "0 dB"), (-20, "−20"), (-40, "−40"), (-60, "−60"), (-80, "−80")],
                           xaxis=0, xlab="ω", xlab_dy=-10)
    o += parts
    ws = logspace(0.1, 100, 200)
    box = (79, 44, 581, 276)
    o.append(P([(X(w), Y(20)) for w in ws], ORANGE, 1.8, "6 4"))
    o.append(PC([(X(w), Y(-20 * math.log10(w))) for w in ws], box, GREEN, 1.8, "6 4"))
    o.append(PC([(X(w), Y(min(0, -20 * math.log10(w)))) for w in ws], box, PURPLE, 1.8, "6 4"))
    o.append(PC([(X(w), Y(min(0, -20 * math.log10(w / 10)))) for w in ws], box, TEAL, 1.8, "6 4"))
    pts = [(0.1, 40), (1, 20), (10, -20), (100, -80)]
    o.append(P([(X(w), Y(d)) for w, d in pts], BLUE, 3.0))
    for w, d in pts[1:3]:
        o.append(fk.dot(X(w), Y(d), 4, BLUE))
    o.append(T(X(0.12), Y(47), "sum: 40 dB at 0.1, 20 dB at 1, −20 dB at 10, −80 dB at 100", BLUE, 11, anchor="start"))
    o.append(T(330, 22, "Magnitude of G(s) = 10 / (s(1 + s)(1 + s/10)), built from its four pieces", CC, 13, weight="bold"))
    leg = [(ORANGE, "10 → +20 dB", "6 4", 1.8), (GREEN, "1/s → −20 dB/dec, 0 dB at ω = 1", "6 4", 1.8),
           (PURPLE, "1/(1 + s): corner at 1", "6 4", 1.8), (TEAL, "1/(1 + s/10): corner at 10", "6 4", 1.8),
           (BLUE, "sum (add the dB values)", None, 3.0)]
    lx, ly = 620, 60
    for k, (col, lab, dash, wd) in enumerate(leg):
        o.append(fk.cline(lx, ly + k * 22, lx + 26, ly + k * 22, col, wd, dash))
        o.append(T(lx + 32, ly + k * 22, lab, CC, 10, anchor="start"))
    X, Y, parts = logframe(80, 330, 500, 200, 0.1, 100, -270, 0, [(0, "0°"), (-90, "−90°"), (-180, "−180°"), (-270, "−270°")],
                           xaxis=0, xlab="ω", xlab_dy=-10)
    o += parts
    o.append(P([(X(w), Y(-90)) for w in ws], GREEN, 1.8, "6 4"))
    o.append(P([(X(w), Y(-math.degrees(math.atan(w)))) for w in ws], PURPLE, 1.8, "6 4"))
    o.append(P([(X(w), Y(-math.degrees(math.atan(w / 10)))) for w in ws], TEAL, 1.8, "6 4"))
    o.append(P([(X(w), Y(-90 - math.degrees(math.atan(w)) - math.degrees(math.atan(w / 10)))) for w in ws], BLUE, 3.0))
    o.append(fk.cline(X(0.1), Y(-180), X(100), Y(-180), GRAY, 1.0, "4 4"))
    wp = math.sqrt(10)
    o.append(fk.dot(X(wp), Y(-180), 4.5, RED))
    o.append(T(X(wp) - 8, Y(-180) + 16, "sum reaches −180° at ω = √10 = 3.16", RED, 11, anchor="end"))
    o.append(T(X(0.12), Y(-240), "sum = −90° − tan⁻¹ω − tan⁻¹(ω/10)", BLUE, 11, anchor="start"))
    o.append(T(330, 310, "Phase: add the angles of the same pieces (the constant 10 adds 0°)", CC, 13, weight="bold"))
    write("ct5-bode-build", svg(870, 550, "\n".join(o)))


def fig_bode_read():
    o = []
    specs = [
        ("Type 0: starts flat", lambda w: 20 if w < 2 else 20 - 20 * math.log10(w / 2), None,
         ["flat level = 20 log K", "20 dB → K = 10"]),
        ("Type 1: starts at −20 dB/dec", lambda w: 20 - 20 * math.log10(w) if w < 20 else -6.02 - 40 * math.log10(w / 20),
         lambda w: 20 - 20 * math.log10(w), ["low-ω line meets 0 dB", "at ω = K → K = 10"]),
        ("Type 2: starts at −40 dB/dec", lambda w: 40 - 40 * math.log10(w) if w < 30 else -19.1 - 60 * math.log10(w / 30),
         lambda w: 40 - 40 * math.log10(w), ["low-ω line meets 0 dB", "at ω = √K → K = 100"]),
    ]
    for k, (title, f, ext, notes) in enumerate(specs):
        ox, oy = 50 + k * 245, 50
        X, Y, parts = logframe(ox, oy, 185, 150, 0.1, 100, -40, 50, [(40, "40"), (20, "20"), (0, "0"), (-20, "−20"),
                                                                     (-40, "−40")], xaxis=0,
                               wticks=[(0.1, ""), (1, "1"), (10, "10"), (100, "")], xlab="", xlab_dy=-9)
        o += parts
        box = (ox - 1, oy - 1, ox + 186, oy + 151)
        ws = logspace(0.1, 100, 200)
        if ext:
            o.append(PC([(X(w), Y(ext(w))) for w in ws], box, GREEN, 1.4, "5 4"))
            o.append(fk.dot(X(10), Y(0), 4.5, GREEN))
        o.append(PC([(X(w), Y(f(w))) for w in ws], box, BLUE, 2.6))
        o.append(T(ox + 92, oy - 24, title, CC, 12, weight="bold"))
        o.append(fk.lines(ox + 92, oy + 172, notes, 11, color=GREEN if ext else BLUE))
    write("ct5-bode-read", svg(780, 250, "\n".join(o)))


# ---------------------------------------------------------------- lesson 3

def fig_polar_types():
    o = []
    # type 0
    X, Y, parts = cplane(95, 100, 150, -0.35, 1.25, -0.75, 0.35)
    o += parts
    ws = logspace(0.001, 200, 400)
    z = [1 / ((1 + 1j * w) * (1 + 0.5j * w)) for w in ws]
    pts = [(X(v.real), Y(v.imag)) for v in z]
    o.append(P(pts, BLUE, 2.4))
    o.append(arrow_on(pts, 160, BLUE))
    o.append(fk.dot(X(1), Y(0), 4, BLUE))
    o.append(T(X(1), Y(0) - 14, "ω = 0: K = 1", BLUE, 11))
    o.append(T(X(0.08), Y(0) - 14, "ω → ∞", BLUE, 11, anchor="start"))
    o.append(T(130, 22, "Type 0: 1/((1 + s)(1 + 0.5s))", CC, 12, weight="bold"))
    o.append(fk.lines(130, 248, ["starts at the finite point K", "on the +Re axis, ends at", "the origin along −180°"], 11))
    # type 1
    X, Y, parts = cplane(390, 78, 80, -1.45, 0.4, -1.75, 0.35)
    o += parts
    z = [1 / (1j * w * (1 + 1j * w)) for w in ws]
    pts = [(X(v.real), Y(v.imag)) for v in z]
    box = (X(-1.45), Y(0.35), X(0.4), Y(-1.75))
    o.append(PC(pts, box, BLUE, 2.4))
    seg = clip_segments(pts, *box)[0]
    o.append(arrow_on(seg, len(seg) // 3, BLUE))
    o.append(fk.cline(X(-1), Y(0.2), X(-1), Y(-1.75), GRAY, 1.1, "4 4"))
    o.append(T(X(-1) - 4, Y(-1.6), "Re = −1", GRAY, 10, anchor="end"))
    o.append(T(X(-0.7) + 4, Y(-1.68), "ω → 0: from far below", BLUE, 10, anchor="start"))
    o.append(T(X(-0.2), Y(0) - 12, "ω → ∞", BLUE, 10))
    o.append(T(390, 22, "Type 1: 1/(s(1 + s))", CC, 12, weight="bold"))
    o.append(fk.lines(390, 248, ["starts at infinity along −90°", "(near the line Re = −T = −1),", "ends at the origin along −180°"], 11))
    # type 2
    X, Y, parts = cplane(700, 210, 75, -2.1, 0.3, -0.3, 1.6)
    o += parts
    z = [1 / ((1j * w) ** 2 * (1 + 1j * w)) for w in ws]
    pts = [(X(v.real), Y(v.imag)) for v in z]
    box = (X(-2.1), Y(1.6), X(0.3), Y(-0.3))
    o.append(PC(pts, box, BLUE, 2.4))
    seg = clip_segments(pts, *box)[0]
    o.append(arrow_on(seg, len(seg) // 4, BLUE))
    o.append(T(X(-2.05), Y(1.45), "ω → 0: from far left", BLUE, 10, anchor="start"))
    o.append(T(X(0) + 6, Y(0.3), "ω → ∞", BLUE, 10, anchor="start"))
    o.append(T(630, 22, "Type 2: 1/(s²(1 + s))", CC, 12, weight="bold"))
    o.append(fk.lines(630, 248, ["starts at infinity along −180°", "(slightly above the axis), ends", "at the origin along −270°"], 11))
    write("ct5-polar-types", svg(760, 300, "\n".join(o)))


def fig_nyquist_contour():
    o = []
    for k in range(2):
        cx, cy, R = 150 + k * 360, 190, 120
        o.append(fk.cline(cx - 130, cy, cx + 160, cy, CC, 1.2))
        o.append(arrow_head(cx + 162, cy, "right"))
        o.append(fk.cline(cx, cy + 145, cx, cy - 140, CC, 1.2))
        o.append(arrow_head(cx, cy - 142, "up"))
        o.append(T(cx + 158, cy + 13, "σ", CC, 11, anchor="end"))
        o.append(T(cx + 8, cy - 136, "jω", CC, 11, anchor="start"))
        o.append(path_fill_rhp(cx, cy, R))
        if k == 0:
            o.append(fk.cline(cx, cy + R, cx, cy - R, BLUE, 2.6))
            o.append(fk.vec(cx, cy + 40, cx, cy - 40, BLUE, 2.6, head=11))
            o.append(T(cx - 8, cy - 60, "jω axis:", BLUE, 11, anchor="end"))
            o.append(T(cx - 8, cy - 45, "−j∞ up to +j∞", BLUE, 11, anchor="end"))
            o.append(T(150, 22, "(a) the Nyquist contour", CC, 13, weight="bold"))
            o.append(fk.lines(150, 365, ["It encloses the whole right half-plane", "and is travelled clockwise."], 11))
        else:
            e = 22
            o.append(fk.cline(cx, cy + R, cx, cy + e, BLUE, 2.6))
            o.append(fk.cline(cx, cy - e, cx, cy - R, BLUE, 2.6))
            o.append(fk.path(f"M {cx:.1f} {cy + e:.1f} A {e} {e} 0 0 0 {cx:.1f} {cy - e:.1f}", BLUE, 2.6))
            o.append(fk.vec(cx, cy - 50, cx, cy - 80, BLUE, 2.6, head=11))
            o.append(xmark(cx, cy, RED, 5))
            o.append(T(cx - 8, cy + 18, "pole at 0", RED, 11, anchor="end"))
            o.append(fk.vec(cx + 60, cy + 55, cx + e + 3, cy + 8, CC, 1.2, head=6))
            o.append(fk.lines(cx + 62, cy + 68, ["small semicircle,", "radius ε"], 11, anchor="start"))
            o.append(T(510, 22, "(b) a pole on the jω axis is stepped around", CC, 13, weight="bold"))
            o.append(fk.lines(510, 365, ["The detour keeps the pole outside the contour,", "so it is not counted in P."], 11))
        o.append(fk.path(f"M {cx:.1f} {cy - R:.1f} A {R} {R} 0 0 1 {cx:.1f} {cy + R:.1f}", BLUE, 2.6))
        ax, ay = cx + R * math.cos(math.radians(30)), cy - R * math.sin(math.radians(30))
        bx, by = cx + R * math.cos(math.radians(20)), cy - R * math.sin(math.radians(20))
        o.append(fk.vec(ax, ay, bx, by, BLUE, 2.6, head=11))
        o.append(T(cx + R * 0.72 + 10, cy - R * 0.72 - 8, "radius R → ∞", BLUE, 11, anchor="start"))
        o.append(T(cx + 62, cy - 30, "right half-plane", GREEN, 11))
    write("ct5-nyquist-contour", svg(720, 400, "\n".join(o)))


def path_fill_rhp(cx, cy, R):
    return (f'<path d="M {cx:.1f} {cy - R:.1f} A {R} {R} 0 0 1 {cx:.1f} {cy + R:.1f} Z" fill="{GREEN}" '
            f'fill-opacity="0.08" stroke="none"/>')


def fig_argument_principle():
    o = []
    for k in range(2):
        cx, cy = 190 + k * 360, 175
        rx, ry = 110, 85
        o.append(fk.path(f"M {cx - rx:.1f} {cy:.1f} A {rx} {ry} 0 1 1 {cx + rx:.1f} {cy:.1f} A {rx} {ry} 0 1 1 {cx - rx:.1f} {cy:.1f}",
                         BLUE, 2.4))
        for ang in (90, 270):
            a1, a2 = math.radians(ang + 8), math.radians(ang - 8)
            o.append(fk.vec(cx + rx * math.cos(a1), cy - ry * math.sin(a1), cx + rx * math.cos(a2), cy - ry * math.sin(a2),
                            BLUE, 2.4, head=10))
        zx, zy = (cx - 15, cy + 10) if k == 0 else (cx - rx - 70, cy + 15)
        for j in range(12):
            a = math.radians(j * 30 + 10)
            px, py = cx + rx * math.cos(a), cy - ry * math.sin(a)
            o.append(fk.vec(zx, zy, px, py, GREEN, 1.3, head=7))
        o.append(omark(zx, zy, RED))
        if k == 0:
            o.append(T(zx, zy + 18, "zero inside", RED, 11))
            o.append(T(190, 22, "(a) the zero is inside the contour", CC, 13, weight="bold"))
            o.append(fk.lines(190, 292, ["Walk s once round the contour (clockwise).", "The green arrow from the zero to s points",
                                         "every way in turn: it makes one full turn, −360°."], 11))
        else:
            o.append(T(zx, zy + 18, "zero outside", RED, 11))
            o.append(T(550, 22, "(b) the zero is outside the contour", CC, 13, weight="bold"))
            o.append(fk.lines(550, 292, ["The arrow only swings up and down inside", "a fan and comes back where it",
                                         "started: net turn 0."], 11))
    o.append(T(370, 352, "A pole inside also makes a full turn, but in the opposite sense, because a pole divides.", CC, 12,
               weight="bold"))
    write("ct5-argument-principle", svg(740, 370, "\n".join(o)))


def nyq_branch(K, ws):
    return [K / (1j * w * (1j * w + 1) * (1j * w + 2)) for w in ws]


def fig_shift_count():
    o = []
    K = 12.0
    ws = logspace(0.25, 200, 500)
    zp = nyq_branch(K, ws)
    zn = [v.conjugate() for v in zp]
    for k, shift in enumerate((0.0, 1.0)):
        cx = 260 + k * 360 - shift * 70
        X, Y, parts = cplane(cx, 170, 70, -3.2 + shift, 0.6 + shift, -1.8, 1.8)
        o += parts
        box = (X(-3.2 + shift), Y(1.8), X(0.6 + shift), Y(-1.8))
        pp = [(X(v.real + shift), Y(v.imag)) for v in zp]
        pn = [(X(v.real + shift), Y(v.imag)) for v in zn]
        o.append(PC(pp, box, BLUE, 2.2))
        o.append(PC(pn, box, BLUE, 1.8, "6 4"))
        crit = X(-1 + shift)
        o.append(fk.cline(crit, 170, X(-3.2 + shift), 170, RED, 2.0, "2 3"))
        o.append(fk.dot(crit, 170, 5, RED))
        for v in (-2 + shift,):
            o.append(fk.circle(X(v), 170, 7, ORANGE, None, width=2))
        if k == 0:
            o.append(T(crit + 2, 154, "−1", RED, 12, anchor="start"))
            o.append(T(170, 22, "GH plane: count turns around −1", CC, 13, weight="bold"))
        else:
            o.append(T(crit + 4, 154, "0", RED, 12, anchor="start"))
            o.append(T(530, 22, "1 + GH plane: the same curve moved 1 to the right", CC, 13, weight="bold"))
        o.append(T(X(-2 + shift), 152, "2 crossings", ORANGE, 11))
        o.append(T(X(-2.9 + shift), 196, "ray", RED, 10))
    o.append(T(360, 335, "K/(s(s + 1)(s + 2)) with K = 12. Both branches cross the ray from the critical point going upward,", CC, 11))
    o.append(T(360, 352, "and on the left of the point that is a clockwise turn: N = 2 (solid: ω > 0, dashed: ω < 0).", CC, 11))
    write("ct5-shift-count", svg(720, 370, "\n".join(o)))


def fig_indent_arc():
    o = []
    X, Y, parts = cplane(150, 165, 1, -110, 150, -130, 130, "σ", "jω")
    o += parts
    e = 70
    o.append(fk.path(f"M {X(0):.1f} {Y(-e):.1f} A {e} {e} 0 0 0 {X(0):.1f} {Y(e):.1f}", BLUE, 2.6))
    o.append(fk.vec(X(e * math.cos(math.radians(-20))), Y(e * math.sin(math.radians(-20))),
                    X(e * math.cos(math.radians(10))), Y(e * math.sin(math.radians(10))), BLUE, 2.6, head=11))
    o.append(xmark(X(0), Y(0), RED, 6))
    for lab, (a, b), anc in (("A: s = −jε", (0, -e), "end"), ("B: s = +ε", (e, 0), "start"), ("C: s = +jε", (0, e), "end")):
        o.append(fk.dot(X(a), Y(b), 4, BLUE))
        o.append(T(X(a) + (8 if anc == "start" else -8), Y(b) - 10, lab, BLUE, 11, anchor=anc))
    o.append(T(150, 22, "s-plane, close to the pole at 0", CC, 13, weight="bold"))
    o.append(fk.lines(150, 318, ["s goes A → B → C (angle −90° → 0° → +90°)", "on a tiny circle of radius ε"], 11))
    X, Y, parts = cplane(470, 165, 1, -120, 220, -135, 135, "Re", "Im")
    o += parts
    R = 120
    o.append(fk.path(f"M {X(0):.1f} {Y(R):.1f} A {R} {R} 0 0 1 {X(0):.1f} {Y(-R):.1f}", ORANGE, 2.6))
    o.append(fk.vec(X(R * math.cos(math.radians(30))), Y(R * math.sin(math.radians(30))),
                    X(R * math.cos(math.radians(15))), Y(R * math.sin(math.radians(15))), ORANGE, 2.6, head=11))
    for lab, (a, b), anc in (("A′: +j(K/ε)", (0, R), "end"), ("B′: K/ε", (R, 0), "start"), ("C′: −j(K/ε)", (0, -R), "end")):
        o.append(fk.dot(X(a), Y(b), 4, ORANGE))
        o.append(T(X(a) + (8 if anc == "start" else -8), Y(b) - 10 if b >= 0 else Y(b) + 12, lab, ORANGE, 11, anchor=anc))
    o.append(T(540, 22, "GH plane: GH ≈ K/s on the tiny circle", CC, 13, weight="bold"))
    o.append(fk.lines(540, 318, ["a huge half-circle, radius K/ε → ∞,", "swept clockwise through the right"], 11))
    write("ct5-indent-arc", svg(720, 345, "\n".join(o)))


def full_nyquist_panel(K, cx, cy, sc, xr, yr, title, color, lab_dy=16, fr=(0.35, 0.65)):
    o = []
    X, Y, parts = cplane(cx, cy, sc, xr[0], xr[1], yr[0], yr[1])
    o += parts
    ws = logspace(0.02, 300, 700)
    zp = nyq_branch(K, ws)
    box = (X(xr[0]), Y(yr[1]), X(xr[1]), Y(yr[0]))
    pp = [(X(v.real), Y(v.imag)) for v in zp]
    pn = [(X(v.real), Y(-v.imag)) for v in zp]
    sp = clip_segments(pp, *box)
    sn = clip_segments(pn, *box)
    o.append("\n".join(P(s, color, 2.4) for s in sp))
    o.append("\n".join(P(s, color, 1.8, "6 4") for s in sn))
    s0 = sp[0]
    o.append(arrow_frac(s0, fr[0], color))
    n0 = sn[0]
    o.append(arrow_frac(list(reversed(n0)), fr[1], color))
    # closing arc at infinity: from the top exit (w = 0-) round the right to the bottom exit (w = 0+)
    tx, ty = n0[0]
    bx, by = s0[0]
    xr_px = X(xr[1]) + 30
    o.append(fk.path(f"M {tx:.1f} {ty:.1f} C {xr_px:.1f} {ty - 30:.1f} {xr_px:.1f} {by + 30:.1f} {bx:.1f} {by:.1f}", ORANGE,
                     1.8, dash="3 4"))
    mx = 0.125 * tx + 0.75 * xr_px + 0.125 * bx
    o.append(fk.vec(mx, (ty + by) / 2 - 16, mx, (ty + by) / 2 + 2, ORANGE, 1.8, head=9))
    o.append(T(mx + 8, (ty + by) / 2 - 30, "arc at ∞", ORANGE, 10, anchor="start"))
    o.append(fk.dot(X(-1), Y(0), 5, RED))
    o.append(T(X(-1), Y(0) + lab_dy, "−1", RED, 12))
    xc = -K / 6
    o.append(fk.dot(X(xc), Y(0), 3.5, color))
    o.append(T(cx - 150 + 160, 26, title, CC, 13, weight="bold"))
    return o, X, Y


def fig_nyquist_full():
    o = []
    a, X, Y = full_nyquist_panel(3.0, 230, 190, 85, (-2.6, 1.0), (-1.8, 1.8), "K = 3: crosses at −0.5", GREEN)
    o += a
    o.append(T(X(-0.5), Y(0) - 14, "−0.5", GREEN, 11))
    o.append(fk.lines(240, 370, ["−1 is outside every loop: N = 0", "P = 0, so Z = 0: stable"], 12, color=GREEN))
    a, X, Y = full_nyquist_panel(12.0, 600, 190, 85, (-3.2, 1.0), (-1.8, 1.8), "K = 12: crosses at −2", RED, lab_dy=-14, fr=(0.15, 0.88))
    o += a
    o.append(T(X(-2), Y(0) - 14, "−2", RED, 11))
    o.append(fk.lines(600, 370, ["−1 is wrapped twice clockwise: N = 2", "P = 0, so Z = 2: unstable"], 12, color=RED))
    o.append(T(420, 410, "K/(s(s + 1)(s + 2)): solid ω > 0, dashed ω < 0 (mirror), dotted arc = image of the small detour at s = 0",
               CC, 11))
    write("ct5-nyquist-full", svg(840, 425, "\n".join(o)))


def fig_nyquist_rhp():
    o = []
    X, Y, parts = cplane(540, 175, 115, -2.5, 0.5, -1.25, 1.25)
    o += parts
    for K, col, dash in ((2.0, BLUE, None), (0.5, ORANGE, "6 4")):
        ws = [math.tan(math.radians(-89.5 + 179 * k / 400)) for k in range(401)]
        pts = [(X((K / (1j * w - 1)).real), Y((K / (1j * w - 1)).imag)) for w in ws]
        o.append(P(pts, col, 2.4, dash))
        o.append(arrow_on(pts, 300, col, head=11))
        o.append(arrow_on(pts, 100, col, head=11))
    o.append(fk.dot(X(-1), Y(0), 5, RED))
    o.append(T(X(-1), Y(0) + 16, "−1", RED, 12))
    o.append(T(X(-2) - 6, Y(0) + 14, "−2", BLUE, 11, anchor="end"))
    o.append(T(X(-0.5) - 8, Y(0) + 14, "−0.5", ORANGE, 11, anchor="end"))
    o.append(T(X(-1), Y(1.0) - 16, "K = 2: one anticlockwise turn around −1, N = −1", BLUE, 12))
    o.append(T(X(-1), Y(-1.0) + 16, "K = 0.5: small circle, −1 outside, N = 0", ORANGE, 12))
    o.append(fk.lines(20, 130, ["G(s) = K/(s − 1)", "open-loop pole at +1: P = 1", "", "K = 2: Z = −1 + 1 = 0, stable",
                                 "K = 0.5: Z = 0 + 1 = 1, unstable"], 12, anchor="start", color=CC))
    write("ct5-nyquist-rhp", svg(700, 345, "\n".join(o)))


# ---------------------------------------------------------------- lesson 4

def fig_gain_scaling():
    o = []
    X, Y, parts = cplane(560, 90, 140, -2.3, 0.35, -1.5, 0.5)
    o += parts
    ws = logspace(0.3, 100, 500)
    box = (X(-2.3), Y(0.5), X(0.35), Y(-1.5))
    for K, col, lab in ((3, GREEN, "K = 3: −0.5, stable"), (6, ORANGE, "K = 6: through −1, marginal"),
                        (10, RED, "K = 10: −1.67, unstable")):
        pts = [(X(v.real), Y(v.imag)) for v in nyq_branch(K, ws)]
        o.append(PC(pts, box, col, 2.4))
        o.append(fk.dot(X(-K / 6), Y(0), 4.5, col))
    o.append(fk.circle(X(-1), Y(0), 8, CC, None, width=1.6))
    o.append(T(X(-1), Y(0) - 18, "−1", CC, 12, weight="bold"))
    o.append(T(X(-0.5), Y(0) + 14, "−0.5", GREEN, 10))
    o.append(T(X(-1.667), Y(0) - 14, "−1.67", RED, 10))
    o.append(fk.lines(40, 260, ["K = 3: crosses at −0.5, stable", "K = 6: passes through −1, marginal", "K = 10: crosses at −1.67, unstable"],
                      12, anchor="start"))
    o.append(T(40, 330, "Raising K stretches every point outward along its own ray; the angles do not change.", CC, 12,
               anchor="start"))
    o.append(T(40, 30, "K/(s(s + 1)(s + 2)), ω > 0", CC, 13, anchor="start", weight="bold"))
    write("ct5-gain-scaling", svg(640, 350, "\n".join(o)))


def fig_margins_polar():
    o = []
    X, Y, parts = cplane(360, 150, 190, -1.4, 0.35, -1.3, 0.55)
    o += parts
    box = (X(-1.4), Y(0.55), X(0.35), Y(-1.3))
    circ = [(X(math.cos(t * math.pi / 180)), Y(math.sin(t * math.pi / 180))) for t in range(0, 361, 2)]
    o.append(PC(circ, box, GRAY, 1.2, "5 4"))
    o.append(T(X(-0.62), Y(-0.75), "unit circle: |GH| = 1", GRAY, 11, anchor="start"))
    ws = logspace(0.3, 100, 500)
    pts = [(X(v.real), Y(v.imag)) for v in nyq_branch(3, ws)]
    o.append(PC(pts, box, BLUE, 2.6))
    o.append(fk.dot(X(-1), Y(0), 5, RED))
    o.append(T(X(-1) - 6, Y(0) - 12, "−1", RED, 12, anchor="end"))
    o.append(fk.dot(X(-0.5), Y(0), 5, ORANGE))
    o.append(fk.vec(X(-0.5), Y(0.12), X(0), Y(0.12), ORANGE, 1.6, head=7))
    o.append(fk.vec(X(0), Y(0.12), X(-0.5), Y(0.12), ORANGE, 1.6, head=7))
    o.append(T(X(-0.25), Y(0.12) - 12, "a = 0.5", ORANGE, 11))
    o.append(T(X(-0.42), Y(-0.33), "phase crossover (ω = 1.41)", ORANGE, 11, anchor="start"))
    o.append(fk.vec(X(-0.38), Y(-0.28), X(-0.48), Y(-0.04), ORANGE, 1.1, head=6))
    ang = -159.96
    px, py = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    o.append(fk.cline(X(0), Y(0), X(px), Y(py), GREEN, 1.4, "4 3"))
    o.append(fk.dot(X(px), Y(py), 5, GREEN))
    r = 110
    o.append(fk.path(f"M {X(0) - r:.1f} {Y(0):.1f} A {r} {r} 0 0 0 {X(0) + r * px:.1f} {Y(0) - r * py:.1f}", GREEN, 2.4))
    o.append(T(X(-0.76), Y(0.1), "PM = 20°", GREEN, 12, weight="bold"))
    o.append(T(X(px) + 10, Y(py) + 16, "gain crossover (ω = 0.97)", GREEN, 11, anchor="start"))
    o.append(fk.lines(590, 70, ["GM = 1/a = 1/0.5 = 2", "(6 dB): K can be doubled", "before the crossing", "reaches −1."], 12,
                      color=ORANGE))
    o.append(fk.lines(590, 190, ["PM = 20°: the plot can", "be turned 20° more", "(extra lag) before the", "point on the unit circle",
                                 "lands on −1."], 12, color=GREEN))
    o.append(T(260, 22, "3/(s(s + 1)(s + 2)) near −1", CC, 13, weight="bold"))
    write("ct5-margins-polar", svg(720, 410, "\n".join(o)))


def fig_pm_zeta():
    o = []
    X, Y, parts = fk.axes(70, 40, 480, 230, 0, 1, 0, 90, "ζ", "PM (degrees)")
    o += parts
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        o.append(fk.cline(X(v), Y(0) - 3, X(v), Y(0) + 3, CC, 1.2))
        o.append(T(X(v), Y(0) + 13, f"{v:g}", CC, 10))
    for v in (30, 60, 90):
        o.append(fk.cline(X(0) - 3, Y(v), X(0) + 3, Y(v), CC, 1.2))
        o.append(T(X(0) - 6, Y(v), str(v), CC, 10, anchor="end"))
    o.append(fk.rbox(X(0), Y(90), X(0.6), Y(0), GREEN, GREEN, op=0.07, width=0))
    o.append(T(X(0.3), Y(84), "rule is good here (PM up to about 60°)", GREEN, 11))

    def pm(z):
        if z <= 0:
            return 0.0
        u = math.sqrt(math.sqrt(1 + 4 * z ** 4) - 2 * z * z)
        return math.degrees(math.atan(2 * z / u))
    o.append(P(fk.curve(pm, 0, 1, X, Y, 200), BLUE, 2.6))
    o.append(P(fk.curve(lambda z: 100 * z, 0, 0.9, X, Y, 10), RED, 2.0, "6 4"))
    for z in (0.2, 0.4, 0.6, 0.8):
        o.append(fk.dot(X(z), Y(pm(z)), 4, BLUE))
    o.append(T(X(0.8) + 8, Y(pm(0.8)) + 14, f"ζ = 0.8: exact {pm(0.8):.0f}°", BLUE, 11, anchor="start"))
    o.append(T(X(0.84), Y(87), "rule: PM = 100ζ", RED, 11, anchor="end"))
    o.append(T(X(0.62) + 8, Y(42), "exact second-order curve", BLUE, 11, anchor="start"))
    o.append(T(310, 305, "The exact curve bends over; the straight line 100ζ hugs it up to about ζ = 0.6.", CC, 12))
    write("ct5-pm-zeta", svg(620, 320, "\n".join(o)))


def fig_delay_pm():
    o = []
    K = math.pi / 3
    X, Y, parts = logframe(90, 45, 480, 140, 0.1, 10, -20, 22, [(20, "20"), (0, "0 dB"), (-20, "−20")], xaxis=0, xlab="ω",
                           xlab_dy=-10)
    o += parts
    ws = logspace(0.1, 10, 200)
    o.append(P([(X(w), Y(db(K / w))) for w in ws], BLUE, 2.6))
    o.append(fk.dot(X(K), Y(0), 4.5, BLUE))
    o.append(T(X(K) + 10, Y(0) - 12, "ωgc = K = 1.05", BLUE, 11, anchor="start"))
    o.append(T(X(0.12), Y(-12), "|K/ω|: the same with or without the delay", BLUE, 11, anchor="start"))
    o.append(T(330, 22, "G(s) = K e^(−s)/s with K = π/3", CC, 13, weight="bold"))
    X, Y, parts = logframe(90, 235, 480, 210, 0.1, 10, -270, 0, [(0, "0°"), (-90, "−90°"), (-180, "−180°"), (-270, "−270°")],
                           xaxis=0, xlab="ω", xlab_dy=-10)
    o += parts
    box = (89, 234, 571, 446)
    o.append(P([(X(w), Y(-90)) for w in ws], GREEN, 2.4))
    o.append(PC([(X(w), Y(-90 - math.degrees(w))) for w in ws], box, RED, 2.4))
    o.append(fk.cline(X(0.1), Y(-180), X(10), Y(-180), GRAY, 1.0, "4 4"))
    o.append(fk.cline(X(K), Y(0), X(K), Y(-270), CC, 1.0, "3 4"))
    o.append(fk.vec(X(K) - 10, Y(-180), X(K) - 10, Y(-90), GREEN, 1.8, head=7))
    o.append(T(X(K) - 16, Y(-135), "PM = 90° (no delay)", GREEN, 11, anchor="end"))
    pd = -90 - math.degrees(K)
    o.append(fk.vec(X(K) + 10, Y(-180), X(K) + 10, Y(pd), RED, 1.8, head=7))
    o.append(T(X(K) - 16, Y(-200), "PM = 30° with delay", RED, 11, anchor="end"))
    o.append(T(X(3.2), Y(-235), "with delay: −90° − 57.3ω", RED, 11, anchor="start"))
    o.append(T(X(0.12), Y(-78), "no delay: −90° at every ω", GREEN, 11, anchor="start"))
    o.append(T(330, 470, "The delay takes ωgc × T = 1.05 rad = 60° off the phase at ωgc, so PM falls from 90° to 30°.", CC, 12))
    write("ct5-delay-pm", svg(660, 490, "\n".join(o)))


def fig_gm_infinite():
    o = []
    X, Y, parts = cplane(300, 70, 60, -4.6, 0.6, -3.4, 0.6)
    o += parts
    ws = logspace(0.05, 100, 500)
    box = (X(-4.6), Y(0.6), X(0.6), Y(-3.4))
    for K, col in ((1, BLUE), (4, PURPLE)):
        pts = [(X((K / (1j * w * (1j * w + 1))).real), Y((K / (1j * w * (1j * w + 1))).imag)) for w in ws]
        o.append(PC(pts, box, col, 2.4))
    o.append(fk.dot(X(-1), Y(0), 5, RED))
    o.append(T(X(-1), Y(0) - 14, "−1", RED, 12))
    o.append(T(X(-1.15), Y(-2.6), "K = 1", BLUE, 11, anchor="end"))
    o.append(T(X(-4) + 6, Y(-3.0), "K = 4", PURPLE, 11, anchor="start"))
    o.append(fk.lines(170, 300, ["Both curves reach the origin hugging the", "negative real axis from below, but never",
                                 "cross it: no phase crossover, GM = ∞."], 11))
    o.append(T(170, 26, "Polar plots of K/(s(s + 1))", CC, 13, weight="bold"))
    X, Y, parts = logframe(420, 70, 280, 200, 0.01, 100, -190, -80, [(-90, "−90°"), (-135, "−135°"), (-180, "−180°")],
                           xaxis=-80, xlab="ω", xlab_dy=-10)
    o += parts
    ws = logspace(0.01, 100, 200)
    o.append(fk.cline(X(0.01), Y(-180), X(100), Y(-180), RED, 1.4, "5 4"))
    o.append(P([(X(w), Y(-90 - math.degrees(math.atan(w)))) for w in ws], BLUE, 2.6))
    o.append(T(X(0.015), Y(-172), "−180° is only reached at ω = ∞", RED, 11, anchor="start"))
    o.append(T(X(0.012), Y(-125), "−90° − tan⁻¹ω", BLUE, 11, anchor="start"))
    o.append(T(560, 26, "Its phase (any K)", CC, 13, weight="bold"))
    write("ct5-gm-infinite", svg(730, 360, "\n".join(o)))


FIGS_NEW = {
    "ct5-transient-dies": fig_transient_dies, "ct5-pole-vectors": fig_pole_vectors,
    "ct5-resonance-curves": fig_resonance_curves, "ct5-bandwidth-risetime": fig_bandwidth_risetime,
    "ct5-minphase": fig_minphase, "ct5-allpass-delay": fig_allpass_delay,
    "ct5-bode-blocks": fig_bode_blocks, "ct5-pole-corner": fig_pole_corner, "ct5-quad-peak": fig_quad_peak,
    "ct5-bode-build": fig_bode_build, "ct5-bode-read": fig_bode_read,
    "ct5-polar-types": fig_polar_types, "ct5-nyquist-contour": fig_nyquist_contour,
    "ct5-argument-principle": fig_argument_principle, "ct5-shift-count": fig_shift_count,
    "ct5-indent-arc": fig_indent_arc, "ct5-nyquist-full": fig_nyquist_full, "ct5-nyquist-rhp": fig_nyquist_rhp,
    "ct5-gain-scaling": fig_gain_scaling, "ct5-margins-polar": fig_margins_polar, "ct5-pm-zeta": fig_pm_zeta,
    "ct5-delay-pm": fig_delay_pm, "ct5-gm-infinite": fig_gm_infinite,
}


FIGS = {"ct5-sine": fig_sine, "ct5-bode": fig_bode, "ct5-nyquist": fig_nyquist, "ct5-margins": fig_margins}
FIGS.update(FIGS_NEW)


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
