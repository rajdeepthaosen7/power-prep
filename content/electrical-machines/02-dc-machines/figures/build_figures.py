"""Concept figures for Electrical Machines Ch 2 (DC machines). Run: python3 build_figures.py
Lines and text use currentColor (day and night mode); a few soft fills mark N poles (red), S poles (blue) and copper."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
L = 'stroke="currentColor" fill="none" stroke-width="1.6"'
NFILL = 'fill="#e5484d" fill-opacity="0.22"'
SFILL = 'fill="#2f6bff" fill-opacity="0.22"'
CU = 'fill="#d9822b" fill-opacity="0.55" stroke="currentColor" stroke-width="1"'
IRON = 'fill="currentColor" fill-opacity="0.10" stroke="currentColor" stroke-width="1.4"'
DASH = 'stroke="currentColor" fill="none" stroke-width="1.2" stroke-dasharray="5 4"'


def write(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def P(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def arc_pts(cx, cy, r, d0, d1, n=24):
    return [P(cx, cy, r, d0 + (d1 - d0) * i / n) for i in range(n + 1)]


def poly(pts, attrs):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {attrs}/>'


def pline(pts, attrs):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {attrs}/>'


def line(x1, y1, x2, y2, attrs=L):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {attrs}/>'


def circle(cx, cy, r, attrs=L):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" {attrs}/>'


def dot_mark(x, y, r=5.5):
    """Current out of the page."""
    return circle(x, y, r, 'stroke="currentColor" fill="none" stroke-width="1.2"') + circle(x, y, 1.6, 'fill="currentColor"')


def cross_mark(x, y, r=5.5):
    """Current into the page."""
    d = r * 0.62
    return (circle(x, y, r, 'stroke="currentColor" fill="none" stroke-width="1.2"')
            + line(x - d, y - d, x + d, y + d, 'stroke="currentColor" stroke-width="1.2"')
            + line(x - d, y + d, x + d, y - d, 'stroke="currentColor" stroke-width="1.2"'))


def leader(x1, y1, x2, y2, label, anchor):
    dx = -4 if anchor == "end" else 4
    return line(x1, y1, x2, y2, 'stroke="currentColor" stroke-width="0.9" opacity="0.7"') + text(x2 + dx, y2, label, size=12, anchor=anchor)


def pole(cx, cy, centre_deg, fill, letter):
    """A main pole pointing at the centre: body from the yoke inwards, and a curved shoe over the armature."""
    out = []
    half = 15  # half-width of the body in degrees at r=120
    body = [P(cx, cy, 150, centre_deg - 11), P(cx, cy, 150, centre_deg + 11), P(cx, cy, 96, centre_deg + 15), P(cx, cy, 96, centre_deg - 15)]
    shoe = arc_pts(cx, cy, 96, centre_deg - 38, centre_deg + 38) + arc_pts(cx, cy, 80, centre_deg + 38, centre_deg - 38)
    out.append(poly(body, f'{fill} stroke="currentColor" stroke-width="1.4"'))
    out.append(poly(shoe, f'{fill} stroke="currentColor" stroke-width="1.4"'))
    # field coils either side of the body
    for s in (-1, 1):
        c = [P(cx, cy, 140, centre_deg + s * 13), P(cx, cy, 140, centre_deg + s * 25),
             P(cx, cy, 104, centre_deg + s * 29), P(cx, cy, 104, centre_deg + s * 17)]
        out.append(poly(c, CU))
    lx, ly = P(cx, cy, 123, centre_deg)
    out.append(text(lx, ly, letter, size=16, weight="bold"))
    del half
    return "\n".join(out)


# ---------------- 1. cross-section of a 2-pole DC machine ----------------

def section():
    cx, cy = 330, 210
    g = []
    # yoke ring
    g.append(f'<path d="M {cx - 175} {cy} a 175 175 0 1 0 350 0 a 175 175 0 1 0 -350 0 Z '
             f'M {cx - 150} {cy} a 150 150 0 1 1 300 0 a 150 150 0 1 1 -300 0 Z" fill-rule="evenodd" {IRON}/>')
    g.append(pole(cx, cy, 90, NFILL, "N"))
    g.append(pole(cx, cy, 270, SFILL, "S"))
    # flux lines: down through the armature, back up through the yoke on both sides
    for x in (-28, 0, 28):
        g.append(line(cx + x, cy - 79, cx + x, cy + 79, DASH))
        g.append(arrow_head(cx + x, cy + 40, "down", 7))
    for s in (-1, 1):
        pts = arc_pts(cx, cy, 162, 270 + s * 30, 270 + s * 150, 30) if s == 1 else arc_pts(cx, cy, 162, 240, 120, 30)
        g.append(pline(pts, DASH))
        ax, ay = P(cx, cy, 162, 180 if s == -1 else 0)
        g.append(arrow_head(ax, ay - 2, "up", 7))
    # armature with slots and conductors
    g.append(circle(cx, cy, 70, IRON))
    for i in range(16):
        deg = 11.25 + i * 22.5
        x, y = P(cx, cy, 60, deg)
        if 0 < deg < 180:
            g.append(cross_mark(x, y, 5))
        else:
            g.append(dot_mark(x, y, 5))
    # commutator (shown at the centre, it is really at one end of the shaft) and brushes on the neutral axis
    g.append(circle(cx, cy, 30, 'fill="#d9822b" fill-opacity="0.35" stroke="currentColor" stroke-width="1.2"'))
    for i in range(8):
        x1, y1 = P(cx, cy, 30, i * 45 + 22.5)
        g.append(line(cx, cy, x1, y1, 'stroke="currentColor" stroke-width="0.8"'))
    g.append(circle(cx, cy, 8, 'fill="currentColor" fill-opacity="0.6" stroke="currentColor"'))
    for s in (-1, 1):
        bx = cx + s * 30 + (0 if s == 1 else -12)
        g.append(f'<rect x="{bx:.1f}" y="{cy - 6}" width="12" height="12" fill="currentColor" fill-opacity="0.75"/>')
    g.append(line(cx - 180, cy, cx + 180, cy, 'stroke="currentColor" stroke-width="0.9" stroke-dasharray="2 4" opacity="0.6"'))
    # labels
    lx, rx = cx - 200, cx + 200
    g.append(leader(*P(cx, cy, 165, 125), lx, 40, "Yoke (frame)", "end"))
    g.append(leader(*P(cx, cy, 120, 99), lx, 72, "Main pole (core)", "end"))
    g.append(leader(*P(cx, cy, 88, 120), lx, 104, "Pole shoe", "end"))
    g.append(leader(*P(cx, cy, 122, 75), rx, 60, "Field winding (copper)", "start"))
    g.append(leader(*P(cx, cy, 60, 33.75), rx, 120, "Armature conductors", "start"))
    g.append(leader(*P(cx, cy, 75, 60), rx, 90, "Air gap", "start"))
    g.append(leader(cx + 48, cy + 20, rx, 300, "Armature core (laminated)", "start"))
    g.append(leader(cx + 20, cy + 22, rx, 330, "Commutator", "start"))
    g.append(leader(cx - 38, cy + 6, lx, 300, "Brush", "end"))
    g.append(leader(cx - 4, cy + 6, lx, 330, "Shaft", "end"))
    g.append(leader(cx - 166, cy - 30, lx, 200, "Flux path", "end"))
    g.append(text(cx + 180, cy + 12, "neutral axis", size=11, anchor="start"))
    g.append(cross_mark(cx - 150, cy + 205, 5) + text(cx - 140, cy + 205, "current into the page", size=12, anchor="start"))
    g.append(dot_mark(cx + 30, cy + 205, 5) + text(cx + 40, cy + 205, "current out of the page", size=12, anchor="start"))
    return svg(740, 425, "\n".join(g))


# ---------------- 2. what the commutator does ----------------

def commutator():
    g = []
    # one coil between N and S, two-segment commutator
    g.append(f'<rect x="20" y="40" width="40" height="120" rx="6" {NFILL} stroke="currentColor"/>')
    g.append(text(40, 100, "N", size=16, weight="bold"))
    g.append(f'<rect x="200" y="40" width="40" height="120" rx="6" {SFILL} stroke="currentColor"/>')
    g.append(text(220, 100, "S", size=16, weight="bold"))
    g.append(f'<rect x="85" y="70" width="90" height="60" {L}/>')  # the coil
    g.append(text(130, 60, "one coil", size=12))
    g.append(line(110, 130, 110, 170))
    g.append(line(150, 130, 150, 170))
    # split ring: two half rings
    g.append(f'<path d="M 128 170 A 20 20 0 0 0 128 210 Z" fill="#d9822b" fill-opacity="0.45" stroke="currentColor"/>')
    g.append(f'<path d="M 132 170 A 20 20 0 0 1 132 210 Z" fill="#d9822b" fill-opacity="0.45" stroke="currentColor"/>')
    g.append(line(110, 170, 122, 178))
    g.append(line(150, 170, 138, 178))
    g.append(f'<rect x="92" y="184" width="14" height="12" fill="currentColor" fill-opacity="0.75"/>')
    g.append(f'<rect x="154" y="184" width="14" height="12" fill="currentColor" fill-opacity="0.75"/>')
    g.append(line(92, 190, 70, 190) + line(70, 190, 70, 235))
    g.append(line(168, 190, 190, 190) + line(190, 190, 190, 235))
    g.append(text(70, 247, "brush +", size=12) + text(190, 247, "brush −", size=12))
    g.append(text(130, 225, "two segments", size=11))
    # graphs
    n = 120
    sine = [(4 * i / n, math.sin(math.pi * 4 * i / n / 1)) for i in range(n + 1)]
    rect1 = [(4 * i / n, abs(math.sin(math.pi * 4 * i / n))) for i in range(n + 1)]
    many = [(4 * i / n, max(abs(math.sin(math.pi * 4 * i / n + k * math.pi / 4)) for k in range(4))) for i in range(n + 1)]
    g.append(f'<g transform="translate(270,0)">' + plot([sine], xmax=4, ymin=-1.2, ymax=1.2, w=300, h=95, xlabel="time",
                                                       ylabel="emf in the coil: AC", label_origin=False) + "</g>")
    g.append(f'<g transform="translate(270,95)">' + plot([rect1], xmax=4, ymin=0, ymax=1.2, w=300, h=80, xlabel="time",
                                                        ylabel="at the brushes, 1 coil: one way only", label_origin=False) + "</g>")
    g.append(f'<g transform="translate(270,178)">' + plot([many], xmax=4, ymin=0, ymax=1.2, w=300, h=80, xlabel="time",
                                                         ylabel="many coils: almost steady DC", label_origin=False) + "</g>")
    return svg(600, 262, "\n".join(g))


# ---------------- 3. parallel paths: lap and wave ----------------

def paths():
    g = []

    def branch(x, y0, y1, k):
        out = [line(x, y0, x, y0 + 10)]
        step = (y1 - y0 - 20) / k
        for i in range(k):
            yc = y0 + 10 + step * (i + 0.5)
            out.append(line(x, y0 + 10 + step * i, x, yc - 7))
            out.append(circle(x, yc, 7, 'stroke="currentColor" fill="none" stroke-width="1.3"'))
            out.append(text(x, yc, "e", size=10, italic=True))
            out.append(line(x, yc + 7, x, y0 + 10 + step * (i + 1)))
        out.append(line(x, y1 - 10, x, y1))
        return "\n".join(out)

    def group(ox, n_paths, per_path, title, note):
        out = []
        top, bot = 60, 250
        xs = [ox + 30 + i * 46 for i in range(n_paths)]
        out.append(line(xs[0], top, xs[-1], top) + line(xs[0], bot, xs[-1], bot))
        for x in xs:
            out.append(branch(x, top, bot, per_path))
        mid = (xs[0] + xs[-1]) / 2
        out.append(line(mid, top, mid, top - 18) + text(mid, top - 26, "+ brush", size=12))
        out.append(line(mid, bot, mid, bot + 18) + text(mid, bot + 28, "− brush", size=12))
        out.append(text(mid, 14, title, size=13, weight="bold"))
        out.append(text(mid, 304, note, size=12))
        return "\n".join(out)

    g.append(group(60, 4, 3, "Lap winding, 4 poles: A = P = 4 paths", "short paths, many in parallel: big current"))
    g.append(group(390, 2, 6, "Wave winding: A = 2 paths (always)", "long paths, only two: high voltage"))
    g.append(text(330, 330, "Same 12 conductors. Voltage at the brushes = emf of ONE path. Current is shared by the paths.", size=12))
    return svg(660, 342, "\n".join(g))


# ---------------- 4. armature reaction ----------------

def reaction():
    g = []

    def frame(ox, title):
        cx, cy = ox + 100, 125
        out = [f'<rect x="{ox + 8}" y="{cy - 50}" width="22" height="100" rx="4" {NFILL} stroke="currentColor"/>',
               text(ox + 19, cy, "N", size=14, weight="bold"),
               f'<rect x="{ox + 170}" y="{cy - 50}" width="22" height="100" rx="4" {SFILL} stroke="currentColor"/>',
               text(ox + 181, cy, "S", size=14, weight="bold"),
               circle(cx, cy, 52, IRON), text(cx, 18, title, size=12, weight="bold")]
        return cx, cy, out

    # (a) main field only
    cx, cy, out = frame(0, "(a) Field alone (no load)")
    for dy in (-30, -10, 10, 30):
        out.append(line(30, cy + dy, 170, cy + dy, DASH))
        out.append(arrow_head(158, cy + dy, "right", 6))
    out.append(line(cx, cy - 66, cx, cy + 66, 'stroke="currentColor" stroke-width="2"'))
    out.append(text(cx, cy + 80, "MNA = GNA", size=12))
    g += out
    # (b) armature field only
    cx, cy, out = frame(210, "(b) Armature current alone")
    for i in range(12):
        deg = 15 + i * 30
        x, y = P(cx, cy, 42, deg)
        out.append(cross_mark(x, y, 4.5) if 90 < deg < 270 else dot_mark(x, y, 4.5))
    for dx in (-22, 0, 22):
        out.append(line(cx + dx, cy - 60, cx + dx, cy + 60, DASH))
        out.append(arrow_head(cx + dx, cy + 58, "down", 6))
    out.append(text(cx, cy + 80, "armature flux: at 90° to the field", size=12))
    g += out
    # (c) resultant: tilted, crowded at one tip
    cx, cy, out = frame(420, "(c) Together, on load")
    for dy, tilt in ((-34, 20), (-14, 16), (6, 12), (24, 8)):
        out.append(f'<path d="M 450 {cy + dy} C {cx - 20} {cy + dy}, {cx + 20} {cy + dy + tilt}, 590 {cy + dy + tilt}" {DASH}/>')
    a = math.radians(14)
    out.append(line(cx + 66 * math.sin(a), cy - 66 * math.cos(a), cx - 66 * math.sin(a), cy + 66 * math.cos(a), 'stroke="currentColor" stroke-width="2"'))
    out.append(line(cx, cy - 66, cx, cy + 66, 'stroke="currentColor" stroke-width="1" stroke-dasharray="3 3" opacity="0.6"'))
    out.append(text(cx + 22, cy - 70, "new MNA", size=12, anchor="start"))
    out.append(text(cx, cy + 80, "field twisted; MNA moves forward", size=12) + text(cx, cy + 96, "(generator turning clockwise)", size=11))
    out.append(f'<path d="M {cx - 28} {cy - 58} A 64 64 0 0 1 {cx + 28} {cy - 58}" {L}/>')
    out.append(arrow_head(cx + 28, cy - 58, "right", 6))
    out.append(text(cx - 40, cy - 66, "rotation", size=11, anchor="end"))
    g += out
    return svg(630, 232, "\n".join(g))


# ---------------- 5. how the field is excited (schemdraw) ----------------

def excitation():
    d = schemdraw.Drawing(show=False, unit=2.2)
    d.config(fontsize=12)
    # separately excited
    d += (a1 := elm.Motor().up().label("A", loc="center"))
    d += elm.Line().right().length(1.4)
    d += elm.Dot(open=True).label("+ V", loc="right")
    d += elm.Line().at(a1.start).right().length(1.4)
    d += elm.Dot(open=True).label("−", loc="right")
    d += elm.Inductor2(loops=3).at((a1.start[0] - 1.6, a1.start[1])).up().label("field", loc="bottom")
    d += elm.Label().at((a1.center[0] - 0.4, a1.start[1] - 1.0)).label("(a) Separately excited\nfield fed from outside")
    # shunt
    x0 = 6.5
    d += (a2 := elm.Motor().at((x0, 0)).up().label("A", loc="center"))
    d += elm.Line().right().length(1.6)
    d += (t := elm.Dot())
    d += elm.Inductor2(loops=3).down().label("shunt\nfield", loc="bottom")
    d += elm.Line().left().tox(a2.start)
    d += elm.Line().at(t.center).right().length(0.9)
    d += elm.Dot(open=True).label("+", loc="right")
    d += elm.Line().at((a2.start[0] + 1.6, 0)).right().length(0.9)
    d += elm.Dot(open=True).label("−", loc="right")
    d += elm.Label().at((a2.center[0] + 0.8, -1.0)).label("(b) Shunt\nfield across the armature")
    # series
    x0 = 13
    d += (a3 := elm.Motor().at((x0, 0)).up().label("A", loc="center"))
    d += elm.Inductor2(loops=3).right().label("series field", loc="top")
    d += elm.Dot(open=True).label("+", loc="right")
    d += elm.Line().at(a3.start).right().length(2.2)
    d += elm.Dot(open=True).label("−", loc="right")
    d += elm.Label().at((a3.center[0] + 1.0, -1.0)).label("(c) Series\nfield in line with the armature")
    # compound (long shunt)
    x0 = 20
    d += (a4 := elm.Motor().at((x0, 0)).up().label("A", loc="center"))
    d += elm.Inductor2(loops=3).right().label("series", loc="top")
    d += (t4 := elm.Dot())
    d += elm.Line().right().length(0.8)
    d += elm.Dot(open=True).label("+", loc="right")
    d += elm.Inductor2(loops=3).at(t4.center).down().label("shunt", loc="bottom")
    d += elm.Line().left().tox(a4.start)
    d += elm.Line().at((t4.center[0], 0)).right().length(0.8)
    d += elm.Dot(open=True).label("−", loc="right")
    d += elm.Label().at((a4.center[0] + 1.1, -1.0)).label("(d) Compound\nboth fields")
    return drawing_svg(d)


# ---------------- 6. voltage build-up of a shunt generator ----------------

def buildup():
    occ = [(x / 10, 0.05 + 1.12 * math.tanh(x / 10 / 0.95)) for x in range(0, 41)]
    lines = [[(0, 0), (0.5, 1.25)], [(0, 0), (1.06, 1.25)], [(0, 0), (2.3, 1.25)]]
    g = plot([occ] + lines, xmax=4, ymin=0, ymax=1.4, w=560, h=300, xlabel="field current If",
             ylabel="generated emf E", label_origin=True,
             notes=[(0.47, 1.3, "R too high", "end"), (1.09, 1.3, "critical R", "start"),
                    (2.33, 1.3, "R below critical", "start"), (0.12, 0.1, "residual magnetism", "start"),
                    (3.3, 1.04, "OCC (magnetisation curve)", "middle"), (1.95, 0.9, "voltage settles here", "start")])
    return svg(640, 310, g)


# ---------------- 7. generator external characteristics ----------------

def gen_external():
    sep = [(x / 10, 1.0 - 0.05 * x / 10) for x in range(0, 41)]
    sh = [(x / 10, 1.0 - 0.065 * x / 10 - 0.0025 * (x / 10) ** 3) for x in range(0, 41)]
    over = [(x / 10, 1.0 + 0.06 * x / 10 - 0.01 * (x / 10) ** 2) for x in range(0, 41)]
    flat = [(x / 10, 1.0 + 0.03 * x / 10 - 0.0075 * (x / 10) ** 2) for x in range(0, 41)]
    ser = [(x / 10, 1.05 * (1 - math.exp(-x / 10 / 1.1)) - 0.03 * x / 10) for x in range(0, 41)]
    g = plot([sep, sh, over, flat, ser], xmax=4, ymin=0, ymax=1.3, w=470, h=270, xlabel="load current IL",
             ylabel="terminal voltage V",
             notes=[(4.05, over[-1][1], "over-compound", "start"), (4.05, flat[-1][1], "flat-compound", "start"),
                    (4.05, sep[-1][1], "separately excited", "start"), (4.05, sh[-1][1] - 0.02, "shunt", "start"),
                    (4.05, ser[-1][1], "series", "start")])
    return svg(620, 280, g)


# ---------------- 8. motor speed-torque ----------------

def motor_curves():
    sh = [(x / 10, 1.0 - 0.06 * x / 10) for x in range(0, 41)]
    se = [(x / 10, 0.95 / math.sqrt(x / 10)) for x in range(4, 41)]
    co = [(x / 10, 1.2 - 0.18 * x / 10 + 0.01 * (x / 10) ** 2) for x in range(0, 41)]
    g = plot([sh, se, co], xmax=4, ymin=0, ymax=1.7, w=470, h=270, xlabel="torque T (load)", ylabel="speed N",
             notes=[(4.05, sh[-1][1], "shunt: nearly constant", "start"), (4.05, se[-1][1], "series: falls fast", "start"),
                    (4.05, co[-1][1] - 0.05, "compound", "start"), (0.5, 1.55, "series at light load: runs away", "start")])
    return svg(640, 280, g)


# ---------------- 9. motor power flow ----------------

def power_flow():
    g = []
    boxes = [(10, "Input from supply", "V × I"), (240, "Power developed", "E_b × I_a"), (470, "Output at the shaft", "T × ω")]
    for x, a, b in boxes:
        g.append(f'<rect x="{x}" y="20" width="190" height="62" rx="8" {L}/>')
        g.append(text(x + 95, 42, a, size=12) + text(x + 95, 64, b, size=13, italic=True))
    for x in (200, 430):
        g.append(line(x, 51, x + 36, 51) + arrow_head(x + 40, 51, "right", 7))
        g.append(line(x + 20, 51, x + 20, 112) + arrow_head(x + 20, 116, "down", 7))
    g.append(text(220, 132, "copper losses", size=12) + text(220, 150, "I_a² R_a + field", size=12))
    g.append(text(450, 132, "rotational losses", size=12) + text(450, 150, "iron + friction + windage", size=12))
    return svg(670, 165, "\n".join(g))


# ---------------- 10. speed control regions ----------------

def speed_regions():
    Tc = [(0, 1.0), (1, 1.0)] + [(1 + i / 20, 1 / (1 + i / 20)) for i in range(0, 25)]
    Pw = [(0, 0), (1, 1.0), (2.2, 1.0)]
    g = plot([Tc, Pw], xmax=2.4, ymin=0, ymax=1.5, w=520, h=270, xlabel="speed", ylabel="",
             xticks=[(1, "base speed")], guides=[((1, 0), (1, 1.45))],
             notes=[(0.5, 1.38, "armature voltage control", "middle"), (0.5, 0.06, "below base speed", "middle"),
                    (1.7, 1.38, "field weakening", "middle"), (1.7, 0.06, "above base speed", "middle"),
                    (0.5, 1.08, "torque constant", "middle"), (0.42, 0.55, "power rises", "end"),
                    (2.2, 0.36, "torque falls", "end"), (2.2, 1.08, "power constant", "end")])
    return svg(570, 280, g)


# ---------------- 11. three-point starter ----------------

def starter():
    g = []
    cx, cy = 220, 210
    studs = [P(cx, cy, 110, a) for a in (150, 130, 110, 90, 70, 50)]
    for i, (x, y) in enumerate(studs):
        g.append(circle(x, y, 5, 'fill="currentColor" fill-opacity="0.7" stroke="currentColor"'))
        if i < len(studs) - 1:
            x2, y2 = studs[i + 1]
            mx, my = (x + x2) / 2, (y + y2) / 2
            g.append(f'<path d="M {x:.1f} {y:.1f} L {mx - 6:.1f} {my - 8:.1f} L {mx:.1f} {my + 4:.1f} L {mx + 6:.1f} {my - 8:.1f} L {x2:.1f} {y2:.1f}" {L}/>')
    g.append(text(cx, cy - 136, "starting resistance (cut out step by step)", size=12))
    hx, hy = studs[0]
    g.append(line(cx, cy, hx + 4, hy + 2, 'stroke="currentColor" stroke-width="3"'))
    g.append(circle(cx, cy, 5, 'fill="currentColor"'))
    g.append(text(cx - 60, cy - 28, "handle", size=12, anchor="end"))
    # supply + -> overload coil -> handle pivot
    g.append(text(14, cy, "+", size=15) + line(22, cy, 70, cy))
    g.append(f'<rect x="70" y="{cy - 10}" width="46" height="20" rx="3" {CU}/>')
    g.append(text(93, cy + 26, "overload coil", size=12))
    g.append(line(116, cy, cx, cy))
    # no-volt coil after the last stud, feeding the shunt field
    lx, ly = studs[-1]
    g.append(pline(arc_pts(cx, cy, 86, 152, 40, 30), 'stroke="#d9822b" fill="none" stroke-width="4"'))
    bx, by = P(cx, cy, 86, 40)
    g.append(text(cx, cy - 60, "brass arc", size=11))
    ex, ey = bx + 70, by
    g.append(line(bx, by, ex, ey))
    g.append(f'<rect x="{ex:.1f}" y="{ey - 12:.1f}" width="34" height="24" rx="3" {CU}/>')
    g.append(text(ex + 17, ey + 26, "no-volt coil", size=12))
    g.append(line(ex + 34, ey, 520, ey) + line(520, ey, 520, 230))
    g.append(f'<path d="M 520 230 q 10 6 0 12 q 10 6 0 12 q 10 6 0 12 q 10 6 0 12" {L}/>')
    g.append(line(520, 278, 520, 300))
    g.append(text(510, 254, "shunt field", size=12, anchor="end"))
    # armature from the last stud
    g.append(line(lx, ly, lx, ly - 30) + line(lx, ly - 30, 600, ly - 30) + line(600, ly - 30, 600, 230))
    g.append(circle(600, 250, 20) + text(600, 250, "A", size=13))
    g.append(line(600, 270, 600, 300))
    g.append(text(472, 250, "armature", size=12, anchor="start") if False else text(626, 250, "armature", size=12, anchor="start"))
    # minus rail
    g.append(text(14, 300, "−", size=15) + line(22, 300, 600, 300))
    return svg(700, 320, "\n".join(g))


FIGS = {
    "em2-machine-section": section,
    "em2-commutator": commutator,
    "em2-paths": paths,
    "em2-armature-reaction": reaction,
    "em2-excitation": excitation,
    "em2-buildup": buildup,
    "em2-gen-external": gen_external,
    "em2-motor-curves": motor_curves,
    "em2-power-flow": power_flow,
    "em2-speed-regions": speed_regions,
    "em2-starter": starter,
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    for k, f in FIGS.items():
        if not only or k in only:
            write(k, f())
            print("wrote", k)
