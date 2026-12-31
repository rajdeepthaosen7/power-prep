"""Concept figures for combinational circuits (Digital, Chapter 2).
Run: python3 build_figures.py [keys]. Shapes: content/tools/notekit.py.
The two q-*.svg files in this folder belong to exam questions and are not built here.
"""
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


def trap(x, y, w, h, label, color=BLUE):
    """A multiplexer: tall side left, short side right; (x, y) = top left."""
    return poly([(x, y), (x + w, y + h * .18), (x + w, y + h * .82), (x, y + h)], color, 2, fill=color, op=0.1, close=True) + t(x + w / 2, y + h / 2, label, color, bold=True)


@fig("ad2-half", 380, 170)
def _():
    g1, i1, o1 = gate("XOR", 190, 50, color=BLUE)
    g2, i2, o2 = gate("AND", 190, 125, color=RED)
    o = [g1, g2, wire((40, 40), i1[0]), wire((40, 60), i1[1]), wire((90, 40), (90, 115), i2[0], dots=[(90, 40)]), wire((120, 60), (120, 135), i2[1], dots=[(120, 60)])]
    o += [t(26, 40, "A"), t(26, 60, "B"), wire(o1, (270, 50)), wire(o2, (270, 125)), t(280, 50, "S: different?", BLUE, anchor="start"), t(280, 125, "C: both 1?", RED, anchor="start")]
    return o


@fig("ad2-full", 520, 210)
def _():
    o = [rect(80, 60, 110, 80, BLUE, 2, fill=BLUE, op=0.1, rx=6), t(135, 92, "half adder", BLUE, bold=True), t(135, 112, "A + B", BLUE, 12), rect(270, 30, 110, 80, GREEN, 2, fill=GREEN, op=0.1, rx=6), t(325, 62, "half adder", GREEN, bold=True), t(325, 82, "… + C_in", GREEN, 12)]
    o += [line(30, 80, 80, 80), line(30, 120, 80, 120), t(20, 80, "A"), t(20, 120, "B"), wire((190, 80), (240, 80), (240, 90), (270, 90)), t(222, 68, "A⊕B", size=12), wire((30, 24), (230, 24), (230, 50), (270, 50)), t(18, 24, "C_in", anchor="middle"), line(380, 50, 450, 50), t(458, 50, "S", GREEN, anchor="start", bold=True)]
    g, i, q = gate("OR", 410, 160, color=RED)
    o += [g, wire((380, 90), (388, 90), (388, 150), i[0]), wire((190, 120), (220, 120), (220, 170), i[1]), t(300, 184, "AB: this column makes a carry", size=12), t(300, 134, "or it passes one on", size=12), t(q[0] + 6, q[1], "C_out", RED, anchor="start", bold=True)]
    return o


@fig("ad2-ripple", 480, 190)
def _():
    o = []
    for k in range(4):
        x = 360 - k * 100
        o += [rect(x, 66, 64, 54, BLUE, 2, fill=BLUE, op=0.1, rx=6), t(x + 32, 93, "FA", BLUE, 15, bold=True), arrow(x + 18, 38, x + 18, 64), arrow(x + 46, 38, x + 46, 64), t(x + 16, 26, f"A_{k}"), t(x + 48, 26, f"B_{k}"), arrow(x + 32, 121, x + 32, 146), t(x + 32, 160, f"S_{k}")]
        o += [arrow(x + 100 if k else x + 96, 93, x + 66, 93, RED, 2.2), t(x + 83, 80, f"C_{k}", RED, 12)]
    o += [arrow(60, 93, 26, 93, RED, 2.2), t(40, 80, "C_4", RED, 12), t(240, 182, "each stage waits for the carry from its right", RED, 12)]
    return o


@fig("ad2-addsub", 480, 230)
def _():
    o = [rect(60, 130, 360, 56, BLUE, 2, fill=BLUE, op=0.1, rx=6), t(240, 158, "4-bit adder", BLUE, 15, bold=True)]
    for k in range(4):
        x = 370 - k * 84
        o += [rect(x - 16, 66, 34, 28, GREEN, 1.8, fill=GREEN, op=0.12, rx=5), t(x + 1, 80, "⊕", GREEN, 18), arrow(x - 6, 36, x - 6, 64), t(x - 6, 24, f"B_{k}"), arrow(x + 1, 95, x + 1, 128), line(x + 10, 48, x + 10, 66, RED), dot(x + 10, 48, RED, 3), arrow(x - 34, 106, x - 34, 128), t(x - 34, 96, f"A_{k}", size=12)]
    o += [line(128, 48, 448, 48, RED, 1.8), line(448, 48, 448, 158, RED, 1.8), arrow(448, 158, 422, 158, RED), t(448, 34, "M", RED, bold=True), t(448, 174, "first carry", RED, 11), arrow(240, 187, 240, 206), t(100, 219, "M = 0: A + B", bold=True, size=12), t(350, 219, "M = 1: A + NOT B + 1 = A − B", bold=True, size=12)]
    return o


@fig("ad2-mux", 400, 250)
def _():
    o = [trap(140, 20, 90, 170, "4 : 1")]
    for k in range(4):
        y = 44 + k * 40
        c = GREEN if k == 2 else INK
        o += [line(60, y, 140, y, c, 2.4 if k == 2 else 1.6), t(44, y, f"I_{k}", c, bold=k == 2), t(152, y, f"{k:02b}", c, 11)]
    o += [line(230, 105, 300, 105, GREEN, 2.4), t(312, 105, "Y = I_2", GREEN, anchor="start", bold=True), line(170, 182, 170, 216, RED, 2), line(200, 176, 200, 216, RED, 2), t(162, 230, "S_1 = 1", RED, 12, "end"), t(206, 230, "S_0 = 0", RED, 12, "start")]
    return o


@fig("ad2-mux-inside", 440, 190)
def _():
    g1, i1, o1 = gate("AND", 200, 50, color=BLUE)
    g2, i2, o2 = gate("AND", 200, 130, color=GREEN)
    g3, i3, o3 = gate("OR", 310, 90)
    n, ni, no = gate("NOT", 110, 60)
    o = [g1, g2, g3, n, wire((40, 40), i1[0]), wire(no, i1[1]), wire((60, 60), ni[0]), wire((60, 60), (60, 140), i2[1], dots=[(60, 60)]), wire((40, 120), i2[0]), wire((36, 60), (60, 60)), wire(o1, i3[0]), wire(o2, i3[1])]
    o += [t(26, 40, "I_0", BLUE), t(24, 60, "S", RED, bold=True), t(26, 120, "I_1", GREEN), t(o3[0] + 8, 90, "Y", anchor="start", bold=True), t(222, 18, "door 0: open when S = 0", BLUE, 12), t(222, 168, "door 1: open when S = 1", GREEN, 12)]
    return o


@fig("ad2-mux-tree", 420, 230)
def _():
    o = [trap(100, 20, 60, 70, "2:1"), trap(100, 116, 60, 70, "2:1"), trap(260, 66, 60, 74, "2:1", GREEN)]
    for k, y in enumerate((38, 72, 134, 168)):
        o += [line(50, y, 100, y), t(36, y, f"I_{k}")]
    o += [wire((160, 55), (210, 55), (210, 86), (260, 86)), wire((160, 151), (210, 151), (210, 120), (260, 120)), line(320, 103, 370, 103), t(380, 103, "Y", bold=True)]
    o += [line(130, 85, 130, 100, RED, 2), line(130, 180, 130, 200, RED, 2), t(140, 103, "S_0", RED, anchor="start"), t(130, 212, "S_0: first round", RED), line(290, 134, 290, 160, RED, 2), t(290, 174, "S_1: final", RED)]
    return o


@fig("ad2-shannon", 480, 280)
def _():
    o = [t(24, 20, "A"), t(50, 20, "B"), t(76, 20, "C"), t(108, 20, "F", bold=True)]
    F = [0, 1, 1, 0, 1, 1, 0, 0]
    names = ["C", "NOT C", "1", "0"]
    cols = [BLUE, RED, GREEN, ORANGE]
    for r in range(8):
        y = 44 + r * 27
        if r % 2 == 0:
            o += [rect(10, y - 13, 116, 53, cols[r // 2], 1.6, fill=cols[r // 2], op=0.1, rx=6), arrow(128, y + 13, 190, y + 13, cols[r // 2]), t(200, y + 14, names[r // 2], cols[r // 2], 14, "start", bold=True), line(256, y + 13, 300, y + 13, cols[r // 2], 1.8), t(312, y + 13, f"I_{r // 2}", cols[r // 2], 12, "start")]
        for k, b in enumerate(f"{r:03b}"):
            o += [t(24 + 26 * k, y, b)]
        o += [t(108, y, F[r], bold=True)]
    o += [poly([(300, 34), (390, 66), (390, 224), (300, 256)], INK, 2, close=True), t(366, 145, "4:1", bold=True), line(390, 145, 440, 145), t(450, 145, "F", bold=True), line(330, 246, 330, 264, w=2), line(360, 236, 360, 264, w=2), t(330, 273, "A", size=12), t(360, 273, "B", size=12)]
    return o


@fig("ad2-decoder", 460, 270)
def _():
    o = [rect(110, 20, 100, 226, BLUE, 2, fill=BLUE, op=0.08, rx=6), t(146, 124, "3 to 8", BLUE, bold=True), t(146, 144, "decoder", BLUE, 12)]
    for k, n in enumerate(("A", "B", "C_in")):
        o += [line(60, 80 + 50 * k, 110, 80 + 50 * k), t(40, 80 + 50 * k, n)]
    ys = [36 + 27 * k for k in range(8)]
    for k, y in enumerate(ys):
        o += [t(198, y, k, size=12)]
        if k == 0:
            o += [line(210, y, 226, y)]
    X = [(1, 250), (2, 262), (4, 274), (7, 286)]
    for (k, x), yy in zip(X, (66, 76, 86, 96)):
        o += [poly([(210, ys[k]), (x, ys[k]), (x, yy), (362, yy)], GREEN, 1.5)]
    Z = [(3, 304), (5, 316), (6, 328), (7, 340)]
    for (k, x), yy in zip(Z, (176, 186, 196, 206)):
        o += [poly([(210, ys[k]), (x, ys[k]), (x, yy), (362, yy)], RED, 1.5)]
    o += [dot(286, ys[7], INK, 3)]
    o += [path("M356 60 q30 0 50 21 q-20 21 -50 21 q12 -21 0 -42 z", GREEN), path("M356 170 q30 0 50 21 q-20 21 -50 21 q12 -21 0 -42 z", RED), line(406, 81, 424, 81), line(406, 191, 424, 191), t(430, 81, "S", GREEN, anchor="start", bold=True), t(428, 191, "C_out", RED, anchor="start", bold=True), t(376, 48, "1, 2, 4, 7", GREEN, 12), t(376, 228, "3, 5, 6, 7", RED, 12)]
    return o


@fig("ad2-compare", 460, 230)
def _():
    o = [box(150, 10, 160, 44, "compare A_1 and B_1", BLUE), box(150, 104, 160, 44, "compare A_0 and B_0", GREEN), arrow(230, 55, 230, 102), t(240, 78, "equal", anchor="start", size=12), arrow(230, 149, 230, 188), t(240, 168, "equal", anchor="start", size=12), t(230, 204, "A = B", bold=True)]
    o += [t(60, 82, "A > B", RED, bold=True), t(400, 82, "A < B", PURPLE, bold=True)]
    o += [arrow(149, 32, 70, 70, RED), arrow(149, 126, 70, 94, RED), arrow(311, 32, 390, 70, PURPLE), arrow(311, 126, 390, 94, PURPLE), t(90, 40, "1, 0", RED, 12), t(370, 40, "0, 1", PURPLE, 12), t(90, 124, "1, 0", RED, 12), t(370, 124, "0, 1", PURPLE, 12)]
    return o


@fig("ad2-analog", 460, 200)
def _():
    o = [poly([(80, 40), (80, 140), (160, 90)], INK, 2, close=True), line(42, 66, 80, 66), line(42, 114, 80, 114), t(20, 66, "V_in", BLUE, anchor="middle"), t(20, 114, "V_ref", RED), t(92, 66, "+", size=16), t(92, 114, "−", size=16), line(160, 90, 190, 90), t(206, 90, "V_o")]
    import math
    pts = [(250 + 2 * i, 60 - 34 * math.sin(i / 14)) for i in range(96)]
    o += [poly(pts, BLUE, 2), line(250, 50, 442, 50, RED, dash=True), t(440, 28, "V_ref", RED, 11, "end")]
    st, last = [], None
    for x, y in pts:
        v = 1 if y < 50 else 0
        if v != last:
            st.append((x, v))
            last = v
    o += [pulse(250, 160, 40, st, 442, GREEN, 2.2), t(238, 120, "1", GREEN), t(238, 160, "0", GREEN), t(346, 184, "one answer, one bit", GREEN, 12)]
    return o


@fig("ad2-parity", 460, 150)
def _():
    o, prev = [], (40, 40)
    o += [t(28, 40, "A"), t(28, 60, "B")]
    for k, n in enumerate(("", "C", "D")):
        x = 100 + k * 120
        g, i, q = gate("XOR", x, 50 + k * 0, color=BLUE)
        o += [g]
        if k == 0:
            o += [wire((40, 40), i[0]), wire((40, 60), i[1])]
        else:
            o += [wire(prev, (prev[0] + 8, prev[1]), (prev[0] + 8, i[0][1]), i[0]), wire((x - 40, 110), (x - 40, i[1][1]), i[1]), t(x - 40, 124, n)]
        prev = q
    o += [t(prev[0] + 6, 50, "odd?", RED, anchor="start", bold=True)]
    return o


@fig("ad2-map", 470, 290)
def _():
    o = [box(10, 14, 130, 40, "half adder", BLUE), box(170, 14, 130, 40, "full adder", BLUE), box(330, 14, 130, 40, "ripple, look-ahead", BLUE, 12), arrow(141, 34, 168, 34), arrow(301, 34, 328, 34)]
    o += [t(155, 68, "room for a carry", size=11), t(315, 68, "copy it, then speed it up", size=11)]
    o += [box(10, 104, 130, 40, "multiplexer", GREEN), box(170, 104, 130, 40, "demultiplexer", GREEN), box(330, 104, 130, 40, "decoder", GREEN), arrow(141, 124, 168, 124), arrow(301, 124, 328, 124), t(155, 158, "turn it round", size=11), t(315, 158, "tie the input to 1", size=11)]
    o += [box(130, 186, 210, 36, "any Boolean function", ORANGE), arrow(75, 146, 150, 184), arrow(395, 146, 320, 184)]
    o += [box(10, 244, 200, 36, "XNOR: equal? comparator", RED, 12), box(260, 244, 200, 36, "XOR: odd? parity, Gray", PURPLE, 12)]
    return o


if __name__ == "__main__":
    for k in sys.argv[1:] or list(FIGS):
        FIGS[k]()
        print("wrote", k)
