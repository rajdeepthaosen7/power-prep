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
