"""Concept figures for Power Systems (symmetrical faults).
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




def fig_envelope():
    ts = [i * 0.004 for i in range(1001)]
    def env(t): return 1.0 + 1.6 * math.exp(-t / 0.6) + 2.4 * math.exp(-t / 0.05)
    wave = [(t, env(t) * math.sin(2 * math.pi * 12 * t)) for t in ts]
    a = plot([wave], dashed=[[(t, env(t)) for t in ts]], xmax=4.1, ymin=-5.4, ymax=5.6, w=660, h=300, xlabel="t", ylabel="i", left=50,
             notes=[(0.2, 5.25, "subtransient: first cycles, X″d (largest current)", "start"),
                    (1.2, 2.7, "transient: X′d", "start"), (2.8, 1.5, "steady state: Xd", "start")])
    write("c-ps13-envelope", svg(710, 310, a))


def fig_offset():
    ts = [i * 0.0005 for i in range(201)]
    sym = [(t, math.sin(2 * math.pi * 50 * t - math.pi / 2)) for t in ts]
    asym = [(t, math.sin(2 * math.pi * 50 * t - math.pi / 2) + math.exp(-t / 0.04)) for t in ts]
    a = plot([asym], dashed=[sym, [(t, math.exp(-t / 0.04)) for t in ts]], xmax=0.102, ymin=-1.3, ymax=2.2, w=620, h=280, xlabel="t", ylabel="i", left=50,
             notes=[(0.004, 2.05, "fault at a voltage zero: current starts with a DC offset", "start"),
                    (0.045, 1.55, "peak can reach almost twice the symmetrical peak", "start"),
                    (0.06, -1.15, "dashed: symmetrical part and the decaying DC part", "start")])
    write("c-ps13-offset", svg(670, 290, a))


FIGS = {"c-ps13-envelope": fig_envelope, "c-ps13-offset": fig_offset}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, cline, coil_h, coil_v,  # noqa: E402,F811
                    curve, dot, ground, lines, note, path, poly, rbox, source, tbox)
from figkit import vec as fvec  # noqa: E402

save = write


def bolt(x, y1, y2, color=RED):
    m = (y1 + y2) / 2
    return poly([(x, y1), (x - 10, m - 4), (x + 8, m + 4), (x, y2)], color, 2.6)


# A fault is a short cut past the load
g = []
g.append(source(60, 140))
g.append(cline(60, 122, 60, 80)); g.append(cline(60, 158, 60, 200))
g.append(cline(60, 80, 130, 80)); g.append(coil_h(130, 230, 80)); g.append(cline(230, 80, 420, 80))
g.append(note(180, 52, "source + line: j0.2 pu", 12, color=BLUE, weight="bold"))
g.append(rbox(400, 110, 440, 170, CC)); g.append(cline(420, 80, 420, 110)); g.append(cline(420, 170, 420, 200))
g.append(note(450, 144, "load ≈ 1 pu", 12, color=GREEN, anchor="start", weight="bold"))
g.append(cline(60, 200, 420, 200))
g.append(bolt(310, 80, 200))
g.append(note(318, 140, "fault", 13, color=RED, anchor="start", weight="bold"))
g.append(note(36, 144, "E = 1", 12, anchor="end"))
g.append(lines(270, 245, ["normal: the load is in the path, so the current is about 1 pu",
                          "fault: the load is bypassed, only j0.2 is left: current = 1 / 0.2 = 5 pu"], 12, color=PURPLE))
save("c-ps13-bypass", svg(540, 275, *g))

# Whether a DC offset appears depends on the instant of the fault
g = []
tau = 1.5
for k, (oy, title, off, col) in enumerate(((75, "fault when the steady current would be passing through zero: no offset", 0.0, GREEN),
                                            (290, "fault at a voltage zero (pure inductance): full offset", 1.0, RED))):
    X, Y, P = axes(60, oy, 440, 140, 0, 3, -1.2, 2.1, "", "i (pu of AC peak)")
    g.append(note(X(3) + 16, Y(0) + 4, "t", 12, anchor="start", italic=True))
    g += P
    if off:
        g.append(poly(curve(lambda t: -math.cos(2 * math.pi * t), 0, 3, X, Y, 300), GRAY, 1.4, dash="5 4"))
        g.append(poly(curve(lambda t: math.exp(-t / tau), 0, 3, X, Y), ORANGE, 1.8, dash="6 4"))
        g.append(poly(curve(lambda t: -math.cos(2 * math.pi * t) + math.exp(-t / tau), 0, 3, X, Y, 300), col, 2.4))
        g.append(note(X(0.5) + 8, Y(1.72) - 2, "≈ 1.7", 12, color=RED, anchor="start", weight="bold"))
    else:
        g.append(poly(curve(lambda t: math.sin(2 * math.pi * t), 0, 3, X, Y, 300), col, 2.4))
    g.append(note(270, oy - 34, title, 12, color=col, weight="bold"))
g.append(lines(270, 470, ["grey dashed: the steady AC part; orange dashed: the DC part, which dies away",
                          "the current starts at zero either way: an inductor's current cannot jump"], 12, color=PURPLE))
save("c-ps13-dcterm", svg(540, 500, *g))

# Why the reactance grows in three stages: rotor circuits in parallel with the magnetising path
g = []
panels = (("Xd'': first cycles", ("Xad 1.0", "Xf 0.15", "Xkd 0.05"), 3, "0.1 + 1/(1 + 6.67 + 20) = 0.136", RED),
          ("Xd': next second or so", ("Xad 1.0", "Xf 0.15", "Xkd"), 2, "0.1 + (1 × 0.15)/1.15 = 0.230", ORANGE),
          ("Xd: steady state", ("Xad 1.0", "Xf", "Xkd"), 1, "0.1 + 1.0 = 1.1", BLUE))
for i, (title, labs, live, res, col) in enumerate(panels):
    ox = 20 + 210 * i
    g.append(note(ox + 95, 40, title, 13, color=col, weight="bold"))
    g.append(dot(ox + 5, 75, 4))
    g.append(cline(ox + 5, 75, ox + 20, 75)); g.append(coil_h(ox + 20, ox + 60, 75, 3)); g.append(cline(ox + 60, 75, ox + 170, 75))
    g.append(note(ox + 40, 62, "Xl 0.1", 11, color=GRAY))
    for j, lab in enumerate(labs):
        x = ox + 90 + 40 * j
        on = j < live
        c = CC if on else GRAY
        if on:
            g.append(cline(x, 75, x, 100, c)); g.append(coil_v(x, 100, 150, 3, c)); g.append(cline(x, 150, x, 180, c))
        else:
            g.append(cline(x, 75, x, 100, c, 1.2, "3 3")); g.append(cline(x, 150, x, 180, c, 1.2, "3 3"))
            g.append(note(x, 130, "off", 10, color=GRAY))
        g.append(lines(x, 194, lab.split(" "), 10, color=c, gap=12))
    g.append(cline(ox + 90, 180, ox + 170, 180))
    g.append(note(ox + 95, 236, res, 11, color=col, weight="bold"))
g.append(lines(320, 272, ["damper (kd) and field (f) circuits fight any change of flux, so at first they act like extra paths in parallel;",
                          "parallel paths make the total small. As their currents die away, the paths drop out and X grows."],
               12, color=PURPLE))
save("c-ps13-stages", svg(640, 305, *g))

# A radial chain reduced to one Thevenin reactance
g = []
g.append(source(60, 130))
g.append(cline(60, 112, 60, 80)); g.append(cline(60, 148, 60, 190)); g.append(ground(60, 190))
g.append(cline(60, 80, 100, 80))
x = 100
for lab, col in (("generator X'' 0.2", RED), ("transformer 0.1", ORANGE), ("line 0.2", BLUE)):
    g.append(coil_h(x, x + 70, 80, 4, col))
    g.append(note(x + 35, 64, lab, 11, color=col, weight="bold"))
    g.append(cline(x + 70, 80, x + 110, 80))
    x += 110
g.append(dot(430, 80, 4))
g.append(note(430, 64, "F", 13, weight="bold"))
g.append(bolt(430, 80, 170))
g.append(ground(430, 170))
g.append(note(36, 134, "E = 1", 12, anchor="end"))
g.append(lines(250, 225, ["all on 100 MVA. Seen from F with the source shorted: Xth = 0.2 + 0.1 + 0.2 = 0.5 pu",
                          "If = 1 / 0.5 = 2 pu; fault MVA = 100 / 0.5 = 200 MVA"], 12, color=PURPLE))
save("c-ps13-chain", svg(520, 255, *g))

# Feeder reactors keep a feeder fault from pulling the whole bus down
g = []
g.append(cline(60, 90, 500, 90, CC, 4))
g.append(note(510, 94, "bus", 12, anchor="start", weight="bold"))
for xg in (130, 230):
    g.append(source(xg, 40, 16)); g.append(cline(xg, 56, xg, 90))
for k, xf in enumerate((320, 400, 480)):
    g.append(cline(xf, 90, xf, 110)); g.append(coil_v(xf, 110, 160, 4, ORANGE)); g.append(cline(xf, 160, xf, 220))
    g.append(note(xf, 238, f"feeder {k + 1}", 11))
g.append(note(330, 140, "reactor", 11, color=ORANGE, anchor="start"))
g.append(bolt(400, 175, 220))
g.append(note(388, 200, "fault", 12, color=RED, weight="bold", anchor="end"))
g.append(lines(200, 155, ["the reactor takes most of the voltage", "during the fault, so the bus stays up", "and feeders 1 and 3 hardly notice"],
               12, color=PURPLE))
g.append(note(270, 272, "air-cored coils: no iron to saturate, so X stays the same at 20 times normal current", 12, color=GRAY))
save("c-ps13-reactor", svg(540, 285, *g))

# Z-bus superposition: a fault is the same as pulling a current out of bus k
g = []
g.append(rbox(80, 60, 260, 220, CC, fill=GRAY, op=0.08, r=8))
g.append(lines(170, 130, ["network with", "all sources shorted"], 12, color=GRAY))
for y, lab in ((90, "bus 1"), (140, "bus 2 (faulted)"), (190, "bus 3")):
    g.append(dot(260, y, 5))
g.append(fvec(262, 140, 350, 140, RED, 2.6))
g.append(note(306, 130, "If out", 12, color=RED, weight="bold"))
g.append(note(268, 82, "bus 1: ΔV₁ = −Z₁₂·If", 12, color=BLUE, anchor="start", weight="bold"))
g.append(note(358, 144, "bus 2: ΔV₂ = −Z₂₂·If", 12, color=RED, anchor="start", weight="bold"))
g.append(note(268, 206, "bus 3: ΔV₃ = −Z₃₂·If", 12, color=BLUE, anchor="start", weight="bold"))
g.append(lines(270, 255, ["during the fault = before the fault (every bus at 1 pu) + this change",
                          "so each bus voltage is 1 − Z(i, k)·If: only column k of Zbus is needed"], 12, color=PURPLE))
save("c-ps13-superpose", svg(540, 285, *g))
