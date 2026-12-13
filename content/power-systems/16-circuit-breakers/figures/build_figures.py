"""Concept figures for Power Systems (circuit breakers).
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




def fig_restrike():
    ts = [i * 0.004 for i in range(301)]
    arc = [(t, 0.12 * math.sin(2 * math.pi * t)) for t in ts if t < 0.5]
    rest = [(t, math.cos(2 * math.pi * t) * -1 * (1 - math.exp(-(t - 0.5) / 0.01) * math.cos(60 * (t - 0.5)))) for t in ts if t >= 0.5]
    supply = [(t, -math.cos(2 * math.pi * t)) for t in ts]
    a = plot([arc, rest], dashed=[supply], xmax=1.22, ymin=-1.3, ymax=2.2, w=640, h=290, xlabel="t", ylabel="v", left=50,
             xticks=[(0.5, "current zero")],
             notes=[(0.56, 2.0, "restriking voltage: oscillates about the recovery voltage", "start"),
                    (0.56, 1.7, "its steepest rise is the RRRV (kV/µs)", "start")])
    write("c-ps16-restrike", svg(690, 300, a))


def fig_making():
    ts = [i * 0.0005 for i in range(201)]
    a = plot([[(t, math.exp(-t / 0.045) - math.cos(2 * math.pi * 50 * t)) for t in ts]],
             dashed=[[(t, 1.0) for t in ts], [(t, -math.cos(2 * math.pi * 50 * t)) for t in ts]],
             xmax=0.102, ymin=-1.3, ymax=2.1, w=620, h=280, xlabel="t", ylabel="i", left=55, yticks=[(1.0, "√2 I"), (1.8, "1.8√2 I")],
             guides=[((0, 1.8), (0.02, 1.8))],
             notes=[(0.03, 1.95, "first peak ≈ 1.8 × √2 = 2.55 × rms breaking current", "start"),
                    (0.04, -1.15, "so making capacity = 2.55 × breaking capacity", "start")])
    write("c-ps16-making", svg(670, 290, a))


FIGS = {"c-ps16-restrike": fig_restrike, "c-ps16-making": fig_making}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, cap_v, cline, coil_h,  # noqa: E402,F811
                    dot, ground, lines, note, path, poly, polygon, rbox, source, tbox)
from figkit import circle as fcircle  # noqa: E402
from figkit import vec as fvec  # noqa: E402

save = write


def bolt(x, y1, y2, color=RED):
    m = (y1 + y2) / 2
    return poly([(x, y1), (x - 10, m - 4), (x + 8, m + 4), (x, y2)], color, 2.6)


def frame(ox, oy, W, H, xl, yl):
    out = [fvec(ox, oy, ox + W + 16, oy, CC, 1.4), fvec(ox, oy + 6, ox, oy - H - 14, CC, 1.4),
           note(ox + W + 20, oy + 4, xl, 12, anchor="start", italic=True),
           note(ox + 6, oy - H - 16, yl, 12, anchor="start", italic=True)]
    return out


def trace(f, a, b, ox, oy, sx, sy, color, width=2.2, n=300, dash=None):
    pts = [(ox + (a + (b - a) * i / n) * sx, oy - f(a + (b - a) * i / n) * sy) for i in range(n + 1)]
    return poly(pts, color, width, dash=dash)


# Contacts parting: the arc
g = []
g.append(cline(20, 120, 100, 120, CC, 3))
g.append(rbox(100, 95, 200, 145, CC, fill=GRAY, op=0.25, width=2))
g.append(rbox(320, 95, 420, 145, CC, fill=GRAY, op=0.25, width=2))
g.append(cline(420, 120, 520, 120, CC, 3))
g.append(note(150, 85, "fixed contact", 12))
g.append(note(370, 85, "moving contact", 12))
g.append(fvec(430, 160, 500, 160, CC, 2))
g.append(note(465, 180, "pulled apart", 11))
arc = []
for i in range(41):
    x = 200 + 120 * i / 40
    arc.append((x, 120 + 9 * math.sin(i / 40 * 3 * math.pi) * math.sin(i / 40 * math.pi)))
g.append(poly(arc, ORANGE, 5))
g.append(poly(arc, RED, 1.6))
for x, y, s in ((220, 100, "+"), (250, 142, "−"), (275, 98, "+"), (300, 140, "−"), (238, 128, "−"), (288, 112, "+")):
    g.append(note(x, y, s, 13, color=BLUE, weight="bold"))
g.append(note(260, 72, "arc", 14, color=RED, weight="bold"))
g.append(lines(270, 210, ["the hot gap is full of ions and electrons, so current keeps flowing through it",
                          "the breaker's real job is to remove them and keep them away"], 12, gap=17))
save("c-ps16-contacts", svg(540, 240, *g))


# The race after current zero (Slepian)
g = []
ox, oy, W, H = 70, 260, 520, 210
g += frame(ox, oy, W, H, "time after current zero", "voltage")
sx, sy = W / 1.0, H / 2.2
g.append(trace(lambda t: 2.0 * (1 - math.exp(-t / 0.3)), 0, 1, ox, oy, sx, sy, GREEN, 3))
g.append(note(ox + 0.95 * sx, oy - 2.0 * (1 - math.exp(-0.95 / 0.3)) * sy - 10, "strength of the gap", 12, color=GREEN, anchor="end", weight="bold"))
g.append(trace(lambda t: 0.7 * (1 - math.exp(-t / 1.2) * math.cos(math.pi * t / 0.6)), 0, 1, ox, oy, sx, sy, BLUE, 2.4))
g.append(note(ox + 0.55 * sx, oy - 0.55 * sy, "slow restriking voltage: arc stays out", 12, color=BLUE, anchor="start"))
tc = 0.085
g.append(trace(lambda t: 1 - math.cos(math.pi * t / 0.25), 0, tc + 0.02, ox, oy, sx, sy, RED, 2.4))
xc, yc = ox + tc * sx, oy - (1 - math.cos(math.pi * tc / 0.25)) * sy
g.append(dot(xc, yc, 6, RED))
g.append(note(ox + 20, oy - H + 10, "fast restriking voltage overtakes", 12, color=RED, anchor="start"))
g.append(note(ox + 20, oy - H + 26, "the gap: arc strikes again", 12, color=RED, anchor="start"))
g.append(fvec(ox + 60, oy - H + 34, xc + 2, yc - 8, RED, 1.4))
save("c-ps16-race", svg(780, 290, *g))


# Circuit that makes the restriking voltage, and its waveform
g = []
top, bot = 70, 200
g.append(source(50, 135))
g.append(cline(50, top, 50, 117))
g.append(cline(50, 153, 50, bot))
g.append(cline(50, top, 100, top))
g.append(coil_h(100, 180, top, 4))
g.append(note(140, top - 18, "L (source)", 12))
g.append(cline(180, top, 260, top))
g.append(dot(230, top, 4))
g.append(cline(230, top, 230, 128))
g.append(cap_v(230, 135))
g.append(cline(230, 142, 230, bot))
g.append(note(212, 140, "C", 13, anchor="end", weight="bold"))
g.append(poly([(260, top), (290, top - 16)], CC, 2.4))
g.append(dot(260, top, 3.5))
g.append(dot(300, top, 3.5))
g.append(note(280, top - 26, "breaker", 12))
g.append(cline(300, top, 340, top))
g.append(cline(340, top, 340, 110))
g.append(bolt(340, 110, 150))
g.append(cline(340, 150, 340, bot))
g.append(cline(50, bot, 340, bot))
g.append(note(340, bot + 20, "fault", 12, color=RED))
g.append(note(50, bot + 20, "e = Vm at current zero", 11, anchor="start"))
ox, oy, W, H = 400, 200, 240, 140
g += frame(ox, oy, W, H, "t", "v across contacts")
sy = H / 2.2
g.append(cline(ox, oy - sy, ox + W, oy - sy, GRAY, 1.2, dash="5 4"))
g.append(note(ox - 4, oy - sy + 4, "Vm", 11, anchor="end"))
g.append(note(ox - 4, oy - 2 * sy + 4, "2Vm", 11, anchor="end"))
g.append(trace(lambda t: 1 - math.cos(2 * math.pi * t), 0, 1.5, ox, oy, W / 1.5, sy, RED, 2.4))
g.append(note(ox + W / 3 + 6, oy - 2 * sy - 6, "peak 2Vm", 11, color=RED, anchor="start"))
save("c-ps16-trvckt", svg(700, 240, *g))


# Current chopping
g = []
ox, oy, W, H = 60, 150, 560, 110
g.append(fvec(ox, oy, ox + W + 16, oy, CC, 1.4))
g.append(fvec(ox, oy + H, ox, oy - H - 10, CC, 1.4))
g.append(note(ox + W + 20, oy + 4, "t", 12, anchor="start", italic=True))
tch = 0.40
sx = W / 1.0
g.append(trace(lambda t: 0.35 * math.sin(2 * math.pi * t), 0, tch, ox, oy, sx, H, BLUE, 2.4))
g.append(trace(lambda t: 0.35 * math.sin(2 * math.pi * t), tch, 0.5, ox, oy, sx, H, BLUE, 1.4, dash="4 4"))
yc = oy - 0.35 * math.sin(2 * math.pi * tch) * H
g.append(cline(ox + tch * sx, yc, ox + tch * sx, oy, BLUE, 2.4))
g.append(note(ox + tch * sx, oy - 0.35 * H - 18, "current forced to zero early", 12, color=BLUE, anchor="end"))
g.append(trace(lambda t: math.exp(-(t - tch) / 0.12) * math.sin(2 * math.pi * (t - tch) / 0.09), tch, 1.0, ox, oy, sx, H * 0.95, RED, 2.2, n=600))
g.append(note(ox + 0.47 * sx, oy - H - 4, "voltage across the contacts: i·√(L/C)", 12, color=RED, anchor="start", weight="bold"))
g.append(note(ox + 0.1 * sx, oy + 40, "small magnetising current", 12, color=BLUE))
save("c-ps16-chop", svg(680, 290, *g))


# Breaking a capacitive current
g = []
ox, oy, W, H = 70, 150, 540, 60
g.append(fvec(ox - 20, oy, ox + W + 16, oy, CC, 1.4))
g.append(note(ox + W + 20, oy + 4, "t", 12, anchor="start", italic=True))
a, b = -0.25, 1.0
sx = W / (b - a)
X0 = ox - a * sx
g.append(cline(X0, oy - 2 * H - 20, X0, oy + H + 20, GRAY, 1.2, dash="4 4"))
g.append(note(X0, oy + H + 34, "current zero: breaker opens", 11, color=GRAY))
g.append(trace(lambda t: math.cos(2 * math.pi * t), a, b, X0, oy, sx, H, BLUE, 2.4))
g.append(note(X0 + 0.5 * sx, oy + H + 16, "supply side swings to −Vm", 11, color=BLUE))
g.append(cline(X0, oy - H, X0 + b * sx, oy - H, GREEN, 2.6))
g.append(note(X0 + 0.78 * sx, oy - H - 8, "line (capacitor) stays charged at +Vm", 11, color=GREEN))
g.append(fvec(X0 + 0.5 * sx, oy + H, X0 + 0.5 * sx, oy - H, RED, 2.4))
g.append(fvec(X0 + 0.5 * sx, oy - H, X0 + 0.5 * sx, oy + H, RED, 2.4))
g.append(note(X0 + 0.5 * sx + 8, oy - 30, "2Vm across the gap", 12, color=RED, anchor="start", weight="bold"))
save("c-ps16-capacitive", svg(700, 260, *g))


# Switching sequence: isolator, breaker, earthing switch
g = []
y = 90
g.append(cline(40, 40, 40, 140, CC, 5))
g.append(note(40, 30, "bus", 12, weight="bold"))
g.append(cline(40, y, 110, y, CC, 2.2))
g.append(dot(110, y, 3.5))
g.append(poly([(110, y), (148, y - 20)], CC, 2.4))
g.append(dot(150, y, 3.5))
g.append(note(130, y + 28, "isolator", 11))
g.append(cline(150, y, 230, y, CC, 2.2))
g.append(rbox(230, y - 18, 280, y + 18, CC, fill=ORANGE, op=0.2, width=2))
g.append(note(255, y + 4, "CB", 12, weight="bold"))
g.append(cline(280, y, 360, y, CC, 2.2))
g.append(dot(360, y, 3.5))
g.append(poly([(360, y), (398, y - 20)], CC, 2.4))
g.append(dot(400, y, 3.5))
g.append(note(380, y + 28, "isolator", 11))
g.append(cline(400, y, 600, y, CC, 2.2))
g.append(note(600, y - 10, "to line", 11, anchor="end"))
g.append(cline(480, y, 480, y + 20, CC, 2))
g.append(dot(480, y + 20, 3.5))
g.append(poly([(480, y + 20), (500, y + 52)], CC, 2.4))
g.append(dot(480, y + 60, 3.5))
g.append(ground(480, y + 60))
g.append(note(510, y + 46, "earthing switch", 11, anchor="start"))
for x, yy, n, col in ((255, y - 32, "1", RED), (130, y - 38, "2", BLUE), (380, y - 38, "2", BLUE), (520, y + 70, "3", GREEN)):
    g.append(fcircle(x, yy, 11, col, fill=col, op=0.2))
    g.append(note(x, yy + 4, n, 12, color=col, weight="bold"))
g.append(lines(320, 210, ["To take the line out: 1 open the breaker (it can break current),",
                          "2 then open the isolators (no current left), 3 then earth the dead line.",
                          "To put it back: the same steps in reverse."], 12, gap=17))
save("c-ps16-sequence", svg(640, 270, *g))


# Surge arrester: non-linear V-I curve
g = []
ox, oy, W, H = 80, 250, 480, 200
g += frame(ox, oy, W, H, "current through arrester", "voltage across it")
g.append(cline(ox, oy - 0.55 * H, ox + W, oy - 0.55 * H, GRAY, 1.2, dash="5 4"))
g.append(note(ox - 6, oy - 0.55 * H + 4, "normal peak", 11, anchor="end"))
g.append(trace(lambda u: 0.55 + 0.45 * (u ** 0.08) - 0.45 * (0.001 ** 0.08) if u > 0.001 else 0.55 * u / 0.001, 0, 1, ox, oy, W, H, PURPLE, 3, n=600))
g.append(trace(lambda u: min(1.05, 3.5 * u), 0, 0.3, ox, oy, W, H, GRAY, 1.6, dash="6 4"))
g.append(note(ox + 0.3 * W + 10, oy - H + 30, "ordinary resistor", 11, color=GRAY, anchor="start"))
g.append(note(ox + W - 4, oy - 0.98 * H - 10, "zinc oxide arrester", 12, color=PURPLE, anchor="end", weight="bold"))
g.append(note(ox + 110, oy - 0.3 * H, "normal voltage:", 11, anchor="start"))
g.append(note(ox + 110, oy - 0.3 * H + 15, "only a tiny leakage current", 11, anchor="start"))
g.append(note(ox + 0.55 * W, oy - 0.62 * H + 50, "surge: thousands of amperes flow,", 11, anchor="start"))
g.append(note(ox + 0.55 * W, oy - 0.62 * H + 65, "but the voltage rises only a little", 11, anchor="start"))
save("c-ps16-arrester", svg(780, 290, *g))
