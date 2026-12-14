"""Concept figures for Electrical Machines Ch 9 (synchronous machines on the grid).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode)."""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

import figkit as fk  # noqa: E402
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




# ---------------- 1. power-angle curves ----------------
def fig_power_angle():
    ds = [i for i in range(0, 181)]
    cyl = [(d, math.sin(math.radians(d))) for d in ds]
    a = plot([cyl], xmax=190, ymin=-0.1, ymax=1.3, w=400, h=270, xlabel="δ", ylabel="P", left=50,
             xticks=[(90, "90°"), (180, "180°")], yticks=[(1.0, "Pmax")], guides=[((90, 0), (90, 1.0))],
             notes=[(20, 1.2, "P = (EV/Xs) sin δ", "start"), (30, 0.3, "stable", "middle"), (140, 0.3, "unstable", "middle")])
    fund = [(d, math.sin(math.radians(d))) for d in ds]
    rel = [(d, 0.35 * math.sin(math.radians(2 * d))) for d in ds]
    tot = [(d, f + r) for (d, f), (_, r) in zip(fund, rel)]
    dmax = max(tot, key=lambda t: t[1])[0]
    b = plot([tot], dashed=[fund, rel], xmax=190, ymin=-0.45, ymax=1.45, w=420, h=270, xlabel="δ", ylabel="P", left=50, ox=420,
             xticks=[(45, "45°"), (90, "90°"), (180, "180°")], guides=[((dmax, 0), (dmax, max(t[1] for t in tot)))],
             notes=[(dmax + 4, 1.36, f"peak below 90° (here {dmax}°)", "start"), (45, -0.33, "reluctance term, peak at 45°", "middle"),
                    (150, 0.72, "field term", "start")])
    t1 = text(220, 300, "(a) Cylindrical rotor", size=13, weight="600")
    t2 = text(640, 300, "(b) Salient pole: field + reluctance", size=13, weight="600")
    write("em9-power-angle", svg(860, 312, a, b, t1, t2))


# ---------------- 2. generator and motor phasors ----------------
def fig_gen_motor():
    g = []
    Xs = 0.6
    for k, (title, motor) in enumerate([("(a) Generator: E leads V by δ", False), ("(b) Motor: E lags V by δ", True)]):
        ox, oy, sc = 40 + k * 420, 160, 230
        V = 1.0
        I = complex(0.75, -0.2) if not motor else complex(0.75, 0.15)
        jx = complex(0, Xs) * I * (-1 if motor else 1)
        E = V + jx

        def P(z):
            return ox + sc * z.real, oy - sc * z.imag
        g.append(vec(*P(0), *P(V), width=2.4))
        g.append(text(P(V)[0] + 8, P(V)[1] + 4, "V", size=14, anchor="start", italic=True))
        g.append(vec(*P(0), *P(E), color=PURPLE, width=2.6))
        g.append(ctext(P(E)[0] + 8, P(E)[1], "E", PURPLE, size=14, anchor="start"))
        g.append(vec(*P(V), *P(E), color=RED, width=1.8))
        Ii = I * 0.55
        g.append(vec(*P(0), *P(Ii), color=BLUE))
        g.append(ctext(P(Ii)[0] + 6, P(Ii)[1] + (14 if Ii.imag < 0 else -12), "I", BLUE, size=13, anchor="start"))
        d = math.degrees(math.atan2(E.imag, E.real))
        r = 70
        x1, y1 = pol(*P(0), r, 0)
        x2, y2 = pol(*P(0), r, d)
        sweep = 0 if d > 0 else 1
        g.append(f'<path d="M {x1:.1f} {y1:.1f} A {r} {r} 0 0 {sweep} {x2:.1f} {y2:.1f}" stroke="{ORANGE}" fill="none" stroke-width="1.8"/>')
        lx, ly = pol(*P(0), r + 16, d / 2)
        g.append(ctext(lx, ly, "δ", ORANGE, size=14))
        g.append(text(ox + 160, 300, title, size=13, weight="600"))
    write("em9-gen-motor", svg(840, 312, *g))


# ---------------- 3. changing excitation at constant power ----------------
def fig_excitation_locus():
    g = []
    ox, oy, sc = 60, 190, 220
    V = 1.0
    Xs = 0.8
    P = 0.5  # per unit power -> I cos(phi) = 0.5, E sin(delta) = P Xs / V = 0.4

    def Pt(z):
        return ox + sc * z.real, oy - sc * z.imag
    g.append(vec(*Pt(0), *Pt(V), width=2.4))
    g.append(text(Pt(V)[0] + 2, Pt(V)[1] + 16, "V (bus)", size=13, anchor="middle", italic=True))
    # loci
    y = P * Xs / V
    g.append(line(*Pt(complex(0.3, y)), *Pt(complex(2.0, y)), DASH))
    g.append(text(Pt(complex(2.0, y))[0] + 4, Pt(complex(2.0, y))[1], "E tips stay on this line", size=11, anchor="start"))
    g.append(line(*Pt(complex(P, -0.55)), *Pt(complex(P, 0.5)), DASH))
    g.append(text(Pt(complex(P, 0.5))[0], Pt(complex(P, 0.5))[1] - 10, "I tips stay on this line", size=11))
    for iq, col, lab in [(0.35, BLUE, "under-excited"), (0.0, GREEN, "unity pf"), (-0.45, RED, "over-excited")]:
        I = complex(P, iq)
        E = V + complex(0, Xs) * I
        g.append(vec(*Pt(0), *Pt(E), color=col, width=2.2))
        g.append(vec(*Pt(0), *Pt(I), color=col, width=1.6, dash=True))
        g.append(ctext(470, {"under-excited": 250, "unity pf": 272, "over-excited": 294}[lab], "● " + lab, col, size=12, anchor="start", italic=False))
    g.append(text(300, 330 - 0, "Generator at fixed power: more field current → bigger E, smaller δ, lagging current", size=12, weight="600"))
    g.append(text(300, 350, "(solid arrows E, dashed arrows I, same colour = same field current)", size=12))
    write("em9-excitation-locus", svg(650, 362, *g))


# ---------------- 4. V-curves ----------------
def fig_v_curves():
    xs = [i / 100 for i in range(30, 176)]
    series = []
    mins = []
    for p, x0 in [(0.2, 0.9), (0.5, 0.95), (0.8, 1.0)]:
        pts = [(x, math.sqrt(p * p + (1.3 * (x - x0)) ** 2)) for x in xs]
        series.append(pts)
        mins.append((x0, p))
    a = plot(series, dashed=[mins + [(1.03, 1.0)]], xmax=1.9, ymin=0, ymax=1.4, w=620, h=320, xlabel="field current If", ylabel="armature current Ia",
             left=50, xticks=[], yticks=[],
             notes=[(0.35, 1.32, "UNDER-EXCITED", "start"), (0.35, 1.23, "motor: lagging pf", "start"),
                    (1.2, 1.32, "OVER-EXCITED", "start"), (1.2, 1.23, "motor: leading pf", "start"),
                    (1.03, 1.08, "unity-pf line (lowest points)", "middle"),
                    (0.27, 0.8, "light load", "end"), (0.27, 0.98, "half load", "end"), (0.27, 1.2, "full load", "end")])
    write("em9-v-curves", svg(670, 330, a))


# ---------------- 5. hunting ----------------
def fig_hunting():
    ts = [i / 100 for i in range(0, 801)]
    d1, d2 = 0.4, 1.0
    pts = []
    for t in ts:
        if t < 1:
            pts.append((t, d1))
        else:
            tt = t - 1
            pts.append((t, d2 - (d2 - d1) * math.exp(-0.45 * tt) * math.cos(3.0 * tt)))
    a = plot([pts], xmax=8.2, ymin=0, ymax=1.5, w=620, h=260, xlabel="time", ylabel="δ", left=50,
             yticks=[(d1, "δ1"), (d2, "δ2")], guides=[((0, d2), (8, d2)), ((1, 0), (1, 1.4))],
             notes=[(1.05, 1.42, "load suddenly increased", "start"), (4.5, 1.3, "rotor swings about the new angle;", "start"),
                    (4.5, 1.2, "damper bars kill the swing", "start")])
    write("em9-hunting", svg(670, 270, a))


# ======================= new concept figures (Dec 2026 rewrite) =======================
CC = "currentColor"
GRAY = fk.GRAY


def lamp(cx, cy, r=8, color=ORANGE):
    d = r * 0.7
    return (fk.circle(cx, cy, r, color, fill=color, op=0.12) + fk.cline(cx - d, cy - d, cx + d, cy + d, color, 1.4) +
            fk.cline(cx - d, cy + d, cx + d, cy - d, color, 1.4))


def arc(cx, cy, r, a1, a2, color=ORANGE, width=1.8):
    """Arc from angle a1 to a2 (degrees, counter-clockwise positive, y up)."""
    x1, y1 = pol(cx, cy, r, a1)
    x2, y2 = pol(cx, cy, r, a2)
    sweep = 0 if a2 > a1 else 1
    large = 1 if abs(a2 - a1) > 180 else 0
    return f'<path d="M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} {sweep} {x2:.1f} {y2:.1f}" stroke="{color}" fill="none" stroke-width="{width}"/>'


# ---------------- 6. synchronising: the dark-lamp method ----------------
def fig_sync_lamps():
    g = []
    # (a) circuit
    gx, gy = 70, 165
    g.append(fk.circle(gx, gy, 36, CC))
    g.append(fk.note(gx, gy, "G", 16, weight="600"))
    g.append(fk.note(gx, gy + 54, "incoming", 12))
    g.append(fk.note(gx, gy + 69, "generator", 12))
    ys = [115, 165, 215]
    names = ["R", "Y", "B"]
    for k, y in enumerate(ys):
        ex, ey = gx + 36 * math.cos(math.radians((k - 1) * 40)), gy + 36 * math.sin(math.radians((k - 1) * 40))
        g.append(fk.poly([(ex, ey), (130, y), (140, y)], CC, 1.6))
        g.append(fk.cline(140, y, 220, y, CC))
        g.append(fk.circle(224, y, 4, CC))
        g.append(fk.circle(266, y, 4, CC))
        g.append(fk.cline(270, y, 420, y, CC))
        g.append(fk.note(432, y, names[k], 13, anchor="start", weight="600"))
        # lamp across the open breaker pole
        g.append(fk.poly([(200, y), (200, y - 20), (237, y - 20)], CC, 1.4))
        g.append(fk.poly([(253, y - 20), (290, y - 20), (290, y)], CC, 1.4))
        g.append(lamp(245, y - 20))
    g.append(fk.rbox(214, 96, 276, 232, GRAY, dash="4 3", width=1.2))
    g.append(fk.note(245, 250, "breaker (open)", 12))
    g.append(fk.note(350, 84, "grid = infinite bus", 12, weight="600"))
    g.append(fk.note(350, 100, "(V and f fixed)", 12))
    g.append(fk.note(175, 72, "lamp across each pole,", 12, color=ORANGE))
    g.append(fk.note(175, 87, "R to R, Y to Y, B to B", 12, color=ORANGE))
    g.append(fk.note(230, 300, "(a) Dark-lamp connection", 13, weight="600"))
    # (b) phasors
    ox, oy, sc = 520, 205, 230
    g.append(vec(ox, oy, ox + sc, oy, width=2.4))
    g.append(ctext(ox + sc + 6, oy + 2, "V bus", CC, size=13, anchor="start"))
    bx, by = pol(ox, oy, sc, 24)
    g.append(vec(ox, oy, bx, by, color=BLUE, width=2.4))
    g.append(ctext(bx + 6, by - 4, "V gen", BLUE, size=13, anchor="start"))
    g.append(vec(bx, by, ox + sc, oy, color=RED, width=2.0))
    g.append(ctext(ox + sc + 6, (by + oy) / 2 - 6, "lamp voltage", RED, size=12, anchor="start", italic=False))
    g.append(ctext(ox + sc + 6, (by + oy) / 2 + 9, "= difference", RED, size=12, anchor="start", italic=False))
    g.append(arc(ox, oy, 70, 0, 24))
    lx, ly = pol(ox, oy, 84, 12)
    g.append(ctext(lx, ly, "θ", ORANGE, size=13))
    g.append(fk.lines(660, 238, ["V gen turns slowly past V bus (slightly different f):",
                                 "θ = 0 → difference 0 → all lamps DARK together → close now",
                                 "θ = 180° → difference 2V → lamps brightest",
                                 "lamps dark one after another → wrong phase sequence"], 11.5, gap=15))
    g.append(fk.note(660, 300, "(b) What a lamp sees", 13, weight="600"))
    write("em9-sync-lamps", svg(880, 312, *g))


# ---------------- 7. the power-angle phasor diagram (derivation) ----------------
def fig_pdelta_phasor():
    g = []
    ox, oy, sc = 50, 215, 250
    V = 1.0
    Xs = 1.0
    I = cmath.rect(0.8, -math.acos(0.8))
    E = V + 1j * Xs * I

    def P(z):
        return ox + sc * z.real, oy - sc * z.imag
    g.append(fk.cline(ox, oy, P(E.real + 0.1)[0], oy, GRAY, 1, "4 3"))
    g.append(vec(*P(0), *P(V), width=2.4))
    g.append(ctext(P(V)[0] - 14, P(V)[1] - 12, "V", CC, size=14))
    g.append(vec(*P(0), *P(E), color=PURPLE, width=2.6))
    g.append(ctext(P(E)[0] + 10, P(E)[1] - 4, "E", PURPLE, size=15, anchor="start"))
    g.append(vec(*P(V), *P(E), color=RED, width=2.2))
    mx, my = P(V + 0.5 * (E - V))
    g.append(ctext(mx - 8, my, "jXs I", RED, size=13, anchor="end"))
    Ii = I * 0.5
    g.append(vec(*P(0), *P(Ii), color=BLUE, width=2.0))
    g.append(ctext(P(Ii)[0] + 6, P(Ii)[1] + 6, "I", BLUE, size=14, anchor="start"))
    # projections
    foot = complex(E.real, 0)
    g.append(fk.cline(*P(E), *P(foot), GREEN, 1.6, "5 4"))
    g.append(fk.cline(*P(V), *P(foot), ORANGE, 2.6))
    g.append(fk.rbox(P(foot)[0] - 9, P(foot)[1] - 9, P(foot)[0], P(foot)[1], CC, width=1))
    # angle arcs
    d = math.degrees(cmath.phase(E))
    phi = math.degrees(cmath.phase(I))
    g.append(arc(ox, oy, 80, 0, d, PURPLE))
    lx, ly = pol(ox, oy, 94, d / 2)
    g.append(ctext(lx, ly, "δ", PURPLE, size=14))
    g.append(arc(ox, oy, 55, phi, 0, BLUE))
    lx, ly = pol(ox, oy, 68, phi / 2)
    g.append(ctext(lx, ly, "φ", BLUE, size=14))
    # angle phi between vertical at V tip and jXsI
    vx, vy = P(V)
    g.append(fk.cline(vx, vy, vx, vy - 120, GRAY, 1, "3 3"))
    g.append(arc(vx, vy, 45, 90, 90 + phi, BLUE))
    lx, ly = pol(vx, vy, 58, 90 + phi / 2)
    g.append(ctext(lx, ly, "φ", BLUE, size=13))
    # labels for the two legs
    fx, fy = P(foot)
    g.append(ctext(fx + 14, (fy + P(E)[1]) / 2 - 8, "E sin δ = Xs I cos φ", GREEN, size=13, anchor="start", italic=False))
    g.append(ctext(fx + 14, (fy + P(E)[1]) / 2 + 9, "(height of E's tip)", GREEN, size=11.5, anchor="start", italic=False))
    g.append(ctext((vx + fx) / 2, fy + 22, "E cos δ − V = Xs I sin φ", ORANGE, size=13, italic=False))
    g.append(fk.lines(380, 306, ["Generator, lagging current. jXs I is at 90° to I, so it makes angle φ with the vertical.",
                                 "Real power needs I cos φ: read it from the green height.",
                                 "Reactive power needs I sin φ: read it from the orange piece."],
                      12, gap=16))
    write("em9-pdelta-phasor", svg(760, 352, *g))


# ---------------- 8. reluctance torque: why sin 2δ ----------------
def fig_reluctance_idea():
    g = []
    for k, (ang, title, sub) in enumerate([(0, "δ = 0°", "lined up: no pull"), (45, "δ = 45°", "biggest pull"),
                                           (90, "δ = 90°", "pulled both ways equally: no pull")]):
        cx, cy, R = 120 + k * 280, 150, 82
        g.append(fk.circle(cx, cy, R, CC, width=1.4))
        g.append(fk.note(cx - R - 14, cy, "N", 15, color=RED, weight="700"))
        g.append(fk.note(cx + R + 14, cy, "S", 15, color=BLUE, weight="700"))
        for dy in (-40, -20, 0, 20, 40):
            if abs(dy) > 25 or ang != 0:
                g.append(fk.cline(cx - R + 6, cy + dy, cx + R - 6, cy + dy, GRAY, 0.9, "3 4"))
        g.append(fk.note(cx, cy - R - 12, "stator field →", 11, color=GRAY))
        # iron rotor bar
        a = math.radians(ang)
        L2, W2 = 62, 16
        ux, uy = math.cos(a), -math.sin(a)
        px, py = -uy, ux
        pts = [(cx + ux * L2 + px * W2, cy + uy * L2 + py * W2), (cx + ux * L2 - px * W2, cy + uy * L2 - py * W2),
               (cx - ux * L2 - px * W2, cy - uy * L2 - py * W2), (cx - ux * L2 + px * W2, cy - uy * L2 + py * W2)]
        g.append(fk.polygon(pts, CC, fill=GRAY, op=0.35, width=1.6))
        g.append(fk.note(cx, cy, "iron", 11))
        if ang == 45:
            # torque arrows pulling the bar back towards the field axis
            g.append(arc(cx, cy, 72, 40, 12, ORANGE, 2.2))
            x2, y2 = pol(cx, cy, 72, 12)
            g.append(f'<polygon points="{x2:.1f},{y2:.1f} {x2 - 9:.1f},{y2 - 7:.1f} {x2 + 1:.1f},{y2 - 11:.1f}" fill="{ORANGE}"/>')
            g.append(arc(cx, cy, 72, 220, 192, ORANGE, 2.2))
            x2, y2 = pol(cx, cy, 72, 192)
            g.append(f'<polygon points="{x2:.1f},{y2:.1f} {x2 + 9:.1f},{y2 + 7:.1f} {x2 - 1:.1f},{y2 + 11:.1f}" fill="{ORANGE}"/>')
        g.append(fk.note(cx, cy + R + 26, title, 13, weight="600"))
        g.append(fk.note(cx, cy + R + 44, sub, 12))
    g.append(fk.note(400, 318, "Iron cannot tell N from S, so the pattern repeats every 180°: reluctance torque goes as sin 2δ, biggest at 45°.", 12.5,
                     weight="600"))
    write("em9-reluctance-idea", svg(820, 332, *g))


# ---------------- 9. salient-pole phasor: two reactances ----------------
def fig_salient_phasor():
    g = []
    ox, oy, sc = 60, 120, 270
    E, V, dl = 1.5, 1.0, math.radians(35)
    Vz = cmath.rect(V, -dl)

    def P(z):
        return ox + sc * z.real, oy - sc * z.imag
    g.append(fk.cline(ox - 20, oy, P(E + 0.15)[0], oy, GRAY, 1, "4 3"))
    g.append(fk.note(P(E + 0.15)[0] + 4, oy + 14, "q-axis (along E)", 11.5, anchor="end", color=GRAY))
    g.append(fk.cline(ox, oy - 70, ox, oy + 210, GRAY, 1, "4 3"))
    g.append(fk.note(ox + 6, oy - 76, "d-axis", 11.5, anchor="start", color=GRAY))
    g.append(vec(*P(0), *P(E), color=PURPLE, width=2.6))
    g.append(ctext(P(E)[0] + 8, P(E)[1] + 2, "E", PURPLE, size=15, anchor="start"))
    g.append(vec(*P(0), *P(Vz), width=2.4))
    g.append(ctext(P(Vz)[0] - 6, P(Vz)[1] + 16, "V", CC, size=14))
    A = complex(Vz.real, 0)
    g.append(vec(*P(Vz), *P(A), color=RED, width=2.4))
    g.append(vec(P(A)[0], P(A)[1] - 7, P(E)[0], P(E)[1] - 7, color=ORANGE, width=2.4))
    g.append(fk.rbox(P(A)[0], P(A)[1], P(A)[0] + 9, P(A)[1] + 9, CC, width=1))
    ax, ay = P(A)
    g.append(ctext(ax + 12, (ay + P(Vz)[1]) / 2 - 8, "Xq Iq = V sin δ", RED, size=13, anchor="start", italic=False))
    g.append(ctext(ax + 12, (ay + P(Vz)[1]) / 2 + 9, "(drop of the q-part of I)", RED, size=11.5, anchor="start", italic=False))
    g.append(ctext((ax + P(E)[0]) / 2, ay - 24, "Xd Id = E − V cos δ", ORANGE, size=13, italic=False))
    g.append(ctext((ox + ax) / 2, ay - 14, "V cos δ", GRAY, size=12, italic=False))
    g.append(arc(ox, oy, 70, -35, 0, PURPLE))
    lx, ly = pol(ox, oy, 84, -17)
    g.append(ctext(lx, ly, "δ", PURPLE, size=14))
    g.append(fk.lines(360, 318, ["Walk from V's tip to E's tip in two straight steps: first straight up to E's line, then along it.",
                                 "Each step is a current part times its own reactance: Xq for the q-part, Xd for the d-part."], 12, gap=16))
    write("em9-salient-phasor", svg(720, 345, *g))


# ---------------- 10. why a synchronous motor does not start by itself; damper bars ----------------
def rotor_sketch(cx, cy, field_deg, push_dir, title, sub):
    g = []
    R = 70
    g.append(fk.circle(cx, cy, R + 14, CC, width=1.2))
    # rotor bar, N on top
    g.append(fk.rbox(cx - 14, cy - 52, cx + 14, cy, RED, fill=RED, op=0.25, r=4))
    g.append(fk.rbox(cx - 14, cy, cx + 14, cy + 52, BLUE, fill=BLUE, op=0.25, r=4))
    g.append(fk.note(cx, cy - 32, "N", 13, color=RED, weight="700"))
    g.append(fk.note(cx, cy + 32, "S", 13, color=BLUE, weight="700"))
    # stator poles
    for lab, col, a in [("S", BLUE, field_deg), ("N", RED, field_deg + 180)]:
        x, y = pol(cx, cy, R + 30, a)
        g.append(fk.circle(x, y, 13, col, fill=col, op=0.15))
        g.append(fk.note(x, y, lab, 13, color=col, weight="700"))
    # turning arrow on the rotor top
    if push_dir == "cw":
        g.append(arc(cx, cy, 60, 120, 70, ORANGE, 2.4))
        x2, y2 = pol(cx, cy, 60, 70)
        g.append(f'<polygon points="{x2 + 4:.1f},{y2 + 6:.1f} {x2 - 9:.1f},{y2 - 2:.1f} {x2 - 2:.1f},{y2 - 9:.1f}" fill="{ORANGE}"/>')
    else:
        g.append(arc(cx, cy, 60, 60, 110, ORANGE, 2.4))
        x2, y2 = pol(cx, cy, 60, 110)
        g.append(f'<polygon points="{x2 - 4:.1f},{y2 + 6:.1f} {x2 + 9:.1f},{y2 - 2:.1f} {x2 + 2:.1f},{y2 - 9:.1f}" fill="{ORANGE}"/>')
    g.append(fk.note(cx, cy + R + 44, title, 12.5, weight="600"))
    g.append(fk.note(cx, cy + R + 60, sub, 12))
    return g


def fig_not_self_starting():
    g = []
    g += rotor_sketch(110, 130, 55, "cw", "(a) instant 1", "rotor N pulled right")
    g += rotor_sketch(330, 130, 235, "ccw", "(b) 10 ms later", "field has turned 180°: pushed left")
    # (c) torque wave
    ox, oy = 470, 130
    g.append(fk.cline(ox, oy, ox + 190, oy, CC, 1.2))
    g.append(arrow_head(ox + 192, oy, "right"))
    g.append(fk.cline(ox, oy + 60, ox, oy - 66, CC, 1.2))
    g.append(arrow_head(ox, oy - 68, "up"))
    pts = [(ox + t, oy - 48 * math.sin(2 * math.pi * t / 60)) for t in range(0, 181)]
    g.append(fk.poly(pts, ORANGE, 2.0))
    g.append(fk.note(ox + 6, oy - 76, "torque on rotor", 12, anchor="start"))
    g.append(fk.note(ox + 196, oy + 14, "t", 12, anchor="start", italic=True))
    g.append(fk.note(ox + 95, oy + 74, "(c) forward, back, forward ...", 12.5, weight="600"))
    g.append(fk.note(ox + 95, oy + 90, "average = 0, rotor only shivers", 12))
    # (d) pole with damper bars
    px, py = 790, 120
    g.append(fk.path(f"M {px - 70} {py - 20} Q {px} {py - 52} {px + 70} {py - 20} L {px + 70} {py - 4} L {px - 70} {py - 4} Z", CC, 1.6,
                     fill=GRAY, op=0.25))
    g.append(fk.rbox(px - 30, py - 4, px + 30, py + 70, CC, fill=GRAY, op=0.25))
    g.append(fk.rbox(px - 44, py + 6, px + 44, py + 50, PURPLE, fill=PURPLE, op=0.12, r=4))
    g.append(fk.note(px, py + 28, "field coil", 11, color=PURPLE))
    for k in range(-3, 4):
        bx = px + k * 18
        by = py - 20 - 14 * (1 - (k / 3.6) ** 2)
        g.append(fk.circle(bx, by + 10, 4.5, GREEN, fill=GREEN, op=0.8))
    g.append(fk.note(px, py - 62, "damper bars in the pole face", 11.5, color=GREEN))
    g.append(fk.note(px, py - 48, "(joined by end rings)", 11, color=GREEN))
    g.append(fk.note(px, py + 96, "(d) the cure: a small", 12.5, weight="600"))
    g.append(fk.note(px, py + 112, "squirrel cage on the rotor", 12))
    write("em9-not-self-starting", svg(900, 300, *g))


# ---------------- 11. synchronous motor: effect of load at fixed excitation ----------------
def fig_motor_load():
    g = []
    ox, oy, sc = 60, 60, 170
    V, Em, Xs = 1.0, 1.2, 0.8

    def P(z):
        return ox + sc * z.real, oy - sc * z.imag
    # locus of E tip (circle radius Em) from 0 to -90 deg
    pts = [P(cmath.rect(Em, -math.radians(a))) for a in range(0, 91)]
    g.append(fk.poly(pts, GRAY, 1.2, "4 4"))
    lp = P(cmath.rect(Em, -math.radians(32)))
    g.append(fk.note(lp[0] + 12, lp[1] + 4, "E's tip moves on this arc (E fixed)", 11.5, anchor="start", color=GRAY))
    g.append(vec(*P(0), *P(V), width=2.4))
    g.append(ctext(P(V)[0] - 2, P(V)[1] - 12, "V", CC, size=14))
    for Pl, col, lab in [(0.3, GREEN, "light load"), (1.2, RED, "heavy load")]:
        dl = math.asin(Pl * Xs / (Em * V))
        E = cmath.rect(Em, -dl)
        I = (V - E) / (1j * Xs)
        g.append(vec(*P(0), *P(E), color=col, width=2.4))
        g.append(vec(*P(E), *P(V), color=col, width=1.4, dash=True))
        Ii = 0.7 * I
        g.append(vec(*P(0), *P(Ii), color=col, width=1.8))
        ix, iy = P(Ii)
        if I.imag > 0:
            g.append(ctext(ix + 6, iy - 8, f"I ({lab})", col, size=12, anchor="start", italic=False))
        else:
            g.append(ctext(ix - 4, iy + 16, f"I ({lab})", col, size=12, anchor="end", italic=False))
        ex, ey = P(E)
        if Pl < 1:
            g.append(ctext(ex + 10, ey + 6, f"E, δ = {math.degrees(dl):.0f}°", col, size=12, anchor="start", italic=False))
        else:
            g.append(ctext(ex - 10, ey + 10, f"E, δ = {math.degrees(dl):.0f}°", col, size=12, anchor="end", italic=False))
    g.append(fk.lines(300, 300, ["Dashed arrows: jXs I, from E's tip to V's tip, because V = E + jXs I.",
                                 "More load: E swings further back (δ grows) and the current grows. Speed does not change."], 12, gap=16))
    write("em9-motor-load", svg(600, 330, *g))


# ---------------- 12. motor: three excitations at constant power ----------------
def fig_motor_excitation():
    g = []
    V, Xs, Ip = 1.0, 0.8, 0.5
    for k, (iq, col, title, sub) in enumerate([(-0.35, BLUE, "(a) under-excited", "E cos δ < V: I lags"),
                                               (0.0, GREEN, "(b) normal excitation", "E cos δ = V: unity pf, least I"),
                                               (0.4, RED, "(c) over-excited", "E cos δ > V: I leads")]):
        ox, oy, sc = 25 + k * 295, 110, 175

        def P(z):
            return ox + sc * z.real, oy - sc * z.imag
        I = complex(Ip, iq)
        E = V - 1j * Xs * I
        g.append(fk.cline(*P(complex(0, -Xs * Ip)), *P(complex(1.45, -Xs * Ip)), GRAY, 1, "4 3"))
        g.append(vec(*P(0), *P(V), width=2.2))
        g.append(ctext(P(V)[0] + 4, P(V)[1] - 10, "V", CC, size=13, anchor="start"))
        g.append(vec(*P(0), *P(E), color=PURPLE, width=2.4))
        g.append(ctext(P(E)[0] + 2, P(E)[1] + 15, "E", PURPLE, size=13))
        g.append(vec(*P(E), *P(V), color=RED, width=1.6))
        jm = P(E + 0.5 * (V - E))
        g.append(ctext(jm[0] + 6, jm[1] + 4, "jXs I", RED, size=11.5, anchor="start"))
        g.append(vec(*P(0), *P(I), color=BLUE, width=2.0))
        ix, iy = P(I)
        g.append(ctext(ix + (4 if iq >= 0 else -6), iy + (-9 if iq > 0 else 11), "I", BLUE, size=13, anchor="start" if iq >= 0 else "end"))
        g.append(fk.note(ox + 130, 230, title, 12.5, weight="600", color=col))
        g.append(fk.note(ox + 130, 247, sub, 12))
    g.append(fk.note(450, 285, "Same load in all three: I cos φ is the same and E's tip stays on the grey dashed line (E sin δ fixed).", 12))
    write("em9-motor-excitation", svg(900, 300, *g))


# ---------------- 13. building the V-curve and the inverted V from the locus ----------------
def fig_v_derive():
    g = []
    Pw = 0.5

    def parts(E):
        c = math.sqrt(E * E - Pw * Pw)
        iq = c - 1.0
        return iq, math.hypot(Pw, iq)
    Es = [0.5 + k * 0.01 for k in range(0, 151)]
    X, Y, ax = fk.axes(60, 40, 330, 200, 0, 2.1, 0, 1.55, "E (follows field current)", "current (per unit)")
    g += ax
    g.append(fk.poly([(X(e), Y(parts(e)[1])) for e in Es], CC, 2.4))
    g.append(fk.poly([(X(e), Y(abs(parts(e)[0]))) for e in Es], ORANGE, 1.6, "5 4"))
    g.append(fk.cline(X(0.5), Y(Pw), X(2.0), Y(Pw), GREEN, 1.6, "5 4"))
    g.append(fk.note(X(0.95), Y(1.5), "green: I cos φ = P/V, fixed", 11.5, anchor="start", color=GREEN))
    g.append(fk.note(X(0.95), Y(1.4), "orange: reactive part, crosses 0", 11.5, anchor="start", color=ORANGE))
    g.append(fk.note(X(1.62), Y(0.92), "|I|", 13, anchor="end", italic=True))
    emin = math.sqrt(1 + Pw * Pw)
    g.append(fk.cline(X(emin), Y(0), X(emin), Y(Pw), GRAY, 1, "3 3"))
    g.append(fk.note(X(emin), Y(0) + 14, "E = 1.12", 11))
    g.append(fk.cline(X(0.5), Y(0), X(0.5), Y(1.2), RED, 1.2, "3 3"))
    g.append(fk.note(X(0.5) - 4, Y(1.27), "δ = 90°: pull-out", 11, anchor="middle", color=RED))
    g.append(fk.note(225, 292, "(a) V-curve = fixed part combined with a part that crosses zero", 12, weight="600"))
    # (b) power factor
    X2, Y2, ax2 = fk.axes(500, 40, 330, 200, 0, 2.1, 0, 1.15, "E (follows field current)", "power factor")
    g += ax2
    g.append(fk.poly([(X2(e), Y2(Pw / parts(e)[1])) for e in Es], PURPLE, 2.4))
    g.append(fk.cline(X2(emin), Y2(0), X2(emin), Y2(1.0), GRAY, 1, "3 3"))
    g.append(fk.note(X2(emin), Y2(1.0) - 12, "pf = 1", 11.5, color=PURPLE))
    g.append(fk.note(X2(0.72), Y2(0.35), "lagging", 12, color=BLUE))
    g.append(fk.note(X2(1.7), Y2(0.35), "leading", 12, color=RED))
    g.append(fk.note(X2(emin), Y2(0) + 14, "E = 1.12", 11))
    g.append(fk.note(665, 292, "(b) inverted V: power factor of the same motor", 12, weight="600"))
    g.append(fk.note(450, 316, "Motor, V = 1, Xs = 1, P = 0.5 per unit (the numbers of the worked table).", 11.5))
    write("em9-v-derive", svg(900, 330, *g))


# ---------------- 14. synchronous condenser: power triangles ----------------
def fig_condenser():
    g = []
    ox, oy, k = 60, 250, 0.3  # px per kW/kVAr
    P, Q1, Q2 = 800, 600, 263
    x1 = ox + P * k
    g.append(vec(ox, oy, x1, oy, width=2.4))
    g.append(fk.note((ox + x1) / 2, oy + 16, "P = 800 kW", 12.5))
    g.append(vec(x1, oy, x1, oy - Q1 * k, color=RED, width=2.2))
    g.append(fk.note(x1 + 8, oy - 25, "load Q = 600 kVAr", 12, anchor="start", color=RED))
    g.append(fk.cline(ox, oy, x1, oy - Q1 * k, RED, 1.6, "5 4"))
    g.append(fk.note(ox + 70, oy - 120, "S before = 1000 kVA", 12, color=RED, anchor="end"))
    g.append(vec(x1 + 4, oy - Q1 * k, x1 + 4, oy - Q2 * k, color=GREEN, width=3))
    g.append(fk.note(x1 + 12, oy - (Q1 + Q2) * k / 2 - 30, "condenser gives", 12, anchor="start", color=GREEN))
    g.append(fk.note(x1 + 12, oy - (Q1 + Q2) * k / 2 - 15, "337 kVAr", 12, anchor="start", color=GREEN))
    g.append(vec(ox, oy, x1, oy - Q2 * k, color=BLUE, width=2.4))
    g.append(fk.note(x1 + 12, oy - Q2 * k + 8, "S after = 842 kVA", 12, anchor="start", color=BLUE))
    g.append(fk.note(220, 300, "(a) Power triangles: 0.8 pf before, 0.95 pf after", 12.5, weight="600"))
    # (b) condenser phasor
    cx, cy = 540, 160
    g.append(vec(cx, cy, cx + 200, cy, width=2.4))
    g.append(fk.note(cx + 206, cy, "V", 13, anchor="start", italic=True))
    Ia = cmath.rect(110, math.radians(86))
    g.append(vec(cx, cy, cx + Ia.real, cy - Ia.imag, color=GREEN, width=2.4))
    g.append(fk.note(cx + Ia.real + 8, cy - Ia.imag + 4, "I leads V by nearly 90°", 12, anchor="start", color=GREEN))
    g.append(fk.lines(cx + 100, cy + 40, ["no shaft load, so I cos φ is only the small", "loss current; E is large (over-excited)"], 12, gap=15))
    g.append(fk.note(cx + 100, 300, "(b) Over-excited motor on no load", 12.5, weight="600"))
    write("em9-condenser", svg(820, 315, *g))


FIGS = {
    "em9-power-angle": fig_power_angle,
    "em9-gen-motor": fig_gen_motor,
    "em9-excitation-locus": fig_excitation_locus,
    "em9-v-curves": fig_v_curves,
    "em9-hunting": fig_hunting,
    "em9-sync-lamps": fig_sync_lamps,
    "em9-pdelta-phasor": fig_pdelta_phasor,
    "em9-reluctance-idea": fig_reluctance_idea,
    "em9-salient-phasor": fig_salient_phasor,
    "em9-not-self-starting": fig_not_self_starting,
    "em9-motor-load": fig_motor_load,
    "em9-motor-excitation": fig_motor_excitation,
    "em9-v-derive": fig_v_derive,
    "em9-condenser": fig_condenser,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
