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


FIGS = {"ct5-sine": fig_sine, "ct5-bode": fig_bode, "ct5-nyquist": fig_nyquist, "ct5-margins": fig_margins}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
