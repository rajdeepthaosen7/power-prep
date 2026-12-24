"""Concept figures for ac voltage controllers.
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


def rect(X, Y, x1, x2, y1, y2, col, op=0.12):
    return f'<rect x="{X(x1):.1f}" y="{Y(y2):.1f}" width="{X(x2) - X(x1):.1f}" height="{Y(y1) - Y(y2):.1f}" fill="{col}" opacity="{op}"/>'


def pe6_r():
    """Resistive load, alpha = 60 degrees: supply dashed, load voltage blue; which thyristor conducts."""
    a = 1 / 3
    xs = rng(0, 2, 400)
    out = [(x, math.sin(PI * x) if (a <= x < 1 or 1 + a <= x < 2) else 0) for x in xs]
    g, X, Y = cplot([([(x, math.sin(PI * x)) for x in xs], "currentColor", True), (out, BLUE, False)],
                    xmax=2.08, ymin=-1.25, ymax=1.35, w=600, h=230, ox=10, oy=10, xlabel="ωt", label_origin=False,
                    xticks=[(a, "α"), (1, "π"), (1 + a, "π+α"), (2, "2π")], yticks=[(1, "Vm"), (-1, "−Vm")], left=50)
    o = [g, rect(X, Y, a, 1, -1.2, 1.25, BLUE), rect(X, Y, 1 + a, 2, -1.2, 1.25, BLUE)]
    o += [ctext(X(0.66), Y(1.15), "T1 on", BLUE, 12, italic=False), ctext(X(1.66), Y(1.15), "T2 on", BLUE, 12, italic=False),
          ctext(X(a / 2), Y(-0.3), "both off", "currentColor", 11, italic=False), ctext(X(1 + a / 2), Y(0.3), "both off", "currentColor", 11, italic=False),
          ctext(X(0.55), Y(0.4), "vo", BLUE, 13), ctext(X(0.2), Y(0.85), "vs", "currentColor", 13)]
    o.append(ctext(320, 258, "α = 60°: the first α of each half cycle is cut away; the current io = vo/R has the same shape", "currentColor", 12, italic=False))
    write("pe6-r", svg(650, 272, "\n".join(o)))


def pe6_power():
    """Vo/Vs (= input pf) and P/Pfull against alpha for a resistive load."""
    def r(d):
        a = math.radians(d)
        return math.sqrt(max(0.0, ((PI - a) + math.sin(2 * a) / 2) / PI))
    ds = [i * 0.5 for i in range(361)]
    v = [(d, r(d)) for d in ds]
    p = [(d, r(d) ** 2) for d in ds]
    g, X, Y = cplot([(v, BLUE, False), (p, RED, False)], xmax=190, ymin=0, ymax=1.12, w=560, h=250, ox=10, oy=10, xlabel="α (deg)",
                    label_origin=True, xticks=[(60, "60"), (90, "90"), (120, "120"), (180, "180")], yticks=[(1, "1"), (0.707, "0.707"), (0.5, "0.5")], left=50)
    o = [g, line(X(90), Y(0), X(90), Y(0.707), DASH), line(X(0), Y(0.707), X(90), Y(0.707), DASH), line(X(0), Y(0.5), X(90), Y(0.5), DASH)]
    o += [ctext(X(118), Y(0.72), "Vo/Vs = pf", BLUE, 13, italic=False), ctext(X(60), Y(0.55), "P/Pfull", RED, 13, italic=False)]
    o.append(ctext(290, 278, "at α = 90°: Vo = 0.707 Vs, pf = 0.707, power = half; at α = 180°: nothing", "currentColor", 12, italic=False))
    write("pe6-power", svg(600, 290, "\n".join(o)))


def rl_current(al, phi, x):
    """Current (per unit of Vm/Z) of one thyristor fired at al (rad) into an R-L load with angle phi, at angle x (rad)."""
    return math.sin(x - phi) - math.sin(al - phi) * math.exp(-(x - al) / math.tan(phi))


def extinction(al, phi):
    b = al + 1e-3
    while rl_current(al, phi, b + 1e-3) > 0 or b < al + 0.1:
        b += 1e-3
    return b


def pe6_rl():
    """R-L load, phi = 45 deg, alpha = 90 deg: current from alpha to beta (220.9 deg), vo follows vs while it flows."""
    phi, al = PI / 4, PI / 2
    be = extinction(al, phi)
    xs = rng(0, 2.2, 600)
    def on(x):
        t = x * PI
        for k in (0, 1, -1):
            s = t - k * PI
            if al <= s <= be:
                return k
        return None
    vo, cur = [], []
    for x in xs:
        k = on(x)
        vo.append((x, math.sin(PI * x) if k is not None else 0))
        cur.append((x, 0.7 * (-1) ** abs(k) * rl_current(al, phi, PI * x - k * PI) if k is not None else 0))
    g, X, Y = cplot([([(x, math.sin(PI * x)) for x in xs], "currentColor", True), (vo, BLUE, False), (cur, RED, False)],
                    xmax=2.25, ymin=-1.25, ymax=1.35, w=640, h=240, ox=10, oy=10, xlabel="ωt", label_origin=False,
                    xticks=[(0.5, "α"), (1, "π"), (be / PI, "β"), (1.5, "π+α"), (2, "2π")], yticks=[(1, "Vm")], left=50)
    o = [g, rect(X, Y, 1, be / PI, -1.2, 1.25, ORANGE, 0.15)]
    o += [ctext(X(0.62), Y(1.12), "vo = vs", BLUE, 12, italic=False), ctext(X(0.5), Y(0.3), "i", RED, 13),
          ctext(X((1 + be / PI) / 2), Y(1.15), "T1 still on", ORANGE, 11, italic=False), ctext(X(1.33), Y(0.2), "gap", "currentColor", 11, italic=False)]
    o.append(ctext(340, 268, "φ = 45°, α = 90°: the inductor keeps T1 on past π until β = 221°; vo follows vs (even negative) while T1 is on", "currentColor", 12, italic=False))
    write("pe6-rl", svg(690, 282, "\n".join(o)))


def pe6_lost():
    """alpha (30 deg) below phi (60 deg). (a) short pulses: only T1 conducts, one-way current; (b) pulse train: full sine."""
    phi, al = PI / 3, PI / 6
    be = extinction(al, phi)
    xs = rng(0, 2.2, 600)
    def i1(x):
        t = x * PI
        for k in (0, 2, -2):
            s = t - k * PI
            if al <= s <= be:
                return 0.7 * rl_current(al, phi, s)
        return 0
    a_cur = [(x, i1(x)) for x in xs]
    b_cur = [(x, 0.7 * math.sin(PI * x - phi)) for x in xs]
    vs = [(x, math.sin(PI * x)) for x in xs]
    g1, X1, Y1 = cplot([(vs, "currentColor", True), (a_cur, RED, False)], xmax=2.25, ymin=-1.2, ymax=1.3, w=340, h=200, ox=10, oy=20,
                       xlabel="ωt", label_origin=False, xticks=[(1 / 6, "α"), (1, "π"), (2, "2π")], left=30)
    g2, X2, Y2 = cplot([(vs, "currentColor", True), (b_cur, RED, False)], xmax=2.25, ymin=-1.2, ymax=1.3, w=340, h=200, ox=360, oy=20,
                       xlabel="ωt", label_origin=False, xticks=[(1 / 3, "φ"), (1, "π"), (2, "2π")], left=30)
    o = [g1, g2, ctext(180, 14, "(a) short pulses: T2 misses its pulse", "currentColor", 12, italic=False),
         ctext(530, 14, "(b) pulse train: full sine, no control", "currentColor", 12, italic=False),
         ctext(X1(1.55), Y1(0.55), "i (one way only)", RED, 11, italic=False), ctext(X2(0.85), Y2(0.9), "i", RED, 13)]
    o.append(ctext(350, 236, "α = 30° < φ = 60°: T1 is still on when T2's pulse comes at π + α, so T2 cannot fire", "currentColor", 12, italic=False))
    write("pe6-lost", svg(710, 250, "\n".join(o)))


def pe6_icc():
    """Integral cycle control: 3 cycles on, 2 off, twice."""
    xs = rng(0, 10, 1000)
    pts = [(x, math.sin(2 * PI * x) if (x % 5) < 3 else 0) for x in xs]
    g, X, Y = cplot([([(x, math.sin(2 * PI * x)) for x in xs], "currentColor", True), (pts, BLUE, False)], xmax=10.3, ymin=-1.25, ymax=1.35,
                    w=680, h=200, ox=10, oy=10, xlabel="cycles", label_origin=True, xticks=[(3, "3"), (5, "5"), (8, "8"), (10, "10")], left=40)
    o = [g, rect(X, Y, 0, 3, -1.2, 1.25, BLUE, 0.1), rect(X, Y, 5, 8, -1.2, 1.25, BLUE, 0.1),
         ctext(X(1.5), Y(1.17), "n = 3 on", BLUE, 12, italic=False), ctext(X(4), Y(1.17), "m = 2 off", "currentColor", 12, italic=False),
         ctext(X(6.5), Y(1.17), "on", BLUE, 12, italic=False), ctext(X(9), Y(1.17), "off", "currentColor", 12, italic=False)]
    o.append(ctext(360, 228, "k = n/(n + m) = 3/5: Vo = Vs √k, P = k Pfull, pf = √k; switched at zero voltage", "currentColor", 12, italic=False))
    write("pe6-icc", svg(720, 242, "\n".join(o)))


def pe6_cyclo():
    """Midpoint cycloconverter, alpha = 0: three positive humps then three negative humps: fo = fs/3."""
    xs = rng(0, 6, 900)
    out = [(x, abs(math.sin(PI * x)) * (1 if (x % 6) < 3 else -1)) for x in xs]
    fund = [(x, 4 / PI * 0.95 * math.sin(PI * x / 3)) for x in xs]
    g, X, Y = cplot([([(x, math.sin(PI * x)) for x in xs], "currentColor", True), (fund, GREEN, True), (out, BLUE, False)], xmax=6.2,
                    ymin=-1.35, ymax=1.45, w=680, h=230, ox=10, oy=10, xlabel="ωt", label_origin=False,
                    xticks=[(1, "π"), (2, "2π"), (3, "3π"), (4, "4π"), (6, "6π")], left=40)
    o = [g, rect(X, Y, 0, 3, -1.3, 1.35, BLUE, 0.08), rect(X, Y, 3, 6, -1.3, 1.35, ORANGE, 0.08),
         ctext(X(1.5), Y(1.38), "P group: T1, T2, T1", BLUE, 12, italic=False), ctext(X(4.5), Y(1.2), "N group: T3, T4, T3", ORANGE, 12, italic=False),
         ctext(X(1.5), Y(-1.22), "dashed green: output fundamental", GREEN, 11, italic=False)]
    o.append(ctext(360, 258, "one output cycle = three input cycles: 50 Hz in, 50/3 = 16.7 Hz out", "currentColor", 12, italic=False))
    write("pe6-cyclo", svg(720, 272, "\n".join(o)))


def pe6_tcr():
    """TCR at alpha = 120 deg: voltage dashed, current pulses centred on the voltage zeros."""
    al = 2 * PI / 3
    xs = rng(0, 2.2, 700)
    def i(x):
        t = (x * PI) % (2 * PI)
        if al <= t <= 2 * PI - al:
            return math.cos(al) - math.cos(t)
        u = (t - PI) % (2 * PI)
        if al <= u <= 2 * PI - al:
            return -(math.cos(al) - math.cos(u))
        return 0
    cur = [(x, 1.4 * i(x)) for x in xs]
    g, X, Y = cplot([([(x, math.sin(PI * x)) for x in xs], "currentColor", True), (cur, RED, False)], xmax=2.25, ymin=-1.2, ymax=1.3,
                    w=640, h=220, ox=10, oy=10, xlabel="ωt", label_origin=False,
                    xticks=[(2 / 3, "α"), (1, "π"), (4 / 3, "2π−α"), (5 / 3, "π+α"), (2, "2π")], left=40)
    o = [g, rect(X, Y, 2 / 3, 4 / 3, -1.15, 1.2, RED, 0.08), ctext(X(1), Y(0.95), "T1: σ = 2(π − α)", RED, 12, italic=False),
         ctext(X(0.12), Y(0.62), "v", "currentColor", 13), ctext(X(1.12), Y(0.45), "i", RED, 13)]
    o.append(ctext(330, 246, "α = 120°: i = (Vm/ωL)(cos α − cos ωt), peak at the voltage zero, lagging v by 90° at the fundamental", "currentColor", 12, italic=False))
    write("pe6-tcr", svg(680, 260, "\n".join(o)))


def pe6_bvar():
    """TCR susceptance as a share of its full value, against alpha from 90 to 180 deg."""
    f = lambda d: (2 * (PI - math.radians(d)) + math.sin(2 * math.radians(d))) / PI
    pts = [(d, f(d)) for d in [90 + i * 0.5 for i in range(181)]]
    g, X, Y = cplot([(pts, BLUE, False)], xmin=90, xmax=185, ymin=0, ymax=1.1, w=520, h=240, ox=10, oy=10, xlabel="α (deg)",
                    label_origin=False, xticks=[(90, "90"), (114, "114"), (120, "120"), (150, "150"), (180, "180")],
                    yticks=[(1, "1"), (0.5, "0.5"), (0.391, "0.39")], left=50)
    o = [g, line(X(90), Y(0.5), X(113.8), Y(0.5), DASH), line(X(113.8), Y(0), X(113.8), Y(0.5), DASH),
         line(X(90), Y(0.391), X(120), Y(0.391), DASH), line(X(120), Y(0), X(120), Y(0.391), DASH)]
    o += [ctext(X(150), Y(0.6), "B(α) / B_full = [2(π − α) + sin 2α] / π", BLUE, 12, italic=False)]
    o.append(ctext(270, 270, "full VARs at 90°, half near 114°, none at 180°", "currentColor", 12, italic=False))
    write("pe6-bvar", svg(560, 282, "\n".join(o)))


def pe6_svc_vi():
    """SVC V-I characteristic: capacitive limit line, sloped control range, inductive limit line."""
    ic, il = -1.0, 1.0
    vc, vl = 0.97, 1.03
    cap = [(0, 0), (ic, vc)]
    ctrl = [(ic, vc), (il, vl)]
    ind = [(0, 0), (il, vl), (il * 1.2, vl * 1.2)]
    g, X, Y = cplot([(cap, GREEN, True), (ind, ORANGE, True), (ctrl, BLUE, False), ([(ic, vc), (ic * 0.6, vc * 0.6)], GREEN, False),
                     ([(il, vl), (il * 1.2, vl * 1.2)], ORANGE, False)], xmin=-1.3, xmax=1.4, ymin=0, ymax=1.35, w=560, h=280, ox=10, oy=10,
                    xlabel="I", label_origin=False, xticks=[(-1, "capacitive"), (1, "inductive")], left=50)
    o = [g, ctext(X(0) + 14, Y(1.3), "V", "currentColor", 13), ctext(X(0) + 30, Y(1.0) + 14, "≈ 1 pu", "currentColor", 12, italic=False), ctext(X(0.05), Y(1.1), "control range (small slope)", BLUE, 12, italic=False),
         ctext(X(-0.9), Y(0.45), "capacitive limit: I = B_C V", GREEN, 12, italic=False), ctext(X(0.95), Y(0.55), "inductive limit: I = B_L V", ORANGE, 12, italic=False)]
    o.append(ctext(290, 300, "inside its range the SVC holds V nearly constant; at a limit it is just a fixed C or L", "currentColor", 12, italic=False))
    write("pe6-svc-vi", svg(600, 312, "\n".join(o)))


FIGS = {"pe6-r": pe6_r, "pe6-power": pe6_power, "pe6-rl": pe6_rl, "pe6-lost": pe6_lost, "pe6-icc": pe6_icc, "pe6-cyclo": pe6_cyclo,
        "pe6-tcr": pe6_tcr, "pe6-bvar": pe6_bvar, "pe6-svc-vi": pe6_svc_vi}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
