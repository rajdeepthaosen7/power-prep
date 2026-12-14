"""Concept figures for Electric Circuits Ch 3 (node and mesh).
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


def fig_graph():
    o = []
    # left: circuit-like graph, right: tree + links
    def g(ox, tree_only):
        P = {"1": (ox + 40, 60), "2": (ox + 160, 60), "3": (ox + 280, 60), "0": (ox + 160, 200)}
        edges = [("1", "2", True), ("2", "3", True), ("2", "0", True), ("1", "0", False), ("3", "0", False), ("1", "3", False)]
        for a, b, tw in edges:
            (x1, y1), (x2, y2) = P[a], P[b]
            if a == "1" and b == "3":
                o.append(f'<path d="M{x1},{y1} Q{(x1 + x2) / 2},{y1 - 70} {x2},{y2}" {L if (tw or not tree_only) else DASH}/>' if not tree_only else
                         f'<path d="M{x1},{y1} Q{(x1 + x2) / 2},{y1 - 70} {x2},{y2}" stroke="{RED}" fill="none" stroke-width="1.6" stroke-dasharray="6 4"/>')
                continue
            if tree_only:
                o.append(line(x1, y1, x2, y2, f'stroke="{BLUE}" stroke-width="3"' if tw else f'stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"'))
            else:
                o.append(line(x1, y1, x2, y2))
        for k, (x, y) in P.items():
            o.append(circle(x, y, 5, 'fill="currentColor" stroke="none"'))
            o.append(ctext(x + (0 if k in "20" else (-14 if k == "1" else 14)), y + (18 if k == "0" else (-14 if k == "2" else 0)), k, "currentColor", 12, italic=False))
    g(20, False); g(360, True)
    o.append(ctext(180, 245, "graph: N = 4 nodes, B = 6 branches", "currentColor", 12, italic=False))
    o.append(ctext(520, 245, "tree (blue, N − 1 = 3 twigs)", BLUE, 12, italic=False))
    o.append(ctext(520, 263, "links (red dashed, B − N + 1 = 3)", RED, 12, italic=False))
    o.append(ctext(350, 290, "each link closes one loop → 3 independent KVL equations; N − 1 = 3 KCL equations", "currentColor", 12, italic=False))
    write("ec3-graph", svg(700, 305, "\n".join(o)))



# ---------------------------------------------------------------- lesson 1: graph figures (hand SVG)
GRAY = "#8a8a8a"
TEAL = "#0e9f9a"
# the bridge graph used through lesson 1: node 0 is the reference (bottom)
K4_POS = {1: (0.0, 0.0), 2: (1.0, 0.0), 3: (2.0, 0.0), 0: (1.0, 1.1)}
K4_BR = {1: (1, 2), 2: (2, 3), 3: (2, 0), 4: (1, 0), 5: (3, 0), 6: (1, 3)}
ARC_C = (1.0, -0.65)  # control point of the curved branch b6
K4_BLAB = {1: (0.42, 0.14), 2: (1.58, 0.14), 3: (1.12, 0.62), 4: (0.33, 0.66), 5: (1.67, 0.66), 6: (1.0, -0.47)}
K4_NLAB = {1: (-17, 0), 2: (-12, -14), 3: (17, 0), 0: (0, 19)}  # pixel offsets from the node


def _arrowhead(x, y, ang, color, size=9):
    bx, by = x - size * math.cos(ang), y - size * math.sin(ang)
    px, py = -math.sin(ang) * size * 0.45, math.cos(ang) * size * 0.45
    return (f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" '
            f'fill="{color}"/>')


def k4(ox, oy, s, style=None, arrows=False, blabels=False, nlabels=True, nsize=12, bsize=11):
    """Draw the 4-node, 6-branch graph. style[b] = (color, width, dash) or None to hide."""
    o = []
    style = style or {}
    P = {k: (ox + s * x, oy + s * y) for k, (x, y) in K4_POS.items()}
    for b, (a, c) in K4_BR.items():
        st = style.get(b, ("currentColor", 1.6, False))
        if st is None:
            continue
        col, w, dash = st
        da = ' stroke-dasharray="6 4"' if dash else ""
        (x1, y1), (x2, y2) = P[a], P[c]
        if b == 6:
            cx, cy = ox + s * ARC_C[0], oy + s * ARC_C[1]
            o.append(f'<path d="M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}" stroke="{col}" fill="none" '
                     f'stroke-width="{w}"{da}/>')
            mx, my, ang = ox + s * 1.0, oy + s * (ARC_C[1] / 2), 0.0
        else:
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" '
                     f'stroke-width="{w}"{da}/>')
            mx, my, ang = (x1 + x2) / 2, (y1 + y2) / 2, math.atan2(y2 - y1, x2 - x1)
        if arrows:
            o.append(_arrowhead(mx + 5 * math.cos(ang), my + 5 * math.sin(ang), ang, col))
        if blabels:
            lx, ly = K4_BLAB[b]
            o.append(ctext(ox + s * lx, oy + s * ly, f"b{b}", col if col != GRAY else "currentColor", bsize, italic=False))
    for k, (x, y) in P.items():
        o.append(circle(x, y, 4.5, 'fill="currentColor" stroke="none"'))
        if nlabels:
            lx, ly = K4_NLAB[k]
            o.append(ctext(x + lx, y + ly, str(k), "currentColor", nsize, italic=False, weight="bold"))
    return o


def multiline(x, y, rows, color="currentColor", size=12, gap=16):
    return [ctext(x, y + i * gap, r, color, size, italic=False) for i, r in enumerate(rows)]


def fig_tree_test():
    o = []
    T = (BLUE, 3.2, False)
    F = (GRAY, 1.2, True)
    panels = [
        ("(a) a tree", BLUE, {1: T, 2: T, 3: T}, ["touches all 4 nodes", "no closed loop: 3 twigs"]),
        ("(b) also a tree", BLUE, {4: T, 3: T, 2: T}, ["a different shape,", "still 3 twigs"]),
        ("(c) not a tree", RED, {1: (RED, 3.2, False), 3: (RED, 3.2, False), 4: (RED, 3.2, False)},
         ["1-2-0 is a closed loop,", "and node 3 is left out"]),
        ("(d) not a tree", RED, {1: (RED, 3.2, False), 5: (RED, 3.2, False)},
         ["two separate pieces:", "not connected"]),
    ]
    s, w = 72, 200
    for i, (title, col, chosen, rows) in enumerate(panels):
        ox = 30 + i * w
        st = {b: chosen.get(b, F) for b in K4_BR}
        o += k4(ox, 70, s, st, nsize=11)
        o.append(ctext(ox + s, 18, title, col, 13, italic=False, weight="bold"))
        o += multiline(ox + s, 190, rows, "currentColor", 11, 15)
    o.append(ctext(400, 238, "thick lines = the branches chosen;  grey dashed = branches left out", "currentColor", 12, italic=False))
    write("ec3-tree-test", svg(800, 252, "\n".join(o)))


def fig_tree_grow():
    o = []
    s, w = 72, 200
    T = (BLUE, 3.2, False)
    F = (GRAY, 1.0, True)
    steps = [
        ({}, {2}, ["start at node 2", "1 node, 0 twigs"]),
        ({1: T}, {1, 2}, ["add b1: brings node 1", "2 nodes, 1 twig"]),
        ({1: T, 2: T}, {1, 2, 3}, ["add b2: brings node 3", "3 nodes, 2 twigs"]),
        ({1: T, 2: T, 3: T}, {0, 1, 2, 3}, ["add b3: brings node 0", "4 nodes, 3 twigs"]),
    ]
    for i, (chosen, reached, rows) in enumerate(steps):
        ox = 30 + i * w
        st = {b: chosen.get(b, F) for b in K4_BR}
        o += k4(ox, 70, s, st, blabels=True, nsize=11, bsize=10)
        for k in reached:
            x, y = K4_POS[k]
            o.append(circle(ox + s * x, 70 + s * y, 9, f'stroke="{GREEN}" fill="none" stroke-width="2"'))
        o.append(ctext(ox + s, 18, f"step {i + 1}", "currentColor", 13, italic=False, weight="bold"))
        o += multiline(ox + s, 190, rows, "currentColor", 11, 15)
        if i < 3:
            o.append(vec(ox + 2 * s + 26, 110, ox + w - 6, 110, GREEN, 1.8, head=8))
    o.append(ctext(400, 238, "every twig brings exactly one new node (green ring), so N nodes need N − 1 twigs",
                   GREEN, 12, italic=False))
    write("ec3-tree-grow", svg(800, 252, "\n".join(o)))


TREE2 = (2, 3, 4)   # twigs of the tree used for the matrices
LINKS2 = (1, 5, 6)


def fig_oriented():
    o = []
    s = 130
    st = {b: ((BLUE, 3.2, False) if b in TREE2 else (RED, 1.8, True)) for b in K4_BR}
    o += k4(70, 95, s, st, arrows=True, blabels=True, nsize=14, bsize=13)
    o += multiline(500, 60, ["Directions (the arrow on each branch):"], "currentColor", 13)
    rows = ["b1: 1 → 2", "b2: 2 → 3", "b3: 2 → 0", "b4: 1 → 0", "b5: 3 → 0", "b6: 1 → 3"]
    for i, r in enumerate(rows):
        b = i + 1
        o.append(ctext(470 + (i // 3) * 95, 90 + (i % 3) * 20, r, BLUE if b in TREE2 else RED, 13, italic=False))
    o += multiline(510, 175, ["tree T2: twigs b2, b3, b4 (blue)", "links: b1, b5, b6 (red dashed)",
                              "node 0 = reference"], "currentColor", 12, 17)
    write("ec3-oriented", svg(680, 285, "\n".join(o)))


def fig_tiesets():
    o = []
    s, w = 95, 250
    loops = [
        (1, (1, 3, 4), ["loop of link b1:", "b1, then b3, then b4", "row: +1 0 +1 −1 0 0"]),
        (5, (5, 3, 2), ["loop of link b5:", "b5, then b3, then b2", "row: 0 +1 −1 0 +1 0"]),
        (6, (6, 2, 3, 4), ["loop of link b6:", "b6, b2, b3, b4", "row: 0 −1 +1 −1 0 +1"]),
    ]
    for i, (link, members, rows) in enumerate(loops):
        ox = 35 + i * w
        st = {}
        for b in K4_BR:
            if b == link:
                st[b] = (RED, 3.2, False)
            elif b in members:
                st[b] = (BLUE, 3.2, False)
            else:
                st[b] = (GRAY, 1.0, True)
        o += k4(ox, 85, s, st, arrows=True, blabels=True, nsize=11, bsize=11)
        o += multiline(ox + s, 232, rows, "currentColor", 12, 16)
        o[-3] = ctext(ox + s, 232, rows[0], RED, 12, italic=False, weight="bold")
    o.append(ctext(375, 295, "each loop = one link (red) + the tree path that joins its two ends (blue); "
                   "the loop runs the way the link points", "currentColor", 12, italic=False))
    write("ec3-tiesets", svg(760, 310, "\n".join(o)))


def fig_cutsets():
    o = []
    s, w = 95, 250
    cuts = [
        (2, (2, 5, 6), "c3", ["cut of twig b2:", "b2, b5, b6", "row: 0 +1 0 0 −1 +1"]),
        (3, (3, 1, 5, 6), "c10", ["cut of twig b3:", "b3, b1, b5, b6", "row: −1 0 +1 0 +1 −1"]),
        (4, (4, 1, 6), "c1", ["cut of twig b4:", "b4, b1, b6", "row: +1 0 0 +1 0 +1"]),
    ]
    for i, (twig, members, group, rows) in enumerate(cuts):
        ox = 35 + i * w
        oy = 85
        st = {}
        for b in K4_BR:
            if b == twig:
                st[b] = (BLUE, 3.2, False)
            elif b in members:
                st[b] = (RED, 3.0, False)
            else:
                st[b] = (GRAY, 1.0, True)
        o += k4(ox, oy, s, st, arrows=True, blabels=True, nsize=11, bsize=11)
        if group == "c3":
            o.append(circle(ox + s * 2.0, oy, 0.3 * s, f'stroke="{GREEN}" fill="{GREEN}" fill-opacity="0.08" '
                                                       f'stroke-width="2" stroke-dasharray="5 4"'))
        elif group == "c1":
            o.append(circle(ox, oy, 0.3 * s, f'stroke="{GREEN}" fill="{GREEN}" fill-opacity="0.08" '
                                             f'stroke-width="2" stroke-dasharray="5 4"'))
        else:
            cx, cy = ox + s * 0.5, oy + s * 0.55
            ang = math.degrees(math.atan2(1.1, 1.0))
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{0.88 * s:.1f}" ry="{0.15 * s:.1f}" '
                     f'transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})" stroke="{GREEN}" fill="{GREEN}" '
                     f'fill-opacity="0.08" stroke-width="2" stroke-dasharray="5 4"/>')
        o += multiline(ox + s, 232, rows, "currentColor", 12, 16)
        o[-3] = ctext(ox + s, 232, rows[0], BLUE, 12, italic=False, weight="bold")
    o.append(ctext(375, 295, "remove one twig: the tree falls into two groups (one is circled in green); "
                   "the cut-set is every branch joining the two groups", "currentColor", 12, italic=False))
    write("ec3-cutsets", svg(760, 310, "\n".join(o)))



# ---------------------------------------------------------------- circuits (schemdraw)
def D():
    return schemdraw.Drawing(show=False, unit=2.6)


def save(name, d):
    write(name, drawing_svg(d))


def lab(d, xy, s, color=None, size=None):
    e = elm.Label().at(xy).label(s)
    if color:
        e = e.color(color)
    if size:
        e = e.label(s, fontsize=size)
    d += e
    return e


def fig_circuit_to_graph():
    d = D()
    A, C, B, Dn = (0, 0), (2.6, 2.6), (5.2, 0), (2.6, -2.6)
    d += elm.Resistor().endpoints(A, C).label("R1")
    d += elm.Resistor().endpoints(C, B).label("R2")
    d += elm.Resistor().endpoints(C, Dn).label("R3", loc="bottom")
    d += elm.Resistor().endpoints(A, Dn).label("R4", loc="bottom")
    d += elm.Resistor().endpoints(Dn, B).label("R5", loc="bottom")
    d += elm.Line().at(A).left().length(1.6)
    d += elm.SourceV().up().length(2.6).label("V")
    d += elm.Line().up().toy(4.4)
    d += elm.Line().right().tox(B[0])
    d += elm.Line().down().toy(0)
    for p, n, loc in zip((A, C, B, Dn), ("1", "2", "3", "0"), ("left", "top", "right", "bottom")):
        d += elm.Dot().at(p).label(n if n != "1" else "", loc=loc, ofst=0.25)
    lab(d, (A[0] - 0.15, A[1] + 0.5), "1")
    lab(d, (2.6, -4.0), "circuit: 6 elements, 4 nodes")
    # the graph: same joins, every element replaced by a plain line
    ox = 9.2
    A2, C2, B2, D2 = (ox, 0), (ox + 2.6, 2.6), (ox + 5.2, 0), (ox + 2.6, -2.6)
    segs = [(A2, C2, "b1", (-0.45, 0.35)), (C2, B2, "b2", (0.45, 0.35)), (C2, D2, "b3", (0.4, 0)),
            (A2, D2, "b4", (-0.45, -0.35)), (D2, B2, "b5", (0.45, -0.35))]
    for p, q, name, off in segs:
        d += elm.Line().endpoints(p, q).color(BLUE)
        lab(d, ((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1]), name, BLUE)
    d += elm.Line().at(A2).left().length(1.6).color(BLUE)
    d += elm.Line().up().toy(4.4).color(BLUE)
    d += elm.Line().right().tox(B2[0]).color(BLUE)
    d += elm.Line().down().toy(0).color(BLUE)
    lab(d, (ox + 2.6, 4.8), "b6", BLUE)
    for p, n, loc in zip((A2, C2, B2, D2), ("1", "2", "3", "0"), ("left", "top", "right", "bottom")):
        d += elm.Dot().at(p).label(n if n != "1" else "", loc=loc, ofst=0.25)
    lab(d, (A2[0] - 0.15, A2[1] + 0.5), "1")
    lab(d, (ox + 2.6, -4.0), "graph: B = 6 branches, N = 4 nodes")
    d += elm.Arrow().at((5.9, 0.9)).right().length(1.2).color(GREEN)
    lab(d, (6.5, 1.4), "replace", GREEN)
    save("ec3-circuit-to-graph", d)



def bottom(d, x0, x1, y=0.0):
    d += elm.Line().at((x0, y)).right().tox(x1)


def dashed_box(d, x0, y0, x1, y1, color=ORANGE):
    for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        d += elm.Line().endpoints(p, q).color(color).linestyle("--").linewidth(1.8)


def fig_nodal_steps():
    d = D()
    d += elm.SourceV().at((0, 0)).up().length(3.2).label("10 V")
    d += (r1 := elm.Resistor().right().length(3.6).label("2 Ω"))
    d += elm.Dot()
    d += (r2 := elm.Resistor().down().length(3.2).label("4 Ω", loc="bottom"))
    d += (r3 := elm.Resistor().at((3.6, 3.2)).right().length(3.6).label("4 Ω"))
    d += elm.Dot()
    d += elm.Resistor().down().length(3.2).label("4 Ω", loc="bottom")
    d += elm.Line().at((7.2, 3.2)).right().length(2.4)
    d += elm.SourceI().down().length(3.2).reverse().label("2 A", loc="bottom")
    bottom(d, 0, 9.6)
    d += elm.Ground().at((5.4, 0))
    lab(d, (3.6, 3.75), "V1", BLUE)
    lab(d, (7.2, 3.75), "V2", BLUE)
    lab(d, (8.4, -0.5), "reference: 0 V", GREEN)
    d += elm.CurrentLabel(top=False, length=1.1, ofst=0.55).at(r1).reverse().color(RED)
    lab(d, (1.5, 2.0), "(V1 − 10)/2", RED)
    d += elm.CurrentLabel(top=False, length=1.1, ofst=0.55).at(r2).color(RED)
    lab(d, (2.35, 0.9), "V1/4", RED)
    d += elm.CurrentLabel(top=False, length=1.1, ofst=0.55).at(r3).color(RED)
    lab(d, (5.4, 1.95), "(V1 − V2)/4", RED)
    save("ec3-nodal-steps", d)


def fig_nodal_3node():
    d = D()
    d += elm.SourceI().at((0, 0)).up().length(3.2).label("9 A")
    d += elm.Line().right().length(1.6)
    d += elm.Dot()
    d += elm.Resistor().down().length(3.2).label("1 Ω", loc="bottom")
    d += elm.Resistor().at((1.6, 3.2)).right().length(3.0).label("2 Ω")
    d += elm.Dot()
    d += elm.Resistor().down().length(3.2).label("1 Ω", loc="bottom")
    d += elm.Resistor().at((4.6, 3.2)).right().length(3.0).label("2 Ω")
    d += elm.Dot()
    d += elm.Resistor().down().length(3.2).label("1 Ω", loc="bottom")
    d += elm.Line().at((7.6, 3.2)).right().length(1.6)
    d += elm.SourceI().down().length(3.2).reverse().label("6 A", loc="bottom")
    bottom(d, 0, 9.2)
    d += elm.Ground().at((6.1, 0))
    for x, n in ((1.6, "V1"), (4.6, "V2"), (7.6, "V3")):
        lab(d, (x, 3.75), n, BLUE)
    save("ec3-nodal-3node", d)


def fig_supernode():
    d = D()
    d += elm.SourceI().at((0, 0)).up().length(3.2).label("6 A")
    d += elm.Line().right().length(1.8)
    d += elm.Dot()
    d += elm.Resistor().down().length(3.2).label("2 Ω", loc="bottom")
    d += elm.Line().at((1.8, 3.2)).right().length(0.9)
    d += elm.BatteryCell().right().length(1.8)
    d += elm.Line().right().length(0.9)
    d += elm.Dot()
    d += elm.Resistor().down().length(3.2).label("2 Ω", loc="bottom")
    bottom(d, 0, 5.4)
    d += elm.Ground().at((3.6, 0))
    lab(d, (3.2, 3.6), "+", RED)
    lab(d, (4.0, 3.6), "−", RED)
    lab(d, (3.6, 4.1), "4 V")
    lab(d, (3.6, 2.65), "i = ?", RED)
    lab(d, (1.45, 3.75), "V1", BLUE)
    lab(d, (5.75, 3.75), "V2", BLUE)
    dashed_box(d, 1.1, 2.2, 6.2, 4.5)
    lab(d, (3.6, 4.85), "supernode (closed surface)", ORANGE)
    save("ec3-supernode", d)


def fig_nodal_dep():
    d = D()
    d += elm.SourceV().at((0, 0)).up().length(3.2).label("12 V")
    d += (r := elm.Resistor().right().length(3.4).label("2 Ω"))
    d += elm.CurrentLabel(top=False, length=1.1, ofst=0.55).at(r).color(RED)
    lab(d, (2.45, 2.45), "I", RED)
    d += elm.Dot()
    d += elm.SourceI().down().length(3.2).reverse().label("1 A", loc="bottom")
    d += elm.Resistor().at((3.4, 3.2)).right().length(3.4).label("3 Ω")
    d += elm.SourceControlledV().down().length(3.2).reverse().label("4I", loc="bottom")
    bottom(d, 0, 6.8)
    d += elm.Ground().at((1.7, 0))
    lab(d, (3.4, 3.75), "X", BLUE)
    save("ec3-nodal-dep", d)


W = 4.2   # width of one mesh window


def fig_mesh_belts():
    d = D()
    d += (s := elm.SourceV().at((0, 0)).up().length(3.2).label("10 V"))
    d += (t1 := elm.Resistor().right().length(W).label("2 Ω"))
    d += elm.Dot()
    d += (m := elm.Resistor().down().length(3.2).label("3 Ω", loc="bottom"))
    d += (b1 := elm.Line().left().tox(0))
    d += (t2 := elm.Line().at((W, 3.2)).right().length(W))
    d += (r := elm.Resistor().down().length(3.2).label("6 Ω", loc="bottom"))
    d += (b2 := elm.Line().left().tox(W))
    d += elm.Dot().at((W, 0))
    d += elm.LoopCurrent([t1, m, b1, s], pad=0.9).color(BLUE).label("I1")
    d += elm.LoopCurrent([t2, r, b2, m], pad=0.9).color(GREEN).label("I2")
    lab(d, (W, -0.6), "the shared 3 Ω carries I1 − I2 (downwards)", RED)
    save("ec3-mesh-belts", d)


def fig_mesh_3():
    d = D()
    d += (s := elm.SourceV().at((0, 0)).up().length(3.2).label("12 V"))
    d += (t1 := elm.Resistor().right().length(W).label("2 Ω"))
    d += elm.Dot()
    d += (m1 := elm.Resistor().down().length(3.2).label("2 Ω", loc="bottom"))
    d += (b1 := elm.Line().left().tox(0))
    d += (t2 := elm.Resistor().at((W, 3.2)).right().length(W).label("1 Ω"))
    d += elm.Dot()
    d += (m2 := elm.Resistor().down().length(3.2).label("2 Ω", loc="bottom"))
    d += (b2 := elm.Line().left().tox(W))
    d += (t3 := elm.Line().at((2 * W, 3.2)).right().length(W))
    d += (r3 := elm.Resistor().down().length(1.6).label("4 Ω", loc="bottom"))
    d += (s3 := elm.SourceV().down().length(1.6).label("2 V", loc="bottom"))
    d += (b3 := elm.Line().left().tox(2 * W))
    d += elm.Dot().at((W, 0))
    d += elm.Dot().at((2 * W, 0))
    d += elm.LoopCurrent([t1, m1, b1, s], pad=0.9).color(BLUE).label("I1")
    d += elm.LoopCurrent([t2, m2, b2, m1], pad=0.9).color(GREEN).label("I2")
    d += elm.LoopCurrent([t3, s3, b3, m2], pad=0.9).color(PURPLE).label("I3")
    save("ec3-mesh-3", d)


def fig_supermesh():
    d = D()
    Ws = 5.2
    d += (s := elm.SourceV().at((0, 0)).up().length(3.2).label("20 V"))
    d += (t1 := elm.Resistor().right().length(Ws).label("2 Ω"))
    d += elm.Dot()
    d += (m := elm.SourceI().down().length(3.2).reverse().label("2 A", loc="bottom"))
    d += (b1 := elm.Line().left().tox(0))
    d += (t2 := elm.Resistor().at((Ws, 3.2)).right().length(Ws).label("3 Ω"))
    d += (r := elm.Resistor().down().length(3.2).label("1 Ω", loc="bottom"))
    d += (b2 := elm.Line().left().tox(Ws))
    d += elm.Dot().at((Ws, 0))
    d += elm.LoopCurrent([t1, m, b1, s], pad=0.9).color(BLUE).label("I1")
    d += elm.LoopCurrent([t2, r, b2, m], pad=0.9).color(GREEN).label("I2")
    dashed_box(d, -1.6, -0.6, 2 * Ws + 1.4, 4.1)
    lab(d, (Ws, 4.45), "supermesh: KVL round the outside; the 2 A branch is left out", ORANGE)
    save("ec3-supermesh", d)


def fig_mesh_dep():
    d = D()
    d += (s := elm.SourceV().at((0, 0)).up().length(3.2).label("12 V"))
    d += (t1 := elm.Resistor().right().length(W).label("2 Ω"))
    d += elm.Dot()
    d += (m := elm.Resistor().down().length(3.2).label("2 Ω", loc="bottom"))
    d += elm.CurrentLabel(top=False, length=1.0, ofst=0.45).at(m).color(RED)
    lab(d, (W - 0.45, 2.5), "Ix", RED)
    d += (b1 := elm.Line().left().tox(0))
    d += (t2 := elm.Resistor().at((W, 3.2)).right().length(W).label("1 Ω"))
    d += (r := elm.SourceControlledV().down().length(3.2).label("2Ix", loc="bottom"))
    d += (b2 := elm.Line().left().tox(W))
    d += elm.Dot().at((W, 0))
    d += elm.LoopCurrent([t1, m, b1, s], pad=0.9).color(BLUE).label("I1")
    d += elm.LoopCurrent([t2, r, b2, m], pad=0.9).color(GREEN).label("I2")
    save("ec3-mesh-dep", d)


def fig_choose():
    d = D()
    w = 3.6
    d += (s := elm.SourceV().at((0, 0)).up().length(3.2).label("V"))
    d += (t1 := elm.Resistor().right().length(w).label("R1"))
    d += elm.Dot()
    d += (p1 := elm.Resistor().down().length(3.2).label("R2", loc="bottom"))
    d += (b1 := elm.Line().left().tox(0))
    d += (t2 := elm.Line().at((w, 3.2)).right().length(w))
    d += elm.Dot()
    d += (p2 := elm.Resistor().down().length(3.2).label("R3", loc="bottom"))
    d += (b2 := elm.Line().left().tox(w))
    d += (t3 := elm.Line().at((2 * w, 3.2)).right().length(w))
    d += (p3 := elm.Resistor().down().length(3.2).label("R4", loc="bottom"))
    d += (b3 := elm.Line().left().tox(2 * w))
    d += elm.Dot().at((w, 0))
    d += elm.Dot().at((2 * w, 0))
    d += elm.Ground().at((1.5 * w, 0))
    for loop, name in (([t1, p1, b1, s], "I1"), ([t2, p2, b2, p1], "I2"), ([t3, p3, b3, p2], "I3")):
        d += elm.LoopCurrent(loop, pad=0.9).color(GREEN).label(name)
    lab(d, (w + 1.8, 3.75), "VA (the whole top wire)", BLUE)
    lab(d, (1.5 * w, -1.0), "nodal: 1 unknown (VA)", BLUE)
    lab(d, (1.5 * w, -1.55), "mesh: 3 unknowns (I1, I2, I3)", GREEN)
    save("ec3-choose", d)


FIGS = {"ec3-graph": fig_graph, "ec3-tree-test": fig_tree_test, "ec3-tree-grow": fig_tree_grow,
        "ec3-oriented": fig_oriented, "ec3-tiesets": fig_tiesets, "ec3-cutsets": fig_cutsets,
        "ec3-circuit-to-graph": fig_circuit_to_graph,
        "ec3-nodal-steps": fig_nodal_steps, "ec3-nodal-3node": fig_nodal_3node, "ec3-supernode": fig_supernode,
        "ec3-nodal-dep": fig_nodal_dep, "ec3-mesh-belts": fig_mesh_belts, "ec3-mesh-3": fig_mesh_3,
        "ec3-supermesh": fig_supermesh, "ec3-mesh-dep": fig_mesh_dep, "ec3-choose": fig_choose}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
