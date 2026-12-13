"""Concept figures for Control Systems Ch 2 (time response).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
"""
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




def fig_poles():
    o = []
    ox, oy = 300, 160
    o.append(f'<rect x="30" y="15" width="{ox - 30}" height="300" fill="{GREEN}" fill-opacity="0.07" stroke="none"/>')
    o.append(f'<rect x="{ox}" y="15" width="{590 - ox}" height="300" fill="{RED}" fill-opacity="0.07" stroke="none"/>')
    o.append(vec(30, oy, 590, oy, "currentColor", 1.2, head=7)); o.append(vec(ox, 315, ox, 15, "currentColor", 1.2, head=7))
    o.append(ctext(596, oy, "σ", "currentColor", 13, anchor="start")); o.append(ctext(ox + 8, 22, "jω", "currentColor", 13, anchor="start"))
    o.append(ctext(150, 305, "left half: stable", GREEN, 12, italic=False)); o.append(ctext(450, 305, "right half: unstable", RED, 12, italic=False))
    def cross(px, py):
        o.append(line(px - 6, py - 6, px + 6, py + 6, 'stroke="currentColor" stroke-width="2"')); o.append(line(px - 6, py + 6, px + 6, py - 6, 'stroke="currentColor" stroke-width="2"'))
    def x(px, py, lab, mini, lx=None, ly=None, anchor="middle"):
        cross(px, py)
        o.append(ctext(px if lx is None else lx, py + 22 if ly is None else ly, lab, "currentColor", 11, italic=False, anchor=anchor))
        pts = " ".join(f"{px - 22 + t * 44:.1f},{py - 30 - 16 * mini(t):.1f}" for t in [k / 40 for k in range(41)])
        o.append(f'<polyline points="{pts}" stroke="{BLUE}" fill="none" stroke-width="1.6"/>')
    x(80, oy, "fast decay", lambda t: math.exp(-6 * t))
    x(240, oy, "slow decay", lambda t: math.exp(-1.5 * t))
    x(150, 85, "decaying wave", lambda t: math.exp(-2.5 * t) * math.cos(14 * t), ly=108)
    cross(150, 235)
    x(ox, 85, "steady wave", lambda t: 0.8 * math.cos(14 * t), lx=ox + 12, ly=108, anchor="start")
    cross(ox, 235)
    x(450, oy, "grows", lambda t: 0.25 * math.exp(1.6 * t) - 0.25)
    o.append(ctext(150, 258, "(complex poles come in pairs)", "currentColor", 10, italic=False))
    write("ct2-poles", svg(620, 320, "\n".join(o)))


def fig_first():
    ts = [i * 0.05 for i in range(101)]
    a = plot([[(t, 1 - math.exp(-t)) for t in ts], [(t, t) for t in ts if t <= 1.0]], xmax=5.1, ymin=0, ymax=1.15, w=620, h=280,
             xlabel="t", ylabel="c(t)", left=55, xticks=[(1, "τ"), (2, "2τ"), (3, "3τ"), (4, "4τ")], yticks=[(0.632, "0.632"), (1.0, "1")],
             guides=[((1, 0), (1, 0.632)), ((0, 0.632), (1, 0.632)), ((4, 0), (4, 0.98))],
             notes=[(1.15, 0.5, "at t = τ the output reaches 63.2 %", "start"), (0.3, 1.08, "initial slope 1/τ: would finish at τ", "start"),
                    (4.05, 0.85, "settled (2 %) at 4τ", "start")])
    write("ct2-first", svg(670, 290, a))


def fig_second():
    z, wn = 0.4, 1.0
    wd = wn * math.sqrt(1 - z * z); ph = math.acos(z)
    ts = [i * 0.12 for i in range(101)]
    c = [(t, 1 - math.exp(-z * wn * t) / math.sqrt(1 - z * z) * math.sin(wd * t + ph)) for t in ts]
    tp = math.pi / wd; mp = math.exp(-z * math.pi / math.sqrt(1 - z * z)); ts2 = 4 / (z * wn)
    a = plot([c], xmax=12.3, ymin=0, ymax=1.45, w=640, h=300, xlabel="t", ylabel="c(t)", left=55,
             xticks=[(tp, "tp"), (ts2, "ts")], yticks=[(1, "1"), (1 + mp, "1 + Mp")],
             guides=[((tp, 0), (tp, 1 + mp)), ((0, 1 + mp), (tp, 1 + mp)), ((0, 1.02), (12, 1.02)), ((0, 0.98), (12, 0.98)), ((ts2, 0), (ts2, 0.98))],
             notes=[(tp + 0.3, 1.36, "peak overshoot Mp = e^(−πζ/√(1−ζ²))", "start"), (3.6, 0.72, "tp = π/ωd", "start"),
                    (7.2, 1.12, "ts ≈ 4/(ζωn) for a 2 % band", "start")])
    write("ct2-second", svg(690, 310, a))


def fig_zeta():
    ts = [i * 0.12 for i in range(101)]
    def resp(z):
        if z < 1:
            wd = math.sqrt(1 - z * z)
            return [(t, 1 - math.exp(-z * t) / wd * math.sin(wd * t + math.acos(z))) for t in ts]
        if z == 1:
            return [(t, 1 - math.exp(-t) * (1 + t)) for t in ts]
        r1 = -z + math.sqrt(z * z - 1); r2 = -z - math.sqrt(z * z - 1)
        return [(t, 1 + (r2 * math.exp(r1 * t) - r1 * math.exp(r2 * t)) / (r1 - r2)) for t in ts]
    cols = [PURPLE, RED, GREEN, BLUE]
    a = plot([resp(0.0), resp(0.3), resp(1.0), resp(2.0)], xmax=12.3, ymin=0, ymax=2.9, w=640, h=320, xlabel="t", ylabel="c(t)", left=55,
             yticks=[(1, "1"), (2, "2")])
    parts = a.split('stroke="currentColor" stroke-width="2.0" stroke-linejoin')
    a = parts[0] + "".join(f'stroke="{cols[i]}" stroke-width="2.0" stroke-linejoin' + p for i, p in enumerate(parts[1:]))
    labs = ["ζ = 0: never settles", "ζ = 0.3: overshoots, then settles", "ζ = 1: fastest with no overshoot", "ζ = 2: slow and sluggish"]
    for i, lab in enumerate(labs):
        y = 34 + i * 18
        a += f'<line x1="330" y1="{y}" x2="356" y2="{y}" stroke="{cols[i]}" stroke-width="2.5"/>'
        a += ctext(364, y, lab, "currentColor", 12, italic=False, anchor="start")
    write("ct2-zeta", svg(690, 330, a))



# ======================================================================
# New concept figures (2026-12 rewrite). They use figkit / bdkit helpers.
# ======================================================================
import figkit as fk  # noqa: E402
from bdkit import Diagram  # noqa: E402

CC = "currentColor"
GRAY = fk.GRAY
TEAL = fk.TEAL


def lsim(num, den, rfun, T, n=3000):
    """Output of num/den (polynomials in s, highest power first, num of lower degree) for input r(t).
    Controllable canonical form + RK4. Returns [(t, y)]."""
    a0 = float(den[0])
    den = [d / a0 for d in den]
    num = [x / a0 for x in num]
    N = len(den) - 1
    a = den[1:]
    b = ([0.0] * (N - len(num)) + list(num))[::-1]

    def f(x, u):
        return x[1:] + [u - sum(a[N - 1 - i] * x[i] for i in range(N))]

    x = [0.0] * N
    h = T / n
    out = []
    for k in range(n + 1):
        t = k * h
        out.append((t, sum(b[i] * x[i] for i in range(N))))
        k1 = f(x, rfun(t))
        k2 = f([x[i] + h / 2 * k1[i] for i in range(N)], rfun(t + h / 2))
        k3 = f([x[i] + h / 2 * k2[i] for i in range(N)], rfun(t + h / 2))
        k4 = f([x[i] + h * k3[i] for i in range(N)], rfun(t + h))
        x = [x[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(N)]
    return out


def step_u(t):
    return 1.0


def ax(ox, oy, w, h, xmin, xmax, ymin, ymax, xl="t", yl="", size=12):
    """Plain axes. Returns (X, Y, parts). (ox, oy) = top-left of the plotting box."""
    def X(x):
        return ox + (x - xmin) / (xmax - xmin) * w

    def Y(y):
        return oy + (ymax - y) / (ymax - ymin) * h
    y0 = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    x0 = X(0) if xmin <= 0 <= xmax else X(xmin)
    parts = [fk.cline(X(xmin), y0, X(xmax) + 8, y0, CC, 1.1), arrow_head(X(xmax) + 10, y0, "right"),
             fk.cline(x0, Y(ymin), x0, Y(ymax) - 6, CC, 1.1), arrow_head(x0, Y(ymax) - 8, "up")]
    if xl:
        parts.append(fk.note(X(xmax) + 13, y0, xl, size, anchor="start", italic=True))
    if yl:
        parts.append(fk.note(x0 + 6, Y(ymax) - 6, yl, size, anchor="start", italic=True))
    return X, Y, parts


def fcurve(f, a, b, X, Y, color=BLUE, width=2.2, dash=None, n=240, clip=None):
    pts = []
    for k in range(n + 1):
        t = a + (b - a) * k / n
        v = f(t)
        if clip is not None:
            v = max(clip[0], min(clip[1], v))
        pts.append((X(t), Y(v)))
    return fk.poly(pts, color, width, dash)


def dcurve(data, X, Y, color=BLUE, width=2.2, dash=None, clip=None):
    pts = []
    for t, v in data:
        if clip is not None:
            v = max(clip[0], min(clip[1], v))
        pts.append((X(t), Y(v)))
    return fk.poly(pts, color, width, dash)


def cross(x, y, color=CC, s=5.5, w=2.4):
    return (fk.cline(x - s, y - s, x + s, y + s, color, w) + fk.cline(x - s, y + s, x + s, y - s, color, w))


def zero_mark(x, y, color=CC, r=5.5):
    return fk.circle(x, y, r, color, width=2.2)


def splane(cx, cy, left, right, half, k, poles=(), zeros=(), color=BLUE, size=12):
    """s-plane axes with the origin at (cx, cy); 'left', 'right', 'half' in s units; k = px per unit."""
    p = [fk.cline(cx - left * k, cy, cx + right * k + 6, cy, CC, 1.1), arrow_head(cx + right * k + 8, cy, "right"),
         fk.cline(cx, cy + half * k, cx, cy - half * k - 6, CC, 1.1), arrow_head(cx, cy - half * k - 8, "up"),
         fk.note(cx + right * k + 10, cy - 9, "σ", size, anchor="start", italic=True),
         fk.note(cx + 6, cy - half * k - 6, "jω", size, anchor="start", italic=True)]
    for re, im in poles:
        p.append(cross(cx + re * k, cy - im * k, color))
    for re, im in zeros:
        p.append(zero_mark(cx + re * k, cy - im * k, color))
    return "\n".join(p)


def legend(x, y, items, gap=18, size=12):
    out = []
    for i, (col, lab, dash) in enumerate(items):
        yy = y + i * gap
        out.append(fk.cline(x, yy, x + 26, yy, col, 2.6, dash))
        out.append(fk.note(x + 34, yy, lab, size, anchor="start"))
    return "\n".join(out)


def dbl_arrow(x1, y1, x2, y2, color=CC, width=1.5):
    return fk.vec(x1, y1, x2, y2, color, width, head=7) + fk.vec(x2, y2, x1, y1, color, width, head=7)


def under(z):
    wd = math.sqrt(1 - z * z)
    th = math.acos(z)
    return lambda t: 1 - math.exp(-z * t) / wd * math.sin(wd * t + th)


# ---------------- lesson 01 ----------------

def fig_transient_steady():
    def c(t):
        return 1 - math.exp(-0.5 * t) * (math.cos(2 * t) + 0.25 * math.sin(2 * t))
    X, Y, o = ax(60, 25, 520, 230, 0, 10, -1.1, 1.65, "t", "")
    o.append(fk.cline(X(0), Y(1), X(10), Y(1), GREEN, 2.2, "7 5"))
    o.append(fcurve(lambda t: c(t) - 1, 0, 10, X, Y, RED, 2.0))
    o.append(fcurve(c, 0, 10, X, Y, BLUE, 2.6))
    o.append(fk.note(X(0) - 8, Y(1), "1", 12, anchor="end"))
    o.append(fk.note(X(0) - 8, Y(-1), "−1", 12, anchor="end"))
    o.append(fk.cline(X(0) - 3, Y(-1), X(0) + 3, Y(-1), CC, 1.1))
    o.append(fk.note(X(1.75), Y(1.55), "full response c(t) = transient + steady state", 12, anchor="start", color=BLUE))
    o.append(fk.note(X(6.0), Y(1.15), "steady state: what stays (here 1)", 12, anchor="start", color=GREEN))
    o.append(fk.note(X(2.2), Y(-0.72), "transient: the part that dies out", 12, anchor="start", color=RED))
    write("ct2-transient-steady", svg(660, 290, "\n".join(o)))


def fig_test_inputs():
    o = []
    titles = ["Impulse δ(t)", "Step u(t)", "Ramp t", "Parabola t²/2"]
    rs = ["R(s) = 1", "R(s) = 1/s", "R(s) = 1/s²", "R(s) = 1/s³"]
    eg = ["a hammer blow", "a switch turned on", "a target at steady speed", "steady acceleration"]
    funcs = [None, lambda t: 1.0, lambda t: t / 2.0, lambda t: t * t / 8.0]
    for i in range(4):
        ox = 25 + 170 * i
        X, Y, parts = ax(ox, 42, 110, 90, 0, 2.2, 0, 1.25, "t", "")
        o += parts
        o.append(fk.note(ox + 55, 18, titles[i], 13, weight="bold"))
        if i == 0:
            o.append(fk.vec(X(0) + 4, Y(0), X(0) + 4, Y(1.1), ORANGE, 2.6, head=10))
            o.append(fk.note(X(0) + 12, Y(1.0), "area 1", 11, anchor="start", color=ORANGE))
        elif i == 1:
            o.append(fk.poly([(X(0), Y(0)), (X(0), Y(1)), (X(2.2), Y(1))], ORANGE, 2.6))
        else:
            o.append(fcurve(funcs[i], 0, 2.2, X, Y, ORANGE, 2.6))
        o.append(fk.note(ox + 55, 152, rs[i], 13, color=PURPLE))
        o.append(fk.note(ox + 55, 171, eg[i], 11))
        if i < 3:
            o.append(fk.vec(ox + 127, 62, ox + 160, 62, GRAY, 1.6, head=7))
            o.append(fk.note(ox + 143, 50, "∫ dt", 11, color=GRAY))
    o.append(fk.note(345, 198, "each input is the integral of the one before it: one more 1/s each time", 12))
    write("ct2-test-inputs", svg(690, 212, "\n".join(o)))


def fig_pole_grid():
    o = []
    cells = [
        ("real pole, left half", [(-1.2, 0)], lambda t: math.exp(-0.8 * t), "e^(−at): dies out", GREEN, (-0.3, 1.5)),
        ("pole at the origin", [(0, 0)], lambda t: 1.0, "constant: stays for ever", ORANGE, (-0.3, 1.5)),
        ("real pole, right half", [(1.2, 0)], lambda t: 0.2 * math.exp(0.4 * t), "e^(at): grows (unstable)", RED, (-0.3, 1.5)),
        ("complex pair, left half", [(-0.6, 1.2), (-0.6, -1.2)], lambda t: math.exp(-0.35 * t) * math.cos(2.5 * t),
         "decaying wave", GREEN, (-1.5, 1.5)),
        ("pair on the jω axis", [(0, 1.2), (0, -1.2)], lambda t: 0.9 * math.cos(2.5 * t), "steady wave (never dies)",
         ORANGE, (-1.5, 1.5)),
        ("complex pair, right half", [(0.6, 1.2), (0.6, -1.2)], lambda t: 0.25 * math.exp(0.35 * t) * math.cos(2.5 * t),
         "growing wave (unstable)", RED, (-1.5, 1.5)),
    ]
    for idx, (head, poles, f, cap, col, (ymin, ymax)) in enumerate(cells):
        r, c = divmod(idx, 3)
        x0, y0 = 10 + 232 * c, 10 + 238 * r
        o.append(fk.rbox(x0, y0, x0 + 222, y0 + 228, col, col, op=0.06, r=8, width=1.0))
        o.append(fk.note(x0 + 111, y0 + 16, head, 12, weight="bold"))
        o.append(splane(x0 + 111, y0 + 78, 2.0, 2.0, 1.55, 25, poles, (), BLUE, 11))
        X, Y, parts = ax(x0 + 22, y0 + 128, 172, 64, 0, 5, ymin, ymax, "t", "", 11)
        o += parts
        o.append(fcurve(f, 0, 5, X, Y, col, 2.2, clip=(ymin, ymax)))
        o.append(fk.note(x0 + 111, y0 + 214, cap, 12, color=col))
    write("ct2-pole-grid", svg(708, 486, "\n".join(o)))


def fig_order_type():
    o = []
    cx, cy, k = 300, 112, 24
    o.append(splane(cx, cy, 11.2, 1.4, 2.4, k, [(-5, 0), (-10, 0)], [(-2, 0)], BLUE))
    o.append(cross(cx - 3, cy, BLUE) + cross(cx + 3, cy, BLUE))
    for v, lab in [(-10, "−10"), (-5, "−5"), (-2, "−2 (zero)")]:
        o.append(fk.note(cx + v * k, cy + 18, lab, 11))
    o.append(fk.note(cx - 4, cy - 30, "two poles at 0", 11, anchor="end", color=BLUE))
    o.append(fk.note(170, 18, "G(s) = 10(s + 2) / [s²(s + 5)(s + 10)]", 13))
    o.append(fk.note(170, 186, "order = count every pole (×) = 4", 13, color=PURPLE))
    o.append(fk.note(170, 208, "type = count only the poles at the origin = 2", 13, color=GREEN))
    d = Diagram(700, 250)
    s = d.sum(385, 90, {"l": "+", "b": "−"})
    b1 = d.block(470, 90, "rest", w=60)
    i1 = d.block(560, 90, "1/s", w=46)
    i2 = d.block(632, 90, "1/s", w=46)
    d.wire([(352, 90), s["l"]])
    d.text(352, 76, "R")
    d.wire([s["r"], b1["l"]])
    d.wire([b1["r"], i1["l"]])
    d.wire([i1["r"], i2["l"]])
    d.wire([i2["r"], (690, 90)])
    d.text(684, 76, "C")
    d.dot(672, 90)
    d.wire([(672, 90), (672, 135), (385, 135), s["b"]])
    o.append("\n".join(d.items))
    o.append(fk.note(470, 60, "10(s+2)/((s+5)(s+10))", 11))
    o.append(fk.rbox(533, 66, 660, 114, GREEN, GREEN, op=0.08, r=6, dash="4 3", width=1.2))
    o.append(fk.note(520, 165, "two pure integrators (1/s) inside the loop", 12, color=GREEN))
    o.append(fk.note(520, 183, "= type 2", 12, color=GREEN))
    write("ct2-order-type", svg(710, 225, "\n".join(o)))


def fig_rhp_zero():
    def c(t):
        return -3 * math.exp(-2 * t) + 4 * math.exp(-t) - 1
    X, Y, o = ax(60, 25, 520, 200, 0, 6, -1.25, 0.55, "t", "c(t)")
    o.append(fk.cline(X(0), Y(-1), X(6), Y(-1), GREEN, 1.6, "6 4"))
    o.append(fcurve(c, 0, 6, X, Y, BLUE, 2.6))
    o.append(fk.note(X(0) - 8, Y(-1), "−1", 12, anchor="end"))
    o.append(fk.note(X(0) - 8, Y(0.333), "0.33", 12, anchor="end"))
    o.append(fk.cline(X(0), Y(0.333), X(0.405), Y(0.333), CC, 1, "4 3"))
    o.append(fk.vec(X(0.95), Y(0.42), X(0.5), Y(0.36), RED, 1.6, head=8))
    o.append(fk.note(X(1.0), Y(0.43), "first moves the wrong way (up)", 12, anchor="start", color=RED))
    o.append(fk.note(X(3.0), Y(-1.13), "then settles at −1 = T(0)", 12, anchor="start", color=GREEN))
    write("ct2-rhp-zero", svg(650, 250, "\n".join(o)))


def fig_delay():
    def c(t):
        return 0 if t < 0 else 1 - math.exp(-1.5 * t) * (1 + 1.5 * t)
    X, Y, o = ax(60, 30, 520, 170, 0, 7, 0, 1.2, "t", "")
    o.append(fcurve(c, 0, 7, X, Y, BLUE, 2.4))
    o.append(fcurve(lambda t: c(t - 1), 0, 7, X, Y, GREEN, 2.4))
    for v in (1, 2):
        o.append(fk.cline(X(v), Y(0) - 3, X(v), Y(0) + 3, CC, 1.1))
        o.append(fk.note(X(v), Y(0) + 14, f"{v} s", 11))
    o.append(dbl_arrow(X(1.12), Y(0.5), X(2.12), Y(0.5), ORANGE))
    o.append(fk.note(X(1.62), Y(0.5) - 12, "1 s", 12, color=ORANGE))
    o.append(legend(X(3.6), Y(0.55), [(BLUE, "c(t): input r(t)", None), (GREEN, "c(t − 1): input passed through e^(−s)", None)]))
    write("ct2-delay", svg(650, 235, "\n".join(o)))


# ---------------- lesson 02 ----------------

def fig_rc_first():
    o = []
    # RC circuit
    o.append(fk.source(60, 110, 20))
    o.append(fk.note(34, 110, "v_in", 12, anchor="end", italic=True))
    o.append(fk.cline(60, 90, 60, 50) + fk.cline(60, 50, 100, 50))
    o.append(fk.resistor_h(100, 170, 50))
    o.append(fk.note(135, 32, "R", 13, italic=True))
    o.append(fk.cline(170, 50, 280, 50) + fk.dot(230, 50))
    o.append(fk.cline(230, 50, 230, 105) + fk.cap_v(230, 110) + fk.cline(230, 115, 230, 170))
    o.append(fk.note(250, 110, "C", 13, anchor="start", italic=True))
    o.append(fk.cline(60, 130, 60, 170) + fk.cline(60, 170, 280, 170) + fk.dot(230, 170))
    o.append(fk.circle(282, 50, 3) + fk.circle(282, 170, 3))
    o.append(fk.vec(190, 38, 215, 38, ORANGE, 1.6, head=7) + fk.note(202, 26, "i", 12, color=ORANGE, italic=True))
    o.append(fk.note(296, 110, "v_c", 13, anchor="start", italic=True, color=BLUE))
    o.append(fk.note(296, 127, "(output)", 11, anchor="start"))
    o.append(fk.note(170, 200, "RC·dv_c/dt + v_c = v_in   →   τ = RC", 13, color=PURPLE))
    # water tank
    o.append(fk.poly([(430, 60), (430, 170), (560, 170), (560, 60)], CC, 2))
    o.append(fk.rbox(431, 105, 559, 169, BLUE, BLUE, op=0.25, width=0))
    o.append(fk.cline(431, 105, 559, 105, BLUE, 1.6))
    o.append(fk.poly([(390, 40), (470, 40), (470, 70)], CC, 2))
    o.append(fk.vec(470, 62, 470, 92, BLUE, 1.6, head=7))
    o.append(fk.note(400, 26, "inflow q_in", 12, anchor="start"))
    o.append(fk.cline(560, 160, 620, 160, CC, 2) + fk.cline(560, 170, 620, 170, CC, 2))
    o.append(fk.polygon([(583, 156), (597, 174), (597, 156), (583, 174)], CC, None, width=1.4))
    o.append(fk.vec(622, 165, 650, 165, BLUE, 1.6, head=7))
    o.append(fk.note(590, 190, "valve: q_out = h/R_v", 11))
    o.append(dbl_arrow(445, 169, 445, 106, ORANGE, 1.4))
    o.append(fk.note(453, 138, "level h", 12, anchor="start", color=ORANGE))
    o.append(fk.note(530, 220, "A·dh/dt + h/R_v = q_in   →   τ = A·R_v", 13, color=PURPLE))
    o.append(fk.note(170, 222, "small R or small C → fills fast", 11))
    write("ct2-rc-first", svg(680, 238, "\n".join(o)))


def fig_first_rise():
    X, Y, o = ax(70, 25, 540, 240, 0, 5.2, 0, 1.15, "t", "c(t)")
    o.append(fk.rbox(X(0), Y(1.02), X(5.2), Y(0.98), GREEN, GREEN, op=0.15, width=0))
    for v in (0.1, 0.5, 0.9):
        o.append(fk.cline(X(0), Y(v), X(-math.log(1 - v)), Y(v), CC, 1, "4 3"))
    for tv, lab in [(0.105, "0.1τ"), (0.693, "0.7τ"), (2.303, "2.3τ"), (3.912, "3.9τ")]:
        yv = 1 - math.exp(-tv)
        o.append(fk.cline(X(tv), Y(0), X(tv), Y(yv), CC, 1, "4 3"))
        o.append(fk.note(X(tv), Y(0) + 14, lab, 11))
    for v, lab in [(0.1, "0.1"), (0.5, "0.5"), (0.9, "0.9"), (1.0, "1")]:
        o.append(fk.note(X(0) - 7, Y(v), lab, 11, anchor="end"))
    o.append(fcurve(lambda t: 1 - math.exp(-t), 0, 5.2, X, Y, BLUE, 2.6))
    o.append(dbl_arrow(X(0.105), Y(0.2), X(2.303), Y(0.2), ORANGE))
    o.append(fk.note(X(1.5), Y(0.2) - 12, "rise time tr = 2.2τ", 12, color=ORANGE))
    o.append(fk.note(X(1.5), Y(0.2) + 13, "(10 % to 90 %)", 11, color=ORANGE))
    o.append(fk.vec(X(1.3), Y(0.62), X(0.75), Y(0.51), PURPLE, 1.4, head=7))
    o.append(fk.note(X(1.35), Y(0.64), "delay time td = 0.69τ (50 %)", 12, anchor="start", color=PURPLE))
    o.append(fk.note(X(3.0), Y(0.86), "enters the 2 % band at 3.9τ ≈ 4τ", 12, anchor="start", color=GREEN))
    o.append(fk.vec(X(3.85), Y(0.885), X(3.93), Y(0.96), GREEN, 1.4, head=7))
    write("ct2-first-rise", svg(680, 300, "\n".join(o)))


def fig_first_poles():
    o = []
    cx, cy, k = 200, 125, 70
    cols = [(ORANGE, -0.5, "τ = 2 s"), (BLUE, -1, "τ = 1 s"), (GREEN, -2, "τ = 0.5 s")]
    o.append(splane(cx, cy, 2.6, 0.5, 1.2, k))
    for col, p, lab in cols:
        o.append(cross(cx + p * k, cy, col))
        o.append(fk.note(cx + p * k, cy - (44 if p == -0.5 else 22), lab, 11, color=col))
        o.append(fk.note(cx + p * k, cy + 20, f"{p:g}".replace("-", "−"), 11))
    o.append(fk.note(130, 225, "farther left → smaller τ → faster", 12))
    X, Y, parts = ax(360, 30, 290, 180, 0, 6, 0, 1.15, "t", "c(t)")
    o += parts
    for col, p, lab in cols:
        o.append(fcurve(lambda t, p=p: 1 - math.exp(p * t), 0, 6, X, Y, col, 2.4))
    o.append(fk.note(X(0) - 7, Y(1), "1", 11, anchor="end"))
    o.append(fk.note(505, 245, "same final value, different speeds", 12))
    write("ct2-first-poles", svg(690, 262, "\n".join(o)))


def fig_first_ramp():
    X, Y, o = ax(60, 25, 520, 250, 0, 6, 0, 6, "t", "")
    o.append(fcurve(lambda t: t, 0, 6, X, Y, ORANGE, 2.2, "7 5"))
    o.append(fcurve(lambda t: t - 1 + math.exp(-t), 0, 6, X, Y, BLUE, 2.6))
    o.append(fk.cline(X(1), Y(0) - 3, X(1), Y(0) + 3, CC, 1.1) + fk.note(X(1), Y(0) + 14, "τ", 12, italic=True))
    o.append(dbl_arrow(X(4.5), Y(4.5) + 2, X(4.5), Y(3.511) - 2, RED))
    o.append(fk.note(X(4.58), Y(4.0), "error = τ (vertical gap)", 12, anchor="start", color=RED))
    o.append(dbl_arrow(X(2.5) + 2, Y(2.5), X(3.5) - 2, Y(2.5), GREEN))
    o.append(fk.note(X(3.6), Y(2.35), "lags by τ in time (horizontal gap)", 12, anchor="start", color=GREEN))
    o.append(legend(X(0.25), Y(5.7), [(ORANGE, "input r(t) = t", "7 5"), (BLUE, "output c(t) = t − τ + τe^(−t/τ)", None)]))
    write("ct2-first-ramp", svg(660, 300, "\n".join(o)))


def fig_first_impulse():
    X, Y, o = ax(60, 25, 500, 200, 0, 5, 0, 1.2, "t", "g(t)")
    pts = [(X(0), Y(0))] + [(X(t), Y(math.exp(-t))) for t in [k * 0.05 for k in range(101)]] + [(X(5), Y(0))]
    o.append(fk.polygon(pts, PURPLE, PURPLE, op=0.12, width=0))
    o.append(fcurve(lambda t: math.exp(-t), 0, 5, X, Y, BLUE, 2.6))
    o.append(fk.cline(X(0), Y(1), X(1), Y(0), ORANGE, 1.6, "6 4"))
    o.append(fk.note(X(0) - 7, Y(1), "1/τ", 12, anchor="end"))
    o.append(fk.cline(X(1), Y(0) - 3, X(1), Y(0) + 3, CC, 1.1) + fk.note(X(1), Y(0) + 14, "τ", 12, italic=True))
    o.append(fk.note(X(0.25), Y(1.12), "jumps to 1/τ at once, then decays", 12, anchor="start", color=BLUE))
    o.append(fk.note(X(1.2), Y(0) + 15, "← the starting tangent reaches 0 at t = τ", 12, anchor="start", color=ORANGE))
    o.append(fk.note(X(2.0), Y(0.45), "shaded area = 1 = final value of the step response", 12, anchor="start", color=PURPLE))
    write("ct2-first-impulse", svg(620, 255, "\n".join(o)))


# ---------------- lesson 03 ----------------

def fig_rlc():
    o = []
    o.append(fk.source(60, 110, 20))
    o.append(fk.note(28, 110, "v_in", 12, anchor="end", italic=True))
    o.append(fk.cline(60, 90, 60, 50) + fk.cline(60, 50, 110, 50))
    o.append(fk.resistor_h(110, 180, 50) + fk.note(145, 32, "R", 13, italic=True))
    o.append(fk.cline(180, 50, 215, 50))
    o.append(fk.coil_h(215, 295, 50) + fk.note(255, 30, "L", 13, italic=True))
    o.append(fk.cline(295, 50, 420, 50) + fk.dot(360, 50))
    o.append(fk.cline(360, 50, 360, 105) + fk.cap_v(360, 110) + fk.cline(360, 115, 360, 170))
    o.append(fk.note(380, 110, "C", 13, anchor="start", italic=True))
    o.append(fk.cline(60, 130, 60, 170) + fk.cline(60, 170, 420, 170) + fk.dot(360, 170))
    o.append(fk.circle(422, 50, 3) + fk.circle(422, 170, 3))
    o.append(fk.note(436, 110, "v_c (output)", 12, anchor="start", italic=True, color=BLUE))
    o.append(fk.vec(305, 38, 335, 38, ORANGE, 1.6, head=7) + fk.note(320, 26, "i", 12, color=ORANGE, italic=True))
    o.append(fk.note(250, 200, "L and C store energy (two stores → second order); R only wastes it (damping)", 12))
    write("ct2-rlc", svg(560, 215, "\n".join(o)))


def fig_servo_loop():
    d = Diagram(720, 175)
    s = d.sum(100, 70, {"l": "+", "b": "−"})
    a = d.block(195, 70, "K", w=56)
    m = d.block(345, 70, "1/(Js + B)", w=110)
    g = d.block(510, 70, "1/s", w=50)
    d.wire([(30, 70), s["l"]])
    d.text(20, 38, "θr (wanted angle)", anchor="start", size=12)
    d.wire([s["r"], a["l"]])
    d.wire([a["r"], m["l"]])
    d.text(255, 55, "torque", size=11, italic=False)
    d.wire([m["r"], g["l"]])
    d.text(437, 55, "speed ω", size=11, italic=False)
    d.wire([g["r"], (640, 70)])
    d.text(660, 55, "θ (angle)", size=12)
    d.dot(590, 70)
    d.wire([(590, 70), (590, 125), (100, 125), s["b"]])
    d.text(345, 140, "a potentiometer measures the angle and feeds it back", size=12, italic=False)
    d.text(195, 102, "amplifier", size=11, italic=False)
    d.text(345, 102, "motor + load", size=11, italic=False)
    d.text(510, 102, "speed → angle", size=11, italic=False)
    write("ct2-servo-loop", d.svg())


def step_any(z, t):
    if z < 1:
        return under(z)(t)
    if z == 1:
        return 1 - math.exp(-t) * (1 + t)
    r1 = -z + math.sqrt(z * z - 1)
    r2 = -z - math.sqrt(z * z - 1)
    return 1 + (r2 * math.exp(r1 * t) - r1 * math.exp(r2 * t)) / (r1 - r2)


def fig_damping_cases():
    o = []
    cases = [(0.0, PURPLE, "ζ = 0", "undamped"), (0.3, RED, "ζ = 0.3", "underdamped"),
             (1.0, GREEN, "ζ = 1", "critically damped"), (2.0, BLUE, "ζ = 2", "overdamped")]
    for i, (z, col, h1, h2) in enumerate(cases):
        x0 = 8 + 180 * i
        o.append(fk.rbox(x0, 6, x0 + 172, 334, col, col, op=0.05, r=8, width=1.0))
        o.append(fk.note(x0 + 86, 22, h1, 13, weight="bold", color=col))
        o.append(fk.note(x0 + 86, 40, h2, 12))
        cx, cy, k = x0 + 138, 112, 32
        o.append(splane(cx, cy, 4.1, 0.55, 1.35, k, (), (), col, 11))
        o.append(fk.circle(cx, cy, k, GRAY, width=1, dash="3 3"))
        if z < 1:
            ps = [(-z, math.sqrt(1 - z * z)), (-z, -math.sqrt(1 - z * z))]
        elif z == 1:
            ps = [(-1, 0)]
        else:
            ps = [(-z + math.sqrt(z * z - 1), 0), (-z - math.sqrt(z * z - 1), 0)]
        for re, im in ps:
            o.append(cross(cx + re * k, cy - im * k, col))
        if z == 1:
            o.append(fk.note(cx - k, cy + 18, "double", 10, color=col))
        X, Y, parts = ax(x0 + 16, 180, 132, 100, 0, 12, 0, 2.1, "t", "", 11)
        o += parts
        o.append(fk.cline(X(0), Y(1), X(12), Y(1), GRAY, 1, "4 3"))
        o.append(fcurve(lambda t, z=z: step_any(z, t), 0, 12, X, Y, col, 2.2))
        caps = {0.0: "rings for ever", 0.3: "overshoots, then settles", 1.0: "fastest, no overshoot", 2.0: "slow, no overshoot"}
        o.append(fk.note(x0 + 86, 318, caps[z], 12, color=col))
    write("ct2-damping-cases", svg(730, 342, "\n".join(o)))


def fig_zeta_path():
    o = []
    cx, cy, k = 330, 165, 108
    o.append(splane(cx, cy, 2.8, 0.45, 1.28, k))
    o.append(fk.circle(cx, cy, k, GRAY, width=1, dash="4 3"))
    o.append(fk.note(cx + 0.74 * k, cy + 0.86 * k, "circle of radius ωn", 11, anchor="start", color=GRAY))
    # arc from zeta = 0 to zeta = 1 (upper and lower)
    for sgn in (1, -1):
        pts = [(cx - math.sin(a) * k, cy - sgn * math.cos(a) * k) for a in [j * math.pi / 2 / 40 for j in range(41)]]
        o.append(fk.poly(pts, RED, 3))
    o.append(fk.vec(cx - math.sin(0.9) * k, cy - math.cos(0.9) * k, cx - math.sin(1.0) * k, cy - math.cos(1.0) * k, RED, 3, head=11))
    o.append(fk.vec(cx - math.sin(0.9) * k, cy + math.cos(0.9) * k, cx - math.sin(1.0) * k, cy + math.cos(1.0) * k, RED, 3, head=11))
    # real-axis split for zeta > 1
    o.append(fk.vec(cx - k, cy, cx - 0.30 * k, cy, BLUE, 3, head=11))
    o.append(fk.vec(cx - k, cy, cx - 2.7 * k, cy, BLUE, 3, head=11))
    for z in (0.0, 0.3, 0.6, 0.9):
        a = math.asin(z)
        px, py = cx - z * k, cy - math.cos(a) * k
        o.append(cross(px, py, CC, 4.5, 2))
        if z == 0:
            o.append(fk.note(px + 9, py - 12, "ζ = 0", 11, anchor="start"))
        else:
            o.append(fk.note(px - 8, py - 13, f"ζ = {z:g}", 11, anchor="end"))
    o.append(cross(cx - k, cy, GREEN, 6, 2.6))
    o.append(fk.note(cx - k, cy + 22, "ζ = 1: both poles meet at −ωn", 11, color=GREEN))
    z = 1.5
    for p in (-z + math.sqrt(z * z - 1), -z - math.sqrt(z * z - 1)):
        o.append(cross(cx + p * k, cy, BLUE, 4.5, 2))
    o.append(fk.note(cx - 2.62 * k, cy - 18, "ζ = 1.5", 11, color=BLUE))
    o.append(fk.note(cx - 0.38 * k, cy - 18, "ζ = 1.5", 11, color=BLUE))
    o.append(fk.note(20, 312, "0 < ζ < 1: the poles slide along the circle", 12, anchor="start", color=RED))
    o.append(fk.note(20, 330, "ζ > 1: they split along the real axis", 12, anchor="start", color=BLUE))
    write("ct2-zeta-path", svg(560, 345, "\n".join(o)))


def fig_splane_geom():
    o = []
    cx, cy, k = 610, 190, 30
    pr, pi = -3, 4
    o.append(splane(cx, cy, 6.6, 1.0, 5.6, k))
    o.append(fk.path(f"M {cx:.1f} {cy - 5 * k:.1f} A {5 * k} {5 * k} 0 0 0 {cx:.1f} {cy + 5 * k:.1f}", BLUE, 1.6, dash="6 4"))
    ex, ey = cx + pr * k * 1.3, cy - pi * k * 1.3
    o.append(fk.cline(cx, cy, ex, ey, RED, 1.8))
    o.append(fk.cline(cx + pr * k, cy - 5.8 * k, cx + pr * k, cy + 5.8 * k, GREEN, 1.6, "6 4"))
    o.append(fk.cline(cx - 6.4 * k, cy - pi * k, cx, cy - pi * k, PURPLE, 1.6, "6 4"))
    o.append(cross(cx + pr * k, cy - pi * k, CC, 6, 2.6))
    o.append(cross(cx + pr * k, cy + pi * k, CC, 6, 2.6))
    o.append(fk.note(cx + pr * k - 10, cy + pi * k + 14, "−ζωn − jωd", 11, anchor="end"))
    o.append(fk.note(cx + pr * k - 10, cy - pi * k - 24, "−ζωn + jωd", 11, anchor="end"))
    # measures
    o.append(dbl_arrow(cx + pr * k, cy + 14, cx, cy + 14, GREEN, 1.4))
    o.append(fk.note(cx + pr * k / 2, cy + 27, "ζωn = 3", 11, color=GREEN))
    o.append(dbl_arrow(cx + 14, cy, cx + 14, cy - pi * k, PURPLE, 1.4))
    o.append(fk.note(cx + 20, cy - pi * k / 2, "ωd = 4", 11, anchor="start", color=PURPLE))
    o.append(fk.note(cx - 5 * k * math.cos(0.35) - 8, cy - 5 * k * math.sin(0.35) - 8, "radius ωn = 5", 12, anchor="end", color=BLUE))
    # angle arc from negative real axis to the ray
    th = math.atan2(pi, -pr)
    r = 34
    arc = [(cx - r * math.cos(a), cy - r * math.sin(a)) for a in [th * j / 20 for j in range(21)]]
    o.append(fk.poly(arc, RED, 1.6))
    o.append(fk.note(cx - 50, cy - 14, "θ", 13, color=RED, italic=True))
    # legend on the left
    lx, ly = 20, 30
    rows = [(BLUE, "6 4", "circle: same ωn"), (RED, None, "ray: same ζ = cos θ (same overshoot)"),
            (GREEN, "6 4", "vertical line: same ζωn (same settling time)"),
            (PURPLE, "6 4", "horizontal line: same ωd (same peak time)")]
    for i, (col, da, lab) in enumerate(rows):
        o.append(fk.cline(lx, ly + 20 * i, lx + 26, ly + 20 * i, col, 2.4, da))
        o.append(fk.note(lx + 34, ly + 20 * i, lab, 12, anchor="start"))
    o.append(fk.note(20, 362, "Example pole −3 ± j4: ωn = 5, ζ = 3/5 = 0.6, θ = 53.1°", 12, anchor="start"))
    write("ct2-splane-geom", svg(670, 378, "\n".join(o)))


# ---------------- lesson 04 ----------------

def fig_tr_td():
    z = 0.4
    f = under(z)
    wd = math.sqrt(1 - z * z)
    tr = (math.pi - math.acos(z)) / wd
    td = 0.0
    while f(td) < 0.5:
        td += 0.001
    X, Y, o = ax(60, 25, 540, 220, 0, 12, 0, 1.4, "t", "c(t)")
    for v in (0.5, 1.0):
        o.append(fk.cline(X(0), Y(v), X(12), Y(v), GRAY, 1, "4 3"))
    o.append(fk.note(X(0) - 7, Y(0.5), "0.5", 11, anchor="end"))
    o.append(fk.note(X(0) - 7, Y(1), "1", 11, anchor="end"))
    o.append(fcurve(f, 0, 12, X, Y, BLUE, 2.6))
    o.append(fk.cline(X(td), Y(0), X(td), Y(0.5), PURPLE, 1.4, "4 3"))
    o.append(fk.cline(X(tr), Y(0), X(tr), Y(1), ORANGE, 1.4, "4 3"))
    o.append(fk.note(X(td), Y(0) + 14, "td", 12, color=PURPLE, italic=True))
    o.append(fk.note(X(tr), Y(0) + 14, "tr", 12, color=ORANGE, italic=True))
    o.append(fk.note(X(td) + 8, Y(0.4), "delay time: reaches 50 %", 12, anchor="start", color=PURPLE))
    o.append(fk.note(X(tr) + 8, Y(0.78), "rise time: first reaches 100 %", 12, anchor="start", color=ORANGE))
    o.append(fk.note(X(6.4), Y(1.3), "ζ = 0.4, ωn = 1 rad/s", 12, anchor="start"))
    write("ct2-tr-td", svg(660, 275, "\n".join(o)))


def fig_peak_derive():
    z = 0.3
    wd = math.sqrt(1 - z * z)
    f = under(z)
    o = []
    X, Y, p1 = ax(60, 20, 540, 160, 0, 14, 0, 1.5, "t", "c(t)")
    o += p1
    o.append(fk.cline(X(0), Y(1), X(14), Y(1), GRAY, 1, "4 3"))
    o.append(fcurve(f, 0, 14, X, Y, BLUE, 2.6))
    X2, Y2, p2 = ax(60, 225, 540, 130, 0, 14, -0.5, 1.0, "t", "dc/dt")
    o += p2
    o.append(fcurve(lambda t: math.exp(-z * t) * math.sin(wd * t) / wd, 0, 14, X2, Y2, RED, 2.4))
    labels = ["1st peak", "1st dip", "2nd peak", ""]
    for n in range(1, 5):
        tn = n * math.pi / wd
        o.append(fk.cline(X(tn), Y(f(tn)), X2(tn), Y2(0), ORANGE, 1.2, "4 3"))
        o.append(fk.dot(X2(tn), Y2(0), 3.5, ORANGE))
        o.append(fk.note(X(tn), Y(f(tn)) + (-12 if n % 2 else 14), labels[n - 1], 11, color=ORANGE))
        o.append(fk.note(X2(tn), Y2(0) + 14, f"{n}π/ωd" if n > 1 else "π/ωd", 11, color=ORANGE))
    o.append(fk.note(60, 385, "dc/dt = (ωn/√(1−ζ²)) e^(−ζωn t) sin ωd t", 12, anchor="start", color=RED))
    o.append(fk.note(60, 403, "is zero whenever sin ωd t = 0, i.e. at t = π/ωd, 2π/ωd, 3π/ωd …", 12, anchor="start", color=RED))
    write("ct2-peak-derive", svg(660, 415, "\n".join(o)))


def fig_envelope():
    z = 0.25
    wd = math.sqrt(1 - z * z)
    f = under(z)
    X, Y, o = ax(60, 20, 560, 250, 0, 20, 0, 2.05, "t", "c(t)")
    o.append(fk.rbox(X(0), Y(1.02), X(20), Y(0.98), GREEN, GREEN, op=0.18, width=0))
    o.append(fcurve(lambda t: 1 + math.exp(-z * t) / wd, 0, 20, X, Y, ORANGE, 1.8, "6 4", clip=(0, 2.05)))
    o.append(fcurve(lambda t: 1 - math.exp(-z * t) / wd, 0, 20, X, Y, ORANGE, 1.8, "6 4", clip=(0, 2.05)))
    o.append(fcurve(f, 0, 20, X, Y, BLUE, 2.4))
    ts = math.log(50 / wd) / z
    o.append(fk.cline(X(ts), Y(0), X(ts), Y(1.02), GREEN, 1.4, "4 3"))
    o.append(fk.note(X(ts), Y(0) + 14, "ts ≈ 4/(ζωn)", 12, color=GREEN))
    o.append(fk.note(X(0) - 7, Y(1), "1", 11, anchor="end"))
    o.append(fk.note(X(3.0), Y(1.88), "envelope 1 + e^(−ζωn t)/√(1−ζ²)", 12, anchor="start", color=ORANGE))
    o.append(fk.note(X(4.5), Y(0.15), "envelope 1 − e^(−ζωn t)/√(1−ζ²)", 12, anchor="start", color=ORANGE))
    o.append(fk.note(X(12.2), Y(1.2), "2 % band: 0.98 to 1.02", 12, anchor="start", color=GREEN))
    o.append(fk.note(X(9.0), Y(1.55), "the wave always stays inside the envelope", 12, anchor="start", color=BLUE))
    write("ct2-envelope", svg(680, 310, "\n".join(o)))


def fig_overshoot_zeta():
    def mp(z):
        return 100 * math.exp(-math.pi * z / math.sqrt(1 - z * z)) if z < 1 else 0.0
    X, Y, o = ax(70, 25, 480, 240, 0, 1.0, 0, 100, "ζ", "Mp (%)")
    for v in (20, 40, 60, 80, 100):
        o.append(fk.cline(X(0), Y(v), X(1), Y(v), GRAY, 0.8, "3 4"))
        o.append(fk.note(X(0) - 7, Y(v), str(v), 11, anchor="end"))
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        o.append(fk.note(X(v), Y(0) + 14, f"{v:g}", 11))
    o.append(fcurve(mp, 0, 0.999, X, Y, RED, 2.6, n=400))
    for z, lab in [(0.2, "52.7 %"), (0.4, "25.4 %"), (0.5, "16.3 %"), (0.6, "9.5 %"), (0.707, "4.3 %"), (0.8, "1.5 %")]:
        o.append(fk.dot(X(z), Y(mp(z)), 4, RED))
        o.append(fk.note(X(z) + 7, Y(mp(z)) - 11, lab, 11, anchor="start"))
    o.append(fk.note(X(0.5), Y(70), "overshoot depends only on ζ", 12, anchor="start", color=RED))
    write("ct2-overshoot-zeta", svg(600, 300, "\n".join(o)))


def fig_dominant():
    o = []
    cx, cy, k = 300, 135, 25
    o.append(splane(cx, cy, 11, 0.8, 2.6, k))
    o.append(cross(cx - k, cy - 2 * k, BLUE) + cross(cx - k, cy + 2 * k, BLUE))
    o.append(cross(cx - 10 * k, cy, GRAY))
    o.append(cross(cx - 2 * k, cy, RED))
    o.append(fk.note(cx - k - 12, cy - 2 * k, "−1 ± j2 (dominant pair)", 11, anchor="end", color=BLUE))
    o.append(fk.note(cx - 10 * k, cy + 20, "−10 (far)", 11, color=GRAY))
    o.append(fk.note(cx - 2 * k - 6, cy + 20, "−2 (too close)", 11, anchor="end", color=RED))
    o.append(dbl_arrow(cx - 10 * k, cy - 18, cx, cy - 18, GRAY, 1.2))
    o.append(fk.note(cx - 5 * k, cy - 30, "10 times farther than the pair", 11, color=GRAY))
    T = 7.0
    a = lsim([5], [1, 2, 5], step_u, T)
    b = lsim([50], [1, 12, 25, 50], step_u, T)
    c = lsim([10], [1, 4, 9, 10], step_u, T)
    X, Y, parts = ax(350, 30, 300, 190, 0, T, 0, 1.35, "t", "c(t)")
    o += parts
    o.append(fk.cline(X(0), Y(1), X(T), Y(1), GRAY, 1, "4 3"))
    o.append(dcurve(c, X, Y, RED, 2.2))
    o.append(dcurve(b, X, Y, BLUE, 2.6))
    o.append(dcurve(a, X, Y, CC, 1.6, "5 4"))
    o.append(legend(372, 250, [(CC, "pair alone: 5/(s² + 2s + 5)", "5 4"), (BLUE, "with the pole at −10: almost the same", None),
                               (RED, "with the pole at −2: slower, less overshoot", None)], 17, 11))
    write("ct2-dominant", svg(690, 310, "\n".join(o)))


def fig_add_zero():
    T = 12.0
    X, Y, o = ax(60, 25, 520, 220, 0, T, 0, 1.8, "t", "c(t)")
    o.append(fk.cline(X(0), Y(1), X(T), Y(1), GRAY, 1, "4 3"))
    o.append(fk.note(X(0) - 7, Y(1), "1", 11, anchor="end"))
    items = [(None, CC, "no zero: 16 % overshoot"), (3.0, GREEN, "zero at −3: 17 %"), (1.0, ORANGE, "zero at −1: 30 %"),
             (0.5, RED, "zero at −0.5: 70 %")]
    for a, col, lab in items:
        num = [1] if a is None else [1 / a, 1]
        o.append(dcurve(lsim(num, [1, 1, 1], step_u, T), X, Y, col, 2.3))
    o.append(legend(X(6.5), Y(1.72), [(c, lab, None) for _, c, lab in items], 17, 12))
    o.append(fk.note(X(6.5), Y(0.45), "T(s) = (1 + s/a) / (s² + s + 1)", 12, anchor="start"))
    o.append(fk.note(X(6.5), Y(0.28), "closer zero → faster rise, more overshoot", 12, anchor="start"))
    write("ct2-add-zero", svg(660, 280, "\n".join(o)))


def fig_add_pole():
    T = 14.0
    X, Y, o = ax(60, 25, 520, 220, 0, T, 0, 1.4, "t", "c(t)")
    o.append(fk.cline(X(0), Y(1), X(T), Y(1), GRAY, 1, "4 3"))
    o.append(fk.note(X(0) - 7, Y(1), "1", 11, anchor="end"))
    items = [(None, CC, "no extra pole: 16 % overshoot"), (2.0, GREEN, "pole at −2: 14 %, slower"),
             (1.0, ORANGE, "pole at −1: 8 %, slower still"), (0.5, RED, "pole at −0.5: no overshoot, sluggish")]
    for b, col, lab in items:
        if b is None:
            data = lsim([1], [1, 1, 1], step_u, T)
        else:
            data = lsim([b], [1, 1 + b, 1 + b, b], step_u, T)
        o.append(dcurve(data, X, Y, col, 2.3))
    o.append(legend(X(6.0), Y(0.62), [(c, lab, None) for _, c, lab in items], 17, 12))
    o.append(fk.note(X(6.0), Y(0.12), "T(s) = 1 / [(s² + s + 1)(1 + s/b)]", 12, anchor="start"))
    write("ct2-add-pole", svg(660, 280, "\n".join(o)))


# ---------------- lesson 05 ----------------

def fig_sse_loop():
    d = Diagram(560, 150)
    s = d.sum(120, 60, {"l": "+", "b": "−"})
    g = d.block(270, 60, "G(s)", w=80)
    d.wire([(40, 60), s["l"]])
    d.text(55, 45, "R(s)")
    d.wire([s["r"], g["l"]])
    d.text(180, 45, "E(s)")
    d.wire([g["r"], (450, 60)])
    d.text(450, 45, "C(s)")
    d.dot(390, 60)
    d.wire([(390, 60), (390, 110), (120, 110), s["b"]])
    d.text(270, 132, "error = what we asked for − what we got:  E = R − C", size=12, italic=False)
    write("ct2-sse-loop", d.svg())


def fig_track_grid():
    o = []
    systems = [([2], [1, 3]), ([2], [1, 1.5, 2]), ([4, 2], [1, 2, 4, 2])]
    inputs = [("step", lambda t: 1.0, 8.0, (-0.1, 1.7)), ("ramp", lambda t: t, 5.0, (0, 5.4)),
              ("parabola", lambda t: t * t / 2, 5.0, (0, 13.5))]
    caps = [[("gap 1/(1+Kp) = 1/3", ORANGE), ("gap → 0", GREEN), ("gap → 0", GREEN)],
            [("gap grows → ∞", RED), ("gap → 1/Kv = 0.75", ORANGE), ("gap → 0", GREEN)],
            [("gap grows → ∞", RED), ("gap grows → ∞", RED), ("gap → 1/Ka = 1", ORANGE)]]
    heads = ["Type 0: 2/(s + 1)", "Type 1: 2/[s(s + 1.5)]", "Type 2: 4(s + 0.5)/[s²(s + 2)]"]
    for c in range(3):
        o.append(fk.note(95 + 222 * c + 106, 16, heads[c], 12, weight="bold"))
    for r, (name, rf, T, (ymin, ymax)) in enumerate(inputs):
        o.append(fk.note(40, 40 + 150 * r + 70, name, 13, weight="bold"))
        for c, (num, den) in enumerate(systems):
            x0, y0 = 95 + 222 * c, 30 + 150 * r
            capt, col = caps[r][c]
            o.append(fk.rbox(x0, y0, x0 + 212, y0 + 142, col, col, op=0.05, r=6, width=1.0))
            X, Y, parts = ax(x0 + 14, y0 + 10, 168, 96, 0, T, ymin, ymax, "t", "", 11)
            o += parts
            o.append(fcurve(rf, 0, T, X, Y, ORANGE, 2.0, "6 4", clip=(ymin, ymax)))
            o.append(dcurve(lsim(num, den, rf, T, 2000), X, Y, BLUE, 2.2, clip=(ymin, ymax)))
            o.append(fk.note(x0 + 106, y0 + 128, capt, 12, color=col))
    o.append(legend(110, 492, [(ORANGE, "input r(t)", "6 4")], 18, 12))
    o.append(legend(260, 492, [(BLUE, "output c(t)", None)], 18, 12))
    o.append(fk.note(560, 492, "(unity feedback)", 12))
    write("ct2-track-grid", svg(770, 506, "\n".join(o)))


def fig_nonunity():
    d = Diagram(700, 260)
    d.text(20, 18, "Non-unity feedback", anchor="start", italic=False, size=12)
    s = d.sum(110, 60, {"l": "+", "b": "−"})
    g = d.block(240, 60, "G(s)", w=80)
    h = d.block(240, 112, "H(s)", w=80)
    d.wire([(40, 60), s["l"]])
    d.text(52, 45, "R")
    d.wire([s["r"], g["l"]])
    d.text(165, 45, "Ea")
    d.wire([g["r"], (400, 60)])
    d.text(405, 45, "C")
    d.dot(340, 60)
    d.wire([(340, 60), (340, 112), h["r"]])
    d.wire([h["l"], (110, 112), s["b"]])
    d.text(470, 60, "Ea = R − HC", anchor="start", size=12, italic=False)
    d.text(470, 80, "(what the loop sees)", anchor="start", size=11, italic=False)
    d.text(20, 152, "Same C(s)/R(s) drawn as unity feedback", anchor="start", italic=False, size=12)
    s2 = d.sum(110, 200, {"l": "+", "b": "−"})
    g2 = d.block(255, 200, "G/(1 + GH − G)", w=150)
    d.wire([(40, 200), s2["l"]])
    d.text(52, 185, "R")
    d.wire([s2["r"], g2["l"]])
    d.text(165, 185, "E")
    d.wire([g2["r"], (400, 200)])
    d.text(405, 185, "C")
    d.dot(370, 200)
    d.wire([(370, 200), (370, 240), (110, 240), s2["b"]])
    d.text(470, 200, "E = R − C", anchor="start", size=12, italic=False)
    d.text(470, 220, "(the true error)", anchor="start", size=11, italic=False)
    write("ct2-nonunity", d.svg())


def fig_disturbance():
    d = Diagram(660, 175)
    s = d.sum(100, 85, {"l": "+", "b": "−"})
    g1 = d.block(205, 85, "G₁(s)", w=76)
    s2 = d.sum(310, 85, {"l": "+", "t": "+"})
    g2 = d.block(420, 85, "G₂(s)", w=76)
    d.wire([(30, 85), s["l"]])
    d.text(42, 70, "R")
    d.wire([s["r"], g1["l"]])
    d.text(145, 70, "E")
    d.wire([g1["r"], s2["l"]])
    d.wire([(310, 25), s2["t"]])
    d.text(325, 25, "D (disturbance: load torque, wind…)", anchor="start", size=12, italic=False)
    d.wire([s2["r"], g2["l"]])
    d.wire([g2["r"], (560, 85)])
    d.text(575, 70, "C")
    d.dot(510, 85)
    d.wire([(510, 85), (510, 135), (100, 135), s["b"]])
    d.text(205, 118, "controller", size=11, italic=False)
    d.text(420, 118, "plant", size=11, italic=False)
    d.text(300, 160, "D enters between the controller and the plant", size=12, italic=False)
    write("ct2-disturbance", d.svg())


def fig_rate_fb():
    d = Diagram(720, 215)
    s1 = d.sum(90, 70, {"l": "+", "b": "−"})
    s2 = d.sum(180, 70, {"l": "+", "b": "−"})
    m = d.block(320, 70, "ωn²/(s + 2ζωn)", w=140)
    g = d.block(500, 70, "1/s", w=50)
    d.wire([(25, 70), s1["l"]])
    d.text(35, 55, "R")
    d.wire([s1["r"], s2["l"]])
    d.wire([s2["r"], m["l"]])
    d.wire([m["r"], g["l"]])
    d.text(430, 55, "speed sC", size=12)
    d.wire([g["r"], (640, 70)])
    d.text(655, 55, "C")
    d.dot(430, 70)
    t = d.block(320, 125, "Kt", w=56)
    d.wire([(430, 70), (430, 125), t["r"]])
    d.wire([t["l"], (180, 125), s2["b"]])
    d.dot(590, 70)
    d.wire([(590, 70), (590, 175), (90, 175), s1["b"]])
    d.text(320, 150, "tachogenerator: voltage = Kt × speed", size=12, italic=False)
    d.text(330, 196, "main feedback of the position C", size=12, italic=False)
    d.text(320, 38, "amplifier + motor", size=11, italic=False)
    write("ct2-rate-fb", d.svg())


def fig_rate_fb_effect():
    o = []
    cases = [([16], [1, 2, 16], RED, "no tacho: K = 16, ζ = 0.25"),
             ([16], [1, 4, 16], BLUE, "tacho Kt = 0.125: ζ = 0.5"),
             ([64], [1, 8, 64], GREEN, "K = 64 and Kt = 0.094: ζ = 0.5")]
    T = 5.0
    X, Y, p = ax(50, 40, 270, 180, 0, T, 0, 1.55, "t", "c(t)")
    o += p
    o.append(fk.note(185, 16, "Unit step: tacho cuts the overshoot", 12, weight="bold"))
    o.append(fk.cline(X(0), Y(1), X(T), Y(1), GRAY, 1, "4 3"))
    o.append(fk.note(X(0) - 7, Y(1), "1", 11, anchor="end"))
    for num, den, col, _ in cases:
        o.append(dcurve(lsim(num, den, step_u, T), X, Y, col, 2.3))
    X2, Y2, p2 = ax(400, 40, 270, 180, 0, T, 0, 0.42, "t", "e(t)")
    o += p2
    o.append(fk.note(535, 16, "Unit ramp: the error that stays", 12, weight="bold"))
    for num, den, col, _ in cases:
        data = lsim(num, den, lambda t: t, T)
        o.append(dcurve([(t, t - y) for t, y in data], X2, Y2, col, 2.3))
    for v, lab in [(0.125, "0.125"), (0.25, "0.25")]:
        o.append(fk.note(X2(0) - 7, Y2(v), lab, 11, anchor="end"))
        o.append(fk.cline(X2(0), Y2(v), X2(T), Y2(v), GRAY, 0.8, "3 3"))
    o.append(legend(80, 262, [(c, lab, None) for _, _, c, lab in cases], 18, 12))
    o.append(fk.note(540, 275, "tacho alone doubles the ramp error;", 12))
    o.append(fk.note(540, 293, "raising K as well brings it back", 12))
    write("ct2-rate-fb-effect", svg(720, 318, "\n".join(o)))


FIGS = {
    "ct2-poles": fig_poles,
    "ct2-first": fig_first,
    "ct2-second": fig_second,
    "ct2-zeta": fig_zeta,
    "ct2-transient-steady": fig_transient_steady,
    "ct2-test-inputs": fig_test_inputs,
    "ct2-pole-grid": fig_pole_grid,
    "ct2-order-type": fig_order_type,
    "ct2-rhp-zero": fig_rhp_zero,
    "ct2-delay": fig_delay,
    "ct2-rc-first": fig_rc_first,
    "ct2-first-rise": fig_first_rise,
    "ct2-first-poles": fig_first_poles,
    "ct2-first-ramp": fig_first_ramp,
    "ct2-first-impulse": fig_first_impulse,
    "ct2-rlc": fig_rlc,
    "ct2-servo-loop": fig_servo_loop,
    "ct2-damping-cases": fig_damping_cases,
    "ct2-zeta-path": fig_zeta_path,
    "ct2-splane-geom": fig_splane_geom,
    "ct2-tr-td": fig_tr_td,
    "ct2-peak-derive": fig_peak_derive,
    "ct2-envelope": fig_envelope,
    "ct2-overshoot-zeta": fig_overshoot_zeta,
    "ct2-dominant": fig_dominant,
    "ct2-add-zero": fig_add_zero,
    "ct2-add-pole": fig_add_pole,
    "ct2-sse-loop": fig_sse_loop,
    "ct2-track-grid": fig_track_grid,
    "ct2-nonunity": fig_nonunity,
    "ct2-disturbance": fig_disturbance,
    "ct2-rate-fb": fig_rate_fb,
    "ct2-rate-fb-effect": fig_rate_fb_effect,
}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
