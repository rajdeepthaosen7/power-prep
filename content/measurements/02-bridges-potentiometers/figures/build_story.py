"""Figures of Measurements Ch 2 (bridges, megger, potentiometer), drawn fresh and narrow enough for a phone.
Run: python3 build_story.py [keys]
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


def elem(kind, x1, x2, y, color):
    """One element on a horizontal wire from x1 to x2."""
    m = (x1 + x2) / 2
    if kind == "R":
        return cline(x1, y, m - 17, y, color) + resistor_h(m - 17, m + 17, y, color, 5, 4) + cline(m + 17, y, x2, y, color)
    if kind == "L":
        return cline(x1, y, m - 18, y, color) + coil_h(m - 18, m + 18, y, 4, color) + cline(m + 18, y, x2, y, color)
    if kind == "C":
        return cline(x1, y, m - 4, y, color) + cap_h(m, y, color, 10, 4) + cline(m + 4, y, x2, y, color)
    return cline(x1, y, x2, y, color)


def arm(p, q, spec, color):
    """An arm of the bridge from p to q. spec: 'R', 'L+R' (series) or 'R|C' (parallel)."""
    (x1, y1), (x2, y2) = p, q
    n = math.hypot(x2 - x1, y2 - y1)
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    if "|" in spec:
        k = spec.split("|")
        w = 27
        g = cline(-n / 2, 0, -w, 0, color) + cline(w, 0, n / 2, 0, color) + cline(-w, -13, -w, 13, color) + cline(w, -13, w, 13, color)
        g += elem(k[0], -w, w, -13, color) + elem(k[1], -w, w, 13, color)
    else:
        k = spec.split("+")
        step = n / len(k)
        g = "".join(elem(e, -n / 2 + i * step, -n / 2 + (i + 1) * step, 0, color) for i, e in enumerate(k))
    return f'<g transform="translate({(x1 + x2) / 2:.1f} {(y1 + y2) / 2:.1f}) rotate({a:.1f})">{g}</g>'


def bridge(name, arms, labels, foot, ac=True, det="D", W=420, H=330, src="supply", colors=(ORANGE, CC, CC, BLUE), extra=()):
    """Diamond: arms 1 top-left, 2 top-right, 3 bottom-left, 4 bottom-right. Supply top to bottom, detector across."""
    T, Lf, B, R = (225, 26), (115, 136), (225, 246), (335, 136)
    o = [arm(Lf, T, arms[0], colors[0]), arm(T, R, arms[1], colors[1]), arm(Lf, B, arms[2], colors[2]), arm(B, R, arms[3], colors[3])]
    o += [cline(Lf[0], 136, 207, 136, CC, 1.4), circle(225, 136, 18), note(225, 136, det, 14), cline(243, 136, R[0], 136, CC, 1.4)]
    o += [dot(*p) for p in (T, Lf, B, R)]
    o += [cline(T[0], T[1], T[0], 10), cline(T[0], 10, 34, 10), cline(34, 10, 34, 118), cline(34, 154, 34, 262), cline(34, 262, B[0], 262), cline(B[0], 262, *B)]
    if ac:
        o.append(source(34, 136, 18))
    else:
        o.append(cline(34, 118, 34, 131) + cline(20, 131, 48, 131, CC, 2) + cline(27, 141, 41, 141, CC, 3) + cline(34, 141, 34, 154))
    o.append(note(58, 136, src, 12, "start") if src else "")
    pos = [(138, 66, "end"), (308, 66, "start"), (138, 208, "end"), (308, 208, "start")]
    for (x, y, an), lab, c in zip(pos, labels, colors):
        rows = lab if isinstance(lab, list) else [lab]
        o.append(lines(x, y - 7 * (len(rows) - 1), rows, 12.5, an, c, 15))
    for k, (s, b) in enumerate(foot):
        o.append(note(210, 284 + 18 * k, s, 12, weight="bold" if b else None))
    o += list(extra)
    write(name, svg(W, 284 + 18 * len(foot), *o))


def wheatstone():
    bridge("me2-wheatstone", ("R", "R", "R", "R"), ("P", "R (unknown)", "Q", "S (known)"),
           [("Left side: P and Q share the battery voltage. Right side: R and S.", False),
            ("Same share on both sides: G reads zero, and P/Q = R/S.", True)],
           ac=False, det="G", src="battery", colors=(CC, ORANGE, CC, BLUE))


def maxwell():
    bridge("me2-maxwell", ("R+L", "R", "R", "R|C"), (["unknown coil", "R1, L1"], "R2", "R3", ["R4 beside", "(parallel) C4"]),
           [("The coil's lag is cancelled by a capacitor in the opposite arm.", False), ("L1 = R2 R3 C4      R1 = R2 R3 / R4".replace("      ", ",  "), True)])


def hay():
    bridge("me2-hay", ("R+L", "R", "R", "R+C"), (["unknown coil", "R1, L1 (high Q)"], "R2", "R3", ["R4 in line", "(series) with C4"]),
           [("Same bridge, but R4 now stands in series with C4.", False), ("Q = 1 / (ω C4 R4): a small R4 is enough for a high-Q coil.", True)])


def schering():
    bridge("me2-schering", ("C+R", "C", "R", "R|C"), (["capacitor or", "insulator", "under test C1"], ["C2: standard,", "no loss"], "R3", ["R4 beside", "(parallel) C4"]),
           [("High voltage stays on the top arms; you touch only the bottom ones.", False), ("C1 = C2 R4 / R3,  tan δ = ω C4 R4", True)], src="high V")


def wien():
    bridge("me2-wien", ("R+C", "R", "R|C", "R"), (["R1, C1", "in series"], "R3", ["R2, C2", "in parallel"], "R4"),
           [("The left side gives the right share, in step, at one frequency only.", False), ("Equal parts: f = 1 / (2π R C)", True)], colors=(ORANGE, CC, ORANGE, CC))


def kelvin():
    W, H = 420, 330
    o = [note(210, 14, "Why low resistance needs four wires", 13, weight="bold")]
    y = 118
    o.append(cline(24, y, 90, y, CC, 3) + resistor_h(90, 150, y, ORANGE, 8, 4) + cline(150, y, 186, y, CC, 3)
             + resistor_h(186, 234, y, RED, 5, 4) + cline(234, y, 270, y, CC, 3) + resistor_h(270, 330, y, BLUE, 8, 4) + cline(330, y, 396, y, CC, 3))
    o.append(note(120, y + 24, "R (unknown)", 12, color=ORANGE, weight="bold") + note(300, y + 24, "S (standard)", 12, color=BLUE, weight="bold"))
    o.append(lines(210, y + 22, ["r: link and", "contacts"], 11, color=RED, gap=13))
    for x in (90, 150, 270, 330):
        o.append(dot(x, y))
    # outer ratio arms P, Q and inner ones p, q
    o.append(cline(90, y, 90, 50) + resistor_h(90, 210, 50) + resistor_h(210, 330, 50) + cline(330, 50, 330, y) + dot(210, 50))
    o.append(note(150, 34, "P", 14) + note(270, 34, "Q", 14))
    o.append(cline(150, y, 150, 92) + resistor_h(150, 210, 92, GREEN, 5, 4) + resistor_h(210, 270, 92, GREEN, 5, 4) + cline(270, 92, 270, y) + dot(210, 92))
    o.append(note(172, 80, "p", 14, color=GREEN) + note(248, 80, "q", 14, color=GREEN))
    o.append(cline(210, 50, 210, 57) + circle(210, 68, 11) + note(210, 68, "G", 12) + cline(210, 79, 210, 92))
    o.append(vec(40, y - 14, 74, y - 14, RED, 1.6) + note(30, y - 28, "large I", 12, "start", RED))
    o.append(note(210, 200, "The green arms share out the drop across r in the same ratio,", 12))
    o.append(note(210, 217, "so r drops out of the answer when p/q = P/Q.", 12))
    o.append(note(210, 240, "R = S × P / Q", 14, weight="bold"))
    write("me2-kelvin", svg(W, 256, *o))


def guard():
    W, H = 420, 250
    o = [note(210, 14, "The guard ring keeps surface leakage out of the meter", 13, weight="bold")]
    o.append(rbox(90, 90, 270, 130, CC, GRAY, 0.3) + note(180, 111, "insulation under test", 12))
    o.append(rbox(100, 78, 260, 90, CC, ORANGE, 0.7, width=1) + rbox(130, 130, 230, 142, CC, BLUE, 0.7, width=1))
    o.append(rbox(98, 130, 110, 142, CC, GREEN, 0.9, width=1) + rbox(250, 130, 262, 142, CC, GREEN, 0.9, width=1))
    o.append(cline(180, 78, 180, 44) + cline(180, 44, 380, 44) + cline(380, 44, 380, 104) + cline(366, 104, 394, 104, CC, 2) + cline(373, 114, 387, 114, CC, 3) + cline(380, 114, 380, 190))
    o.append(note(352, 109, "V", 14, italic=True) + note(188, 62, "high-voltage plate", 12, "start", ORANGE))
    o.append(cline(180, 142, 180, 190, BLUE) + cline(180, 190, 268, 190, BLUE) + circle(284, 190, 16) + note(284, 190, "µA", 12) + cline(300, 190, 380, 190, CC))
    o.append(cline(104, 142, 104, 214, GREEN) + cline(104, 214, 340, 214, GREEN) + cline(340, 214, 340, 190, GREEN) + dot(340, 190))
    o.append(cline(256, 142, 256, 160, GREEN) + cline(256, 160, 104, 160, GREEN) if False else "")
    o.append(note(24, 160, "guard ring", 12, "start", GREEN) + vec(84, 156, 97, 144, GREEN, 1.4, head=6))
    for yy in (94, 126):
        pass
    o.append(vec(86, 86, 86, 128, RED, 1.8, head=7) + vec(274, 86, 274, 128, RED, 1.8, head=7) + lines(18, 98, ["surface", "leakage"], 12, "start", RED))
    o.append(vec(150, 92, 150, 128, BLUE, 1.8, head=7) + vec(210, 92, 210, 128, BLUE, 1.8, head=7) if False else "")
    o.append(note(210, 238, "Leakage (red) goes home by the guard and never enters the meter.", 12))
    write("me2-guard", svg(W, H, *o))


def megger():
    W, H = 440, 412
    cx, cy = 170, 160
    o = [note(220, 14, "Inside a megger: two crossed coils, no spring", 13, weight="bold")]
    for s, c, lab in ((-1, RED, "N"), (1, BLUE, "S")):
        o.append(rbox(cx + (70 if s > 0 else -130), cy - 44, cx + (130 if s > 0 else -70), cy + 44, CC, c, 0.3, r=4) + note(cx + s * 104, cy, lab, 18, weight="bold"))
    for a, c in ((68, BLUE), (158, GREEN)):
        ax, ay = pol(cx, cy, 52, a); bx, by = pol(cx, cy, 52, a + 180)
        o.append(cline(ax, ay, bx, by, c, 6) + f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="7" fill="{c}"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="7" fill="{c}"/>')
    px, py = pol(cx, cy, 108, 112)
    o.append(vec(cx, cy, px, py, CC, 2, head=10) + dot(cx, cy, 4.5))
    pts = [pol(cx, cy, 112, 142 - 104 * k / 40) for k in range(41)]
    o.append(poly(pts, CC, 1.4))
    x, y = pol(cx, cy, 128, 142); o.append(note(x, y, "∞", 18))
    x, y = pol(cx, cy, 126, 38); o.append(note(x, y, "0", 14))
    o.append(note(cx, 40, "MΩ", 12))
    o.append(lines(316, 100, ["deflecting coil:", "in line with the", "insulation"], 12, "start", BLUE))
    o.append(lines(316, 160, ["control coil:", "straight across", "the generator"], 12, "start", GREEN))
    # circuit below
    yb = 262
    o.append(circle(50, yb + 30, 20) + note(50, yb + 30, "G", 14) + lines(24, yb + 74, ["hand-driven generator, 500 V dc or more"], 12, "start"))
    o.append(cline(50, yb + 10, 50, yb) + cline(50, yb, 390, yb) + dot(150, yb) + cline(150, yb, 150, yb + 10, GREEN) + coil_v(150, yb + 10, yb + 42, 3, GREEN) + cline(150, yb + 42, 150, yb + 60, GREEN) + dot(150, yb + 60))
    o.append(coil_h(230, 275, yb, 3, BLUE) if False else rbox(228, yb - 8, 276, yb + 8, CC, None, width=0) )
    o.append(cline(228, yb, 276, yb, "#ffffff", 0) + coil_h(228, 276, yb, 3, BLUE))
    o.append(cline(390, yb, 390, yb + 10) + resistor_v(390, yb + 10, yb + 50, ORANGE) + cline(390, yb + 50, 390, yb + 60) + cline(50, yb + 50, 50, yb + 60) + cline(50, yb + 60, 390, yb + 60))
    o.append(lines(378, yb + 24, ["insulation", "under test"], 12, "end", ORANGE))
    o.append(note(220, 378, "Good insulation: the blue coil has no current, green wins, needle at ∞.", 11.5))
    o.append(note(220, 396, "Both currents come from G, so its exact voltage does not matter.", 11.5))
    write("me2-megger", svg(W, H, *o))


def loss():
    W, H = 420, 235
    cx, cy = 70, 180
    o = [vec(cx, cy, 380, cy, CC, 2.2) + note(392, cy, "V", 14)]
    o.append(cline(cx, cy, cx, 24, GRAY, 1.4, "5 4") + note(cx + 6, 16, "ideal capacitor: 90° ahead", 12, "start", GRAY))
    d = 14
    x, y = pol(cx, cy, 142, 90 - d)
    o.append(vec(cx, cy, x, y, ORANGE, 2.4) + note(x + 8, y + 2, "real capacitor: I", 13, "start", ORANGE, "bold"))
    n = 20
    o.append(poly([pol(cx, cy, 92, 90 - d * k / n) for k in range(n + 1)], RED, 2.4) + note(cx + 16, cy - 106, "δ", 15, color=RED, weight="bold"))
    o.append(poly([pol(cx, cy, 44, (90 - d) * k / n) for k in range(n + 1)], CC, 1.4) + note(cx + 58, cy - 28, "almost 90°", 12, "start"))
    o.append(note(230, 206, "The missing angle δ is the loss angle.", 12))
    o.append(note(230, 224, "Good insulation: δ is very small. Damp or old: δ grows.", 12, weight="bold"))
    write("me2-loss", svg(W, H, *o))


def pot():
    W, H = 420, 300
    o = [note(210, 14, "The dc potentiometer", 13, weight="bold")]
    o.append(cline(30, 50, 70, 50) + cline(70, 38, 70, 62, CC, 2) + cline(80, 44, 80, 56, CC, 3) + cline(80, 50, 150, 50) + resistor_h(150, 210, 50) + cline(210, 50, 390, 50))
    o.append(note(76, 76, "working battery", 12) + note(180, 76, "adjust once", 12))
    o.append(cline(30, 50, 30, 120) + cline(390, 50, 390, 120))
    o.append(cline(30, 120, 390, 120, ORANGE, 5) + note(390, 138, "uniform slide wire", 12, "end", ORANGE))
    o.append(cline(30, 120, 30, 210) + cline(30, 210, 80, 210) + cline(80, 196, 80, 224, CC, 2) + cline(90, 203, 90, 217, CC, 3) + cline(90, 210, 150, 210))
    o.append(note(86, 242, "unknown emf E", 12, color=BLUE, weight="bold") + circle(166, 210, 16) + note(166, 210, "G", 14) + cline(182, 210, 250, 210) + cline(250, 210, 250, 134))
    o.append(polygon([(250, 124), (244, 138), (256, 138)], RED, RED, 0.9))
    o.append(note(260, 170, "slider", 12, "start", RED))
    o.append(vec(140, 104, 34, 104, CC, 1.3, head=7) + vec(140, 104, 246, 104, CC, 1.3, head=7) + note(140, 92, "length l", 12, italic=True))
    o.append(note(210, 268, "Slide until G reads zero: drop over the length l = E.", 12))
    o.append(note(210, 287, "At that point no current is taken from E.", 12, weight="bold"))
    write("me2-pot", svg(W, H, *o))


FIGS = {f.__name__: f for f in (wheatstone, maxwell, hay, schering, wien, kelvin, guard, megger, loss, pot)}

if __name__ == "__main__":
    for k in sys.argv[1:] or FIGS:
        FIGS[k]()
