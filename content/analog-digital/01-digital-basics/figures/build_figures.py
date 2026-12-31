"""Concept figures for number systems, gates, Boolean algebra and K-maps (Analog & Digital, Chapter 1).
Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from notekit import *  # noqa: E402,F403

OUT = os.path.dirname(os.path.abspath(__file__))
FIGS = {}


def fig(name, w, h):
    def deco(f):
        FIGS[name] = lambda: save(OUT, name, w, h, f())
        return f
    return deco


@fig("ad1-places", 600, 190)
def _():
    o = [t(20, 24, "base 10", BLUE, anchor="start", bold=True), t(300, 24, "base 2", RED, anchor="start", bold=True)]
    for i, (p, d) in enumerate([("10", "1"), ("1", "1")]):
        x = 60 + i * 70
        o += [t(x + 28, 52, p, size=12), rect(x, 64, 56, 46, BLUE, fill=BLUE, op=0.1, rx=6), t(x + 28, 88, d, BLUE, 22, bold=True)]
    o += [t(130, 136, "10 + 1 = 11")]
    for i, (p, d) in enumerate([("8", "1"), ("4", "0"), ("2", "1"), ("1", "1")]):
        x = 300 + i * 66
        o += [t(x + 28, 52, p, size=12), rect(x, 64, 56, 46, RED, fill=RED, op=0.1, rx=6), t(x + 28, 88, d, RED, 22, bold=True)]
    o += [t(430, 136, "8 + 0 + 2 + 1 = 11"), t(20, 52, "worth", size=12, anchor="start"), t(300, 170, "the amount is the same, only the way of writing it changes", size=12)]
    return o


@fig("ad1-divide", 520, 220)
def _():
    o = []
    for i, (n, q, r) in enumerate([(13, 6, 1), (6, 3, 0), (3, 1, 1), (1, 0, 1)]):
        y = 36 + i * 40
        o += [t(40, y, f"{n} ÷ 2 =", anchor="start"), t(130, y, q, BLUE, 15, bold=True), t(165, y, "remainder", anchor="start", size=12), rect(236, y - 14, 30, 28, RED, fill=RED, op=0.12, rx=5), t(251, y, r, RED, 16, bold=True)]
        o += [t(290, y, ["last bit: odd or even?", "", "", "first bit"][i], size=12, anchor="start")]
        if i < 3:
            o.append(arrow(124, y + 9, 56, y + 30, BLUE, 1.2, head=6))
    o += [arrow(440, 160, 440, 34, GREEN, 2.4), t(452, 90, "read up", GREEN, anchor="start"), t(452, 110, "1101", GREEN, 16, "start", bold=True)]
    return o


@fig("ad1-clock", 560, 330)
def _():
    cx, cy, R = 170, 165, 118
    o = [circle(cx, cy, R)]
    for n in range(16):
        a = 90 - n * 22.5
        v = n if n < 8 else n - 16
        col = GREEN if n == 0 else BLUE if n < 8 else RED
        o += [dot(*pol(cx, cy, R, a), col, 4), t(*pol(cx, cy, R + 26, a), f"{n:04b}", size=11), t(*pol(cx, cy, R - 20, a), str(v).replace("-", "−") if v < 0 else (f"+{v}" if v else "0"), col, 14, bold=True)]
    o += [arc(cx, cy, 62, 88, 60, BLUE, 2, end=True), arc(cx, cy, 62, 92, 120, RED, 2, end=True), t(cx + 34, cy - 38, "+1", BLUE), t(cx - 34, cy - 38, "−1", RED)]
    o += [lines(345, 90, ["One step back from 0000 is 1111."], RED), lines(345, 116, ["So 1111 stands for −1."], RED), lines(345, 156, ["Patterns that begin with 0: 0 to +7.", "Patterns that begin with 1: −8 to −1."]), lines(345, 212, ["Between 0111 and 1000 is the gap:", "crossing it is overflow."], ORANGE)]
    o += [line(*pol(cx, cy, R - 34, -78.75), *pol(cx, cy, R + 40, -78.75), ORANGE, 2.4)]
    return o


def disc(cx, cy, code, title):
    o = [t(cx, 20, title, bold=True)]
    for ring in range(3):
        r1, r2 = 88 - ring * 26, 112 - ring * 26
        for n in range(8):
            if code(n) >> ring & 1:
                a1, a2 = 90 - n * 45, 90 - (n + 1) * 45
                p = [pol(cx, cy, r2, a1 + (a2 - a1) * i / 10) for i in range(11)] + [pol(cx, cy, r1, a2 - (a2 - a1) * i / 10) for i in range(11)]
                o.append(poly(p, INK, 0.5, fill=INK, op=0.75, close=True))
        o += [circle(cx, cy, r1, w=0.8), circle(cx, cy, r2, w=0.8)]
    for n in range(8):
        o += [line(*pol(cx, cy, 36, 90 - n * 45), *pol(cx, cy, 112, 90 - n * 45), w=0.6), t(*pol(cx, cy, 126, 90 - (n + .5) * 45), n, BLUE, 12)]
    o.append(line(*pol(cx, cy, 34, -90), *pol(cx, cy, 116, -90), RED, 4))
    return o


@fig("ad1-gray", 640, 320)
def _():
    return disc(160, 160, lambda n: n, "binary") + disc(480, 160, lambda n: n ^ (n >> 1), "Gray code") + [
        t(160, 300, "3 → 4: 011 → 100, all three rings change", RED), t(480, 300, "3 → 4: 010 → 110, one ring changes", GREEN)]


def lamp(x, y):
    return circle(x, y, 13, ORANGE, 2, fill=ORANGE, op=0.2) + line(x - 9, y - 9, x + 9, y + 9, ORANGE) + line(x - 9, y + 9, x + 9, y - 9, ORANGE)


def sw(x, y, name, vertical=False):
    if vertical:
        return dot(x, y, r=3) + dot(x, y + 32, r=3) + line(x, y + 32, x + 14, y + 4, BLUE, 2.2) + t(x + 24, y + 16, name, BLUE, bold=True)
    return dot(x, y, r=3) + dot(x + 34, y, r=3) + line(x, y, x + 30, y - 14, BLUE, 2.2) + t(x + 16, y - 24, name, BLUE, bold=True)


def cell(x, y1, y2):
    m = (y1 + y2) / 2
    return line(x, y1, x, m - 5) + line(x - 12, m - 5, x + 12, m - 5, w=2) + line(x - 6, m + 5, x + 6, m + 5, w=3.4) + line(x, m + 5, x, y2)


@fig("ad1-switches", 660, 210)
def _():
    o = [cell(20, 70, 160), wire((20, 70), (50, 70)), sw(50, 70, "A"), line(84, 70, 104, 70), sw(104, 70, "B"), wire((138, 70), (180, 70), (180, 102)), lamp(180, 115), wire((180, 128), (180, 160), (20, 160)), t(100, 190, "AND: A and B closed", bold=True)]
    x = 230
    o += [cell(x, 70, 160), wire((x, 70), (x + 50, 70)), wire((x + 30, 70), (x + 30, 110), (x + 50, 110)), sw(x + 50, 70, "A"), sw(x + 50, 110, "B"), wire((x + 84, 70), (x + 150, 70), (x + 150, 102)), wire((x + 84, 110), (x + 110, 110), (x + 110, 70)), lamp(x + 150, 115), wire((x + 150, 128), (x + 150, 160), (x, 160)), t(x + 85, 190, "OR: A or B closed", bold=True)]
    x = 460
    o += [cell(x, 70, 160), line(x, 70, x + 22, 70), zigzag(x + 22, 70, x + 62, 70, 4, 5), wire((x + 62, 70), (x + 165, 70), (x + 165, 102)), lamp(x + 165, 115), wire((x + 165, 128), (x + 165, 160), (x, 160)), line(x + 95, 70, x + 95, 98), sw(x + 95, 98, "A", True), line(x + 95, 130, x + 95, 160), t(x + 90, 190, "NOT: A open, lamp on", bold=True)]
    return o


@fig("ad1-symbols", 660, 200)
def _():
    o = []
    for i, k in enumerate(["AND", "OR", "NOT", "NAND", "NOR", "XOR", "XNOR"]):
        x, y = 40 + (i % 4) * 160, 50 + (i // 4) * 95
        g, ins, out = gate(k, x, y)
        o += [g, t(x + 26, y + 36, k, BLUE, bold=True)]
        o += [t(p[0] - 8, p[1], n, size=12) for p, n in zip(ins, "AB")] + [t(out[0] + 8, y, "Y", size=12)]
    return o


@fig("ad1-nand", 660, 200)
def _():
    o = []
    g, i1, q = gate("NAND", 60, 70)
    o += [g, wire(i1[0], (32, 60), (32, 80), i1[1]), wire((14, 70), (32, 70)), dot(32, 70, r=3), t(8, 70, "A"), t(q[0] + 10, 70, "Ā"), t(70, 140, "NOT: 1 gate", BLUE, bold=True)]
    g, i1, q = gate("NAND", 200, 70)
    g2, i2, q2 = gate("NAND", 290, 70)
    o += [g, g2, wire(q, (266, 70)), wire(i2[0], (266, 60), (266, 80), i2[1]), dot(266, 70, r=3), t(176, 60, "A"), t(176, 80, "B"), t(q2[0] + 14, 70, "AB"), t(270, 140, "AND: 2 gates", BLUE, bold=True)]
    ga, ia, qa = gate("NAND", 440, 45)
    gb, ib, qb = gate("NAND", 440, 125)
    gc, ic, qc = gate("NAND", 550, 85)
    o += [ga, gb, gc]
    for ii, n in ((ia, "A"), (ib, "B")):
        y = (ii[0][1] + ii[1][1]) / 2
        o += [wire(ii[0], (412, ii[0][1]), (412, ii[1][1]), ii[1]), wire((396, y), (412, y)), dot(412, y, r=3), t(388, y, n)]
    o += [wire(qa, (520, 45), (520, 75), ic[0]), wire(qb, (520, 125), (520, 95), ic[1]), t(512, 32, "Ā"), t(512, 140, "B̄"), t(qc[0] + 22, 85, "A+B"), t(500, 175, "OR: 3 gates", BLUE, bold=True)]
    return o


@fig("ad1-nand-nand", 680, 210)
def _():
    o = []
    for j, (a, b, inv, bub, cap) in enumerate([("AND", "OR", (), 0, "AND-OR"), ("AND", "OR", (), 1, "two bubbles on each wire: no change"), ("NAND", "NAND", (), 0, "the same circuit, NAND only")]):
        x = 40 + j * 225
        g1, i1, q1 = gate("NAND" if bub or a == "NAND" else "AND", x, 50)
        g2, i2, q2 = gate("NAND" if bub or a == "NAND" else "AND", x, 130)
        g3, i3, q3 = gate(b, x + 95, 90, inv=(0, 1) if bub else ())
        m = x + 73
        o += [g1, g2, g3, wire(q1, (m, 50), (m, 80), i3[0]), wire(q2, (m, 130), (m, 100), i3[1])]
        o += [t(p[0] - 8, p[1], n, size=12) for p, n in zip(i1 + i2, "ABCD")] + [t(q3[0] + 7, 90, "Y", size=12), t(x + 70, 180, cap, BLUE if j != 1 else ORANGE, 12, bold=True)]
    return o


@fig("ad1-glitch", 560, 220)
def _():
    o = [t(40, 45, "X", bold=True), t(40, 105, "X̄ (late)", bold=True), t(40, 170, "Y = XOR", bold=True)]
    a, b, d, e = 150, 330, 24, 480
    o += [pulse(80, 55, 28, [(80, 0), (a, 1), (b, 0)], e, BLUE), pulse(80, 118, 28, [(80, 1), (a + d, 0), (b + d, 1)], e, RED), pulse(80, 182, 28, [(80, 1), (a, 0), (a + d, 1), (b, 0), (b + d, 1)], e, GREEN, 2.6)]
    for x in (a, a + d, b, b + d):
        o.append(line(x, 18, x, 190, w=0.9, dash=True))
    o += [t(a + d / 2, 204, "10 ns", size=12), t(b + d / 2, 204, "10 ns", size=12), t(a + 104, 72, "for 10 ns both are 1: Y = 0", size=12)]
    return o


@fig("ad1-venn", 600, 210)
def _():
    o = []
    for x, cap, mode in ((130, "AB lies inside A:  A + AB = A", 1), (430, "A and the rest of B:  A + ĀB = A + B", 2)):
        A, B = (x - 32, 90), (x + 32, 90)
        o += [rect(x - 120, 12, 240, 158, sw=1, rx=8)]
        o += [circle(*A, 60, BLUE, 2, fill=BLUE, op=0.22)]
        if mode == 1:
            h = math.degrees(math.acos(32 / 60))
            p = [pol(*A, 60, -h + 2 * h * i / 20) for i in range(21)] + [pol(*B, 60, 180 - h + 2 * h * i / 20) for i in range(21)]
            o += [poly(p, GREEN, 2, fill=GREEN, op=0.5, close=True), t(x, 90, "AB", INK, bold=True)]
        else:
            h = math.degrees(math.acos(32 / 60))
            p = [pol(*B, 60, -(180 - h) + 2 * (180 - h) * i / 40) for i in range(41)] + [pol(*A, 60, h - 2 * h * i / 20) for i in range(21)]
            o += [poly(p, RED, 2, fill=RED, op=0.3, close=True), t(x + 60, 90, "ĀB", RED, bold=True)]
        o += [circle(*B, 60, INK, 1.2), t(x - 70, 90, "A", BLUE, bold=True), t(x + 78, 42, "B"), t(x, 192, cap)]
    return o


@fig("ad1-minmax", 640, 270)
def _():
    o = [t(40, 22, "row", size=12), t(110, 22, "A B C", bold=True), t(180, 22, "F", bold=True)]
    F = [0, 1, 0, 0, 0, 1, 0, 1]
    mn = ["", "ĀB̄C", "", "", "", "AB̄C", "", "ABC"]
    mx = ["A+B+C", "", "A+B̄+C", "A+B̄+C̄", "Ā+B+C", "", "Ā+B̄+C", ""]
    for n in range(8):
        y = 48 + n * 25
        c = GREEN if F[n] else RED
        o += [rect(22, y - 12, 180, 24, c, 0.6, fill=c, op=0.1), t(40, y, n, size=12), t(110, y, " ".join(f"{n:03b}")), t(180, y, F[n], c, 15, bold=True)]
        o += [arrow(206, y, 246, y, c, 1.2, head=6), t(256, y, ("minterm  " + mn[n]) if F[n] else ("maxterm  " + mx[n]), c, anchor="start")]
    o += [lines(440, 90, ["SOP: OR of the green ones.", "Each is 1 in its own row only."], GREEN), lines(440, 160, ["POS: AND of the red ones.", "Each is 0 in its own row only."], RED)]
    return o


@fig("ad1-kmap-numbers", 620, 270)
def _():
    x, y, c = 90, 62, 46
    num = [[f" {n}" for n in r] for r in ((0, 1, 3, 2), (4, 5, 7, 6), (12, 13, 15, 14), (8, 9, 11, 10))]
    o = [kmap(x, y, num, c=c, size=14)]
    o += [rect(x + 2 * c, y - 22, c, 22 + 4 * c, ORANGE, 2, "5 4"), t(x + 2.5 * c, y + 4 * c + 14, "11 comes third", ORANGE, 12)]
    o += [arrow(x + 4 * c + 4, y + 23, x + 4 * c + 34, y + 23, BLUE, 2)]
    o += [lines(340, 80, ["Next to each other: one bit differs.", "So two neighbours lose one letter."]), lines(340, 134, ["Leave on the right, come back on the left:", "2 (0010) and 0 (0000) are neighbours."], BLUE), lines(340, 188, ["The same from bottom to top:", "8 (1000) and 0 (0000)."], GREEN), arrow(x + c / 2, y + 4 * c + 4, x + c / 2, y + 4 * c + 20, GREEN, 2)]
    return o


@fig("ad1-kmap", 680, 300)
def _():
    x, y, c = 110, 60, 50
    ones = lambda r, k: (r in (1, 2) and k in (1, 2)) or (r in (0, 3) and k in (0, 3))
    o = [kmap(x, y, [["1" if ones(r, k) else "0" for k in range(4)] for r in range(4)], c=c), group(x, y, 1, 1, 2, 2, GREEN, c)]
    o += [group(x, y, r, k, 1, 1, BLUE, c, 7) for r in (0, 3) for k in (0, 3)]
    o += [lines(360, 100, ["green square: B = 1 and D = 1 all over,", "A and C change: BD"], GREEN), lines(360, 156, ["blue corners touch across the edges:", "B = 0 and D = 0: B̄D̄"], BLUE), t(360, 214, "F = BD + B̄D̄", anchor="start", size=16, bold=True)]
    return o


@fig("ad1-prime", 620, 210)
def _():
    x, y, c = 90, 66, 48
    o = [kmap(x, y, [["0", "1", "1", "0"], ["0", "0", "1", "1"]], rows=("0", "1"), name="A \\ BC", c=c)]
    o += [group(x, y, 0, 1, 1, 2, GREEN, c), group(x, y, 1, 2, 1, 2, BLUE, c), group(x, y, 0, 2, 2, 1, RED, c, 9)]
    o += [lines(320, 60, ["ĀC: essential. Only it reaches the 1 at 001."], GREEN), lines(320, 92, ["AB: essential. Only it reaches the 1 at 110."], BLUE), lines(320, 124, ["BC: prime, but both its ones", "are covered already. Leave it out."], RED), t(320, 180, "F = ĀC + AB", anchor="start", size=15, bold=True)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
