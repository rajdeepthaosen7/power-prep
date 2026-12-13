"""Figures for Control Systems, Chapter 1 (notes and questions): block diagrams and signal flow graphs.
Run: python3 build_figures.py   (writes the .svg files next to this script)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from bdkit import Diagram  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d.svg())


# ---------------- notes ----------------

# Open loop and closed loop
d = Diagram(620, 230)
d.text(20, 18, "Open loop", anchor="start", italic=False)
c1 = d.block(220, 60, "Controller", w=100); p1 = d.block(400, 60, "Plant", w=90)
d.wire([(60, 60), c1["l"]]); d.text(40, 45, "r(t)"); d.wire([c1["r"], p1["l"]]); d.wire([p1["r"], (560, 60)]); d.text(575, 45, "c(t)")
d.text(20, 120, "Closed loop", anchor="start", italic=False)
s = d.sum(120, 165, {"l": "+", "b": "−"})
c2 = d.block(250, 165, "Controller", w=100); p2 = d.block(420, 165, "Plant", w=90)
d.wire([(50, 165), s["l"]]); d.text(40, 150, "r(t)"); d.wire([s["r"], c2["l"]]); d.text(170, 152, "e(t)")
d.wire([c2["r"], p2["l"]]); d.wire([p2["r"], (560, 165)]); d.text(575, 150, "c(t)")
d.dot(510, 165); d.wire([(510, 165), (510, 210), (120, 210), s["b"]]); d.text(320, 222, "feedback (measured output)", italic=False, size=12)
save("ct1-open-closed", d)

# Single feedback loop
d = Diagram(520, 160)
s = d.sum(120, 60, {"l": "+", "b": "−"}); g = d.block(260, 60, "G(s)", w=80); h = d.block(260, 125, "H(s)", w=80)
d.wire([(40, 60), s["l"]]); d.text(55, 45, "R(s)"); d.wire([s["r"], g["l"]]); d.text(170, 45, "E(s)")
d.wire([g["r"], (470, 60)]); d.text(470, 45, "C(s)"); d.dot(400, 60); d.wire([(400, 60), (400, 125), h["r"]])
d.wire([h["l"], (120, 125), s["b"]])
save("ct1-feedback-loop", d)


def two_loops():
    d = Diagram(640, 190)
    s1 = d.sum(90, 90, {"l": "+", "b": "−"}); g1 = d.block(180, 90, "G₁"); s2 = d.sum(270, 90, {"l": "+", "t": "−"})
    g2 = d.block(360, 90, "G₂"); g3 = d.block(490, 90, "G₃")
    d.wire([(25, 90), s1["l"]]); d.text(35, 75, "R(s)"); d.wire([s1["r"], g1["l"]]); d.wire([g1["r"], s2["l"]])
    d.wire([s2["r"], g2["l"]]); d.wire([g2["r"], g3["l"]]); d.wire([g3["r"], (610, 90)]); d.text(605, 75, "C(s)")
    d.dot(570, 90); h2 = d.block(420, 35, "H₂")
    d.wire([(570, 90), (570, 35), h2["r"]]); d.wire([h2["l"], (270, 35), s2["t"]])
    d.dot(425, 90); h1 = d.block(260, 150, "H₁")
    d.wire([(425, 90), (425, 150), h1["r"]]); d.wire([h1["l"], (90, 150), s1["b"]])
    return d


save("ct1-two-loops", two_loops())
save("q-gate1998-2-13", two_loops())

# SFG of the notes' worked example 2
d = Diagram(560, 190)
U = d.node(40, 70, "U(s)", "above"); n1 = d.node(140, 70, "n₁", "above"); n2 = d.node(250, 70); n3 = d.node(360, 70); Y = d.node(470, 70, "Y(s)", "above")
d.branch(U, n1, "1"); d.branch(n1, n2, "1/s"); d.branch(n2, n3, "1/s"); d.branch(n3, Y, "1")
d.branch(n2, n3, "2", bend=40)
d.branch(n3, n2, "−3", bend=28)
d.branch(n3, n1, "−1", bend=60)
d.text(250, 56, "n₂", size=12); d.text(372, 56, "n₃", size=12)
save("ct1-sfg-example", d)

# ---------------- questions ----------------

# GATE 2013 Q40
d = Diagram(560, 200)
U = d.node(40, 70, "U(s)", "above"); a = d.node(140, 70); b = d.node(250, 70); c = d.node(360, 70); Y = d.node(470, 70, "Y(s)", "above")
d.branch(U, a, "1"); d.branch(a, b, "s⁻¹"); d.branch(b, c, "s⁻¹"); d.branch(c, Y, "1")
d.branch(b, c, "1", bend=40)
d.branch(c, b, "−4", bend=26)
d.branch(c, a, "−2", bend=62)
save("q-gate2013-40", d)

# GATE 2014 Set-3 Q17
d = Diagram(700, 220)
U = d.node(40, 100, "U(s)", "left"); n1 = d.node(120, 100); n2 = d.node(210, 100); n3 = d.node(300, 100)
n4 = d.node(400, 100); n5 = d.node(490, 100); C = d.node(590, 100, "C(s)", "right")
d.branch(U, n1, "h₀"); d.branch(n1, n2, "1"); d.branch(n2, n3, "1/s"); d.branch(n3, n4, "1"); d.branch(n4, n5, "1/s"); d.branch(n5, C, "1")
d.branch(U, n4, "h₁", bend=60)
d.branch(n3, n1, "−a₁", bend=30)
d.branch(n5, n1, "−a₀", bend=70)
save("q-gate2014-s3-17", d)

# GATE 2015 Set-1 Q35: two inputs
d = Diagram(560, 230)
n1 = d.node(110, 120); n2 = d.node(210, 120); n3 = d.node(320, 120); n4 = d.node(430, 120); Y = d.node(520, 120, "Y(s)", "right")
d.text(110, 22, "X₁(s)"); d.wire([(110, 32), (110, 115)])
d.text(320, 22, "X₂(s)"); d.wire([(320, 32), (320, 115)])
d.branch(n1, n2, "1"); d.branch(n2, n3, "G₁"); d.branch(n3, n4, "G₂"); d.branch(n4, Y, "")
d.branch(n3, n1, "−1", bend=45, lpos=(215, 182)); d.branch(n4, n2, "−1", bend=45, lpos=(325, 182))
save("q-gate2015-s1-35", d)

# GATE 2020 Q13
d = Diagram(560, 200)
a0 = d.node(60, 90); a1 = d.node(160, 90); a2 = d.node(270, 90); a3 = d.node(380, 90); a4 = d.node(480, 90)
d.branch(a0, a1, "1"); d.branch(a1, a2, "a"); d.branch(a2, a3, "d", bend=0, lpos=(325, 106)); d.branch(a3, a4, "1")
d.branch(a3, a2, "c", bend=-34)
d.branch(a3, a1, "e", bend=55)
save("q-gate2020-13", d)

# GATE 2020 Q35
d = Diagram(560, 170)
s = d.sum(110, 60, {"l": "+", "b": "−"}); g1 = d.block(230, 60, "1/(s+1)", w=90); g2 = d.block(370, 60, "1/s²", w=70); h = d.block(300, 130, "20/(s+20)", w=100)
d.wire([(40, 60), s["l"]]); d.text(55, 45, "R(s)"); d.wire([s["r"], g1["l"]]); d.wire([g1["r"], g2["l"]]); d.wire([g2["r"], (520, 60)]); d.text(510, 45, "Y(s)")
d.dot(460, 60); d.wire([(460, 60), (460, 130), h["r"]]); d.wire([h["l"], (110, 130), s["b"]])
save("q-gate2020-35", d)

# GATE 2021 Q11
d = Diagram(520, 170)
s = d.sum(130, 60, {"l": "+", "b": "−"}); g = d.block(280, 60, "G", w=70); h = d.block(280, 130, "H", w=70)
d.wire([(40, 60), s["l"]]); d.text(60, 45, "R(s)"); d.wire([s["r"], g["l"]]); d.text(190, 45, "E(s)")
d.wire([g["r"], (470, 60)]); d.text(460, 45, "C(s)"); d.dot(400, 60); d.wire([(400, 60), (400, 130), h["r"]]); d.wire([h["l"], (130, 130), s["b"]])
save("q-gate2021-11", d)

# GATE 2023 Q12
d = Diagram(520, 260)
d.text(70, 20, "R(s)"); d.wire([(40, 32), (360, 32)], arrow=False); d.dot(180, 32)
b2 = d.block(180, 85, "2", w=40); b3 = d.block(360, 85, "3", w=40)
d.wire([(180, 32), b2["t"]]); d.wire([(360, 32), b3["t"]])
s1 = d.sum(180, 160, {"t": "+", "b": "+"}); ig = d.block(270, 160, "1/s", w=50); s2 = d.sum(360, 160, {"t": "+", "l": "+"})
d.wire([b2["b"], s1["t"]]); d.wire([b3["b"], s2["t"]]); d.wire([s1["r"], ig["l"]]); d.wire([ig["r"], s2["l"]])
d.wire([s2["r"], (480, 160)]); d.text(470, 143, "Y(s)"); d.dot(430, 160)
one = d.block(300, 225, "1", w=40); d.wire([(430, 160), (430, 225), one["r"]]); d.wire([one["l"], (180, 225), s1["b"]])
save("q-gate2023-12", d)

# GATE 2024 Q20
d = Diagram(560, 200)
s1 = d.sum(150, 100, {"l": "+", "t": "−"}); s2 = d.sum(260, 100, {"l": "−", "b": "+"}); g = d.block(390, 100, "G(s)", w=90)
d.wire([(60, 100), s1["l"]]); d.text(80, 85, "R(s)"); d.wire([s1["r"], s2["l"]]); d.wire([s2["r"], g["l"]]); d.wire([g["r"], (520, 100)])
d.text(505, 85, "C(s)"); d.dot(470, 100); d.wire([(470, 100), (470, 40), (150, 40), s1["t"]]); d.wire([(470, 100), (470, 160), (260, 160), s2["b"]])
save("q-gate2024-20", d)

# GATE 2010 Q10
d = Diagram(520, 160)
s = d.sum(120, 60, {"l": "+", "b": "−"}); g = d.block(290, 60, "100 ± 10%", w=110); h = d.block(290, 128, "9/100", w=70)
d.wire([(50, 60), s["l"]]); d.wire([s["r"], g["l"]]); d.wire([g["r"], (470, 60)]); d.dot(410, 60)
d.wire([(410, 60), (410, 128), h["r"]]); d.wire([h["l"], (120, 128), s["b"]])
save("q-gate2010-10", d)

# GATE 2010 Q12 (b): electrical equivalent: current source; A shunt; B series; C shunt; D series; output
d = Diagram(560, 180)
d.items.append('<circle cx="60" cy="95" r="16" fill="none" stroke="currentColor" stroke-width="1.4"/>')
d.wire([(60, 108), (60, 82)]); d.wire([(60, 79), (60, 30), (130, 30)], arrow=False)
bb = d.block(250, 30, "B", w=60, h=24); dd = d.block(410, 30, "D", w=60, h=24)
d.wire([(130, 30), bb["l"]], arrow=False); d.wire([bb["r"], dd["l"]], arrow=False); d.wire([dd["r"], (500, 30), (500, 150)], arrow=False)
aa = d.block(150, 95, "A", w=24, h=60); cc = d.block(330, 95, "C", w=24, h=60)
d.wire([(150, 30), aa["t"]], arrow=False); d.wire([(330, 30), cc["t"]], arrow=False); d.dot(150, 30); d.dot(330, 30)
d.wire([aa["b"], (150, 150)], arrow=False); d.wire([cc["b"], (330, 150)], arrow=False)
d.wire([(60, 111), (60, 150), (500, 150)], arrow=False)
d.text(280, 166, "(b) electrical equivalent", italic=False, size=12)
save("q-gate2010-12", d)

# GATE 2004 Q72: R -> 1/s -> sum(+,+R) -> 1/s -> sum(+, +R) -> C
d = Diagram(600, 150)
i1 = d.block(140, 55, "1/s", w=50); s1 = d.sum(240, 55, {"l": "+", "b": "+"}); i2 = d.block(340, 55, "1/s", w=50); s2 = d.sum(440, 55, {"l": "+", "b": "+"})
d.text(45, 40, "R(s)"); d.wire([(30, 55), i1["l"]]); d.wire([i1["r"], s1["l"]]); d.wire([s1["r"], i2["l"]]); d.wire([i2["r"], s2["l"]])
d.wire([s2["r"], (560, 55)]); d.text(550, 40, "C(s)"); d.dot(75, 55)
d.wire([(75, 55), (75, 120), (440, 120), s2["b"]]); d.dot(240, 120); d.wire([(240, 120), s1["b"]])
save("q-gate2004-72", d)

# GATE 2003 Q77
d = Diagram(660, 200)
s1 = d.sum(110, 100, {"l": "+", "t": "−", "b": "−"}); i1 = d.block(210, 100, "Integrator", w=96); k2 = d.block(310, 100, "2", w=36)
s2 = d.sum(390, 100, {"l": "+", "b": "−"}); i2 = d.block(490, 100, "Integrator", w=96)
d.text(45, 85, "u(t)"); d.wire([(30, 100), s1["l"]]); d.wire([s1["r"], i1["l"]]); d.wire([i1["r"], k2["l"]]); d.wire([k2["r"], s2["l"]])
d.wire([s2["r"], i2["l"]]); d.wire([i2["r"], (630, 100)]); d.text(625, 85, "y(t)")
d.dot(575, 100); n9 = d.block(330, 35, "9", w=36); d.wire([(575, 100), (575, 35), n9["r"]]); d.wire([n9["l"], (110, 35), s1["t"]])
n12 = d.block(490, 160, "12", w=40); d.wire([(575, 100), (575, 160), n12["r"]]); d.wire([n12["l"], (390, 160), s2["b"]])
d.dot(270, 100); n3 = d.block(190, 160, "3", w=36); d.wire([(270, 100), (270, 160), n3["r"]]); d.wire([n3["l"], (110, 160), s1["b"]])
save("q-gate2003-77", d)

# APGCL 2023 Q51 (GATE 1992): two identical positive-feedback loops in parallel
d = Diagram(560, 240)
d.text(30, 105, "W"); d.wire([(40, 120), (90, 120)], arrow=False); d.dot(90, 120)
sa = d.sum(150, 50, {"l": "+", "b": "+"}); ga = d.block(250, 50, "G", w=50); ha = d.block(250, 95, "H", w=50)
sb = d.sum(150, 190, {"l": "+", "t": "+"}); gb = d.block(250, 190, "G", w=50); hb = d.block(250, 145, "H", w=50)
d.wire([(90, 120), (90, 50), sa["l"]]); d.wire([(90, 120), (90, 190), sb["l"]])
d.wire([sa["r"], ga["l"]]); d.wire([sb["r"], gb["l"]])
d.wire([ga["r"], (340, 50), (444, 112)]); d.wire([gb["r"], (340, 190), (444, 128)])
d.dot(320, 50); d.wire([(320, 50), (320, 95), ha["r"]]); d.wire([ha["l"], (150, 95), sa["b"]])
d.dot(320, 190); d.wire([(320, 190), (320, 145), hb["r"]]); d.wire([hb["l"], (150, 145), sb["t"]])
so = d.sum(452, 120, {"t": "+", "b": "+"}); d.wire([so["r"], (530, 120)]); d.text(530, 105, "Y")
save("q-apgcl2023-51", d)


# =====================================================================================
# Concept figures added in the Dec 2026 rewrite (plain SVG; colours carry meaning).
# Everything above this line is unchanged (it also draws the q-*.svg question figures).
# =====================================================================================
import math  # noqa: E402

from figkit import (BLUE, RED, GREEN, PURPLE, ORANGE, GRAY, TEAL, CC, ctext, note, lines, cline, poly,  # noqa: E402
                    polygon, rbox, tbox, circle, vec, path, resistor_h, resistor_v, coil_h, coil_v, cap_v, cap_h,
                    axes, curve, svg)
from figkit import dot as fdot  # noqa: E402


def wsvg(name, w, h, parts):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(svg(w, h, "\n".join(parts)))


def head_at(x, y, ang, color=CC, size=8):
    a1, a2 = ang + math.pi - 0.42, ang + math.pi + 0.42
    pts = [(x, y), (x + size * math.cos(a1), y + size * math.sin(a1)), (x + size * math.cos(a2), y + size * math.sin(a2))]
    return '<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{color}"/>'


def arrowline(pts, color=CC, width=1.6, dash=None):
    """Polyline with an arrow head at the end."""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    return poly(pts, color, width, dash) + head_at(x2, y2, math.atan2(y2 - y1, x2 - x1), color)


def blk(cx, cy, label, w=None, h=34, color=CC, fill=None, size=13, italic=True):
    w = w or max(46, 9 * len(label) + 18)
    out = rbox(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, color, fill, 0.12, width=1.5)
    out += ctext(cx, cy + 1, label, CC, size, italic=italic)
    return out, {"l": (cx - w / 2, cy), "r": (cx + w / 2, cy), "t": (cx, cy - h / 2), "b": (cx, cy + h / 2)}


def summer(cx, cy, signs=None, r=11, color=CC):
    out = [circle(cx, cy, r, color, width=1.5)]
    off = {"l": (-r - 6, -9), "r": (r + 6, -9), "t": (9, -r - 7), "b": (9, r + 8)}
    for side, sg in (signs or {}).items():
        dx, dy = off[side]
        out.append(ctext(cx + dx, cy + dy, sg, CC, 14))
    return "\n".join(out), {"l": (cx - r, cy), "r": (cx + r, cy), "t": (cx, cy - r), "b": (cx, cy + r)}


def cbranch(p, q, label="", bend=0.0, color=CC, lpos=None, r=3.4, width=1.6, size=13):
    """Signal-flow-graph branch (quadratic curve) in a colour, arrow head in the middle."""
    (x1, y1), (x2, y2) = p, q
    L_ = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L_, (y2 - y1) / L_
    nx, ny = uy, -ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    cx, cy = mx + nx * 2 * bend, my + ny * 2 * bend
    sx, sy = x1 + ux * r, y1 + uy * r
    ex, ey = x2 - ux * r, y2 - uy * r
    out = [f'<path d="M {sx:.1f} {sy:.1f} Q {cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{color}" stroke-width="{width}"/>']
    t = 0.5
    px = (1 - t) ** 2 * sx + 2 * (1 - t) * t * cx + t * t * ex
    py = (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy + t * t * ey
    tx, ty = 2 * (1 - t) * (cx - sx) + 2 * t * (ex - cx), 2 * (1 - t) * (cy - sy) + 2 * t * (ey - cy)
    ang = math.atan2(ty, tx)
    out.append(head_at(px + 4 * math.cos(ang), py + 4 * math.sin(ang), ang, color, 9))
    if label:
        side = 1 if bend >= 0 else -1
        lx, ly = lpos if lpos else (px + nx * 14 * side, py + ny * 14 * side)
        out.append(ctext(lx, ly, label, color if color != CC else CC, size, italic=True))
    return "\n".join(out)


def snode(x, y, label=None, pos="above", color=CC, r=3.4):
    out = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{color}" stroke-width="1.4"/>']
    if label:
        dx, dy, anc = {"above": (0, -14, "middle"), "below": (0, 15, "middle"), "left": (-9, 0, "end"),
                       "right": (9, 0, "start")}[pos]
        out.append(ctext(x + dx, y + dy, label, CC, 13, anchor=anc, italic=True))
    return "\n".join(out)


def xpole(x, y, color=RED, s=6, w=2.2):
    return cline(x - s, y - s, x + s, y + s, color, w) + cline(x - s, y + s, x + s, y - s, color, w)


def ozero(x, y, color=BLUE, r=6):
    return circle(x, y, r, color, width=2.2)


def splane(x0, x1, y0, y1, ox, oy, lab=True):
    """Axes of the s-plane: real axis from x0 to x1 at y = oy, imaginary axis from y1 (bottom) to y0 (top) at x = ox."""
    out = [cline(x0, oy, x1, oy, CC, 1.2), head_at(x1 + 2, oy, 0, CC, 7),
           cline(ox, y1, ox, y0, CC, 1.2), head_at(ox, y0 - 2, -math.pi / 2, CC, 7)]
    if lab:
        out += [ctext(x1 - 2, oy + 16, "σ (real)", CC, 12, anchor="end", italic=True),
                ctext(ox + 8, y0 + 4, "jω (imaginary)", CC, 12, anchor="start", italic=True)]
    return out


def mini(x, y, w, h, f, tmax, ymin, ymax, color=CC, n=120, box=True, ref=None):
    """A small response sketch inside a box: top-left (x, y), size w by h."""
    out = []
    if box:
        out.append(rbox(x, y, x + w, y + h, GRAY, None, r=4, width=1))
    def X(t):
        return x + 6 + t / tmax * (w - 12)
    def Y(v):
        return y + 6 + (ymax - v) / (ymax - ymin) * (h - 12)
    out.append(cline(X(0), Y(0), X(tmax), Y(0), GRAY, 1))
    if ref is not None:
        out.append(cline(X(0), Y(ref), X(tmax), Y(ref), GRAY, 1, "3 3"))
    pts = [(X(tmax * k / n), Y(max(ymin, min(ymax, f(tmax * k / n))))) for k in range(n + 1)]
    out.append(poly(pts, color, 2))
    return out


def rk4(fun, x0, t_end, dt=0.002):
    """Integrate x' = fun(t, x) (x a list) and return lists of t and x."""
    t, x = 0.0, list(x0)
    ts, xs = [t], [list(x)]
    while t < t_end - 1e-12:
        k1 = fun(t, x)
        k2 = fun(t + dt / 2, [a + dt / 2 * b for a, b in zip(x, k1)])
        k3 = fun(t + dt / 2, [a + dt / 2 * b for a, b in zip(x, k2)])
        k4 = fun(t + dt, [a + dt * b for a, b in zip(x, k3)])
        x = [a + dt / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(x, k1, k2, k3, k4)]
        t += dt
        ts.append(t); xs.append(list(x))
    return ts, xs


def title(x, y, s, size=13, color=CC, anchor="middle"):
    return ctext(x, y, s, color, size, anchor=anchor, weight="600")


def axes2(ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel="", ylabel=""):
    """Like figkit.axes, but the x label sits at the right end of the x axis (no clash with captions below)."""
    X, Y, parts = axes(ox, oy, w, h, xmin, xmax, ymin, ymax, "", ylabel)
    if xlabel:
        yb = Y(0) if ymin <= 0 <= ymax else Y(ymin)
        parts.append(ctext(X(xmax) + 18, yb, xlabel, CC, 12, anchor="start", italic=True))
    return X, Y, parts


# ---------------- Lesson 1: control basics ----------------
def fig_geyser():
    o = [title(170, 20, "A geyser with a thermostat"), title(540, 20, "Water temperature over time")]
    # tank
    o.append(rbox(40, 60, 210, 260, CC, None, r=10, width=2))
    o.append(rbox(42, 95, 208, 258, BLUE, BLUE, op=0.15, r=8, width=0.1))
    o.append(note(100, 112, "water (the plant)", 12, color=BLUE))
    # heater element
    pts = [(60, 235)]
    for k in range(1, 12):
        pts.append((60 + k * 11, 228 if k % 2 else 242))
    pts.append((190, 235))
    o.append(poly(pts, RED, 2.2))
    o.append(note(125, 252, "heater (actuator)", 12, color=RED))
    o.append(cline(60, 235, 60, 285, RED, 1.6)); o.append(cline(190, 235, 190, 275, RED, 1.6))
    # probe
    o.append(cline(170, 40, 170, 165, GREEN, 3)); o.append(circle(170, 170, 6, GREEN, GREEN, 0.6))
    o.append(lines(165, 185, ["sensor bulb", "(measures temp.)"], 11, anchor="end", color=GREEN, gap=13))
    # thermostat box
    o.append(tbox(255, 40, 345, 92, ["thermostat", "(controller)"], ORANGE, ORANGE, 12))
    o.append(cline(170, 40, 170, 30, GREEN, 1.6)); o.append(arrowline([(170, 30), (300, 30), (300, 40)], GREEN, 1.6))
    o.append(lines(258, 118, ["knob set", "at 60 °C", "(reference)"], 11, color=PURPLE, gap=13))
    # switch line to heater
    o.append(cline(300, 92, 300, 285, ORANGE, 1.6)); o.append(cline(60, 285, 300, 285, ORANGE, 1.6))
    o.append(note(240, 298, "switch: ON if colder than 60 °C, OFF if hotter", 11, color=ORANGE))
    o.append(cline(190, 275, 250, 275, RED, 1.6)); o.append(note(250, 262, "230 V", 11, anchor="start"))
    # plot
    X, Y, ax = axes(400, 60, 250, 190, 0, 10, 20, 70, "time", "temperature (°C)")
    o += ax
    for v, lab in ((25, "25"), (60, "60")):
        o.append(note(X(0) - 6, Y(v), lab, 11, anchor="end"))
    o.append(cline(X(0), Y(62), X(10), Y(62), GRAY, 1, "4 3")); o.append(cline(X(0), Y(58), X(10), Y(58), GRAY, 1, "4 3"))
    pts = []
    for k in range(0, 101):
        t = k * 0.04
        pts.append((t, 25 + 37 * (1 - math.exp(-t / 1.6)) / (1 - math.exp(-4 / 1.6))))
    # cycling after t = 4
    t, v, up = 4.0, 62.0, False
    while t < 10:
        if up:
            t2 = t + 0.6; v2 = 62
        else:
            t2 = t + 1.1; v2 = 58
        pts.append((t2, v2)); t, v, up = t2, v2, not up
    pts = [(a, b) for a, b in pts if a <= 10]
    o.append(poly([(X(a), Y(b)) for a, b in pts], BLUE, 2.2))
    o.append(note(X(1.2), Y(52), "heater ON", 11, color=RED, anchor="start"))
    o.append(note(X(10), Y(67), "it stays near 60 °C", 11, anchor="end"))
    o.append(note(X(10), Y(64.3), "62", 10, anchor="start")); o.append(note(X(10), Y(56.5), "58", 10, anchor="start"))
    wsvg("ct1-geyser", 690, 310, o)


def fig_driving():
    o = [title(340, 18, "Driving a car is a feedback loop")]
    s, sp = summer(150, 110, {"l": "+", "b": "−"}, color=CC)
    o.append(s)
    o.append(arrowline([(20, 110), sp["l"]]))
    o.append(lines(70, 72, ["centre of the", "lane (reference)"], 11, color=PURPLE))
    b1, p1 = blk(250, 110, "brain (controller)", w=130, color=ORANGE, fill=ORANGE, italic=False, size=12)
    b2, p2 = blk(420, 110, "hands + steering", w=130, color=RED, fill=RED, italic=False, size=12)
    b3, p3 = blk(560, 110, "car (plant)", w=90, color=BLUE, fill=BLUE, italic=False, size=12)
    o += [b1, b2, b3]
    o.append(arrowline([sp["r"], p1["l"]])); o.append(note(172, 84, "error", 11))
    o.append(arrowline([p1["r"], p2["l"]])); o.append(arrowline([p2["r"], p3["l"]]))
    o.append(arrowline([p3["r"], (665, 110)])); o.append(lines(650, 80, ["position", "on road"], 11, anchor="end"))
    o.append(fdot(630, 110, 3))
    b4, p4 = blk(390, 180, "eyes (sensor)", w=120, color=GREEN, fill=GREEN, italic=False, size=12)
    o.append(b4)
    o.append(arrowline([(630, 110), (630, 180), p4["r"]], GREEN))
    o.append(arrowline([p4["l"], (150, 180), sp["b"]], GREEN))
    o.append(note(390, 210, "feedback: you keep looking at where the car actually is", 11, color=GREEN))
    o.append(lines(420, 240, ["Close your eyes and the loop is broken: you steer from memory (open loop),",
                              "so a small slope in the road or a gust of wind pushes you off the lane."], 11))
    wsvg("ct1-driving", 690, 270, o)


def fig_avr():
    o = [title(345, 18, "Automatic voltage regulator (AVR) of an alternator")]
    s, sp = summer(140, 100, {"l": "+", "b": "−"})
    o.append(s)
    o.append(arrowline([(20, 100), sp["l"]])); o.append(lines(62, 66, ["set point", "11 kV"], 11, color=PURPLE))
    b1, p1 = blk(245, 100, "AVR amplifier", w=120, color=ORANGE, fill=ORANGE, italic=False, size=12)
    b2, p2 = blk(395, 100, "exciter", w=90, color=RED, fill=RED, italic=False, size=12)
    b3, p3 = blk(535, 100, "alternator", w=100, color=BLUE, fill=BLUE, italic=False, size=12)
    o += [b1, b2, b3]
    o.append(arrowline([sp["r"], p1["l"]])); o.append(note(162, 76, "error", 11))
    o.append(arrowline([p1["r"], p2["l"]])); o.append(arrowline([p2["r"], p3["l"]])); o.append(note(463, 86, "field I", 11))
    o.append(arrowline([p3["r"], (675, 100)])); o.append(lines(650, 70, ["terminal", "voltage"], 11, anchor="end"))
    o.append(arrowline([(535, 40), p3["t"]], RED)); o.append(note(545, 36, "load change (disturbance)", 11, color=RED, anchor="start"))
    o.append(fdot(620, 100, 3))
    b4, p4 = blk(380, 175, "PT + rectifier (measures voltage)", w=230, color=GREEN, fill=GREEN, italic=False, size=12)
    o.append(b4)
    o.append(arrowline([(620, 100), (620, 175), p4["r"]], GREEN)); o.append(arrowline([p4["l"], (140, 175), sp["b"]], GREEN))
    o.append(lines(345, 215, ["Load rises → terminal voltage dips → error grows → more field current → voltage climbs back.",
                              "Nobody turns a knob: the loop corrects itself. A regulator holds a constant set point."], 11))
    wsvg("ct1-avr", 690, 245, o)


def fig_disturb_ol_cl():
    o = []
    for k, (ttl, closed) in enumerate((("Open loop: no correction", False), ("Closed loop: corrected", True))):
        x0 = 30 + k * 340
        o.append(title(x0 + 140, 20, ttl))
        X, Y, ax = axes(x0 + 20, 45, 260, 150, 0, 10, 0, 1.25, "time", "output")
        o += ax
        o.append(cline(X(0), Y(1), X(10), Y(1), PURPLE, 1.2, "5 4")); o.append(note(X(0.2), Y(1.08), "wanted value", 11, color=PURPLE, anchor="start"))
        def f(t):
            if t < 3:
                return 1.0
            if not closed:
                return 1 - 0.25 * (1 - math.exp(-(t - 3) / 0.5))
            return 1 - 0.25 * (math.exp(-(t - 3) / 0.9) - math.exp(-(t - 3) / 0.25)) * 1.0 - 0.02 * (1 - math.exp(-(t - 3)))
        o.append(poly(curve(f, 0, 10, X, Y, 300), BLUE if closed else RED, 2.4))
        o.append(vec(X(3), Y(0.35), X(3), Y(0.62), ORANGE, 1.8)); o.append(note(X(3), Y(0.26), "load is added here", 11, color=ORANGE))
        if closed:
            o.append(note(X(6.5), Y(0.82), "dips a little, then the loop pulls it back", 11, color=BLUE))
        else:
            o.append(note(X(6.5), Y(0.66), "falls and stays low", 11, color=RED))
    wsvg("ct1-disturb-ol-cl", 690, 230, o)


def fig_servo_regulator():
    o = []
    # regulator
    o.append(title(170, 20, "Regulator: hold a fixed value"))
    X, Y, ax = axes(40, 45, 260, 150, 0, 10, 0, 1.3, "time", "voltage")
    o += ax
    o.append(cline(X(0), Y(1), X(10), Y(1), PURPLE, 1.4, "5 4"))
    def fr(t):
        v = 1.0
        for td in (2.5, 6.5):
            if t > td:
                v -= 0.15 * (math.exp(-(t - td) / 0.6) - math.exp(-(t - td) / 0.12))
        return v
    o.append(poly(curve(fr, 0, 10, X, Y, 300), BLUE, 2.2))
    o.append(note(X(5), Y(1.18), "set point never changes", 11, color=PURPLE))
    o.append(note(X(5), Y(0.62), "load changes cause small dips", 11, color=BLUE))
    # servo
    o.append(title(520, 20, "Servo: follow a moving target"))
    X, Y, ax = axes(390, 45, 260, 150, 0, 10, 0, 1.3, "time", "angle")
    o += ax
    def ref(t):
        return 0.55 + 0.45 * math.sin(0.7 * t - 1.2)
    o.append(poly(curve(ref, 0, 10, X, Y, 200), PURPLE, 1.6, "5 4"))
    o.append(poly(curve(lambda t: ref(t - 0.35) if t > 0.35 else ref(0) * t / 0.35, 0, 10, X, Y, 200), BLUE, 2.2))
    o.append(note(X(5), Y(1.22), "target keeps moving (dashed)", 11, color=PURPLE))
    o.append(note(X(0.3), Y(1.05), "output (solid) follows close behind", 11, color=BLUE, anchor="start"))
    wsvg("ct1-servo-regulator", 690, 240, o)


def fig_overcorrect():
    o = [title(345, 18, "The price of feedback: over-correction can make the output swing")]
    X, Y, ax = axes(50, 40, 560, 190, 0, 12, -0.45, 2.4, "time", "shower temperature")
    o += ax
    o.append(cline(X(0), Y(1), X(12), Y(1), PURPLE, 1.3, "5 4")); o.append(note(X(12) + 22, Y(1), "comfortable", 11, color=PURPLE, anchor="start"))
    good = lambda t: 1 - math.exp(-0.9 * t) * (math.cos(1.3 * t) + 0.6 * math.sin(1.3 * t))
    bad = lambda t: 1 - 0.45 * math.exp(0.09 * t) * math.cos(1.6 * t) - 0.55 * math.exp(-t)
    o.append(poly(curve(good, 0, 12, X, Y, 300), GREEN, 2.2))
    o.append(poly(curve(bad, 0, 12, X, Y, 400), RED, 2))
    o.append(note(X(3.3), Y(0.62), "calm, small turns: settles", 11, color=GREEN, anchor="start"))
    o.append(note(X(7.8), Y(2.3), "big, late turns: swings grow (unstable)", 11, color=RED))
    wsvg("ct1-overcorrect", 720, 262, o)


for _f in (fig_geyser, fig_driving, fig_avr, fig_disturb_ol_cl, fig_servo_regulator, fig_overcorrect):
    _f()


# ---------------- Lesson 2: Laplace toolkit ----------------
def fig_laplace_weight():
    o = [title(170, 18, "The weight e^(−st) for three values of s"), title(530, 18, "Step × weight: the area is F(s)")]
    X, Y, ax = axes2(40, 45, 260, 160, 0, 5, 0, 1.15, "t", "e^(−st)")
    o += ax
    for k, (sv, col, lab) in enumerate(((0.5, GREEN, "s = 0.5 (slow fade)"), (1, BLUE, "s = 1"), (3, RED, "s = 3 (fast fade)"))):
        o.append(poly(curve(lambda t: math.exp(-sv * t), 0, 5, X, Y), col, 2.2))
        o.append(cline(X(2.4), Y(1.02 - 0.13 * k), X(2.8), Y(1.02 - 0.13 * k), col, 2.2))
        o.append(note(X(2.9), Y(1.02 - 0.13 * k), lab, 11, color=col, anchor="start"))
    o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    o.append(lines(170, 232, ["Every weight starts at 1 and fades.", "Bigger s fades faster: it looks only at the early part."], 11))
    # right: step times e^{-t}
    X, Y, ax = axes2(400, 45, 260, 160, 0, 5, 0, 1.25, "t", "")
    o += ax
    o.append(poly([(X(0), Y(1)), (X(5), Y(1))], GRAY, 1.6, "5 4"))
    o.append(note(X(5), Y(1.1), "f(t) = 1 (a step)", 11, anchor="end"))
    pts = curve(lambda t: math.exp(-t), 0, 5, X, Y)
    o.append(polygon([(X(0), Y(0))] + pts + [(X(5), Y(0))], BLUE, BLUE, 0.2, 0.1))
    o.append(poly(pts, BLUE, 2.2))
    o.append(note(X(1.6), Y(0.55), "1 × e^(−st), here s = 1", 11, color=BLUE, anchor="start"))
    o.append(note(X(0.55), Y(0.18), "area = 1/s", 12, color=BLUE, weight="600"))
    o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    o.append(lines(530, 232, ["Laplace transform = area under f(t) × e^(−st).", "For a step that area is 1/s."], 11))
    wsvg("ct1-laplace-weight", 700, 262, o)


def fig_integrator():
    o = [title(350, 18, "1/s is an integrator: it keeps adding up what comes in")]
    X, Y, ax = axes2(40, 50, 225, 150, 0, 4, 0, 1.3, "t", "input x(t)")
    o += ax
    o.append(polygon([(X(0), Y(0)), (X(0), Y(1)), (X(2.5), Y(1)), (X(2.5), Y(0))], ORANGE, ORANGE, 0.2, 0.1))
    o.append(poly([(X(0), Y(1)), (X(4), Y(1))], ORANGE, 2.4))
    o.append(note(X(1.25), Y(0.5), "area so far", 11, color=ORANGE))
    o.append(note(X(2.5), Y(-0.12), "t", 11, italic=True))
    o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    b, p = blk(350, 125, "1/s", w=60, color=PURPLE, fill=PURPLE)
    o.append(b); o.append(arrowline([(318, 125), p["l"]])); o.append(arrowline([p["r"], (395, 125)]))
    o.append(lines(350, 165, ["output =", "running total", "of the input"], 11, color=PURPLE))
    X2, Y2, ax2 = axes2(430, 50, 240, 150, 0, 4, 0, 4.4, "t", "output y(t)")
    o += ax2
    o.append(poly(curve(lambda t: t, 0, 4, X2, Y2), PURPLE, 2.4))
    o.append(fdot(X2(2.5), Y2(2.5), 4, PURPLE)); o.append(note(X2(2.5) + 8, Y2(2.5) + 8, "height = area so far", 11, color=PURPLE, anchor="start"))
    o.append(note(X2(1.3), Y2(2.6), "a ramp", 11, color=PURPLE))
    o.append(lines(350, 232, ["A constant input (step, 1/s) comes out as a ramp (1/s²). A tank filled at a steady rate",
                              "behaves the same way: the level is the running total of the flow."], 11))
    wsvg("ct1-integrator", 720, 265, o)


def fig_delay():
    o = [title(340, 18, "A signal and its copy delayed by T")]
    X, Y, ax = axes2(50, 45, 560, 150, 0, 9, 0, 1.6, "t", "")
    o += ax
    f = lambda t: (1 - math.exp(-1.5 * t)) * (1 + 0.25 * math.sin(2 * t)) if t >= 0 else 0
    o.append(poly(curve(f, 0, 9, X, Y, 300), BLUE, 2.2))
    T = 2.5
    o.append(poly(curve(lambda t: f(t - T) if t >= T else 0.0, 0, 9, X, Y, 300), ORANGE, 2.2, "7 4"))
    o.append(note(X(1.2), Y(1.17), "f(t)", 12, color=BLUE, italic=True))
    o.append(note(X(4.0), Y(1.5), "f(t − T) u(t − T): same shape, starts T later", 12, color=ORANGE, anchor="start"))
    o.append(vec(X(0), Y(0.15), X(T), Y(0.15), GREEN, 1.6)); o.append(vec(X(T), Y(0.15), X(0), Y(0.15), GREEN, 1.6))
    o.append(note(X(T / 2), Y(0.27), "delay T", 11, color=GREEN))
    o.append(lines(340, 220, ["The transform of the delayed copy is e^(−sT) × F(s): the same F(s), times a delay factor."], 11))
    wsvg("ct1-delay", 690, 235, o)


def fig_damped_sine():
    o = [title(340, 18, "A damped sine: e^(−at) sin ωt  (here a = 0.4, ω = 3)")]
    X, Y, ax = axes2(50, 40, 560, 170, 0, 10, -1.1, 1.1, "t", "")
    o += ax
    o.append(poly(curve(lambda t: math.exp(-0.4 * t), 0, 10, X, Y), RED, 1.4, "5 4"))
    o.append(poly(curve(lambda t: -math.exp(-0.4 * t), 0, 10, X, Y), RED, 1.4, "5 4"))
    o.append(poly(curve(lambda t: math.exp(-0.4 * t) * math.sin(3 * t), 0, 10, X, Y, 400), BLUE, 2.2))
    o.append(note(X(2.8), Y(0.5), "envelope ± e^(−at)", 11, color=RED, anchor="start"))
    o.append(note(X(5.5), Y(-0.55), "the sine swings inside the shrinking envelope", 11, color=BLUE, anchor="start"))
    o.append(lines(340, 228, ["sin ωt ↔ ω/(s² + ω²).   Multiply by e^(−at) ↔ replace s by s + a:   ω/((s + a)² + ω²)."], 11))
    wsvg("ct1-damped-sine", 690, 245, o)


def fig_fvt_fail():
    o = [title(345, 16, "When the final value theorem can be trusted")]
    panels = [
        ("F(s) = 2/(s(s + 2))", lambda t: 1 - math.exp(-2 * t), "settles at 1", "FVT: 1  ✓ correct", GREEN, 0, 1.4),
        ("F(s) = 1/(s − 1)", lambda t: math.exp(t), "grows without limit", "FVT: 0  ✗ wrong", RED, 0, 6),
        ("F(s) = 2/(s² + 4)", lambda t: math.sin(2 * t), "swings for ever", "FVT: 0  ✗ wrong", RED, -1.2, 1.2),
    ]
    for k, (ttl, f, what, verdict, col, lo, hi) in enumerate(panels):
        x0 = 15 + k * 228
        o.append(note(x0 + 105, 40, ttl, 12))
        X, Y, ax = axes2(x0 + 15, 60, 180, 120, 0, 4 if k != 1 else 1.8, lo, hi, "t", "")
        o += ax
        tm = 4 if k != 1 else 1.8
        o.append(poly(curve(f, 0, tm, X, Y, 200), BLUE, 2.2))
        o.append(note(x0 + 105, 205, what, 11, color=BLUE))
        o.append(note(x0 + 105, 222, verdict, 12, color=col, weight="600"))
    o.append(note(345, 248, "The theorem only reports a final value. It cannot tell you that there is none: check the poles first.", 11))
    wsvg("ct1-fvt-fail", 690, 262, o)


for _f in (fig_laplace_weight, fig_integrator, fig_delay, fig_damped_sine, fig_fvt_fail):
    _f()


# ---------------- Lesson 3: transfer function ----------------
def fig_pz_map():
    o = [title(300, 18, "Pole-zero map of 10(s + 2) / [s²(s + 5)(s² + 2s + 2)]")]
    ox, oy, u = 420, 150, 55
    o += splane(70, 560, 45, 255, ox, oy)
    for k in range(-6, 2):
        if k:
            o.append(cline(ox + k * u, oy - 3, ox + k * u, oy + 3, CC, 1)); o.append(note(ox + k * u, oy + 15, str(k), 11))
    for k in (-1, 1):
        o.append(cline(ox - 3, oy - k * u, ox + 3, oy - k * u, CC, 1)); o.append(note(ox - 8, oy - k * u, f"{k:+d}j".replace("+1j", "j").replace("-1j", "−j"), 11, anchor="end"))
    o.append(xpole(ox, oy)); o.append(note(ox + 12, oy - 18, "double pole at 0", 11, color=RED, anchor="start"))
    o.append(xpole(ox - 5 * u, oy)); o.append(note(ox - 5 * u, oy - 18, "pole −5", 11, color=RED))
    o.append(xpole(ox - u, oy - u)); o.append(xpole(ox - u, oy + u)); o.append(note(ox - u + 12, oy - u - 14, "−1 + j", 11, color=RED, anchor="start"))
    o.append(note(ox - u + 12, oy + u + 14, "−1 − j", 11, color=RED, anchor="start"))
    o.append(ozero(ox - 2 * u, oy)); o.append(note(ox - 2 * u, oy - 18, "zero −2", 11, color=BLUE))
    o.append(rbox(450, 200, 585, 250, GRAY, None, r=6, width=1))
    o.append(xpole(468, 215)); o.append(note(482, 215, "pole: G infinite", 11, anchor="start"))
    o.append(ozero(468, 237)); o.append(note(482, 237, "zero: G = 0", 11, anchor="start"))
    wsvg("ct1-pz-map", 600, 265, o)


def fig_pole_map():
    o = [title(350, 16, "Where a pole sits decides what its part of the response looks like")]
    ox, oy, u = 350, 215, 46
    o += splane(40, 660, 40, 395, ox, oy, lab=False)
    o.append(note(ox - 8, 46, "jω", 12, anchor="end", italic=True)); o.append(note(656, oy - 13, "σ", 12, anchor="end", italic=True))
    o.append(polygon([(ox, 40), (ox, 395), (660, 395), (660, 40)], RED, RED, 0.05, 0.1))
    o.append(polygon([(40, 40), (40, 395), (ox, 395), (ox, 40)], GREEN, GREEN, 0.05, 0.1))
    o.append(note(195, 56, "left half: dies away (stable)", 12, color=GREEN, weight="600"))
    o.append(note(505, 56, "right half: grows (unstable)", 12, color=RED, weight="600"))
    W, H = 78, 46
    items = [
        # (pole positions in units, inset top-left, function, ymin, ymax, colour, caption)
        ([(-5, 0)], (40, 225), lambda t: math.exp(-3 * t), -0.1, 1.1, GREEN, "far left: fast decay"),
        ([(-1.6, 0)], (150, 225), lambda t: math.exp(-0.8 * t), -0.1, 1.1, GREEN, "near: slow decay"),
        ([(0, 0)], (360, 225), lambda t: 0.8, -0.1, 1.1, ORANGE, "at 0: constant"),
        ([(2.6, 0)], (540, 225), lambda t: 0.05 * math.exp(0.85 * t), -0.1, 1.1, RED, "right: grows"),
        ([(-2.6, -2), (-2.6, 2)], (80, 80), lambda t: math.exp(-0.7 * t) * math.cos(4 * t), -1.1, 1.1, GREEN, "decaying swing"),
        ([(0, -2.6), (0, 2.6)], (385, 80), lambda t: math.cos(4 * t), -1.1, 1.1, ORANGE, "on jω axis: steady swing"),
        ([(2.6, -2), (2.6, 2)], (545, 80), lambda t: 0.12 * math.exp(0.6 * t) * math.cos(4 * t), -1.1, 1.1, RED, "growing swing"),
    ]
    for poles, (ix, iy), f, lo, hi, col, cap in items:
        for (a, b) in poles:
            o.append(xpole(ox + a * u, oy - b * u, col))
        o += mini(ix, iy, W, H, f, 3.5, lo, hi, col)
        o.append(note(ix + W / 2, iy + H + 11, cap, 10.5, color=col))
    o.append(note(ox + 2 * u, oy - 2 * u - 14, "", 1))
    o.append(note(350, 412, "Farther left = faster decay. Farther from the real axis = faster swing. Mirror-image (conjugate) pairs give one oscillation.", 11))
    wsvg("ct1-pole-map", 700, 425, o)


def fig_dc_gain():
    o = [title(345, 16, "DC gain: a constant input gives a constant output G(0) times as big")]
    X, Y, ax = axes2(60, 45, 520, 170, 0, 6, 0, 7, "t", "")
    o += ax
    o.append(poly([(X(0), Y(0)), (X(0), Y(6)), (X(6), Y(6))], ORANGE, 2.2, "6 4"))
    o.append(note(X(3), Y(6.4), "input: a constant 6 V (a step of height 6)", 11, color=ORANGE))
    y = lambda t: 1 - (3 * math.exp(-t) - 3 * math.exp(-3 * t) * 1.0 + 0.0) * 0.5 - 0.5 * math.exp(-4 * t) * 1.0 * 0
    y = lambda t: 1 - 1.5 * math.exp(-1.2 * t) + 0.5 * math.exp(-3.6 * t)
    o.append(poly(curve(y, 0, 6, X, Y, 200), BLUE, 2.4))
    o.append(note(X(4.3), Y(1.6), "output settles at 6 × G(0) = 6 × 1/6 = 1 V", 11, color=BLUE))
    o.append(note(X(0) - 6, Y(6), "6", 11, anchor="end")); o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    o.append(lines(345, 240, ["Once everything has settled nothing changes, so every d/dt is 0, and d/dt ↔ s.", "Putting s = 0 in G(s) gives the settled output per unit of constant input."], 11))
    wsvg("ct1-dc-gain", 690, 270, o)


def fig_min_phase():
    o = [title(170, 16, "Angle of the factor at s = jω"), title(520, 16, "Phase of (1 + s) and of (1 − s)")]
    ox, oy, u = 170, 215, 70
    o += splane(40, 300, 40, 240, ox, oy, lab=False)
    o.append(note(296, oy + 14, "σ", 12, anchor="end", italic=True)); o.append(note(ox + 8, 46, "jω", 12, anchor="start", italic=True))
    wv = 2.0
    jx, jy = ox, oy - wv * u
    o.append(fdot(jx, jy, 4)); o.append(note(jx + 8, jy - 4, "s = jω", 11, anchor="start"))
    o.append(ozero(ox - u, oy, BLUE)); o.append(note(ox - u, oy + 18, "−1", 11, color=BLUE))
    o.append(ozero(ox + u, oy, RED)); o.append(note(ox + u, oy + 18, "+1", 11, color=RED))
    o.append(vec(ox - u, oy, jx - 3, jy + 4, BLUE, 2)); o.append(vec(ox + u, oy, jx + 3, jy + 4, RED, 2))
    o.append(path(f"M {ox - u + 30} {oy} A 30 30 0 0 0 {ox - u + 30 * math.cos(math.atan(wv)):.1f} {oy - 30 * math.sin(math.atan(wv)):.1f}", BLUE, 1.4))
    o.append(note(ox - u + 40, oy - 12, "small angle", 10.5, color=BLUE, anchor="start"))
    o.append(path(f"M {ox + u + 26} {oy} A 26 26 0 0 0 {ox + u - 26 * math.cos(math.atan(wv)):.1f} {oy - 26 * math.sin(math.atan(wv)):.1f}", RED, 1.4))
    o.append(note(ox + u + 30, oy - 30, "big angle", 10.5, color=RED, anchor="start"))
    o.append(lines(170, 262, ["Same length (same magnitude),", "very different angle."], 11))
    # right plot
    X, Y, ax = axes2(390, 50, 260, 180, 0, 6, -95, 95, "ω", "phase (°)")
    o += ax
    for v in (90, 45, -45, -90):
        o.append(note(X(0) - 6, Y(v), f"{v:+d}".replace("-", "−"), 10.5, anchor="end"))
        o.append(cline(X(0), Y(v), X(6), Y(v), GRAY, 0.8, "3 3"))
    o.append(poly(curve(lambda w: math.degrees(math.atan(w)), 0, 6, X, Y), BLUE, 2.4))
    o.append(poly(curve(lambda w: -math.degrees(math.atan(w)), 0, 6, X, Y), RED, 2.4))
    o.append(note(X(3.2), Y(60), "1 + s: lead, up to +90°", 11, color=BLUE, anchor="start"))
    o.append(note(X(3.2), Y(-60), "1 − s: lag, down to −90°", 11, color=RED, anchor="start"))
    o.append(lines(520, 262, ["Equal magnitude √(1 + ω²) for both;", "the right-half zero adds lag."], 11))
    wsvg("ct1-min-phase", 700, 290, o)


def fig_nmp_step():
    o = [title(345, 16, "Unit-step responses: zero at −1 vs zero at +1 (same poles −2, −3; DC gain 1)")]
    X, Y, ax = axes2(60, 40, 540, 200, 0, 4, -0.7, 1.5, "t", "output")
    o += ax
    o.append(cline(X(0), Y(1), X(4), Y(1), GRAY, 1, "5 4")); o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    mp = lambda t: 1 + 3 * math.exp(-2 * t) - 4 * math.exp(-3 * t)
    nmp = lambda t: 1 - 9 * math.exp(-2 * t) + 8 * math.exp(-3 * t)
    o.append(poly(curve(mp, 0, 4, X, Y, 300), BLUE, 2.4))
    o.append(poly(curve(nmp, 0, 4, X, Y, 300), RED, 2.4))
    o.append(note(X(0.75), Y(1.32), "6(1 + s)/((s + 2)(s + 3)): rises at once", 11, color=BLUE, anchor="start"))
    o.append(note(X(0.95), Y(-0.45), "6(1 − s)/((s + 2)(s + 3)): first goes the WRONG way", 11, color=RED, anchor="start"))
    tmin = math.log(24 / 18)  # where the NMP response is lowest
    o.append(fdot(X(tmin), Y(nmp(tmin)), 4, RED))
    o.append(lines(345, 270, ["Everyday picture: reversing a car into a parking slot, the front first swings the other way;",
                              "a boiler drum level first falls (shrink) when more cold feed water is let in."], 11))
    wsvg("ct1-nmp-step", 690, 295, o)


for _f in (fig_pz_map, fig_pole_map, fig_dc_gain, fig_min_phase, fig_nmp_step):
    _f()


# ---------------- Lesson 4: block diagrams ----------------
def fig_bd_parts():
    o = []
    o.append(title(85, 18, "Block"))
    b, p = blk(85, 70, "G(s)", w=60, color=BLUE, fill=BLUE); o.append(b)
    o.append(arrowline([(25, 70), p["l"]])); o.append(arrowline([p["r"], (148, 70)]))
    o.append(note(28, 56, "X", 12, italic=True)); o.append(note(142, 56, "GX", 12, italic=True))
    o.append(lines(85, 112, ["output = G × input"], 11))
    o.append(title(255, 18, "Arrow (signal line)"))
    o.append(arrowline([(195, 70), (315, 70)], CC, 2)); o.append(note(255, 56, "X", 12, italic=True))
    o.append(lines(255, 112, ["carries X one way only"], 11))
    o.append(title(425, 18, "Summing point"))
    sm, sp = summer(425, 70, {"l": "+", "b": "−"}, color=ORANGE); o.append(sm)
    o.append(arrowline([(365, 70), sp["l"]])); o.append(note(372, 56, "A", 12, italic=True))
    o.append(arrowline([(425, 110), sp["b"]])); o.append(note(437, 112, "B", 12, italic=True))
    o.append(arrowline([sp["r"], (492, 70)])); o.append(note(478, 56, "A − B", 12, italic=True))
    o.append(lines(425, 140, ["adds or subtracts, by the signs"], 11))
    o.append(title(600, 18, "Take-off point"))
    o.append(arrowline([(540, 70), (665, 70)])); o.append(fdot(590, 70, 4, GREEN))
    o.append(arrowline([(590, 70), (590, 112)], GREEN)); o.append(note(550, 56, "X", 12, italic=True))
    o.append(note(655, 56, "X", 12, italic=True)); o.append(note(602, 112, "X", 12, italic=True, anchor="start"))
    o.append(lines(600, 140, ["copies X; X is not used up"], 11))
    wsvg("ct1-bd-parts", 700, 155, o)


def fig_series_parallel_loop():
    o = []
    # series
    o.append(title(20, 20, "1. Series (cascade): multiply", anchor="start"))
    b1, p1 = blk(120, 60, "G₁", w=50, color=BLUE, fill=BLUE); b2, p2 = blk(220, 60, "G₂", w=50, color=BLUE, fill=BLUE)
    o += [b1, b2, arrowline([(40, 60), p1["l"]]), arrowline([p1["r"], p2["l"]]), arrowline([p2["r"], (300, 60)])]
    o.append(note(48, 46, "X", 12, italic=True)); o.append(note(170, 46, "G₁X", 12, italic=True)); o.append(note(292, 46, "G₂G₁X", 12, italic=True))
    o.append(note(370, 60, "⇒", 22))
    b3, p3 = blk(520, 60, "G₁G₂", w=80, color=PURPLE, fill=PURPLE)
    o += [b3, arrowline([(440, 60), p3["l"]]), arrowline([p3["r"], (620, 60)])]
    # parallel
    o.append(title(20, 115, "2. Parallel (same input, outputs added): add", anchor="start"))
    y0 = 190
    o.append(cline(40, y0, 90, y0)); o.append(fdot(90, y0, 3.5))
    b1, p1 = blk(170, y0 - 35, "G₁", w=50, color=BLUE, fill=BLUE); b2, p2 = blk(170, y0 + 35, "G₂", w=50, color=BLUE, fill=BLUE)
    o += [b1, b2, arrowline([(90, y0), (90, y0 - 35), p1["l"]]), arrowline([(90, y0), (90, y0 + 35), p2["l"]])]
    sm, sp = summer(260, y0, {"t": "+", "b": "±"}); o.append(sm)
    o += [arrowline([p1["r"], (260, y0 - 35), sp["t"]]), arrowline([p2["r"], (260, y0 + 35), sp["b"]]), arrowline([sp["r"], (310, y0)])]
    o.append(note(48, y0 - 14, "X", 12, italic=True))
    o.append(note(370, y0, "⇒", 22))
    b3, p3 = blk(520, y0, "G₁ ± G₂", w=90, color=PURPLE, fill=PURPLE)
    o += [b3, arrowline([(440, y0), p3["l"]]), arrowline([p3["r"], (620, y0)])]
    # loop
    o.append(title(20, 262, "3. Feedback loop: forward over (1 + loop)", anchor="start"))
    y0 = 310
    sm, sp = summer(90, y0, {"l": "+", "b": "−"}); o.append(sm)
    b1, p1 = blk(180, y0, "G", w=50, color=BLUE, fill=BLUE); b2, p2 = blk(180, y0 + 55, "H", w=50, color=ORANGE, fill=ORANGE)
    o += [b1, b2, arrowline([(30, y0), sp["l"]]), arrowline([sp["r"], p1["l"]]), arrowline([p1["r"], (310, y0)])]
    o.append(fdot(265, y0, 3.5)); o.append(arrowline([(265, y0), (265, y0 + 55), p2["r"]])); o.append(arrowline([p2["l"], (90, y0 + 55), sp["b"]]))
    o.append(note(36, y0 - 14, "R", 12, italic=True)); o.append(note(300, y0 - 14, "C", 12, italic=True))
    o.append(note(370, y0, "⇒", 22))
    b3, p3 = blk(520, y0, "G / (1 + GH)", w=120, color=PURPLE, fill=PURPLE)
    o += [b3, arrowline([(440, y0), p3["l"]]), arrowline([p3["r"], (620, y0)])]
    o.append(note(520, y0 + 40, "(1 − GH for positive feedback)", 11))
    wsvg("ct1-series-parallel-loop", 660, 385, o)


def _move_fig(name, ttl, before, after, check):
    o = [title(345, 16, ttl)]
    o.append(note(170, 40, "before", 12, color=GRAY, weight="600")); o.append(note(520, 40, "after", 12, color=GRAY, weight="600"))
    o.append(cline(345, 35, 345, 150, GRAY, 1, "4 4"))
    o += before(0) + after(350)
    o.append(lines(345, 168, check, 11.5, color=GREEN))
    wsvg(name, 690, 170 + 15 * len(check), o)


def fig_moves():
    y = 80
    # 1. summing point from after G to before G
    def b1(dx):
        b, p = blk(dx + 110, y, "G", w=46, color=BLUE, fill=BLUE)
        sm, sp = summer(dx + 210, y, {"l": "+", "b": "±"})
        return [b, sm, arrowline([(dx + 30, y), p["l"]]), arrowline([p["r"], sp["l"]]), arrowline([sp["r"], (dx + 300, y)]),
                arrowline([(dx + 210, y + 50), sp["b"]], ORANGE), note(dx + 34, y - 13, "X", 12, italic=True),
                note(dx + 222, y + 50, "Y", 12, italic=True, color=ORANGE, anchor="start"), note(dx + 290, y - 13, "Z", 12, italic=True)]
    def a1(dx):
        sm, sp = summer(dx + 90, y, {"l": "+", "b": "±"})
        b, p = blk(dx + 190, y, "G", w=46, color=BLUE, fill=BLUE)
        b2, p2 = blk(dx + 90, y + 50, "1/G", w=46, color=ORANGE, fill=ORANGE)
        return [sm, b, b2, arrowline([(dx + 25, y), sp["l"]]), arrowline([sp["r"], p["l"]]), arrowline([p["r"], (dx + 300, y)]),
                arrowline([(dx + 160, y + 50), p2["r"]], ORANGE), arrowline([p2["l"], (dx + 50, y + 50), (dx + 50, y + 24), (dx + 90, y + 24), sp["b"]], ORANGE),
                note(dx + 30, y - 13, "X", 12, italic=True), note(dx + 168, y + 50, "Y", 12, italic=True, color=ORANGE, anchor="start"), note(dx + 290, y - 13, "Z", 12, italic=True)]
    _move_fig("ct1-move-sum-back", "Move a summing point BACK, from after G to before G: add 1/G in the side input",
              b1, a1, ["Before: Z = GX ± Y.     After: Z = G(X ± Y/G) = GX ± Y.     Same Z ✓"])

    # 2. summing point from before G to after G
    def b2(dx):
        sm, sp = summer(dx + 90, y, {"l": "+", "b": "±"})
        b, p = blk(dx + 190, y, "G", w=46, color=BLUE, fill=BLUE)
        return [sm, b, arrowline([(dx + 25, y), sp["l"]]), arrowline([sp["r"], p["l"]]), arrowline([p["r"], (dx + 300, y)]),
                arrowline([(dx + 90, y + 50), sp["b"]], ORANGE), note(dx + 30, y - 13, "X", 12, italic=True),
                note(dx + 102, y + 50, "Y", 12, italic=True, color=ORANGE, anchor="start"), note(dx + 290, y - 13, "Z", 12, italic=True)]
    def a2(dx):
        b, p = blk(dx + 110, y, "G", w=46, color=BLUE, fill=BLUE)
        sm, sp = summer(dx + 210, y, {"l": "+", "b": "±"})
        b2, p2 = blk(dx + 140, y + 50, "G", w=46, color=ORANGE, fill=ORANGE)
        return [b, sm, b2, arrowline([(dx + 30, y), p["l"]]), arrowline([p["r"], sp["l"]]), arrowline([sp["r"], (dx + 300, y)]),
                arrowline([(dx + 70, y + 50), p2["l"]], ORANGE), arrowline([p2["r"], (dx + 210, y + 50), sp["b"]], ORANGE),
                note(dx + 34, y - 13, "X", 12, italic=True), note(dx + 66, y + 50, "Y", 12, italic=True, color=ORANGE, anchor="end"), note(dx + 290, y - 13, "Z", 12, italic=True)]
    _move_fig("ct1-move-sum-fwd", "Move a summing point FORWARD, from before G to after G: add G in the side input",
              b2, a2, ["Before: Z = G(X ± Y) = GX ± GY.     After: Z = GX ± GY.     Same Z ✓"])

    # 3. take-off point from after G to before G
    def b3(dx):
        b, p = blk(dx + 110, y, "G", w=46, color=BLUE, fill=BLUE)
        return [b, arrowline([(dx + 30, y), p["l"]]), arrowline([p["r"], (dx + 300, y)]), fdot(dx + 220, y, 4, GREEN),
                arrowline([(dx + 220, y), (dx + 220, y + 50)], GREEN), note(dx + 34, y - 13, "X", 12, italic=True),
                note(dx + 290, y - 13, "Z", 12, italic=True), note(dx + 232, y + 46, "B", 12, italic=True, color=GREEN, anchor="start")]
    def a3(dx):
        b, p = blk(dx + 190, y, "G", w=46, color=BLUE, fill=BLUE)
        b2, p2 = blk(dx + 190, y + 50, "G", w=46, color=GREEN, fill=GREEN)
        return [b, b2, arrowline([(dx + 30, y), p["l"]]), arrowline([p["r"], (dx + 300, y)]), fdot(dx + 100, y, 4, GREEN),
                arrowline([(dx + 100, y), (dx + 100, y + 50), p2["l"]], GREEN), arrowline([p2["r"], (dx + 270, y + 50)], GREEN),
                note(dx + 34, y - 13, "X", 12, italic=True), note(dx + 290, y - 13, "Z", 12, italic=True), note(dx + 280, y + 50, "B", 12, italic=True, color=GREEN, anchor="start")]
    _move_fig("ct1-move-take-back", "Move a take-off point BACK, from after G to before G: add G in the taken-off line",
              b3, a3, ["Before: B = Z = GX.     After: B = G × X = GX.     Same B, and Z is untouched ✓"])

    # 4. take-off point from before G to after G
    def b4(dx):
        b, p = blk(dx + 190, y, "G", w=46, color=BLUE, fill=BLUE)
        return [b, arrowline([(dx + 30, y), p["l"]]), arrowline([p["r"], (dx + 300, y)]), fdot(dx + 100, y, 4, GREEN),
                arrowline([(dx + 100, y), (dx + 100, y + 50)], GREEN), note(dx + 34, y - 13, "X", 12, italic=True),
                note(dx + 290, y - 13, "Z", 12, italic=True), note(dx + 112, y + 46, "B", 12, italic=True, color=GREEN, anchor="start")]
    def a4(dx):
        b, p = blk(dx + 110, y, "G", w=46, color=BLUE, fill=BLUE)
        b2, p2 = blk(dx + 160, y + 50, "1/G", w=46, color=GREEN, fill=GREEN)
        return [b, b2, arrowline([(dx + 30, y), p["l"]]), arrowline([p["r"], (dx + 300, y)]), fdot(dx + 230, y, 4, GREEN),
                arrowline([(dx + 230, y), (dx + 230, y + 50), p2["r"]], GREEN), arrowline([p2["l"], (dx + 90, y + 50)], GREEN),
                note(dx + 34, y - 13, "X", 12, italic=True), note(dx + 290, y - 13, "Z", 12, italic=True), note(dx + 82, y + 50, "B", 12, italic=True, color=GREEN, anchor="end")]
    _move_fig("ct1-move-take-fwd", "Move a take-off point FORWARD, from before G to after G: add 1/G in the taken-off line",
              b4, a4, ["Before: B = X.     After: B = (GX) × (1/G) = X.     Same B ✓"])


def fig_reduce_steps():
    o = []
    def row(y0, label, up=38):
        o.append(note(15, y0 - up, label, 12, anchor="start", weight="600"))
    # stage 1
    y = 100
    row(y, "Step 1: move the H₁ take-off point from before G₃ to after G₃ (add 1/G₃)", 82)
    s1, q1 = summer(70, y, {"l": "+", "b": "−"}); g1, p1 = blk(150, y, "G₁", w=44); s2, q2 = summer(230, y, {"l": "+", "t": "−"})
    g2, p2 = blk(310, y, "G₂", w=44); g3, p3 = blk(400, y, "G₃", w=44)
    o += [s1, g1, s2, g2, g3, arrowline([(20, y), q1["l"]]), arrowline([q1["r"], p1["l"]]), arrowline([p1["r"], q2["l"]]),
          arrowline([q2["r"], p2["l"]]), arrowline([p2["r"], p3["l"]]), arrowline([p3["r"], (560, y)])]
    o.append(note(26, y - 13, "R", 12, italic=True)); o.append(note(552, y - 13, "C", 12, italic=True))
    o.append(fdot(470, y, 3.5)); h2, ph2 = blk(340, y - 42, "H₂", w=44, color=ORANGE, fill=ORANGE)
    o += [h2, arrowline([(470, y), (470, y - 42), ph2["r"]], ORANGE), arrowline([ph2["l"], (230, y - 42), q2["t"]], ORANGE)]
    o.append(fdot(510, y, 3.5)); h1, ph1 = blk(290, y + 45, "H₁/G₃", w=64, color=GREEN, fill=GREEN)
    o += [h1, arrowline([(510, y), (510, y + 45), ph1["r"]], GREEN), arrowline([ph1["l"], (70, y + 45), q1["b"]], GREEN)]
    o.append(lines(605, y + 30, ["now both loops", "start at C"], 11, color=GREEN))
    # stage 2
    y = 235
    row(y, "Step 2: close the inner loop (G₂G₃ with H₂)")
    s1, q1 = summer(70, y, {"l": "+", "b": "−"}); g1, p1 = blk(150, y, "G₁", w=44)
    gi, pi = blk(330, y, "G₂G₃ / (1 + G₂G₃H₂)", w=180, color=PURPLE, fill=PURPLE)
    o += [s1, g1, gi, arrowline([(20, y), q1["l"]]), arrowline([q1["r"], p1["l"]]), arrowline([p1["r"], pi["l"]]), arrowline([pi["r"], (560, y)])]
    o.append(note(26, y - 13, "R", 12, italic=True)); o.append(note(552, y - 13, "C", 12, italic=True))
    o.append(fdot(500, y, 3.5)); h1, ph1 = blk(290, y + 45, "H₁/G₃", w=64, color=GREEN, fill=GREEN)
    o += [h1, arrowline([(500, y), (500, y + 45), ph1["r"]], GREEN), arrowline([ph1["l"], (70, y + 45), q1["b"]], GREEN)]
    # stage 3
    y = 355
    row(y, "Step 3: series blocks multiply; one loop is left")
    s1, q1 = summer(70, y, {"l": "+", "b": "−"})
    gi, pi = blk(290, y, "G₁G₂G₃ / (1 + G₂G₃H₂)", w=200, color=PURPLE, fill=PURPLE)
    o += [s1, gi, arrowline([(20, y), q1["l"]]), arrowline([q1["r"], pi["l"]]), arrowline([pi["r"], (560, y)])]
    o.append(note(26, y - 13, "R", 12, italic=True)); o.append(note(552, y - 13, "C", 12, italic=True))
    o.append(fdot(500, y, 3.5)); h1, ph1 = blk(290, y + 45, "H₁/G₃", w=64, color=GREEN, fill=GREEN)
    o += [h1, arrowline([(500, y), (500, y + 45), ph1["r"]], GREEN), arrowline([ph1["l"], (70, y + 45), q1["b"]], GREEN)]
    # stage 4
    y = 475
    row(y, "Step 4: close the last loop")
    gi, pi = blk(290, y, "G₁G₂G₃ / (1 + G₂G₃H₂ + G₁G₂H₁)", w=290, color=PURPLE, fill=PURPLE)
    o += [gi, arrowline([(80, y), pi["l"]]), arrowline([pi["r"], (520, y)])]
    o.append(note(86, y - 13, "R", 12, italic=True)); o.append(note(512, y - 13, "C", 12, italic=True))
    wsvg("ct1-reduce-steps", 690, 505, o)


def fig_disturbance_bd():
    o = [title(330, 16, "A disturbance D entering between G₁ and G₂ (unity feedback)")]
    y = 90
    s1, q1 = summer(90, y, {"l": "+", "b": "−"}); g1, p1 = blk(190, y, "G₁", w=50, color=BLUE, fill=BLUE)
    s2, q2 = summer(290, y, {"l": "+", "t": "+"}, color=RED); g2, p2 = blk(390, y, "G₂", w=50, color=BLUE, fill=BLUE)
    o += [s1, g1, s2, g2, arrowline([(30, y), q1["l"]]), arrowline([q1["r"], p1["l"]]), arrowline([p1["r"], q2["l"]]),
          arrowline([q2["r"], p2["l"]]), arrowline([p2["r"], (540, y)]), arrowline([(290, 40), q2["t"]], RED)]
    o.append(note(36, y - 13, "R", 12, italic=True)); o.append(note(532, y - 13, "C", 12, italic=True))
    o.append(note(302, 40, "D (load torque, wind, load current)", 11, color=RED, anchor="start"))
    o.append(fdot(480, y, 3.5)); o.append(arrowline([(480, y), (480, y + 50), (90, y + 50), q1["b"]]))
    o.append(note(140, y - 12, "E", 12, italic=True))
    o.append(lines(330, 170, ["C = [G₁G₂/(1 + G₁G₂)] R + [G₂/(1 + G₁G₂)] D", "a big G₁ (before the disturbance) shrinks the D term"], 12))
    wsvg("ct1-disturbance-bd", 660, 200, o)


for _f in (fig_bd_parts, fig_series_parallel_loop, fig_moves, fig_reduce_steps, fig_disturbance_bd):
    _f()


def fig_feedforward_ex():
    o = []
    y = 100
    o.append(note(30, 86, "R", 12, italic=True))
    o.append(cline(20, y, 80, y)); o.append(fdot(80, y, 3.5))
    s1, q1 = summer(140, y, {"l": "+", "b": "−"}); g1, p1 = blk(240, y, "1/s", w=50, color=BLUE, fill=BLUE)
    s2, q2 = summer(350, y, {"l": "+", "t": "+"}); g2, p2 = blk(260, 40, "2", w=40, color=ORANGE, fill=ORANGE)
    o += [s1, g1, s2, g2, arrowline([(80, y), q1["l"]]), arrowline([q1["r"], p1["l"]]), arrowline([p1["r"], q2["l"]]),
          arrowline([q2["r"], (480, y)]), arrowline([(80, y), (80, 40), p2["l"]], ORANGE), arrowline([p2["r"], (350, 40), q2["t"]], ORANGE)]
    o.append(fdot(430, y, 3.5)); o.append(arrowline([(430, y), (430, 150), (140, 150), q1["b"]]))
    o.append(note(472, 86, "C", 12, italic=True)); o.append(note(185, 88, "E = R − C", 11, italic=True))
    o.append(note(300, 86, "E/s", 11, italic=True)); o.append(note(305, 28, "2R (feed-forward)", 11, color=ORANGE, anchor="start"))
    o.append(note(255, 172, "one equation per summing point: E = R − C, and C = E/s + 2R", 11, color=GREEN))
    wsvg("ct1-feedforward-ex", 520, 185, o)


fig_feedforward_ex()


# ---------------- Lesson 5: signal flow graphs ----------------
def sfg(nodes, branches, labels=None, ncolor=None):
    """nodes: {name: (x, y)}; branches: (from, to, gain, bend, colour[, lpos]); labels: {name: (text, pos)}."""
    o = []
    for b in branches:
        fr, to, g, bend, col = b[:5]
        lp = b[5] if len(b) > 5 else None
        o.append(cbranch(nodes[fr], nodes[to], g, bend, col, lp))
    for k, (x, y) in nodes.items():
        lab = (labels or {}).get(k)
        col = (ncolor or {}).get(k, CC)
        o.append(snode(x, y, lab[0] if lab else None, lab[1] if lab else "above", col))
    return o


def fig_sfg_node_rule():
    o = [title(160, 16, "Block → branch"), title(510, 16, "A node adds what comes IN")]
    b, p = blk(160, 60, "G", w=50, color=BLUE, fill=BLUE)
    o += [b, arrowline([(70, 60), p["l"]]), arrowline([p["r"], (250, 60)])]
    o.append(note(72, 46, "x₁", 12, italic=True)); o.append(note(244, 46, "x₂", 12, italic=True))
    o.append(note(160, 98, "becomes", 11, color=GRAY))
    o += sfg({"a": (80, 135), "b": (240, 135)}, [("a", "b", "G", 0, BLUE)], {"a": ("x₁", "left"), "b": ("x₂", "right")})
    o.append(note(160, 170, "x₂ = G x₁", 12, color=BLUE))
    nodes = {"x1": (380, 60), "x2": (380, 160), "x3": (520, 110), "x4": (650, 110)}
    o += sfg(nodes, [("x1", "x3", "a", 0, ORANGE, (440, 72)), ("x2", "x3", "b", 0, ORANGE, (440, 150)), ("x3", "x4", "c", 0, GRAY)],
             {"x1": ("x₁", "left"), "x2": ("x₂", "left"), "x3": ("x₃", "above"), "x4": ("x₄", "right")})
    o.append(note(520, 175, "x₃ = a x₁ + b x₂", 12, color=ORANGE, weight="600"))
    o.append(note(520, 193, "(the outgoing branch c does not change x₃; x₄ = c x₃)", 11))
    wsvg("ct1-sfg-node-rule", 700, 205, o)


def fig_bd_to_sfg():
    o = [title(330, 16, "From a block diagram to a signal flow graph")]
    y = 70
    sm, sp = summer(130, y, {"l": "+", "b": "−"}, color=ORANGE)
    g, pg = blk(260, y, "G", w=50, color=BLUE, fill=BLUE); h, ph = blk(260, y + 50, "H", w=50, color=GREEN, fill=GREEN)
    o += [sm, g, h, arrowline([(50, y), sp["l"]]), arrowline([sp["r"], pg["l"]]), arrowline([pg["r"], (440, y)]),
          fdot(380, y, 3.5), arrowline([(380, y), (380, y + 50), ph["r"]]), arrowline([ph["l"], (130, y + 50), sp["b"]])]
    o.append(note(56, y - 13, "R", 12, italic=True)); o.append(note(180, y - 13, "E", 12, italic=True, color=ORANGE)); o.append(note(432, y - 13, "C", 12, italic=True))
    o.append(vec(560, y - 10, 560, y + 60, GRAY, 2.5, head=12))
    yy = 225
    nodes = {"R": (60, yy), "E": (180, yy), "C": (340, yy), "Co": (440, yy)}
    o += sfg(nodes, [("R", "E", "1", 0, CC), ("E", "C", "G", 0, BLUE), ("C", "Co", "1", 0, CC), ("C", "E", "−H", 34, GREEN)],
             {"R": ("R", "above"), "E": ("E", "above"), "C": ("C", "above"), "Co": ("C", "above")}, {"E": ORANGE})
    o.append(lines(560, 175, ["summing-point output → node", "block → branch with its gain", "the − sign goes into the gain: −H",
                              "extra unit branch makes C an", "output node (only arrows in)"], 11, anchor="middle", gap=16))
    o.append(cline(470, 168, 470, 245, GRAY, 1))
    wsvg("ct1-bd-to-sfg", 660, 285, o)


def fig_sfg_paths_loops():
    o = []
    nodes = {"R": (50, 0), "e1": (150, 0), "e2": (270, 0), "x": (390, 0), "C": (510, 0), "Co": (610, 0)}
    def shift(dy):
        return {k: (x, y + dy) for k, (x, y) in nodes.items()}
    labs = {"R": ("R", "left"), "Co": ("C", "right"), "e1": ("e₁", "above"), "e2": ("e₂", "above"), "x": ("x", "above"), "C": ("c", "above")}
    # panel a
    o.append(title(20, 18, "(a) The forward path: R → e₁ → e₂ → x → c → C, gain P₁ = G₁G₂G₃", anchor="start"))
    n = shift(95)
    o += sfg(n, [("R", "e1", "1", 0, BLUE), ("e1", "e2", "G₁", 0, BLUE), ("e2", "x", "G₂", 0, BLUE), ("x", "C", "G₃", 0, BLUE),
                 ("C", "Co", "1", 0, BLUE), ("C", "e2", "−H₂", 40, GRAY), ("x", "e1", "−H₁", -40, GRAY)], labs)
    # panel b
    o.append(title(20, 205, "(b) The two loops: L₁ = −G₂G₃H₂ (red), L₂ = −G₁G₂H₁ (green); they share e₂ and x, so they touch", anchor="start"))
    n = shift(285)
    o += sfg(n, [("R", "e1", "1", 0, GRAY), ("e1", "e2", "G₁", 0, GREEN, (210, 270)), ("e2", "x", "G₂", 0, PURPLE, (330, 270)), ("x", "C", "G₃", 0, RED, (450, 270)),
                 ("C", "Co", "1", 0, GRAY), ("C", "e2", "−H₂", 40, RED), ("x", "e1", "−H₁", -40, GREEN)], labs)
    o.append(note(330, 352, "the G₂ branch (purple) belongs to both loops", 11, color=PURPLE))
    wsvg("ct1-sfg-paths-loops", 690, 365, o)


def fig_sfg_nontouching():
    o = [title(345, 16, "Non-touching loops share no node")]
    y = 120
    xs = [40, 140, 240, 340, 440, 540, 640]
    names = ["R", "a", "b", "c", "d", "e", "C"]
    nodes = {k: (x, y) for k, x in zip(names, xs)}
    br = [("R", "a", "1", 0, GRAY), ("a", "b", "G₁", 0, RED, (190, 135)), ("b", "c", "G₂", 0, PURPLE, (290, 135)), ("c", "d", "G₃", 0, GREEN, (390, 135)),
          ("d", "e", "G₄", 0, GRAY, (490, 135)), ("e", "C", "1", 0, GRAY),
          ("b", "a", "−H₁", -36, RED), ("d", "c", "−H₃", -36, GREEN), ("d", "b", "−H₂", 46, PURPLE)]
    o += sfg(nodes, br, {"R": ("R", "left"), "C": ("C", "right"), "a": ("a", "above"), "b": ("b", "above"), "c": ("c", "above"), "d": ("d", "above"), "e": ("e", "above")})
    o.append(note(150, 52, "L₁ = −G₁H₁ (nodes a, b)", 11, color=RED))
    o.append(note(470, 52, "L₂ = −G₃H₃ (nodes c, d)", 11, color=GREEN))
    o.append(note(345, 232, "L₃ = −G₂G₃H₂ (nodes b, c, d): touches both", 11, color=PURPLE))
    o.append(lines(345, 262, ["L₁ and L₂ have no node in common: they are NON-TOUCHING, so the pair L₁L₂ appears in Δ.",
                              "L₃ shares b with L₁ and c, d with L₂: no pair with L₃."], 11))
    wsvg("ct1-sfg-nontouching", 690, 292, o)


def fig_mason_cascade():
    o = [title(345, 16, "Two separate loops in series: where the product term comes from")]
    y = 70
    def loop(x0, g, h):
        sm, sp = summer(x0, y, {"l": "+", "b": "−"})
        b1, p1 = blk(x0 + 70, y, g, w=40, color=BLUE, fill=BLUE); b2, p2 = blk(x0 + 70, y + 44, h, w=40, color=ORANGE, fill=ORANGE)
        return [sm, b1, b2, arrowline([sp["r"], p1["l"]]), fdot(x0 + 130, y, 3.2), arrowline([(x0 + 130, y), (x0 + 130, y + 44), p2["r"]]),
                arrowline([p2["l"], (x0, y + 44), sp["b"]])], sp, p1
    a, sa, pa = loop(90, "G₁", "H₁"); b, sb, pb = loop(330, "G₂", "H₂")
    o += a + b
    o += [arrowline([(30, y), sa["l"]]), arrowline([(pa["r"][0], y), sb["l"]]), arrowline([(pb["r"][0], y), (560, y)])]
    o.append(note(36, y - 13, "R", 12, italic=True)); o.append(note(552, y - 13, "C", 12, italic=True))
    o.append(lines(610, 72, ["G₁/(1 + G₁H₁)", "× G₂/(1 + G₂H₂)"], 11, color=PURPLE))
    yy = 205
    nodes = {"R": (40, yy), "a": (130, yy), "b": (240, yy), "c": (340, yy), "d": (450, yy), "C": (550, yy)}
    o += sfg(nodes, [("R", "a", "1", 0, GRAY), ("a", "b", "G₁", 0, RED), ("b", "c", "1", 0, GRAY), ("c", "d", "G₂", 0, GREEN),
                     ("d", "C", "1", 0, GRAY), ("b", "a", "−H₁", -34, RED), ("d", "c", "−H₂", -34, GREEN)],
             {"R": ("R", "left"), "C": ("C", "right")})
    o.append(note(185, 238, "L₁ = −G₁H₁", 11, color=RED)); o.append(note(395, 238, "L₂ = −G₂H₂", 11, color=GREEN))
    o.append(lines(345, 290, ["Multiply out (1 + G₁H₁)(1 + G₂H₂) = 1 + G₁H₁ + G₂H₂ + G₁H₁G₂H₂.",
                              "The last term, L₁ × L₂, is the 'pair of non-touching loops' term of Mason's Δ."], 11.5))
    wsvg("ct1-mason-cascade", 700, 320, o)


def fig_delta_k():
    o = [title(345, 16, "Δₖ: keep only the loops that path k does NOT touch")]
    y = 150
    nodes = {"R": (50, y), "a": (160, y), "b": (290, y), "c": (420, y), "C": (540, y), "Co": (640, y)}
    o += sfg(nodes, [("R", "a", "1", 0, BLUE), ("a", "b", "G₁", 0, BLUE), ("b", "c", "G₂", 0, BLUE), ("c", "C", "1", 0, BLUE),
                     ("C", "Co", "1", 0, CC), ("c", "b", "−H₁", -34, RED), ("R", "C", "G₃", 70, GREEN)],
             {"R": ("R", "left"), "Co": ("C", "right"), "a": ("a", "below"), "b": ("b", "above"), "c": ("c", "above"), "C": ("", "above")})
    o.append(note(300, 55, "path P₂ = G₃ (green): uses only the nodes R and the output", 11, color=GREEN))
    o.append(note(230, 182, "path P₁ = G₁G₂ (blue) passes b and c", 11, color=BLUE, anchor="end"))
    o.append(note(355, 207, "loop L₁ = −G₂H₁ (red) on b, c", 11, color=RED))
    o.append(lines(345, 240, ["P₁ touches L₁, so Δ₁ = 1.   P₂ does not touch L₁, so Δ₂ = 1 − L₁ = 1 + G₂H₁.",
                              "T = [G₁G₂ + G₃(1 + G₂H₁)] / (1 + G₂H₁) = G₁G₂/(1 + G₂H₁) + G₃: the loop still acts on P₁, never on P₂."], 11.5))
    wsvg("ct1-delta-k", 690, 270, o)


for _f in (fig_sfg_node_rule, fig_bd_to_sfg, fig_sfg_paths_loops, fig_sfg_nontouching, fig_mason_cascade, fig_delta_k):
    _f()


# ---------------- Lesson 6: effects of feedback ----------------
def fig_bw_pole():
    o = [title(165, 16, "Feedback moves the pole left"), title(520, 16, "Step responses, each scaled to end at 1")]
    ox, oy, u = 290, 120, 21
    o += splane(20, 320, 40, 200, ox, oy, lab=False)
    o.append(note(316, oy + 14, "σ", 12, anchor="end", italic=True)); o.append(note(ox + 8, 46, "jω", 12, anchor="start", italic=True))
    o.append(xpole(ox - u, oy, GRAY)); o.append(note(ox - u, oy + 20, "−a", 11, color=GRAY))
    o.append(xpole(ox - 11 * u, oy, BLUE)); o.append(note(ox - 11 * u, oy + 20, "−(a + K)", 11, color=BLUE))
    o.append(vec(ox - u - 10, oy - 18, ox - 11 * u + 10, oy - 18, BLUE, 1.8)); o.append(note(ox - 6 * u, oy - 32, "closing the loop", 11, color=BLUE))
    o.append(lines(165, 175, ["open loop K/(s + a): pole at −a", "closed loop K/(s + a + K): pole at −(a + K)"], 11))
    X, Y, ax = axes2(390, 40, 250, 150, 0, 4, 0, 1.15, "t (s)", "")
    o += ax
    o.append(cline(X(0), Y(1), X(4), Y(1), GRAY, 1, "4 3")); o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    o.append(poly(curve(lambda t: 1 - math.exp(-t), 0, 4, X, Y), GRAY, 2.2))
    o.append(poly(curve(lambda t: 1 - math.exp(-11 * t), 0, 4, X, Y, 400), BLUE, 2.4))
    o.append(note(X(1.5), Y(0.5), "open loop: τ = 1/a = 1 s", 11, color=GRAY, anchor="start"))
    o.append(note(X(0.35), Y(1.08), "closed loop: τ = 1/(a + K) = 0.09 s", 11, color=BLUE, anchor="start"))
    o.append(note(520, 222, "a = 1, K = 10: the closed loop is 11 times faster", 11))
    wsvg("ct1-bw-pole", 690, 235, o)


def fig_bw_freq():
    o = [title(345, 16, "Bandwidth: where the gain falls to 0.707 of its DC value")]
    X, Y, ax = axes2(60, 40, 540, 170, 0, 25, 0, 1.1, "ω (rad/s)", "gain ÷ DC gain")
    o += ax
    o.append(cline(X(0), Y(0.707), X(25), Y(0.707), GRAY, 1, "4 3")); o.append(note(X(0) - 6, Y(0.707), "0.707", 11, anchor="end"))
    o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    o.append(poly(curve(lambda w: 1 / math.sqrt(1 + w * w), 0, 25, X, Y, 300), GRAY, 2.2))
    o.append(poly(curve(lambda w: 11 / math.sqrt(121 + w * w), 0, 25, X, Y, 300), BLUE, 2.4))
    for w, col in ((1, GRAY), (11, BLUE)):
        o.append(cline(X(w), Y(0.707), X(w), Y(0), col, 1.2, "3 3")); o.append(fdot(X(w), Y(0.707), 4, col))
        o.append(note(X(w), Y(0) + 14, f"{w}", 11, color=col))
    o.append(note(X(4), Y(0.4), "open loop 10/(s + 1): bandwidth 1 rad/s", 11, color=GRAY, anchor="start"))
    o.append(note(X(12.5), Y(0.86), "closed loop 10/(s + 11): bandwidth 11 rad/s", 11, color=BLUE, anchor="start"))
    wsvg("ct1-bw-freq", 690, 245, o)


def fig_sens_bars():
    o = [title(345, 16, "Amplifier gain 200 ± 20 % with feedback H = 0.045")]
    x0, x1 = 120, 620
    X = lambda p: x0 + (p + 25) / 50 * (x1 - x0)
    o.append(cline(X(-25), 175, X(25), 175, CC, 1.2))
    for p in (-20, -10, 0, 10, 20):
        o.append(cline(X(p), 171, X(p), 179, CC, 1.2)); o.append(note(X(p), 192, f"{p:+d} %".replace("+0", "0").replace("-", "−"), 11))
    o.append(cline(X(0), 45, X(0), 175, GRAY, 1, "4 3"))
    o.append(rbox(X(-20), 60, X(20), 90, RED, RED, op=0.25, r=3)); o.append(note(15, 75, "open loop", 12, anchor="start", color=RED))
    o.append(note(X(0), 104, "gain 160 to 240: the full ±20 %", 11, color=RED))
    lo, hi = (160 / 8.2 / 20 - 1) * 100, (240 / 11.8 / 20 - 1) * 100
    o.append(rbox(X(lo), 125, X(hi), 155, GREEN, GREEN, op=0.35, r=3)); o.append(note(15, 140, "closed loop", 12, anchor="start", color=GREEN))
    o.append(note(X(hi) + 8, 140, "19.5 to 20.3: about −2.4 % to +1.7 %", 11, color=GREEN, anchor="start"))
    o.append(note(345, 215, "Gain fell 10 times (200 → 20); the spread fell about 10 times too: S = 1/(1 + GH) = 1/10", 11))
    wsvg("ct1-sens-bars", 690, 230, o)


def fig_dist_reject():
    o = [title(345, 16, "Output change caused by a unit step disturbance, D entering before G₂ = 1/(s + 1)")]
    X, Y, ax = axes2(60, 40, 540, 170, 0, 5, 0, 1.1, "t (s)", "change in output")
    o += ax
    for K, col, lab, tl in ((0, RED, "no feedback: change = 1", 3.2), (4, ORANGE, "loop gain 4: change = 1/5", 3.2), (19, GREEN, "loop gain 19: change = 1/20", 3.2)):
        f = lambda t, K=K: (1 - math.exp(-(1 + K) * t)) / (1 + K)
        o.append(poly(curve(f, 0, 5, X, Y, 300), col, 2.4))
        o.append(note(X(tl), Y(f(5)) - 10, lab, 11, color=col, anchor="start"))
    o.append(note(X(0) - 6, Y(1), "1", 11, anchor="end"))
    o.append(note(345, 235, "C_D = G₂D/(1 + G₁G₂): the bigger the loop gain, the smaller (and quicker) the upset", 11))
    wsvg("ct1-dist-reject", 690, 250, o)


def fig_fb_stability():
    o = [title(170, 16, "Stable plant K/(s + 1)³, unity feedback"), title(520, 16, "Unstable plant 1/(s − 1)")]
    X, Y, ax = axes2(30, 45, 260, 170, 0, 12, -1.6, 2.6, "t", "")
    o += ax
    for K, col, lab in ((2, GREEN, "K = 2: settles"), (12, RED, "K = 12: grows (unstable)")):
        ts, xs = rk4(lambda t, x, K=K: [x[1], x[2], K * 1 - (1 + K) * x[0] - 3 * x[1] - 3 * x[2]], [0, 0, 0], 12, 0.005)
        pts = []
        for t, x in zip(ts[::4], xs[::4]):
            if not (-1.6 <= x[0] <= 2.6):
                break
            pts.append((X(t), Y(x[0])))
        o.append(poly(pts, col, 2.2))
    o.append(note(X(9.3), Y(1.05), "K = 2: settles", 11, color=GREEN))
    o.append(note(X(0.3), Y(-1.35), "K = 12: swings grow", 11, color=RED, anchor="start"))
    o.append(lines(170, 250, ["Too much gain: the loop over-corrects.", "Here the limit is K = 8 (Chapter 3)."], 11))
    X, Y, ax = axes2(390, 45, 250, 170, 0, 3, 0, 4, "t", "")
    o += ax
    o.append(poly(curve(lambda t: math.exp(t) - 1, 0, math.log(5), X, Y), RED, 2.2))
    o.append(note(X(1.7), Y(3.8), "open loop: e^t − 1 runs away", 11, color=RED, anchor="start"))
    o.append(poly(curve(lambda t: 1.5 * (1 - math.exp(-2 * t)), 0, 3, X, Y), GREEN, 2.4))
    o.append(note(X(1.25), Y(2.0), "with feedback K = 3:", 11, color=GREEN, anchor="start")); o.append(note(X(1.25), Y(1.75), "pole 1 − K = −2", 11, color=GREEN, anchor="start"))
    o.append(lines(520, 250, ["Feedback pulls the pole from +1", "into the left half: now it is stable."], 11))
    wsvg("ct1-fb-stability", 690, 275, o)


for _f in (fig_bw_pole, fig_bw_freq, fig_sens_bars, fig_dist_reject, fig_fb_stability):
    _f()


# ---------------- Lesson 7: analogous systems ----------------
def hatch_wall(x, y1, y2, side="left"):
    o = [cline(x, y1, x, y2, CC, 2.2)]
    k = y1
    while k < y2:
        if side == "left":
            o.append(cline(x, k + 8, x - 8, k, CC, 1))
        else:
            o.append(cline(x, k, x + 8, k + 8, CC, 1))
        k += 10
    return o


def spring_h(x1, x2, y, n=7, amp=8, color=CC):
    pts = [(x1, y), (x1 + 8, y)]
    L_ = x2 - x1 - 16
    for k in range(1, 2 * n):
        pts.append((x1 + 8 + k * L_ / (2 * n), y + (amp if k % 2 else -amp)))
    pts += [(x2 - 8, y), (x2, y)]
    return poly(pts, color, 1.8)


def damper_h(x1, x2, y, color=CC):
    xm = (x1 + x2) / 2
    return "\n".join([cline(x1, y, xm - 6, y, color, 1.8), cline(xm - 18, y - 12, xm + 14, y - 12, color, 1.8),
                      cline(xm - 18, y + 12, xm + 14, y + 12, color, 1.8), cline(xm - 18, y - 12, xm - 18, y + 12, color, 1.8),
                      cline(xm - 6, y - 8, xm - 6, y + 8, color, 2.4), cline(xm - 6, y, x2, y, color, 1.8)])


def fig_smd():
    o = [title(180, 16, "Spring–mass–damper"), title(530, 16, "Forces on the mass")]
    o += hatch_wall(40, 50, 190)
    o.append(spring_h(40, 200, 85, color=GREEN)); o.append(note(120, 66, "spring K", 12, color=GREEN))
    o.append(damper_h(40, 200, 155, color=ORANGE)); o.append(note(120, 182, "damper B", 12, color=ORANGE))
    o.append(rbox(200, 60, 270, 180, BLUE, BLUE, op=0.15, r=4, width=2)); o.append(note(235, 120, "M", 16, color=BLUE, italic=True))
    o.append(vec(270, 120, 330, 120, RED, 2.4)); o.append(note(338, 120, "F(t)", 13, color=RED, anchor="start", italic=True))
    o.append(cline(235, 58, 235, 40, CC, 1)); o.append(vec(235, 42, 290, 42, CC, 1.4)); o.append(note(298, 42, "x (from rest)", 12, anchor="start", italic=True))
    o.append(note(170, 215, "floor is frictionless; all friction is in the damper", 11))
    # FBD
    o.append(rbox(495, 75, 565, 165, BLUE, BLUE, op=0.15, r=4, width=2)); o.append(note(530, 120, "M", 16, color=BLUE, italic=True))
    o.append(vec(565, 120, 640, 120, RED, 2.4)); o.append(note(645, 120, "F", 13, color=RED, anchor="start", italic=True))
    o.append(vec(495, 95, 420, 95, GREEN, 2.2)); o.append(note(415, 95, "Kx", 13, color=GREEN, anchor="end", italic=True))
    o.append(vec(495, 145, 420, 145, ORANGE, 2.2)); o.append(note(415, 145, "B dx/dt", 13, color=ORANGE, anchor="end", italic=True))
    o.append(note(530, 195, "net force = F − Kx − B dx/dt = M d²x/dt²", 12))
    wsvg("ct1-smd", 690, 230, o)


def fig_rlc_circuits():
    o = [title(170, 16, "Series RLC driven by a voltage v(t)"), title(520, 16, "Parallel RLC driven by a current i(t)")]
    # series
    xl, xr, yt, yb = 50, 290, 60, 200
    o.append(circle(xl, 130, 18)); o.append(note(xl, 124, "+", 12)); o.append(note(xl, 138, "−", 12))
    o.append(note(xl - 24, 130, "v", 13, anchor="end", italic=True))
    o.append(cline(xl, 112, xl, yt)); o.append(cline(xl, yt, 90, yt))
    o.append(resistor_h(90, 150, yt, ORANGE)); o.append(note(120, yt - 18, "R", 13, color=ORANGE, italic=True))
    o.append(cline(150, yt, 170, yt)); o.append(coil_h(170, 240, yt, 4, BLUE)); o.append(note(205, yt - 22, "L", 13, color=BLUE, italic=True))
    o.append(cline(240, yt, xr, yt)); o.append(cline(xr, yt, xr, 125)); o.append(cap_v(xr, 130, GREEN)); o.append(cline(xr, 135, xr, yb))
    o.append(note(xr + 18, 130, "C", 13, color=GREEN, anchor="start", italic=True))
    o.append(cline(xr, yb, xl, yb)); o.append(cline(xl, yb, xl, 148))
    o.append(vec(70, yt + 20, 120, yt + 20, RED, 1.6)); o.append(note(95, yt + 34, "i = dq/dt", 12, color=RED, italic=True))
    o.append(note(170, 228, "one loop, one current: KVL", 11))
    # parallel
    xs, yt, yb = [390, 470, 550, 630], 60, 200
    o.append(circle(xs[0], 130, 18)); o.append(vec(xs[0], 142, xs[0], 118, CC, 1.6)); o.append(note(xs[0] - 24, 130, "i", 13, anchor="end", italic=True))
    o.append(cline(xs[0], 112, xs[0], yt)); o.append(cline(xs[0], 148, xs[0], yb))
    o.append(cline(xs[0], yt, xs[3], yt)); o.append(cline(xs[0], yb, xs[3], yb))
    o.append(cline(xs[1], yt, xs[1], 100)); o.append(resistor_v(xs[1], 100, 160, ORANGE)); o.append(cline(xs[1], 160, xs[1], yb)); o.append(note(xs[1] + 14, 130, "R", 13, color=ORANGE, anchor="start", italic=True))
    o.append(cline(xs[2], yt, xs[2], 95)); o.append(coil_v(xs[2], 95, 165, 4, BLUE)); o.append(cline(xs[2], 165, xs[2], yb)); o.append(note(xs[2] + 22, 130, "L", 13, color=BLUE, anchor="start", italic=True))
    o.append(cline(xs[3], yt, xs[3], 125)); o.append(cap_v(xs[3], 130, GREEN)); o.append(cline(xs[3], 135, xs[3], yb)); o.append(note(xs[3] + 18, 130, "C", 13, color=GREEN, anchor="start", italic=True))
    o.append(fdot(xs[1], yt, 3)); o.append(fdot(xs[2], yt, 3)); o.append(note(510, yt - 14, "node voltage e = dψ/dt", 12, color=RED, italic=True))
    o.append(note(520, 228, "one node pair, one voltage: KCL", 11))
    wsvg("ct1-rlc-circuits", 700, 240, o)


def tank(o, x1, x2, ytop, ybot, level, color=BLUE):
    o.append(poly([(x1, ytop), (x1, ybot), (x2, ybot), (x2, ytop)], CC, 2))
    o.append(rbox(x1 + 1, level, x2 - 1, ybot - 1, color, color, op=0.18, width=0.1))
    o.append(cline(x1 + 1, level, x2 - 1, level, color, 1.4))


def valve(o, x, y, color=ORANGE):
    o.append(polygon([(x - 10, y - 8), (x + 10, y + 8), (x + 10, y - 8), (x - 10, y + 8)], color, color, 0.4, 1.4))
    o.append(cline(x, y, x, y - 16, color, 1.6)); o.append(cline(x - 6, y - 16, x + 6, y - 16, color, 2))


def fig_tank():
    o = [title(345, 16, "A tank draining through a valve")]
    tank(o, 180, 380, 50, 220, 110)
    o.append(arrowline([(120, 40), (270, 40), (270, 95)], BLUE, 2.4)); o.append(note(110, 40, "inflow q_in", 12, color=BLUE, anchor="end"))
    o.append(cline(380, 205, 500, 205, CC, 2)); o.append(cline(380, 219, 500, 219, CC, 2)); valve(o, 440, 212)
    o.append(vec(500, 212, 560, 212, BLUE, 2.4)); o.append(note(566, 212, "q_out", 12, color=BLUE, anchor="start"))
    o.append(note(440, 240, "valve: resistance R = h/q_out", 11, color=ORANGE))
    o.append(vec(160, 219, 160, 112, PURPLE, 1.6)); o.append(vec(160, 112, 160, 219, PURPLE, 1.6)); o.append(note(150, 165, "head h", 12, color=PURPLE, anchor="end"))
    o.append(note(280, 160, "area A = capacitance C", 12, color=BLUE))
    o.append(lines(345, 270, ["Volume stored rises at (inflow − outflow):  A dh/dt = q_in − h/R"], 12))
    wsvg("ct1-tank", 690, 285, o)


def fig_two_tank():
    o = [title(345, 16, "Two tanks in cascade and their electrical twin")]
    tank(o, 110, 250, 50, 190, 85); tank(o, 340, 480, 70, 190, 120)
    o.append(arrowline([(60, 38), (180, 38), (180, 75)], BLUE, 2.4)); o.append(note(55, 38, "q", 12, color=BLUE, anchor="end"))
    o.append(cline(250, 176, 340, 176, CC, 2)); o.append(cline(250, 188, 340, 188, CC, 2)); valve(o, 295, 182)
    o.append(note(295, 205, "R₁", 12, color=ORANGE, italic=True))
    o.append(cline(480, 176, 560, 176, CC, 2)); o.append(cline(480, 188, 560, 188, CC, 2)); valve(o, 520, 182)
    o.append(note(520, 205, "R₂", 12, color=ORANGE, italic=True)); o.append(vec(560, 182, 610, 182, BLUE, 2.2))
    o.append(note(180, 140, "C₁ , h₁", 12, color=BLUE, italic=True)); o.append(note(410, 155, "C₂ , h₂", 12, color=BLUE, italic=True))
    # electrical twin
    y1, y2 = 250, 340
    o.append(circle(90, 295, 16)); o.append(vec(90, 305, 90, 284, CC, 1.6)); o.append(note(66, 295, "q", 12, anchor="end", italic=True))
    o.append(cline(90, 279, 90, y1)); o.append(cline(90, 311, 90, y2)); o.append(cline(90, y1, 260, y1)); o.append(cline(90, y2, 560, y2))
    o.append(cline(180, y1, 180, 290)); o.append(cap_v(180, 295, BLUE)); o.append(cline(180, 300, 180, y2)); o.append(note(198, 295, "C₁", 12, color=BLUE, anchor="start", italic=True))
    o.append(fdot(180, y1, 3)); o.append(note(180, y1 - 14, "h₁", 12, italic=True))
    o.append(resistor_h(260, 330, y1, ORANGE)); o.append(note(295, y1 - 16, "R₁", 12, color=ORANGE, italic=True)); o.append(cline(330, y1, 470, y1))
    o.append(cline(410, y1, 410, 290)); o.append(cap_v(410, 295, BLUE)); o.append(cline(410, 300, 410, y2)); o.append(note(428, 295, "C₂", 12, color=BLUE, anchor="start", italic=True))
    o.append(fdot(410, y1, 3)); o.append(note(410, y1 - 14, "h₂", 12, italic=True))
    o.append(cline(470, y1, 520, y1)); o.append(cline(520, y1, 520, 265)); o.append(resistor_v(520, 265, 325, ORANGE)); o.append(cline(520, 325, 520, y2))
    o.append(note(536, 295, "R₂", 12, color=ORANGE, anchor="start", italic=True))
    o.append(lines(345, 365, ["tank = capacitor to ground (it stores);  pipe or valve = resistor (it restricts);  head = voltage;  flow = current"], 11))
    wsvg("ct1-two-tank", 690, 380, o)


def fig_rotational():
    o = [title(345, 16, "Rotational system: disc on a shaft")]
    o += hatch_wall(60, 70, 170)
    o.append(spring_h(60, 230, 120, n=6, amp=10, color=GREEN)); o.append(note(145, 95, "torsional stiffness K", 12, color=GREEN))
    o.append(cline(230, 120, 520, 120, CC, 3))
    o.append(f'<ellipse cx="380" cy="120" rx="22" ry="70" stroke="{BLUE}" stroke-width="2" fill="{BLUE}" fill-opacity="0.15"/>')
    o.append(note(380, 205, "inertia J", 12, color=BLUE))
    o.append(rbox(270, 108, 320, 132, ORANGE, ORANGE, op=0.3, r=3)); o.append(note(295, 150, "friction B", 12, color=ORANGE))
    o.append(path("M 470 85 A 20 35 0 1 1 470 155", RED, 2)); o.append(head_at(470, 155, math.pi * 0.95, RED))
    o.append(note(500, 70, "torque T", 12, color=RED, anchor="start")); o.append(note(530, 120, "θ, ω = dθ/dt", 12, anchor="start", italic=True))
    o.append(note(345, 235, "T = J d²θ/dt² + B dθ/dt + Kθ   (the same form as F = M d²x/dt² + B dx/dt + Kx)", 12))
    wsvg("ct1-rotational", 690, 250, o)


def fig_gear_train():
    o = [title(345, 16, "A gear train: small gear N₁ (motor side) drives big gear N₂ (load side)")]
    o.append(circle(250, 130, 45, BLUE, BLUE, 0.12, 2)); o.append(circle(385, 130, 90, PURPLE, PURPLE, 0.12, 2))
    o.append(fdot(250, 130, 4)); o.append(fdot(385, 130, 4))
    o.append(note(250, 130 + 22, "N₁ teeth", 11, color=BLUE)); o.append(note(385, 130 + 40, "N₂ teeth", 11, color=PURPLE))
    o.append(note(250, 70, "T₁, θ₁", 12, color=BLUE, italic=True)); o.append(note(470, 52, "T₂, θ₂", 12, color=PURPLE, anchor="start", italic=True))
    o.append(tbox(40, 110, 150, 150, ["motor + J₁"], BLUE, BLUE, 12)); o.append(cline(150, 130, 250, 130, CC, 3))
    o.append(tbox(540, 110, 660, 150, ["load J₂, B₂"], PURPLE, PURPLE, 12)); o.append(cline(385, 130, 540, 130, CC, 3))
    o.append(lines(345, 250, ["Teeth meshing: the same arc passes both gears, so N₁θ₁ = N₂θ₂ (big gear turns less).",
                              "No energy is lost in ideal gears: T₁θ₁ = T₂θ₂, so T₂ = (N₂/N₁) T₁ (big gear gives more torque)."], 11.5))
    wsvg("ct1-gear-train", 700, 280, o)


for _f in (fig_smd, fig_rlc_circuits, fig_tank, fig_two_tank, fig_rotational, fig_gear_train):
    _f()


# ---------------- Lesson 8: chapter map ----------------
def fig_chapter_map():
    o = [title(360, 20, "How the ideas of this chapter connect")]

    def box(x1, y1, x2, y2, head, sub, color):
        o.append(rbox(x1, y1, x2, y2, color, color, 0.12, r=6, width=1.8))
        o.append(note((x1 + x2) / 2, y1 + 22, head, 13, color=color, weight="bold"))
        o.append(note((x1 + x2) / 2, y1 + 44, sub, 11))

    box(250, 40, 470, 100, "1 · Open and closed loop", "feedback measures and corrects", BLUE)
    box(30, 140, 240, 200, "7 · Physical systems", "Newton, KVL, KCL, mass balance", GREEN)
    box(480, 140, 690, 200, "2 · Laplace toolkit", "d/dt becomes s; FVT, IVT", PURPLE)
    box(250, 240, 470, 300, "3 · Transfer function", "G(s): poles, zeros, DC gain G(0)", RED)
    box(30, 340, 240, 400, "4 · Block diagrams", "series, parallel, loop rule", ORANGE)
    box(480, 340, 690, 400, "5 · Signal flow graphs", "Mason's gain formula", TEAL)
    box(250, 440, 470, 500, "6 · Feedback effects", "sensitivity, bandwidth, stability", BLUE)
    # arrows
    o.append(arrowline([(135, 200), (135, 222), (250, 262)], GRAY, 1.6))
    o.append(note(128, 240, "differential equation", 10.5, color=GRAY, anchor="end"))
    o.append(arrowline([(585, 200), (585, 222), (470, 262)], GRAY, 1.6))
    o.append(note(592, 240, "turns it into G(s)", 10.5, color=GRAY, anchor="start"))
    o.append(arrowline([(262, 300), (200, 340)], GRAY, 1.6))
    o.append(arrowline([(458, 300), (520, 340)], GRAY, 1.6))
    o.append(note(360, 324, "each block or branch holds a G(s)", 10.5, color=GRAY))
    o.append(arrowline([(250, 380), (475, 380)], GRAY, 1.4)); o.append(head_at(245, 380, math.pi, GRAY))
    o.append(note(360, 372, "same answer", 10.5, color=GRAY))
    o.append(arrowline([(135, 400), (135, 470), (250, 470)], GRAY, 1.6))
    o.append(note(140, 488, "T = G/(1 + GH)", 11, color=GRAY, italic=True))
    o.append(arrowline([(470, 70), (712, 70), (712, 470), (470, 470)], BLUE, 1.4, dash="5 4"))
    o.append(note(590, 60, "topic 6 explains topic 1's numbers", 10.5, color=BLUE))
    wsvg("ct1-chapter-map", 730, 520, o)


fig_chapter_map()
