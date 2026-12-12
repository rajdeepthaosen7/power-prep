"""Concept figures for Electrical Machines Ch 7 (starting and speed control of induction motors).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode)."""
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




def kloss(s, sm, tm=1.0):
    if abs(s) < 1e-9:
        return 0.0
    return 2 * tm / (s / sm + sm / s)


# ---------------- 1. star-delta starter ----------------
def fig_star_delta():
    g = []
    for k, (title, star) in enumerate([("(a) Start: windings in STAR", True), ("(b) Run: windings in DELTA", False)]):
        cx, cy, r = 200 + k * 420, 150, 95
        pts = [pol(cx, cy, r, a) for a in (90, 210, 330)]
        cols = [BLUE, RED, GREEN]
        if star:
            for (px, py), c in zip(pts, cols):
                g.append(f'<g style="color:{c}">' + coil_zig(cx, cy, px, py, n=5, amp=7) + '</g>')
            g.append(circle(cx, cy, 3.5, 'fill="currentColor"'))
            g.append(ctext(cx + 60, cy + 70, "each winding gets V(L)/√3", PURPLE, size=12, italic=False))
        else:
            for i, c in enumerate(cols):
                (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 3]
                g.append(f'<g style="color:{c}">' + coil_zig(x1, y1, x2, y2, n=6, amp=7) + '</g>')
            g.append(ctext(cx, cy + 10, "each winding", PURPLE, size=12, italic=False))
            g.append(ctext(cx, cy + 26, "gets full V(L)", PURPLE, size=12, italic=False))
        for (px, py), lab in zip(pts, ["A", "B", "C"]):
            g.append(circle(px, py, 4, 'stroke="currentColor" fill="none" stroke-width="1.4"'))
            lx, ly = pol(cx, cy, r + 20, math.degrees(math.atan2(cy - py, px - cx)))
            g.append(text(lx, ly, lab, size=13, weight="600"))
        g.append(text(cx, 290, title, size=13, weight="600"))
    g.append(text(410, 140, "switch over", size=12))
    g.append(text(410, 156, "near full speed", size=12))
    g.append(vec(370, 170, 450, 170, width=2))
    g.append(text(410, 20, "Star at start: voltage per winding ÷ √3, so torque and line current fall to 1/3", size=12))
    write("em7-star-delta", svg(820, 305, *g))


# ---------------- 2. rotor resistance starting ----------------
def fig_rotor_start():
    xs = [i / 200 for i in range(0, 201)]
    series = [[(x, kloss(1 - x, sm)) for x in xs] for sm in (1.0, 0.5, 0.25, 0.1)]
    a = plot(series, xmax=1.08, ymin=0, ymax=1.2, w=630, h=300, xlabel="speed N", ylabel="T", left=70,
             xticks=[(1.0, "Ns")], yticks=[(1.0, "T(max)")],
             notes=[(0.02, 1.1, "all resistance in: T(max) right at start", "start"),
                    (0.95, 1.1, "all cut out", "end"), (0.5, 0.2, "cut the resistance out step by step", "middle"),
                    (0.5, 0.12, "as the motor speeds up", "middle")])
    write("em7-rotor-start", svg(680, 310, a))


# ---------------- 3. V/f family ----------------
def fig_vf_family():
    series = []
    for f in (0.25, 0.5, 0.75, 1.0):
        sm = 0.15 / f
        pts = []
        for i in range(0, 401):
            n = i / 400 * f  # speed as fraction of rated Ns
            s = 1 - n / f
            pts.append((n, kloss(s, sm)))
        series.append(pts)
    a = plot(series, xmax=1.12, ymin=0, ymax=1.25, w=640, h=300, xlabel="speed N", ylabel="T", left=70,
             xticks=[(0.25, "f/4"), (0.5, "f/2"), (0.75, "3f/4"), (1.0, "rated f")], yticks=[(1.0, "T(max)")],
             notes=[(0.5, 1.15, "V/f kept constant: same T(max), curves just shift", "middle")])
    write("em7-vf-family", svg(690, 310, a))


# ---------------- 4. V/f regions ----------------
def fig_vf_regions():
    tq = [(0, 1.0), (1.0, 1.0)] + [(1 + i / 50, 1 / (1 + i / 50)) for i in range(0, 51)]
    pw = [(0, 0), (1.0, 1.0), (2.0, 1.0)]
    vt = [(0, 0.05), (1.0, 1.0), (2.0, 1.0)]
    a = plot([tq, pw], dashed=[vt], xmax=2.1, ymin=0, ymax=1.3, w=640, h=300, xlabel="speed", ylabel="", left=60,
             xticks=[(1.0, "base speed"), (2.0, "2 × base")], yticks=[(1.0, "rated")],
             guides=[((1.0, 0), (1.0, 1.25))],
             notes=[(0.5, 1.2, "CONSTANT TORQUE", "middle"), (0.5, 1.12, "V and f raised together, flux constant", "middle"),
                    (1.55, 1.2, "CONSTANT POWER", "middle"), (1.55, 1.12, "V stuck at rated, flux falls", "middle"),
                    (0.47, 0.5, "power (voltage dashed)", "start"), (0.25, 0.92, "torque", "middle"), (1.6, 0.56, "torque falls as 1/f", "start"),
                    (1.3, 0.9, "power and voltage stay at rated", "start")])
    write("em7-vf-regions", svg(690, 310, a))


# ---------------- 5. stator voltage control ----------------
def fig_voltage_control():
    xs = [i / 200 for i in range(0, 201)]
    sm = 0.3
    series = [[(x, v * v * kloss(1 - x, sm)) for x in xs] for v in (1.0, 0.8, 0.6)]
    fan = [(x, 0.85 * x * x) for x in xs]
    a = plot(series, dashed=[fan], xmax=1.08, ymin=0, ymax=1.28, w=630, h=300, xlabel="speed N", ylabel="T", left=60,
             xticks=[(1.0, "Ns")],
             notes=[(0.4, 0.93, "full V", "middle"), (0.6, 0.72, "0.8 V", "middle"), (0.6, 0.4, "0.6 V", "middle"),
                    (0.3, 0.16, "fan load: T grows as speed²", "middle"),
                    (0.98, 1.22, "lower V: crosses the fan curve at lower speed", "end")])
    write("em7-voltage-control", svg(680, 310, a))


FIGS = {
    "em7-star-delta": fig_star_delta,
    "em7-rotor-start": fig_rotor_start,
    "em7-vf-family": fig_vf_family,
    "em7-vf-regions": fig_vf_regions,
    "em7-voltage-control": fig_voltage_control,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
