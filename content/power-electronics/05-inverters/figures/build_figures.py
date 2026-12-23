"""Concept figures for inverters.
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


def steps(levels, x0=0.0):
    """[(width, level), ...] -> points of a stepped wave."""
    pts, x = [], x0
    for w, v in levels:
        pts += [(x, v), (x + w, v)]
        x += w
    return pts


def sq(x, d=0.5):
    """Square wave of period 1: +1 for the first half, -1 for the second (shifted by d periods if wanted)."""
    return 1 if ((x - d + 0.5) % 1) < 0.5 else -1


def pe5_hbfb():
    """Output of the half bridge (+-Vdc/2) and of the full bridge (+-Vdc), with which switches are on."""
    hb = steps([(0.5, 0.5), (0.5, -0.5), (0.5, 0.5), (0.5, -0.5)])
    fb = steps([(0.5, 1), (0.5, -1), (0.5, 1), (0.5, -1)])
    g1, X1, Y1 = cplot([(hb, BLUE, False)], xmax=2.1, ymin=-1.2, ymax=1.2, w=330, h=170, ox=10, oy=30, xlabel="ωt", label_origin=False,
                       xticks=[(0.5, "π"), (1, "2π")], yticks=[(0.5, "Vdc/2"), (-0.5, "−Vdc/2")], left=64)
    g2, X2, Y2 = cplot([(fb, RED, False)], xmax=2.1, ymin=-1.2, ymax=1.2, w=330, h=170, ox=350, oy=30, xlabel="ωt", label_origin=False,
                       xticks=[(0.5, "π"), (1, "2π")], yticks=[(1, "Vdc"), (-1, "−Vdc")], left=50)
    o = [g1, g2, ctext(175, 18, "half bridge: vAO", BLUE, 13, italic=False), ctext(515, 18, "full bridge: vAB", RED, 13, italic=False)]
    o += [ctext(X1(0.25), Y1(0.5) - 10, "S1", BLUE, 12, italic=False), ctext(X1(0.75), Y1(-0.5) + 12, "S2", BLUE, 12, italic=False),
          ctext(X2(0.25), Y2(1) - 10, "S1 S2", RED, 12, italic=False), ctext(X2(0.75), Y2(-1) + 12, "S3 S4", RED, 12, italic=False)]
    o.append(ctext(345, 212, "same switching, but the full bridge puts the whole Vdc across the load: twice the voltage", "currentColor", 12, italic=False))
    write("pe5-hbfb", svg(700, 225, "\n".join(o)))


def pe5_rl():
    """Square-wave voltage on an R-L load: the current lags; which devices conduct in each part of the cycle."""
    tau = 0.12
    a = math.exp(-0.5 / tau)
    i0 = (1 - a) / (1 + a)            # steady state: current at the start of a half cycle is -i0
    v = steps([(0.5, 1), (0.5, -1), (0.5, 1), (0.5, -1)])
    cur = []
    for k in range(4):
        sgn = 1 if k % 2 == 0 else -1
        for n in range(41):
            t = n / 80
            cur.append((k * 0.5 + t, sgn * (1 - (1 + i0) * math.exp(-t / tau)) * 0.8))
    g, X, Y = cplot([(v, BLUE, False), (cur, RED, False)], xmax=2.05, ymin=-1.3, ymax=1.3, w=640, h=230, ox=10, oy=30, xlabel="ωt",
                    label_origin=False, xticks=[(0.5, "π"), (1, "2π"), (1.5, "3π"), (2, "4π")], yticks=[(1, "Vdc"), (-1, "−Vdc")], left=50)
    tz = -tau * math.log(1 / (1 + i0))   # where the current crosses zero after a switching
    o = [g]
    for k in range(4):
        x0 = k * 0.5
        lab1, lab2 = (("D1 D2", "S1 S2") if k % 2 == 0 else ("D3 D4", "S3 S4"))
        o += [f'<rect x="{X(x0):.1f}" y="{Y(1.25):.1f}" width="{X(x0 + tz) - X(x0):.1f}" height="{Y(-1.25) - Y(1.25):.1f}" fill="{ORANGE}" opacity="0.13"/>',
              ctext((X(x0) + X(x0 + tz)) / 2, Y(1.18), lab1, ORANGE, 11, italic=False), ctext((X(x0 + tz) + X(x0 + 0.5)) / 2, Y(1.18), lab2, "currentColor", 11, italic=False)]
    o += [ctext(X(0.3), Y(0.45), "vo", BLUE, 13), ctext(X(0.42), Y(0.95), "io", RED, 13)]
    o.append(ctext(330, 252, "shaded: the voltage has reversed but the current has not yet; it flows back to the supply through the diodes", "currentColor", 12, italic=False))
    write("pe5-rl", svg(680, 265, "\n".join(o)))


def pe5_harm():
    """A square wave with its fundamental and third harmonic, and the harmonic spectrum 1, 1/3, 1/5, 1/7..."""
    xs = rng(0, 1, 400)
    sqw = [(x, 1.0 if x < 0.5 else -1.0) for x in xs]
    f1 = [(x, 4 / PI * math.sin(2 * PI * x)) for x in xs]
    f3 = [(x, 4 / (3 * PI) * math.sin(6 * PI * x)) for x in xs]
    g, X, Y = cplot([(sqw, "currentColor", False), (f1, BLUE, False), (f3, GREEN, False)], xmax=1.05, ymin=-1.45, ymax=1.45, w=400, h=220, ox=10, oy=20,
                    xlabel="ωt", label_origin=False, xticks=[(0.5, "π"), (1, "2π")], yticks=[(1, "V"), (4 / PI, "4V/π")], left=50)
    o = [g, ctext(X(0.62), Y(1.2), "fundamental, peak 4V/π", BLUE, 12, italic=False), ctext(X(0.83), Y(0.62), "3rd: 1/3 of it", GREEN, 12, italic=False)]
    # spectrum
    bx, by = 470, 200
    o.append(line(bx, by, bx + 220, by))
    for n in (1, 3, 5, 7, 9, 11):
        x = bx + 15 + (n - 1) * 9.5
        h = 140 / n
        o += [f'<rect x="{x - 6:.1f}" y="{by - h:.1f}" width="12" height="{h:.1f}" fill="{BLUE}" opacity="0.8"/>', ctext(x, by + 13, str(n), "currentColor", 11, italic=False)]
    o += [ctext(bx + 110, 36, "harmonic peaks: 1, 1/3, 1/5, 1/7 ...", "currentColor", 12, italic=False), ctext(bx + 110, by + 30, "order n (only odd n)", "currentColor", 12, italic=False)]
    write("pe5-harm", svg(720, 250, "\n".join(o)))


def pe5_lcur():
    """Square-wave voltage across a pure inductor: a triangular current that lags by 90 degrees; diodes carry the first
    quarter of each half cycle."""
    v = steps([(0.5, 1), (0.5, -1), (0.5, 1), (0.5, -1)])
    i = [(0, -0.8), (0.5, 0.8), (1, -0.8), (1.5, 0.8), (2, -0.8)]
    g, X, Y = cplot([(v, BLUE, False), (i, RED, False)], xmax=2.05, ymin=-1.3, ymax=1.3, w=640, h=220, ox=10, oy=26, xlabel="ωt",
                    label_origin=False, xticks=[(0.25, "π/2"), (0.5, "π"), (1, "2π")], yticks=[(1, "Vdc"), (-1, "−Vdc"), (0.8, "Ip")], left=50)
    o = [g]
    for k in range(4):
        x0 = k * 0.5
        o += [f'<rect x="{X(x0):.1f}" y="{Y(1.25):.1f}" width="{X(x0 + 0.25) - X(x0):.1f}" height="{Y(-1.25) - Y(1.25):.1f}" fill="{ORANGE}" opacity="0.13"/>',
              ctext(X(x0 + 0.125), Y(1.15), "diodes", ORANGE, 11, italic=False), ctext(X(x0 + 0.375), Y(1.15), "switches", "currentColor", 11, italic=False)]
    o += [ctext(X(0.12), Y(0.55), "v", BLUE, 13), ctext(X(0.43), Y(0.4), "i", RED, 13)]
    o.append(ctext(330, 240, "v = L di/dt: +Vdc makes i rise in a straight line, −Vdc makes it fall; rise in half a period = Vdc(T/2)/L = 2Ip", "currentColor", 12, italic=False))
    write("pe5-lcur", svg(690, 255, "\n".join(o)))


def pe5():
    d = 1 / 3
    q = [(0, 0), (0.5 - d, 0), (0.5 - d, 1), (0.5 + d, 1), (0.5 + d, 0), (1.5 - d, 0), (1.5 - d, -1), (1.5 + d, -1), (1.5 + d, 0), (2, 0)]
    f = [(x, 4 / PI * math.sin(PI * d) * math.sin(PI * x)) for x in rng(0, 2)]
    g, X, Y = cplot([(f, "currentColor", True), (q, BLUE, False)], xmax=2, ymin=-1.3, ymax=1.45, w=600, h=230, ox=10, oy=10,
                    xlabel="ωt", label_origin=False, xticks=[(0.5, "π/2"), (1, "π"), (2, "2π")], yticks=[(1, "Vdc")])
    o = [g]
    o.append(vec(X(0.5 - d), Y(1.25), X(0.5 + d), Y(1.25), ORANGE, 1.4, head=7))
    o.append(vec(X(0.5 + d), Y(1.25), X(0.5 - d), Y(1.25), ORANGE, 1.4, head=7))
    o.append(ctext(X(0.5), Y(1.25) - 9, "pulse width 2d (centred)", ORANGE, 12, italic=False))
    o += [ctext(X(0.5), Y(0.5), "S1 S2", BLUE, 12, italic=False),
          ctext(X(1.0), Y(0.14), "zero: S1 S3 (or S4 S2) on", BLUE, 12, italic=False), ctext(X(1.5), Y(-0.5), "S3 S4", BLUE, 12, italic=False)]
    o.append(ctext(320, 262, "quasi-square (single-pulse) output; dashed: its fundamental, peak (4Vdc/π) sin d", "currentColor", 12, italic=False))
    o.append(ctext(320, 280, "rms of the wave = Vdc √(2d/π); harmonic n disappears when sin(nd) = 0", "currentColor", 12, italic=False))
    write("pe5-quasi", svg(650, 292, "\n".join(o)))


def pe5_phase():
    """Two square pole voltages (0 to Vdc) shifted by phi, and their difference: a quasi-square wave."""
    ph = 0.15
    va = [(x, 1 if (x % 1) < 0.5 else 0) for x in rng(0, 2, 800)]
    vb = [(x, 1 if ((x - ph) % 1) < 0.5 else 0) for x in rng(0, 2, 800)]
    vab = [(x, a[1] - b[1]) for x, a, b in zip(rng(0, 2, 800), va, vb)]
    o = []
    for k, (pts, nm, col, lo, hi) in enumerate([(va, "vAO", BLUE, -0.3, 1.3), (vb, "vBO", GREEN, -0.3, 1.3), (vab, "vAB = vAO − vBO", RED, -1.3, 1.3)]):
        h = 110 if k < 2 else 150
        oy = 10 + k * 112 if k < 2 else 234
        g, X, Y = cplot([(pts, col, False)], xmax=2.05, ymin=lo, ymax=hi, w=640, h=h, ox=10, oy=oy, xlabel="ωt", label_origin=False,
                        xticks=[(0.5, "π"), (1, "2π")] if k == 2 else [], yticks=[(1, "Vdc")] + ([(-1, "−Vdc")] if k == 2 else []), left=50)
        o += [g, ctext(600, oy + 12, nm, col, 12, italic=False)]
        if k == 1:
            o.append(ctext(X(ph / 2), Y(1.2), "φ", ORANGE, 13))
            o.append(vec(X(0), Y(1.1), X(ph), Y(1.1), ORANGE, 1.2, head=6))
    o.append(ctext(330, 400, "each leg alone is a square wave; delaying leg B by φ leaves a pulse of width φ in vAB: change φ, change the voltage", "currentColor", 12, italic=False))
    write("pe5-phase", svg(690, 412, "\n".join(o)))


def pe5_spwm():
    """Sine-triangle PWM of one leg: reference sine (m = 0.8), triangular carrier (9 times the frequency), pole voltage."""
    m, mf = 0.8, 9
    xs = rng(0, 1, 2000)
    def tri(x):
        p = (x * mf) % 1
        return 1 - 4 * p if p < 0.5 else -3 + 4 * p
    ref = [(x, m * math.sin(2 * PI * x)) for x in xs]
    car = [(x, tri(x)) for x in xs]
    pole = [(x, 1 if m * math.sin(2 * PI * x) > tri(x) else -1) for x in xs]
    g1, X1, Y1 = cplot([(car, "currentColor", True), (ref, BLUE, False)], xmax=1.03, ymin=-1.15, ymax=1.15, w=640, h=170, ox=10, oy=10, xlabel="ωt",
                       label_origin=False, xticks=[], yticks=[(1, "1"), (m, "m"), (-1, "−1")], left=50)
    g2, X2, Y2 = cplot([(pole, RED, False), ([(x, m * math.sin(2 * PI * x)) for x in xs], BLUE, True)], xmax=1.03, ymin=-1.3, ymax=1.3, w=640, h=170,
                       ox=10, oy=185, xlabel="ωt", label_origin=False, xticks=[(0.5, "π"), (1, "2π")], yticks=[(1, "Vdc/2"), (-1, "−Vdc/2")], left=64)
    o = [g1, g2, ctext(560, 22, "dashed: carrier; blue: sine reference", "currentColor", 12, italic=False),
         ctext(540, 197, "red: pole voltage vAO; dashed blue: its fundamental", "currentColor", 12, italic=False),
         ctext(330, 372, "upper switch on whenever the sine is above the triangle: the pulses are wide near the sine's peak, narrow near zero", "currentColor", 12, italic=False)]
    write("pe5-spwm", svg(690, 385, "\n".join(o)))


def pe5_uni():
    """Bipolar and unipolar PWM output of a full bridge over one cycle (m = 0.8, carrier 9 times)."""
    m, mf = 0.8, 9
    xs = rng(0, 1, 2000)
    def tri(x):
        p = (x * mf) % 1
        return 1 - 4 * p if p < 0.5 else -3 + 4 * p
    bip = [(x, 1 if m * math.sin(2 * PI * x) > tri(x) else -1) for x in xs]
    uni = []
    for x in xs:
        a = 1 if m * math.sin(2 * PI * x) > tri(x) else 0
        b = 1 if -m * math.sin(2 * PI * x) > tri(x) else 0
        uni.append((x, a - b))
    g1, _, _ = cplot([(bip, RED, False)], xmax=1.03, ymin=-1.3, ymax=1.3, w=640, h=150, ox=10, oy=10, xlabel="ωt", label_origin=False,
                     xticks=[(0.5, "π"), (1, "2π")], yticks=[(1, "Vdc"), (-1, "−Vdc")], left=50)
    g2, _, _ = cplot([(uni, BLUE, False)], xmax=1.03, ymin=-1.3, ymax=1.3, w=640, h=150, ox=10, oy=170, xlabel="ωt", label_origin=False,
                     xticks=[(0.5, "π"), (1, "2π")], yticks=[(1, "Vdc"), (-1, "−Vdc")], left=50)
    o = [g1, g2, ctext(560, 20, "bipolar: jumps between +Vdc and −Vdc", RED, 12, italic=False),
         ctext(560, 180, "unipolar: +Vdc and 0, then −Vdc and 0", BLUE, 12, italic=False),
         ctext(330, 332, "same fundamental (peak m·Vdc) in both; unipolar has smaller steps and its ripple at twice the carrier frequency", "currentColor", 12, italic=False)]
    write("pe5-uni", svg(690, 345, "\n".join(o)))


def pe5_180():
    """180-degree mode: pole voltages vaO, vbO, vcO (square, +-Vdc/2, 120 degrees apart), line voltage vab
    (120-degree blocks of Vdc) and phase voltage vaN (six steps)."""
    xs = rng(0, 1, 1200)
    def pole(x, sh):
        return 0.5 if ((x - sh) % 1) < 0.5 else -0.5
    rows = [("vaO", [(x, pole(x, 0)) for x in xs], BLUE, 0.6), ("vbO", [(x, pole(x, 1 / 3)) for x in xs], GREEN, 0.6),
            ("vcO", [(x, pole(x, 2 / 3)) for x in xs], PURPLE, 0.6),
            ("vab = vaO − vbO", [(x, pole(x, 0) - pole(x, 1 / 3)) for x in xs], RED, 1.15),
            ("vaN", [(x, (2 * pole(x, 0) - pole(x, 1 / 3) - pole(x, 2 / 3)) / 3) for x in xs], ORANGE, 0.8)]
    o, oy = [], 10
    for k, (nm, pts, col, lim) in enumerate(rows):
        h = 95 if lim < 0.7 else 125
        yt = {0: [(0.5, "Vdc/2")], 1: [], 2: [], 3: [(1, "Vdc")], 4: [(2 / 3, "2Vdc/3"), (1 / 3, "Vdc/3")]}[k]
        g, X, Y = cplot([(pts, col, False)], xmax=1.03, ymin=-lim, ymax=lim, w=660, h=h, ox=10, oy=oy, xlabel="ωt", label_origin=False,
                        xticks=[(1 / 6 * j, f"{60 * j}°") for j in range(1, 7)] if k == 4 else [], yticks=yt, left=70)
        o += [g, ctext(640, oy + 10, nm, col, 12, italic=False)]
        for j in range(1, 6):
            o.append(f'<line x1="{X(j / 6):.1f}" y1="{oy + 14:.1f}" x2="{X(j / 6):.1f}" y2="{oy + h - 22:.1f}" stroke="currentColor" stroke-width="0.8" stroke-dasharray="2 4" opacity="0.5"/>')
        oy += h
    # note: the vaN row is scaled so that 2Vdc/3 sits at the label (pts were multiplied by 2 for visibility)
    o.append(ctext(345, oy + 10, "each switch conducts for 180°; a new switch turns on every 60°, so three are on at any time", "currentColor", 12, italic=False))
    write("pe5-180", svg(720, oy + 22, "\n".join(o)))


def pe5_120():
    """120-degree mode: phase a is +Vdc/2 for 120, open for 60, -Vdc/2 for 120, open for 60 (resistive star load)."""
    xs = rng(0, 1, 1200)
    def ph(x, sh):
        u = (x - sh) % 1
        return 0.5 if u < 1 / 3 else (0 if u < 0.5 else (-0.5 if u < 5 / 6 else 0))
    rows = [("vaN", [(x, ph(x, 1 / 12)) for x in xs], BLUE), ("vbN", [(x, ph(x, 1 / 12 + 1 / 3)) for x in xs], GREEN),
            ("vab", [(x, ph(x, 1 / 12) - ph(x, 1 / 12 + 1 / 3)) for x in xs], RED)]
    o, oy = [], 10
    for k, (nm, pts, col) in enumerate(rows):
        lim = 0.65 if k < 2 else 1.15
        h = 95 if k < 2 else 130
        g, X, Y = cplot([(pts, col, False)], xmax=1.03, ymin=-lim, ymax=lim, w=660, h=h, ox=10, oy=oy, xlabel="ωt", label_origin=False,
                        xticks=[(1 / 6 * j, f"{60 * j}°") for j in range(1, 7)] if k == 2 else [],
                        yticks=[(0.5, "Vdc/2")] if k < 2 else [(1, "Vdc"), (0.5, "Vdc/2")], left=64)
        o += [g, ctext(640, oy + 10, nm, col, 12, italic=False)]
        oy += h
    o.append(ctext(345, oy + 10, "each switch conducts for 120°: only two switches (one top, one bottom) are on, so two phases share Vdc and the third is open", "currentColor", 12, italic=False))
    write("pe5-120", svg(720, oy + 22, "\n".join(o)))


def pe5_grid():
    """Phasor diagram of an inverter tied to the grid through an inductor at unity power factor: Vc = Vs + jXI ... drawn
    for power flowing from the grid into the converter (I in phase with Vs, converter voltage lags)."""
    ox, oy = 60, 70
    sc = 1.6
    vs = (220 * sc, 0)
    ix = (0, 60 * sc)
    o = [vec(ox, oy, ox + vs[0], oy, BLUE, 2.4), ctext(ox + vs[0] / 2, oy - 14, "Vs (grid)", BLUE, 13, italic=False),
         vec(ox + vs[0], oy, ox + vs[0], oy + ix[1], RED, 2.2), ctext(ox + vs[0] + 12, oy + ix[1] / 2, "−jXs·Is", RED, 13, anchor="start", italic=False),
         vec(ox, oy, ox + vs[0], oy + ix[1], GREEN, 2.4), ctext(ox + vs[0] / 2 - 20, oy + ix[1] / 2 + 22, "VC1 (converter, fundamental)", GREEN, 13, italic=False),
         vec(ox, oy + 2, ox + 130, oy + 2, ORANGE, 1.6), ctext(ox + 60, oy - 14, "Is", ORANGE, 13, italic=False),
         ctext(ox + 110, oy + 18, "δ", "currentColor", 14)]
    o.append(ctext(260, 205, "Vs = VC1 + jXs·Is; at unity power factor Is is along Vs, so tan δ = Xs·Is / Vs", "currentColor", 12, italic=False))
    write("pe5-grid", svg(520, 220, "\n".join(o)))


FIGS = {"pe5-hbfb": pe5_hbfb, "pe5-rl": pe5_rl, "pe5-harm": pe5_harm, "pe5-lcur": pe5_lcur, "pe5-quasi": pe5, "pe5-phase": pe5_phase,
        "pe5-spwm": pe5_spwm, "pe5-uni": pe5_uni, "pe5-180": pe5_180, "pe5-120": pe5_120, "pe5-grid": pe5_grid}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
