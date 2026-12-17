"""Concept figures for controlled rectifiers.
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
def vo_full(t, a):
    s = math.sin(PI * t)
    return s if a <= t < 1 + a else -s


def pe3():
    a = 1 / 3
    xs = rng(0, 2, 400)
    g, X, Y = cplot([([(x, math.sin(PI * x)) for x in xs], "currentColor", True),
                     ([(x, vo_full(x, a) if x >= a else -math.sin(PI * x)) for x in xs], BLUE, False)],
                    xmax=2, ymin=-1.2, ymax=1.3, w=560, h=220, ox=10, oy=20, xlabel="ωt", label_origin=False,
                    xticks=[(a, "α"), (1, "π"), (1 + a, "π+α"), (2, "2π")], guides=[((0, 0.318), (2, 0.318))])
    o = [g]
    o.append(ctext(300, 298, "from π to π+α the output is negative, because the inductor keeps the SCRs on", RED, 12, italic=False))
    o.append(ctext(300, 262, "single-phase full converter, α = 60°, highly inductive load: Vdc = (2Vm / π) cos α", "currentColor", 12, italic=False))
    o.append(ctext(300, 280, "α below 90°: rectifier (Vdc positive); α above 90°: inverter (Vdc negative)", "currentColor", 12, italic=False))
    write("pe3-full", svg(620, 310, "\n".join(o)))


def pe3_half_rl():
    """Half-wave converter on an R-L load at alpha = 60 deg: without and with a free-wheeling diode."""
    a, b = 1 / 3, 1.25
    xs = rng(0, 2, 400)
    sup = [(x, math.sin(PI * x)) for x in xs]
    v1 = [(x, math.sin(PI * x) if a <= x <= b else 0) for x in xs]
    v2 = [(x, math.sin(PI * x) if a <= x <= 1 else 0) for x in xs]
    g1, X1, Y1 = cplot([(sup, "currentColor", True), (v1, BLUE, False)], xmax=2, ymin=-1.2, ymax=1.3, w=330, h=190,
                       ox=0, oy=30, xlabel="ωt", label_origin=False, xticks=[(a, "α"), (1, "π"), (b, "β"), (2, "2π")])
    g2, X2, Y2 = cplot([(sup, "currentColor", True), (v2, GREEN, False)], xmax=2, ymin=-1.2, ymax=1.3, w=330, h=190,
                       ox=345, oy=30, xlabel="ωt", label_origin=False, xticks=[(a, "α"), (1, "π"), (2, "2π")])
    o = [g1, g2,
         ctext(165, 16, "(a) R-L load, no diode: output negative from π to β", BLUE, 12, italic=False),
         ctext(510, 16, "(b) with a free-wheeling diode: output stops at π", GREEN, 12, italic=False),
         ctext(337, 236, "dashed: supply vs = Vm sin ωt; solid: load voltage vo", "currentColor", 12, italic=False)]
    write("pe3-half-rl", svg(680, 250, "\n".join(o)))


def pe3_semi():
    """Single-phase semi-converter at alpha = 60 deg, constant load current: output voltage and supply current."""
    a = 1 / 3
    xs = rng(0, 2, 400)
    sup = [(x, math.sin(PI * x)) for x in xs]
    vo = [(x, abs(math.sin(PI * x)) if (a <= x <= 1 or 1 + a <= x <= 2) else 0) for x in xs]
    g1, X1, Y1 = cplot([(sup, "currentColor", True), (vo, BLUE, False)], xmax=2, ymin=-1.2, ymax=1.3, w=330, h=190,
                       ox=0, oy=30, xlabel="ωt", label_origin=False, xticks=[(a, "α"), (1, "π"), (1 + a, "π+α"), (2, "2π")])
    cur = [(0, 0), (a, 0), (a, 0.8), (1, 0.8), (1, 0), (1 + a, 0), (1 + a, -0.8), (2, -0.8), (2, 0)]
    g2, X2, Y2 = cplot([(sup, "currentColor", True), (cur, RED, False)], xmax=2, ymin=-1.2, ymax=1.3, w=330, h=190,
                       ox=345, oy=30, xlabel="ωt", label_origin=False, xticks=[(a, "α"), (1, "π"), (1 + a, "π+α"), (2, "2π")])
    o = [g1, g2,
         ctext(165, 16, "(a) output voltage: zero while the load free-wheels", BLUE, 12, italic=False),
         ctext(510, 16, "(b) supply current: +Id from α to π, −Id from π+α to 2π", RED, 12, italic=False),
         ctext(337, 236, "single-phase semi-converter, α = 60°, constant load current Id", "currentColor", 12, italic=False)]
    write("pe3-semi", svg(680, 250, "\n".join(o)))


def pe3_3ph():
    """Three-phase full converter at alpha = 30 deg: the six line voltages and the output."""
    a = 30
    xs = [i for i in range(0, 361, 2)]
    lines = []
    for k in range(6):
        ph = k * 60
        lines.append(([(x, math.sin(math.radians(x + 60 - ph))) for x in xs], "currentColor", True))
    def vo(x):
        # alpha is counted from the natural commutation point (x = 0 here); each line voltage is kept 60 deg longer
        k = math.floor((x - a) / 60)
        return math.sin(math.radians(x - 60 * k + 60))
    out = [(x, vo(x)) for x in xs]
    g, X, Y = cplot(lines + [(out, BLUE, False)], xmax=360, ymin=-1.15, ymax=1.3, w=620, h=230, ox=0, oy=30,
                    xlabel="ωt", label_origin=False, xticks=[(30, "α"), (90, "α+60°"), (150, "α+120°"), (360, "360°")],
                    guides=[((0, 0.827), (360, 0.827))])
    o = [g, ctext(320, 16, "3-phase full converter, α = 30°: the output (blue) is a 60° slice of a line voltage, six per cycle",
                  "currentColor", 12, italic=False),
         ctext(320, 280, "each slice runs from 60° + α to 120° + α of its own line voltage; dashed level: Vdc = 0.827 Vml", BLUE, 12, italic=False)]
    write("pe3-3ph", svg(660, 295, "\n".join(o)))


FIGS = {"pe3-full": pe3, "pe3-half-rl": pe3_half_rl, "pe3-semi": pe3_semi, "pe3-3ph": pe3_3ph}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
