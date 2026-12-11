"""Concept figures for Electrical Machines Ch 9 (synchronous machines on the grid).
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
             notes=[(dmax + 4, 1.36, f"peak below 90° (here {dmax}°)", "start"), (150, -0.38, "reluctance term, peak at 45°", "end"),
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
             notes=[(0.35, 1.3, "UNDER-EXCITED", "start"), (0.35, 1.2, "motor: lagging pf", "start"),
                    (1.3, 1.3, "OVER-EXCITED", "start"), (1.3, 1.2, "motor: leading pf", "start"),
                    (1.06, 1.02, "unity-pf line (lowest points)", "start"),
                    (0.95, 0.13, "light load", "start"), (1.0, 0.43, "half load", "start"), (1.05, 0.73, "full load", "start")])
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


FIGS = {
    "em9-power-angle": fig_power_angle,
    "em9-gen-motor": fig_gen_motor,
    "em9-excitation-locus": fig_excitation_locus,
    "em9-v-curves": fig_v_curves,
    "em9-hunting": fig_hunting,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
