"""Concept figures for Electrical Machines Ch 5 (energy conversion and AC windings).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
(The q-*.svg files in this folder are question figures and are not made here.)"""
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




# ---------------- 1. electrical and mechanical degrees ----------------
def fig_angles():
    g = []
    for k, (P, title) in enumerate([(2, "(a) 2 poles: one turn = 360° electrical"), (4, "(b) 4 poles: one turn = 720° electrical")]):
        cx, cy, r = 190 + k * 400, 140, 95
        g.append(circle(cx, cy, r))
        for i in range(P):
            a = 90 + i * 360 / P
            x, y = pol(cx, cy, r - 18, a)
            col = RED if i % 2 == 0 else BLUE
            g.append(ctext(x, y, "N" if i % 2 == 0 else "S", col, size=15, italic=False, weight="700"))
        # wave around (as label)
        for i in range(P):
            a1 = 90 + i * 360 / P + 180 / P
            x1, y1 = pol(cx, cy, r + 4, a1)
            x2, y2 = pol(cx, cy, r + 26, a1)
            g.append(line(x1, y1, x2, y2, DASH))
        lab = "one N–S pair = 360° electrical"
        g.append(text(cx, cy, f"{P} poles", size=13, weight="600"))
        g.append(text(cx, 268, lab, size=12))
        g.append(text(cx, 290, title, size=13, weight="600"))
    write("em5-angles", svg(790, 305, *g))


# ---------------- 2. full and short pitch ----------------
def fig_pitch():
    g = []
    x0, w = 60, 560  # two pole pitches = 360 electrical
    y = 150
    xs = [x0 + w * i / 400 for i in range(401)]
    pts = " ".join(f"{x:.1f},{y - 70 * math.sin(2 * math.pi * (x - x0) / w):.1f}" for x in xs)
    g.append(f'<polyline points="{pts}" stroke="currentColor" fill="none" stroke-width="1.6"/>')
    g.append(line(x0, y, x0 + w + 20, y, 'stroke="currentColor" stroke-width="1"'))
    g.append(text(x0 + w / 4, y - 40, "N pole", size=12))
    g.append(text(x0 + 3 * w / 4, y + 88, "S pole", size=12))
    g.append(line(x0 + w / 2, y - 100, x0 + w / 2, y + 100, DASH))
    g.append(text(x0 + w / 2, y + 112, "180° = one pole pitch", size=12))
    # full pitch coil sides at 0 and 180
    for xx in (x0 + 0.0 * w, x0 + 0.5 * w):
        g.append(circle(xx, y, 7, f'stroke="{BLUE}" fill="{BLUE}" fill-opacity="0.35" stroke-width="2"'))
    g.append(f'<path d="M {x0:.1f} {y - 12} Q {x0 + w / 4:.1f} {y - 150} {x0 + w / 2:.1f} {y - 12}" stroke="{BLUE}" fill="none" stroke-width="2"/>')
    g.append(ctext(x0 + w / 4, y - 135, "full pitch: span 180°", BLUE, size=12, italic=False))
    # short pitch coil: 150 deg
    a = 30
    s1 = x0 + w * (a / 2) / 360
    s2 = x0 + w * (180 - a / 2) / 360
    for xx in (s1, s2):
        g.append(circle(xx, y, 7, f'stroke="{RED}" fill="{RED}" fill-opacity="0.35" stroke-width="2"'))
    g.append(f'<path d="M {s1:.1f} {y + 12} Q {(s1 + s2) / 2:.1f} {y + 120} {s2:.1f} {y + 12}" stroke="{RED}" fill="none" stroke-width="2"/>')
    g.append(ctext((s1 + s2) / 2, y + 74, "short pitch: span 180° − α", RED, size=12, italic=False))
    g.append(text(x0 + w + 30, y - 40, "kp = cos(α/2)", size=14, anchor="start", weight="600"))
    g.append(text(x0 + w + 30, y - 14, "(α = 30° here:", size=12, anchor="start"))
    g.append(text(x0 + w + 30, y + 4, "kp = cos 15° = 0.966)", size=12, anchor="start"))
    write("em5-pitch", svg(840, 290, *g))


# ---------------- 3. distribution factor phasors (on their circle) ----------------
def fig_distribution():
    g = []
    beta, m = 20, 3
    ox, oy, r = 260, 40, 230
    angs = [270 - m * beta / 2 + k * beta for k in range(m + 1)]
    pts = [(ox + r * math.cos(math.radians(a)), oy - r * math.sin(math.radians(a))) for a in angs]
    for (x, y) in pts:
        g.append(line(ox, oy, x, y, 'stroke="currentColor" fill="none" stroke-width="1" stroke-dasharray="4 4" opacity="0.7"'))
    g.append(circle(ox, oy, 3, 'fill="currentColor"'))
    g.append(ctext(ox - 14, oy - 2, "O", "currentColor", size=13, italic=False, weight="600"))
    # angle marks at O
    def arc(rad, a1, a2, col):
        x1, y1 = pol(ox, oy, rad, a1)
        x2, y2 = pol(ox, oy, rad, a2)
        return f'<path d="M {x1:.1f} {y1:.1f} A {rad} {rad} 0 0 0 {x2:.1f} {y2:.1f}" stroke="{col}" fill="none" stroke-width="1.6"/>'
    g.append(arc(55, angs[0], angs[1], BLUE))
    lx, ly = pol(ox, oy, 70, (angs[0] + angs[1]) / 2)
    g.append(ctext(lx - 6, ly, "β", BLUE, size=13, italic=False, weight="600"))
    g.append(arc(105, angs[0], angs[-1], PURPLE))
    lx, ly = pol(ox, oy, 120, 270)
    g.append(ctext(lx, ly, "mβ", PURPLE, size=13, italic=False, weight="600"))
    # coil phasors (chords) and the sum
    g.append(vec(pts[0][0], pts[0][1], pts[-1][0], pts[-1][1], color=PURPLE, width=2.8))
    for k in range(m):
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]
        g.append(vec(x1, y1, x2, y2, color=BLUE, width=2.4))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        g.append(ctext(mx, my + 17, f"coil {k + 1}", BLUE, size=11, italic=False))
    g.append(ctext(ox, pts[0][1] + 13, "E_R", PURPLE, size=12, italic=False, weight="600"))
    g.append(text(415, 312, "each coil emf E_c is turned β from the one before; the tips lie on a circle, centre O", size=12))
    tx = 470
    rows = [("A chord seen at angle a from O = 2r sin(a/2)", None),
            ("One coil: E_c = 2r sin(β/2)", None),
            ("All m coils together: E_R = 2r sin(mβ/2)", None),
            ("Plain (arithmetic) sum = m E_c = 2mr sin(β/2)", None),
            ("kd = E_R ÷ (m E_c) = sin(mβ/2) / (m sin(β/2))", "600"),
            ("here m = 3, β = 20°:", None),
            ("kd = sin 30° / (3 sin 10°) = 0.5 / 0.521 = 0.960", None)]
    for k, (s, wt) in enumerate(rows):
        g.append(text(tx, 70 + 28 * k, s, size=12, anchor="start", weight=wt))
    write("em5-distribution", svg(830, 330, *g))


# ---------------- 4. reluctance torque ----------------
def fig_reluctance():
    ts = [i for i in range(0, 181)]
    Lc = [(t, 1.0 + 0.5 * math.cos(math.radians(2 * t))) for t in ts]
    Tq = [(t, -0.9 * math.sin(math.radians(2 * t))) for t in ts]
    a = plot([Tq], dashed=[Lc], xmax=190, ymin=-1.1, ymax=1.7, w=640, h=300, xlabel="θ", ylabel="", left=50,
             xticks=[(45, "45°"), (90, "90°"), (135, "135°"), (180, "180°")],
             notes=[(4, 1.6, "L(θ) (dashed): largest when the iron lines up with the coil", "start"),
                    (48, -1.02, "torque = ½ i² dL/dθ: pulls θ back towards the high-L position", "start")])
    write("em5-reluctance", svg(690, 310, a))


# ======================= new concept figures (Dec 2026 rewrite) =======================
import figkit as fk  # noqa: E402

TEAL = "#0f9d9a"
GRAY = "#8a8f98"


def arc_path(cx, cy, r, a1, a2, color="currentColor", width=1.6, dash=None):
    """Arc from angle a1 to a2 (degrees, maths sense: counter-clockwise, y up)."""
    x1, y1 = pol(cx, cy, r, a1)
    x2, y2 = pol(cx, cy, r, a2)
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} {sweep} {x2:.1f} {y2:.1f}" '
            f'stroke="{color}" fill="none" stroke-width="{width}"{d}/>')


def arc_arrow(cx, cy, r, a1, a2, color="currentColor", width=2.0):
    """Curved arrow along a circle, head at a2."""
    out = [arc_path(cx, cy, r, a1, a2, color, width)]
    x2, y2 = pol(cx, cy, r, a2)
    # tangent direction at a2 (direction of travel)
    sgn = 1 if a2 > a1 else -1
    t = math.radians(a2 + sgn * 90)
    tx, ty = math.cos(t), -math.sin(t)
    h = 9
    bx, by = x2 - h * tx, y2 - h * ty
    px, py = -ty * h * 0.45, tx * h * 0.45
    out.append(f'<polygon points="{x2 + h * 0.3 * tx:.1f},{y2 + h * 0.3 * ty:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')
    return "".join(out)


def dot_sym(x, y, r=7, color="currentColor"):
    """Conductor carrying current out of the page."""
    return fk.circle(x, y, r, color, width=1.4) + fk.dot(x, y, 2.2, color)


def cross_sym(x, y, r=7, color="currentColor"):
    """Conductor carrying current into the page."""
    k = r * 0.62
    return (fk.circle(x, y, r, color, width=1.4) + fk.cline(x - k, y - k, x + k, y + k, color, 1.3) +
            fk.cline(x - k, y + k, x + k, y - k, color, 1.3))


# ---------------- 5. poles, slots and phase belts (developed stator) ----------------
def fig_slots():
    g = []
    x0, sp, n = 70, 36, 18
    W = sp * n
    yb, amp = 95, 48

    def X(deg):
        return x0 + W * deg / 360
    pts = [(X(d), yb - amp * math.sin(math.radians(d))) for d in range(0, 361, 3)]
    g.append(fk.poly(pts, fk.ORANGE, 2))
    g.append(fk.cline(x0, yb, x0 + W, yb, width=1, dash="3 3"))
    g.append(fk.note(X(90), yb - amp - 12, "N pole: flux density B up", 12, color=fk.ORANGE))
    g.append(fk.note(X(270), yb - amp + 18, "S pole: B down", 12, color=fk.ORANGE))
    # stator strip
    ys1, ys2 = 150, 200
    g.append(fk.rbox(x0, ys1, x0 + W, ys2, fill=GRAY, op=0.15))
    belts = [("A", fk.RED, False), ("C′", fk.BLUE, True), ("B", fk.GREEN, False),
             ("A′", fk.RED, True), ("C", fk.BLUE, False), ("B′", fk.GREEN, True)]
    for k in range(n):
        cx = x0 + (k + 0.5) * sp
        lab, col, prime = belts[k // 3]
        g.append(fk.rbox(cx - 8, ys1, cx + 8, ys1 + 30, col, fill=col, op=0.15 if prime else 0.45,
                         dash="3 2" if prime else None, width=1.4))
        g.append(fk.note(cx, ys1 + 42, str(k + 1), 10))
    for b, (lab, col, prime) in enumerate(belts):
        g.append(fk.note(x0 + (3 * b + 1.5) * sp, 220, lab, 14, color=col, weight="700"))
    # slot angle
    c1, c2 = x0 + 0.5 * sp, x0 + 1.5 * sp
    g.append(fk.cline(c1, ys1 - 4, c1, ys1 - 22, width=1))
    g.append(fk.cline(c2, ys1 - 4, c2, ys1 - 22, width=1))
    g.append(vec(c1, ys1 - 14, c2, ys1 - 14, head=6, width=1.4))
    g.append(fk.note(c2 + 6, ys1 - 14, "β = 20°", 12, anchor="start", weight="600"))
    # pole pitch
    yd = 245
    g.append(vec(x0 + W / 4, yd, x0, yd, head=7, width=1.4))
    g.append(vec(x0 + W / 4, yd, x0 + W / 2, yd, head=7, width=1.4))
    g.append(fk.note(x0 + W / 4, yd + 15, "pole pitch = 9 slots = 180° electrical", 12))
    # m brace
    g.append(fk.note(x0 + 3 * W / 4, yd + 2, "m = 3 slots per pole per phase (one coloured group)", 12))
    g.append(fk.note(x0 + W / 2, 290, "18 slots for one pair of poles (2-pole machine, or one pole pair of a bigger one)", 12))
    write("em5-slots", svg(790, 305, *g))


# ---------------- 6. pitch factor as a phasor sum ----------------
def fig_pitch_phasor():
    g = []
    E = 90
    titles = ["(a) full pitch: in phase", "(b) short by α = 36°", "(c) 5th harmonic, same coil"]
    for k in range(3):
        ox, oy = 40 + k * 270, 170
        g.append(fk.note(ox + 95, 28, titles[k], 13, weight="600"))
        if k == 0:
            g.append(vec(ox, oy - 40, ox + E, oy - 40, BLUE, 2.4))
            g.append(vec(ox + E, oy - 40, ox + 2 * E, oy - 40, RED, 2.4))
            g.append(fk.note(ox + E / 2, oy - 55, "side 1", 11, color=BLUE))
            g.append(fk.note(ox + 1.5 * E, oy - 55, "side 2", 11, color=RED))
            g.append(vec(ox, oy, ox + 2 * E, oy, PURPLE, 2.8))
            g.append(fk.note(ox + E, oy + 16, "coil emf = E + E = 2E", 12, color=PURPLE))
        elif k == 1:
            a = 36
            x1, y1 = ox + E, oy
            x2, y2 = x1 + E * math.cos(math.radians(a)), y1 - E * math.sin(math.radians(a))
            g.append(vec(ox, oy, x1, y1, BLUE, 2.4))
            g.append(vec(x1, y1, x2, y2, RED, 2.4))
            g.append(vec(ox, oy, x2, y2, PURPLE, 2.8))
            g.append(fk.cline(x1, y1, x1 + 45, y1, width=1, dash="4 3"))
            g.append(arc_path(x1, y1, 30, 0, a, RED, 1.4))
            g.append(fk.note(x1 + 42, y1 - 10, "α", 12, color=RED, weight="600"))
            g.append(arc_path(ox, oy, 52, 0, a / 2, PURPLE, 1.4))
            g.append(fk.note(ox + 64, oy - 9, "α/2", 11, color=PURPLE))
            g.append(fk.note(ox + 95, oy + 18, "coil emf = 2E cos(α/2)", 12, color=PURPLE))
            g.append(fk.note(ox + 95, oy + 36, "= 2E × 0.951 (kp = 0.951)", 12))
        else:
            g.append(vec(ox, oy - 40, ox + E, oy - 40, BLUE, 2.4))
            g.append(vec(ox + E, oy - 52, ox, oy - 52, RED, 2.4))
            g.append(fk.note(ox + E + 8, oy - 46, "5α = 180°", 12, anchor="start", color=RED, weight="600"))
            g.append(fk.note(ox + 95, oy + 16, "the two side emfs face opposite", 12))
            g.append(fk.note(ox + 95, oy + 34, "ways: coil emf = 0 (kp5 = 0)", 12, color=PURPLE))
    g.append(fk.note(415, 250, "Blue and red arrows: emfs of the two coil sides (taken round the coil). Purple: their sum.", 12))
    write("em5-pitch-phasor", svg(830, 265, *g))


# ---------------- 7. rotating field: three instants ----------------
def fig_rmf_steps():
    g = []
    cols = [fk.RED, fk.GREEN, fk.BLUE]
    names = ["A", "B", "C"]
    Fm = 52
    for k, wt in enumerate([0, 60, 120]):
        cx, cy = 140 + k * 265, 140
        g.append(fk.circle(cx, cy, 100, width=1.2, fill=GRAY, op=0.06))
        for p in range(3):
            ax = p * 120
            x1, y1 = pol(cx, cy, 96, ax)
            x2, y2 = pol(cx, cy, 96, ax + 180)
            g.append(fk.cline(x2, y2, x1, y1, cols[p], 1, dash="4 4"))
            lx, ly = pol(cx, cy, 118, ax)
            g.append(fk.note(lx, ly, "axis " + names[p], 11, color=cols[p]))
        rx = ry = 0
        for p in range(3):
            i = math.cos(math.radians(wt - 120 * p))
            rx += i * math.cos(math.radians(120 * p))
            ry += i * math.sin(math.radians(120 * p))
        ex, ey = pol(cx, cy, Fm * math.hypot(rx, ry), math.degrees(math.atan2(ry, rx)))
        g.append(vec(cx, cy, ex, ey, PURPLE, 7, head=15).replace('stroke-width="7"', 'stroke-width="7" stroke-opacity="0.55"'))
        px, py = cx, cy
        for p in range(3):
            i = math.cos(math.radians(wt - 120 * p))
            if abs(i) < 1e-6:
                continue
            ang = 120 * p if i > 0 else 120 * p + 180
            x2, y2 = pol(px, py, Fm * abs(i), ang)
            g.append(vec(px, py, x2, y2, cols[p], 2.2, head=8))
            px, py = x2, y2
        g.append(fk.note(cx, 262, f"ωt = {wt}°", 13, weight="600"))
        cur = {0: "iA = 1, iB = −½, iC = −½", 60: "iA = ½, iB = ½, iC = −1", 120: "iA = −½, iB = 1, iC = −½"}[wt]
        g.append(fk.note(cx, 282, cur, 12))
    g.append(fk.note(408, 308, "Thin arrows: each phase's mmf (length = its current), added tip to tail. Thick purple: the sum, always 1.5 Fm.", 12))
    write("em5-rmf-steps", svg(830, 322, *g))


# ---------------- 8. rotating field: the three waves in space ----------------
def fig_rmf_wave():
    g = []
    cols = [fk.RED, fk.GREEN, fk.BLUE]
    for k, wt in enumerate([0, 60]):
        ox = 50 + k * 400
        X, Y, parts = fk.axes(ox, 50, 320, 165, 0, 360, -1.6, 1.6)
        g += parts
        g.append(fk.note(ox - 6, Y(1.1), "mmf", 12, anchor="end"))
        g.append(fk.note(X(360) + 14, Y(0) - 12, "θ", 13, anchor="start", italic=True))
        for p in range(3):
            amp = math.cos(math.radians(wt - 120 * p))
            g.append(fk.poly(fk.curve(lambda th, a=amp, p=p: a * math.cos(math.radians(th - 120 * p)), 0, 360, X, Y),
                             cols[p], 1.4))
        g.append(fk.poly(fk.curve(lambda th: 1.5 * math.cos(math.radians(th - wt)), 0, 360, X, Y), PURPLE, 3))
        g.append(fk.cline(X(wt), Y(1.5), X(wt), Y(-1.6), PURPLE, 1, dash="4 3"))
        g.append(fk.dot(X(wt), Y(1.5), 4.5, PURPLE))
        g.append(fk.note(X(wt) + 14, Y(1.5) - 12, f"crest at {wt}°", 12, anchor="start", color=PURPLE))
        for tk in (90, 180, 270, 360):
            g.append(fk.note(X(tk), Y(0) + 12, f"{tk}°", 10))
        g.append(fk.note(ox + 160, 240, f"ωt = {wt}°   (θ in electrical degrees)", 13, weight="600"))
    g.append(fk.note(410, 270, "Red, green, blue: phase A, B, C waves (each only grows and shrinks in place).", 12))
    g.append(fk.note(410, 288, "Purple: their sum, a wave of fixed height 1.5 Fm whose crest moves along with ωt.", 12))
    write("em5-rmf-wave", svg(820, 300, *g))


# ---------------- 9. construction: damper bars, skew, compensating winding ----------------
def fig_construction():
    g = []
    # (a) salient pole with damper bars
    cx = 140
    g.append(fk.note(cx, 22, "(a) damper bars: synchronous", 13, weight="600"))
    g.append(fk.polygon([(cx - 30, 250), (cx + 30, 250), (cx + 30, 130), (cx - 30, 130)], fill=GRAY, op=0.15))
    g.append(fk.path(f"M {cx - 75} 130 L {cx + 75} 130 Q {cx + 70} 75 {cx} 68 Q {cx - 70} 75 {cx - 75} 130 Z",
                     fill=GRAY, op=0.15))
    for j in range(-2, 3):
        x = cx + 25 * j
        y = 82 + 0.012 * (25 * j) ** 2 + 4
        g.append(fk.circle(x, y, 6, fk.ORANGE, fill=fk.ORANGE, op=0.6, width=1.4))
    g.append(fk.rbox(cx - 44, 150, cx - 32, 220, fk.ORANGE, fill=None, width=1))
    g.append(fk.rbox(cx + 32, 150, cx + 44, 220, fk.ORANGE, fill=None, width=1))
    g.append(fk.note(cx + 62, 186, "field coil", 11, anchor="start"))
    g.append(fk.note(cx, 52, "copper bars in the pole face", 11, color=fk.ORANGE))
    g.append(fk.note(cx, 272, "shorted by end rings: a small cage", 11))
    g.append(fk.note(cx, 290, "stops hunting; starts a sync motor", 12, weight="600"))
    # (b) skewed cage, rotor surface laid flat
    bx = 300
    g.append(fk.note(bx + 110, 22, "(b) skewed slots: induction motor", 13, weight="600"))
    g.append(fk.rbox(bx, 60, bx + 220, 70, fill=GRAY, op=0.4))
    g.append(fk.rbox(bx, 230, bx + 220, 240, fill=GRAY, op=0.4))
    for j in range(6):
        x = bx + 25 + 34 * j
        g.append(fk.cline(x, 70, x, 230, GRAY, 1.2, dash="4 4"))
        g.append(fk.cline(x - 12, 70, x + 12, 230, fk.ORANGE, 3))
    g.append(fk.note(bx + 110, 50, "end ring", 11))
    g.append(fk.note(bx + 110, 254, "rotor surface laid flat; dashed = straight bars", 11))
    g.append(fk.note(bx + 110, 272, "bars slanted by about one slot pitch", 11, color=fk.ORANGE))
    g.append(fk.note(bx + 110, 290, "stops cogging; less noise and slot harmonics", 12, weight="600"))
    # (c) DC pole with compensating winding
    dx = 690
    g.append(fk.note(dx, 22, "(c) compensating winding: DC", 13, weight="600"))
    g.append(fk.polygon([(dx - 28, 50), (dx + 28, 50), (dx + 28, 110), (dx - 28, 110)], fill=GRAY, op=0.15))
    g.append(fk.polygon([(dx - 95, 110), (dx + 95, 110), (dx + 95, 150), (dx - 95, 150)], fill=GRAY, op=0.15))
    g.append(fk.note(dx, 80, "N", 15, color=fk.RED, weight="700"))
    for j in range(-3, 4):
        g.append(dot_sym(dx + 26 * j, 138, 7, fk.TEAL))
    g.append(fk.path(f"M {dx - 110} 175 L {dx + 110} 175", width=1.2))
    g.append(fk.rbox(dx - 110, 175, dx + 110, 215, fill=GRAY, op=0.15, width=1))
    for j in range(-3, 4):
        g.append(cross_sym(dx + 26 * j, 190, 7, fk.BLUE))
    g.append(fk.note(dx, 162, "air gap", 10))
    g.append(fk.note(dx, 232, "armature conductors: current in (blue)", 11, color=fk.BLUE))
    g.append(fk.note(dx, 250, "pole-face conductors: current out (teal)", 11, color=fk.TEAL))
    g.append(fk.note(dx, 272, "equal and opposite ampere-turns", 11))
    g.append(fk.note(dx, 290, "cancels armature reaction under the pole", 12, weight="600"))
    write("em5-construction", svg(830, 305, *g))


# ---------------- 10. energy flow through the coupling field ----------------
def fig_energy_flow():
    g = []
    bw, bh, y = 190, 70, 60
    xs = [30, 320, 610]
    rows = [["Electrical system", "(supply: v, i)"], ["Coupling magnetic field", "stores energy W_f"],
            ["Mechanical system", "(shaft or plunger: F, x)"]]
    cols = [fk.BLUE, fk.ORANGE, fk.GREEN]
    for x, r, c in zip(xs, rows, cols):
        g.append(fk.tbox(x, y, x + bw, y + bh, r, c, fill=c, size=13, weight="600"))
    g.append(vec(xs[0] + bw + 4, y + bh / 2, xs[1] - 4, y + bh / 2, width=2.2))
    g.append(vec(xs[1] + bw + 4, y + bh / 2, xs[2] - 4, y + bh / 2, width=2.2))
    g.append(fk.note((xs[0] + bw + xs[1]) / 2, y + bh / 2 - 26, "dW_e = e i dt", 12, color=fk.BLUE))
    g.append(fk.note((xs[0] + bw + xs[1]) / 2, y + bh / 2 - 12, "= i dλ", 12, color=fk.BLUE))
    g.append(fk.note((xs[1] + bw + xs[2]) / 2, y + bh / 2 - 26, "dW_m = F dx", 12, color=fk.GREEN))
    g.append(fk.note((xs[1] + bw + xs[2]) / 2, y + bh / 2 - 12, "(or T dθ)", 12, color=fk.GREEN))
    losses = ["copper loss i²R", "core loss (iron)", "friction and windage"]
    for x, s in zip(xs, losses):
        g.append(vec(x + bw / 2, y + bh + 4, x + bw / 2, y + bh + 50, fk.RED, 2))
        g.append(fk.note(x + bw / 2, y + bh + 64, s, 12, color=fk.RED))
    g.append(fk.note(415, 230, "Motor: energy flows left to right. Generator: right to left. The field is the go-between.", 12))
    g.append(fk.note(415, 250, "Lossless middle part: dW_e = dW_f + dW_m", 13, weight="600"))
    write("em5-energy-flow", svg(830, 265, *g))


# ---------------- 11. lambda-i graph: energy, co-energy, work ----------------
def fig_lambda_i():
    g = []
    # (a) saturating curve
    X, Y, parts = fk.axes(60, 40, 280, 190, 0, 2.2, 0, 1.25, xlabel="current i", ylabel="flux linkage λ")
    g += parts
    f = lambda i: 1.15 * (1 - math.exp(-i / 0.7))  # noqa: E731
    i0 = 1.6
    l0 = f(i0)
    co = [(X(0), Y(0))] + fk.curve(f, 0, i0, X, Y) + [(X(i0), Y(0))]
    g.append(fk.polygon(co, fk.ORANGE, fill=fk.ORANGE, op=0.25, width=0.1))
    en = [(X(0), Y(0))] + fk.curve(f, 0, i0, X, Y) + [(X(0), Y(l0))]
    g.append(fk.polygon(en, fk.BLUE, fill=fk.BLUE, op=0.25, width=0.1))
    g.append(fk.poly(fk.curve(f, 0, 2.1, X, Y), width=2.4))
    g.append(fk.cline(X(i0), Y(l0), X(i0), Y(0), width=1, dash="4 3"))
    g.append(fk.cline(X(i0), Y(l0), X(0), Y(l0), width=1, dash="4 3"))
    g.append(fk.dot(X(i0), Y(l0), 4))
    g.append(fk.note(X(0.35), Y(0.95), "W_f", 13, color=fk.BLUE, weight="700"))
    g.append(fk.note(X(1.05), Y(0.3), "W′ (co-energy)", 13, color=fk.ORANGE, weight="700"))
    g.append(fk.note(X(i0), Y(0) + 13, "i", 12))
    g.append(fk.note(X(0) - 10, Y(l0), "λ", 12, anchor="end"))
    g.append(fk.note(200, 280, "(a) W_f + W′ = λ i (the whole rectangle)", 13, weight="600"))
    # (b) linear, move at constant current
    X, Y, parts = fk.axes(480, 40, 280, 190, 0, 2.2, 0, 1.25, xlabel="current i", ylabel="flux linkage λ")
    g += parts
    L1, L2 = 0.3, 0.6
    i0 = 1.8
    a = (X(i0), Y(L1 * i0))
    b = (X(i0), Y(L2 * i0))
    g.append(fk.polygon([(X(0), Y(0)), a, b], fk.GREEN, fill=fk.GREEN, op=0.35, width=1))
    g.append(fk.poly([(X(0), Y(0)), (X(2.1), Y(L1 * 2.1))], fk.BLUE, 2.2))
    g.append(fk.poly([(X(0), Y(0)), (X(2.05), Y(L2 * 2.05))], fk.RED, 2.2))
    g.append(fk.note(X(1.25), Y(0.17), "gap open (small L)", 11, anchor="start", color=fk.BLUE))
    g.append(fk.note(X(1.15), Y(L2 * 1.75), "gap closed (big L)", 11, anchor="end", color=fk.RED))
    g.append(vec(a[0], a[1], b[0], b[1] + 2, width=1.8))
    g.append(fk.note(a[0] + 8, a[1], "a", 13, anchor="start", weight="700"))
    g.append(fk.note(b[0] + 8, b[1], "b", 13, anchor="start", weight="700"))
    g.append(fk.note(X(1.3), Y(0.57), "work", 12, color=fk.GREEN, weight="700"))
    g.append(fk.note(620, 280, "(b) i held fixed: work done = area O-a-b", 13, weight="600"))
    g.append(fk.note(620, 298, "= the gain in co-energy", 12))
    write("em5-lambda-i", svg(830, 312, *g))


# ---------------- 12. singly and doubly excited systems ----------------
def stator_two_pole(g, cx, cy):
    g.append(fk.circle(cx, cy, 118, width=1.4))
    g.append(fk.circle(cx, cy, 100, width=1.4))
    for s in (-1, 1):
        x_out, x_in = cx + s * 101, cx + s * 62
        g.append(fk.polygon([(x_out, cy - 24), (x_in, cy - 24), (x_in, cy + 24), (x_out, cy + 24)], fill=GRAY, op=0.2))
    # stator coil sides (one coil wound on both poles)
    g.append(cross_sym(cx - 82, cy - 34, 6))
    g.append(dot_sym(cx - 82, cy + 34, 6))
    g.append(dot_sym(cx + 82, cy - 34, 6))
    g.append(cross_sym(cx + 82, cy + 34, 6))
    g.append(fk.cline(cx - 135, cy, cx + 135, cy, width=1, dash="5 4"))
    g.append(fk.note(cx - 140, cy, "stator axis", 11, anchor="end"))


def rotor_bar(g, cx, cy, ang, length=56, half_w=15, coil=False):
    pts = []
    for (u, v) in [(-length, -half_w), (length, -half_w), (length, half_w), (-length, half_w)]:
        a = math.radians(ang)
        pts.append((cx + u * math.cos(a) - v * math.sin(a), cy - (u * math.sin(a) + v * math.cos(a))))
    g.append(fk.polygon(pts, fill=GRAY, op=0.35, width=1.6))
    if coil:
        a = math.radians(ang)
        for (u, v, kind) in [(0, half_w + 8, "x"), (0, -half_w - 8, "o")]:
            x = cx + u * math.cos(a) - v * math.sin(a)
            y = cy - (u * math.sin(a) + v * math.cos(a))
            g.append(cross_sym(x, y, 6, fk.PURPLE) if kind == "x" else dot_sym(x, y, 6, fk.PURPLE))


def fig_singly_doubly():
    g = []
    # (a) singly excited
    cx, cy = 230, 160
    stator_two_pole(g, cx, cy)
    rotor_bar(g, cx, cy, 35)
    g.append(fk.dot(cx, cy, 3))
    g.append(arc_arrow(cx, cy, 78, 62, 30, fk.RED, 2.2))
    g.append(fk.note(cx + 40, cy - 92, "torque", 12, color=fk.RED, weight="600"))
    g.append(arc_path(cx, cy, 34, 0, 35, fk.BLUE, 1.4))
    g.append(fk.note(cx + 42, cy - 12, "θ", 12, color=fk.BLUE, weight="600"))
    g.append(fk.note(cx, 300, "(a) singly excited: one coil, iron rotor", 13, weight="600"))
    g.append(fk.note(cx, 318, "pulled to line up (largest L): reluctance torque", 12))
    # (b) doubly excited
    cx = 640
    stator_two_pole(g, cx, cy)
    rotor_bar(g, cx, cy, 50, coil=True)
    g.append(fk.dot(cx, cy, 3))
    ex, ey = pol(cx, cy, 88, 50)
    g.append(vec(cx, cy, ex, ey, fk.PURPLE, 2.4))
    g.append(fk.note(ex + 6, ey - 8, "rotor axis", 11, anchor="start", color=fk.PURPLE))
    g.append(arc_path(cx, cy, 40, 0, 50, fk.BLUE, 1.4))
    g.append(fk.note(cx + 50, cy - 18, "δ", 13, color=fk.BLUE, weight="600"))
    g.append(arc_arrow(cx, cy, 70, 120, 85, fk.RED, 2.2))
    g.append(fk.note(cx - 50, cy - 80, "torque", 12, color=fk.RED, weight="600"))
    g.append(fk.note(cx, 300, "(b) doubly excited: coil on stator and rotor", 13, weight="600"))
    g.append(fk.note(cx, 318, "two magnets line up: alignment torque, varies as sin δ", 12))
    write("em5-singly-doubly", svg(860, 332, *g))


# ---------------- 13. torque against load angle ----------------
def fig_torque_angle():
    g = []
    X, Y, parts = fk.axes(60, 40, 560, 220, 0, 180, -0.45, 1.25, xlabel="δ (electrical degrees)", ylabel="torque")
    g += parts
    k = 0.35
    g.append(fk.poly(fk.curve(lambda d: math.sin(math.radians(d)), 0, 180, X, Y), fk.BLUE, 1.8, dash="6 4"))
    g.append(fk.poly(fk.curve(lambda d: k * math.sin(math.radians(2 * d)), 0, 180, X, Y), fk.ORANGE, 1.8, dash="6 4"))
    tot = lambda d: math.sin(math.radians(d)) + k * math.sin(math.radians(2 * d))  # noqa: E731
    g.append(fk.poly(fk.curve(tot, 0, 180, X, Y), fk.PURPLE, 3))
    dm = max(range(0, 181), key=tot)
    g.append(fk.cline(X(dm), Y(tot(dm)), X(dm), Y(0), fk.PURPLE, 1, dash="3 3"))
    g.append(fk.dot(X(dm), Y(tot(dm)), 4.5, fk.PURPLE))
    g.append(fk.note(X(dm), Y(tot(dm)) - 14, f"peak near {dm}° (before 90°)", 12, color=fk.PURPLE))
    for t in (45, 90, 135, 180):
        g.append(fk.note(X(t), Y(0) + 13, f"{t}°", 11))
    g.append(fk.note(X(112), Y(1.08), "alignment part: sin δ", 12, anchor="start", color=fk.BLUE))
    g.append(fk.note(X(96), Y(-0.32), "reluctance part: sin 2δ", 12, anchor="end", color=fk.ORANGE))
    g.append(fk.note(X(32), Y(0.24), "total", 12, color=fk.PURPLE, weight="700"))
    g.append(fk.note(350, 300, "Salient rotor: total = alignment + reluctance. Round rotor: only the blue sin δ.", 12))
    write("em5-torque-angle", svg(700, 315, *g))


FIGS = {
    "em5-angles": fig_angles,
    "em5-pitch": fig_pitch,
    "em5-distribution": fig_distribution,
    "em5-reluctance": fig_reluctance,
    "em5-slots": fig_slots,
    "em5-pitch-phasor": fig_pitch_phasor,
    "em5-rmf-steps": fig_rmf_steps,
    "em5-rmf-wave": fig_rmf_wave,
    "em5-construction": fig_construction,
    "em5-energy-flow": fig_energy_flow,
    "em5-lambda-i": fig_lambda_i,
    "em5-singly-doubly": fig_singly_doubly,
    "em5-torque-angle": fig_torque_angle,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
