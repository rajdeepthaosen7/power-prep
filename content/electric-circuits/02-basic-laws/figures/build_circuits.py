"""Circuit figures for Electric Circuits, Chapter 2 (schemdraw, SVG).
Run: python3 build_circuits.py   (writes the .svg files next to this script)
Each question figure follows the original paper's circuit; polarity marks are added where the paper used symbols only.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import drawing_svg  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
ONLY = set(sys.argv[1:])


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(drawing_svg(d))


def D():
    return schemdraw.Drawing(show=False, unit=2.6)


def R(label, **kw):
    return elm.Resistor(**kw).label(label)


def diag(d, p0, p1, label, near_start=True, loc="top"):
    """Resistor on a diagonal, with its body near one end, so two crossing diagonals cross on plain wire."""
    f0, f1 = (0.0, 0.42) if near_start else (0.58, 1.0)
    a = (p0[0] + (p1[0] - p0[0]) * f0, p0[1] + (p1[1] - p0[1]) * f0)
    b = (p0[0] + (p1[0] - p0[0]) * f1, p0[1] + (p1[1] - p0[1]) * f1)
    if near_start:
        d += elm.Resistor().endpoints(a, b).label(label, loc=loc)
        d += elm.Line().endpoints(b, p1)
    else:
        d += elm.Line().endpoints(p0, a)
        d += elm.Resistor().endpoints(a, b).label(label, loc=loc)


# ---------------- concept figures ----------------

def c2_node_loop():
    d = D()
    d += (v := elm.SourceV().up().label("V", loc="top"))
    d += elm.Resistor().right().length(3.6).label("R1")
    d += (a := elm.Dot().label("node a", loc="top"))
    d += elm.Resistor().down().label("R2", loc="bottom")
    d += (b := elm.Dot())
    d += elm.Line().left().tox(v.start)
    d += elm.Line().at(a.center).right().length(3.4)
    d += elm.Resistor().down().label("R3", loc="bottom")
    d += elm.Line().left().tox(b.center)
    d += elm.Label().at((b.center[0], b.center[1] - 0.55)).label("node b (the whole bottom wire)")
    d += elm.Label().at((v.center[0] + 1.9, v.center[1])).label("mesh 1")
    d += elm.Label().at((a.center[0] + 1.9, v.center[1])).label("mesh 2")
    save("c2-node-loop", d)


def c2_dividers():
    d = D()
    d += elm.Line().up().length(1.3)
    d += (v := elm.SourceV().up().label("V", loc="top"))
    d += elm.Line().up().length(1.3)
    d += elm.Line().right().length(3.0)
    d += elm.Resistor().down().length(2.6).label(("+", "V1", "−"), loc="bottom").label("R1", loc="top")
    d += elm.Resistor().down().length(2.6).label(("+", "V2", "−"), loc="bottom").label("R2", loc="top")
    d += elm.Line().left().tox(0)
    # current divider
    x0 = 7.0
    d += (s := elm.SourceI().at((x0, 0)).up().length(5.2).label("I", loc="top"))
    d += elm.Line().right().length(1.6)
    d += (n1 := elm.Dot())
    d += elm.Resistor().down().length(5.2).label("R1", loc="bottom")
    d += elm.Line().left().tox(s.start)
    d += elm.Line().at(n1.center).right().length(2.2)
    d += elm.Resistor().down().length(5.2).label("R2", loc="bottom")
    d += elm.Line().left().length(2.2)
    d += elm.Label().at((n1.center[0] + 0.55, n1.center[1] - 1.0)).label("I1 ↓")
    d += elm.Label().at((n1.center[0] + 2.75, n1.center[1] - 1.0)).label("I2 ↓")
    save("c2-dividers", d)


def tri(d, a, b, c, lab_ab, lab_bc, lab_ca, names=("a", "b", "c")):
    """Delta: resistors on the three sides of triangle a-b-c."""
    d += elm.Resistor().endpoints(a, b).label(lab_ab)
    d += elm.Resistor().endpoints(b, c).label(lab_bc)
    d += elm.Resistor().endpoints(c, a).label(lab_ca)
    for p, n, loc in zip((a, b, c), names, ("top", "right", "left")):
        d += elm.Dot().at(p).label(n, loc=loc)


def star(d, o, pts, labs, names=("a", "b", "c")):
    for p, lab, n, loc in zip(pts, labs, names, ("top", "right", "left")):
        d += elm.Resistor().endpoints(o, p).label(lab)
        d += elm.Dot().at(p).label(n, loc=loc)
    d += elm.Dot().at(o)


def c2_star_delta():
    d = D()
    a, b, c = (2.6, 4.5), (5.2, 0), (0, 0)
    tri(d, a, b, c, "Rc", "Ra", "Rb")
    o = (10.6, 1.6)
    star(d, o, [(10.6, 4.6), (13.2, 0), (8.0, 0)], ["R1", "R2", "R3"])
    save("c2-star-delta", d)


def bridge(d, labels, mid, nodes=("A", "C", "B", "D"), h=2.6):
    """Diamond A(left) C(top) B(right) D(bottom); labels = (AC, CB, AD, DB); mid = middle C-D label or None."""
    A, C, B, Dn = (0, 0), (h, h), (2 * h, 0), (h, -h)
    d += elm.Resistor().endpoints(A, C).label(labels[0])
    d += elm.Resistor().endpoints(C, B).label(labels[1])
    d += elm.Resistor().endpoints(A, Dn).label(labels[2], loc="bottom")
    d += elm.Resistor().endpoints(Dn, B).label(labels[3], loc="bottom")
    if mid:
        d += elm.Resistor().endpoints(C, Dn).label(mid, loc="bottom")
    for p, n, loc in zip((A, C, B, Dn), nodes, ("left", "top", "right", "bottom")):
        d += elm.Dot().at(p).label(n, loc=loc, ofst=0.3)
    return A, C, B, Dn


def c2_bridge():
    d = D()
    A, C, B, Dn = bridge(d, ("P", "Q", "R", "S"), "G")
    d += elm.Line().at(A).left().length(1.2)
    d += elm.Line().down().toy(Dn[1] - 1.5)
    d += elm.SourceV().right().tox(B[0] + 1.2).label("V", loc="top")
    d += elm.Line().up().toy(B[1])
    d += elm.Line().left().tox(B[0])
    save("c2-bridge", d)


def ladder(d, start, series_lab, shunt_lab, n=3, first_shunt=None, arrow=None):
    x, y = start
    d += elm.Line().at((x, y)).right().length(0.6)
    if arrow:
        d += elm.Label().at((x - 0.2, y + 0.45)).label(arrow)
    if first_shunt:
        d += elm.Resistor().at((x + 0.6, y)).down().length(2.6).label(first_shunt, loc="bottom")
    cx = x + 0.6
    for _ in range(n):
        d += elm.Resistor().at((cx, y)).right().length(2.4).label(series_lab)
        cx += 2.4
        d += elm.Resistor().at((cx, y)).down().length(2.6).label(shunt_lab, loc="bottom")
    d += elm.Line().at((cx, y)).right().length(0.6)
    d += elm.Line().at((x, y - 2.6)).right().tox(cx + 0.6)
    d += elm.Label().at((cx + 1.2, y - 1.3)).label("···")
    d += elm.Dot(open=True).at((x, y))
    d += elm.Dot(open=True).at((x, y - 2.6))


def c2_ladder():
    d = D()
    ladder(d, (0, 0), "Rs", "Rp")
    d += elm.Label().at((-0.6, -1.3)).label("Rin →")
    save("c2-ladder", d)


# ---------------- concept figures added in the Dec 2026 rewrite ----------------
from figkit import (BLUE, RED, GREEN, PURPLE, ORANGE, GRAY, CC, cline, note, lines, vec, dot,  # noqa: E402
                    rbox, tbox, poly, resistor_h, axes, svg as fsvg)


def save_raw(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def wire(d, pts, color=None):
    for p, q in zip(pts, pts[1:]):
        ln = elm.Line().endpoints(p, q)
        if color:
            ln = ln.color(color)
        d += ln


def lab(d, xy, text, color=None, **kw):
    e = elm.Label().at(xy)
    e = e.label(text, color=color, **kw) if color else e.label(text, **kw)
    d += e


def c2_one_node():
    d = D()
    d += elm.SourceV().at((0, 0)).up().label("V", loc="top")
    top = [(0, 2.6), (0, 3.4), (2.2, 3.4), (4.4, 3.4), (5.4, 3.4), (5.4, 4.2), (7.2, 4.2), (7.2, 2.6)]
    wire(d, top, BLUE)
    wire(d, [(2.2, 3.4), (2.2, 2.6)], BLUE)
    wire(d, [(4.4, 3.4), (4.4, 2.6)], BLUE)
    for x, t in ((2.2, "R1"), (4.4, "R2"), (7.2, "R3")):
        d += elm.Resistor().at((x, 2.6)).down().label(t, loc="bottom")
    wire(d, [(0, 0), (0, -0.8), (2.2, -0.8), (4.4, -0.8), (7.2, -0.8), (7.2, 0)], RED)
    wire(d, [(2.2, 0), (2.2, -0.8)], RED)
    wire(d, [(4.4, 0), (4.4, -0.8)], RED)
    for p in ((2.2, 3.4), (4.4, 3.4), (2.2, -0.8), (4.4, -0.8)):
        d += elm.Dot().at(p)
    lab(d, (3.6, 4.6), "all blue wire = ONE node (top)", BLUE)
    lab(d, (3.6, -1.4), "all red wire = ONE node (bottom)", RED)
    lab(d, (10.2, 2.0), "8 corners, but only 2 nodes")
    lab(d, (10.2, 1.3), "4 branches: V, R1, R2, R3")
    lab(d, (10.2, 0.6), "3 meshes (windows)")
    save("c2-one-node", d)


def c2_kcl_node():
    cx, cy = 160, 130
    p = [dot(cx, cy, 5)]
    # branch lines
    p += [cline(cx - 120, cy, cx, cy), cline(cx, cy - 100, cx, cy), cline(cx, cy, cx + 120, cy), cline(cx, cy, cx, cy + 100)]
    p += [vec(cx - 110, cy, cx - 40, cy, BLUE, 2.4), note(cx - 80, cy - 16, "i1 = 2 A", 13, color=BLUE)]
    p += [vec(cx, cy - 30, cx, cy - 92, ORANGE, 2.4), note(cx + 14, cy - 70, "i2 = 3 A", 13, anchor="start", color=ORANGE)]
    p += [vec(cx + 110, cy, cx + 40, cy, BLUE, 2.4), note(cx + 78, cy - 16, "i3 = −4 A", 13, color=BLUE)]
    p += [vec(cx, cy + 30, cx, cy + 92, ORANGE, 2.4), note(cx + 14, cy + 70, "i4 = ?", 13, anchor="start", color=ORANGE)]
    p += [note(cx + 78, cy + 20, "(really 4 A out)", 11, color=GRAY)]
    x = 330
    p += [note(x, 40, "Arrows drawn in (blue) and out (orange)", 12, anchor="start"),
          note(x, 72, "in:   2 + (−4) = −2", 13, anchor="start", color=BLUE),
          note(x, 98, "out:  3 + i4", 13, anchor="start", color=ORANGE),
          note(x, 130, "in = out:  −2 = 3 + i4", 13, anchor="start"),
          note(x, 156, "i4 = −5 A", 13, anchor="start", color=GREEN, weight="bold"),
          note(x, 188, "minus sign: the real current", 12, anchor="start", color=GREEN),
          note(x, 206, "is 5 A INTO the node", 12, anchor="start", color=GREEN)]
    save_raw("c2-kcl-node", fsvg(610, 250, *p))


def c2_kcl_surface():
    p = [tbox(30, 40, 170, 230, ["Network 1"], size=13), tbox(330, 40, 470, 230, ["Network 2"], size=13)]
    for y in (75, 135, 195):
        p.append(cline(170, y, 330, y))
    p += [vec(205, 75, 290, 75, BLUE, 2.4), note(248, 60, "3 A", 13, color=BLUE),
          vec(205, 135, 290, 135, BLUE, 2.4), note(248, 120, "−1 A", 13, color=BLUE),
          vec(205, 195, 290, 195, ORANGE, 2.4), note(248, 180, "i3 = ?", 13, color=ORANGE)]
    p.append(rbox(12, 22, 222, 248, PURPLE, r=26, dash="7 5", width=2))
    p.append(note(117, 266, "closed boundary (dashed)", 12, color=PURPLE))
    # inside: two internal nodes and a branch whose current cancels
    p += [dot(70, 150, 4), dot(130, 150, 4), cline(70, 150, 130, 150, GRAY), vec(82, 150, 120, 150, GRAY, 1.8, head=7),
          note(100, 172, "inside currents", 11, color=GRAY), note(100, 186, "cancel in pairs", 11, color=GRAY)]
    p += [note(250, 296, "Total leaving the boundary = 0:   3 + (−1) + i3 = 0   so   i3 = −2 A", 13),
          note(250, 318, "(2 A really flows from Network 2 back to Network 1)", 12, color=GREEN)]
    save_raw("c2-kcl-surface", fsvg(500, 335, *p))


def c2_kvl_walk():
    d = D()
    d += (s := elm.SourceV().at((0, 0)).up().length(3.6).label("rise 24 V", loc="top", color=GREEN))
    d += (r1 := elm.Resistor().right().length(4.6).label("drop 10 V", loc="top", color=RED)
          .label(("+", "", "−"), loc="bottom", color=RED))
    d += (r2 := elm.Resistor().down().length(3.6).label("drop 6 V", loc="bottom", color=RED)
          .label(("+", "", "−"), loc="top", color=RED))
    d += (r3 := elm.Resistor().left().length(4.6).label("drop 8 V", loc="bottom", color=RED)
          .label(("+", "", "−"), loc="top", color=RED))
    d += elm.LoopCurrent([r1, r2, r3, s], direction="cw", pad=0.6).label("walk", color=PURPLE).color(PURPLE)
    lab(d, (2.3, 3.05), "I = 2 A →", BLUE)
    lab(d, (8.4, 2.6), "rises = drops")
    lab(d, (8.4, 1.9), "24 = 10 + 6 + 8")
    lab(d, (8.4, 1.2), "+24 − 10 − 6 − 8 = 0")
    save("c2-kvl-walk", d)


def c2_kvl_levels():
    X, Y, p = axes(70, 30, 360, 190, 0, 4, 0, 26, "", "potential (V)")
    p.append(note(250, 248, "position as you walk round the loop", 12))
    pts = [(0, 0), (1, 24), (2, 14), (3, 8), (4, 0)]
    cols = [GREEN, RED, RED, RED]
    labs = ["+24 (source)", "−10", "−6", "−8"]
    for (a, b), c, t in zip(zip(pts, pts[1:]), cols, labs):
        p.append(poly([(X(a[0]), Y(a[1])), (X(b[0]), Y(b[1]))], c, 3))
        mx, my = (X(a[0]) + X(b[0])) / 2, (Y(a[1]) + Y(b[1])) / 2
        p.append(note(mx + 10, my - 10, t, 12, anchor="start", color=c))
    for (x, v), nm in zip(pts, ["start", "", "", "", "back at start"]):
        p.append(dot(X(x), Y(v), 4))
        p.append(note(X(x), Y(v) - 14 if v else Y(0) + 16, f"{v} V" if not nm else f"{nm}: {v} V", 11,
                      anchor="end" if nm.startswith("back") else "middle"))
    for v in (8, 14, 24):
        p.append(cline(X(0) - 4, Y(v), X(0), Y(v)))
        p.append(note(X(0) - 8, Y(v), str(v), 11, anchor="end"))
    p.append(note(250, 268, "Like walking round a hill: you end at the height where you started.", 12))
    save_raw("c2-kvl-levels", fsvg(480, 285, *p))


def c2_series_parallel():
    d = D()
    d += (s := elm.SourceV().at((0, 0)).up().label("V", loc="top"))
    d += (r1 := elm.Resistor().right().length(2.6).label("R1").label(("+", "V1", "−"), loc="bottom"))
    d += elm.Resistor().right().length(2.6).label("R2").label(("+", "V2", "−"), loc="bottom")
    d += elm.Line().right().length(0.9)
    d += elm.Resistor().down().label("R3", loc="bottom").label(("+", "V3", "−"), loc="top")
    d += elm.Line().left().tox(0)
    d += elm.CurrentLabelInline(direction="in").at(r1).label("I", loc="top").color(BLUE)
    lab(d, (3.0, -0.7), "SERIES: same current I", BLUE)
    lab(d, (3.0, -1.3), "V = V1 + V2 + V3")
    x0 = 9.8
    d += elm.SourceV().at((x0, 0)).up().label("V", loc="top")
    d += elm.Line().right().length(1.4)
    d += (n1 := elm.Dot())
    xs = [x0 + 1.4, x0 + 3.2, x0 + 5.0]
    wire(d, [(xs[0], 2.6), (xs[2], 2.6)])
    for k, x in enumerate(xs):
        d += (r := elm.Resistor().at((x, 2.6)).down().label(f"R{k + 1}", loc="bottom"))
        d += elm.CurrentLabelInline(direction="in").at(r).label(f"I{k + 1}", loc="top").color(BLUE)
    wire(d, [(x0, 0), (xs[2], 0)])
    d += elm.Dot().at((xs[1], 2.6))
    d += elm.Dot().at((xs[0], 0))
    d += elm.Dot().at((xs[1], 0))
    lab(d, (x0 + 2.5, -0.7), "PARALLEL: same voltage V", PURPLE)
    lab(d, (x0 + 2.5, -1.3), "I = I1 + I2 + I3")
    save("c2-series-parallel", d)


def c2_shorted_dangling():
    d = D()
    d += elm.Dot(open=True).at((0, 2.6)).label("A", loc="left")
    d += elm.Resistor().at((0, 2.6)).right().length(2.6).label("4 Ω")
    d += elm.Dot().label("M", loc="top")
    d += elm.Resistor().at((2.6, 2.6)).down().label("6 Ω", loc="bottom", color=GRAY).color(GRAY)
    wire(d, [(2.6, 2.6), (4.2, 2.6)])
    d += elm.Resistor().at((4.2, 2.6)).down().label("3 Ω", loc="bottom", color=GRAY).color(GRAY)
    wire(d, [(4.2, 2.6), (5.8, 2.6)])
    wire(d, [(5.8, 2.6), (5.8, 0)], GREEN)
    d += elm.Resistor().at((5.8, 2.6)).right().length(2.4).label("5 Ω", color=GRAY).color(GRAY)
    d += elm.Dot(open=True).at((8.2, 2.6))
    lab(d, (8.4, 1.9), "free end:", GRAY)
    lab(d, (8.4, 1.4), "dangling, no current", GRAY)
    lab(d, (7.7, 0.9), "plain wire:", GREEN)
    lab(d, (7.9, 0.4), "M and B are one node", GREEN)
    wire(d, [(0, 0), (5.8, 0)])
    d += elm.Dot(open=True).at((0, 0)).label("B", loc="left")
    for x in (2.6, 4.2, 5.8):
        d += elm.Dot().at((x, 0))
    lab(d, (3.4, -0.6), "6 Ω and 3 Ω have both ends on M = B: shorted", GRAY)
    x0 = 12.2
    d += elm.Dot(open=True).at((x0, 2.6)).label("A", loc="left")
    d += elm.Resistor().at((x0, 2.6)).down().label("4 Ω", loc="bottom", color=GREEN).color(GREEN)
    d += elm.Dot(open=True).label("B", loc="left")
    lab(d, (x0, 3.4), "redrawn: R_AB = 4 Ω", GREEN)
    save("c2-shorted-dangling", d)


def sp_panel(d, ox, oy, stage):
    """Example network reduced in stages: 0 full, 1 Q-S combined, 2 P-S combined, 3 one resistor."""
    A, B = (ox, oy + 2.6), (ox, oy)
    d += elm.Dot(open=True).at(A).label("A", loc="left")
    d += elm.Dot(open=True).at(B).label("B", loc="left")
    if stage == 3:
        d += elm.Resistor().at(A).down().label("3 Ω", loc="bottom", color=GREEN).color(GREEN)
        return
    d += elm.Resistor().at(A).right().length(2.0).label("1 Ω")
    d += elm.Resistor().at(B).right().length(2.0).label("0.8 Ω", loc="bottom")
    P = (ox + 2.0, oy + 2.6)
    d += elm.Dot().at(P).label("P", loc="top")
    if stage == 2:
        d += elm.Resistor().at(P).down().label("1.2 Ω", loc="bottom", color=GREEN).color(GREEN)
        d += elm.Dot().at((ox + 2.0, oy)).label("S", loc="bottom")
        return
    d += elm.Resistor().at(P).down().label("3 Ω", loc="bottom")
    wire(d, [P, (ox + 3.4, oy + 2.6)])
    d += elm.Resistor().at((ox + 3.4, oy + 2.6)).down().label("6 Ω", loc="bottom")
    d += elm.Resistor().at((ox + 3.4, oy + 2.6)).right().length(2.0).label("2 Ω")
    Q = (ox + 5.4, oy + 2.6)
    d += elm.Dot().at(Q).label("Q", loc="top")
    if stage == 1:
        d += elm.Resistor().at(Q).down().label("1 Ω", loc="bottom", color=GREEN).color(GREEN)
        right = ox + 5.4
    else:
        d += elm.Resistor().at(Q).down().label("3 Ω", loc="bottom")
        wire(d, [Q, (ox + 8.6, oy + 2.6)])
        d += elm.Resistor().at((ox + 7.0, oy + 2.6)).down().label("6 Ω", loc="bottom")
        d += elm.Resistor().at((ox + 8.6, oy + 2.6)).down().length(1.3).label("1 Ω", loc="bottom")
        d += elm.Resistor().down().length(1.3).label("1 Ω", loc="bottom")
        d += elm.Dot().at((ox + 7.0, oy + 2.6))
        right = ox + 8.6
    wire(d, [(ox + 2.0, oy), (right, oy)])
    d += elm.Dot().at((ox + 2.0, oy)).label("S", loc="bottom")


def c2_reduce_steps():
    d = D()
    sp_panel(d, 0, 5.2, 0)
    lab(d, (4.0, 8.9), "(a) as given")
    sp_panel(d, 12, 5.2, 1)
    lab(d, (15.0, 8.9), "(b) Q–S: 3 || 6 || (1+1) = 1 Ω", GREEN)
    sp_panel(d, 0, 0, 2)
    lab(d, (2.6, 3.7), "(c) P–S: 3 || 6 || (2+1) = 1.2 Ω", GREEN)
    sp_panel(d, 12, 0, 3)
    lab(d, (13.6, 3.7), "(d) 1 + 1.2 + 0.8 = 3 Ω", GREEN)
    save("c2-reduce-steps", d)


def c2_redundant():
    d = D()
    d += elm.SourceV().at((0, 0)).up().label("E", loc="top")
    wire(d, [(0, 2.6), (2.6, 2.6)])
    d += elm.Resistor().at((1.6, 2.6)).down().label("Rx", loc="bottom", color=GRAY).color(GRAY)
    wire(d, [(0, 0), (2.6, 0)])
    d += elm.Dot().at((1.6, 2.6))
    d += elm.Dot().at((1.6, 0))
    d += elm.Dot(open=True).at((2.6, 2.6)).label("a", loc="right")
    d += elm.Dot(open=True).at((2.6, 0)).label("b", loc="right")
    lab(d, (1.3, -0.7), "Rx across an ideal V source:")
    lab(d, (1.3, -1.25), "a–b still sees exactly E", GREEN)
    x0 = 8.0
    d += elm.SourceI().at((x0, 0)).up().label("I", loc="top")
    d += elm.Resistor().at((x0, 2.6)).right().length(2.6).label("Ry", color=GRAY).color(GRAY)
    wire(d, [(x0, 0), (x0 + 2.6, 0)])
    d += elm.Dot(open=True).at((x0 + 2.6, 2.6)).label("a", loc="right")
    d += elm.Dot(open=True).at((x0 + 2.6, 0)).label("b", loc="right")
    lab(d, (x0 + 1.3, -0.7), "Ry in series with an ideal I source:")
    lab(d, (x0 + 1.3, -1.25), "the load still gets exactly I", GREEN)
    save("c2-redundant", d)


def c2_potential_steps():
    X, Y, p = axes(70, 110, 400, 170, 0, 10, 0, 20, "resistance passed from the + end (Ω)", "")
    p.append(note(20, 96, "potential (V)", 12, anchor="start"))
    # the series string drawn to scale above the graph
    ys = 50
    xs = [0, 2, 5, 10]
    for a, b, c in zip(xs, xs[1:], (BLUE, PURPLE, ORANGE)):
        p.append(resistor_h(X(a) + 6, X(b) - 6, ys, c))
        p.append(cline(X(a), ys, X(a) + 6, ys))
        p.append(cline(X(b) - 6, ys, X(b), ys))
        p.append(note((X(a) + X(b)) / 2, ys - 20, f"{b - a} Ω", 12, color=c))
    for x in xs:
        p.append(dot(X(x), ys, 3.5))
        p.append(cline(X(x), ys + 6, X(x), Y(0), GRAY, 0.8, "3 4"))
    p.append(note(X(0), ys + 18, "+20 V", 11, anchor="end"))
    p.append(note(X(10) + 4, ys + 18, "0 V", 11, anchor="start"))
    vals = [20, 16, 10, 0]
    for (a, va), (b, vb), c, t in zip(zip(xs, vals), list(zip(xs, vals))[1:], (BLUE, PURPLE, ORANGE), ("4 V", "6 V", "10 V")):
        p.append(poly([(X(a), Y(va)), (X(b), Y(vb))], c, 3))
        p.append(note((X(a) + X(b)) / 2 + 8, (Y(va) + Y(vb)) / 2 - 10, "drop " + t, 12, anchor="start", color=c))
    for x, v in zip(xs, vals):
        p.append(dot(X(x), Y(v), 4))
        p.append(cline(X(0) - 4, Y(v), X(0), Y(v)))
        p.append(note(X(0) - 8, Y(v), str(v), 11, anchor="end"))
    p.append(note(270, 335, "A straight line: equal ohms, equal volts. Each resistor's share is in proportion to its ohms.", 12))
    save_raw("c2-potential-steps", fsvg(540, 350, *p))


def c2_loaded_divider():
    d = D()
    for ox, loaded in ((0, False), (8.6, True)):
        d += elm.SourceV().at((ox, 0)).up().length(5.2).label("12 V", loc="top")
        d += elm.Resistor().at((ox, 5.2)).right().length(2.6).label("10 kΩ")
        d += elm.Resistor().down().label("10 kΩ", loc="top").label("" if loaded else "", loc="bottom")
        d += elm.Resistor().down().label("10 kΩ", loc="top")
        wire(d, [(ox + 2.6, 0), (ox, 0)])
        wire(d, [(ox + 2.6, 2.6), (ox + 4.4, 2.6)])
        wire(d, [(ox + 2.6, 0), (ox + 4.4, 0)])
        d += elm.Dot().at((ox + 2.6, 2.6))
        d += elm.Dot().at((ox + 2.6, 0))
        if loaded:
            d += elm.Resistor().at((ox + 4.4, 2.6)).down().label("load 10 kΩ", loc="bottom", color=ORANGE).color(ORANGE)
            lab(d, (ox + 3.5, 1.3), "4 V", RED)
            lab(d, (ox + 2.2, -0.7), "lower half = 10 || 10 = 5 kΩ", ORANGE)
            lab(d, (ox + 2.2, -1.25), "out = 12 × 5/15 = 4 V", RED)
        else:
            d += elm.Dot(open=True).at((ox + 4.4, 2.6))
            d += elm.Dot(open=True).at((ox + 4.4, 0))
            lab(d, (ox + 4.9, 1.3), "6 V", GREEN)
            lab(d, (ox + 2.2, -0.7), "no load: out = 12 × 10/20 = 6 V", GREEN)
    save("c2-loaded-divider", d)


def c2_unknown_r():
    d = D()
    d += elm.SourceV().at((0, 0)).up().length(3.0).label("100 V", loc="top")
    d += (r12 := elm.Resistor().at((0, 3.0)).right().length(3.0).label("12 Ω").label("72 V", loc="bottom", color=GREEN))
    d += elm.CurrentLabelInline(direction="in").at(r12).label("6 A", loc="top").color(BLUE)
    d += elm.Dot()
    d += (r14 := elm.Resistor().at((3.0, 3.0)).down().length(3.0).label("14 Ω", loc="bottom"))
    d += elm.CurrentLabelInline(direction="in").at(r14).label("2 A", loc="top").color(BLUE)
    wire(d, [(3.0, 3.0), (5.4, 3.0)])
    d += (rr := elm.Resistor().at((5.4, 3.0)).down().length(3.0).label("R = 7 Ω ?", loc="bottom", color=ORANGE).color(ORANGE))
    d += elm.CurrentLabelInline(direction="in").at(rr).label("4 A", loc="top").color(BLUE)
    wire(d, [(5.4, 0), (0, 0)])
    d += elm.Dot().at((3.0, 0))
    lab(d, (11.4, 2.4), "test R = 7 Ω:")
    lab(d, (11.4, 1.8), "pair voltage = 4 × 7 = 28 V", GREEN)
    lab(d, (11.4, 1.2), "14 Ω: 28/14 = 2 A; total 6 A", BLUE)
    lab(d, (11.4, 0.6), "12 Ω drop = 72 V; 72 + 28 = 100 ✓", GREEN)
    save("c2-unknown-r", d)


def c2_source_models():
    d = D()
    d += elm.SourceV().at((0, 0)).up().label("E", loc="top")
    d += elm.Resistor().at((0, 2.6)).right().length(2.6).label("R")
    d += elm.Dot(open=True).label("a", loc="right")
    wire(d, [(0, 0), (2.6, 0)])
    d += elm.Dot(open=True).at((2.6, 0)).label("b", loc="right")
    lab(d, (1.3, -0.7), "voltage form", BLUE)
    lab(d, (4.9, 1.3), "same as", PURPLE)
    x0 = 8.4
    d += elm.SourceI().at((x0, 0)).up().label("I = E/R", loc="top")
    wire(d, [(x0, 2.6), (x0 + 2.8, 2.6)])
    d += elm.Resistor().at((x0 + 1.6, 2.6)).down().label("R", loc="bottom")
    wire(d, [(x0, 0), (x0 + 2.8, 0)])
    d += elm.Dot().at((x0 + 1.6, 2.6))
    d += elm.Dot().at((x0 + 1.6, 0))
    d += elm.Dot(open=True).at((x0 + 2.8, 2.6)).label("a", loc="right")
    d += elm.Dot(open=True).at((x0 + 2.8, 0)).label("b", loc="right")
    lab(d, (x0 + 1.4, -0.7), "current form", ORANGE)
    lab(d, (5.6, -1.5), "same R in both; the arrow points to the terminal that was +")
    save("c2-source-models", d)


def c2_source_line():
    X, Y, p = axes(70, 30, 330, 190, 0, 4.5, 0, 17, "", "terminal voltage (V)")
    p.append(note(X(1.6), Y(0) + 18, "load current (A) →", 12))
    p.append(poly([(X(0), Y(15)), (X(3.75), Y(0))], PURPLE, 3))
    p.append(dot(X(0), Y(15), 4.5))
    p.append(dot(X(3.75), Y(0), 4.5))
    p.append(note(X(0) + 10, Y(15) - 4, "open circuit: 15 V (= E)", 12, anchor="start"))
    p.append(note(X(3.75), Y(0) + 16, "short circuit: 3.75 A (= E/R)", 12))
    p.append(cline(X(0) - 4, Y(15), X(0), Y(15)))
    p.append(note(X(0) - 8, Y(15), "15", 11, anchor="end"))
    p.append(dot(X(1.5), Y(9), 4, GREEN))
    p.append(note(X(1.5) + 10, Y(9) - 10, "a 6 Ω load: 1.5 A at 9 V (both forms)", 12, anchor="start", color=GREEN))
    p.append(note(240, 276, "voltage form:  V = E − R·I      current form:  V = R·(Is − I)", 12))
    p.append(note(240, 298, "Same straight line when E = R·Is. Here E = 15 V, R = 4 Ω, Is = 3.75 A.", 12, color=PURPLE))
    save_raw("c2-source-line", fsvg(480, 315, *p))


def c2_transform_steps():
    d = D()
    # (a)
    d += elm.SourceV().at((0, 0)).up().label("15 V", loc="top")
    d += elm.Resistor().at((0, 2.6)).right().length(2.4).label("4 Ω", color=BLUE).color(BLUE)
    d += elm.Dot().label("X", loc="top")
    d += elm.Resistor().at((2.4, 2.6)).down().label("2 Ω", loc="bottom")
    wire(d, [(2.4, 2.6), (4.2, 2.6)])
    d += elm.SourceI().at((4.2, 0)).up().label("6 A", loc="bottom")
    wire(d, [(4.2, 2.6), (6.0, 2.6)])
    d += elm.Resistor().at((6.0, 2.6)).down().length(1.3).label("3 Ω", loc="bottom")
    d += elm.Resistor().down().length(1.3).label("5 Ω", loc="bottom", color=ORANGE).color(ORANGE)
    wire(d, [(0, 0), (6.0, 0)])
    lab(d, (3.0, -0.7), "(a) find the current in 5 Ω")
    # (b)
    ox = 10.0
    d += elm.SourceI().at((ox, 0)).up().label("3.75 A", loc="top", color=BLUE).color(BLUE)
    wire(d, [(ox, 2.6), (ox + 7.0, 2.6)])
    d += elm.Resistor().at((ox + 1.4, 2.6)).down().label("4 Ω", loc="bottom", color=BLUE).color(BLUE)
    d += elm.Resistor().at((ox + 2.8, 2.6)).down().label("2 Ω", loc="bottom")
    d += elm.SourceI().at((ox + 4.4, 0)).up().label("6 A", loc="bottom")
    d += elm.Resistor().at((ox + 7.0, 2.6)).down().label("3 + 5 = 8 Ω", loc="bottom", color=ORANGE).color(ORANGE)
    wire(d, [(ox, 0), (ox + 7.0, 0)])
    lab(d, (ox + 3.5, -0.7), "(b) 15 V with 4 Ω → 15/4 = 3.75 A with 4 Ω", BLUE)
    # (c)
    oy = -5.0
    d += elm.SourceI().at((0, oy)).up().label("9.75 A", loc="top", color=GREEN).color(GREEN)
    wire(d, [(0, oy + 2.6), (5.4, oy + 2.6)])
    for x, t in ((1.6, "4 Ω"), (3.4, "2 Ω")):
        d += elm.Resistor().at((x, oy + 2.6)).down().label(t, loc="bottom")
    d += elm.Resistor().at((5.4, oy + 2.6)).down().label("8 Ω", loc="bottom", color=ORANGE).color(ORANGE)
    wire(d, [(0, oy), (5.4, oy)])
    lab(d, (2.7, oy - 0.7), "(c) sources add: 3.75 + 6 = 9.75 A", GREEN)
    lab(d, (11.5, oy + 1.8), "current divider with conductances:")
    lab(d, (11.5, oy + 1.2), "I(8 Ω) = 9.75 × (1/8) ÷ (1/4 + 1/2 + 1/8)")
    lab(d, (11.5, oy + 0.6), "= 9.75/7 ≈ 1.39 A", GREEN)
    save("c2-transform-steps", d)


def c2_millman():
    d = D()
    xs = [0, 2.6, 5.2]
    for k, x in enumerate(xs):
        d += elm.Resistor().at((x, 4.0)).down().length(2.0).label(f"R{k + 1}", loc="bottom")
        d += elm.SourceV().down().length(2.0).reverse().label(f"E{k + 1}", loc="bottom")
    d += elm.Resistor().at((7.8, 4.0)).down().length(4.0).label("R4 (E4 = 0)", loc="bottom")
    wire(d, [(0, 4.0), (7.8, 4.0)])
    wire(d, [(0, 0), (7.8, 0)])
    for x in xs[1:] + [7.8]:
        d += elm.Dot().at((x, 4.0))
        d += elm.Dot().at((x, 0))
    d += elm.Dot().at((0, 4.0)).label("top node, voltage V", loc="top")
    d += elm.Dot().at((0, 0)).label("bottom node, 0 V", loc="bottom")
    lab(d, (12.6, 3.0), "current up branch k:", BLUE)
    lab(d, (12.6, 2.4), "(Ek − V)/Rk", BLUE)
    lab(d, (12.6, 1.6), "KCL at the top node:")
    lab(d, (12.6, 1.0), "sum of (Ek − V)/Rk = 0")
    save("c2-millman", d)


def c2_pair_test():
    d = D()
    a, b, c = (2.6, 4.5), (5.2, 0), (0, 0)
    d += elm.Resistor().endpoints(a, b).label("Rc", color=BLUE).color(BLUE)
    d += elm.Resistor().endpoints(b, c).label("Ra", color=ORANGE).color(ORANGE)
    d += elm.Resistor().endpoints(c, a).label("Rb", color=ORANGE).color(ORANGE)
    for p, n, loc in zip((a, b, c), ("a", "b", "c (left open)"), ("top", "right", "left")):
        d += elm.Dot().at(p).label(n, loc=loc)
    lab(d, (2.6, -0.8), "delta seen from a–b:")
    lab(d, (2.6, -1.4), "Rc in parallel with (Ra + Rb)")
    o = (11.6, 1.6)
    pts = [(11.6, 4.6), (14.2, 0), (9.0, 0)]
    cols = [GREEN, GREEN, GRAY]
    for p, t, n, loc, col in zip(pts, ("R1", "R2", "R3"), ("a", "b", "c (left open)"), ("top", "right", "left"), cols):
        d += elm.Resistor().endpoints(o, p).label(t, color=col).color(col)
        d += elm.Dot().at(p).label(n, loc=loc)
    d += elm.Dot().at(o)
    lab(d, (11.6, -0.8), "star seen from a–b:")
    lab(d, (11.6, -1.4), "R1 + R2 (R3 carries nothing)")
    save("c2-pair-test", d)


def bridge_xy(h=2.6, ox=0.0, oy=0.0):
    return (ox, oy), (ox + h, oy + h), (ox + 2 * h, oy), (ox + h, oy - h)


def c2_bridge_reduce():
    d = D()
    A, C, B, Dn = bridge_xy()
    d += elm.Resistor().endpoints(A, C).label("10", color=ORANGE).color(ORANGE)
    d += elm.Resistor().endpoints(C, B).label("30")
    d += elm.Resistor().endpoints(A, Dn).label("20", loc="bottom", color=ORANGE).color(ORANGE)
    d += elm.Resistor().endpoints(Dn, B).label("20", loc="bottom")
    d += elm.Resistor().endpoints(C, Dn).label("10", loc="bottom", color=ORANGE).color(ORANGE)
    for p, n, loc in zip((A, C, B, Dn), "ACBD", ("left", "top", "right", "bottom")):
        d += elm.Dot().at(p).label(n, loc=loc, ofst=0.3)
    lab(d, (2.6, -4.0), "(a) delta A–C–D (orange)")
    # (b) star replaces delta
    ox = 8.0
    A2, O = (ox, 0), (ox + 1.6, 0)
    C2, B2, D2 = (ox + 3.4, 2.6), (ox + 6.0, 0), (ox + 3.4, -2.6)
    d += elm.Resistor().endpoints(A2, O).label("5", color=GREEN).color(GREEN)
    d += elm.Resistor().endpoints(O, C2).label("2.5", color=GREEN).color(GREEN)
    d += elm.Resistor().endpoints(O, D2).label("5", loc="bottom", color=GREEN).color(GREEN)
    d += elm.Resistor().endpoints(C2, B2).label("30")
    d += elm.Resistor().endpoints(D2, B2).label("20", loc="bottom")
    for p, n, loc in zip((A2, O, C2, B2, D2), "AOCBD", ("left", "bottom", "top", "right", "bottom")):
        d += elm.Dot().at(p).label(n, loc=loc, ofst=0.3)
    lab(d, (ox + 3.0, -4.0), "(b) equivalent star, centre O (green)")
    # (c)
    ox = 17.0
    d += elm.Dot().at((ox, 0)).label("A", loc="left")
    d += elm.Resistor().at((ox, 0)).right().length(2.0).label("5", color=GREEN).color(GREEN)
    d += elm.Dot()
    lab(d, (ox + 1.7, -0.45), "O")
    wire(d, [(ox + 2.0, 0), (ox + 2.0, 1.3), (ox + 2.6, 1.3)])
    wire(d, [(ox + 2.0, 0), (ox + 2.0, -1.3), (ox + 2.6, -1.3)])
    d += elm.Resistor().at((ox + 2.6, 1.3)).right().length(2.6).label("2.5 + 30 = 32.5")
    d += elm.Resistor().at((ox + 2.6, -1.3)).right().length(2.6).label("5 + 20 = 25", loc="bottom")
    wire(d, [(ox + 5.2, 1.3), (ox + 5.8, 1.3), (ox + 5.8, -1.3), (ox + 5.2, -1.3)])
    wire(d, [(ox + 5.8, 0), (ox + 6.4, 0)])
    d += elm.Dot().at((ox + 6.4, 0)).label("B", loc="right")
    lab(d, (ox + 3.2, -3.0), "(c) R_AB = 5 + 32.5 || 25")
    lab(d, (ox + 3.2, -3.6), "= 5 + 14.13 = 19.13 Ω", GREEN)
    save("c2-bridge-reduce", d)


def c2_bridge_star_delta():
    d = D()
    A, C, B, Dn = bridge_xy()
    d += elm.Resistor().endpoints(A, C).label("10", color=PURPLE).color(PURPLE)
    d += elm.Resistor().endpoints(C, B).label("30", color=PURPLE).color(PURPLE)
    d += elm.Resistor().endpoints(A, Dn).label("20", loc="bottom")
    d += elm.Resistor().endpoints(Dn, B).label("20", loc="bottom")
    d += elm.Resistor().endpoints(C, Dn).label("10", loc="bottom", color=PURPLE).color(PURPLE)
    for p, n, loc in zip((A, C, B, Dn), "ACBD", ("left", "top", "right", "bottom")):
        d += elm.Dot().at(p).label(n, loc=loc, ofst=0.3)
    lab(d, (2.6, -3.6), "(a) star at C (purple): arms 10, 30, 10")
    ox = 8.6
    A2, D2, B2 = (ox, 0), (ox + 4.2, 0), (ox + 8.4, 0)
    for (p, q), (t1, t2) in (((A2, D2), ("20", "23.3")), ((D2, B2), ("20", "70"))):
        wire(d, [p, (p[0] + 0.5, 0), (p[0] + 0.5, 0.9)])
        wire(d, [(p[0] + 0.5, 0), (p[0] + 0.5, -0.9)])
        d += elm.Resistor().at((p[0] + 0.5, 0.9)).right().length(3.2).label(t1)
        d += elm.Resistor().at((p[0] + 0.5, -0.9)).right().length(3.2).label(t2, loc="bottom", color=PURPLE).color(PURPLE)
        wire(d, [(q[0] - 0.5, 0.9), (q[0] - 0.5, -0.9)])
        wire(d, [(q[0] - 0.5, 0), q])
    wire(d, [A2, (ox, 2.4)])
    d += elm.Resistor().at((ox, 2.4)).right().length(8.4).label("70", color=PURPLE).color(PURPLE)
    wire(d, [(ox + 8.4, 2.4), B2])
    for p, n in zip((A2, D2, B2), "ADB"):
        d += elm.Dot().at(p).label(n, loc="bottom", ofst=0.3)
    lab(d, (ox + 4.2, -2.4), "(b) equivalent delta A–D–B (purple)")
    lab(d, (ox + 4.2, -3.0), "70 || (10.77 + 15.56) = 19.13 Ω", GREEN)
    save("c2-bridge-star-delta", d)


def c2_bridge_open_short():
    d = D()
    for ox, mode in ((0, "open"), (8.4, "short")):
        A, C, B, Dn = bridge_xy(ox=ox)
        d += elm.Resistor().endpoints(A, C).label("2")
        d += elm.Resistor().endpoints(C, B).label("4")
        d += elm.Resistor().endpoints(A, Dn).label("3", loc="bottom")
        d += elm.Resistor().endpoints(Dn, B).label("6", loc="bottom")
        if mode == "open":
            d += elm.Resistor().endpoints(C, Dn).label("5 removed", loc="bottom", color=GRAY).color(GRAY).linestyle("--")
            lab(d, (ox + 2.6, -3.6), "(a) open the middle:")
            lab(d, (ox + 2.6, -4.2), "(2 + 4) || (3 + 6) = 6 || 9 = 3.6 Ω", GREEN)
        else:
            d += elm.Line().endpoints(C, Dn).color(GREEN)
            lab(d, (ox + 3.6, 0.5), "short", GREEN)
            lab(d, (ox + 2.6, -3.6), "(b) short the middle:")
            lab(d, (ox + 2.6, -4.2), "(2 || 3) + (4 || 6) = 1.2 + 2.4 = 3.6 Ω", GREEN)
        for p, n, loc in zip((A, C, B, Dn), "ACBD", ("left", "top", "right", "bottom")):
            d += elm.Dot().at(p).label(n, loc=loc, ofst=0.3)
    save("c2-bridge-open-short", d)


def c2_crossed_square():
    d = D()
    TL, BL, TR, BR = (0, 4.4), (0, 0), (5.6, 4.4), (5.6, 0)
    d += elm.SourceV().at(BL).up().length(4.4).label("5 V", loc="top")
    d += elm.Resistor().endpoints(TL, TR).label("1 Ω")
    d += elm.Resistor().endpoints(BL, BR).label("1 Ω", loc="bottom")
    diag(d, TL, BR, "1 Ω", near_start=True)
    diag(d, BL, TR, "1 Ω", near_start=False, loc="bottom")
    d += elm.Resistor().endpoints(TR, BR).label("2 Ω", loc="bottom", color=GRAY).label("i = 0", loc="top", color=GREEN).color(GRAY)
    for p in (TL, BL, TR, BR):
        d += elm.Dot().at(p)
    lab(d, (-0.9, 5.0), "5 V", BLUE)
    lab(d, (-0.9, -0.6), "0 V", BLUE)
    lab(d, (6.4, 5.0), "2.5 V", GREEN)
    lab(d, (6.4, -0.6), "2.5 V", GREEN)
    lab(d, (11.4, 3.0), "each right corner: 1 Ω to 5 V")
    lab(d, (11.4, 2.4), "and 1 Ω to 0 V, so 2.5 V")
    lab(d, (11.4, 1.4), "both ends of 2 Ω at 2.5 V:", GREEN)
    lab(d, (11.4, 0.8), "no voltage, no current", GREEN)
    save("c2-crossed-square", d)


def c2_cube():
    s, ox, oy, dx, dy = 130, 50, 250, 70, -60
    F = {"BL": (ox, oy), "BR": (ox + s, oy), "TL": (ox, oy - s), "TR": (ox + s, oy - s)}
    K = {k: (x + dx, y + dy) for k, (x, y) in F.items()}
    A, B = F["BL"], K["TR"]
    lvl1 = [F["BR"], F["TL"], K["BL"]]
    lvl2 = [K["TL"], K["BR"], F["TR"]]
    e01 = [(A, q) for q in lvl1]
    e12 = [(F["BR"], F["TR"]), (F["BR"], K["BR"]), (F["TL"], F["TR"]), (F["TL"], K["TL"]), (K["BL"], K["TL"]), (K["BL"], K["BR"])]
    e23 = [(q, B) for q in lvl2]
    p = []
    hidden = K["BL"]
    for group, col in ((e01, BLUE), (e12, PURPLE), (e23, ORANGE)):
        for u, v in group:
            p.append(cline(u[0], u[1], v[0], v[1], col, 2.6, "6 4" if hidden in (u, v) else None))
    for q in lvl1:
        p.append(dot(q[0], q[1], 6, BLUE))
    for q in lvl2:
        p.append(dot(q[0], q[1], 6, ORANGE))
    p += [dot(A[0], A[1], 6), dot(B[0], B[1], 6), note(A[0] - 12, A[1] + 12, "A", 15, weight="bold"),
          note(B[0] + 12, B[1] - 12, "B", 15, weight="bold")]
    p += [note(ox + s / 2, oy + 18, "I/3", 12, color=BLUE), note(ox + s / 2, oy - s - 12, "I/6", 12, color=PURPLE),
          note(ox + s + dx + 14, oy + dy - s / 2, "I/3", 12, color=ORANGE, anchor="start")]
    p += [note(150, 290, "every edge is a resistor R", 12),
          note(150, 308, "blue corners: one potential", 12, color=BLUE),
          note(150, 326, "orange corners: one potential", 12, color=ORANGE)]
    # folded chain
    x0, y0 = 330, 150
    xs = [x0, x0 + 95, x0 + 190, x0 + 285]
    labs = [("3 edges", "R/3", BLUE), ("6 edges", "R/6", PURPLE), ("3 edges", "R/3", ORANGE)]
    for (a, b), (t1, t2, c) in zip(zip(xs, xs[1:]), labs):
        p.append(cline(a, y0, a + 15, y0))
        p.append(resistor_h(a + 15, b - 15, y0, c))
        p.append(cline(b - 15, y0, b, y0))
        p.append(note((a + b) / 2, y0 - 24, t2, 13, color=c, weight="bold"))
        p.append(note((a + b) / 2, y0 + 24, t1 + " in ||", 11, color=c))
    for x, t, c in zip(xs, ("A", "blue", "orange", "B"), (CC, BLUE, ORANGE, CC)):
        p.append(dot(x, y0, 5, c))
        p.append(note(x, y0 - 46 if t in ("A", "B") else y0 + 46, t, 12, color=c))
    p += [note(x0 + 142, 236, "R_AB = R/3 + R/6 + R/3 = 5R/6", 14, color=GREEN, weight="bold"),
          note(x0 + 142, 60, "join equal-potential corners:", 12)]
    save_raw("c2-cube", fsvg(650, 340, *p))


def c2_k4():
    d = D()
    A, B, C, Dn = (0, 4.4), (5.6, 4.4), (5.6, 0), (0, 0)
    d += elm.Resistor().endpoints(A, B).label("R")
    d += elm.Resistor().endpoints(A, Dn).label("R", loc="bottom")
    d += elm.Resistor().endpoints(B, C).label("R", loc="bottom")
    d += elm.Resistor().endpoints(Dn, C).label("R (no current)", loc="bottom", color=GRAY).color(GRAY)
    diag(d, A, C, "R", near_start=True)
    diag(d, Dn, B, "R", near_start=False, loc="bottom")
    for p, n, loc in ((A, "A", "left"), (B, "B", "right"), (C, "C", "right"), (Dn, "D", "left")):
        d += elm.Dot().at(p).label(n, loc=loc)
    lab(d, (-0.6, 5.0), "V", BLUE)
    lab(d, (6.2, 5.0), "0", BLUE)
    lab(d, (6.6, -0.6), "V/2", GREEN)
    lab(d, (-1.0, -0.6), "V/2", GREEN)
    lab(d, (11.6, 3.0), "C and D look the same from A and B:")
    lab(d, (11.6, 2.4), "both at V/2, so C–D carries nothing", GREEN)
    lab(d, (11.6, 1.4), "R_AB = R || 2R || 2R = R/2")
    save("c2-k4", d)


def ladder_row(d, ox, oy, items, h=2.4):
    """items: list of (kind, label, colour); kind 's' series (to the right) or 'p' shunt (down). Returns x end."""
    x = ox
    d += elm.Dot(open=True).at((ox, oy))
    d += elm.Dot(open=True).at((ox, oy - h))
    for kind, t, col in items:
        if kind == "s":
            e = elm.Resistor().at((x, oy)).right().length(2.2).label(t, color=col or None)
            d += e.color(col) if col else e
            x += 2.2
        else:
            if x == ox:
                wire(d, [(x, oy), (x + 0.6, oy)])
                x += 0.6
            e = elm.Resistor().at((x, oy)).down().length(h).label(t, loc="top" if kind == "P" else "bottom", color=col or None)
            d += e.color(col) if col else e
    wire(d, [(ox, oy - h), (x, oy - h)])
    return x


def c2_ladder_fold():
    d = D()
    ladder_row(d, 0, 0, [("s", "2 Ω", None), ("p", "3 Ω", None), ("s", "1 Ω", ORANGE), ("p", "6 Ω", ORANGE)])
    lab(d, (2.2, -3.1), "(a) far end: 1 Ω and 6 Ω are in series")
    ladder_row(d, 8.4, 0, [("s", "2 Ω", None), ("p", "3 Ω", ORANGE)])
    # (b) 2, 3 shunt, then 7 shunt next to it
    wire(d, [(10.6, 0), (12.4, 0)])
    wire(d, [(10.6, -2.4), (12.4, -2.4)])
    d += elm.Resistor().at((12.4, 0)).down().length(2.4).label("1 + 6 = 7 Ω", loc="bottom", color=ORANGE).color(ORANGE)
    lab(d, (10.6, -3.1), "(b) 3 Ω and 7 Ω are now in parallel")
    ladder_row(d, 0, -4.6, [("s", "2 Ω", None), ("p", "3 || 7 = 2.1 Ω", GREEN)])
    lab(d, (1.6, -7.7), "(c) 2 Ω in series with 2.1 Ω")
    d += elm.Dot(open=True).at((8.4, -4.6))
    d += elm.Resistor().at((8.4, -4.6)).down().length(2.4).label("Rin = 4.1 Ω", loc="bottom", color=GREEN).color(GREEN)
    d += elm.Dot(open=True)
    lab(d, (9.4, -7.7), "(d) the whole ladder")
    save("c2-ladder-fold", d)


def c2_ladder_backward():
    d = D()
    h = 2.8
    d += elm.Dot(open=True).at((0, 0))
    d += elm.Dot(open=True).at((0, -h))
    d += elm.Resistor().at((0, 0)).right().length(3.4).label("1 Ω")
    d += elm.Dot()
    d += elm.Resistor().at((3.4, 0)).down().length(h).label("1 Ω", loc="bottom")
    d += elm.Resistor().at((3.4, 0)).right().length(3.4).label("1 Ω")
    d += elm.Resistor().at((6.8, 0)).down().length(h).label("1 Ω", loc="bottom", color=ORANGE).color(ORANGE)
    wire(d, [(0, -h), (6.8, -h)])
    d += elm.Dot().at((3.4, -h))
    lab(d, (1.7, -0.55), "3 A, drop 3 V", BLUE)
    lab(d, (5.1, -0.55), "1 A, drop 1 V", BLUE)
    lab(d, (3.4, 0.45), "2 V", PURPLE)
    lab(d, (2.75, -1.6), "2 A", BLUE)
    lab(d, (6.8, 0.45), "1 V", ORANGE)
    lab(d, (8.6, -1.1), "assume", ORANGE)
    lab(d, (8.6, -1.6), "1 V, 1 A", ORANGE)
    lab(d, (-0.9, -1.4), "5 V", RED)
    lab(d, (14.4, -0.6), "assumed 1 V at the end gives 5 V at the input")
    lab(d, (14.4, -1.2), "real input 13 V: scale everything by 13/5")
    lab(d, (14.4, -2.0), "output = 1 × 13/5 = 2.6 V", GREEN)
    save("c2-ladder-backward", d)


def c2_infinite_self():
    d = D()
    ladder_row(d, 0, 0, [("s", "Rs", None), ("P", "Rp", None), ("s", "Rs", PURPLE), ("p", "Rp", PURPLE),
                         ("s", "Rs", PURPLE), ("p", "Rp", PURPLE)])
    lab(d, (7.9, -1.2), "· · ·", PURPLE)
    for p, q in (((2.6, 1.0), (8.8, 1.0)), ((8.8, 1.0), (8.8, -3.1)), ((8.8, -3.1), (2.6, -3.1)), ((2.6, -3.1), (2.6, 1.0))):
        d += elm.Line().endpoints(p, q).color(PURPLE).linestyle("--")
    lab(d, (5.5, 1.5), "everything in the box is again the whole ladder: R", PURPLE)
    lab(d, (-0.9, -1.2), "R →")
    ox = 12.0
    ladder_row(d, ox, 0, [("s", "Rs", None), ("p", "Rp", None)])
    wire(d, [(ox + 2.2, 0), (ox + 4.0, 0)])
    wire(d, [(ox + 2.2, -2.4), (ox + 4.0, -2.4)])
    d += elm.Dot().at((ox + 2.2, 0))
    d += elm.Dot().at((ox + 2.2, -2.4))
    d += elm.Resistor().at((ox + 4.0, 0)).down().length(2.4).label("R", loc="bottom", color=PURPLE).color(PURPLE)
    lab(d, (ox + 2.0, -3.2), "R = Rs + (Rp || R)", GREEN)
    save("c2-infinite-self", d)


def c2_summary_flow():
    W = 640
    p = []
    steps = [
        ("1. Name every node", "plain wire = one node; a dot joins, a hump does not", BLUE),
        ("2. Delete idle elements", "shorted (both ends on one node), dangling (one end free)", BLUE),
        ("3. Combine series and parallel", "series: add R; parallel: add G (product over sum for two)", PURPLE),
        ("4. Bridge or symmetry?", "PS = QR or equal-potential points: open or short the middle", GREEN),
        ("5. Still stuck? Star–delta", "Δ→Y: product of sides at the node ÷ sum; Y→Δ: sum of products ÷ opposite arm", ORANGE),
        ("6. Repeating chain? Ladder", "finite: fold from the far end; infinite: R = Rs + Rp || R", RED),
    ]
    y = 20
    for k, (t, s, c) in enumerate(steps):
        p.append(rbox(20, y, W - 20, y + 50, c, fill=c, op=0.10, r=8))
        p.append(note(36, y + 17, t, 13, anchor="start", color=c, weight="bold"))
        p.append(note(36, y + 36, s, 12, anchor="start"))
        if k < len(steps) - 1:
            p.append(vec(W / 2, y + 50, W / 2, y + 66, CC, 1.6, head=7))
        y += 68
    p.append(note(W / 2, y + 6, "Sources inside? Turn E-with-series-R into E/R-with-parallel-R (or use Millman), then go on.", 12, color=GRAY))
    save_raw("c2-summary-flow", fsvg(W, y + 22, *p))


# ---------------- question figures ----------------

def gate2004_32():
    d = D()
    d += (s := elm.SourceI().up().label("1 A", loc="bottom"))
    d += elm.Resistor().right().label("10 Ω")
    d += (n := elm.Dot())
    d += elm.Resistor().down().label("6 Ω", loc="bottom")
    d += elm.Line().left().tox(s.start)
    d += elm.Resistor().at(n.center).right().label("6 Ω")
    d += (p := elm.Dot().label("P", loc="top"))
    d += elm.Line().right().length(1.4)
    d += elm.SourceV().down().reverse().label("E", loc="bottom")
    d += elm.Line().left().tox(n.center)
    d += elm.Label().at((p.center[0] + 0.7, p.center[1] + 0.45)).label("← 2 A")
    save("q-gate2004-32", d)


def gate2004_33():
    d = D()
    tri(d, (2.6, 4.5), (5.2, 0), (0, 0), "Rc", "Ra", "Rb")
    star(d, (10.6, 1.6), [(10.6, 4.6), (13.2, 0), (8.0, 0)], ["R1", "R2", "R3"])
    save("q-gate2004-33", d)


def gate2004_35():
    d = D()
    d += (v := elm.SourceV().up().label("100 V", loc="bottom"))
    d += elm.Resistor().right().label("10 Ω")
    d += (n := elm.Dot())
    d += elm.Resistor().down().label("10 Ω", loc="bottom")
    d += elm.Line().left().tox(v.start)
    d += elm.Line().at(n.center).right().length(2.4)
    d += elm.Resistor().down().label("R", loc="bottom")
    d += elm.Line().left().tox(n.center)
    d += elm.Label().at((n.center[0] + 1.2, n.center[1] + 0.45)).label("2 A →")
    save("q-gate2004-35", d)


def gate2005_1():
    d = D()
    d += (v := elm.SourceV().up().label("100 V", loc="bottom"))
    d += elm.Resistor().right().label("R")
    d += (n := elm.Dot())
    d += elm.Resistor().down().label("10 Ω", loc="bottom")
    d += elm.Line().left().tox(v.start)
    d += elm.Line().at(n.center).right().length(2.2)
    d += elm.Resistor().down().label("10 Ω", loc="bottom")
    d += elm.Line().left().length(2.2)
    d += elm.Label().at((v.end[0] + 0.6, v.end[1] + 0.45)).label("8 A →")
    save("q-gate2005-1", d)


def gate2009_7():
    d = D()
    A, C, B, Dn = bridge(d, ("1 kΩ", "1 kΩ", "1 kΩ", "1 kΩ"), "2 kΩ")
    d += elm.Line().at(A).left().length(1.0)
    d += elm.Line().down().toy(Dn[1] - 1.4)
    d += elm.SourceV().right().tox(B[0] + 1.0).label("6 V", loc="top")
    d += elm.Line().up().toy(B[1])
    d += elm.Line().left().tox(B[0])
    save("q-gate2009-7", d)


def gate2010_33():
    d = D()
    d += (s := elm.SourceI().up().label("2 A", loc="bottom"))
    d += elm.Resistor().right().label("1 Ω")
    d += (n := elm.Dot())
    d += elm.Resistor().down().label("12 Ω", loc="bottom")
    d += elm.Line().left().tox(s.start)
    d += elm.Resistor().at(n.center).right().label("R")
    d += elm.Line().right().length(0.8)
    d += elm.SourceV().down().reverse().label("6 V", loc="bottom")
    d += elm.Line().left().tox(n.center)
    d += elm.Label().at((n.center[0] - 0.6, n.center[1] - 1.3)).label("1 A ↓")
    save("q-gate2010-33", d)


def gate2012_28():
    d = D()
    TL, A, Bn, TR = (0, 3), (3.4, 3), (7.6, 3), (11, 3)
    BL, C, Dd, BR = (0, 0), (3.4, 0), (7.6, 0), (11, 0)
    d += elm.Resistor().endpoints(TL, A).label("R")
    d += elm.Resistor().endpoints(TL, BL).label("R", loc="bottom")
    d += elm.Resistor().endpoints(BL, A).label("R")
    d += elm.Resistor().endpoints(A, C).label("R", loc="bottom")
    d += elm.SourceV().endpoints(C, BL).label("5 V", loc="bottom")
    d += elm.Resistor().endpoints(A, Bn).label("2 Ω")
    d += elm.Resistor().endpoints(Bn, TR).label("R")
    d += elm.Resistor().endpoints(Bn, Dd).label("R")
    d += elm.Resistor().endpoints(TR, Dd).label("R", loc="bottom")
    d += elm.SourceV().endpoints(TR, BR).label("10 V", loc="bottom")
    d += elm.Resistor().endpoints(Dd, BR).label("R", loc="bottom")
    # 1 ohm in parallel with a 2 A source between C and D (arrow from C to D)
    d += elm.Line().endpoints(C, (4.2, 0))
    d += elm.Line().endpoints((6.8, 0), Dd)
    d += elm.SourceI().endpoints((4.2, 0), (6.8, 0)).label("2 A", loc="bottom")
    d += elm.Line().endpoints((4.2, 0), (4.2, 1.1))
    d += elm.Resistor().endpoints((4.2, 1.1), (6.8, 1.1)).label("1 Ω")
    d += elm.Line().endpoints((6.8, 1.1), (6.8, 0))
    for p, n, loc in ((A, "VA", "top"), (Bn, "VB", "top"), (C, "VC", "bottom"), (Dd, "VD", "bottom")):
        d += elm.Dot().at(p).label(n, loc=loc, ofst=0.35)
    save("q-gate2012-28", d)


def gate2013_19():
    d = D()
    # delta drawn as a pi: Rb (left shunt), Ra (top series), Rc (right shunt)
    d += elm.Dot(open=True).at((0, 2.6))
    d += elm.Line().right().length(0.8)
    d += (t1 := elm.Dot())
    d += elm.Resistor().right().label("Ra")
    d += (t2 := elm.Dot())
    d += elm.Line().right().length(0.8)
    d += elm.Dot(open=True)
    d += elm.Resistor().at(t1.center).down().label("Rb", loc="bottom")
    d += elm.Resistor().at(t2.center).down().label("Rc", loc="bottom")
    d += elm.Line().at((0, 0)).right().length(5.0)
    d += elm.Dot(open=True).at((0, 0))
    d += elm.Dot(open=True).at((5.0, 0))
    # star drawn as a T
    x = 8.0
    d += elm.Dot(open=True).at((x, 2.6))
    d += elm.Resistor().right().length(2.4).label("RC")
    d += (m := elm.Dot())
    d += elm.Resistor().right().length(2.4).label("RB")
    d += elm.Dot(open=True)
    d += elm.Resistor().at(m.center).down().label("RA", loc="bottom")
    d += elm.Line().at((x, 0)).right().length(4.8)
    d += elm.Dot(open=True).at((x, 0))
    d += elm.Dot(open=True).at((x + 4.8, 0))
    save("q-gate2013-19", d)


def gate2014_s3_30():
    d = D()
    d += (v := elm.SourceV().up().label("1 V", loc="bottom"))
    d += (tl := elm.Dot())
    d += elm.Resistor().right().label("1 Ω")
    d += (m := elm.Dot())
    d += elm.Resistor().right().label("1 Ω")
    d += (tr := elm.Dot())
    d += elm.Resistor().down().label("1 Ω", loc="bottom")
    d += elm.Line().left().tox(v.start)
    d += elm.SourceI().at((m.center[0], v.start[1])).up().label("2 A", loc="bottom")
    d += elm.Line().at(tl.center).up().length(1.4)
    d += elm.SourceV().right().reverse().tox(tr.center).label("1 V")
    d += elm.Line().down().toy(tr.center[1])
    save("q-gate2014-s3-30", d)


def gate2015_s2_29():
    d = D()
    TL, TR, BL, BR = (0, 3.2), (4.4, 3.2), (0, 0), (4.4, 0)
    d += elm.SourceV().endpoints(BL, TL).label("5 V", loc="bottom")
    d += elm.Resistor().endpoints(TL, TR).label("1 Ω")
    d += elm.Resistor().endpoints(BL, BR).label("1 Ω", loc="top")
    diag(d, TL, BR, "1 Ω", near_start=True)
    diag(d, BL, TR, "1 Ω", near_start=False, loc="bottom")
    d += elm.Line().endpoints(TR, (5.6, 3.2))
    d += elm.Resistor().endpoints((5.6, 3.2), (5.6, 0)).label("2 Ω", loc="bottom")
    d += elm.Line().endpoints((5.6, 0), BR)
    d += elm.Label().at((6.3, 2.6)).label("i ↓")
    for p in (TL, TR, BL, BR):
        d += elm.Dot().at(p)
    d += elm.Label().at((2.6, -1.0)).label("Diagonals cross without joining.")
    save("q-gate2015-s2-29", d)


def gate2016_s1_15():
    d = D()
    ladder(d, (0, 0), "2 Ω", "1 Ω", arrow="RA →")
    ladder(d, (0, -4.6), "2 Ω", "1 Ω", first_shunt="1 Ω", arrow="RB →")
    save("q-gate2016-s1-15", d)


def gate2016_s1_17():
    d = D()
    d += elm.Line().right().length(1.0)
    d += (l := elm.Dot())
    d += elm.Line().up().length(1.0)
    d += elm.Resistor().right().length(2.6).label("4 Ω")
    d += elm.Resistor().right().length(2.6).label("6 Ω")
    d += elm.Line().down().length(1.0)
    d += (r := elm.Dot())
    d += elm.Line().right().length(1.0)
    d += elm.Line().at(l.center).down().length(1.0)
    d += elm.Resistor().right().length(5.2).label("5 Ω", loc="top")
    d += elm.Line().up().length(1.0)
    save("q-gate2016-s1-17", d)


def gate2017_s1_19():
    d = D()
    A0, P, Q, T = (0, 4), (2.6, 4), (6.2, 4), (9.6, 4)
    B0, S1, S2, S3 = (0, 0), (2.6, 0), (6.2, 0), (9.6, 0)
    d += elm.Resistor().endpoints(A0, P).label("1 Ω")
    d += elm.Resistor().endpoints(P, Q).label("2 Ω")
    d += elm.Resistor().endpoints(Q, T).label("1 Ω")
    d += elm.Resistor().endpoints(T, S3).label("1 Ω", loc="bottom")
    d += elm.Resistor().endpoints(B0, S1).label("0.8 Ω", loc="top")
    d += elm.Line().endpoints(S1, S3)
    d += elm.Resistor().endpoints(P, S1).label("3 Ω", loc="bottom")
    d += elm.Resistor().endpoints(Q, S2).label("6 Ω", loc="bottom")
    diag(d, P, S2, "6 Ω", near_start=True)
    diag(d, S1, Q, "3 Ω", near_start=False, loc="bottom")
    d += elm.Dot(open=True).at(A0).label("A", loc="left")
    d += elm.Dot(open=True).at(B0).label("B", loc="left")
    for p in (P, Q, S1, S2):
        d += elm.Dot().at(p)
    d += elm.Label().at((4.8, -1.0)).label("Diagonals cross without joining.")
    save("q-gate2017-s1-19", d)


def gate2019_42():
    d = D()
    xs = [0, 2.6, 5.2, 7.8, 10.4]
    parts = [("50 Ω", "200 V"), ("40 Ω", "160 V"), ("25 Ω", "100 V"), ("20 Ω", "80 V"), ("20 Ω", None)]
    for x, (r, v) in zip(xs, parts):
        if v:
            d += elm.Resistor().at((x, 5.2)).down().length(2.6).label(r, loc="bottom")
            src = elm.SourceV().at((x, 2.6)).down().length(2.6)
            # as printed: 200 V and 160 V have + at the top, 100 V and 80 V have + at the bottom
            d += (src.reverse() if v in ("200 V", "160 V") else src).label(v, loc="bottom")
        else:
            d += elm.Resistor().at((x, 5.2)).down().length(5.2).label(r, loc="bottom")
    d += elm.Line().at((0, 5.2)).right().tox(10.4)
    d += elm.Line().at((0, 0)).right().tox(10.4)
    d += elm.Label().at((11.1, 4.4)).label("I ↓")
    save("q-gate2019-42", d)


def ese2017_41():
    d = D()
    d += (v1 := elm.SourceV().up().label("8 V", loc="bottom"))
    d += elm.Resistor().right().label("12 Ω")
    d += (m := elm.Dot().label("M", loc="top"))
    d += elm.Resistor().right().label("8 Ω")
    d += elm.SourceV().down().reverse().label("2 V", loc="bottom")
    d += elm.Line().left().tox(v1.start)
    d += elm.Resistor().at(m.center).down().label("8 Ω", loc="bottom")
    d += elm.Dot()
    d += elm.Label().at((m.center[0], -0.55)).label("N")
    save("q-ese2017-41", d)


def ese2017_50():
    d = D()
    d += elm.Resistor().right().label("80 Ω")
    d += elm.Resistor().right().label("20 Ω")
    d += elm.Line().down().length(2.0)
    d += elm.Line().left().length(1.3)
    d += elm.SourceV().left().reverse().label("25 V", loc="top")
    d += elm.Line().left().tox(0)
    d += elm.Line().up().toy(0)
    save("q-ese2017-50", d)


def ese2017_60():
    d = D()
    d += (s := elm.SourceI().up().label("5 A", loc="bottom"))
    d += elm.Line().right().length(1.6)
    d += (n1 := elm.Dot())
    d += elm.Resistor().down().label("4 Ω", loc="bottom")
    d += elm.Line().left().tox(s.start)
    d += elm.Resistor().at(n1.center).right().label("5 Ω")
    d += (n2 := elm.Dot())
    d += elm.Resistor().down().label("6 Ω", loc="bottom")
    d += elm.Line().left().tox(n1.center)
    d += elm.Line().at(n2.center).right().length(1.6)
    d += elm.SourceI().down().reverse().label("10 A", loc="bottom")
    d += elm.Line().left().length(1.6)
    save("q-ese2017-60", d)


def ese2018_17():
    d = D()
    d += (v := elm.SourceV().up().label("100 V", loc="bottom"))
    d += elm.Resistor().right().label("12 Ω")
    d += (n := elm.Dot())
    d += elm.Resistor().down().label("14 Ω", loc="bottom")
    d += elm.Line().left().tox(v.start)
    d += elm.Line().at(n.center).right().length(2.4)
    d += elm.Resistor().down().label("R", loc="bottom")
    d += elm.Line().left().tox(n.center)
    d += elm.Label().at((n.center[0] - 0.7, n.center[1] - 0.45)).label("Is →")
    d += elm.Label().at((n.center[0] + 1.2, n.center[1] + 0.45)).label("I = 4 A →")
    save("q-ese2018-17", d)


def ese2018_26():
    d = D()
    d += (v := elm.SourceV().up().label("15 V", loc="bottom"))
    d += elm.Resistor().right().label("4 Ω")
    d += (n1 := elm.Dot())
    d += elm.Resistor().down().label("2 Ω", loc="bottom")
    d += elm.Line().left().tox(v.start)
    d += elm.Line().at(n1.center).right().length(2.2)
    d += (n2 := elm.Dot())
    d += elm.SourceI().down().reverse().label("6 A", loc="bottom")
    d += elm.Line().left().tox(n1.center)
    d += elm.Resistor().at(n2.center).right().label("3 Ω")
    d += elm.Resistor().down().label("5 Ω", loc="bottom")
    d += elm.Line().left().tox(n2.center)
    save("q-ese2018-26", d)


def ese2018_30():
    d = D()
    d += (v := elm.SourceV().up().label("2 V", loc="bottom"))
    d += elm.Resistor().right().label("2 Ω")
    d += (n := elm.Dot())
    d += elm.Resistor().down().length(1.0).label("2 Ω", loc="bottom")
    d += elm.SourceV().down().length(1.6).reverse().label("3 V", loc="bottom")
    d += elm.Line().left().tox(v.start)
    d += elm.Line().at(n.center).right().length(2.2)
    d += (n2 := elm.Dot())
    d += elm.Resistor().down().label("1 Ω", loc="bottom")
    d += elm.Line().left().tox(n.center)
    d += elm.Line().at(n2.center).right().length(2.2)
    d += elm.SourceI().down().reverse().label("2 A", loc="bottom")
    d += elm.Line().left().length(2.2)
    save("q-ese2018-30", d)


def ese2022_40():
    d = D()
    xs = [0, 3.0, 6.0, 9.0, 12.0]
    d += elm.SourceI().at((0, 0)).up().label("2.5 A", loc="top")
    d += elm.Resistor().at((3.0, 2.6)).down().label(("+", "v", "−"), loc="bottom").label("5 Ω", loc="top")
    d += elm.SourceI().at((6.0, 2.6)).down().label("2.5 A", loc="bottom")
    d += elm.Resistor().at((9.0, 2.6)).down().label("5 Ω", loc="bottom")
    d += elm.SourceI().at((12.0, 2.6)).down().label("5 A", loc="bottom")
    d += elm.Line().at((0, 2.6)).right().tox(xs[-1])
    d += elm.Line().at((0, 0)).right().tox(xs[-1])
    save("q-ese2022-40", d)


def ese2024_51():
    d = D()
    h = 2.6
    L, T, Rt, Bt = (0, 0), (h, h), (2 * h, 0), (h, -h)
    d += elm.Resistor().endpoints(L, T).label("10 Ω")
    d += elm.Resistor().endpoints(T, Rt).label("30 Ω")
    d += elm.Resistor().endpoints(L, Bt).label("20 Ω", loc="bottom")
    d += elm.Resistor().endpoints(Bt, Rt).label("40 Ω", loc="bottom")
    d += elm.Dot(open=True).at((h - 0.6, 0)).label("A", loc="bottom", ofst=0.3)
    d += elm.Line().endpoints(L, (h - 0.6, 0))
    d += elm.Dot(open=True).at((h + 0.6, 0)).label("B", loc="bottom", ofst=0.3)
    d += elm.Line().endpoints((h + 0.6, 0), Rt)
    d += elm.Line().endpoints(T, (h, h + 0.9))
    d += elm.Line().endpoints((h, h + 0.9), (-2.4, h + 0.9))
    d += elm.SourceV().endpoints((-2.4, -h - 0.9), (-2.4, h + 0.9)).label("10 V", loc="top")
    d += elm.Line().endpoints((-2.4, -h - 0.9), (h, -h - 0.9))
    d += elm.Line().endpoints((h, -h - 0.9), Bt)
    save("q-ese2024-51", d)


def ese2024_52():
    d = D()
    A, C, Dd, B = (0, 0), (2.6, 0), (6.2, 0), (9.4, 0)
    d += elm.Resistor().endpoints((0.6, 0), C).label("10 Ω")
    d += elm.Line().endpoints(A, (0.6, 0))
    d += elm.Resistor().endpoints(C, Dd).label("10 Ω")
    d += elm.Resistor().endpoints(Dd, (8.6, 0)).label("10 Ω")
    d += elm.Line().endpoints((8.6, 0), B)
    d += elm.Line().endpoints((0.6, 0), (0.6, 1.4))
    d += elm.Resistor().endpoints((0.6, 1.4), (6.2, 1.4)).label("10 Ω")
    d += elm.Line().endpoints((6.2, 1.4), Dd)
    d += elm.Line().endpoints(C, (2.6, -1.4))
    d += elm.Resistor().endpoints((2.6, -1.4), (8.6, -1.4)).label("10 Ω", loc="top")
    d += elm.Line().endpoints((8.6, -1.4), (8.6, 0))
    d += elm.Dot(open=True).at(A).label("A", loc="left")
    d += elm.Dot(open=True).at(B).label("B", loc="right")
    d += elm.Dot().at(C).label("C", loc="top")
    d += elm.Dot().at(Dd).label("D", loc="right", ofst=0.15)
    d += elm.Dot().at((0.6, 0))
    d += elm.Dot().at((8.6, 0))
    save("q-ese2024-52", d)


def ese2026_102():
    d = D()
    d += (v1 := elm.SourceV().up().label("12 V", loc="bottom"))
    d += elm.Resistor().right().label("4 Ω")
    d += elm.SourceControlledV().right().reverse().label("2Vo")
    d += elm.SourceV().down().label("4 V", loc="bottom")
    d += elm.Resistor().left().tox(v1.start).label(("−", "Vo", "+"), loc="bottom", ofst=0.35).label("6 Ω", loc="top")
    d += elm.Label().at((v1.end[0] + 0.5, v1.end[1] - 0.5)).label("i →")
    save("q-ese2026-102", d)


def apdcl2023_37():
    d = D()
    A, C, B, Dn = (0, 0), (2.6, 2.6), (5.2, 0), (2.6, -2.6)
    for p, q_ in ((A, C), (C, B), (A, Dn), (Dn, B), (C, Dn)):
        d += elm.Resistor().endpoints(p, q_)
    d += elm.Line().endpoints((-1.2, 0), A)
    d += elm.Line().endpoints(B, (6.4, 0))
    d += elm.Dot(open=True).at((-1.2, 0)).label("A", loc="left")
    d += elm.Dot(open=True).at((6.4, 0)).label("B", loc="right")
    d += elm.Label().at((2.6, -3.5)).label("(every resistor 10 Ω)")
    save("q-apdcl2023-37", d)


def apdcl2023_42():
    d = D()
    d += (s := elm.SourceI().up().label("5 A", loc="bottom"))
    d += elm.Line().right().length(2.0)
    d += (n := elm.Dot())
    d += elm.Resistor().down().length(1.0).label("5 Ω", loc="bottom")
    d += elm.SourceV().down().length(1.6).reverse().label("5 V", loc="bottom")
    d += elm.Line().left().tox(s.start)
    d += elm.Line().at(n.center).right().length(2.4)
    d += elm.SourceV().down().reverse().label("8 V", loc="bottom")
    d += elm.Line().left().length(2.4)
    d += elm.Label().at((n.center[0] + 3.4, n.center[1] - 0.6)).label("I ↑")
    save("q-apdcl2023-42", d)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if callable(fn) and (name.startswith(("c2_", "gate", "ese", "apdcl"))) and (not ONLY or name in ONLY):
            fn()
            print("ok", name)
