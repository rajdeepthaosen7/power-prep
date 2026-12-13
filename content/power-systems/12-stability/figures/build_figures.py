"""Concept figures for Power Systems (stability).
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




def fig_swing():
    ts = [i * 0.03 for i in range(101)]
    stable = [(t, 30 + 40 * math.exp(-t / 2.5) * math.sin(4 * t)) for t in ts]
    unstable = [(t, 30 + 40 * math.sin(4 * min(t, 0.39)) + (0 if t < 0.39 else 400 * (t - 0.39) ** 2)) for t in ts]
    a = plot([stable, unstable], xmax=3.1, ymin=0, ymax=230, w=620, h=280, xlabel="t (s)", ylabel="δ", left=55,
             yticks=[(30, "δ0"), (180, "180°")],
             notes=[(1.2, 75, "stable: δ swings and settles", "start"), (1.0, 165, "unstable: δ keeps growing (loses step)", "start")])
    write("c-ps12-swing", svg(670, 290, a))


def fig_eac():
    o = []
    ox, oy, sx, sy = 60, 300, 2.4, 200
    def X(d): return ox + d * sx
    def Y(p): return oy - p * sy
    o.append(vec(ox, oy, X(190), oy, "currentColor", 1.2, head=7)); o.append(vec(ox, oy, ox, Y(1.15), "currentColor", 1.2, head=7))
    o.append(ctext(X(190) + 8, oy, "δ", "currentColor", 13, anchor="start")); o.append(ctext(ox - 6, Y(1.12), "P", "currentColor", 13, anchor="end"))
    pts = " ".join(f"{X(d):.1f},{Y(math.sin(math.radians(d))):.1f}" for d in range(0, 181, 3))
    o.append(f'<polyline points="{pts}" stroke="currentColor" fill="none" stroke-width="2"/>')
    p0, p1 = 0.4, 0.7
    d0 = math.degrees(math.asin(p0)); d1 = math.degrees(math.asin(p1)); dm = 180 - d1
    # A1 area between p1 line and curve from d0 to d1
    a1 = [(X(d0), Y(p1))] + [(X(d), Y(math.sin(math.radians(d)))) for d in [d0 + (d1 - d0) * k / 20 for k in range(21)]]
    o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in a1) + f'" fill="{RED}" fill-opacity="0.3" stroke="none"/>')
    dmax = 98.0
    a2 = [(X(d), Y(math.sin(math.radians(d)))) for d in [d1 + (dmax - d1) * k / 20 for k in range(21)]] + [(X(dmax), Y(p1))]
    o.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in a2) + f'" fill="{GREEN}" fill-opacity="0.3" stroke="none"/>')
    o.append(line(ox, Y(p0), X(180), Y(p0), DASH)); o.append(line(ox, Y(p1), X(180), Y(p1), f'stroke="{BLUE}" stroke-width="1.8"'))
    o.append(ctext(X(182), Y(p0), "old Pm", "currentColor", 12, anchor="start", italic=False)); o.append(ctext(X(182), Y(p1), "new Pm", BLUE, 12, anchor="start", italic=False))
    o.append(ctext((X(d0) + X(d1)) / 2 - 4, Y(p1) + 14, "A1", RED, 14, weight="600")); o.append(ctext(X(80), Y(p1) - 18, "A2", GREEN, 14, weight="600"))
    for d, lab in [(d0, "δ0"), (d1, "δ1"), (dmax, "δmax"), (dm, "δ critical")]:
        o.append(line(X(d), oy, X(d), oy + 6)); o.append(ctext(X(d), oy + 18, lab, "currentColor", 11))
    o.append(ctext(430, 30, "A1: rotor speeds up (Pm > Pe)", RED, 12, italic=False))
    o.append(ctext(430, 50, "A2: rotor slows down (Pe > Pm)", GREEN, 12, italic=False))
    o.append(ctext(430, 70, "stable if A2 can grow as large as A1 before δ critical", "currentColor", 12, italic=False))
    write("c-ps12-eac", svg(640, 340, "\n".join(o)))


FIGS = {"c-ps12-swing": fig_swing, "c-ps12-eac": fig_eac}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, cline, curve,  # noqa: E402,F811
                    dot, lines, note, path, poly, polygon, rbox, tbox)
from figkit import circle as fcircle  # noqa: E402
from figkit import vec as fvec  # noqa: E402

save = write
RAD = math.radians

# The rotor angle: rotor axis ahead of a reference that spins at synchronous speed
g = []
cx, cy, R = 200, 160, 95
g.append(fcircle(cx, cy, R, CC, fill=GRAY, op=0.08, width=2))
ref = (cx + R * 1.25 * math.cos(RAD(-10)), cy + R * 1.25 * math.sin(RAD(-10)))
rot = (cx + R * 1.25 * math.cos(RAD(-45)), cy + R * 1.25 * math.sin(RAD(-45)))
g.append(fvec(cx, cy, *ref, GRAY, 2, dash=True))
g.append(fvec(cx, cy, *rot, BLUE, 3))
g.append(path(f"M {cx + 55 * math.cos(RAD(-10)):.1f} {cy + 55 * math.sin(RAD(-10)):.1f} "
              f"A 55 55 0 0 0 {cx + 55 * math.cos(RAD(-45)):.1f} {cy + 55 * math.sin(RAD(-45)):.1f}", PURPLE, 2))
g.append(note(cx + 72, cy - 30, "δ", 16, color=PURPLE, weight="bold"))
g.append(note(ref[0] + 6, ref[1] + 4, "reference: turns at exactly 3000 rpm", 12, color=GRAY, anchor="start"))
g.append(note(rot[0] + 6, rot[1] - 4, "rotor axis", 12, color=BLUE, anchor="start", weight="bold"))
# turbine pushes forward (anticlockwise on screen = rotation direction), grid pulls back
g.append(fvec(cx - 20, cy + R + 14, cx + 70, cy + R + 14, GREEN, 3))
g.append(note(cx + 76, cy + R + 18, "turbine pushes it forward: Pm", 12, color=GREEN, anchor="start", weight="bold"))
g.append(fvec(cx + 20, cy + R + 40, cx - 70, cy + R + 40, RED, 3))
g.append(note(cx + 30, cy + R + 44, "grid holds it back: Pe", 12, color=RED, anchor="start", weight="bold"))
g.append(note(cx, cy - R - 12, "rotor turns anticlockwise in this picture", 11, color=GRAY))
g.append(lines(270, 335, ["Pm = Pe: δ stays fixed, rotor and reference turn together.",
                          "Pm > Pe: rotor creeps ahead, δ grows.   Pm < Pe: it falls back, δ shrinks."],
               12, color=PURPLE))
save("c-ps12-rotor", svg(560, 365, *g))

# Power-angle curve: why the left crossing is stable and the right one is not
g = []
X, Y, P = axes(70, 55, 420, 200, 0, 180, 0, 2.3, "δ (degrees)", "P (pu)")
g += P
g.append(poly(curve(lambda d: 2 * math.sin(RAD(d)), 0, 180, X, Y), BLUE, 2.4))
g.append(cline(X(0), Y(1), X(180), Y(1), GREEN, 2, "7 5"))
g.append(note(X(180) + 4, Y(1) + 4, "Pm = 1", 12, color=GREEN, anchor="start", weight="bold"))
g.append(note(X(90), Y(2) - 10, "Pmax = EV/X = 2 at 90°", 12, color=BLUE, weight="bold"))
g.append(cline(X(90), Y(0), X(90), Y(2), GRAY, 1, "3 3"))
g.append(dot(X(30), Y(1), 6, GREEN))
g.append(dot(X(150), Y(1), 6, RED))
g.append(note(X(30) - 10, Y(1) - 10, "a: 30°", 12, color=GREEN, anchor="end", weight="bold"))
g.append(note(X(150) + 10, Y(1) - 10, "b: 150°", 12, color=RED, anchor="start", weight="bold"))
for d in (0, 30, 90, 150, 180):
    g.append(note(X(d), Y(0) + 16, str(d), 11, color=GRAY))
g.append(lines(270, 300, ["at a, a nudge forward makes Pe bigger than Pm: the rotor is pushed back (stable)",
                          "at b, a nudge forward makes Pe smaller than Pm: the rotor runs away (unstable)"], 12, color=PURPLE))
save("c-ps12-pdelta", svg(540, 325, *g))

# The rotor as a ball in a valley
g = []
V = lambda d: (-RAD(d) - 2 * math.cos(RAD(d))) - (-RAD(30) - 2 * math.cos(RAD(30)))  # noqa: E731
X, Y, P = axes(70, 55, 420, 190, 0, 180, 0, 1.5, "δ (degrees)", "stored-energy height (pu·rad)")
g += P
g.append(poly(curve(V, 0, 180, X, Y), BLUE, 2.6))
g.append(fcircle(X(30), Y(0) - 9, 9, ORANGE, fill=ORANGE, op=0.8, width=1.5))
g.append(dot(X(150), Y(V(150)), 5, RED))
g.append(cline(X(30), Y(V(150)), X(150), Y(V(150)), RED, 1.4, "5 4"))
g.append(fvec(X(40), Y(0) + 0, X(40), Y(V(150)) + 2, RED, 1.6))
g.append(note(X(42), Y(0.7), "1.37", 13, color=RED, anchor="start", weight="bold"))
g.append(note(X(30), Y(0) + 18, "30°: valley floor", 11, color=ORANGE))
g.append(note(X(150), Y(V(150)) - 12, "lip at 150°", 12, color=RED, weight="bold"))
g.append(note(X(178), Y(V(178)) + 22, "past the lip it rolls away", 11, color=RED, anchor="end"))
g.append(lines(270, 290, ["Pm = 1, Pmax = 2: the rotor rests at the bottom.",
                          "a disturbance gives it a kick of energy (area A1).",
                          "less than the lip height: it rolls back and forth. More: it goes over."],
               12, color=PURPLE))
save("c-ps12-valley", svg(560, 335, *g))

# Three-phase fault, Pe = 0 during the fault, cleared at the critical angle
g = []
dcr = 79.56
X, Y, P = axes(70, 55, 420, 200, 0, 180, 0, 2.3, "δ (degrees)", "P (pu)")
g += P
a1 = [(X(30), Y(0)), (X(30), Y(1)), (X(dcr), Y(1)), (X(dcr), Y(0))]
g.append(polygon(a1, RED, fill=RED, op=0.3, width=0))
a2 = curve(lambda d: 2 * math.sin(RAD(d)), dcr, 150, X, Y, 60) + [(X(150), Y(1)), (X(dcr), Y(1))]
g.append(polygon(a2, GREEN, fill=GREEN, op=0.3, width=0))
g.append(poly(curve(lambda d: 2 * math.sin(RAD(d)), 0, 180, X, Y), BLUE, 2.4))
g.append(cline(X(0), Y(1), X(180), Y(1), GRAY, 1.6, "7 5"))
g.append(note(X(180) + 4, Y(1) + 4, "Pm = 1", 12, color=GRAY, anchor="start"))
g.append(poly([(X(30), Y(1)), (X(30), Y(0) - 3), (X(dcr), Y(0) - 3), (X(dcr), Y(2 * math.sin(RAD(dcr))))], ORANGE, 2.6))
g.append(fvec(X(45), Y(0) - 3, X(62), Y(0) - 3, ORANGE, 2.2))
g.append(note(X(55), Y(0.5), "A1 = 0.865", 13, color=RED, weight="bold"))
g.append(note(X(112), Y(1.35), "A2 = 0.865", 13, color=GREEN, weight="bold"))
for d, lab in ((30, "δ0 = 30"), (dcr, "δcr = 79.6"), (150, "δmax = 150")):
    g.append(note(X(d), Y(0) + 16, lab, 11, color=GRAY))
g.append(note(X(90), Y(2.2), "before and after the fault: P = 2 sin δ", 12, color=BLUE, weight="bold"))
g.append(lines(270, 305, ["during the fault no power gets out (orange path along the axis),",
                          "so all of Pm speeds the rotor up. Cleared at 79.6°, the green room",
                          "left above Pm is just big enough to take it all back."],
               12, color=PURPLE))
save("c-ps12-fault", svg(540, 350, *g))

# The angle runs away like a falling stone during the fault
g = []
X, Y, P = axes(70, 55, 400, 190, 0, 0.3, 0, 110, "time after the fault (s)", "δ (degrees)")
g += P
g.append(poly(curve(lambda t: 30 + math.degrees(2 * math.pi * 50 / 20 * t * t), 0, 0.27, X, Y), RED, 2.6))
g.append(cline(X(0), Y(79.56), X(0.3), Y(79.56), GREEN, 1.6, "6 4"))
g.append(note(X(0.3), Y(79.56) - 8, "δcr = 79.6°", 12, color=GREEN, anchor="end", weight="bold"))
for t, d, lab in ((0.1, 39.0, "0.1 s: 39°"), (0.2347, 79.56, "0.235 s")):
    g.append(dot(X(t), Y(d), 5, PURPLE))
    g.append(cline(X(t), Y(0), X(t), Y(d), GRAY, 1, "3 3"))
    g.append(note(X(t) - 8, Y(d) - 8, lab, 12, color=PURPLE, anchor="end", weight="bold"))
for t in (0.1, 0.2, 0.3):
    g.append(note(X(t), Y(0) + 16, str(t), 11, color=GRAY))
for v in (30, 60, 90):
    g.append(note(X(0) - 8, Y(v) + 4, str(v), 11, color=GRAY, anchor="end"))
g.append(lines(260, 300, ["δ = δ0 + (ωs·Pm / 4H)·t²: slow at first, then faster and faster",
                          "H = 5 s, Pm = 1 pu, 50 Hz: the breaker has about 0.23 s (12 cycles)"], 12, color=PURPLE))
save("c-ps12-clock", svg(520, 320, *g))

# A taller curve leaves more room
g = []
X, Y, P = axes(70, 55, 420, 200, 0, 180, 0, 3.3, "δ (degrees)", "P (pu)")
g += P
g.append(poly(curve(lambda d: 2 * math.sin(RAD(d)), 0, 180, X, Y), BLUE, 2.4))
g.append(poly(curve(lambda d: 3 * math.sin(RAD(d)), 0, 180, X, Y), GREEN, 2.4))
g.append(cline(X(0), Y(1), X(180), Y(1), GRAY, 1.6, "7 5"))
g.append(note(X(180) + 4, Y(1) + 4, "Pm = 1", 12, color=GRAY, anchor="start"))
g.append(dot(X(30), Y(1), 5, BLUE))
g.append(dot(X(19.47), Y(1), 5, GREEN))
g.append(lines(X(90), Y(1.62), ["X = 0.6: Pmax 2", "δ0 30°, t_cr 0.235 s"], 12, color=BLUE, weight="bold"))
g.append(note(X(90), Y(3) - 10, "X = 0.4 (series capacitor): Pmax 3, δ0 19.5°, t_cr 0.294 s", 12, color=GREEN, weight="bold"))
for d in (0, 90, 180):
    g.append(note(X(d), Y(0) + 16, str(d), 11, color=GRAY))
g.append(lines(270, 300, ["the same load sits lower on a taller curve: smaller starting angle, more room above Pm.",
                          "other routes: smaller A1 (fast valving, braking resistor), or clear sooner."], 12, color=PURPLE))
save("c-ps12-taller", svg(540, 325, *g))
