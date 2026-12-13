"""Concept figures for Power Systems (load frequency control).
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




def fig_droop():
    a = plot([[(p, 50 - 2 * p) for p in (0, 1.0)]], xmax=1.1, xmin=0, ymin=47.5, ymax=50.6, w=600, h=280, xlabel="output (pu)", ylabel="f (Hz)", left=60,
             xticks=[(1.0, "full load")], yticks=[(50, "50"), (48, "48")], guides=[((1.0, 47.5), (1.0, 48))],
             notes=[(0.4, 49.85, "4 % droop: frequency falls 2 Hz from no load to full load", "start"),
                    (0.45, 49.55, "R = Δf / ΔP; a smaller R means a stiffer unit that takes more load", "start")])
    write("c-ps11-droop", svg(650, 290, a))


def fig_response():
    ts = [i * 0.2 for i in range(101)]
    prim = [(t, -0.6 * (1 - math.exp(-t / 1.2)) - 0.5 * math.exp(-t / 1.2) * math.sin(t * 1.4)) for t in ts]
    sec = [(t, p if t < 6 else p * math.exp(-(t - 6) / 3)) for t, p in prim]
    a = plot([sec], dashed=[prim], xmax=20.5, ymin=-1.1, ymax=0.4, w=640, h=280, xlabel="t", ylabel="Δf", left=50,
             notes=[(7.5, -0.78, "primary only (dashed): settles with a steady error", "start"),
                    (9.5, 0.22, "with secondary (integral) control: back to zero", "start")])
    write("c-ps11-response", svg(690, 290, a))


FIGS = {"c-ps11-droop": fig_droop, "c-ps11-response": fig_response}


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
from figkit import vec as fvec  # noqa: E402

save = write

# Water tank picture of the power balance
g = []
g.append(rbox(200, 70, 340, 230, CC, width=2))
g.append(rbox(202, 130, 338, 228, BLUE, fill=BLUE, op=0.35, width=0))
g.append(cline(195, 130, 345, 130, BLUE, 1.6, "5 4"))
g.append(note(355, 134, "level = frequency (50 Hz)", 12, color=BLUE, anchor="start", weight="bold"))
g.append(fvec(120, 45, 230, 45, GREEN, 3))
g.append(cline(230, 45, 230, 80, GREEN, 3))
g.append(note(110, 40, "tap = generation", 12, color=GREEN, anchor="end", weight="bold"))
g.append(note(110, 56, "(fuel / steam)", 11, color=GREEN, anchor="end"))
g.append(cline(310, 230, 310, 255, RED, 3))
g.append(fvec(310, 255, 430, 255, RED, 3))
g.append(note(440, 252, "drain = load", 12, color=RED, anchor="start", weight="bold"))
g.append(lines(270, 290, ["tap = drain: level steady.  More load: level falls, until the tap is opened more.",
                          "the stored water is the rotors' kinetic energy: it buys time, it cannot last"], 12, color=PURPLE))
save("c-ps11-tank", svg(560, 320, *g))

# Rate of fall right after a power shortfall depends on inertia
g = []
X, Y, P = axes(80, 55, 380, 190, 0, 1.6, 48.3, 50.2, "time after the loss (s)", "f (Hz)")
g += P
g.append(poly([(X(0), Y(50)), (X(1.6), Y(50 - 0.5 * 1.6))], BLUE, 2.4))
g.append(poly([(X(0), Y(50)), (X(1.6), Y(50 - 1.0 * 1.6))], RED, 2.4))
for v in (50, 49.5, 49, 48.5):
    g.append(note(X(0) - 8, Y(v) + 4, str(v), 11, color=GRAY, anchor="end"))
for t in (0.5, 1, 1.5):
    g.append(note(X(t), Y(48.3) + 16, str(t), 11, color=GRAY))
g.append(note(X(1.6), Y(49.62), "H = 5 s: 0.5 Hz per s", 12, color=BLUE, anchor="end", weight="bold"))
g.append(note(X(1.1), Y(48.5) + 4, "H = 2.5 s: 1 Hz per s", 12, color=RED, anchor="end", weight="bold"))
g.append(note(270, 300, "a sudden 10 % shortfall, before the governors act: less inertia, faster fall", 12, color=PURPLE))
save("c-ps11-rocof", svg(540, 315, *g))

# Two droop lines meet one frequency: each extra output read off its own line
g = []
X, Y, P = axes(80, 55, 380, 190, 0, 60, 49.45, 50.05, "extra output ΔP (MW)", "f (Hz)")
g += P
g.append(poly(curve(lambda p: 50 - p / 100, 0, 55, X, Y), BLUE, 2.4))
g.append(poly(curve(lambda p: 50 - p / 40, 0, 21, X, Y), RED, 2.4))
g.append(cline(X(0), Y(49.7), X(60), Y(49.7), GREEN, 1.4, "5 4"))
for p in (12, 30):
    g.append(dot(X(p), Y(49.7), 4.5))
    g.append(cline(X(p), Y(49.7), X(p), Y(49.45), GRAY, 0.8, "3 3"))
    g.append(note(X(p), Y(49.45) + 16, str(p), 11, color=GRAY))
for v in (50, 49.7, 49.5):
    g.append(note(X(0) - 8, Y(v) + 4, str(v), 11, color=GRAY, anchor="end"))
g.append(note(X(60), Y(50.0), "unit 1: 200 MW, 4 % → 100 MW per Hz", 12, color=BLUE, anchor="end", weight="bold"))
g.append(note(X(60), Y(49.93), "unit 2: 100 MW, 5 % → 40 MW per Hz", 12, color=RED, anchor="end", weight="bold"))
g.append(lines(270, 300, ["a 42 MW load rise pulls the frequency down 0.3 Hz;",
                          "each unit gives what its own line says at 49.7 Hz: 30 + 12 = 42 MW"], 12, color=GREEN))
save("c-ps11-share", svg(540, 330, *g))

# Secondary control slides the droop line up
g = []
X, Y, P = axes(80, 55, 380, 190, 0, 200, 49.5, 50.3, "output (MW)", "f (Hz)")
g += P
g.append(poly(curve(lambda p: 51.0 - p / 100, 72, 150, X, Y), BLUE, 2.4))
g.append(poly(curve(lambda p: 51.3 - p / 100, 102, 180, X, Y), GREEN, 2.4, dash="7 5"))
g.append(cline(X(0), Y(50), X(200), Y(50), GRAY, 1, "3 3"))
pts = [(100, 50.0, "A: before, 100 MW at 50 Hz", CC), (130, 49.7, "B: governor alone, 130 MW at 49.7 Hz", RED),
       (130, 50.0, "C", GREEN)]
for p, f, lab, col in pts:
    g.append(dot(X(p), Y(f), 5, col))
g.append(note(X(100) - 6, Y(50) - 10, "A", 13, color=CC, anchor="end", weight="bold"))
g.append(note(X(130) - 8, Y(49.7) + 4, "B", 13, color=RED, anchor="end", weight="bold"))
g.append(note(X(130) + 8, Y(50) - 8, "C", 13, color=GREEN, anchor="start", weight="bold"))
g.append(fvec(X(150), Y(49.85), X(150) + 20, Y(49.85) - 22, GREEN, 1.8))
g.append(lines(X(200), Y(50.25), ["set point raised:", "line moves up"], 12, anchor="end", color=GREEN))
for v in (50, 49.7):
    g.append(note(X(0) - 8, Y(v) + 4, str(v), 11, color=GRAY, anchor="end"))
g.append(lines(270, 290, ["A → B: primary control, in seconds; frequency stays low",
                          "B → C: secondary control, over minutes; frequency back to 50 Hz"], 12, color=PURPLE))
save("c-ps11-shift", svg(540, 320, *g))

# Two areas joined by a tie line
g = []
g.append(tbox(40, 60, 200, 150, ["area 1", "β₁ = 840 MW/Hz", "no load change"], BLUE, fill=BLUE))
g.append(tbox(340, 60, 500, 150, ["area 2", "β₂ = 840 MW/Hz", "load +100 MW"], RED, fill=RED))
g.append(cline(200, 105, 340, 105, CC, 3))
g.append(fvec(230, 90, 310, 90, ORANGE, 2.2))
g.append(note(270, 80, "tie: +50 MW", 12, color=ORANGE, weight="bold"))
g.append(note(270, 40, "Δf = −0.0595 Hz everywhere", 11, color=GRAY))
g.append(lines(120, 185, ["ACE₁ = ΔP_tie + βΔf", "= 50 − 50 = 0", "area 1 does nothing more"], 12, color=BLUE, gap=17))
g.append(lines(420, 185, ["ACE₂ = ΔP_tie + βΔf", "= −50 − 50 = −100", "area 2 raises 100 MW"], 12, color=RED, gap=17))
g.append(note(270, 260, "each area ends up covering its own load change; the tie flow goes back to schedule", 12, color=PURPLE))
save("c-ps11-twoarea", svg(540, 280, *g))
