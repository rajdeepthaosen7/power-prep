"""More concept figures for Electrical Machines Ch 2 (DC machines), added in the Dec 2026 rewrite.
Run: python3 build_concepts.py [keys]. The older figures stay in build_figures.py.
Lines and text use currentColor (day and night mode); colours carry meaning:
red fill = N pole, blue fill = S pole, orange = copper / coil side a, teal = coil side b,
blue curve = field / flux, red = armature / losses, green = result / useful, purple = resultant.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import (BLUE, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, CC, arrow_head, axes, circle, cline,  # noqa: E402
                    coil_h, coil_v, curve, dot, lines, note, path, poly, polygon, rbox, resistor_h, resistor_v,
                    svg, tbox, vec, writer)
from svgkit import plot  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
write = writer(OUT)


def P(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def arc(cx, cy, r, d0, d1, color=CC, width=1.6, head=True, dash=None, n=30):
    pts = [P(cx, cy, r, d0 + (d1 - d0) * i / n) for i in range(n + 1)]
    out = poly(pts, color, width, dash=dash)
    if head:
        (x1, y1), (x2, y2) = pts[-3], pts[-1]
        out += vec(x1, y1, x2, y2, color, width, head=8)
    return out


def g(dx, dy, body):
    return f'<g transform="translate({dx},{dy})">{body}</g>'


def dot_mark(x, y, r=6, color=CC):
    """Current (or emf) out of the page."""
    return circle(x, y, r, color, width=1.3) + dot(x, y, 1.8, color)


def cross_mark(x, y, r=6, color=CC):
    """Current (or emf) into the page."""
    d = r * 0.62
    return circle(x, y, r, color, width=1.3) + cline(x - d, y - d, x + d, y + d, color, 1.3) + cline(x - d, y + d, x + d, y - d, color, 1.3)


def pole_box(x1, y1, x2, y2, letter, size=15):
    col = RED if letter.upper() == "N" else BLUE
    return rbox(x1, y1, x2, y2, col, col, op=0.22, r=5) + note((x1 + x2) / 2, (y1 + y2) / 2, letter, size, weight="bold")


def half_disc(cx, cy, r, centre_deg, fill, gap=1.6):
    ox, oy = P(0, 0, gap, centre_deg)
    pts = [P(cx + ox, cy + oy, r, centre_deg - 90 + 180 * i / 24) for i in range(25)]
    return polygon(pts, CC, fill, op=0.5, width=1.1)


def battery_v(x, y, color=CC, plus_up=True, label=None):
    """A cell symbol on a vertical wire centred at (x, y): long plate = +."""
    lp, sp = (y - 4, y + 4) if plus_up else (y + 4, y - 4)
    out = cline(x - 14, lp, x + 14, lp, color, 2) + cline(x - 7, sp, x + 7, sp, color, 3)
    if label:
        out += note(x + 20, y, label, 12, anchor="start")
    return out


def emf_src(x, y, r, label, color=CC):
    """A machine armature (or an emf) as a circle with a label inside."""
    return circle(x, y, r, color, width=1.6) + note(x, y, label, 13, italic=True)


# =====================================================================================
# Lesson 1
# =====================================================================================

def two_laws():
    out = []
    for k, (title, mark, arrow_col, arrow_lab, law, hand) in enumerate([
            ("Generator action: move it, get an emf", "x", GREEN, "motion v", "e = B l v", "Fleming's RIGHT hand"),
            ("Motor action: feed a current, get a force", "o", RED, "force F", "F = B I l", "Fleming's LEFT hand")]):
        ox = k * 330
        out.append(note(ox + 160, 16, title, 13, weight="bold"))
        out.append(pole_box(ox + 50, 34, ox + 270, 60, "N"))
        out.append(pole_box(ox + 50, 190, ox + 270, 216, "S"))
        for x in (ox + 80, ox + 120, ox + 200, ox + 240):
            out.append(cline(x, 62, x, 186, BLUE, 1.2, "5 4") + arrow_head(x, 186, "down", 7).replace("currentColor", BLUE))
        out.append(note(ox + 254, 124, "B", 13, color=BLUE, italic=True))
        cx, cy = ox + 160, 125
        out.append(circle(cx, cy, 13, ORANGE, ORANGE, op=0.3))
        out.append(cross_mark(cx, cy, 8) if mark == "x" else dot_mark(cx, cy, 8))
        out.append(vec(cx + 16, cy, cx + 66, cy, arrow_col, 2.4))
        out.append(note(cx + 42, cy - 14, arrow_lab, 12, color=arrow_col))
        if mark == "x":
            out.append(note(cx, cy + 30, "emf into the page", 12))
        else:
            out.append(note(cx, cy + 30, "current out of the page", 12))
        out.append(note(ox + 160, 236, law, 14, italic=True, weight="bold"))
        out.append(note(ox + 160, 256, hand, 12))
    out.append(note(330, 282, "First finger = Field (N to S)   thuMb = Motion (or force)   seCond finger = Current", 12))
    return svg(660, 296, "\n".join(out))


def coil_angles():
    out = []
    panels = [
        (0, 90, None, ["θ = 0°: sides on the neutral axis", "cut no flux, e = 0", "gap passes the brushes"]),
        (90, 0, "a_out", ["θ = 90°: side a under S", "e largest", "a's segment on the + brush"]),
        (180, -90, None, ["θ = 180°: e = 0 again", "", "segments swap brushes"]),
        (270, 180, "a_in", ["θ = 270°: e reversed in the coil", "but now b is under S,", "and b's segment is on +"]),
    ]
    for k, (theta, phi, state, cap) in enumerate(panels):
        ox = 8 + k * 196
        cx, cy = ox + 95, 108
        out.append(pole_box(ox + 6, 52, ox + 26, 164, "N", 13))
        out.append(pole_box(ox + 164, 52, ox + 184, 164, "S", 13))
        for dy in (-40, -14, 14, 40):
            out.append(cline(ox + 28, cy + dy, ox + 162, cy + dy, BLUE, 0.9, "4 4"))
        out.append(circle(cx, cy, 44, GRAY, width=1, dash="2 3"))
        ax, ay = P(cx, cy, 44, phi)
        bx, by = P(cx, cy, 44, phi + 180)
        out.append(cline(ax, ay, bx, by, CC, 1.0))
        out.append(circle(ax, ay, 10, ORANGE, ORANGE, op=0.45) + circle(bx, by, 10, TEAL, TEAL, op=0.45))
        if state == "a_out":
            out.append(dot_mark(ax, ay, 6) + cross_mark(bx, by, 6))
        elif state == "a_in":
            out.append(cross_mark(ax, ay, 6) + dot_mark(bx, by, 6))
        lx, ly = P(cx, cy, 60, phi)
        out.append(note(lx, ly, "a", 13, weight="bold", color=ORANGE))
        lx, ly = P(cx, cy, 60, phi + 180)
        out.append(note(lx, ly, "b", 13, weight="bold", color=TEAL))
        out.append(arc(cx + 50, 20, 9, 160, -120, CC, 1.3))
        # commutator: segment a centred on phi, segment b opposite; brushes fixed left (-) and right (+)
        kx, ky = cx, 206
        out.append(half_disc(kx, ky, 17, phi, ORANGE) + half_disc(kx, ky, 17, phi + 180, TEAL))
        out.append(rbox(kx - 33, ky - 6, kx - 19, ky + 6, CC, CC, op=0.75, width=1))
        out.append(rbox(kx + 19, ky - 6, kx + 33, ky + 6, CC, CC, op=0.75, width=1))
        out.append(note(kx - 44, ky, "−", 15) + note(kx + 44, ky, "+", 15))
        out.append(note(cx, 20, f"θ = {theta}°", 13, weight="bold"))
        out.append(lines(cx, 242, cap, 11, gap=14))
    out.append(note(400, 300, "The coil turns clockwise. Side a and its segment are orange; side b and its segment are teal. The brushes do not move.", 12))
    return svg(800, 314, "\n".join(out))


def coil_waveform():
    s = [(i / 40, math.sin(math.pi / 2 * i / 40)) for i in range(0, 8 * 40 + 1)]
    flat = []
    for i in range(0, 8 * 40 + 1):
        x = i / 40
        u = (x % 4) / 4 * 360
        v = min(1.0, (u if u < 180 else u - 180) / 30.0, ((180 - u) if u < 180 else (360 - u)) / 30.0)
        flat.append((x, v if u < 180 else -v))
    r = [(x, abs(y)) for x, y in s]
    ticks = [(k, f"{90 * k}°") for k in range(1, 9)]
    gd = [((k, -1.25), (k, 1.25)) for k in (2, 4, 6)]
    top = plot([s], xmax=8, ymin=-1.25, ymax=1.25, w=640, h=150, xlabel="θ", ylabel="emf inside the coil: AC",
               xticks=ticks, guides=gd, dashed=[flat], xtick_y=-1.25,
               notes=[(0.15, 1.12, "", "start")])
    gd2 = [((k, 0), (k, 1.25)) for k in (2, 4, 6)]
    bot = plot([r], xmax=8, ymin=0, ymax=1.25, w=640, h=120, xlabel="θ", ylabel="voltage at the brushes: one way only",
               xticks=ticks, guides=gd2,
               notes=[(2, 1.18, "swap", "middle"), (4, 1.18, "swap", "middle"), (6, 1.18, "swap", "middle")])
    body = g(0, 6, top) + g(0, 194, bot)
    body += note(330, 172, "solid: coil turning in a uniform field (a sine wave);  dashed: real machine, flat top under the pole shoe", 11)
    return svg(700, 320, body)


def coil_sides():
    out = []
    out.append(rbox(150, 50, 440, 210, GRAY, GRAY, op=0.18, r=4))
    out.append(note(295, 40, "armature core, length l (the pole faces cover this length)", 12))
    for y in (92, 168):
        out.append(cline(150, y, 440, y, ORANGE, 5))
    out.append(note(295, 80, "coil side in a slot: cuts flux (active)", 12))
    out.append(note(295, 182, "coil side in a slot: cuts flux (active)", 12))
    out.append(path("M 440 92 C 500 92, 500 168, 440 168", GRAY, 4))
    out.append(note(505, 118, "end connection", 12, anchor="start") + note(505, 134, "(overhang): no flux", 12, anchor="start")
               + note(505, 150, "here, no emf", 12, anchor="start"))
    out.append(path("M 150 92 C 115 92, 110 112, 86 116", GRAY, 4) + path("M 150 168 C 115 168, 110 148, 86 144", GRAY, 4))
    for y in (100, 118, 136, 154):
        out.append(rbox(56, y, 84, y + 16, ORANGE, ORANGE, op=0.4, r=2, width=1))
    out.append(note(70, 186, "commutator", 12) + note(70, 200, "segments", 12))
    out.append(note(120, 236, "front end (leads to the commutator)", 11) + note(470, 236, "back end", 11))
    return svg(640, 250, "\n".join(out))


def both_actions():
    out = []
    rows = [
        ("Generator: we drive the shaft", BLUE,
         [["engine turns", "the shaft"], ["conductors cut", "flux: emf E"], ["load connected:", "current Ia flows"],
          ["Ia in the field:", "force F = BIl"], ["F opposes rotation:", "engine must push"]]),
        ("Motor: we feed a current", ORANGE,
         [["supply pushes", "current Ia"], ["Ia in the field:", "force, torque"], ["armature", "turns"],
          ["conductors cut", "flux: emf Eb"], ["Eb opposes V:", "supply must push"]]),
    ]
    for r, (title, col, boxes) in enumerate(rows):
        y = 34 + r * 118
        out.append(note(10, y, title, 13, anchor="start", weight="bold", color=col))
        for k, rows_t in enumerate(boxes):
            x = 10 + k * 152
            last = k == len(boxes) - 1
            out.append(tbox(x, y + 14, x + 132, y + 66, rows_t, RED if last else col, RED if last else col, size=12))
            if not last:
                out.append(vec(x + 133, y + 40, x + 151, y + 40, CC, 1.6, head=7))
        out.append(note(10 + 4 * 152 + 66, y + 82, "Lenz's law", 12, color=RED))
    out.append(note(380, 270, "Both laws act in every running machine. The opposing effect is how energy changes form.", 12))
    return svg(770, 282, "\n".join(out))


# =====================================================================================
# Lesson 2
# =====================================================================================

def pole_pitch():
    out = []
    x0, sw = 40, 46  # slot pitch in px
    for i in range(12):
        x = x0 + i * sw
        out.append(rbox(x + 12, 130, x + 34, 162, GRAY, GRAY, op=0.25, r=2, width=1))
        out.append(note(x + 23, 176, str(i + 1), 11))
    out.append(rbox(x0, 120, x0 + 12 * sw, 172, CC, None, r=3, width=1.2))
    out.append(note(x0 + 6 * sw, 196, "armature surface, unrolled flat: 12 slots", 12))
    for k, letter in enumerate("NSNS"):
        out.append(pole_box(x0 + k * 3 * sw + 10, 52, x0 + (k + 1) * 3 * sw - 10, 88, letter))
    # coil in slots 2 and 5 (one pole pitch apart)
    xa, xb = x0 + 1 * sw + 23, x0 + 4 * sw + 23
    out.append(circle(xa, 146, 8, ORANGE, ORANGE, op=0.5) + circle(xb, 146, 8, ORANGE, ORANGE, op=0.5))
    out.append(cross_mark(xa, 146, 5) + dot_mark(xb, 146, 5))
    out.append(path(f"M {xa} 138 C {xa} 104, {xb} 104, {xb} 138", ORANGE, 2.2))
    out.append(note(xb + 16, 116, "one coil", 12, color=ORANGE, anchor="start"))
    out.append(note(xa, 216, "side under N", 11) + note(xb, 216, "side under S", 11))
    # pole pitch arrow
    y = 30
    out.append(vec(x0 + 3 * sw - 4, y, x0, y, CC, 1.2, head=7) + vec(x0 + 4, y, x0 + 3 * sw, y, CC, 1.2, head=7))
    out.append(note(x0 + 1.5 * sw, y - 14, "pole pitch = 12/4 = 3 slots", 12))
    out.append(note(x0 + 9 * sw, 30, "coil span = 3 slots = pole pitch: full-pitched", 12))
    out.append(note(x0 + 6 * sw, 240, "Under N the emf points into the page, under S out of it: round the loop the two add.", 12))
    return svg(640, 254, "\n".join(out))


def lap_wave():
    out = []
    sw = 26

    def strip(ox, title):
        o = [note(ox + 6 * sw, 14, title, 13, weight="bold")]
        for k, letter in enumerate("NSNS"):
            o.append(pole_box(ox + k * 3 * sw + 4, 28, ox + (k + 1) * 3 * sw - 4, 50, letter, 12))
        for i in range(13):
            o.append(cline(ox + i * sw, 60, ox + i * sw, 150, GRAY, 0.8, "2 3"))
        for i in range(12):
            x = ox + i * sw + sw / 2
            o.append(rbox(x - 10, 196, x + 10, 212, ORANGE, ORANGE, op=0.3, r=1, width=0.9))
            o.append(note(x, 222, str(i + 1), 9))
        return o

    def coil(ox, s1, s2, seg_a, seg_b, col):
        xa, xb = ox + (s1 - 0.5) * sw, ox + (s2 - 0.5) * sw
        sa, sb = ox + (seg_a - 0.5) * sw, ox + (seg_b - 0.5) * sw
        return (cline(xa, 66, xa, 146, col, 2.6) + cline(xb, 66, xb, 146, col, 2.6)
                + path(f"M {xa} 66 L {(xa + xb) / 2} 58 L {xb} 66", col, 2)
                + path(f"M {xa} 146 L {sa} 194", col, 1.8) + path(f"M {xb} 146 L {sb} 194", col, 1.8))

    ox = 20
    out += strip(ox, "Lap winding")
    out.append(coil(ox, 1, 4, 1, 2, RED))
    out.append(coil(ox, 2, 5, 2, 3, BLUE))
    out.append(coil(ox, 3, 6, 3, 4, GREEN))
    out.append(lines(ox + 6 * sw, 244, ["coil 1 ends on segment 2, where coil 2 starts:",
                                        "the next coil lies just beside it (laps back)"], 11, gap=14))
    ox2 = 380
    out += strip(ox2, "Wave winding")
    out.append(coil(ox2, 1, 4, 1, 7, RED))
    out.append(coil(ox2, 7, 10, 7, 13.1, BLUE))
    out.append(note(ox2 + 12 * sw + 6, 180, "round to", 10, anchor="start") + note(ox2 + 12 * sw + 6, 192, "segment 1", 10, anchor="start"))
    out.append(lines(ox2 + 6 * sw, 244, ["coil 1 ends far ahead, where coil 2 starts under",
                                         "the NEXT pair of poles (it travels like a wave)"], 11, gap=14))
    return svg(740, 276, "\n".join(out))


def ring_paths():
    out = []
    cx, cy, R = 170, 152, 74
    out.append(note(cx, 16, "Lap, 4 poles: each pole's coils form one path", 13, weight="bold"))
    cols = [RED, BLUE, GREEN, PURPLE]
    names = ["N", "S", "N", "S"]
    for k in range(4):
        c = 90 - 90 * k  # pole centres at 90, 0, -90, -180
        px1, py1 = P(cx, cy, R + 26, c)
        out.append(pole_box(px1 - 15, py1 - 12, px1 + 15, py1 + 12, names[k], 12))
        out.append(arc(cx, cy, R, c + 40, c - 40, cols[k], 4, head=False))
        mx, my = P(cx, cy, R - 32, c)
        out.append(note(mx, my, f"path {k + 1}", 11, color=cols[k]))
    signs = ["+", "−", "+", "−"]
    for k in range(4):
        b = 45 - 90 * k
        bx, by = P(cx, cy, R, b)
        out.append(circle(bx, by, 7, CC, CC, op=0.8))
        lx, ly = P(cx, cy, R + 18, b)
        out.append(note(lx, ly, signs[k], 15, weight="bold"))
    out.append(lines(cx, 288, ["4 brushes on the 4 neutral points.", "Between each + and − brush lies one pole's",
                               "group of coils: A = P = 4 paths."], 11, gap=14))
    # wave
    ox = 360
    out.append(note(ox + 175, 16, "Wave: one path runs under every pole", 13, weight="bold"))
    for k, letter in enumerate("NSNS"):
        out.append(pole_box(ox + 10 + k * 84, 40, ox + 80 + k * 84, 62, letter, 12))
    pts1 = []
    pts2 = []
    for j in range(9):
        x = ox + 45 + j * 34
        pts1.append((x, 90 if j % 2 == 0 else 124))
        pts2.append((x, 170 if j % 2 == 0 else 204))
    out.append(poly(pts1, RED, 2.4) + poly(pts2, BLUE, 2.4))
    out.append(note(pts1[0][0] - 16, 107, "+", 16, weight="bold") + note(pts1[-1][0] + 16, 107, "−", 16, weight="bold"))
    out.append(note(pts2[0][0] - 16, 187, "+", 16, weight="bold") + note(pts2[-1][0] + 16, 187, "−", 16, weight="bold"))
    out.append(note(ox + 175, 145, "path 1: half of all the coils, in series", 11, color=RED))
    out.append(note(ox + 175, 225, "path 2: the other half", 11, color=BLUE))
    out.append(lines(ox + 175, 256, ["Each path visits N, S, N, S ... so it never ends", "at the next brush: it collects half the coils.",
                                     "Only 2 paths, for any number of poles."], 11, gap=14))
    return svg(720, 330, "\n".join(out))


def emf_derive():
    out = []
    cx, cy, R = 150, 140, 62
    out.append(note(cx, 16, "One conductor, one revolution", 13, weight="bold"))
    out.append(circle(cx, cy, R, GRAY, GRAY, op=0.15))
    for k, letter in enumerate("NSNS"):
        c = 90 - 90 * k
        px, py = P(cx, cy, R + 34, c)
        out.append(pole_box(px - 16, py - 13, px + 16, py + 13, letter, 12))
        a1x, a1y = P(cx, cy, R + 20, c)
        a2x, a2y = P(cx, cy, R + 2, c)
        if letter == "N":
            out.append(vec(a1x, a1y, a2x, a2y, BLUE, 1.6, head=7))
        else:
            out.append(vec(a2x, a2y, a1x, a1y, BLUE, 1.6, head=7))
        fx, fy = P(cx, cy, R - 18, c)
        out.append(note(fx, fy, "Φ", 13, color=BLUE, italic=True))
    sx, sy = P(cx, cy, R - 6, 135)
    out.append(circle(sx, sy, 6, ORANGE, ORANGE, op=0.7))
    out.append(arc(cx, cy, R - 36, 150, 20, ORANGE, 1.6))
    out.append(lines(cx, 274, ["Under each of the P poles it cuts that pole's flux Φ.",
                               "Flux cut in one turn = P Φ webers."], 11, gap=14))
    ox = 330
    out.append(note(ox + 180, 16, "Building E step by step", 13, weight="bold"))
    steps = [("1. flux cut per turn", "P Φ  (Wb)"),
             ("2. time for one turn", "60 / N  (s)"),
             ("3. average emf of one conductor", "e = PΦ ÷ (60/N) = PΦN / 60"),
             ("4. conductors in series in one path", "Z / A"),
             ("5. brush voltage = emf of one path", "E = (PΦN/60) × (Z/A)")]
    for k, (a, b) in enumerate(steps):
        y = 44 + k * 46
        col = GREEN if k == 4 else PURPLE
        out.append(rbox(ox, y, ox + 360, y + 38, col, col, op=0.08, r=6, width=1.2))
        out.append(note(ox + 10, y + 12, a, 12, anchor="start"))
        out.append(note(ox + 22, y + 28, b, 13, anchor="start", italic=True, weight="bold" if k == 4 else None))
    out.append(note(ox + 180, 290, "E = PΦZN / (60 A)", 15, weight="bold", color=GREEN))
    return svg(710, 304, "\n".join(out))


def conductor_current():
    def f(t):
        u = t % 2.0
        tc = 0.12
        if u < 1 - tc / 2:
            return 1.0 if u > tc / 2 else -1 + 2 * (u + tc / 2) / tc
        if u < 1 + tc / 2:
            return 1 - 2 * (u - (1 - tc / 2)) / tc
        if u < 2 - tc / 2:
            return -1.0
        return -1 + 2 * (u - (2 - tc / 2)) / tc
    pts = [(i / 100, f(i / 100 + 0.06)) for i in range(0, 401)]
    body = plot([pts], xmax=4, ymin=-1.35, ymax=1.35, w=640, h=200, xlabel="time", ylabel="current in one conductor",
                yticks=[(1, "+Ic"), (-1, "−Ic")], xtick_y=-1.35, left=56,
                guides=[((0, 1), (4, 1)), ((0, -1), (4, -1))],
                notes=[(0.47, 1.18, "in one path (+Ic)", "middle"), (1.47, -1.2, "in the next path (−Ic)", "middle")])
    body += note(330, 214, "The sloped parts are the quick reversals while a brush shorts the coil (commutation, topic 3).", 12)
    body += note(330, 234, "Ic = Ia / A.  One full cycle while the conductor passes a pair of poles: f = PN/120.", 12)
    return svg(700, 248, body)


# =====================================================================================
# Lesson 3
# =====================================================================================

def gap_flux():
    out = []
    X, Y, parts = axes(60, 40, 540, 220, 0, 360, -1.6, 1.6, "", "")
    out += parts

    def bf(x):
        u = x % 180
        sgn = 1 if (x % 360) < 180 else -1
        if u < 18 or u > 162:
            v = 0.0
        elif u < 40:
            v = 0.5 - 0.5 * math.cos(math.pi * (u - 18) / 22)
        elif u > 140:
            v = 0.5 - 0.5 * math.cos(math.pi * (162 - u) / 22)
        else:
            v = 1.0
        return sgn * v

    def fa(x):
        u = x % 360
        return (u - 90) / 90 if u <= 180 else (270 - u) / 90

    def res(x):
        return bf(x) + (0.12 + 0.48 * abs(bf(x))) * fa(x)

    def res_sat(x):
        v = res(x)
        if v > 1:
            return 1 + 0.3 * (v - 1)
        if v < -1:
            return -1 + 0.3 * (v + 1)
        return v
    for xx in (90, 270):
        out.append(cline(X(xx), Y(-1.6), X(xx), Y(1.6), GRAY, 0.8, "2 4"))
    out.append(cline(X(180), Y(-1.5), X(180), Y(1.5), CC, 1.0, "4 3"))
    out.append(note(X(90), Y(1.6) - 6, "N pole centre", 11) + note(X(270), Y(1.6) - 6, "S pole centre", 11))
    out.append(note(X(180), Y(-1.6) + 8, "GNA", 11))
    out.append(note(X(330), Y(-1.6) + 26, "position round the air gap (electrical degrees)", 11))
    shade = []
    for a, b in ((90, 178), (270, 358)):
        top = [(X(x / 2), Y(res(x / 2))) for x in range(2 * a, 2 * b + 1)]
        bot = [(X(x / 2), Y(res_sat(x / 2))) for x in range(2 * b, 2 * a - 1, -1)]
        shade.append(polygon(top + bot, PURPLE, PURPLE, op=0.25, width=0.5))
    out += shade
    out.append(poly(curve(bf, 0, 360, X, Y, 720), BLUE, 2.2))
    out.append(poly(curve(fa, 0, 360, X, Y, 360), RED, 1.6, dash="6 4"))
    out.append(poly(curve(res, 0, 360, X, Y, 720), PURPLE, 1.2, dash="3 3"))
    out.append(poly(curve(res_sat, 0, 360, X, Y, 720), PURPLE, 2.6))
    xs = [178 + i * 0.1 for i in range(0, 400)]
    xm = next(x for x in xs if res(x) <= 0)
    out.append(dot(X(xm), Y(0), 4.5, PURPLE))
    out.append(vec(X(xm) + 40, Y(0.55), X(xm) + 4, Y(0.06), PURPLE, 1.2, head=6))
    out.append(note(X(xm) + 42, Y(0.62), "new MNA: moved forward", 11, anchor="start", color=PURPLE))
    out.append(vec(X(14), Y(-1.4), X(64), Y(-1.4), CC, 1.4, head=7) + note(X(68), Y(-1.4), "rotation (generator)", 11, anchor="start"))
    lx, ly = 640, 60
    leg = [(BLUE, None, "main field flux"), (RED, "6 4", "armature mmf (cross)"), (PURPLE, None, "resultant flux"),
           (PURPLE, "3 3", "resultant, iron never saturating")]
    for k, (c, d, t) in enumerate(leg):
        out.append(cline(lx, ly + k * 20, lx + 26, ly + k * 20, c, 2.2, d) + note(lx + 32, ly + k * 20, t, 11, anchor="start"))
    out.append(polygon([(lx, ly + 74), (lx + 26, ly + 74), (lx + 26, ly + 86), (lx, ly + 86)], PURPLE, PURPLE, op=0.25, width=0.5))
    out.append(note(lx + 32, ly + 80, "flux lost to saturation", 11, anchor="start"))
    out.append(lines(lx, ly + 116, ["One tip of each pole gains flux,", "the other tip loses the same.",
                                    "Saturation stops part of the gain,", "so the total flux falls a little:",
                                    "the demagnetising effect."], 11, anchor="start", gap=15))
    return svg(870, 300, "\n".join(out))


def brush_shift():
    out = []
    cx, cy, R = 200, 160, 92
    th = 24
    out.append(pole_box(cx - R - 58, cy - 60, cx - R - 22, cy + 60, "N"))
    out.append(pole_box(cx + R + 22, cy - 60, cx + R + 58, cy + 60, "S"))
    for c in (90, 270):
        pts = [(cx, cy)] + [P(cx, cy, R + 10, c - th + 2 * th * i / 20) for i in range(21)]
        out.append(polygon(pts, RED, RED, op=0.16, width=0.6))
    out.append(circle(cx, cy, R, CC, GRAY, op=0.10))
    out.append(cline(cx, cy - R - 26, cx, cy + R + 26, CC, 1.0, "4 3"))
    out.append(note(cx, cy - R - 34, "GNA", 11))
    bx1, by1 = P(cx, cy, R + 24, 90 - th)
    bx2, by2 = P(cx, cy, R + 24, 270 - th)
    out.append(cline(bx1, by1, bx2, by2, GREEN, 2))
    for b in (90 - th, 270 - th):
        x, y = P(cx, cy, R + 12, b)
        out.append(circle(x, y, 7, GREEN, GREEN, op=0.8))
    tx, ty = P(cx, cy, R + 40, 90 - th)
    out.append(note(tx + 8, ty, "brush axis, shifted by θ", 11, anchor="start", color=GREEN))
    for i in range(24):
        a = 7.5 + i * 15
        x, y = P(cx, cy, R - 12, a)
        rel = (a - (90 - th)) % 360
        into = rel < 180
        inbelt = min(abs(a - 90), abs(a - 270)) < th
        col = RED if inbelt else BLUE
        out.append(cross_mark(x, y, 5.5, col) if into else dot_mark(x, y, 5.5, col))
    out.append(arc(cx, cy, R + 52, 150, 120, CC, 1.4))
    out.append(note(cx - 92, cy - 132, "rotation", 11, anchor="end"))
    out.append(note(cx - 34, cy + R + 22, "2θ", 12, color=RED, weight="bold"))
    out.append(note(cx - 30, cy - R - 20, "2θ", 12, color=RED, weight="bold"))
    lx = 440
    out.append(lines(lx, 60, ["Red belts (2θ wide, at the top and bottom):", "these conductors act like a coil whose axis",
                              "lies along the poles, pushing AGAINST", "the main field: demagnetising."], 12, anchor="start", color=RED, gap=16))
    out.append(lines(lx, 150, ["Blue conductors (all the rest):", "their axis is still at 90° to the poles:",
                               "cross-magnetising."], 12, anchor="start", color=BLUE, gap=16))
    out.append(lines(lx, 222, ["With θ = 0 the red belts vanish:", "armature reaction is purely cross."], 12, anchor="start", gap=16))
    return svg(760, 300, "\n".join(out))


def commutation():
    out = []
    out.append(note(170, 16, "A coil shorted by the brush", 13, weight="bold"))
    sw = 50
    for i in range(5):
        x = 30 + i * sw
        out.append(rbox(x, 150, x + sw - 6, 178, ORANGE, ORANGE, op=0.35, r=2, width=1))
        out.append(note(x + (sw - 6) / 2, 164, str(i + 1), 11))
    out.append(rbox(30 + sw + 16, 112, 30 + 3 * sw - 22, 146, CC, CC, op=0.7, r=3))
    out.append(note(30 + 2 * sw - 3, 100, "brush (+)", 12))
    out.append(vec(270, 196, 210, 196, CC, 1.4, head=7) + note(276, 196, "segments move", 11, anchor="start"))
    # coil C between segments 2 and 3
    x2, x3 = 30 + sw + 22, 30 + 2 * sw + 22
    out.append(path(f"M {x2} 178 L {x2} 214 C {x2} 250, {x3} 250, {x3} 214 L {x3} 178", RED, 2.4))
    out.append(note((x2 + x3) / 2, 262, "coil C: shorted, its current must reverse", 11, color=RED))
    # neighbouring coils
    out.append(path(f"M {x2 - sw + 10} 178 L {x2 - sw + 10} 206 L {x2 - 6} 206 L {x2 - 6} 178", CC, 1.4))
    out.append(path(f"M {x3 + 6} 178 L {x3 + 6} 206 L {x3 + sw - 10} 206 L {x3 + sw - 10} 178", CC, 1.4))
    out.append(note(36, 226, "+Ic from", 11, anchor="start") + note(36, 240, "the left path", 11, anchor="start"))
    out.append(note(282, 226, "−Ic: the", 11, anchor="start") + note(282, 240, "right path", 11, anchor="start"))
    out.append(note(200, 290, "The brush collects 2Ic. Coil C goes from +Ic to −Ic in the time Tc.", 11))
    # graph
    X, Y, parts = axes(420, 40, 270, 200, 0, 1.15, -1.3, 1.3, "time", "current in coil C")
    out += parts
    out.append(cline(X(1), Y(-1.3), X(1), Y(1.3), GRAY, 0.8, "3 3"))
    out.append(note(X(1), Y(-1.3) + 12, "Tc", 12, italic=True) + note(X(0) - 8, Y(1), "+Ic", 11, anchor="end")
               + note(X(0) - 8, Y(-1), "−Ic", 11, anchor="end"))
    out.append(cline(X(0), Y(1), X(1), Y(-1), GREEN, 2.4))
    late = curve(lambda t: 1 - 1.15 * t ** 2.6, 0, 1, X, Y)
    out.append(poly(late, RED, 2.4))
    out.append(cline(X(1), Y(1 - 1.15), X(1), Y(-1), RED, 1.6, "2 2"))
    over = curve(lambda t: 1 - 2.2 * (1 - (1 - t) ** 1.8) * 0.95, 0, 1, X, Y)
    out.append(poly(over, BLUE, 1.6, dash="5 3"))
    out.append(note(X(0.42), Y(-0.15), "ideal: straight line", 11, color=GREEN, anchor="end"))
    out.append(note(X(0.62), Y(0.95), "late (reactance voltage)", 11, color=RED, anchor="start"))
    out.append(note(X(0.97), Y(-0.5), "sudden jump: spark", 11, color=RED, anchor="end"))
    out.append(note(X(0.32), Y(-1.12), "too early (over-commutation)", 11, color=BLUE, anchor="start"))
    return svg(730, 300, "\n".join(out))


def interpoles():
    out = []
    cx, cy, R = 200, 175, 70
    out.append(path(f"M {cx - 150} {cy} a 150 150 0 1 0 300 0 a 150 150 0 1 0 -300 0 Z "
                    f"M {cx - 132} {cy} a 132 132 0 1 1 264 0 a 132 132 0 1 1 -264 0 Z", GRAY, 1.2, fill=GRAY, op=0.15))
    # main poles left (N) and right (S) with shoes
    for side, letter in ((-1, "N"), (1, "S")):
        col = RED if letter == "N" else BLUE
        x_out, x_in = cx + side * 132, cx + side * (R + 8)
        body = [(x_out, cy - 30), (x_out, cy + 30), (cx + side * 100, cy + 30), (cx + side * 100, cy - 30)]
        out.append(polygon(body, col, col, op=0.22))
        shoe = [P(cx, cy, R + 8, (180 if side < 0 else 0) + d) for d in range(-42, 43, 4)] + \
               [P(cx, cy, R + 30, (180 if side < 0 else 0) + d) for d in range(42, -43, -4)]
        out.append(polygon(shoe, col, col, op=0.22))
        out.append(note(cx + side * 118, cy, letter, 15, weight="bold"))
        for d in (-28, -10, 10, 28):
            x, y = P(cx, cy, R + 19, (180 if side < 0 else 0) + d)
            out.append(dot_mark(x, y, 5, PURPLE) if letter == "N" else cross_mark(x, y, 5, PURPLE))
    # interpoles top (s) and bottom (n)
    for side, letter in ((-1, "s"), (1, "n")):
        col = BLUE if letter == "s" else RED
        y_out, y_in = cy + side * 132, cy + side * (R + 8)
        out.append(polygon([(cx - 10, y_out), (cx + 10, y_out), (cx + 10, y_in), (cx - 10, y_in)], col, col, op=0.3))
        out.append(note(cx + 22, cy + side * 108, letter, 14, weight="bold", anchor="start"))
    out.append(circle(cx, cy, R, CC, GRAY, op=0.12))
    for i in range(16):
        a = 11.25 + i * 22.5
        x, y = P(cx, cy, R - 10, a)
        out.append(dot_mark(x, y, 4.5) if (a < 90 or a > 270) else cross_mark(x, y, 4.5))
    out.append(arc(cx, cy, R - 30, 150, 30, CC, 1.4))
    out.append(note(cx, cy - 22, "clockwise", 11))
    out.append(note(cx, cy + 14, "generator", 11))
    lx = 400
    out.append(lines(lx, 46, ["Interpoles (n, s): narrow poles on the GNA,", "in series with the armature.",
                              "Going clockwise: N, s, S, n. Each interpole has", "the polarity of the main pole AHEAD of it",
                              "(generator). For a motor: the pole BEHIND."], 12, anchor="start", gap=16))
    out.append(lines(lx, 150, ["Compensating winding (purple): conductors in", "slots in the pole faces, in series with the",
                               "armature. Each carries current OPPOSITE to the", "armature conductors facing it, so it cancels",
                               "the armature mmf under the whole pole face."], 12, anchor="start", color=PURPLE, gap=16))
    out.append(lines(lx, 254, ["Armature current: into the page under N,", "out of the page under S (generator, clockwise)."], 12, anchor="start", gap=16))
    return svg(760, 345, "\n".join(out))


# =====================================================================================
# Lesson 4
# =====================================================================================

def _arm(x, ytop, ybot, label="E"):
    """Armature branch: Ra on top, the emf circle below, between ytop and ybot on a vertical wire at x."""
    ym = (ytop + ybot) / 2
    return (cline(x, ytop, x, ym - 46) + resistor_v(x, ym - 46, ym - 16) + note(x - 12, ym - 31, "Ra", 12, anchor="end", italic=True)
            + cline(x, ym - 16, x, ym + 2) + emf_src(x, ym + 20, 18, label) + cline(x, ym + 38, x, ybot))


def gen_currents():
    out = []
    top, bot = 60, 210
    # (a) shunt
    ox = 20
    out.append(note(ox + 120, 18, "(a) Shunt generator", 13, weight="bold"))
    out.append(_arm(ox + 30, top, bot))
    out.append(cline(ox + 30, top, ox + 230, top) + cline(ox + 30, bot, ox + 230, bot))
    out.append(dot(ox + 120, top) + dot(ox + 120, bot))
    out.append(cline(ox + 120, top, ox + 120, 100) + coil_v(ox + 120, 100, 170, 4) + cline(ox + 120, 170, ox + 120, bot))
    out.append(note(ox + 134, 135, "Rsh", 12, anchor="start", italic=True))
    out.append(cline(ox + 210, top, ox + 210, 105) + rbox(ox + 191, 105, ox + 229, 165, CC, GREEN, op=0.15) + cline(ox + 210, 165, ox + 210, bot))
    out.append(note(ox + 210, 135, "load", 10))
    out.append(vec(ox + 44, top - 10, ox + 96, top - 10, RED, 1.8, head=7) + note(ox + 70, top - 22, "Ia", 12, color=RED, italic=True))
    out.append(vec(ox + 106, 88, ox + 106, 112, BLUE, 1.8, head=7) + note(ox + 100, 100, "Ish", 12, color=BLUE, anchor="end", italic=True))
    out.append(vec(ox + 150, top - 10, ox + 200, top - 10, GREEN, 1.8, head=7) + note(ox + 175, top - 22, "IL", 12, color=GREEN, italic=True))
    out.append(note(ox + 240, top, "+", 14) + note(ox + 240, bot, "−", 14))
    out.append(lines(ox + 120, 236, ["Ia = IL + Ish,  Ish = V / Rsh", "V = E − Ia Ra"], 12, gap=16))
    # (b) series
    ox = 270
    out.append(note(ox + 120, 18, "(b) Series generator", 13, weight="bold"))
    out.append(_arm(ox + 30, top, bot))
    out.append(cline(ox + 30, top, ox + 70, top) + coil_h(ox + 70, ox + 150, top, 4) + cline(ox + 150, top, ox + 210, top))
    out.append(note(ox + 110, top + 16, "Rse", 12, italic=True))
    out.append(cline(ox + 30, bot, ox + 210, bot))
    out.append(cline(ox + 210, top, ox + 210, 105) + rbox(ox + 191, 105, ox + 229, 165, CC, GREEN, op=0.15) + cline(ox + 210, 165, ox + 210, bot))
    out.append(note(ox + 210, 135, "load", 10))
    out.append(vec(ox + 160, top - 10, ox + 205, top - 10, RED, 1.8, head=7) + note(ox + 182, top - 22, "Ia = IL", 12, color=RED, italic=True))
    out.append(lines(ox + 120, 236, ["one current everywhere: Ia = Ise = IL", "V = E − Ia (Ra + Rse)"], 12, gap=16))
    # (c) long-shunt compound
    ox = 520
    out.append(note(ox + 125, 18, "(c) Long-shunt compound", 13, weight="bold"))
    out.append(_arm(ox + 30, top, bot))
    out.append(cline(ox + 30, top, ox + 50, top) + coil_h(ox + 50, ox + 110, top, 3) + cline(ox + 110, top, ox + 230, top))
    out.append(note(ox + 80, top + 16, "Rse", 12, italic=True))
    out.append(cline(ox + 30, bot, ox + 230, bot))
    out.append(dot(ox + 140, top) + dot(ox + 140, bot))
    out.append(cline(ox + 140, top, ox + 140, 100) + coil_v(ox + 140, 100, 170, 4) + cline(ox + 140, 170, ox + 140, bot))
    out.append(note(ox + 154, 135, "Rsh", 12, anchor="start", italic=True))
    out.append(cline(ox + 215, top, ox + 215, 105) + rbox(ox + 196, 105, ox + 234, 165, CC, GREEN, op=0.15) + cline(ox + 215, 165, ox + 215, bot))
    out.append(note(ox + 215, 135, "load", 10))
    out.append(lines(ox + 125, 236, ["Ia = Ise = IL + Ish", "V = E − Ia (Ra + Rse)"], 12, gap=16))
    out.append(note(375, 280, "Short shunt: the shunt field sits straight across the armature (before the series field).", 12))
    return svg(770, 294, "\n".join(out))


def e_vs_v():
    out = []
    for k, (title, gen) in enumerate([("E bigger than V: generator", True), ("E smaller than V: motor", False)]):
        ox = k * 360
        out.append(note(ox + 170, 12, title, 13, weight="bold", color=GREEN if gen else ORANGE))
        out.append(_arm(ox + 60, 50, 200, "E"))
        out.append(cline(ox + 60, 50, ox + 260, 50) + cline(ox + 60, 200, ox + 260, 200))
        out.append(cline(ox + 260, 50, ox + 260, 121) + battery_v(ox + 260, 125, CC, True, "mains V") + cline(ox + 260, 129, ox + 260, 200))
        if gen:
            out.append(vec(ox + 110, 40, ox + 210, 40, GREEN, 2, head=8) + note(ox + 160, 30, "Ia flows OUT of the machine", 11, color=GREEN))
            out.append(lines(ox + 160, 226, ["E pushes current into the mains", "E = V + Ia Ra"], 12, gap=16))
        else:
            out.append(vec(ox + 210, 40, ox + 110, 40, ORANGE, 2, head=8) + note(ox + 160, 30, "Ia flows INTO the machine", 11, color=ORANGE))
            out.append(lines(ox + 160, 226, ["the mains push current into it", "E = V − Ia Ra  (now called Eb)"], 12, gap=16))
        out.append(note(ox + 84, 128, "+", 13) + note(ox + 240, 112, "+", 13))
    return svg(700, 256, "\n".join(out))


def _occ(i):
    return 0.05 + 1.12 * math.tanh(i / 0.95)


def buildup_steps():
    out = []
    X, Y, parts = axes(60, 30, 520, 250, 0, 3.0, 0, 1.3, "field current If", "generated emf E")
    out += parts
    rf = 0.6
    out.append(poly(curve(_occ, 0, 3.0, X, Y), BLUE, 2.4))
    out.append(cline(X(0), Y(0), X(2.1), Y(2.1 * rf), GREEN, 2.2))
    pts = [(X(0), Y(_occ(0)))]
    i = 0.0
    for _ in range(14):
        e = _occ(i)
        i2 = e / rf
        pts.append((X(i2), Y(e)))
        pts.append((X(i2), Y(_occ(i2))))
        i = i2
    out.append(poly(pts, ORANGE, 1.6))
    # settle point
    lo, hi = 0.5, 3.0
    for _ in range(40):
        m = (lo + hi) / 2
        if _occ(m) > rf * m:
            lo = m
        else:
            hi = m
    out.append(dot(X(lo), Y(_occ(lo)), 5, PURPLE))
    out.append(note(X(lo) + 10, Y(_occ(lo)) + 16, "P: settles here", 12, anchor="start", color=PURPLE))
    out.append(note(X(2.8), Y(_occ(2.8)) + 16, "OCC", 12, color=BLUE))
    out.append(note(X(2.0) - 10, Y(2.0 * rf) - 4, "field line: V = If Rf", 12, color=GREEN, anchor="end"))
    out.append(note(X(0.16), Y(0.04), "residual emf", 11, anchor="start"))
    out.append(lines(X(1.25), Y(0.28), ["staircase: emf → field current →", "more flux → more emf ...",
                                        "Gap between the curves = voltage left", "over to grow If:  Lf dIf/dt = E − If Rf"],
                     11, anchor="start", color=ORANGE, gap=15))
    return svg(640, 330, "\n".join(out))


def critical_speed():
    out = []
    X, Y, parts = axes(60, 30, 500, 250, 0, 3.0, 0, 1.3, "field current If", "generated emf E")
    out += parts

    def occ0(i):
        return 1.2 * math.tanh(i / 0.95)
    k0 = 1.2 / 0.95
    rf = 0.85
    for frac, col, dash, lab in ((1.0, BLUE, None, "OCC at speed N"), (rf / k0, ORANGE, None, "OCC at the critical speed Nc"),
                                 (0.5, GRAY, "5 4", "OCC below Nc: no build-up")):
        out.append(poly(curve(lambda i: frac * occ0(i), 0, 3.0, X, Y), col, 2.2, dash=dash))
        out.append(note(X(3.0) + 6, Y(frac * occ0(3.0)), lab, 11, anchor="start", color=col))
    out.append(cline(X(0), Y(0), X(1.45), Y(1.45 * rf), GREEN, 2.2))
    out.append(note(X(1.45) + 6, Y(1.45 * rf) - 4, "field line, slope Rf", 11, color=GREEN, anchor="start"))
    out.append(lines(X(1.0), Y(0.36), ["E is proportional to speed, so the whole OCC shrinks", "as the speed falls. At Nc the OCC's starting slope",
                                       "just equals Rf: it only touches the field line.", "(Residual flux ignored in this sketch.)"],
                     11, anchor="start", gap=15))
    return svg(760, 330, "\n".join(out))


def shunt_ext():
    out = []
    X, Y, parts = axes(60, 30, 470, 240, 0, 6.5, 0, 1.15, "load current IL", "terminal voltage V")
    out += parts

    def il(v):
        return 18 * (1 - v) * v ** 0.8 + 1.5 * (1 - v) ** 6
    vv = [(il(1 - k / 300), 1 - k / 300) for k in range(301)]
    out.append(poly([(X(a), Y(b)) for a, b in vv], BLUE, 2.4))
    out.append(poly([(X(0), Y(1)), (X(6.0), Y(1 - 6.0 * 0.04))], GRAY, 1.6, dash="5 4"))
    out.append(note(X(6.0), Y(1 - 6.0 * 0.04) + 14, "separately excited (for comparison)", 11, anchor="end", color=GRAY))
    imax = max(vv, key=lambda p: p[0])
    out.append(dot(X(imax[0]), Y(imax[1]), 4.5, RED))
    out.append(note(X(imax[0]) + 10, Y(imax[1]), "breakdown point", 11, anchor="start", color=RED))
    out.append(note(X(imax[0]) + 10, Y(imax[1]) + 15, "(largest current)", 11, anchor="start", color=RED))
    out.append(dot(X(1.5), Y(0), 4.5, RED))
    out.append(note(X(0.12), Y(0.36), "short circuit: only residual flux", 11, anchor="start"))
    out.append(note(X(0.12), Y(0.36) + 15, "is left, so the current is small", 11, anchor="start"))
    out.append(vec(X(0.9), Y(0.22), X(1.45), Y(0.03), CC, 1.1, head=6))
    out.append(note(X(1.1), Y(0.78), "normal working range:", 11, anchor="start", color=BLUE))
    out.append(note(X(1.1), Y(0.78) + 15, "the top part of the curve", 11, anchor="start", color=BLUE))
    out.append(note(X(3.6), Y(0.28), "load resistance too small:", 11, anchor="start"))
    out.append(note(X(3.6), Y(0.28) + 15, "voltage collapses", 11, anchor="start"))
    return svg(680, 310, "\n".join(out))


# =====================================================================================
# Lesson 5
# =====================================================================================

def motor_torque():
    out = []
    cx, cy, R = 200, 160, 82
    out.append(pole_box(cx - R - 60, cy - 70, cx - R - 24, cy + 70, "N"))
    out.append(pole_box(cx + R + 24, cy - 70, cx + R + 60, cy + 70, "S"))
    for dy in (-50, -18, 18, 50):
        out.append(cline(cx - R - 22, cy + dy, cx + R + 22, cy + dy, BLUE, 0.8, "4 4"))
    out.append(circle(cx, cy, R, CC, GRAY, op=0.12))
    for a in (135, 160, 180, 200, 225):
        x, y = P(cx, cy, R - 12, a)
        out.append(cross_mark(x, y, 6))
        out.append(vec(x - 22, y - 12, x - 22, y + 14, RED, 2, head=7))
    for a in (45, 20, 0, -20, -45):
        x, y = P(cx, cy, R - 12, a)
        out.append(dot_mark(x, y, 6))
        out.append(vec(x + 22, y + 12, x + 22, y - 14, RED, 2, head=7))
    out.append(arc(cx, cy, 40, 60, 300, GREEN, 2.4))
    out.append(note(cx, cy + R + 18, "the armature turns anticlockwise", 12, color=GREEN))
    lx = 420
    out.append(lines(lx, 60, ["Under N: current into the page,", "force (red) DOWN."], 12, anchor="start", gap=16))
    out.append(lines(lx, 110, ["Under S: the commutator has reversed", "the current (out of the page), and the",
                               "field is reversed too: force UP."], 12, anchor="start", gap=16))
    out.append(lines(lx, 178, ["Down on the left + up on the right:", "every force turns the armature",
                               "the same way. Their sum is the torque."], 12, anchor="start", gap=16, color=GREEN))
    out.append(note(cx, 300, "Field (blue) runs from N to S.  Fleming's left-hand rule.", 12))
    return svg(720, 316, "\n".join(out))


def motor_circuit():
    out = []
    for k, (title, start) in enumerate([("Running: V = Eb + Ia Ra", False), ("At the first instant: Eb = 0", True)]):
        ox = k * 360
        out.append(note(ox + 170, 10, title, 13, weight="bold", color=RED if start else CC))
        x = ox + 230
        out.append(cline(ox + 60, 50, x, 50) + cline(ox + 60, 230, x, 230))
        out.append(cline(ox + 60, 50, ox + 60, 136) + battery_v(ox + 60, 140, CC, True) + cline(ox + 60, 144, ox + 60, 230))
        out.append(note(ox + 36, 140, "V", 14, italic=True, anchor="end") + note(ox + 80, 124, "+", 12))
        out.append(cline(x, 50, x, 70) + resistor_v(x, 70, 104) + note(x + 14, 87, "Ra", 12, anchor="start", italic=True))
        out.append(cline(x, 104, x, 128))
        if start:
            out.append(emf_src(x, 150, 22, "0"))
            out.append(note(x + 30, 150, "Eb = 0: still, no flux cut", 11, anchor="start"))
        else:
            out.append(emf_src(x, 150, 22, "Eb") + note(x + 4, 120, "+", 12, anchor="start"))
            out.append(note(x + 30, 150, "pushes back", 11, anchor="start"))
        out.append(cline(x, 172, x, 230))
        if start:
            out.append(vec(ox + 90, 40, ox + 200, 40, RED, 4, head=11) + note(ox + 145, 27, "Ia = V / Ra: huge", 12, color=RED))
            out.append(lines(ox + 170, 256, ["Only the tiny Ra limits the current,", "e.g. 230 V / 0.4 Ω = 575 A."], 12, gap=16))
        else:
            out.append(vec(ox + 90, 40, ox + 200, 40, ORANGE, 2, head=8) + note(ox + 145, 28, "Ia", 12, color=ORANGE, italic=True))
            out.append(lines(ox + 170, 256, ["Ia = (V − Eb) / Ra", "only the small difference drives Ia"], 12, gap=16))
    return svg(720, 290, "\n".join(out))


def self_regulation():
    out = []
    boxes = [["load torque", "increases"], ["speed falls", "a little"], ["Eb = Kφω", "falls"],
             ["Ia = (V − Eb)/Ra", "rises"], ["T = KφIa", "rises"]]
    pos = [(330, 44), (550, 130), (450, 236), (210, 236), (110, 130)]
    for k, (x, y) in enumerate(pos):
        col = RED if k == 0 else (GREEN if k == 4 else BLUE)
        out.append(tbox(x - 78, y - 22, x + 78, y + 22, boxes[k], col, col, size=12))
    arrows = [((408, 52), (500, 106)), ((540, 154), (490, 212)), ((370, 236), (290, 236)), ((170, 212), (120, 154))]
    for (x1, y1), (x2, y2) in arrows:
        out.append(vec(x1, y1, x2, y2, CC, 1.6, head=8))
    out.append(path("M 130 106 C 160 60, 200 44, 250 44", GREEN, 1.6, dash="5 4"))
    out.append(note(330, 132, "The loop stops when the motor torque", 12, color=GREEN))
    out.append(note(330, 148, "equals the load torque again.", 12, color=GREEN))
    out.append(note(330, 290, "Take load off and every arrow reverses: speed up, Eb up, Ia down.", 12))
    return svg(660, 304, "\n".join(out))


def pm_curve():
    out = []
    X, Y, parts = axes(60, 30, 500, 230, 0, 1.0, 0, 1.15, "armature current Ia", "")
    out += parts
    out.append(rbox(X(0), Y(1.1), X(0.07), Y(0), GREEN, GREEN, op=0.12, width=0.6))
    out.append(poly(curve(lambda x: 4 * x * (1 - x), 0, 1, X, Y), RED, 2.4))
    out.append(poly(curve(lambda x: 1 - x, 0, 1, X, Y), BLUE, 1.8, dash="6 4"))
    out.append(cline(X(0.5), Y(0), X(0.5), Y(1.0), GRAY, 1, "3 3"))
    out.append(note(X(0.5), Y(0) + 14, "V / 2Ra", 12, italic=True) + note(X(1.0), Y(0) + 14, "V / Ra", 12, italic=True))
    out.append(note(X(0.52), Y(1.04), "largest Pm: Eb = V/2", 12, anchor="start", color=RED))
    out.append(note(X(0.75), Y(0.83), "Pm = Eb Ia = (V − Ia Ra) Ia", 12, anchor="start", color=RED))
    out.append(note(X(0.62), Y(0.3), "armature efficiency Eb/V", 12, anchor="start", color=BLUE))
    out.append(note(X(0.62), Y(0.3) + 15, "(only 50 % at the peak)", 11, anchor="start", color=BLUE))
    out.append(note(X(0.09), Y(1.08), "real motors work here", 11, anchor="start", color=GREEN))
    out.append(note(X(0.09), Y(1.08) + 14, "(Ia a few % of V/Ra)", 11, anchor="start", color=GREEN))
    return svg(700, 300, "\n".join(out))


def nt_line():
    out = []
    X, Y, parts = axes(110, 30, 460, 230, 0, 1.6, 0, 1.2, "torque T", "speed ω")
    out += parts
    slope = 0.07
    out.append(poly([(X(0), Y(1)), (X(1.55), Y(1 - 1.55 * slope))], BLUE, 2.6))
    out.append(cline(X(1), Y(0), X(1), Y(1 - slope), GRAY, 1, "3 3") + cline(X(0), Y(1 - slope), X(1), Y(1 - slope), GRAY, 1, "3 3"))
    out.append(dot(X(1), Y(1 - slope), 4.5, RED) + note(X(1) + 8, Y(1 - slope) + 16, "rated load", 11, anchor="start", color=RED))
    out.append(note(X(1), Y(0) + 14, "rated T", 11))
    out.append(note(X(0) - 8, Y(1), "ω0 = V/Kφ", 12, anchor="end", italic=True))
    out.append(note(X(0.5), Y(1.1), "drop = Ra T / (Kφ)²: small, since Ra is small", 12, anchor="start", color=BLUE))
    out.append(lines(X(0.15), Y(0.5), ["If this line is carried on, it reaches ω = 0 at the",
                                       "stall torque, 10 to 20 times the rated torque.",
                                       "The working part is the short flat bit near the top."], 11, anchor="start", gap=15))
    return svg(680, 300, "\n".join(out))


# =====================================================================================
# Lesson 6
# =====================================================================================

def flux_load():
    out = []
    X, Y, parts = axes(60, 30, 470, 240, 0, 2.0, 0, 1.4, "armature current Ia (load)", "flux per pole φ")
    out += parts
    sets = [(lambda i: 0.85, BLUE, "shunt: constant"),
            (lambda i: 1.25 * math.tanh(i / 0.9), RED, "series: grows with Ia, then saturates"),
            (lambda i: 0.85 + 0.45 * math.tanh(i / 1.2), GREEN, "cumulative compound: rises"),
            (lambda i: 0.85 - 0.22 * i, ORANGE, "differential compound: falls")]
    for f, col, lab in sets:
        out.append(poly(curve(f, 0, 2.0, X, Y), col, 2.4))
        dy = 8 if col == RED else (-6 if col == GREEN else 0)
        out.append(note(X(2.0) + 8, Y(f(2.0)) + dy, lab, 11, anchor="start", color=col))
    out.append(note(X(1.0), Y(0.12), "Everything about the three motors comes from this one picture.", 11))
    return svg(800, 310, "\n".join(out))


def char_panels():
    out = []
    rows = [
        ("Shunt motor (φ constant)", BLUE,
         [[(x / 20, x / 20) for x in range(0, 21)]],
         [[(x / 20, 1 - 0.08 * x / 20) for x in range(0, 21)]],
         [[(x / 20, 1 - 0.08 * x / 20) for x in range(0, 21)]]),
        ("Series motor (φ grows with Ia)", RED,
         [[(x / 20, 0.9 * (x / 20) ** 2 if x <= 13 else 0.9 * 0.4225 + 1.17 * (x / 20 - 0.65)) for x in range(0, 21)]],
         [[(x / 20, min(1.15, 0.22 / (x / 20))) for x in range(2, 21)]],
         [[(x / 20, min(1.15, 0.3 / math.sqrt(x / 20))) for x in range(1, 21)]]),
    ]
    heads = [("armature current Ia", "torque T"), ("armature current Ia", "speed N"), ("torque T", "speed N")]
    for r, (title, col, a, b, c) in enumerate(rows):
        y0 = 30 + r * 190
        out.append(note(10, y0 - 12, title, 13, anchor="start", weight="bold", color=col))
        for k, series in enumerate((a, b, c)):
            body = plot(series, xmax=1.05, ymin=0, ymax=1.2, w=240, h=140, xlabel="", ylabel=heads[k][1], label_origin=False)
            body = body.replace('stroke="currentColor" stroke-width="2.0"', f'stroke="{col}" stroke-width="2.4"')
            out.append(g(10 + k * 250, y0, body))
            out.append(note(10 + k * 250 + 140, y0 + 150, heads[k][0], 11))
    out.append(note(70, 90, "straight line", 11, anchor="start", color=BLUE))
    out.append(note(320, 105, "falls only a little", 11, anchor="start", color=BLUE))
    out.append(note(570, 105, "nearly flat", 11, anchor="start", color=BLUE))
    out.append(note(105, 275, "T grows as Ia²,", 11, anchor="start", color=RED) + note(105, 289, "then as Ia", 11, anchor="start", color=RED))
    out.append(note(370, 250, "very high speed", 11, anchor="start", color=RED) + note(370, 264, "at small Ia", 11, anchor="start", color=RED))
    out.append(note(610, 265, "T × N² nearly", 11, anchor="start", color=RED) + note(610, 279, "constant", 11, anchor="start", color=RED))
    return svg(760, 385, "\n".join(out))


def series_ac():
    out = []
    t = [i / 100 for i in range(0, 201)]
    i_pts = [(x, math.sin(2 * math.pi * x)) for x in t]
    T_pts = [(x, math.sin(2 * math.pi * x) ** 2) for x in t]
    top = plot([i_pts], xmax=2, ymin=-1.2, ymax=1.2, w=640, h=120, xlabel="time", ylabel="current i = armature current = field current")
    bot = plot([T_pts], xmax=2, ymin=0, ymax=1.2, w=640, h=110, xlabel="time", ylabel="torque, proportional to φ × i, so to i²",
               guides=[((0, 0.5), (2, 0.5))], notes=[(1.0, 0.62, "average", "middle")])
    body = g(0, 4, top) + g(0, 130, bot)
    body += note(330, 258, "Current and flux change sign together, so their product never goes negative.", 12)
    body += note(330, 276, "The torque pulsates at twice the supply frequency but always pushes the same way.", 12)
    return svg(700, 292, body)


# =====================================================================================
# Lesson 7
# =====================================================================================

def starter_steps():
    out = []
    X, Y, parts = axes(70, 30, 540, 170, 0, 5.2, 0, 1.25, "time", "armature current")
    out += parts
    i1, i2 = 1.0, 0.5
    pts = [(X(0), Y(0)), (X(0), Y(i1))]
    t = 0
    durs = [1.0, 0.85, 0.72, 0.62]
    for k, d in enumerate(durs):
        tau = d / math.log(i1 / i2 * 1.0) if False else d / 0.6931
        for j in range(1, 31):
            tt = t + d * j / 30
            pts.append((X(tt), Y(i1 * math.exp(-(tt - t) / tau))))
        out.append(note(X(t + d / 2), Y(1.13), f"stud {k + 1}", 11))
        t += d
        if k < len(durs) - 1:
            pts.append((X(t), Y(i1)))
    pts.append((X(t), Y(i1)))
    for j in range(1, 41):
        tt = t + 1.5 * j / 40
        pts.append((X(tt), Y(0.32 + (i1 - 0.32) * math.exp(-(tt - t) / 0.3))))
    out.append(note(X(t + 0.75), Y(1.13), "all cut out", 11))
    out.append(poly(pts, RED, 2.2))
    out.append(cline(X(0), Y(i1), X(5.1), Y(i1), GRAY, 1, "4 3") + cline(X(0), Y(i2), X(4.0), Y(i2), GRAY, 1, "4 3"))
    out.append(note(X(0) - 8, Y(i1), "I1 (max)", 11, anchor="end") + note(X(0) - 8, Y(i2), "I2 (min)", 11, anchor="end"))
    out.append(note(X(4.5), Y(0.42) - 2, "running current", 11))
    X2, Y2, parts2 = axes(70, 230, 540, 110, 0, 5.2, 0, 1.1, "time", "speed")
    out += parts2
    sp = []
    t = 0
    w = 0.0
    for k, d in enumerate(durs + [1.5]):
        tau = (d / 0.6931) if k < 4 else 0.3
        for j in range(0, 31):
            tt = t + d * j / 30
            sp.append((X2(tt), Y2(min(1.0, w + (1.0 - w) * (1 - math.exp(-(tt - t) / (tau * 2.2)))))))
        w = min(1.0, w + (1.0 - w) * (1 - math.exp(-d / (tau * 2.2))))
        t += d
    out.append(poly(sp, GREEN, 2.2))
    out.append(note(X(2.6), Y2(0.3), "speed (and so Eb) rises on every stud", 11, color=GREEN))
    return svg(680, 390, "\n".join(out))


def control_lines():
    out = []
    panels = [
        ("(a) Armature resistance", [(1.0, 0.07, ""), (1.0, 0.25, "more R"), (1.0, 0.45, "even more R")], "same no-load speed, steeper"),
        ("(b) Armature voltage", [(1.0, 0.07, "full V"), (0.7, 0.07, "lower V"), (0.4, 0.07, "lower still")], "parallel lines: slope unchanged"),
        ("(c) Field weakening", [(1.0, 0.07, "full field"), (1.35, 0.13, "weaker"), (1.7, 0.22, "weaker still")], "higher speed, steeper line"),
    ]
    for k, (title, lines_, cap) in enumerate(panels):
        ox = 10 + k * 245
        out.append(note(ox + 115, 14, title, 12, weight="bold"))
        X, Y, parts = axes(ox + 30, 40, 180, 170, 0, 1.4, 0, 1.9, "T", "speed")
        out += parts
        out.append(cline(X(1), Y(0), X(1), Y(1.85), GRAY, 1, "3 3"))
        out.append(note(X(1), Y(0) + 13, "rated T", 10))
        cols = [BLUE, ORANGE, RED]
        for j, (w0, sl, lab) in enumerate(lines_):
            out.append(poly([(X(0), Y(w0)), (X(1.35), Y(w0 - sl * 1.35 * (w0 if k == 0 else 1)))], cols[j], 2.2))
            if lab:
                out.append(note(X(1.38), Y(w0 - sl * 1.35 * (w0 if k == 0 else 1)), lab, 10, anchor="start", color=cols[j]))
        out.append(note(ox + 115, 246, cap, 11))
    return svg(800, 262, "\n".join(out))


def ward_leonard():
    out = []
    out.append(tbox(20, 60, 150, 120, ["AC motor", "(constant speed)"], CC, GRAY, size=12))
    out.append(tbox(210, 60, 340, 120, ["DC generator G", "armature"], BLUE, BLUE, size=12))
    out.append(tbox(470, 60, 600, 120, ["DC motor M", "armature"], ORANGE, ORANGE, size=12))
    out.append(tbox(660, 60, 760, 120, ["load"], GREEN, GREEN, size=12))
    out.append(cline(150, 90, 210, 90, CC, 4) + note(180, 78, "shaft", 11))
    out.append(cline(600, 90, 660, 90, CC, 4) + note(630, 78, "shaft", 11))
    out.append(cline(340, 74, 470, 74, BLUE, 2) + cline(340, 106, 470, 106, BLUE, 2))
    out.append(note(405, 62, "armature voltage Vg", 12, color=BLUE) + note(405, 120, "goes straight to M", 11, color=BLUE))
    out.append(tbox(20, 170, 200, 220, ["DC exciter supply", "(constant)"], CC, None, size=12))
    out.append(tbox(240, 170, 400, 220, ["G field: rheostat +", "reversing switch"], BLUE, BLUE, size=12))
    out.append(tbox(470, 170, 620, 220, ["M field: constant", "(full flux)"], ORANGE, ORANGE, size=12))
    out.append(vec(200, 195, 238, 195, CC, 1.6, head=7) + vec(320, 168, 290, 124, BLUE, 1.6, head=7))
    out.append(path("M 110 220 L 110 250 L 545 250 L 545 222", CC, 1.6) + vec(545, 250, 545, 223, CC, 1.6, head=7))
    out.append(vec(545, 168, 545, 124, ORANGE, 1.6, head=7))
    out.append(lines(390, 286, ["Turn G's field from zero to full: Vg goes from 0 to rated, so M runs from 0 to base speed, smoothly.",
                                "Reverse G's field: Vg reverses, and M runs the other way. Above base speed: weaken M's field."], 12, gap=16))
    return svg(780, 318, "\n".join(out))


def braking():
    out = []
    titles = [("(a) Dynamic (rheostatic)", ORANGE), ("(b) Plugging", RED), ("(c) Regenerative", GREEN)]
    for k, (title, col) in enumerate(titles):
        ox = k * 250
        out.append(note(ox + 120, 14, title, 13, weight="bold", color=col))
        xa = ox + 170
        out.append(cline(xa, 50, xa, 104) + emf_src(xa, 126, 22, "Eb") + cline(xa, 148, xa, 220))
        out.append(note(xa + 6, 96, "+", 12, anchor="start"))
        if k == 0:
            out.append(cline(ox + 60, 50, xa, 50) + cline(ox + 60, 220, xa, 220))
            out.append(cline(ox + 60, 50, ox + 60, 100) + resistor_v(ox + 60, 100, 170) + cline(ox + 60, 170, ox + 60, 220))
            out.append(note(ox + 46, 135, "Rb", 12, anchor="end", italic=True))
            out.append(vec(xa - 20, 40, ox + 80, 40, col, 2, head=8) + note(ox + 115, 28, "current out of the + end", 11, color=col))
            out.append(lines(ox + 120, 246, ["armature taken off the supply,", "field kept on. Kinetic energy", "→ heat in Rb."], 11, gap=14))
        elif k == 1:
            out.append(cline(ox + 60, 50, xa, 50) + cline(ox + 60, 220, xa, 220))
            out.append(cline(ox + 60, 50, ox + 60, 86) + resistor_v(ox + 60, 86, 130) + cline(ox + 60, 130, ox + 60, 156))
            out.append(battery_v(ox + 60, 160, CC, False) + cline(ox + 60, 164, ox + 60, 220))
            out.append(note(ox + 46, 108, "R", 12, anchor="end", italic=True) + note(ox + 38, 160, "V", 12, anchor="end", italic=True))
            out.append(note(ox + 76, 172, "+ is now", 10, anchor="start") + note(ox + 76, 184, "at the bottom", 10, anchor="start"))
            out.append(vec(xa - 20, 40, ox + 80, 40, col, 3, head=10) + note(ox + 115, 28, "V and Eb push the same way", 11, color=col))
            out.append(lines(ox + 120, 246, ["supply leads to the armature", "swapped: about 2V drives the", "current. Cut off at zero speed!"], 11, gap=14))
        else:
            out.append(cline(ox + 60, 50, xa, 50) + cline(ox + 60, 220, xa, 220))
            out.append(cline(ox + 60, 50, ox + 60, 131) + battery_v(ox + 60, 135, CC, True) + cline(ox + 60, 139, ox + 60, 220))
            out.append(note(ox + 38, 135, "V", 12, anchor="end", italic=True) + note(ox + 76, 120, "+", 12))
            out.append(vec(xa - 20, 40, ox + 80, 40, col, 2, head=8) + note(ox + 115, 28, "Eb > V: current back to V", 11, color=col))
            out.append(lines(ox + 120, 246, ["load drives the motor above", "no-load speed. Energy goes", "back into the supply."], 11, gap=14))
    return svg(750, 292, "\n".join(out))


# =====================================================================================
# Lesson 8
# =====================================================================================

def loss_tree():
    out = []
    out.append(tbox(330, 10, 470, 46, ["Total losses"], CC, GRAY, size=13, weight="bold"))
    groups = [(30, ["Copper losses (I²R)"], [("armature Ia²Ra", RED), ("series field Ise²Rse", RED),
                                              ("brush contact ≈ 2 V × Ia", RED), ("shunt field V × Ish", BLUE)]),
              (300, ["Iron (core) losses"], [("hysteresis", BLUE), ("eddy currents", BLUE)]),
              (560, ["Mechanical losses"], [("bearing and brush friction", BLUE), ("windage (air)", BLUE)])]
    for x, head, kids in groups:
        out.append(tbox(x, 80, x + 210, 112, head, CC, None, size=12, weight="bold"))
        out.append(path(f"M 400 46 L 400 62 L {x + 105} 62 L {x + 105} 80", CC, 1.2))
        for j, (t, col) in enumerate(kids):
            y = 134 + j * 40
            out.append(tbox(x + 20, y, x + 210, y + 30, [t], col, col, size=11))
            out.append(path(f"M {x + 8} 112 L {x + 8} {y + 15} L {x + 20} {y + 15}", CC, 1.0))
    out.append(rbox(30, 312, 50, 326, RED, RED, op=0.15) + note(56, 319, "variable: grows with load (I² for copper, I for brushes)", 12, anchor="start"))
    out.append(rbox(380, 312, 400, 326, BLUE, BLUE, op=0.15) + note(406, 319, "constant: same at every load (for fixed V, speed)", 12, anchor="start"))
    out.append(note(400, 346, "Iron + mechanical = rotational (stray) losses.  Rotational + shunt field = constant losses Wc.", 12))
    return svg(800, 362, "\n".join(out))


def gen_power_flow():
    out = []
    boxes = [(10, "Mechanical input", "T × ω (from the engine)"), (250, "Power developed", "E × Ia"), (490, "Electrical output", "V × IL")]
    for x, a, b in boxes:
        out.append(tbox(x, 20, x + 200, 82, [a, b], BLUE, BLUE, size=12))
    for x in (210, 450):
        out.append(vec(x, 51, x + 38, 51, CC, 1.8, head=8))
        out.append(vec(x + 19, 51, x + 19, 116, RED, 1.6, head=8))
    out.append(lines(229, 132, ["rotational losses:", "iron + friction + windage"], 12, color=RED, gap=16))
    out.append(lines(469, 132, ["copper losses:", "Ia²Ra + field + brush"], 12, color=RED, gap=16))
    out.append(note(350, 182, "A generator loses power in the reverse order of a motor: rotational first, then copper.", 12))
    return svg(700, 198, "\n".join(out))


def eff_curve():
    out = []
    X, Y, parts = axes(70, 30, 500, 240, 0, 2.4, 0, 4.2, "load current (1 = the best load)", "losses")
    out += parts
    out.append(poly(curve(lambda i: 1.0, 0, 2.4, X, Y), BLUE, 2.2))
    out.append(poly(curve(lambda i: i * i, 0, 2.0, X, Y), RED, 2.2))
    out.append(poly(curve(lambda i: 1 + i * i, 0, 1.75, X, Y), GRAY, 1.4, dash="5 4"))
    k = 20.0

    def eta(i):
        return k * i / (k * i + 1 + i * i) if i > 0 else 0
    out.append(poly(curve(lambda i: 4.0 * eta(i), 0.02, 2.4, X, Y), GREEN, 2.6))
    out.append(cline(X(1), Y(0), X(1), Y(4.1), GRAY, 1, "3 3"))
    out.append(dot(X(1), Y(1), 4.5, PURPLE) + dot(X(1), Y(4 * eta(1)), 4.5, GREEN))
    out.append(note(X(2.4) + 6, Y(1.0), "constant loss Wc", 11, anchor="start", color=BLUE))
    out.append(note(X(2.0) + 6, Y(4.0), "copper loss I²Ra", 11, anchor="start", color=RED))
    out.append(note(X(1.75) + 6, Y(1 + 1.75 ** 2), "total loss", 11, anchor="start", color=GRAY))
    out.append(note(X(2.4) + 6, Y(4 * eta(2.4)), "efficiency η", 11, anchor="start", color=GREEN))
    out.append(note(X(1) + 6, Y(1) + 16, "copper loss = constant loss", 11, anchor="start", color=PURPLE))
    out.append(note(X(1) + 6, Y(4 * eta(1)) - 14, "η is highest here", 11, anchor="start", color=GREEN))
    out.append(note(X(0.05), Y(4 * eta(0.1)) + 6, "light load: Wc", 11, anchor="start") + note(X(0.05), Y(4 * eta(0.1)) + 20, "spoils η", 11, anchor="start"))
    return svg(720, 310, "\n".join(out))


def swinburne():
    out = []
    top, bot = 50, 230
    out.append(note(20, top, "+", 14) + note(20, bot, "−", 14))
    out.append(cline(30, top, 90, top) + circle(110, top, 16, CC) + note(110, top, "A", 12) + cline(126, top, 480, top))
    out.append(note(110, top - 26, "I0 (total, no load)", 11))
    out.append(cline(30, bot, 480, bot))
    out.append(dot(230, top) + dot(230, bot))
    out.append(cline(230, top, 230, 70) + circle(230, 86, 16, CC) + note(230, 86, "A", 12) + cline(230, 102, 230, 112))
    out.append(note(254, 86, "Ish", 11, anchor="start", italic=True))
    out.append(coil_v(230, 112, 172, 4) + cline(230, 172, 230, bot) + note(250, 142, "shunt field", 11, anchor="start"))
    out.append(dot(150, top) + dot(150, bot) + cline(150, top, 150, 120) + circle(150, 140, 16, CC) + note(150, 140, "V", 12) + cline(150, 156, 150, bot))
    out.append(cline(400, top, 400, 118) + emf_src(400, 140, 22, "M") + cline(400, 162, 400, bot))
    out.append(cline(422, 140, 470, 140, CC, 4) + note(500, 132, "shaft free:", 11, anchor="start") + note(500, 148, "no load", 11, anchor="start"))
    out.append(note(380, 98, "Ia0 = I0 − Ish", 11, anchor="end", italic=True))
    out.append(lines(300, 266, ["Rated voltage, rated speed (set by the field rheostat), nothing on the shaft.",
                                "Input V × I0 = constant losses + the tiny Ia0² Ra."], 12, gap=16))
    return svg(620, 300, "\n".join(out))


def hopkinson():
    out = []
    top, bot = 50, 250
    out.append(note(20, top, "+", 14) + note(20, bot, "−", 14) + cline(30, top, 600, top) + cline(30, bot, 600, bot))
    out.append(vec(40, top - 12, 110, top - 12, PURPLE, 2, head=8) + note(75, top - 26, "I1 from the supply", 11, color=PURPLE))
    out.append(cline(220, top, 220, 128) + emf_src(220, 150, 24, "M") + cline(220, 174, 220, bot))
    out.append(cline(440, top, 440, 128) + emf_src(440, 150, 24, "G") + cline(440, 174, 440, bot))
    out.append(cline(244, 150, 416, 150, CC, 4) + note(330, 138, "coupled shafts", 11))
    out.append(vec(232, 70, 232, 116, ORANGE, 2, head=8) + note(240, 90, "I1 + I2 into M", 11, anchor="start", color=ORANGE))
    out.append(vec(428, 116, 428, 70, GREEN, 2, head=8) + note(420, 90, "I2 out of G", 11, anchor="end", color=GREEN))
    out.append(vec(400, top - 12, 300, top - 12, GREEN, 2, head=8) + note(350, top - 26, "G's output goes to M", 11, color=GREEN))
    out.append(note(190, 196, "motor", 11, anchor="end") + note(470, 196, "generator", 11, anchor="start"))
    out.append(lines(320, 280, ["M drives G; G's output is fed back to M. The supply gives only I1, i.e. just the losses of both.",
                                "If both have the same efficiency η:  η × η = V I2 ÷ V (I1 + I2),  so  η = √(I2 / (I1 + I2))."], 12, gap=16))
    return svg(660, 312, "\n".join(out))


FIGS = {
    "em2-two-laws": two_laws,
    "em2-coil-angles": coil_angles,
    "em2-coil-waveform": coil_waveform,
    "em2-coil-sides": coil_sides,
    "em2-both-actions": both_actions,
    "em2-pole-pitch": pole_pitch,
    "em2-lap-wave": lap_wave,
    "em2-ring-paths": ring_paths,
    "em2-emf-derive": emf_derive,
    "em2-conductor-current": conductor_current,
    "em2-gap-flux": gap_flux,
    "em2-brush-shift": brush_shift,
    "em2-commutation": commutation,
    "em2-interpoles": interpoles,
    "em2-gen-currents": gen_currents,
    "em2-e-vs-v": e_vs_v,
    "em2-buildup-steps": buildup_steps,
    "em2-critical-speed": critical_speed,
    "em2-shunt-ext": shunt_ext,
    "em2-motor-torque": motor_torque,
    "em2-motor-circuit": motor_circuit,
    "em2-self-regulation": self_regulation,
    "em2-pm-curve": pm_curve,
    "em2-nt-line": nt_line,
    "em2-flux-load": flux_load,
    "em2-char-panels": char_panels,
    "em2-series-ac": series_ac,
    "em2-starter-steps": starter_steps,
    "em2-control-lines": control_lines,
    "em2-ward-leonard": ward_leonard,
    "em2-braking": braking,
    "em2-loss-tree": loss_tree,
    "em2-gen-power-flow": gen_power_flow,
    "em2-eff-curve": eff_curve,
    "em2-swinburne": swinburne,
    "em2-hopkinson": hopkinson,
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    for k, fn in FIGS.items():
        if not only or k in only:
            write(k, fn())
            print("wrote", k)
