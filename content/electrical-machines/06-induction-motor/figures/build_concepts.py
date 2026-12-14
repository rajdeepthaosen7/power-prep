"""More concept figures for Electrical Machines Ch 6 (added Dec 2026 when the notes were rewritten).
Run: python3 build_concepts.py [keys]. Lines and text use currentColor (day and night mode); colours carry meaning.
The older concept figures are made by build_figures.py; question figures (q-*.svg) are not made here."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, cline, circle, coil_h, dot, lines,  # noqa: E402
                    note, path, poly, rbox, resistor_h, resistor_v, coil_v, source, svg, vec, writer)
from svgkit import plot  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
write = writer(OUT)


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def kloss(s, sm, tm=1.0):
    if abs(s) < 1e-9:
        return 0.0
    return 2 * tm / (s / sm + sm / s)


def arc(cx, cy, r, d1, d2, color=CC, width=1.6, dash=None, head=True):
    """Arc from angle d1 to d2 (degrees, counter-clockwise positive), with an arrow head at the end."""
    x1, y1 = pol(cx, cy, r, d1)
    x2, y2 = pol(cx, cy, r, d2)
    large = 1 if abs(d2 - d1) > 180 else 0
    sweep = 0 if d2 > d1 else 1
    out = [path(f"M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} {sweep} {x2:.1f} {y2:.1f}", color, width, dash=dash)]
    if head:
        step = 4 if d2 > d1 else -4
        bx, by = pol(cx, cy, r, d2 - step)
        out.append(vec(bx, by, x2, y2, color, width, head=9))
    return "\n".join(out)


# ---------------- L1: cross-section of the machine ----------------
def fig_cross_section():
    g = []
    cx, cy = 200, 195
    ring = (f'<path d="M {cx - 165} {cy} a 165 165 0 1 0 330 0 a 165 165 0 1 0 -330 0 Z '
            f'M {cx - 100} {cy} a 100 100 0 1 0 200 0 a 100 100 0 1 0 -200 0 Z" fill="{GRAY}" fill-opacity="0.15" '
            f'fill-rule="evenodd" stroke="currentColor" stroke-width="1.6"/>')
    g.append(ring)
    # 24 stator slots coloured by phase (2-pole pattern: A+ A+ C- C- B+ B+ A- A- C+ C+ B- B-, then repeat)
    pattern = [(BLUE, "+"), (BLUE, "+"), (GREEN, "-"), (GREEN, "-"), (RED, "+"), (RED, "+"),
               (BLUE, "-"), (BLUE, "-"), (GREEN, "+"), (GREEN, "+"), (RED, "-"), (RED, "-")]
    for k in range(24):
        a = 90 - k * 15
        col, sg = pattern[k % 12]
        x1, y1 = pol(cx, cy, 104, a)
        x2, y2 = pol(cx, cy, 126, a)
        g.append(cline(x1, y1, x2, y2, col, 7))
    # rotor (air gap drawn much bigger than real)
    g.append(circle(cx, cy, 86, CC, fill=GRAY, op=0.25))
    for k in range(18):
        bx, by = pol(cx, cy, 74, k * 20 + 10)
        g.append(circle(bx, by, 6, ORANGE, fill=ORANGE, op=0.85, width=1.2))
    g.append(circle(cx, cy, 18, CC, fill=CC, op=0.35))
    # labels with leader lines
    lx = 410
    items = [
        (pol(cx, cy, 150, 30), 40, "stator core: thin steel sheets (laminations)", CC),
        (pol(cx, cy, 116, 15), 90, "stator slots: 3-phase winding A, B, C", CC),
        (pol(cx, cy, 93, -5), 140, "air gap: 0.4 to 1 mm (drawn far bigger)", CC),
        (pol(cx, cy, 74, -30), 190, "rotor bars (cage) in rotor slots", ORANGE),
        (pol(cx, cy, 50, -50), 240, "rotor core: also laminated", CC),
        ((cx + 10, cy + 8), 290, "shaft", CC),
    ]
    for (px, py), ty, s, col in items:
        g.append(cline(px, py, lx - 6, ty, CC, 0.9))
        g.append(dot(px, py, 2.5))
        g.append(note(lx, ty, s, 12, anchor="start", color=col))
    g.append(note(lx, 325, "slot colours: phase A blue, B red, C green", 12, anchor="start"))
    g.append(note(lx, 343, "(go and return sides of each coil are 180° apart)", 12, anchor="start"))
    write("em6-cross-section", svg(760, 380, *g))


# ---------------- L1: why more poles means a slower field ----------------
def fig_poles():
    g = []

    def panel(cx, n_pairs, title, rows):
        cy = 150
        g.append(circle(cx, cy, 95, CC, width=1.4))
        poles = 2 * n_pairs
        for k in range(poles):
            a = 90 - k * 360 / poles
            px, py = pol(cx, cy, 78, a)
            col = RED if k % 2 == 0 else BLUE
            lab = "N" if k % 2 == 0 else "S"
            g.append(circle(px, py, 15, col, fill=col, op=0.25))
            g.append(note(px, py, lab, 14, color=col, weight="700"))
        # where the first N pole goes in one cycle
        move = 360 / n_pairs
        g.append(arc(cx, cy, 116, 90, 90 - move + 6, PURPLE, 2.2) if n_pairs > 1 else
                 arc(cx, cy, 116, 92, 92 - 352, PURPLE, 2.2))
        g.append(note(cx, 275, title, 13, weight="600"))
        g.append(lines(cx, 296, rows, 12, color=PURPLE))

    panel(190, 1, "(a) 2 poles (1 pair)", ["in one cycle, N comes back to N:", "1 full turn per cycle"])
    panel(560, 2, "(b) 4 poles (2 pairs)", ["in one cycle, N moves on to the next N:", "only half a turn per cycle"])
    g.append(note(375, 345, "turns per second = f ÷ (number of pole pairs) = f ÷ (P/2) = 2f/P,"
                  "  so rpm = 60 × 2f/P = 120f/P", 12, weight="600"))
    write("em6-poles", svg(760, 360, *g))


# ---------------- L1: why the rotor turns (developed view) ----------------
def fig_rotor_force():
    g = []

    def panel(ox, title, moving):
        # stator strip with one N pole
        g.append(rbox(ox, 40, ox + 330, 70, CC, fill=GRAY, op=0.15))
        g.append(rbox(ox + 120, 70, ox + 210, 96, RED, fill=RED, op=0.3))
        g.append(note(ox + 165, 83, "N", 14, color=RED, weight="700"))
        g.append(vec(ox + 130, 55, ox + 200, 55, PURPLE, 2.2))
        g.append(note(ox + 260, 55, "field moves at Ns", 12, color=PURPLE))
        # flux lines down from the pole
        for x in (ox + 140, ox + 165, ox + 190):
            g.append(vec(x, 98, x, 150, BLUE, 1.4, head=7))
        g.append(note(ox + 230, 128, "B (down)", 12, color=BLUE, anchor="start"))
        # rotor surface and bars
        g.append(rbox(ox, 160, ox + 330, 210, CC, fill=GRAY, op=0.08))
        for k in range(6):
            bx = ox + 30 + k * 54
            g.append(circle(bx, 175, 10, ORANGE, width=1.6))
            if moving and abs(bx - (ox + 165)) < 30:
                g.append(dot(bx, 175, 3.5, ORANGE))
        if moving:
            g.append(vec(ox + 165, 196, ox + 235, 196, GREEN, 2.6))
            g.append(note(ox + 245, 196, "force", 12, color=GREEN, anchor="start"))
        g.append(note(ox + 165, 242, title, 13, weight="600"))

    panel(20, "(a) rotor slower than the field", True)
    panel(400, "(b) rotor at Ns: nothing to cut", False)
    g.append(lines(20, 270, ["Relative to the field, the bar moves LEFT.",
                             "Right-hand rule: current out of the page (dot).",
                             "Left-hand rule: force to the RIGHT,",
                             "the same way as the field turns."], 12, anchor="start"))
    g.append(vec(470, 222, 540, 222, GREEN, 2.0, head=8))
    g.append(note(548, 222, "rotor also at Ns", 11, color=GREEN, anchor="start"))
    g.append(lines(400, 270, ["Same speed as the field: no cutting,", "so no emf, no current, no force.",
                              "The rotor must always stay a little behind."], 12, anchor="start"))
    write("em6-rotor-force", svg(760, 330, *g))


# ---------------- L1: crawling ----------------
def fig_crawling():
    xs = [i / 700 for i in range(0, 701)]

    def total(x):
        return kloss(1 - x, 0.2) + 0.28 * kloss(1 - 7 * x, 0.1)
    main = [(x, kloss(1 - x, 0.2)) for x in xs]
    tot = [(x, total(x)) for x in xs]
    tl = 0.40
    load = [(0, tl), (1.0, tl)]
    xc = next(x for x in xs if x > 0.12 and total(x) < tl)
    a = plot([tot], dashed=[main, load], xmax=1.08, ymin=0, ymax=1.2, w=700, h=330, xlabel="speed N", ylabel="T",
             left=60, xticks=[(1 / 7, "Ns/7"), (1.0, "Ns")], guides=[((xc, 0), (xc, tl))],
             notes=[(0.01, 0.93, "7th harmonic: an extra hump,", "start"), (0.01, 0.86, "then a deep dip", "start"),
                    (0.20, 0.13, "stuck here: crawling at about Ns/7", "start"),
                    (0.60, tl + 0.05, "load torque", "middle"),
                    (0.01, 1.12, "dashed curve: pure sine field (no dip)", "start"),
                    (0.93, tl + 0.15, "normal running point", "end"), (0.93, tl + 0.08, "(never reached)", "end")])
    write("em6-crawling", svg(740, 340, a))


# ---------------- L2: rotor emf shrinks in size and frequency ----------------
def fig_rotor_emf_waves():
    n = 600
    w50 = [(t / n, math.sin(2 * math.pi * 10 * t / n)) for t in range(n + 1)]
    w15 = [(t / n, 0.3 * math.sin(2 * math.pi * 3 * t / n)) for t in range(n + 1)]
    a = plot([w50], xmax=1.05, ymin=-1.15, ymax=1.15, w=720, h=170, xlabel="time", ylabel="rotor emf",
             yticks=[(1.0, "E2")], left=50, oy=26)
    b = plot([w15], xmax=1.05, ymin=-1.15, ymax=1.15, w=720, h=170, xlabel="time", ylabel="rotor emf",
             yticks=[(0.3, "sE2")], left=50, oy=231)
    g = [a, b,
         note(740, 14, "(a) standstill, s = 1: frequency f = 50 Hz, size E2  (10 cycles in this window)", 12,
              anchor="end", weight="600"),
         note(740, 219, "(b) running at s = 0.3: frequency sf = 15 Hz, size 0.3 E2  (3 cycles in the same window)",
              12, anchor="end", weight="600"),
         note(380, 416, "At normal running (s about 0.04) the rotor emf is only 2 Hz and 4 % of E2.", 12)]
    write("em6-rotor-emf-waves", svg(780, 430, *g))


# ---------------- L2: rotor impedance triangle at start and when running ----------------
def fig_rotor_triangles():
    g = []

    def tri(ox, oy, rx, xh, title, rows, xlab):
        g.append(vec(ox, oy, ox + rx, oy, ORANGE, 2.4))
        g.append(vec(ox + rx, oy, ox + rx, oy - xh, BLUE, 2.4))
        g.append(cline(ox, oy, ox + rx, oy - xh, PURPLE, 2.4))
        g.append(note(ox + rx / 2, oy + 16, "R2", 13, color=ORANGE))
        g.append(note(ox + rx + 10, oy - xh / 2, xlab, 13, color=BLUE, anchor="start"))
        ang = math.degrees(math.atan2(xh, rx))
        g.append(arc(ox, oy, 34, 0, ang, CC, 1.2, head=False))
        g.append(note(ox + 48, oy - 12, "φ2", 13))
        g.append(note(ox + rx / 2 - 30, oy - xh / 2 - 12, "Z", 13, color=PURPLE))
        g.append(note(ox + 110, 285, title, 13, weight="600"))
        g.append(lines(ox + 110, 306, rows, 12))

    tri(60, 250, 70, 210, "(a) standstill (s = 1)", ["reactance X2 much bigger than R2:", "φ2 large, pf poor (about 0.2)"],
        "X2")
    tri(450, 250, 200, 14, "(b) running (s = 0.04)", ["reactance shrinks to sX2:", "φ2 small, pf near 1"], "sX2")
    g.append(note(380, 20, "Rotor impedance triangle: R2 stays the same, only the reactance changes with slip", 13,
                  weight="600"))
    write("em6-rotor-triangles", svg(760, 345, *g))


# ---------------- L2: slipping clutch picture of power flow ----------------
def fig_clutch():
    g = []
    cy = 170
    # input shaft and disc
    g.append(cline(40, cy, 250, cy, CC, 5))
    g.append(rbox(250, cy - 80, 275, cy + 80, PURPLE, fill=PURPLE, op=0.35, r=3))
    g.append(rbox(285, cy - 80, 310, cy + 80, GREEN, fill=GREEN, op=0.35, r=3))
    g.append(cline(310, cy, 520, cy, CC, 5))
    # spin arrows
    for x, col, lab in ((140, PURPLE, "ωs"), (420, GREEN, "ω (slower)")):
        g.append(path(f"M {x - 18:.1f} {cy - 22:.1f} A 18 26 0 1 0 {x + 16:.1f} {cy - 24:.1f}", col, 2))
        g.append(vec(x + 8, cy - 28, x + 18, cy - 22, col, 2, head=8))
        g.append(note(x, cy - 50, lab, 13, color=col, weight="600"))
    # heat between the discs
    for k in range(3):
        x = 270 + k * 10
        g.append(path(f"M {x} {cy - 92} q 5 -8 0 -16 q -5 -8 0 -16", RED, 1.6))
    g.append(note(280, cy - 150, "heat = T(ωs − ω)", 13, color=RED, weight="600"))
    g.append(lines(140, cy + 60, ["field side (air gap)", "torque T at speed ωs", "power in = Pg = Tωs"], 12,
                   color=PURPLE))
    g.append(lines(420, cy + 60, ["rotor side (shaft)", "the same torque T at ω", "power out = Pm = Tω"], 12,
                   color=GREEN))
    g.append(lines(690, 100, ["A slipping clutch passes the full", "torque, but the speed drops.",
                             "Lost power = T(ωs − ω)", "= T × s × ωs = s × Pg",
                             "In the motor this heat appears", "in the rotor bars:", "rotor copper loss = sPg."], 12))
    write("em6-clutch", svg(840, 290, *g))


# ---------------- L3: the rotor circuit, then divide by s ----------------
def loop(ox, oy, w, h, src_lab, elems, title, rows, color_last=None):
    """A simple series loop: source on the left, elements along the top, return wire at the bottom."""
    out = []
    out.append(source(ox, oy + h / 2, 17))
    out.append(note(ox - 24, oy + h / 2, src_lab, 13, anchor="end"))
    out.append(cline(ox, oy + h / 2 - 17, ox, oy))
    out.append(cline(ox, oy + h / 2 + 17, ox, oy + h))
    out.append(cline(ox, oy + h, ox + w, oy + h))
    x = ox + 40
    seg = (w - 50) / len(elems)
    out.append(cline(ox, oy, ox + 40, oy))
    for kind, lab, col in elems:
        a, b = x + 10, x + seg - 4
        out.append(cline(x, oy, a, oy))
        if kind == "R":
            out.append(resistor_h(a, b, oy, col))
        else:
            out.append(coil_h(a, b, oy, 4, col))
        out.append(note((a + b) / 2, oy - 20, lab, 12, color=col))
        out.append(cline(b, oy, x + seg, oy))
        x += seg
    out.append(cline(x, oy, ox + w, oy))
    out.append(cline(ox + w, oy, ox + w, oy + h))
    out.append(vec(ox + 18, oy, ox + 40, oy, CC, 1.6, head=7))
    out.append(note(ox + 28, oy + 14, "I2", 12))
    out.append(note(ox + w / 2, oy + h + 26, title, 13, weight="600"))
    out.append(lines(ox + w / 2, oy + h + 46, rows, 12))
    return "\n".join(out)


def fig_rotor_divide_s():
    g = []
    g.append(loop(55, 60, 190, 110, "sE2", [("R", "R2", ORANGE), ("L", "j sX2", BLUE)],
                  "(a) the real rotor", ["emf and reactance shrink with s", "frequency sf"]))
    g.append(loop(335, 60, 190, 110, "E2", [("R", "R2/s", ORANGE), ("L", "j X2", BLUE)],
                  "(b) divide every term by s", ["same current I2", "now at frequency f"]))
    g.append(loop(615, 60, 250, 110, "E2", [("L", "j X2", BLUE), ("R", "R2", ORANGE),
                                            ("R", "R2(1−s)/s", GREEN)],
                  "(c) split R2/s into two parts", ["R2 = real rotor resistance (copper loss)",
                                                    "R2(1−s)/s = stands for the load"]))
    for x in (254, 535):
        g.append(vec(x, 115, x + 26, 115, PURPLE, 2.4))
    write("em6-rotor-divide-s", svg(900, 270, *g))


# ---------------- L3: the approximate equivalent circuit ----------------
def fig_approx_circuit():
    g = []
    top, bot = 60, 200
    xl = 60
    g.append(circle(xl, top, 4, CC) + circle(xl, bot, 4, CC))
    g.append(note(xl - 10, (top + bot) / 2, "V (phase)", 13, anchor="end"))
    g.append(cline(xl + 4, top, 600, top))
    g.append(cline(xl + 4, bot, 760, bot))
    # shunt branch right at the terminals
    g.append(resistor_v(130, top + 20, bot - 20, GRAY))
    g.append(cline(130, top, 130, top + 20) + cline(130, bot - 20, 130, bot))
    g.append(note(112, (top + bot) / 2, "Rc", 12, anchor="end", color=GRAY))
    g.append(coil_v(190, top + 25, bot - 25, 4, GRAY))
    g.append(cline(190, top, 190, top + 25) + cline(190, bot - 25, 190, bot))
    g.append(note(208, (top + bot) / 2, "jXm", 12, anchor="start", color=GRAY))
    for x in (130, 190):
        g.append(dot(x, top) + dot(x, bot))
    g.append(note(160, bot + 22, "magnetising branch (I0)", 12, color=GRAY))
    # series elements
    g.append(resistor_h(270, 330, top, ORANGE))
    g.append(note(300, top - 22, "R1", 12, color=ORANGE))
    g.append(coil_h(360, 420, top, 4, BLUE))
    g.append(note(390, top - 22, "jX1", 12, color=BLUE))
    g.append(coil_h(450, 510, top, 4, BLUE))
    g.append(note(480, top - 22, "jX2′", 12, color=BLUE))
    g.append(resistor_h(540, 600, top, ORANGE))
    g.append(note(570, top - 22, "R2′", 12, color=ORANGE))
    g.append(cline(600, top, 760, top))
    g.append(resistor_v(760, top + 25, bot - 25, GREEN))
    g.append(cline(760, top, 760, top + 25) + cline(760, bot - 25, 760, bot))
    g.append(note(778, (top + bot) / 2 - 8, "R2′(1−s)/s", 12, anchor="start", color=GREEN))
    g.append(note(778, (top + bot) / 2 + 10, "(the load)", 12, anchor="start", color=GREEN))
    g.append(vec(230, top, 255, top, CC, 1.6, head=7))
    g.append(note(242, top + 15, "I2′", 12))
    g.append(note(440, 250, "Approximate circuit: the magnetising branch is moved to the terminals.", 12, weight="600"))
    g.append(note(440, 268, "Then one current I2′ flows through R1, X1, X2′, R2′ and the load, and the sums are easy.",
                  12))
    write("em6-approx-circuit", svg(920, 285, '<g transform="translate(40,0)">', *g, "</g>"))


# ---------------- L3: no-load test, power against voltage ----------------
def fig_noload_plot():
    fw = 0.30

    def p(v):
        return fw + 0.7 * v * v
    meas = [(0.35 + 0.75 * k / 100, p(0.35 + 0.75 * k / 100)) for k in range(101)]
    ext = [(0.35 * k / 50, p(0.35 * k / 50)) for k in range(51)]
    a = plot([meas], dashed=[ext], xmax=1.2, ymin=0, ymax=1.25, w=640, h=300, xlabel="voltage V", ylabel="input P0",
             left=110, xticks=[(1.0, "rated V")], yticks=[(fw, "F and W loss")],
             guides=[((0, fw), (1.15, fw))],
             notes=[(0.62, 1.05, "measured: P0 = F and W + core loss", "middle"),
                    (0.62, 0.97, "(core loss grows as V squared)", "middle"),
                    (0.03, 0.62, "dashed: curve extended", "start"), (0.03, 0.55, "down to V = 0", "start"),
                    (0.80, 0.20, "friction and windage: the same at every V", "middle")])
    write("em6-noload-plot", svg(680, 310, a))


# ---------------- L3: stable and unstable operating points ----------------
def fig_stability():
    xs = [i / 400 for i in range(0, 401)]
    curve = [(x, kloss(1 - x, 0.25)) for x in xs]
    tl = 0.62
    # crossing points
    pts = [(x, kloss(1 - x, 0.25) - tl) for x in xs]
    cross = [xs[i] for i in range(1, len(xs)) if pts[i - 1][1] * pts[i][1] < 0]
    xb, xa = cross[0], cross[-1]
    a = plot([curve], dashed=[[(0, tl), (1.02, tl)]], xmax=1.1, ymin=0, ymax=1.25, w=700, h=320,
             xlabel="speed N", ylabel="T", left=60, xticks=[(0.75, "at s(m)"), (1.0, "Ns")],
             guides=[((0.75, 0), (0.75, 1.0))],
             notes=[(xa + 0.02, tl - 0.07, "A: stable", "start"), (xb - 0.02, tl + 0.07, "B: unstable", "end"),
                    (0.02, tl + 0.18, "load torque (dashed)", "start"),
                    (0.40, 1.12, "left of the peak: T rises with speed", "middle"),
                    (0.40, 1.05, "(unstable side)", "middle"),
                    (1.02, 1.12, "right of the peak:", "end"), (1.02, 1.05, "T falls with speed (stable)", "end")])
    pw, ph = 700 - 60 - (26 + 7.5 * 7), 320 - 44

    def X(x):
        return 60 + x / 1.1 * pw

    def Y(y):
        return 18 + (1.25 - y) / 1.25 * ph
    dots = dot(X(xa), Y(tl), 5, GREEN) + dot(X(xb), Y(tl), 5, RED)
    write("em6-stability", svg(740, 330, a, dots))


# ---------------- L3: deep-bar rotor, skin effect ----------------
def fig_deep_bar():
    g = []

    def slot(ox, title, rows, crowd):
        g.append(rbox(ox, 30, ox + 160, 250, CC, fill=GRAY, op=0.12))
        g.append(note(ox + 80, 20, "rotor surface (air gap side)", 11))
        n = 10
        for k in range(n):
            y = 45 + k * 18
            op = (0.95 * math.exp(-k / 2.2) + 0.03) if crowd else 0.5
            g.append(rbox(ox + 62, y, ox + 98, y + 18, ORANGE, fill=ORANGE, op=op, width=0.6))
        g.append(rbox(ox + 62, 45, ox + 98, 225, CC, width=1.4))
        g.append(note(ox + 80, 272, title, 13, weight="600"))
        g.append(lines(ox + 80, 292, rows, 12))

    slot(40, "(a) at start: rotor at 50 Hz", ["current crowds to the top:", "small area used, high R"], True)
    slot(300, "(b) running: rotor at 1 to 2 Hz", ["current spreads evenly:", "whole bar used, low R"], False)
    # leakage flux loops at the bottom of the slot
    for k, w in enumerate((60, 80)):
        cx, cy = 640, 190 - k * 4
        g.append(path(f"M {cx - w / 2:.1f} {cy:.1f} a {w / 2:.1f} {w / 3:.1f} 0 1 0 {w:.1f} 0 "
                      f"a {w / 2:.1f} {w / 3:.1f} 0 1 0 {-w:.1f} 0", BLUE, 1.4, dash="5 3"))
    g.append(rbox(622, 45, 658, 225, CC, width=1.4))
    g.append(rbox(580, 30, 700, 250, CC, width=1.0, dash="4 3"))
    g.append(note(640, 20, "(c) leakage flux in the slot", 11))
    g.append(lines(640, 272, ["why: the lower part of the bar is", "ringed by more leakage flux, so it",
                              "has more reactance at 50 Hz"], 12, color=BLUE))
    write("em6-deep-bar", svg(760, 330, *g))


# ---------------- L4: a pulsating field = two half fields turning opposite ways ----------------
def fig_two_arrows():
    g = []
    R = 60
    for k, wt in enumerate([0, 45, 90, 135, 180]):
        cx, cy = 85 + k * 165, 120
        g.append(cline(cx - 75, cy, cx + 75, cy, CC, 1.0, dash="4 3"))
        fx, fy = pol(cx, cy, R / 2 * 1.0, wt)
        bx, by = pol(cx, cy, R / 2 * 1.0, -wt)
        g.append(vec(cx, cy, fx, fy, BLUE, 2.0, head=8))
        g.append(vec(cx, cy, bx, by, RED, 2.0, head=8))
        res = R * math.cos(math.radians(wt))
        if abs(res) > 2:
            g.append(vec(cx, cy, cx + res, cy, PURPLE, 3.4, head=11))
        else:
            g.append(dot(cx, cy, 4, PURPLE))
        g.append(note(cx, 200, f"ωt = {wt}°", 13, weight="600"))
        sub = {0: "sum = full, along axis", 45: "sum = 0.71 of full", 90: "sum = zero",
               135: "sum = 0.71, reversed", 180: "sum = full, reversed"}[wt]
        g.append(note(cx, 220, sub, 11, color=PURPLE))
    g.append(note(420, 20, "blue: forward half-field (turns anticlockwise).   Red:  backward half-field (turns clockwise)",
                  12))
    g.append(note(420, 38, "purple: their sum = the real field of one winding. It stays on the winding axis"
                  " and only grows, shrinks and reverses.", 12, color=PURPLE))
    write("em6-two-arrows", svg(840, 240, *g))


# ---------------- L4: split-phase (resistance start) phasors ----------------
def fig_split_phasor():
    g = []
    ox, oy = 60, 70
    g.append(vec(ox, oy, ox + 300, oy, CC, 2.4))
    g.append(note(ox + 312, oy, "V", 14, anchor="start"))
    mx, my = pol(ox, oy, 190, -72)
    g.append(vec(ox, oy, mx, my, BLUE, 2.2))
    g.append(note(mx + 10, my, "I(main): low R, high X, lags about 70 to 80°", 12, color=BLUE, anchor="start"))
    ax, ay = pol(ox, oy, 170, -44)
    g.append(vec(ox, oy, ax, ay, RED, 2.2))
    g.append(note(ax + 10, ay - 4, "I(aux): thin wire, high R, lags only about 40 to 45°", 12, color=RED,
                  anchor="start"))
    g.append(arc(ox, oy, 95, -72, -44, PURPLE, 1.6, head=False))
    g.append(note(*pol(ox, oy, 118, -58), "α", 14, color=PURPLE))
    g.append(note(300, 290, "α is only about 25 to 30°, so sin α is about 0.5: moderate starting torque", 12,
                  weight="600"))
    write("em6-split-phasor", svg(620, 305, *g))


# ---------------- L4: shaded-pole motor ----------------
def fig_shaded_pole():
    g = []
    # pole body
    g.append(rbox(90, 30, 210, 120, CC, fill=GRAY, op=0.2))
    g.append(path("M 60 120 L 240 120 L 240 150 L 60 150 Z", CC, 1.6, fill=GRAY, op=0.2))
    # exciting coil
    for k in range(4):
        y = 45 + k * 18
        g.append(rbox(72, y, 90, y + 12, ORANGE, fill=ORANGE, op=0.6, width=0.8))
        g.append(rbox(210, y, 228, y + 12, ORANGE, fill=ORANGE, op=0.6, width=0.8))
    g.append(note(150, 20, "main winding on the pole (1-phase AC)", 12, color=ORANGE))
    # shading ring around the right part of the pole face
    g.append(rbox(178, 116, 246, 154, RED, width=3.0))
    g.append(note(300, 108, "shading ring (thick copper,", 12, color=RED, anchor="start"))
    g.append(note(300, 124, "short-circuited)", 12, color=RED, anchor="start"))
    g.append(cline(246, 130, 296, 112, RED, 1.0))
    # rotor arc
    g.append(path("M 30 215 Q 150 170 270 215", CC, 1.6))
    g.append(note(150, 228, "rotor", 12))
    # flux arrows
    g.append(vec(115, 152, 115, 190, BLUE, 2.2, head=8))
    g.append(note(100, 172, "φu", 13, color=BLUE, anchor="end"))
    g.append(vec(212, 152, 212, 190, PURPLE, 2.2, head=8))
    g.append(note(228, 172, "φs", 13, color=PURPLE, anchor="start"))
    g.append(vec(110, 262, 220, 262, GREEN, 2.4))
    g.append(note(165, 280, "field moves from unshaded to shaded part", 12, color=GREEN))
    # phasor inset
    px, py = 470, 200
    g.append(vec(px, py, px + 130, py, BLUE, 2.2))
    g.append(note(px + 140, py, "φu (unshaded part)", 12, color=BLUE, anchor="start"))
    sx, sy = pol(px, py, 110, -30)
    g.append(vec(px, py, sx, sy, PURPLE, 2.2))
    g.append(note(sx + 8, sy + 4, "φs (shaded part): lags", 12, color=PURPLE, anchor="start"))
    g.append(arc(px, py, 50, -30, 0, CC, 1.2, head=False))
    g.append(note(*pol(px, py, 92, -14), "small angle", 11, anchor="start"))
    g.append(lines(560, 40, ["The ring's induced current opposes", "changes of flux in the shaded part,",
                             "so that flux rises and falls later.", "Two fluxes, displaced in space and",
                             "a little in time: a weak sweep."], 12))
    write("em6-shaded-pole", svg(740, 300, *g))


FIGS = {
    "em6-cross-section": fig_cross_section,
    "em6-poles": fig_poles,
    "em6-rotor-force": fig_rotor_force,
    "em6-crawling": fig_crawling,
    "em6-rotor-emf-waves": fig_rotor_emf_waves,
    "em6-rotor-triangles": fig_rotor_triangles,
    "em6-clutch": fig_clutch,
    "em6-rotor-divide-s": fig_rotor_divide_s,
    "em6-approx-circuit": fig_approx_circuit,
    "em6-noload-plot": fig_noload_plot,
    "em6-stability": fig_stability,
    "em6-deep-bar": fig_deep_bar,
    "em6-two-arrows": fig_two_arrows,
    "em6-split-phasor": fig_split_phasor,
    "em6-shaded-pole": fig_shaded_pole,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
