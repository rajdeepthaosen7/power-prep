"""Concept figures for Electrical Machines Ch 6 (three-phase and single-phase induction motor).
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




def kloss(s, sm, tm=1.0):
    if abs(s) < 1e-9:
        return 0.0
    return 2 * tm / (s / sm + sm / s)


# ---------------- 1. cage rotor and wound rotor ----------------
def fig_construction():
    g = []
    # (a) squirrel cage
    x1, x2, cy, ry, rx = 80, 330, 140, 70, 22
    g.append(f'<ellipse cx="{x1}" cy="{cy}" rx="{rx}" ry="{ry}" stroke="{ORANGE}" stroke-width="5" fill="none"/>')
    for k in range(9):
        a = math.radians(-90 + k * 180 / 8)
        dy = ry * math.sin(a)
        dx = rx * math.cos(a)
        g.append(line(x1 + dx, cy + dy, x2 + dx, cy + dy, f'stroke="{BLUE}" stroke-width="3" fill="none"'))
    g.append(f'<ellipse cx="{x2}" cy="{cy}" rx="{rx}" ry="{ry}" stroke="{ORANGE}" stroke-width="5" fill="none"/>')
    g.append(line(20, cy, x1 - rx, cy))
    g.append(line(x2 + rx, cy, 390, cy))
    g.append(ctext(x1, cy - ry - 18, "end ring", ORANGE, size=12, italic=False))
    g.append(ctext(x2, cy - ry - 18, "end ring", ORANGE, size=12, italic=False))
    g.append(ctext(205, cy + ry + 20, "bars (aluminium or copper), shorted at both ends", BLUE, size=12, italic=False))
    g.append(text(385, cy - 12, "shaft", size=12, anchor="end"))
    g.append(text(205, 290, "(a) Squirrel-cage rotor (iron core not shown)", size=13, weight="600"))
    # (b) wound rotor with slip rings
    bx = 470
    g.append(f'<rect x="{bx}" y="80" width="150" height="120" rx="6" stroke="currentColor" fill="none" stroke-width="1.6"/>')
    g.append(text(bx + 75, 130, "rotor core with", size=12))
    g.append(text(bx + 75, 148, "3-phase winding", size=12))
    g.append(line(bx + 150, 140, bx + 330, 140))
    g.append(line(bx - 40, 140, bx, 140))
    rings = [bx + 190, bx + 225, bx + 260]
    cols = [BLUE, RED, GREEN]
    for i, (rxp, c) in enumerate(zip(rings, cols)):
        g.append(f'<ellipse cx="{rxp}" cy="140" rx="8" ry="32" stroke="{c}" stroke-width="3" fill="none"/>')
        # brush and lead to resistor bank
        g.append(f'<rect x="{rxp - 6}" y="96" width="12" height="9" fill="currentColor"/>')
        g.append(line(rxp, 96, rxp, 60 - i * 0))
    # resistor bank (star) at top right
    rbx = bx + 300
    for i, (rxp, c) in enumerate(zip(rings, cols)):
        y = 30 + i * 24
        g.append(line(rxp, 60, rxp, y) if False else "")
    for i, rxp in enumerate(rings):
        y = 40 + i * 22
        g.append(line(rxp, 96, rxp, y))
        g.append(line(rxp, y, rbx, y))
        g.append(coil_zig(rbx, y, rbx + 50, y, n=4, amp=5))
        g.append(vec(rbx + 5, y + 9, rbx + 45, y - 9, width=1.4, head=6))
        g.append(line(rbx + 50, y, rbx + 70, y))
    g.append(line(rbx + 70, 40, rbx + 70, 84))
    g.append(circle(rbx + 70, 84, 3, 'fill="currentColor"'))
    g.append(text(rbx + 78, 62, "star point", size=11, anchor="start"))
    g.append(text(bx + 225, 192, "slip rings + brushes", size=12))
    g.append(text(rbx + 25, 105, "external resistance", size=12))
    g.append(text(bx + 190, 290, "(b) Wound (slip-ring) rotor: resistance can be added", size=13, weight="600"))
    write("em6-construction", svg(900, 305, *g))


# ---------------- 2. rotating field: three snapshots ----------------
def fig_rotating_field():
    g = []
    sc = 62
    for k, wt in enumerate([0, 60, 120]):
        cx, cy = 140 + k * 280, 150
        for ang, lab in [(0, "A"), (120, "B"), (240, "C")]:
            ex, ey = pol(cx, cy, 120, ang)
            sx, sy = pol(cx, cy, 120, ang + 180)
            g.append(line(sx, sy, ex, ey, DASH))
            lx, ly = pol(cx, cy, 132, ang)
            g.append(text(lx, ly, "axis " + lab, size=11))
        # components tip to tail
        px, py = cx, cy
        for ang, c in [(0, BLUE), (120, RED), (240, GREEN)]:
            i = math.cos(math.radians(wt - ang))
            mag = sc * i
            nx, ny = pol(px, py, mag, ang)
            if abs(mag) > 1:
                g.append(vec(px, py, nx, ny, color=c, width=2.2, head=8))
            px, py = nx, ny
        rx, ry = pol(cx, cy, 1.5 * sc, wt)
        g.append(vec(cx, cy, rx, ry, color=PURPLE, width=3.4, head=12))
        g.append(text(cx, 290, f"ωt = {wt}°", size=13, weight="600"))
    g.append(ctext(450, 20, "A, B, C phase mmfs (each along its own axis)  →  resultant = 1.5 × one phase peak", "currentColor", size=12, italic=False))
    g.append(ctext(140, 268, "A", BLUE, size=12) + ctext(160, 268, "B", RED, size=12) + ctext(180, 268, "C", GREEN, size=12))
    g.append(ctext(450, 40, "resultant (purple): always the same length, turned by the same angle as ωt", PURPLE, size=12, italic=False))
    write("em6-rotating-field", svg(900, 305, *g))


# ---------------- 3. power flow ----------------
def fig_power_flow():
    g = []
    hs = [90, 78, 70, 62]
    xs = [20, 230, 450, 670]
    names = ["Input P(in)", "Air-gap power Pg", "Mechanical Pm = (1 − s)Pg", "Shaft output P(out)"]
    cols = [BLUE, PURPLE, GREEN, ORANGE]
    cy = 120
    for i in range(4):
        h = hs[i]
        w = 170 if i < 3 else 190
        g.append(f'<rect x="{xs[i]}" y="{cy - h / 2}" width="{w}" height="{h}" rx="6" fill="{cols[i]}" fill-opacity="0.22" stroke="{cols[i]}" stroke-width="1.6"/>')
        g.append(text(xs[i] + w / 2, cy, names[i], size=12, weight="600"))
        if i < 3:
            g.append(vec(xs[i] + w, cy, xs[i + 1] - 2, cy, width=2, head=9))
    losses = ["stator Cu + iron loss", "rotor Cu loss = s × Pg", "friction + windage"]
    for i in range(3):
        mx = (xs[i] + 170 + xs[i + 1]) / 2
        g.append(vec(mx, cy, mx, cy + 90, color=RED, width=2, head=9))
        g.append(ctext(mx, cy + 106, losses[i], RED, size=12, italic=False))
    g.append(text(450, 260, "Pg  :  rotor Cu loss  :  Pm   =   1  :  s  :  (1 − s)", size=15, weight="600"))
    write("em6-power-flow", svg(880, 285, *g))


# ---------------- 4. equivalent circuit ----------------
def fig_equiv_circuit():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=13)
    d += (s := elm.Dot(open=True).label("V₁", loc="left"))
    d += elm.Resistor().right().label("R₁")
    d += elm.Inductor2(loops=2).right().label("X₁")
    d += elm.Line().right().length(1.2)
    d += (j := elm.Dot())
    d += elm.Line().right().length(1.2)
    d += elm.Inductor2(loops=2).right().label("X₂′")
    d += elm.Resistor().right().label("R₂′")
    d += elm.Line().right().length(0.6)
    d += (rl := elm.ResistorVar().down().label("R₂′(1 − s)/s\n= load", loc="bottom"))
    d += (m := elm.Dot())
    d += elm.Line().left().tox(s.center)
    d += elm.Dot(open=True)
    d += elm.Line().at(j.center).right().length(0.0)
    d += elm.Line().at(j.center).left().length(0.8)
    d += elm.Resistor().down().label("Rc", loc="top")
    d += elm.Line().right().length(1.6)
    d += elm.Line().at(j.center).right().length(0.8)
    d += elm.Inductor2(loops=3).down().label("Xₘ", loc="bottom")
    d += elm.Line().at((j.center[0] - 0.8, j.center[1] - 2.0)).down().tox((j.center[0] - 0.8, m.center[1])) if False else elm.Line().at((j.center[0], j.center[1] - 2.0)).down().toy(m.center)
    d += elm.Dot().at((j.center[0], m.center[1]))
    write("em6-equiv-circuit", drawing_svg(d))


# ---------------- 5. torque-slip curve ----------------
def fig_torque_slip():
    sm = 0.2
    xs = [i / 200 for i in range(0, 201)]  # speed fraction N/Ns from 0..1
    curve = [(x, kloss(1 - x, sm)) for x in xs]
    tst = kloss(1, sm)
    xm = 1 - sm
    a = plot([curve], xmax=1.08, ymin=0, ymax=1.25, w=630, h=300, xlabel="speed N", ylabel="torque T", left=70,
             xticks=[(xm, "s = s(m)"), (1.0, "Ns (s = 0)")], yticks=[(tst, "T(start)"), (1.0, "T(max)")],
             guides=[((xm, 0), (xm, 1.0)), ((0, 1.0), (xm, 1.0))],
             notes=[(0.02, tst - 0.1, "s = 1 (standstill)", "start"), (0.12, 0.95, "from start up to s(m):", "start"),
                    (0.12, 0.87, "T rises with speed (unstable region)", "start"), (0.84, 0.18, "normal running:", "end"),
                    (0.84, 0.10, "T almost proportional to s", "end")])
    write("em6-torque-slip", svg(680, 310, a))


# ---------------- 6. modes: generator, motor, brake ----------------
def fig_modes():
    sm = 0.2
    ss = [-1 + i / 100 for i in range(0, 301)]  # slip from -1 to 2
    # plot against speed fraction n = 1 - s, from -1 (s=2) to 2 (s=-1)
    pts = [((1 - s) + 1, kloss(s, sm)) for s in ss]  # shift x by +1 so axis starts at 0
    a = plot([pts], xmin=0, xmax=3.1, ymin=-1.2, ymax=1.3, w=760, h=330, xlabel="speed", ylabel="torque",
             xticks=[(1, "0"), (2, "Ns"), (3, "2Ns")], yticks=[], label_origin=False,
             guides=[((1, -1.1), (1, 1.2)), ((2, -1.1), (2, 1.2))],
             notes=[(0.5, 1.15, "BRAKING", "middle"), (0.5, 1.03, "1 < s < 2", "middle"),
                    (1.5, 1.15, "MOTOR", "middle"), (1.5, 1.03, "0 < s < 1", "middle"),
                    (2.5, 1.15, "GENERATOR", "middle"), (2.5, 1.03, "s < 0", "middle"),
                    (0.5, -0.55, "rotor driven against the field", "middle"),
                    (2.5, -1.08, "driven above Ns: torque reverses", "middle")])
    write("em6-modes", svg(800, 340, a))


# ---------------- 7. effect of rotor resistance ----------------
def fig_r2_family():
    xs = [i / 200 for i in range(0, 201)]
    series = []
    notes = []
    for sm, lab in [(0.1, "R₂"), (0.3, "2R₂ … "), (0.6, "more R"), (1.0, "R₂ = X₂")]:
        series.append([(x, kloss(1 - x, sm)) for x in xs])
    notes = [(0.93, 1.06, "small R₂", "middle"), (0.70, 1.06, "", "middle"), (0.40, 1.06, "", "middle"),
             (0.03, 1.12, "R₂ = X₂: T(max) at start", "start"), (0.55, 0.25, "same T(max) every time;", "middle"),
             (0.55, 0.17, "only the slip at which it comes moves", "middle")]
    a = plot(series, xmax=1.08, ymin=0, ymax=1.2, w=630, h=300, xlabel="speed N", ylabel="T", left=70,
             xticks=[(1.0, "Ns")], yticks=[(1.0, "T(max)")], notes=notes)
    write("em6-r2-family", svg(680, 310, a))


# ---------------- 8. double cage ----------------
def fig_double_cage():
    g = []
    # slot sketch
    cx = 120
    g.append(f'<rect x="40" y="30" width="160" height="230" fill="currentColor" fill-opacity="0.08" stroke="currentColor"/>')
    g.append(text(cx, 20, "air gap (rotor surface)", size=12))
    g.append(f'<rect x="{cx - 12}" y="45" width="24" height="26" fill="{ORANGE}" fill-opacity="0.7" stroke="currentColor"/>')
    g.append(line(cx, 71, cx, 140, 'stroke="currentColor" stroke-width="5"'))
    g.append(f'<rect x="{cx - 26}" y="140" width="52" height="90" fill="{BLUE}" fill-opacity="0.6" stroke="currentColor"/>')
    g.append(ctext(210, 58, "outer cage: thin bar, high R, low X", ORANGE, size=12, anchor="start", italic=False))
    g.append(text(210, 105, "narrow slit: lots of leakage flux", size=12, anchor="start"))
    g.append(text(210, 121, "links the inner bar", size=12, anchor="start"))
    g.append(ctext(210, 185, "inner cage: thick copper, low R, high X", BLUE, size=12, anchor="start", italic=False))
    g.append(text(150, 292, "(a) One rotor slot", size=13, weight="600"))
    # torque curves
    xs = [i / 200 for i in range(0, 201)]
    outer = [(x, 0.75 * kloss(1 - x, 1.0)) for x in xs]
    inner = [(x, kloss(1 - x, 0.12)) for x in xs]
    tot = [(x, a + b) for (x, a), (_, b) in zip(outer, inner)]
    p = plot([tot], dashed=[outer, inner], xmax=1.08, ymin=0, ymax=1.75, w=420, h=280, xlabel="N", ylabel="T",
             xticks=[(1.0, "Ns")], ox=470, oy=5,
             notes=[(0.02, 0.62, "outer", "start"), (0.88, 0.55, "inner", "end"), (0.45, 1.2, "total", "middle")])
    g.append(p)
    g.append(text(680, 292, "(b) Torque: outer cage at start, inner when running", size=13, weight="600"))
    write("em6-double-cage", svg(900, 305, *g))


# ---------------- 9. single-phase: double revolving field ----------------
def fig_double_field():
    sm = 0.25
    xs = [-1 + i / 100 for i in range(0, 201)]  # speed fraction -1..1
    fwd = [(x + 1, kloss(1 - x, sm)) for x in xs]
    bwd = [(x + 1, -kloss(1 + x, sm)) for x in xs]
    net = [(a, b + d) for (a, b), (_, d) in zip(fwd, bwd)]
    p = plot([net], dashed=[fwd, bwd], xmin=0, xmax=2.08, ymin=-1.15, ymax=1.2, w=640, h=320, xlabel="speed", ylabel="T",
             xticks=[(0, "−Ns"), (1, "0"), (2, "+Ns")], label_origin=False, guides=[((1, -1.1), (1, 1.1))],
             notes=[(1.9, 1.1, "forward field torque", "end"), (0.1, -1.1, "backward field torque", "start"),
                    (1.55, 0.45, "net torque", "start"), (1.04, -0.18, "net = 0 at standstill", "start")])
    write("em6-double-field", svg(680, 330, p))


# ---------------- 10. capacitor-start motor ----------------
def fig_cap_start():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=13)
    d += (t := elm.Dot(open=True).label("1-phase AC", loc="left"))
    d += elm.Line().right().length(1.5)
    d += (a := elm.Dot())
    d += elm.Line().right().length(2.5)
    d += (b := elm.Dot())
    d += elm.Inductor2(loops=3).down().label("main\nwinding", loc="top")
    d += (c := elm.Dot())
    d += elm.Line().at(b.center).right().length(2.0)
    d += elm.Capacitor().down().length(1.2).label("C", loc="bottom")
    d += elm.Switch(action="open").down().length(1.2).label("centrifugal\nswitch", loc="bottom")
    d += elm.Inductor2(loops=3).down().label("auxiliary\nwinding", loc="bottom")
    d += (e := elm.Dot())
    d += elm.Line().left().tox(c.center)
    d += elm.Line().at(c.center).down().toy(e.center)
    d += elm.Line().left().tox(t.center)
    d += elm.Dot(open=True)
    circ = drawing_svg(d)
    write("em6-cap-start", circ)


def fig_cap_phasor():
    g = []
    ox, oy = 60, 150
    g.append(vec(ox, oy, ox + 260, oy, width=2.4))
    g.append(text(ox + 270, oy, "V", size=14, anchor="start"))
    mx, my = pol(ox, oy, 150, -40)
    g.append(vec(ox, oy, mx, my, color=BLUE))
    g.append(ctext(mx + 10, my + 6, "I(main): lags a lot", BLUE, size=12, anchor="start", italic=False))
    ax, ay = pol(ox, oy, 150, 45)
    g.append(vec(ox, oy, ax, ay, color=RED))
    g.append(ctext(ax + 8, ay - 6, "I(aux) with capacitor: leads", RED, size=12, anchor="start", italic=False))
    g.append(f'<path d="M {pol(ox, oy, 55, -40)[0]:.1f} {pol(ox, oy, 55, -40)[1]:.1f} A 55 55 0 0 0 {pol(ox, oy, 55, 45)[0]:.1f} {pol(ox, oy, 55, 45)[1]:.1f}" stroke="{PURPLE}" fill="none" stroke-width="1.6"/>')
    g.append(ctext(*pol(ox, oy, 95, -18), "α ≈ 85°", PURPLE, size=13))
    g.append(text(220, 285, "T(start) grows with sin α: near 90° gives high torque", size=12, weight="600"))
    write("em6-cap-phasor", svg(460, 300, *g))


FIGS = {
    "em6-construction": fig_construction,
    "em6-rotating-field": fig_rotating_field,
    "em6-power-flow": fig_power_flow,
    "em6-equiv-circuit": fig_equiv_circuit,
    "em6-torque-slip": fig_torque_slip,
    "em6-modes": fig_modes,
    "em6-r2-family": fig_r2_family,
    "em6-double-cage": fig_double_cage,
    "em6-double-field": fig_double_field,
    "em6-cap-start": fig_cap_start,
    "em6-cap-phasor": fig_cap_phasor,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
