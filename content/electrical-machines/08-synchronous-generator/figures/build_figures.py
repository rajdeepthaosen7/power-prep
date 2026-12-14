"""Concept figures for Electrical Machines Ch 8 (synchronous generators).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402
import figkit as fk  # noqa: E402
from figkit import CC, GRAY, TEAL  # noqa: E402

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




def phasor_set(ox, oy, sc, V, I, Xs, motor=False, show_i_scale=1.0):
    """V along the x axis; returns drawing for V, I, jXsI (placed at tip of V) and E."""
    g = []
    jx = complex(0, Xs) * I * (-1 if motor else 1)
    E = V + jx

    def P(z):
        return ox + sc * z.real, oy - sc * z.imag
    g.append(vec(*P(0), *P(V), width=2.4))
    g.append(text(P(V)[0] + 4, P(V)[1] + 14, "V", size=13, anchor="start", italic=True))
    Ii = I * show_i_scale
    g.append(vec(*P(0), *P(Ii), color=BLUE))
    g.append(ctext(P(Ii)[0] + (8 if Ii.real >= 0 else -8), P(Ii)[1] + (12 if Ii.imag < 0 else -10), "I", BLUE, size=13,
                   anchor="start" if Ii.real >= 0 else "end"))
    g.append(vec(*P(V), *P(E), color=RED))
    mx, my = P(V + jx / 2)
    g.append(ctext(mx + 8, my, ("−" if motor else "") + "jI·Xs", RED, size=12, anchor="start"))
    g.append(vec(*P(0), *P(E), color=PURPLE, width=2.6))
    g.append(ctext(P(E)[0] - 6, P(E)[1] - 10, "E", PURPLE, size=14, anchor="end"))
    return g, E


# ---------------- 1. salient and cylindrical rotors ----------------
def fig_rotors():
    g = []
    for k, (cx, title, sub) in enumerate([(170, "(a) Salient pole: many poles, low speed", "hydro, diesel"),
                                          (590, "(b) Cylindrical (round) rotor: 2 or 4 poles, high speed", "steam and gas turbines")]):
        cy = 140
        g.append(circle(cx, cy, 118))
        g.append(circle(cx, cy, 100, DASH))
        g.append(text(cx + 118, cy - 112, "stator (armature)", size=11, anchor="start"))
        if k == 0:
            for i in range(6):
                a = i * 60
                # pole body and shoe
                p1 = pol(cx, cy, 30, a - 14); p2 = pol(cx, cy, 30, a + 14)
                p3 = pol(cx, cy, 78, a + 14); p4 = pol(cx, cy, 78, a - 14)
                s1 = pol(cx, cy, 78, a - 24); s2 = pol(cx, cy, 78, a + 24)
                s3 = pol(cx, cy, 94, a + 22); s4 = pol(cx, cy, 94, a - 22)
                col = RED if i % 2 == 0 else BLUE
                g.append(f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {p4[0]:.1f},{p4[1]:.1f}" fill="{col}" fill-opacity="0.25" stroke="currentColor"/>')
                g.append(f'<polygon points="{s1[0]:.1f},{s1[1]:.1f} {s2[0]:.1f},{s2[1]:.1f} {s3[0]:.1f},{s3[1]:.1f} {s4[0]:.1f},{s4[1]:.1f}" fill="{col}" fill-opacity="0.4" stroke="currentColor"/>')
                lx, ly = pol(cx, cy, 60, a)
                g.append(text(lx, ly, "N" if i % 2 == 0 else "S", size=11, weight="600"))
            g.append(circle(cx, cy, 30))
            g.append(text(cx, 275, "large diameter, short length, uneven air gap", size=12))
        else:
            g.append(circle(cx, cy, 94, f'stroke="currentColor" fill="currentColor" fill-opacity="0.07" stroke-width="1.6"'))
            for a in list(range(20, 161, 20)) + list(range(200, 341, 20)):
                if a in (80, 100, 260, 280):
                    continue
                x1, y1 = pol(cx, cy, 94, a)
                x2, y2 = pol(cx, cy, 76, a)
                g.append(line(x1, y1, x2, y2, 'stroke="currentColor" stroke-width="5" opacity="0.55"'))
            g.append(text(cx, cy - 55, "N", size=14, weight="600"))
            g.append(text(cx, cy + 58, "S", size=14, weight="600"))
            g.append(text(cx, cy, "field winding in slots", size=11))
            g.append(text(cx, 275, "small diameter, long rotor, uniform air gap", size=12))
        g.append(text(cx, 296, title, size=13, weight="600"))
    write("em8-rotors", svg(830, 310, *g))


# ---------------- 2. armature reaction: where the armature mmf points when the current peaks ----------------
def _rotor2(cx, cy, deg):
    """A 2-pole salient rotor whose N end points at angle deg (anticlockwise from +x)."""
    out = []
    for end, fill, lab in ((1, ORANGE, "N"), (-1, GRAY, "S")):
        pts = []
        for (u, v) in ((0, -20), (58, -20), (58, -30), (78, -30), (78, 30), (58, 30), (58, 20), (0, 20)):
            u2 = u * end
            a = math.radians(deg)
            x = cx + u2 * math.cos(a) - v * math.sin(a)
            y = cy - (u2 * math.sin(a) + v * math.cos(a))
            pts.append((x, y))
        out.append(fk.polygon(pts, fill=fill, op=0.25))
        lx, ly = pol(cx, cy, 66 * 1, deg if end == 1 else deg + 180)
        out.append(text(lx, ly, lab, size=12, weight="600"))
    return out


def _conductor(x, y, out_of_page):
    g = [fk.circle(x, y, 8, BLUE, fill=BLUE, op=0.15)]
    if out_of_page:
        g.append(fk.dot(x, y, 2.6, BLUE))
    else:
        g.append(fk.cline(x - 5, y - 5, x + 5, y + 5, BLUE, 1.6) + fk.cline(x - 5, y + 5, x + 5, y - 5, BLUE, 1.6))
    return g


def fig_armature_reaction():
    g = []
    cases = [("Unity pf", 180, ["current peaks together with the emf:", "pole centre is at the coil side"],
              "F(armature) at 90° to the field", "cross-magnetising"),
             ("Zero pf lagging", 270, ["current peaks 90° later:", "pole has turned a further quarter"],
              "F(armature) points against the field", "demagnetising"),
             ("Zero pf leading", 90, ["current peaks 90° earlier:", "pole is a quarter turn behind"],
              "F(armature) points along the field", "magnetising")]
    for k, (name, deg, how, rel, kind) in enumerate(cases):
        cx, cy = 150 + k * 290, 165
        g.append(fk.circle(cx, cy, 112, width=1.4))
        g.append(fk.circle(cx, cy, 92, width=1.4))
        g += _rotor2(cx, cy, deg)
        g += _conductor(cx - 100, cy, True)     # phase a, coil side a (current out of page)
        g += _conductor(cx + 100, cy, False)    # coil side a' (current into page)
        g.append(ctext(cx - 100, cy - 20, "a", BLUE, size=12))
        g.append(ctext(cx + 100, cy - 20, "a'", BLUE, size=12))
        fx, fy = pol(cx, cy, 46, deg)
        g.append(vec(cx, cy, fx, fy, color=ORANGE, width=3))
        g.append(vec(cx + 16, cy + 10, cx + 16, cy - 80, color=BLUE, width=3))
        # rotation arrow (anticlockwise) outside the stator, lower right
        a1, a2 = math.radians(-60), math.radians(-25)
        x1, y1 = cx + 124 * math.cos(a1), cy - 124 * math.sin(a1)
        x2, y2 = cx + 124 * math.cos(a2), cy - 124 * math.sin(a2)
        g.append(fk.path(f"M {x1:.1f} {y1:.1f} A 124 124 0 0 0 {x2:.1f} {y2:.1f}", width=1.4))
        g.append(vec(x2 + 3, y2 + 6, x2 + 6, y2 - 2, width=1.4, head=9))
        g.append(text(cx, 22, name, size=14, weight="600"))
        g.append(text(cx, 300, how[0], size=12))
        g.append(text(cx, 316, how[1], size=12))
        g.append(text(cx, 336, rel, size=12))
        g.append(ctext(cx, 358, kind, PURPLE, size=14, italic=False, weight="600"))
    g.append(ctext(20, 392, "orange = field mmf (N pole of the rotor); blue = armature mmf, along the axis of coil a-a'", ORANGE,
                   size=12, anchor="start", italic=False))
    g.append(text(20, 410, "Snapshot at the instant the current in phase a is largest (dot = current out of the page, "
                  "cross = into the page). Rotor turns anticlockwise.", size=12, anchor="start"))
    write("em8-armature-reaction", svg(880, 425, *g))


# ---------------- 2b. armature reaction on a developed (unrolled) air gap ----------------
def fig_ar_waves():
    g = []
    W, x0 = 560, 150
    rows = [("Unity pf", lambda x: -0.6 * math.sin(x), "peak 90° behind the pole centre", "cross-magnetising: one tip up, one tip down"),
            ("Zero pf lagging", lambda x: -0.6 * math.cos(x), "peak right on the pole, opposite sign", "demagnetising: whole pole weaker"),
            ("Zero pf leading", lambda x: 0.6 * math.cos(x), "peak right on the pole, same sign", "magnetising: whole pole stronger")]

    def X(deg):
        return x0 + (deg + 180) / 360 * W
    for k, (name, fa, where, res) in enumerate(rows):
        top = 40 + k * 165
        # rotor surface: pole blocks
        g.append(fk.rbox(X(-60), top, X(60), top + 16, ORANGE, fill=ORANGE, op=0.25))
        g.append(text(X(0), top + 8, "N", size=11, weight="600"))
        g.append(fk.rbox(X(120), top, X(180), top + 16, GRAY, fill=GRAY, op=0.25))
        g.append(fk.rbox(X(-180), top, X(-120), top + 16, GRAY, fill=GRAY, op=0.25))
        g.append(text(X(150), top + 8, "S", size=11, weight="600"))
        g.append(text(X(-150), top + 8, "S", size=11, weight="600"))
        ym = top + 80
        sc = 36
        g.append(fk.cline(X(-180), ym, X(180) + 8, ym, width=1.1))
        g.append(fk.cline(X(0), top + 18, X(0), ym + 50, width=1, dash="3 3"))
        ff = [(X(d), ym - sc * math.cos(math.radians(d))) for d in range(-180, 181, 3)]
        fa_ = [(X(d), ym - sc * fa(math.radians(d))) for d in range(-180, 181, 3)]
        fr = [(X(d), ym - sc * (math.cos(math.radians(d)) + fa(math.radians(d)))) for d in range(-180, 181, 3)]
        g.append(fk.poly(ff, ORANGE, 2, dash="6 4"))
        g.append(fk.poly(fa_, BLUE, 2))
        g.append(fk.poly(fr, PURPLE, 2.8))
        g.append(text(20, top + 50, name, size=13, anchor="start", weight="600"))
        g.append(ctext(20, top + 70, "armature mmf:", BLUE, size=11, anchor="start", italic=False))
        for j, s in enumerate(where.split(", ")):
            g.append(ctext(20, top + 85 + 14 * j, s, BLUE, size=11, anchor="start", italic=False))
        g.append(ctext(X(0), top + 145, res, PURPLE, size=12, italic=False, weight="600"))
        if k == 0:
            g.append(vec(X(70), top - 12, X(130), top - 12, width=1.4, head=7))
            g.append(text(X(66), top - 12, "rotor moves", size=11, anchor="end"))
            g.append(text(X(-45), ym - sc * 1.15 - 10, "trailing tip (stronger)", size=11))
            g.append(text(X(80), ym - 36, "leading tip (weaker)", size=11))
            g.append(fk.cline(X(62), ym - 28, X(45), ym - sc * 0.29 - 2, width=0.9))
    g.append(ctext(x0, 538, "orange dashed = field mmf", ORANGE, size=12, anchor="start", italic=False))
    g.append(ctext(x0 + 190, 538, "blue = armature mmf", BLUE, size=12, anchor="start", italic=False))
    g.append(ctext(x0 + 350, 538, "purple = resultant (air-gap) mmf", PURPLE, size=12, anchor="start", italic=False))
    write("em8-ar-waves", svg(740, 552, *g))


# ---------------- 3. per-phase equivalent circuit ----------------
def fig_equiv():
    g = []
    yt, yb, xs = 95, 275, 90
    g.append(fk.source(xs, 185, 24))
    g.append(fk.cline(xs, 161, xs, yt) + fk.cline(xs, 209, xs, yb))
    g.append(ctext(xs - 32, 185, "Ef", PURPLE, size=14, anchor="end"))
    g.append(text(xs + 32, 178, "set by the", size=11, anchor="start"))
    g.append(text(xs + 32, 192, "field current", size=11, anchor="start"))
    g.append(fk.cline(xs, yt, 150, yt))
    g.append(fk.coil_h(150, 230, yt, 4, RED))
    g.append(ctext(190, yt - 22, "jXa", RED, size=13))
    g.append(ctext(190, yt + 24, "armature reaction", RED, size=11, italic=False))
    g.append(fk.cline(230, yt, 330, yt))
    g.append(fk.dot(280, yt, 4))
    g.append(text(280, yt - 22, "Er (air-gap emf)", size=11))
    g.append(fk.coil_h(330, 410, yt, 4, ORANGE))
    g.append(ctext(370, yt - 22, "jXl", ORANGE, size=13))
    g.append(ctext(370, yt + 24, "leakage", ORANGE, size=11, italic=False))
    g.append(fk.cline(410, yt, 450, yt))
    g.append(fk.resistor_h(450, 530, yt, GREEN))
    g.append(ctext(490, yt - 22, "Ra", GREEN, size=13))
    g.append(fk.cline(530, yt, 720, yt))
    g.append(vec(570, yt, 610, yt, color=BLUE, width=2, head=8))
    g.append(ctext(590, yt - 16, "Ia", BLUE, size=13))
    g.append(circle(650, yt, 4.5))
    g.append(circle(650, yb, 4.5))
    g.append(text(650, yt + 22, "+", size=14))
    g.append(text(650, yb - 20, "−", size=14))
    g.append(text(650, 185, "V", size=15, italic=True))
    g.append(fk.cline(720, yt, 720, 145) + fk.resistor_v(720, 145, 225) + fk.cline(720, 225, 720, yb))
    g.append(text(734, 185, "load", size=12, anchor="start"))
    g.append(fk.cline(xs, yb, 720, yb))
    # bracket for Xs
    g.append(fk.poly([(150, 50), (150, 40), (410, 40), (410, 50)], PURPLE, 1.6))
    g.append(ctext(280, 24, "jXs = j(Xa + Xl): the synchronous reactance", PURPLE, size=13, italic=False, weight="600"))
    g.append(text(400, 312, "Ef = V + Ia·Ra + jIa·Xs   (per phase, generator)", size=13, weight="600"))
    write("em8-equiv", svg(800, 330, *g))


# ---------------- 4. phasor diagrams for three power factors ----------------
def fig_phasor_pf():
    g = []
    V = 1.0
    Xs = 0.55
    cases = [("Lagging pf: E much bigger than V", complex(0.8, -0.6)),
             ("Unity pf: E a little bigger", complex(1.0, 0)),
             ("Leading pf: E can be smaller than V", complex(0.6, 0.8))]
    for k, (title, I) in enumerate(cases):
        ox, oy = 30 + k * 300, 200
        gg, E = phasor_set(ox, oy, 165, V, I, Xs, show_i_scale=0.6)
        g += gg
        g.append(text(ox + 120, 290, title, size=12, weight="600"))
        g.append(text(ox + 120, 310, f"|E| = {abs(E):.2f} × V", size=12))
    write("em8-phasor-pf", svg(900, 325, *g))


# ---------------- 5. OC and SC characteristics ----------------
def fig_occ_scc():
    xs = [i / 100 for i in range(0, 201)]
    occ = [(x, 1.25 * math.tanh(x / 1.0) * 1.0) for x in xs]
    air = [(x, 1.25 * x) for x in xs if 1.25 * x <= 1.6]
    scc = [(x, 0.5 * x) for x in xs]
    xf = 1.0
    e = 1.25 * math.tanh(xf)
    a = plot([occ, scc], dashed=[air], xmax=2.1, ymin=0, ymax=1.7, w=620, h=320, xlabel="field current If", ylabel="", left=50,
             xticks=[(xf, "If")], yticks=[], guides=[((xf, 0), (xf, e)), ((0, e), (xf, e)), ((0, 0.5 * xf), (xf, 0.5 * xf))],
             notes=[(1.98, 1.48, "OCC: E on open circuit", "end"), (1.98, 1.38, "(bends: saturation)", "end"),
                    (1.98, 0.58, "SCC: Isc on short circuit", "end"), (1.98, 0.48, "(straight: no saturation)", "end"),
                    (0.55, 1.5, "air-gap line", "start"), (0.06, e + 0.07, "E", "start"), (0.06, 0.5 * xf + 0.07, "Isc", "start"),
                    (1.05, 0.28, "Zs = E (oc, per phase) / Isc", "start"), (1.05, 0.18, "at the SAME field current", "start")])
    write("em8-occ-scc", svg(670, 330, a))


# ---------------- 6. why N = 120f/P: each pole gives half a cycle ----------------
def fig_pole_pass():
    g = []
    x0, pw = 70, 120
    for i in range(5):
        n = i % 2 == 0
        col = ORANGE if n else GRAY
        g.append(fk.rbox(x0 + i * pw + 2, 96, x0 + (i + 1) * pw - 2, 126, col, fill=col, op=0.25))
        g.append(text(x0 + i * pw + pw / 2, 111, "N" if n else "S", size=13, weight="600"))
    g.append(text(x0 + 2.5 * pw, 142, "rotor poles sweeping past (unrolled view of the rotor surface)", size=12))
    g.append(vec(x0 + 5 * pw - 70, 80, x0 + 5 * pw - 4, 80, width=1.6, head=8))
    g.append(text(x0 + 5 * pw - 76, 80, "poles move", size=12, anchor="end"))
    cxp = x0 + 2.5 * pw
    g.append(fk.circle(cxp, 52, 9, BLUE, fill=BLUE, op=0.15))
    g.append(ctext(cxp + 16, 52, "one stator conductor (fixed)", BLUE, size=12, anchor="start", italic=False))
    g.append(fk.cline(cxp, 62, cxp, 92, BLUE, 1, dash="3 3"))
    ym, amp = 225, 52
    g.append(fk.cline(x0, ym, x0 + 5 * pw + 12, ym, width=1.2))
    g.append(arrow_head(x0 + 5 * pw + 14, ym, "right"))
    g.append(text(x0 + 5 * pw + 18, ym + 16, "time", size=12, anchor="end", italic=True))
    pts = [(x0 + t, ym - amp * math.sin(math.pi * t / pw)) for t in range(0, 5 * pw + 1, 3)]
    g.append(fk.poly(pts, PURPLE, 2.4))
    g.append(ctext(x0 - 8, ym - amp, "e", PURPLE, size=13, anchor="end"))
    for i in range(5):
        g.append(fk.cline(x0 + i * pw, 160, x0 + i * pw, ym + 62, width=0.8, dash="3 3"))
    g.append(text(x0 + pw / 2, ym - amp - 14, "N passes: + half", size=11))
    g.append(text(x0 + 1.5 * pw, ym + amp + 14, "S passes: − half", size=11))
    # bracket for one cycle
    yb = ym + amp + 34
    g.append(fk.cline(x0 + 2 * pw, yb, x0 + 4 * pw, yb, GREEN, 1.6))
    g.append(fk.cline(x0 + 2 * pw, yb - 6, x0 + 2 * pw, yb + 6, GREEN, 1.6))
    g.append(fk.cline(x0 + 4 * pw, yb - 6, x0 + 4 * pw, yb + 6, GREEN, 1.6))
    g.append(ctext(x0 + 3 * pw, yb + 16, "one N + one S (one pair of poles) = one full cycle", GREEN, size=12, italic=False))
    write("em8-pole-pass", svg(720, 345, *g))


# ---------------- 7. the generator phasor diagram built step by step ----------------
def fig_phasor_steps():
    g = []
    V, I, Ra, Xs = 1.0, 0.75, 0.10, 0.62
    phi = math.acos(0.8)
    Iz = I * complex(math.cos(-phi), math.sin(-phi))
    # (a) V as the reference
    ox, oy, sc = 40, 210, 230

    def P(z):
        return ox + sc * z.real, oy - sc * z.imag
    A = V
    B = A + Iz * Ra
    C = B + 1j * Xs * Iz
    g.append(vec(*P(0), *P(A), width=2.4))
    g.append(text(P(A)[0] - 30, P(A)[1] + 14, "① V", size=13))
    g.append(vec(*P(0), *P(Iz * 0.75), color=BLUE))
    g.append(ctext(P(Iz * 0.75)[0] + 6, P(Iz * 0.75)[1] + 10, "② I (lags V by φ)", BLUE, size=12, anchor="start"))
    g.append(vec(*P(A), *P(B), color=GREEN, head=7))
    g.append(ctext(P(B)[0] + 6, P(B)[1] + 8, "③ I·Ra (along I)", GREEN, size=12, anchor="start"))
    g.append(vec(*P(B), *P(C), color=RED))
    mx, my = P((B + C) / 2)
    g.append(ctext(mx + 8, my + 6, "④ jI·Xs", RED, size=12, anchor="start"))
    g.append(ctext(mx + 8, my + 22, "(90° ahead of I)", RED, size=11, anchor="start", italic=False))
    g.append(vec(*P(0), *P(C), color=PURPLE, width=2.6))
    g.append(ctext(P(C)[0] - 8, P(C)[1] - 10, "⑤ E", PURPLE, size=14, anchor="end"))
    d = math.atan2(C.imag, C.real)
    g.append(fk.path(f"M {ox + 70:.1f} {oy:.1f} A 70 70 0 0 0 {ox + 70 * math.cos(d):.1f} {oy - 70 * math.sin(d):.1f}", PURPLE, 1.2))
    g.append(ctext(ox + 78, oy - 18, "δ", PURPLE, size=13, anchor="start"))
    g.append(fk.path(f"M {ox + 52:.1f} {oy:.1f} A 52 52 0 0 1 {ox + 52 * math.cos(phi):.1f} {oy + 52 * math.sin(phi):.1f}", BLUE, 1.2))
    g.append(ctext(ox + 58, oy + 18, "φ", BLUE, size=13, anchor="start"))
    g.append(text(220, 345, "(a) Built from V: add the drops at the tip of V", size=13, weight="600"))
    # (b) the same diagram turned so that I is horizontal
    ox, oy, sc = 500, 290, 190
    Vb = V * complex(math.cos(phi), math.sin(phi))
    Ib = complex(I, 0)
    Bb = Vb + Ib * Ra
    Cb = Bb + 1j * Xs * Ib

    def Q(z):
        return ox + sc * z.real, oy - sc * z.imag
    g.append(vec(*Q(0), *Q(Ib * 0.75), color=BLUE))
    g.append(ctext(Q(Ib * 0.75)[0] - 20, Q(Ib * 0.75)[1] - 12, "I", BLUE, size=13))
    g.append(vec(*Q(0), *Q(Vb), width=2.4))
    g.append(text(Q(Vb)[0] - 16, Q(Vb)[1] + 2, "V", size=13, italic=True, anchor="end"))
    g.append(vec(*Q(Vb), *Q(Bb), color=GREEN, head=7))
    g.append(vec(*Q(Bb), *Q(Cb), color=RED))
    g.append(ctext(Q(Bb)[0] + 8, Q((Bb + Cb) / 2)[1], "I·Xs", RED, size=12, anchor="start"))
    g.append(ctext(Q(Vb)[0] - 4, Q(Vb)[1] - 14, "I·Ra", GREEN, size=11, anchor="start"))
    g.append(vec(*Q(0), *Q(Cb), color=PURPLE, width=2.6))
    g.append(ctext(Q(Cb)[0] - 8, Q(Cb)[1] - 8, "E", PURPLE, size=14, anchor="end"))
    # right triangle
    g.append(fk.cline(*Q(0), *Q(complex(Cb.real, 0)), dash="5 4", width=1.2))
    g.append(fk.cline(*Q(complex(Cb.real, 0)), *Q(Cb), dash="5 4", width=1.2))
    g.append(text(Q(Cb.real / 2)[0], oy + 20, "along I:  V cos φ + I·Ra", size=12))
    g.append(text(Q(Cb.real)[0] + 10, Q(complex(Cb.real, Cb.imag * 0.3))[1] - 8, "across I:", size=12, anchor="start"))
    g.append(text(Q(Cb.real)[0] + 10, Q(complex(Cb.real, Cb.imag * 0.3))[1] + 8, "V sin φ + I·Xs", size=12, anchor="start"))
    g.append(fk.path(f"M {ox + 46:.1f} {oy:.1f} A 46 46 0 0 0 {ox + 46 * math.cos(phi):.1f} {oy - 46 * math.sin(phi):.1f}", CC, 1.2))
    g.append(text(ox + 54, oy - 14, "φ", size=13, anchor="start", italic=True))
    g.append(text(660, 345, "(b) The same arrows, turned so that I lies flat", size=13, weight="600"))
    write("em8-phasor-steps", svg(860, 360, *g))


# ---------------- 8. terminal voltage against load current (external characteristic) ----------------
def fig_load_char():
    Xs = 0.8

    def vt(i, s):
        a = i * Xs * 0.8
        return math.sqrt(max(1 - (a * a if s != 0 else (i * Xs) ** 2), 0)) - s * i * Xs * 0.6 if s != 0 else math.sqrt(1 - (i * Xs) ** 2)
    xs = [k / 100 for k in range(0, 101)]
    lag = [(x, vt(x, 1)) for x in xs]
    uni = [(x, vt(x, 0)) for x in xs]
    lead = [(x, vt(x, -1)) for x in xs]
    a = plot([lag, uni, lead], xmax=1.15, ymin=0, ymax=1.45, w=620, h=330, xlabel="load current I", ylabel="terminal voltage V",
             left=56, xticks=[(1.0, "rated I")], yticks=[(1.0, "E")], guides=[((0, 1.0), (1.12, 1.0))],
             notes=[(1.02, vt(1, -1) + 0.02, "leading pf: V rises", "start"), (1.02, vt(1, 0) - 0.02, "unity pf: V falls less", "start"),
                    (1.02, vt(1, 1) - 0.02, "lagging pf: V falls a lot", "start"),
                    (0.05, 1.3, "field current and speed held fixed, so E stays the same", "start")])
    write("em8-load-char", svg(790, 340, a))


# ---------------- 9. why the SCC is straight: the short-circuit phasors and mmfs ----------------
def fig_sc_phasor():
    g = []
    ox, oy = 70, 250
    g.append(vec(ox, oy, ox + 170, oy, color=BLUE))
    g.append(ctext(ox + 172, oy + 16, "Isc", BLUE, size=13, anchor="end"))
    g.append(vec(ox + 40, oy, ox + 40, oy - 32, color=RED, head=7))
    g.append(ctext(ox + 48, oy - 22, "Er = Isc·Xl (small)", RED, size=12, anchor="start"))
    g.append(vec(ox, oy, ox, oy - 200, color=PURPLE, width=2.6))
    g.append(ctext(ox + 8, oy - 196, "Ef = Isc·Xs", PURPLE, size=13, anchor="start"))
    g.append(ctext(ox + 8, oy - 178, "(Isc lags Ef by 90°)", PURPLE, size=11, anchor="start", italic=False))
    g.append(text(ox + 8, oy - 120, "V = 0 at the shorted terminals,", size=11, anchor="start"))
    g.append(text(ox + 8, oy - 105, "so the whole emf is used up", size=11, anchor="start"))
    g.append(text(ox + 8, oy - 90, "inside the machine", size=11, anchor="start"))
    g.append(text(150, 290, "(a) Emfs on short circuit", size=13, weight="600"))
    # (b) mmfs
    ox = 470
    g.append(vec(ox, oy, ox, oy - 200, color=ORANGE, width=3))
    g.append(ctext(ox - 8, oy - 190, "F(field)", ORANGE, size=12, anchor="end", italic=False))
    g.append(vec(ox + 26, oy - 200, ox + 26, oy - 30, color=BLUE, width=3))
    g.append(ctext(ox + 34, oy - 120, "F(armature): almost equal and opposite", BLUE, size=12, anchor="start", italic=False))
    g.append(ctext(ox + 34, oy - 104, "(strongly demagnetising)", BLUE, size=11, anchor="start", italic=False))
    g.append(vec(ox + 60, oy, ox + 60, oy - 30, color=PURPLE, width=3, head=8))
    g.append(ctext(ox + 70, oy - 14, "resultant: small", PURPLE, size=12, anchor="start", italic=False))
    g.append(text(ox + 130, oy + 40, "(b) Mmfs: little is left to make air-gap flux, so the iron never saturates", size=13, weight="600"))
    write("em8-sc-phasor", svg(900, 300, *g))


# ---------------- 10. the MMF method: adding the two field currents ----------------
def fig_mmf_method():
    g = []
    ox, oy, sc = 300, 300, 2.6
    phi = math.acos(0.8)
    g.append(vec(ox, oy, ox + 200, oy, width=2.4))
    g.append(text(ox + 204, oy + 14, "V", size=13, italic=True, anchor="start"))
    g.append(vec(ox, oy, ox + 80 * math.cos(phi), oy + 80 * math.sin(phi), color=BLUE))
    g.append(ctext(ox + 80 * math.cos(phi) + 8, oy + 80 * math.sin(phi) + 4, "I (lags V by φ)", BLUE, size=12, anchor="start"))
    Fo, Far = 60, 40
    tx, ty = ox, oy - sc * Fo
    g.append(vec(ox, oy, tx, ty, color=ORANGE, width=3))
    g.append(ctext(ox + 8, oy - sc * Fo / 2, "Fo = 60 A", ORANGE, size=13, anchor="start", italic=False))
    g.append(ctext(ox + 8, oy - sc * Fo / 2 + 16, "(90° ahead of V)", ORANGE, size=11, anchor="start", italic=False))
    ex, ey = tx - sc * Far * math.cos(phi), ty - sc * Far * math.sin(phi)
    g.append(vec(tx, ty, ex, ey, color=TEAL, width=3))
    g.append(ctext(ex + 2, ey - 14, "Far = 40 A (opposite to I)", TEAL, size=13, anchor="start", italic=False))
    g.append(vec(ox, oy, ex, ey, color=PURPLE, width=3))
    g.append(ctext((ox + ex) / 2 - 12, (oy + ey) / 2, "Fr = 89.9 A", PURPLE, size=13, anchor="end", italic=False))
    # dashed extension of I backwards to show 'opposite to I'
    g.append(fk.cline(tx, ty, tx + 60 * math.cos(phi), ty + 60 * math.sin(phi), BLUE, 1, dash="4 3"))
    g.append(ctext(tx + 64 * math.cos(phi) + 4, ty + 64 * math.sin(phi), "direction of I", BLUE, size=11, anchor="start", italic=False))
    g.append(text(330, 392, "0.8 pf lagging: Fr² = Fo² + Far² + 2·Fo·Far·sin φ", size=13, weight="600"))
    write("em8-mmf-method", svg(640, 405, *g))


# ---------------- 11. Potier triangle on the OCC and ZPF curve ----------------
def fig_potier():
    k, a = 1.45, 70.0
    X_l, Fa = 0.22, 33.0

    def occ(f):
        return k * math.tanh(f / a)

    def finv(e):
        return a * math.atanh(e / k)
    occ_pts = [(f, occ(f)) for f in range(0, 141, 2)]
    air = [(f, k * f / a) for f in range(0, 72, 2)]
    zpf = []
    e = X_l
    while e < occ(140 - Fa):
        zpf.append((finv(e) + Fa, e - X_l))
        e += 0.01
    OA = finv(X_l) + Fa
    eR = 1.0 + X_l
    fR = finv(eR)
    P = (fR + Fa, 1.0)
    Q = (fR + Fa - OA, 1.0)
    R = (fR, eR)
    S = (fR, 1.0)
    out = plot([occ_pts], dashed=[air], xmax=140, ymin=0, ymax=1.5, w=720, h=400, xlabel="field current If", ylabel="V",
               left=50, xticks=[(OA, "A")], yticks=[(1.0, "rated V")], guides=[((0, 1.0), Q)],
               notes=[(135, 1.42, "OCC", "end"), (52, 1.2, "air-gap line", "end"), (138, 0.76, "ZPF curve", "end"),
                      (138, 0.68, "(rated current, zero pf lag)", "end")])
    # draw zpf curve and triangle with the same mapping as plot()
    Lm, Rm, Tm, Bm = 50, 26 + 7.5 * len("field current If"), 18, 26
    pw, ph = 720 - Lm - Rm, 400 - Tm - Bm

    def X(x):
        return Lm + x / 140 * pw

    def Y(y):
        return Tm + (1.5 - y) / 1.5 * ph
    g = [out, fk.poly([(X(x), Y(y)) for x, y in zpf], RED, 2.2)]
    g.append(fk.polygon([(X(Q[0]), Y(Q[1])), (X(R[0]), Y(R[1])), (X(P[0]), Y(P[1]))], PURPLE, fill=PURPLE, op=0.15, width=1.8))
    g.append(fk.cline(X(R[0]), Y(R[1]), X(S[0]), Y(S[1]), GREEN, 2))
    g.append(fk.cline(X(S[0]), Y(S[1]), X(P[0]), Y(P[1]), BLUE, 2.4))
    for (pt, lab, dx, dy) in ((P, "P", 8, 12), (Q, "Q", -6, 14), (R, "R", -10, -10), (S, "S", 0, 14)):
        g.append(fk.dot(X(pt[0]), Y(pt[1]), 3.2))
        g.append(text(X(pt[0]) + dx, Y(pt[1]) + dy, lab, size=12, weight="600"))
    g.append(fk.dot(X(OA), Y(0), 3.2))
    g.append(ctext(X(R[0]) + 8, Y((R[1] + S[1]) / 2) + 4, "RS = I·Xl", GREEN, size=12, anchor="start", italic=False))
    g.append(ctext(X((S[0] + P[0]) / 2), Y(1.0) + 30, "SP = Fa (armature reaction)", BLUE, size=12, italic=False))
    steps = ["How to draw it:", "1. A = field for rated current on short circuit", "2. P = rated voltage on the ZPF curve",
             "3. go left from P by QP = OA", "4. from Q, draw QR parallel to the air-gap line", "5. drop RS straight down onto QP"]
    for j, st in enumerate(steps):
        g.append(text(X(140), Y(0.47) + 16 * j, st, size=11, anchor="end", weight="600" if j == 0 else None))
    write("em8-potier", svg(720, 400, *g))


# ---------------- 12. two-reaction phasor diagram (salient pole generator, lagging pf) ----------------
def fig_two_reaction():
    g = []
    Xd, Xq, V = 1.1, 0.7, 1.0
    phi = math.acos(0.8)
    I = complex(0.8, -0.6)
    Ep = V + 1j * Xq * I
    d = math.atan2(Ep.imag, Ep.real)
    u = complex(math.cos(d), math.sin(d))           # unit along E (q-axis)
    Iq = (I.real * u.real + I.imag * u.imag) * u
    Id = I - Iq
    B = V + 1j * Xq * Iq
    E = B + 1j * Xd * Id
    ox, oy, sc = 60, 195, 165

    def P(z):
        return ox + sc * z.real, oy - sc * z.imag
    # q-axis line
    g.append(fk.cline(*P(0), *P(u * 2.05), GRAY, 1.2, dash="6 4"))
    g.append(ctext(*P(u * 2.07), "q-axis (E lies here)", GRAY, size=12, anchor="start", italic=False))
    g.append(vec(*P(0), *P(V), width=2.4))
    g.append(text(P(V)[0] - 8, P(V)[1] + 14, "V", size=13, italic=True))
    g.append(vec(*P(0), *P(I), color=BLUE))
    g.append(ctext(P(I)[0] + 6, P(I)[1] + 6, "I", BLUE, size=13, anchor="start"))
    g.append(vec(*P(0), *P(Iq), color=BLUE, dash=True, width=1.6, head=7))
    g.append(ctext(P(Iq)[0] - 6, P(Iq)[1] - 14, "Iq", BLUE, size=12, anchor="end"))
    g.append(vec(*P(Iq), *P(I), color=BLUE, dash=True, width=1.6, head=7))
    g.append(ctext(*P((Iq + I) / 2 + complex(0.03, 0)), "Id", BLUE, size=12, anchor="start"))
    g.append(vec(*P(V), *P(B), color=RED))
    g.append(ctext(P((V + B) / 2)[0] + 8, P((V + B) / 2)[1], "jXq·Iq", RED, size=12, anchor="start"))
    g.append(vec(*P(0), *P(E), color=PURPLE, width=2.6))
    g.append(vec(*P(B), *P(E), color=ORANGE, width=3.4))
    mx, my = P((B + E) / 2)
    g.append(ctext(mx - 20 * math.sin(d), my - 20 * math.cos(d), "jXd·Id (along E)", ORANGE, size=12, anchor="end"))
    g.append(fk.cline(*P(V), *P(Ep), RED, 1.2, dash="3 3"))
    g.append(fk.dot(*P(Ep), 3))
    g.append(ctext(P(Ep)[0] + 6, P(Ep)[1] + 14, "E'", RED, size=12, anchor="start"))
    g.append(ctext(P(E)[0] - 8, P(E)[1] - 8, "E", PURPLE, size=14, anchor="end"))
    g.append(fk.path(f"M {ox + 55:.1f} {oy:.1f} A 55 55 0 0 0 {ox + 55 * math.cos(d):.1f} {oy - 55 * math.sin(d):.1f}", PURPLE, 1.2))
    g.append(ctext(ox + 60, oy - 10, "δ", PURPLE, size=13, anchor="start"))
    g.append(text(400, 170, "Step 1: V + jXq·I gives E' (red dotted), on the q-axis.", size=12, anchor="start"))
    g.append(text(400, 188, "Step 2: split I into Iq (along E) and Id (across E).", size=12, anchor="start"))
    g.append(text(400, 206, "Step 3: E = V + jXq·Iq + jXd·Id.", size=12, anchor="start"))
    write("em8-two-reaction", svg(760, 320, *g))


# ---------------- 13. slip test oscillograms ----------------
def fig_slip_test():
    g = []
    W = 600
    x0 = 150
    n = 900
    for row, (name, mid, sw, col, sign) in enumerate((("terminal voltage", 1.0, 0.06, CC, 1), ("armature current", 0.8, 0.3, BLUE, -1))):
        ym = 80 + row * 160
        amp = 50
        env = [1 + sign * sw * math.cos(4 * math.pi * t / n) for t in range(n + 1)]
        pts = [(x0 + W * t / n, ym - amp * (mid if row else 1) * env[t] * math.sin(2 * math.pi * 26 * t / n) * (0.9 if row == 0 else 1.1))
               for t in range(n + 1)]
        g.append(fk.poly(pts, col, 0.9))
        top = [(x0 + W * t / n, ym - amp * (mid if row else 1) * env[t] * (0.9 if row == 0 else 1.1)) for t in range(0, n + 1, 6)]
        g.append(fk.poly(top, RED if row == 0 else PURPLE, 1.8, dash="5 3"))
        g.append(ctext(20, ym, name, col, size=12, anchor="start", italic=False))
    for t, lab, lab2 in ((0, "d-axis lined up", "V max, I min"), (n / 4, "q-axis lined up", "V min, I max"), (n / 2, "d-axis again", "V max, I min")):
        x = x0 + W * t / n
        g.append(fk.cline(x, 20, x, 300, GRAY, 1, dash="4 3"))
        g.append(text(x + 4, 312, lab, size=11, anchor="start" if t == 0 else "middle"))
        g.append(text(x + 4, 327, lab2, size=11, anchor="start" if t == 0 else "middle"))
    g.append(text(x0 + W / 2 - 120, 352, "Xd = Vmax / Imin", size=13, weight="600"))
    g.append(text(x0 + W / 2 + 120, 352, "Xq = Vmin / Imax", size=13, weight="600"))
    write("em8-slip-test", svg(780, 365, *g))

FIGS = {
    "em8-rotors": fig_rotors,
    "em8-armature-reaction": fig_armature_reaction,
    "em8-equiv": fig_equiv,
    "em8-phasor-pf": fig_phasor_pf,
    "em8-occ-scc": fig_occ_scc,
    "em8-ar-waves": fig_ar_waves,
    "em8-pole-pass": fig_pole_pass,
    "em8-phasor-steps": fig_phasor_steps,
    "em8-load-char": fig_load_char,
    "em8-sc-phasor": fig_sc_phasor,
    "em8-mmf-method": fig_mmf_method,
    "em8-potier": fig_potier,
    "em8-two-reaction": fig_two_reaction,
    "em8-slip-test": fig_slip_test,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
