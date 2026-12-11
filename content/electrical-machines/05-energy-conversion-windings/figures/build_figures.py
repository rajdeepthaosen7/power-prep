"""Concept figures for Electrical Machines Ch 5 (energy conversion and AC windings).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
(The q-*.svg files in this folder are question figures and are not made here.)"""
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




# ---------------- 1. electrical and mechanical degrees ----------------
def fig_angles():
    g = []
    for k, (P, title) in enumerate([(2, "(a) 2 poles: one turn = 360° electrical"), (4, "(b) 4 poles: one turn = 720° electrical")]):
        cx, cy, r = 190 + k * 400, 140, 95
        g.append(circle(cx, cy, r))
        for i in range(P):
            a = 90 + i * 360 / P
            x, y = pol(cx, cy, r - 18, a)
            col = RED if i % 2 == 0 else BLUE
            g.append(ctext(x, y, "N" if i % 2 == 0 else "S", col, size=15, italic=False, weight="700"))
        # wave around (as label)
        for i in range(P):
            a1 = 90 + i * 360 / P + 180 / P
            x1, y1 = pol(cx, cy, r + 4, a1)
            x2, y2 = pol(cx, cy, r + 26, a1)
            g.append(line(x1, y1, x2, y2, DASH))
        lab = "one N–S pair = 360° electrical"
        g.append(text(cx, cy, f"{P} poles", size=13, weight="600"))
        g.append(text(cx, 268, lab, size=12))
        g.append(text(cx, 290, title, size=13, weight="600"))
    write("em5-angles", svg(790, 305, *g))


# ---------------- 2. full and short pitch ----------------
def fig_pitch():
    g = []
    x0, w = 60, 560  # two pole pitches = 360 electrical
    y = 150
    xs = [x0 + w * i / 400 for i in range(401)]
    pts = " ".join(f"{x:.1f},{y - 70 * math.sin(2 * math.pi * (x - x0) / w):.1f}" for x in xs)
    g.append(f'<polyline points="{pts}" stroke="currentColor" fill="none" stroke-width="1.6"/>')
    g.append(line(x0, y, x0 + w + 20, y, 'stroke="currentColor" stroke-width="1"'))
    g.append(text(x0 + w / 4, y - 40, "N pole", size=12))
    g.append(text(x0 + 3 * w / 4, y + 88, "S pole", size=12))
    g.append(line(x0 + w / 2, y - 100, x0 + w / 2, y + 100, DASH))
    g.append(text(x0 + w / 2, y + 112, "180° = one pole pitch", size=12))
    # full pitch coil sides at 0 and 180
    for xx in (x0 + 0.0 * w, x0 + 0.5 * w):
        g.append(circle(xx, y, 7, f'stroke="{BLUE}" fill="{BLUE}" fill-opacity="0.35" stroke-width="2"'))
    g.append(f'<path d="M {x0:.1f} {y - 12} Q {x0 + w / 4:.1f} {y - 150} {x0 + w / 2:.1f} {y - 12}" stroke="{BLUE}" fill="none" stroke-width="2"/>')
    g.append(ctext(x0 + w / 4, y - 135, "full pitch: span 180°", BLUE, size=12, italic=False))
    # short pitch coil: 150 deg
    a = 30
    s1 = x0 + w * (a / 2) / 360
    s2 = x0 + w * (180 - a / 2) / 360
    for xx in (s1, s2):
        g.append(circle(xx, y, 7, f'stroke="{RED}" fill="{RED}" fill-opacity="0.35" stroke-width="2"'))
    g.append(f'<path d="M {s1:.1f} {y + 12} Q {(s1 + s2) / 2:.1f} {y + 120} {s2:.1f} {y + 12}" stroke="{RED}" fill="none" stroke-width="2"/>')
    g.append(ctext((s1 + s2) / 2, y + 74, "short pitch: span 180° − α", RED, size=12, italic=False))
    g.append(text(x0 + w + 30, y - 40, "kp = cos(α/2)", size=14, anchor="start", weight="600"))
    g.append(text(x0 + w + 30, y - 14, "(α = 30° here:", size=12, anchor="start"))
    g.append(text(x0 + w + 30, y + 4, "kp = cos 15° = 0.966)", size=12, anchor="start"))
    write("em5-pitch", svg(840, 290, *g))


# ---------------- 3. distribution factor phasors ----------------
def fig_distribution():
    g = []
    beta = 20
    m = 3
    ox, oy, L = 60, 220, 120
    x, y = ox, oy
    ang = 0
    tips = [(x, y)]
    for i in range(m):
        nx, ny = pol(x, y, L, ang)
        g.append(vec(x, y, nx, ny, color=BLUE, width=2.4))
        g.append(ctext((x + nx) / 2, (y + ny) / 2 + 16, f"coil {i + 1}", BLUE, size=11, italic=False))
        x, y = nx, ny
        ang += beta
    g.append(vec(ox, oy, x, y, color=PURPLE, width=2.8))
    g.append(ctext((ox + x) / 2 - 10, (oy + y) / 2 - 16, "phasor sum", PURPLE, size=12, italic=False))
    g.append(text(ox, oy + 40, "each coil's emf is shifted by the slot angle β = 20°", size=12, anchor="start"))
    g.append(text(470, 90, "kd = phasor sum ÷ arithmetic sum", size=14, anchor="start", weight="600"))
    g.append(text(470, 122, "kd = sin(mβ/2) / (m · sin(β/2))", size=13, anchor="start"))
    g.append(text(470, 150, "here m = 3, β = 20°:", size=12, anchor="start"))
    g.append(text(470, 170, "kd = sin 30° / (3 sin 10°) = 0.960", size=12, anchor="start"))
    write("em5-distribution", svg(800, 280, *g))


# ---------------- 4. reluctance torque ----------------
def fig_reluctance():
    ts = [i for i in range(0, 181)]
    Lc = [(t, 1.0 + 0.5 * math.cos(math.radians(2 * t))) for t in ts]
    Tq = [(t, -0.9 * math.sin(math.radians(2 * t))) for t in ts]
    a = plot([Tq], dashed=[Lc], xmax=190, ymin=-1.1, ymax=1.7, w=640, h=300, xlabel="θ", ylabel="", left=50,
             xticks=[(45, "45°"), (90, "90°"), (135, "135°"), (180, "180°")],
             notes=[(4, 1.6, "L(θ) (dashed): largest when the iron lines up with the coil", "start"),
                    (48, -1.02, "torque = ½ i² dL/dθ: pulls θ back towards the high-L position", "start")])
    write("em5-reluctance", svg(690, 310, a))


FIGS = {
    "em5-angles": fig_angles,
    "em5-pitch": fig_pitch,
    "em5-distribution": fig_distribution,
    "em5-reluctance": fig_reluctance,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
