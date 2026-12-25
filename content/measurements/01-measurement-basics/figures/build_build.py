"""How each meter of Measurements Ch 1 is built (drawn fresh, narrow enough to read on a phone).
Run: python3 build_build.py [keys]
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import *  # noqa: E402,F401,F403

write = writer(os.path.dirname(os.path.abspath(__file__)))


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def spiral(cx, cy, r0, r1, turns, color, width=1.6, start=0):
    n = int(40 * turns)
    pts = []
    for k in range(n + 1):
        f = k / n
        pts.append(pol(cx, cy, r0 + (r1 - r0) * f, start + 360 * turns * f))
    return poly(pts, color, width)


def scale(cx, cy, r, a0, a1, n, labels=None, color=CC):
    """An arc with n + 1 marks from angle a0 to a1 (degrees)."""
    pts = [pol(cx, cy, r, a0 + (a1 - a0) * k / 40) for k in range(41)]
    o = [poly(pts, color, 1.4)]
    for k in range(n + 1):
        a = a0 + (a1 - a0) * k / n
        x1, y1 = pol(cx, cy, r, a)
        x2, y2 = pol(cx, cy, r + 8, a)
        o.append(cline(x1, y1, x2, y2, color, 1.4))
        if labels:
            x3, y3 = pol(cx, cy, r + 18, a)
            o.append(note(x3, y3, labels[k], 11))
    return "".join(o)


def pole(cx, cy, r, side, color, lab, depth=62, half=62):
    """A magnet pole with a hollow (curved) face; side = -1 left, +1 right."""
    a = math.degrees(math.asin(min(half / r, 1)))
    pts = []
    for k in range(25):
        t = -a + 2 * a * k / 24
        x, y = pol(cx, cy, r, t if side > 0 else 180 - t)
        pts.append((x, y))
    xb = cx + side * (r + depth)
    pts += [(xb, pts[-1][1]), (xb, pts[0][1])]
    return polygon(pts, CC, color, 0.30, 1.4) + ctext(cx + side * (r + depth / 2 + 4), cy, lab, CC, 20, weight="bold")


def balance():
    W, H = 420, 235
    X, Y, p = axes(56, 26, 300, 160, 0, 10, 0, 10)
    o = list(p)
    o.append(note(366, 204, "pointer angle θ", 12, "end"))
    o.append(note(64, 14, "torque", 12, "start"))
    o.append(cline(X(0), Y(6), X(9.6), Y(6), BLUE, 2.4))
    o.append(note(X(0.15), Y(6) - 11, "deflecting torque", 12, "start", BLUE))
    o.append(cline(X(0), Y(0), X(9.4), Y(9.4), ORANGE, 2.4))
    o.append(note(X(8.6), Y(9.7), "spring torque kθ", 12, "end", ORANGE))
    o.append(dot(X(6), Y(6), 5, GREEN))
    o.append(cline(X(6), Y(6), X(6), Y(0), GREEN, 1.3, "5 4"))
    o.append(note(X(6) + 8, Y(2.6), "equal here:", 12, "start", GREEN, "bold"))
    o.append(note(X(6) + 8, Y(2.6) + 15, "the pointer stops", 12, "start", GREEN))
    o.append(note(X(2.2), Y(4.4), "still moving", 11, color=CC))
    o.append(vec(X(1.2), Y(3.7), X(3.2), Y(3.7), CC, 1.4, head=7))
    o.append(note(210, 226, "Twice the current lifts the blue line: the crossing moves right.", 11.5))
    write("me1-balance", svg(W, H, *o))


def target():
    W, H = 420, 192
    o = []
    import random
    random.seed(4)
    data = [(["precise,", "not accurate"], (22, -20), 5), (["accurate", "and precise"], (0, 0), 5), (["neither"], (12, 10), 26)]
    for k, (lab, (dx, dy), sp) in enumerate(data):
        cx, cy = 72 + 138 * k, 72
        for r, c in ((54, None), (36, None), (18, None)):
            o.append(circle(cx, cy, r, CC, None, width=1.2))
        o.append(circle(cx, cy, 6, GREEN, GREEN, 0.9))
        for j in range(5):
            a = j * 72 + 20
            x, y = cx + dx + sp * math.cos(math.radians(a)) * (0.6 + 0.4 * (j % 2)), cy + dy + sp * math.sin(math.radians(a))
            o.append(cline(x - 4, y - 4, x + 4, y + 4, RED, 2) + cline(x - 4, y + 4, x + 4, y - 4, RED, 2))
        o.append(lines(cx, 142, lab, 12, weight="bold"))
    o.append(note(210, 180, "green dot = true value, red crosses = repeated readings", 11.5))
    write("me1-target", svg(W, H, *o))


def pmmc_build():
    W, H = 440, 640
    o = []
    # ---- panel 1: looking along the spindle ----
    cx, cy = 220, 175
    o.append(note(220, 14, "1. Looking along the spindle", 13, weight="bold"))
    o.append(pole(cx, cy, 66, -1, RED, "N"))
    o.append(pole(cx, cy, 66, +1, BLUE, "S"))
    o.append(circle(cx, cy, 44, CC, GRAY, 0.35))
    # radial flux in the gap
    for s in (-1, 1):
        for a in (-36, -18, 0, 18, 36):
            b = a if s > 0 else 180 - a
            x1, y1 = pol(cx, cy, 45 if s > 0 else 65, b)
            x2, y2 = pol(cx, cy, 65 if s > 0 else 45, b)
            o.append(vec(x1, y1, x2, y2, PURPLE, 1.3, head=6))
    tilt = -24     # the coil is turned clockwise from horizontal; the pointer is square to it
    ax, ay = pol(cx, cy, 55, 180 + tilt)
    bx, by = pol(cx, cy, 55, tilt)
    o.append(cline(ax, ay, bx, by, ORANGE, 5))
    for x, y in ((ax, ay), (bx, by)):
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{ORANGE}"/>')
    o.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="2.4" fill="#fff"/>')
    o.append(cline(bx - 3.4, by - 3.4, bx + 3.4, by + 3.4, "#fff", 1.6) + cline(bx - 3.4, by + 3.4, bx + 3.4, by - 3.4, "#fff", 1.6))
    o.append(spiral(cx, cy, 4, 19, 2.6, GREEN, 1.7))
    px, py = pol(cx, cy, 128, 90 + tilt)
    o.append(vec(cx, cy, px, py, CC, 2, head=10))
    o.append(dot(cx, cy, 4))
    o.append(scale(cx, cy, 130, 132, 48, 4, ["0", "1", "2", "3", "4"]))
    o.append(note(70, 60, "uniform scale", 12))
    o.append(note(92, 252, "permanent magnet", 12))
    o.append(note(356, 252, "soft-iron pole pieces", 12))
    o.append(cline(220, 219, 220, 246, CC, 1, "3 3") + note(220, 256, "soft-iron core", 12))
    o.append(note(220, 280, "purple: the field crosses the gap straight (radial)", 12, color=PURPLE))
    o.append(note(220, 297, "orange: the two sides of the coil. Green: spring", 12))
    # ---- panel 2: the moving part from the side ----
    y0 = 330
    o.append(note(220, y0, "2. The moving part, seen from the side", 13, weight="bold"))
    cx = 200
    top, bot = y0 + 95, y0 + 215
    o.append(cline(cx, y0 + 30, cx, top - 2, CC, 3) + cline(cx, bot + 2, cx, y0 + 280, CC, 3))
    o.append(rbox(cx - 52, top, cx + 52, bot, GRAY, GRAY, 0.25, width=9))
    for k in range(3):
        d = 4 * k - 4
        o.append(rbox(cx - 52 + d, top + d, cx + 52 - d, bot - d, ORANGE, None, width=1.8))
    for yy, st in ((y0 + 62, 0), (y0 + 248, 180)):
        n = 90
        pts = []
        for k in range(n + 1):
            f = k / n
            a = math.radians(360 * 2.7 * f + st)
            r = 5 + 27 * f
            pts.append((cx + r * math.cos(a), yy + 0.32 * r * math.sin(a)))
        o.append(poly(pts, GREEN, 2))
        ex, ey = pts[-1]
        o.append(cline(ex, ey, 60, yy + (ey - yy), GREEN, 2) if ex < cx else cline(ex, ey, 60, ey, GREEN, 2, None))
    o.append(vec(40, y0 + 52, 72, y0 + 52, RED, 2) + note(18, y0 + 46, "I in", 12, "start", RED))
    o.append(vec(72, y0 + 262, 40, y0 + 262, RED, 2) + note(18, y0 + 280, "I out", 12, "start", RED))
    o.append(vec(cx, y0 + 34, cx + 112, y0 + 34, CC, 2, head=10))
    o.append(note(cx + 120, y0 + 34, "pointer (aluminium)", 12, "start"))
    o.append(note(cx + 66, y0 + 66, "top spring", 12, "start", GREEN))
    o.append(lines(cx + 66, y0 + 104, ["copper coil, N turns"], 12, "start", ORANGE))
    o.append(lines(cx + 66, y0 + 128, ["wound on an", "aluminium frame", "(the former)"], 12, "start"))
    o.append(note(cx + 66, y0 + 248, "bottom spring", 12, "start", GREEN))
    o.append(vec(cx - 74, bot, cx - 74, top, CC, 1.2, head=7) + vec(cx - 74, top + 20, cx - 74, bot, CC, 1.2, head=7) + note(cx - 84, (top + bot) / 2, "l", 14, italic=True))
    o.append(vec(cx - 52, bot + 14, cx - 8, bot + 14, CC, 0, head=0) if False else "")
    o.append(vec(cx - 20, top + 60, cx - 44, top + 60, CC, 1.2, head=7) + vec(cx + 20, top + 60, cx + 44, top + 60, CC, 1.2, head=7) + note(cx, top + 60, "d", 14, italic=True))
    o.append(note(220, H - 12, "The current can reach the coil only through the two springs.", 12, weight="bold"))
    write("me1-pmmc-build", svg(W, H, *o))


def mi_build():
    W, H = 440, 590
    o = [note(220, 14, "1. Attraction type: the coil pulls the iron in", 13, weight="bold")]
    # attraction: a flat coil on the left, an iron disc pivoted off-centre
    x0, y0 = 60, 60
    for k in range(7):
        yy = y0 + 14 * k + 40
        o.append(circle(x0 + 8, yy, 5.5, ORANGE, ORANGE, 0.5) + circle(x0 + 88, yy, 5.5, ORANGE, ORANGE, 0.5))
    o.append(note(x0 + 48, y0 + 152, "fixed coil (cut open)", 12, color=ORANGE))
    for yy in (118, 134, 150, 166):
        o.append(cline(x0 + 22, yy, x0 + 74, yy, PURPLE, 1.1, "4 3"))
    piv = (222, 150)
    o.append(path(f"M {piv[0] - 6} {piv[1] - 40} C {piv[0] - 60} {piv[1] - 34} {x0 + 44} {piv[1] - 16} {x0 + 50} {piv[1] + 6} "
                  f"C {x0 + 80} {piv[1] + 30} {piv[0] - 30} {piv[1] + 26} {piv[0] + 6} {piv[1] + 14} Z", CC, 1.4, GRAY, 0.55))
    o.append(note(piv[0] - 44, piv[1] - 14, "soft iron", 11.5))
    o.append(spiral(piv[0], piv[1], 3, 15, 2.4, GREEN, 1.6))
    o.append(dot(*piv, 4))
    px, py = pol(*piv, 105, 62)
    o.append(vec(*piv, px, py, CC, 2, head=10))
    o.append(scale(piv[0], piv[1], 108, 118, 38, 4))
    o.append(vec(300, 176, 262, 160, GREEN, 1.2, head=6) if False else "")
    o.append(note(246, 172, "pivot and spring", 12, "start", GREEN))
    o.append(rbox(320, 116, 420, 150, CC, None, r=3) + cline(piv[0], piv[1], 368, 133, CC, 1.4) + rbox(362, 119, 370, 147, CC, GRAY, 0.6))
    o.append(note(370, 102, "vane in an air box", 12))
    o.append(note(220, 240, "More current, stronger pull, deeper iron, bigger angle.", 12))
    # repulsion
    yb = 270
    o.append(note(220, yb, "2. Repulsion type: two irons push apart", 13, weight="bold"))
    cx, cy = 150, yb + 160
    o.append(circle(cx, cy, 92, ORANGE, ORANGE, 0.22, width=1.4) + circle(cx, cy, 72, ORANGE, None, width=1.4))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="71" fill="{CC}" fill-opacity="0.03"/>')
    o.append(note(cx, cy + 108, "coil, seen end-on", 12, color=ORANGE))
    fx, fy = pol(cx, cy, 68, 150)
    gx, gy = pol(cx, cy, 18, 150)
    o.append(cline(fx, fy, gx, gy, GRAY, 8))
    mx, my = pol(cx, cy, 64, 74)
    o.append(cline(cx, cy, mx, my, BLUE, 7))
    qx, qy = pol(cx, cy, 134, 74)
    o.append(vec(mx, my, qx, qy, CC, 2, head=10))
    o.append(spiral(cx, cy, 4, 16, 2.4, GREEN, 1.6) + dot(cx, cy, 4))
    o.append(scale(cx, cy, 136, 118, 36, 4))
    ex, ey = pol(cx, cy, 46, 132)
    ix, iy = pol(cx, cy, 46, 96)
    o.append(vec(ex, ey, ix, iy, RED, 2.2, head=8))
    o.append(note(264, yb + 100, "blue: moving iron, on the spindle", 12, "start", BLUE) if False else "")
    o.append(lines(262, yb + 118, ["grey: fixed iron"], 12, "start"))
    o.append(lines(262, yb + 140, ["blue: moving iron, fixed", "to the spindle and pointer"], 12, "start", BLUE))
    o.append(lines(262, yb + 178, ["red: the push between them"], 12, "start", RED))
    o.append(lines(262, yb + 204, ["The same coil magnetises", "both irons the same way:", "N faces N, S faces S."], 12, "start"))
    o.append(note(220, H - 16, "Reverse the current: both irons reverse and still push apart.", 11.5, weight="bold"))
    write("me1-mi-build", svg(W, H, *o))


def dyn_build():
    W, H = 440, 330
    cx, cy = 200, 170
    o = [note(220, 14, "Dynamometer: a PMMC whose magnet is a coil", 13, weight="bold")]
    for s in (-1, 1):
        x = cx + s * 92
        for k in range(6):
            o.append(circle(x - 7, cy - 50 + 20 * k, 6, BLUE, BLUE, 0.4) + circle(x + 7, cy - 50 + 20 * k, 6, BLUE, BLUE, 0.4))
    for yy in (cy - 40, cy, cy + 40):
        o.append(vec(cx - 74, yy, cx + 74, yy, PURPLE, 1.2, True, head=7))
    tilt = 62
    ax, ay = pol(cx, cy, 50, 180 + tilt)
    bx, by = pol(cx, cy, 50, tilt)
    o.append(cline(ax, ay, bx, by, ORANGE, 6))
    for x, y in ((ax, ay), (bx, by)):
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{ORANGE}"/>')
    o.append(spiral(cx, cy, 4, 18, 2.5, GREEN, 1.7))
    px, py = pol(cx, cy, 118, 104)
    o.append(vec(cx, cy, px, py, CC, 2, head=10) + dot(cx, cy, 4))
    o.append(scale(cx, cy, 121, 130, 50, 4))
    o.append(rbox(338, 200, 424, 232, CC, None, r=3) + cline(cx, cy, 380, 216, CC, 1.4) + rbox(376, 203, 384, 229, CC, GRAY, 0.6))
    o.append(lines(381, 248, ["air-friction", "damping vane"], 12))
    o.append(lines(62, 158, ["fixed", "coil", "(half)"], 12, color=BLUE))
    o.append(lines(330, 128, ["fixed coil", "(other half)"], 12, "start", BLUE))
    o.append(note(cx, 258, "moving coil (orange), springs (green)", 12))
    o.append(note(200, 284, "purple: the field, made by the current itself. No iron.", 12, color=PURPLE))
    o.append(note(220, 314, "Reverse the current: both coils reverse, the torque does not.", 11.5, weight="bold"))
    write("me1-dyn-build", svg(W, H, *o))


def rectifier():
    W, H = 420, 400
    o = []
    X, Y, p = axes(40, 34, 320, 110, 0, 4 * math.pi, -1.15, 1.25)
    o += p
    o.append(poly(curve(math.sin, 0, 4 * math.pi, X, Y, 200), BLUE, 2.2))
    o.append(note(200, 12, "Pure ac: + and − areas cancel, a PMMC reads 0", 13, weight="bold"))
    o.append(cline(X(0), Y(0), X(4 * math.pi), Y(0), RED, 2.4))
    o.append(note(366, Y(0) - 14, "average 0", 12, "start", RED) if False else note(300, 26, "average = 0", 12, "start", RED))
    X, Y, p = axes(40, 214, 320, 110, 0, 4 * math.pi, 0, 1.25)
    o.append(note(200, 188, "After a full-wave rectifier: every hump is positive", 13, weight="bold"))
    o += p
    o.append(poly(curve(lambda t: abs(math.sin(t)), 0, 4 * math.pi, X, Y, 240), BLUE, 2.2))
    for v, c, lab, dy in ((0.637, RED, "average 0.637 Vm: what the PMMC feels", 14), (0.707, GREEN, "rms 0.707 Vm: what we want to read", 32)):
        o.append(cline(X(0), Y(v), X(4 * math.pi), Y(v), c, 1.6, "6 4"))
        o.append(note(200, 328 + dy, lab, 12, color=c))
    o.append(note(34, Y(1), "Vm", 12, "end"))
    o.append(note(200, 384, "0.707 ÷ 0.637 = 1.11: the scale is marked 1.11 times higher", 11.5, weight="bold"))
    write("me1-rectifier", svg(W, H, *o))


def heat_static():
    W, H = 420, 430
    o = [note(210, 14, "1. Thermocouple instrument", 13, weight="bold")]
    o.append(cline(30, 80, 120, 80, CC, 2) + resistor_h(120, 220, 80, RED, 7, 6) + cline(220, 80, 300, 80, CC, 2))
    o.append(vec(40, 62, 84, 62, CC, 1.6) + note(62, 48, "current i", 12))
    o.append(note(170, 58, "fine heater wire", 12, color=RED))
    o.append(dot(170, 92, 6, ORANGE))
    o.append(cline(170, 92, 140, 160, BLUE, 2.4) + cline(170, 92, 200, 160, PURPLE, 2.4))
    o.append(cline(140, 160, 140, 180, BLUE, 2.4) + cline(200, 160, 200, 180, PURPLE, 2.4))
    o.append(rbox(120, 180, 220, 212, CC, None, r=6) + note(170, 196, "PMMC (mV)", 12))
    o.append(lines(238, 116, ["junction of two metals", "touches the heater:", "hotter wire, more dc volts"], 12, "start"))
    o.append(note(210, 234, "Heat depends on i², so any waveform gives its true rms.", 12, weight="bold"))
    y0 = 266
    o.append(note(210, y0, "2. Electrostatic voltmeter", 13, weight="bold"))
    cx, cy = 160, y0 + 92
    pts = [pol(cx, cy, 16, a) for a in range(180, 89, -6)] + [pol(cx, cy, 58, a) for a in range(90, 181, 6)]
    o.append(polygon(pts, CC, GRAY, 0.5))
    pts = [(cx, cy)] + [pol(cx, cy, 50, a) for a in range(38, 129, 6)]
    o.append(polygon(pts, CC, BLUE, 0.4))
    x, y = pol(cx, cy, 74, 83)
    o.append(vec(cx, cy, x, y, CC, 2, head=9) + dot(cx, cy, 4))
    x1, y1 = pol(cx, cy, 66, 62)
    x2, y2 = pol(cx, cy, 66, 76)
    o.append(cline(60, cy, 60, cy + 34, CC, 1.6) + cline(60, cy, cx - 58, cy, CC, 1.6))
    o.append(cline(cx, cy, cx, cy + 34, CC, 1.6))
    o.append(note(60, cy + 44, "+", 15) + note(cx, cy + 44, "−", 15) + note(110, cy + 44, "V", 14, italic=True))
    o.append(lines(238, y0 + 44, ["grey: fixed plate", "blue: moving plate", "Opposite charges attract:", "the blue plate is pulled", "over the grey one."], 12, "start"))
    o.append(note(210, H - 12, "No current is needed on dc, only a voltage.", 12, weight="bold"))
    write("me1-heat-static", svg(W, H, *o))


FIGS = {f.__name__: f for f in (balance, target, pmmc_build, mi_build, dyn_build, rectifier, heat_static)}

if __name__ == "__main__":
    for k in sys.argv[1:] or FIGS:
        FIGS[k]()
        print("wrote", k)
