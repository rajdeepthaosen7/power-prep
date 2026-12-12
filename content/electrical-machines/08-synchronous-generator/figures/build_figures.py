"""Concept figures for Electrical Machines Ch 8 (synchronous generators).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode)."""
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


# ---------------- 2. armature reaction vs power factor ----------------
def fig_armature_reaction():
    g = []
    cases = [("Unity pf", 0, "cross-magnetising", "field is twisted, small drop"),
             ("Zero pf lagging", 90, "demagnetising", "opposes the field, large drop"),
             ("Zero pf leading", -90, "magnetising", "aids the field, voltage rises")]
    for k, (name, lag, kind, eff) in enumerate(cases):
        cx, cy = 140 + k * 280, 150
        g.append(vec(cx, cy, cx, cy - 95, color=ORANGE, width=3))
        g.append(ctext(cx + 8, cy - 100, "F(field)", ORANGE, size=12, anchor="start", italic=False))
        ang = -lag  # armature mmf direction relative to the horizontal (cross) position
        # unity pf: armature mmf at 90 deg to field (horizontal); lag: points down; lead: up
        if lag == 0:
            ex, ey = cx + 80, cy
        elif lag == 90:
            ex, ey = cx, cy + 60
        else:
            ex, ey = cx + 30, cy - 70
        sx = cx + 30 if lag == -90 else cx
        g.append(vec(sx, cy, ex, ey, color=BLUE, width=3))
        g.append(ctext(ex + 8, ey - (8 if lag == 90 else 0), "F(armature)", BLUE, size=12, anchor="start", italic=False))
        g.append(text(cx, 248, name, size=13, weight="600"))
        g.append(ctext(cx, 268, kind, PURPLE, size=13, italic=False, weight="600"))
        g.append(text(cx, 288, eff, size=12))
    write("em8-armature-reaction", svg(840, 300, *g))


# ---------------- 3. per-phase equivalent circuit ----------------
def fig_equiv():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=13)
    d += (src := elm.SourceSin().up().label("E\n(set by field\ncurrent)", loc="bottom"))
    d += elm.Inductor2(loops=2).right().label("jXs = j(Xa + Xl)")
    d += elm.Resistor().right().label("Ra")
    d += elm.Line().right().length(0.8)
    d += (t := elm.Dot(open=True).label("V", loc="right"))
    d += elm.Line().right().length(0.8)
    d += elm.Resistor().down().label("load", loc="bottom")
    d += elm.Line().left().tox(src.start)
    d += elm.Dot(open=True).at((t.center[0], src.start[1]))
    write("em8-equiv", drawing_svg(d))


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


FIGS = {
    "em8-rotors": fig_rotors,
    "em8-armature-reaction": fig_armature_reaction,
    "em8-equiv": fig_equiv,
    "em8-phasor-pf": fig_phasor_pf,
    "em8-occ-scc": fig_occ_scc,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
