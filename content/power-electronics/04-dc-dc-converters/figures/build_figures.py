"""Concept figures for dc-dc converters.
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from handkit import arrowto, battery_v, bumps, coil, cap_v, diode, dot, label, ln, poly, switch, zig  # noqa: E402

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
def pe4():
    D = 0.4
    v = []
    for k in range(3):
        v += [(k, 0), (k, 1), (k + D, 1), (k + D, 0)]
    v.append((3, 0))
    i = []
    for k in range(3):
        i += [(k, 0.7), (k + D, 1.3)]
    i.append((3, 0.7))
    g1, X1, Y1 = cplot([(v, BLUE, False)], xmax=3.2, ymin=0, ymax=1.3, w=520, h=130, ox=10, oy=10, xlabel="t", label_origin=False,
                       xticks=[(D, "DT"), (1, "T")], yticks=[(1, "Vs")], guides=[((0, D), (3, D))])
    g2, X2, Y2 = cplot([(i, RED, False)], xmax=3.2, ymin=0, ymax=1.5, w=520, h=130, ox=10, oy=140, xlabel="t", label_origin=False,
                       yticks=[(1.0, "Io")], guides=[((0, 1.0), (3, 1.0))])
    o = [g1, g2]
    o.append(ctext(X1(3.05), Y1(0.5), "average = D·Vs", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X2(3.05), Y2(1.2), "inductor current", RED, 12, anchor="start", italic=False))
    o.append(ctext(X2(3.05), Y2(1.2) + 15, "ripples around Io", RED, 12, anchor="start", italic=False))
    o.append(ctext(300, 292, "buck chopper: switch on for DT, off for the rest of T, so Vo = D·Vs", "currentColor", 12, italic=False))
    write("pe4-buck", svg(660, 305, "\n".join(o)))


def pe4g():
    ds = rng(0, 0.9, 180)
    g, X, Y = cplot([([(d, d) for d in ds], BLUE, False),
                     ([(d, 1 / (1 - d)) for d in ds if 1 / (1 - d) <= 5], RED, False),
                     ([(d, d / (1 - d)) for d in ds if d / (1 - d) <= 5], GREEN, False)],
                    xmax=1, ymin=0, ymax=5, w=420, h=260, ox=10, oy=10, xlabel="duty D", ylabel="Vo / Vs", label_origin=True,
                    xticks=[(0.5, "0.5"), (1, "1")], yticks=[(1, "1")], guides=[((0, 1), (1, 1)), ((0.5, 0), (0.5, 2))])
    o = [g]
    o.append(ctext(440, 60, "boost: 1 / (1 − D)", RED, 13, anchor="start", italic=False))
    o.append(ctext(440, 84, "buck-boost: D / (1 − D)", GREEN, 13, anchor="start", italic=False))
    o.append(ctext(440, 108, "(output reversed)", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(440, 132, "buck: D", BLUE, 13, anchor="start", italic=False))
    o.append(ctext(440, 172, "at D = 0.5 the buck-boost", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(440, 188, "gives Vo = Vs", "currentColor", 12, anchor="start", italic=False))
    write("pe4-gain", svg(640, 280, "\n".join(o)))


def _ckt_common(ox, R_x, t, b):
    return [cap_v(ox + R_x - 60, t, b), dot(ox + R_x - 60, t), dot(ox + R_x - 60, b), zig(ox + R_x, t, ox + R_x, b),
            label(ox + R_x - 42, (t + b) / 2, "C", italic=True, anchor="start"), label(ox + R_x + 14, (t + b) / 2, "R", italic=True, anchor="start")]


def pe4c():
    """The three basic choppers drawn the same way: source Vs, switch S, diode D, inductor L, capacitor C, load R."""
    t, b = 60, 190
    m = (t + b) / 2
    o = []
    # buck
    ox = 0
    o += [battery_v(ox + 40, m - 15, m + 15), ln(ox + 40, t, ox + 40, m - 15), ln(ox + 40, m + 15, ox + 40, b), label(ox + 18, m, "Vs", italic=True, anchor="end"),
          ln(ox + 40, t, ox + 70, t), switch(ox + 70, t, ox + 110, t), label(ox + 90, t - 26, "S", italic=True), ln(ox + 113, t, ox + 130, t),
          dot(ox + 130, t), diode(ox + 130, b, ox + 130, t, size=11), dot(ox + 130, b), label(ox + 116, m, "D", italic=True, anchor="end"),
          ln(ox + 130, t, ox + 145, t), bumps(ox + 145, t, ox + 195, n=4), label(ox + 170, t - 20, "L", italic=True), ln(ox + 195, t, ox + 260, t),
          ln(ox + 40, b, ox + 260, b)] + _ckt_common(ox, 260, t, b)
    o.append(ctext(150, 20, "buck (step-down): Vo = D·Vs", BLUE, 14, italic=False))
    # boost
    ox = 330
    o += [battery_v(ox + 40, m - 15, m + 15), ln(ox + 40, t, ox + 40, m - 15), ln(ox + 40, m + 15, ox + 40, b), label(ox + 18, m, "Vs", italic=True, anchor="end"),
          ln(ox + 40, t, ox + 55, t), bumps(ox + 55, t, ox + 105, n=4), label(ox + 80, t - 20, "L", italic=True), ln(ox + 105, t, ox + 130, t),
          dot(ox + 130, t), ln(ox + 130, t, ox + 130, m - 20), switch(ox + 130, m - 20, ox + 130, m + 20), ln(ox + 130, m + 20, ox + 130, b),
          label(ox + 146, m, "S", italic=True, anchor="start"), dot(ox + 130, b), diode(ox + 130, t, ox + 180, t, size=11), label(ox + 155, t - 20, "D", italic=True),
          ln(ox + 180, t, ox + 260, t), ln(ox + 40, b, ox + 260, b)] + _ckt_common(ox, 260, t, b)
    o.append(ctext(480, 20, "boost (step-up): Vo = Vs / (1 − D)", RED, 14, italic=False))
    # buck-boost
    ox = 660
    o += [battery_v(ox + 40, m - 15, m + 15), ln(ox + 40, t, ox + 40, m - 15), ln(ox + 40, m + 15, ox + 40, b), label(ox + 18, m, "Vs", italic=True, anchor="end"),
          ln(ox + 40, t, ox + 70, t), switch(ox + 70, t, ox + 110, t), label(ox + 90, t - 26, "S", italic=True), ln(ox + 113, t, ox + 130, t),
          dot(ox + 130, t), ln(ox + 130, t, ox + 130, t + 25), coil(ox + 130, t + 25, b - 25, turns=4, side=1), ln(ox + 130, b - 25, ox + 130, b),
          dot(ox + 130, b), label(ox + 150, m, "L", italic=True, anchor="start"), diode(ox + 200, t, ox + 150, t, size=11), ln(ox + 130, t, ox + 150, t),
          label(ox + 175, t - 20, "D", italic=True), ln(ox + 200, t, ox + 260, t), ln(ox + 40, b, ox + 260, b)] + _ckt_common(ox, 260, t, b)
    o += [label(ox + 310, t + 10, "−", size=15), label(ox + 310, m, "Vo", italic=True), label(ox + 310, b - 10, "+", size=15)]
    o.append(ctext(810, 20, "buck-boost: |Vo| = D·Vs / (1 − D), reversed", GREEN, 14, italic=False))
    o.append(ctext(480, 225, "S closes for DT and opens for (1 − D)T in every period T; D = Ton / T is the duty ratio", "currentColor", 12, italic=False))
    write("pe4-circuits", svg(980, 240, "\n".join(o)))


def pe4r():
    """Inductor current of a buck chopper: continuous, at the boundary, discontinuous (same duty ratio, load current falling)."""
    D = 0.4
    o = []
    cases = [("continuous (CCM)", 1.0, 0.6, BLUE), ("boundary: Io = ΔI / 2", 0.3, 0.6, ORANGE), ("discontinuous (DCM)", 0.0, 0.45, RED)]
    for k, (name, imin, dI, col) in enumerate(cases):
        pts = []
        for c in range(2):
            if imin > 0 or k == 1:
                lo = imin if k == 0 else 0.0
                hi = lo + (dI if k == 0 else 0.6)
                pts += [(c, lo), (c + D, hi)]
                if c == 1:
                    pts.append((2, lo))
            else:
                pts += [(c, 0), (c + D, 0.45), (c + 0.7, 0), (c + 1, 0)]
        if k == 1:
            pts = [(0, 0), (D, 0.6), (1, 0), (1 + D, 0.6), (2, 0)]
        g, X, Y = cplot([(pts, col, False)], xmax=2.1, ymin=0, ymax=1.8, w=300, h=170, ox=10 + 310 * k, oy=30, xlabel="t", label_origin=False,
                        xticks=[(D, "DT"), (1, "T")], yticks=[])
        o += [g, ctext(160 + 310 * k, 20, name, col, 13, italic=False)]
        avg = {0: 1.3, 1: 0.3, 2: 0.45 * 0.7 / 2}[k]
        o.append(f'<line x1="{X(0):.1f}" y1="{Y(avg):.1f}" x2="{X(2):.1f}" y2="{Y(avg):.1f}" stroke="currentColor" stroke-width="1.2" stroke-dasharray="5 4"/>')
    o.append(ctext(470, 220, "dashed: the average (load) current. As the load current falls, the bottom of the ripple touches zero;", "currentColor", 12, italic=False))
    o.append(ctext(470, 236, "below that the current stays at zero for part of each period and Vo is no longer D·Vs.", "currentColor", 12, italic=False))
    write("pe4-ripple", svg(940, 250, "\n".join(o)))


def pe4q():
    """The five chopper classes on the Vo - Io plane."""
    o = []
    cls = [("A", [1]), ("B", [2]), ("C", [1, 2]), ("D", [1, 4]), ("E", [1, 2, 3, 4])]
    for k, (n, qs) in enumerate(cls):
        cx, cy, r = 70 + 130 * k, 110, 48
        for qd in qs:
            sx = 1 if qd in (1, 4) else -1
            sy = -1 if qd in (1, 2) else 1
            x0 = cx if sx > 0 else cx - r
            y0 = cy - r if sy < 0 else cy
            o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{r}" height="{r}" fill="{BLUE}" opacity="0.28"/>')
        o += [vec(cx - r - 6, cy, cx + r + 8, cy, "currentColor", 1.4, head=7), vec(cx, cy + r + 6, cx, cy - r - 8, "currentColor", 1.4, head=7),
              ctext(cx + r + 6, cy + 12, "Io", "currentColor", 11), ctext(cx + 12, cy - r - 8, "Vo", "currentColor", 11),
              ctext(cx, 24, "class " + n, "currentColor", 14, italic=False, weight="bold")]
    o.append(ctext(330, 190, "shaded: the quadrants each class can work in.", "currentColor", 12, italic=False))
    o.append(ctext(330, 206, "I = motoring forward, II = braking forward (power back to the source),", "currentColor", 12, italic=False))
    o.append(ctext(330, 222, "III = motoring in reverse, IV = braking in reverse.", "currentColor", 12, italic=False))
    write("pe4-quadrants", svg(660, 236, "\n".join(o)))


def pe4v():
    """Voltage commutation with a constant load current: the capacitor voltage falls in a straight line; the main thyristor
    is reverse biased until it crosses zero (tc = C·Vs / I); the load voltage jumps to 2Vs and falls to zero in 2tc."""
    tc = 1.0
    a = 0.6
    vc = [(0, 1), (a, 1), (a + 2 * tc, -1), (a + 2.6, -1)]
    vl = [(0, 1), (a, 1), (a, 2), (a + 2 * tc, 0), (a + 2.6, 0)]
    tk = [(a, "0"), (a + tc, "tc"), (a + 2 * tc, "2tc")]
    g1, X1, Y1 = cplot([(vc, BLUE, False)], xmin=0, xmax=3.4, ymin=-1.3, ymax=1.4, w=420, h=170, ox=10, oy=20, xlabel="t", label_origin=False,
                       xticks=tk, yticks=[(1, "Vs"), (-1, "−Vs")])
    g2, X2, Y2 = cplot([(vl, RED, False)], xmin=0, xmax=3.4, ymin=0, ymax=2.3, w=420, h=170, ox=440, oy=20, xlabel="t", label_origin=False,
                       xticks=tk, yticks=[(1, "Vs"), (2, "2Vs")])
    o = [g1, g2, ctext(220, 14, "capacitor voltage (main thyristor reverse biased while > 0)", BLUE, 12, italic=False),
         ctext(650, 14, "load voltage", RED, 12, italic=False),
         ctext(430, 212, "auxiliary thyristor fired at t = 0; the constant load current I discharges C at the rate I / C", "currentColor", 12, italic=False)]
    write("pe4-vcomm", svg(870, 225, "\n".join(o)))


FIGS = {"pe4-buck": pe4, "pe4-gain": pe4g, "pe4-circuits": pe4c, "pe4-ripple": pe4r, "pe4-quadrants": pe4q, "pe4-vcomm": pe4v}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
