"""Concept figures for Control Systems Ch 6 (compensators and controllers).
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


def fig_leadlag():
    o = []
    X = lambda w: 70 + (math.log10(w) + 1) * 170
    Y = lambda d: 150 - d * 3.0
    o.append(vec(X(0.1), Y(0), X(100) + 14, Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0.1), Y(-45), X(0.1), Y(45), "currentColor", 1.2, head=7))
    o.append(ctext(X(100) + 20, Y(0), "ω (log)", "currentColor", 12, anchor="start")); o.append(ctext(X(0.1) + 8, Y(45), "phase", "currentColor", 12, anchor="start"))
    for d in (40, 20, -20, -40):
        o.append(line(X(0.1) - 3, Y(d), X(0.1) + 3, Y(d), 'stroke="currentColor" stroke-width="1.2"'))
        o.append(ctext(X(0.1) - 6, Y(d), (f"{d}°").replace("-", "−"), "currentColor", 11, italic=False, anchor="end"))
    for w, lab in [(1, "1"), (10, "10"), (100, "100")]:
        o.append(line(X(w), Y(0) - 3, X(w), Y(0) + 3, 'stroke="currentColor" stroke-width="1.2"'))
        o.append(ctext(X(w) + 8, Y(0) + 12, lab, "currentColor", 11, italic=False))
    ws = [10 ** (-1 + i / 100) for i in range(301)]
    lead = [(w, math.degrees(math.atan(0.4 * w) - math.atan(0.1 * w))) for w in ws]
    lag = [(w, math.degrees(math.atan(1.0 * w) - math.atan(4.0 * w))) for w in ws]
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Y(d):.1f}" for w, d in lead) + f'" stroke="{BLUE}" fill="none" stroke-width="2.4"/>')
    o.append('<polyline points="' + " ".join(f"{X(w):.1f},{Y(d):.1f}" for w, d in lag) + f'" stroke="{RED}" fill="none" stroke-width="2.4"/>')
    o.append(line(X(5), Y(0), X(5), Y(36.9), DASH)); o.append(circle(X(5), Y(36.9), 4, f'fill="{BLUE}" stroke="none"'))
    o.append(ctext(X(5) + 10, Y(36.9) - 12, "max lead 36.9° at ω = √(2.5 × 10) = 5", BLUE, 11, italic=False, anchor="start"))
    o.append(ctext(430, 262, "lead: (1 + 0.4s)/(1 + 0.1s), zero before pole", BLUE, 12, italic=False))
    o.append(ctext(430, 282, "lag: (1 + s)/(1 + 4s), pole before zero", RED, 12, italic=False))
    write("ct6-leadlag", svg(700, 300, "\n".join(o)))


def sim(kp, ki, kd, T=8.0, dt=0.0005):
    # plant 1/((s+1)(s+2)):  y'' + 3y' + 2y = u ; unity feedback, unit step
    y = yd = integ = 0.0
    e_prev = 1.0
    out = []
    n = int(T / dt)
    for i in range(n + 1):
        e = 1 - y
        integ += e * dt
        de = (e - e_prev) / dt if i else 0.0
        e_prev = e
        u = kp * e + ki * integ + kd * de
        ydd = u - 3 * yd - 2 * y
        if i % 40 == 0:
            out.append((i * dt, y))
        yd += ydd * dt
        y += yd * dt
    return out


def fig_pid():
    o = []
    X = lambda t: 60 + t * 70
    Y = lambda y: 260 - y * 160
    o.append(vec(X(0), Y(0), X(8) + 14, Y(0), "currentColor", 1.2, head=7)); o.append(vec(X(0), Y(0), X(0), Y(1.45), "currentColor", 1.2, head=7))
    o.append(ctext(X(8) + 20, Y(0), "t", "currentColor", 13, anchor="start")); o.append(ctext(X(0) + 8, Y(1.45), "c(t)", "currentColor", 13, anchor="start"))
    o.append(line(X(0), Y(1), X(8), Y(1), DASH)); o.append(ctext(X(0) - 6, Y(1), "1", "currentColor", 12, italic=False, anchor="end"))
    cols = [ORANGE, RED, BLUE]
    for (kp, ki, kd), col in zip([(10, 0, 0), (10, 8, 0), (10, 8, 4)], cols):
        pts = sim(kp, ki, kd)
        o.append('<polyline points="' + " ".join(f"{X(t):.1f},{Y(v):.1f}" for t, v in pts) + f'" stroke="{col}" fill="none" stroke-width="2.2"/>')
    o.append(line(X(7.2), Y(10 / 12), X(7.2), Y(1), f'stroke="{ORANGE}" stroke-width="1.4"'))
    o.append(ctext(X(7.2) - 6, Y(0.92), "error stays", ORANGE, 11, italic=False, anchor="end"))
    labs = [("P only: fast, but a steady error is left", ORANGE), ("PI: error removed, but more overshoot", RED), ("PID: error removed and well damped", BLUE)]
    for i, (lab, col) in enumerate(labs):
        y = 30 + i * 18
        o.append(line(330, y, 356, y, f'stroke="{col}" stroke-width="2.5"')); o.append(ctext(362, y, lab, "currentColor", 12, italic=False, anchor="start"))
    o.append(ctext(330, 84, "plant 1/((s + 1)(s + 2)), unit step", "currentColor", 11, italic=False, anchor="start"))
    write("ct6-pid", svg(660, 290, "\n".join(o)))


# ---------------------------------------------------------------------------
# Figures added in the Dec 2026 rewrite (shared helpers from content/tools/figkit.py, imported as fk so the
# older helpers above keep their own behaviour and the two older figures stay byte-identical).
# ---------------------------------------------------------------------------
import numpy as np  # noqa: E402

import figkit as fk  # noqa: E402

GRAY = fk.GRAY
TEAL = fk.TEAL


def step_tf(num, den, T=10.0, dt=0.002, every=10):
    """Unit-step response of num(s)/den(s) (proper), by RK4 on the controllable canonical form."""
    den = np.array(den, float)
    num = np.array(num, float)
    n = len(den) - 1
    num = np.concatenate([np.zeros(n + 1 - len(num)), num])
    a, b = den / den[0], num / den[0]
    d0 = b[0]
    c = b[1:] - d0 * a[1:]
    A = np.zeros((n, n))
    A[:-1, 1:] = np.eye(n - 1)
    A[-1, :] = -a[1:][::-1]
    B = np.zeros(n)
    B[-1] = 1.0
    C = c[::-1]
    x = np.zeros(n)
    out = []

    def f(x):
        return A @ x + B
    for i in range(int(round(T / dt)) + 1):
        if i % every == 0:
            out.append((i * dt, float(C @ x + d0)))
        k1 = f(x)
        k2 = f(x + dt / 2 * k1)
        k3 = f(x + dt / 2 * k2)
        k4 = f(x + dt * k3)
        x = x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return out


def logx(ox, w, wmin, wmax):
    lo, hi = math.log10(wmin), math.log10(wmax)
    return lambda om: ox + (math.log10(om) - lo) / (hi - lo) * w


def linmap(o, size, vmin, vmax, flip=False):
    if flip:
        return lambda v: o + (vmax - v) / (vmax - vmin) * size
    return lambda v: o + (v - vmin) / (vmax - vmin) * size


def bode_frame(ox, oy, w, h, wmin, wmax, ymin, ymax, yticks, ylabel, xlabels=True, zero_line=True):
    """A Bode panel: log ω axis (decade grid), linear y. Returns X, Y, parts."""
    X = logx(ox, w, wmin, wmax)
    Y = linmap(oy, h, ymin, ymax, flip=True)
    p = [fk.rbox(ox, oy, ox + w, oy + h, GRAY, width=0.8)]
    d = math.ceil(math.log10(wmin) - 1e-9)
    while 10 ** d <= wmax * 1.0001:
        x = X(10 ** d)
        p.append(fk.cline(x, oy, x, oy + h, GRAY, 0.6, "2 3"))
        if xlabels:
            v = 10 ** d
            lab = f"{v:g}" if v >= 0.001 else f"{v:.0e}"
            p.append(fk.note(x, oy + h + 13, lab, 11))
        d += 1
    for v, lab in yticks:
        p.append(fk.cline(ox, Y(v), ox + w, Y(v), GRAY, 0.6, "2 3"))
        p.append(fk.note(ox - 5, Y(v), lab, 11, anchor="end"))
    if zero_line and ymin < 0 < ymax:
        p.append(fk.cline(ox, Y(0), ox + w, Y(0), fk.CC, 1.0))
    p.append(fk.note(ox - 5, oy - 9, ylabel, 11, anchor="start"))
    return X, Y, p


def xmark(x, y, color=fk.CC, r=5, width=2.2):
    return fk.cline(x - r, y - r, x + r, y + r, color, width) + fk.cline(x - r, y + r, x + r, y - r, color, width)


def omark(x, y, color=fk.CC, r=5):
    return fk.circle(x, y, r, color, width=2.0)


def splane(ox, oy, w, h, smin, smax, wmin, wmax, labels=True):
    """s-plane axes inside the box (ox, oy, w, h). Returns X, Y, parts."""
    X = linmap(ox, w, smin, smax)
    Y = linmap(oy, h, wmin, wmax, flip=True)
    p = [fk.cline(X(smin), Y(0), X(smax) + 4, Y(0), fk.CC, 1.1), fk.arrow_head(X(smax) + 8, Y(0), "right"),
         fk.cline(X(0), Y(wmin), X(0), Y(wmax) - 4, fk.CC, 1.1), fk.arrow_head(X(0), Y(wmax) - 8, "up")]
    if labels:
        p.append(fk.note(X(smax) + 8, Y(0) + 13, "σ", 12, anchor="end", italic=True))
        p.append(fk.note(X(0) + 6, Y(wmax) - 6, "jω", 12, anchor="start", italic=True))
    return X, Y, p


def polyline(pts, color=fk.CC, width=2.2, dash=None):
    return fk.poly(pts, color, width, dash)


def legend(x, y, items, gap=18, size=12):
    out = []
    for k, (lab, col, dash) in enumerate(items):
        yy = y + k * gap
        out.append(fk.cline(x, yy, x + 26, yy, col, 2.6, dash))
        out.append(fk.note(x + 32, yy, lab, size, anchor="start"))
    return "\n".join(out)


def time_frame(ox, oy, w, h, tmax, ymin, ymax, yticks=(), xticks=(), ylabel="c(t)", xlabel="t (s)"):
    X = linmap(ox, w, 0, tmax)
    Y = linmap(oy, h, ymin, ymax, flip=True)
    y0 = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    p = [fk.cline(X(0), y0, X(tmax) + 6, y0, fk.CC, 1.2), fk.arrow_head(X(tmax) + 10, y0, "right"),
         fk.cline(X(0), Y(ymin), X(0), Y(ymax) - 6, fk.CC, 1.2), fk.arrow_head(X(0), Y(ymax) - 10, "up"),
         fk.note(X(0) + 7, Y(ymax) - 8, ylabel, 12, anchor="start")]
    if xlabel:
        p.append(fk.note(X(tmax) + 16, y0, xlabel, 11, anchor="start"))
    for v, lab in yticks:
        p.append(fk.cline(X(0) - 3, Y(v), X(0) + 3, Y(v), fk.CC, 1.1))
        p.append(fk.note(X(0) - 6, Y(v), lab, 11, anchor="end"))
    for v, lab in xticks:
        p.append(fk.cline(X(v), y0 - 3, X(v), y0 + 3, fk.CC, 1.1))
        p.append(fk.note(X(v), y0 + 13, lab, 11))
    return X, Y, p


# ---------------- lesson 1: lead and lag ----------------

def fig_one_knob():
    o = []
    # left: root locus of K/(s(s+2))
    X, Y, p = splane(40, 30, 150, 260, -3, 1, -7, 7)
    o += p
    o.append(fk.cline(X(-2), Y(0), X(0), Y(0), BLUE, 3))
    o.append(fk.cline(X(-1), Y(-7), X(-1), Y(7), BLUE, 3))
    o.append(xmark(X(0), Y(0))); o.append(xmark(X(-2), Y(0)))
    o.append(fk.note(X(-2), Y(0) + 15, "−2", 11)); o.append(fk.note(X(-1) + 4, Y(0) + 13, "−1", 11, anchor="start"))
    for k, col in ((4, GREEN), (40, RED)):
        wd = math.sqrt(k - 1)
        o.append(fk.dot(X(-1), Y(wd), 5, col)); o.append(fk.dot(X(-1), Y(-wd), 5, col))
    o.append(fk.note(X(-1) - 9, Y(math.sqrt(3)), "K = 4", 11, anchor="end", color=GREEN))
    o.append(fk.note(X(-1) - 9, Y(math.sqrt(39)), "K = 40", 11, anchor="end", color=RED))
    o.append(fk.note(115, 312, "Turning K only slides the poles", 11))
    o.append(fk.note(115, 327, "up and down the line σ = −1", 11))
    # right: step responses
    X2, Y2, p2 = time_frame(300, 40, 330, 210, 6, 0, 1.7, [(1, "1"), (0.5, "0.5"), (1.5, "1.5")], [(2, "2"), (4, "4")])
    o += p2
    o.append(fk.cline(X2(0), Y2(1), X2(6), Y2(1), GRAY, 1, "5 4"))
    for k, col in ((4, GREEN), (40, RED)):
        pts = step_tf([k], [1, 2, k], T=6)
        o.append(polyline([(X2(t), Y2(v)) for t, v in pts], col))
    o.append(legend(300, 285, [("K = 4: ζ = 0.5, overshoot 16%, but ramp error 0.5", GREEN, None),
                               ("K = 40: ramp error 0.05, but ζ = 0.16, overshoot 60%", RED, None)]))
    o.append(fk.note(470, 18, "Plant K/(s(s + 2)), unity feedback, unit step", 12, weight="600"))
    write("ct6-one-knob", svg(720, 340, "\n".join(o)))


def fig_rc_networks():
    o = []
    # lead network (left)
    top, bot = 80, 190
    o.append(fk.note(180, 22, "Lead network", 14, weight="600", color=BLUE))
    o.append(fk.circle(30, top, 4)); o.append(fk.circle(30, bot, 4))
    o.append(fk.note(18, (top + bot) / 2, "vᵢ", 14, italic=True))
    o.append(fk.cline(34, top, 90, top))
    # parallel R1 || C between x = 90 and x = 230
    o.append(fk.cline(90, top - 25, 90, top + 25)); o.append(fk.cline(230, top - 25, 230, top + 25))
    o.append(fk.cline(90, top + 25, 120, top + 25)); o.append(fk.resistor_h(120, 200, top + 25)); o.append(fk.cline(200, top + 25, 230, top + 25))
    o.append(fk.cline(90, top - 25, 155, top - 25)); o.append(fk.cap_h(160, top - 25)); o.append(fk.cline(165, top - 25, 230, top - 25))
    o.append(fk.note(160, top + 45, "R₁", 13, italic=True)); o.append(fk.note(160, top - 47, "C", 13, italic=True))
    o.append(fk.cline(230, top, 330, top)); o.append(fk.dot(280, top))
    o.append(fk.cline(280, top, 280, 115)); o.append(fk.resistor_v(280, 115, 165)); o.append(fk.cline(280, 165, 280, bot))
    o.append(fk.note(296, 140, "R₂", 13, anchor="start", italic=True))
    o.append(fk.cline(34, bot, 330, bot)); o.append(fk.dot(280, bot))
    o.append(fk.circle(334, top, 4)); o.append(fk.circle(334, bot, 4))
    o.append(fk.note(350, (top + bot) / 2, "v₀", 14, italic=True))
    o.append(fk.note(180, 220, "low ω: C open, R₁ and R₂ divide: gain R₂/(R₁ + R₂)", 11))
    o.append(fk.note(180, 236, "high ω: C shorts R₁: gain 1   (passes high ω more)", 11))
    # lag network (right)
    dx = 390
    o.append(fk.note(dx + 160, 22, "Lag network", 14, weight="600", color=RED))
    o.append(fk.circle(dx + 20, top, 4)); o.append(fk.circle(dx + 20, bot, 4))
    o.append(fk.note(dx + 8, (top + bot) / 2, "vᵢ", 14, italic=True))
    o.append(fk.cline(dx + 24, top, dx + 70, top)); o.append(fk.resistor_h(dx + 70, dx + 150, top)); o.append(fk.cline(dx + 150, top, dx + 290, top))
    o.append(fk.note(dx + 110, top - 18, "R₁", 13, italic=True))
    o.append(fk.dot(dx + 230, top))
    o.append(fk.cline(dx + 230, top, dx + 230, 98)); o.append(fk.resistor_v(dx + 230, 98, 140)); o.append(fk.cline(dx + 230, 140, dx + 230, 160))
    o.append(fk.cap_v(dx + 230, 165)); o.append(fk.cline(dx + 230, 170, dx + 230, bot))
    o.append(fk.note(dx + 246, 119, "R₂", 13, anchor="start", italic=True)); o.append(fk.note(dx + 248, 165, "C", 13, anchor="start", italic=True))
    o.append(fk.cline(dx + 24, bot, dx + 290, bot)); o.append(fk.dot(dx + 230, bot))
    o.append(fk.circle(dx + 294, top, 4)); o.append(fk.circle(dx + 294, bot, 4))
    o.append(fk.note(dx + 310, (top + bot) / 2, "v₀", 14, italic=True))
    o.append(fk.note(dx + 160, 220, "low ω: C open, no current: gain 1", 11))
    o.append(fk.note(dx + 160, 236, "high ω: C short: gain R₂/(R₁ + R₂)   (passes low ω more)", 11))
    write("ct6-rc-networks", svg(720, 250, "\n".join(o)))


def fig_opamp():
    o = []
    y = 110
    # input impedance Z1 = R1 || C1
    o.append(fk.circle(24, y, 4)); o.append(fk.note(14, y - 18, "vᵢ", 14, italic=True))
    o.append(fk.cline(28, y, 60, y))
    o.append(fk.cline(60, y - 22, 60, y + 22)); o.append(fk.cline(170, y - 22, 170, y + 22))
    o.append(fk.cline(60, y + 22, 80, y + 22)); o.append(fk.resistor_h(80, 150, y + 22)); o.append(fk.cline(150, y + 22, 170, y + 22))
    o.append(fk.cline(60, y - 22, 110, y - 22)); o.append(fk.cap_h(115, y - 22)); o.append(fk.cline(120, y - 22, 170, y - 22))
    o.append(fk.note(115, y + 42, "R₁", 13, italic=True)); o.append(fk.note(115, y - 42, "C₁", 13, italic=True))
    o.append(fk.note(115, y + 62, "Z₁", 12, color=BLUE))
    o.append(fk.cline(170, y, 230, y)); o.append(fk.dot(210, y))
    # op-amp triangle: inverting input at (230, y), non-inverting at (230, y + 40)
    o.append(fk.polygon([(230, y - 25), (230, y + 65), (310, y + 20)]))
    o.append(fk.note(240, y, "−", 14)); o.append(fk.note(240, y + 40, "+", 14))
    o.append(fk.cline(215, y + 40, 230, y + 40)); o.append(fk.cline(215, y + 40, 215, y + 60)); o.append(fk.ground(215, y + 60))
    o.append(fk.cline(310, y + 20, 360, y + 20)); o.append(fk.dot(340, y + 20))
    # feedback Z2 = R2 || C2 above
    fy = 40
    o.append(fk.cline(210, y, 210, fy)); o.append(fk.cline(340, y + 20, 340, fy))
    o.append(fk.cline(210, fy, 230, fy)); o.append(fk.cline(320, fy, 340, fy))
    o.append(fk.cline(230, fy - 16, 230, fy + 16)); o.append(fk.cline(320, fy - 16, 320, fy + 16))
    o.append(fk.cline(230, fy + 16, 245, fy + 16)); o.append(fk.resistor_h(245, 305, fy + 16)); o.append(fk.cline(305, fy + 16, 320, fy + 16))
    o.append(fk.cline(230, fy - 16, 270, fy - 16)); o.append(fk.cap_h(275, fy - 16)); o.append(fk.cline(280, fy - 16, 320, fy - 16))
    o.append(fk.note(350, fy + 16, "R₂", 13, anchor="start", italic=True)); o.append(fk.note(350, fy - 16, "C₂", 13, anchor="start", italic=True))
    o.append(fk.note(222, fy - 22, "Z₂", 12, anchor="end", color=RED))
    # sign changer
    o.append(fk.tbox(380, y - 2, 500, y + 42, ["second op-amp", "gain −R₄/R₃"]))
    o.append(fk.vec(360, y + 20, 380, y + 20, fk.CC, 1.4, head=7))
    o.append(fk.cline(500, y + 20, 530, y + 20)); o.append(fk.circle(534, y + 20, 4)); o.append(fk.note(552, y + 20, "v₀", 14, italic=True))
    o.append(fk.note(330, 200, "first stage: v/vᵢ = −Z₂/Z₁ = −(R₂/R₁)·(1 + R₁C₁s)/(1 + R₂C₂s)", 12))
    o.append(fk.note(330, 220, "both stages: v₀/vᵢ = (R₂R₄/(R₁R₃))·(1 + R₁C₁s)/(1 + R₂C₂s)", 12, weight="600"))
    o.append(fk.note(330, 242, "lead if R₁C₁ > R₂C₂ (zero nearer the origin);  lag if R₁C₁ < R₂C₂", 12, color=PURPLE))
    write("ct6-opamp-comp", svg(660, 256, "\n".join(o)))


def lead_mag_db(om, a, T):
    return 20 * math.log10(abs((1 + 1j * a * T * om) / (1 + 1j * T * om)))


def lead_phase(om, a, T):
    return math.degrees(math.atan(a * T * om) - math.atan(T * om))


def fig_lead_bode():
    a, T = 10.0, 0.1
    wm = 1 / (T * math.sqrt(a))
    ws = [10 ** (-1 + 3 * k / 300) for k in range(301)]
    o = []
    X, Y, p = bode_frame(80, 40, 470, 150, 0.1, 100, -4, 24, [(0, "0"), (10, "10"), (20, "20")], "magnitude (dB)", xlabels=False)
    o += p
    o.append(polyline([(X(w), Y(lead_mag_db(w, a, T))) for w in ws], BLUE, 2.6))
    o.append(polyline([(X(0.1), Y(0)), (X(1), Y(0)), (X(10), Y(20)), (X(100), Y(20))], GRAY, 1.4, "6 4"))
    o.append(fk.dot(X(wm), Y(10), 4.5, PURPLE))
    o.append(fk.note(X(wm) + 10, Y(10) + 12, "10 log a = 10 dB at ωm (half-way up)", 11, anchor="start", color=PURPLE))
    o.append(fk.note(X(30), Y(20) - 10, "20 log a = 20 dB", 11, color=BLUE))
    o.append(fk.note(X(0.3), Y(0) - 10, "0 dB", 11, color=BLUE))
    X2, Y2, p2 = bode_frame(80, 225, 470, 150, 0.1, 100, -5, 65, [(0, "0°"), (30, "30°"), (54.9, "54.9°")], "phase", xlabels=True)
    o += p2
    o.append(polyline([(X2(w), Y2(lead_phase(w, a, T))) for w in ws], BLUE, 2.6))
    o.append(fk.dot(X2(wm), Y2(54.9), 4.5, PURPLE))
    o.append(fk.cline(X2(wm), Y(10), X2(wm), Y2(0), PURPLE, 1.2, "4 3"))
    o.append(fk.note(X2(wm) + 8, Y2(54.9) - 10, "φm = 54.9° at ωm = √(1 × 10) = 3.16", 11, anchor="start", color=PURPLE))
    for w, lab in ((1, "zero corner 1/(aT) = 1"), (10, "pole corner 1/T = 10")):
        o.append(fk.dot(X2(w), Y2(0), 4, fk.CC))
    o.append(fk.note(X2(1), Y2(-5) + 30, "1/(aT)", 11, color=fk.CC))
    o.append(fk.note(X2(10), Y2(-5) + 30, "1/T", 11, color=fk.CC))
    o.append(fk.note(X2(100), Y2(-5) + 30, "ω (rad/s)", 11, anchor="end"))
    o.append(fk.lines(640, 70, ["Lead network", "(1 + aTs)/(1 + Ts)", "a = 10, T = 0.1 s"], 12, color=fk.CC))
    o.append(fk.lines(640, 250, ["On a log scale", "ωm sits exactly", "half-way between", "the two corners"], 12, color=PURPLE))
    write("ct6-lead-bode", svg(720, 420, "\n".join(o)))


def fig_phi_triangle():
    o = []
    s = 40  # px per unit, drawn for a = 4: sides 4, 3, 5
    x0, y0 = 50, 200
    A, B, C = (x0, y0), (x0 + 4 * s, y0), (x0 + 4 * s, y0 - 3 * s)
    o.append(fk.polygon([A, B, C], fk.CC, PURPLE, 0.10, 2))
    o.append(fk.rbox(B[0] - 12, B[1] - 12, B[0], B[1], fk.CC, width=1.2))
    o.append(fk.path(f"M {x0 + 40} {y0} A 40 40 0 0 0 {x0 + 40 * 0.8:.1f} {y0 - 40 * 0.6:.1f}", PURPLE, 2))
    o.append(fk.note(x0 + 52, y0 - 12, "φm", 13, color=PURPLE, italic=True))
    o.append(fk.note((A[0] + B[0]) / 2, y0 + 18, "2√a   (= 4 when a = 4)", 12))
    o.append(fk.note(B[0] + 8, y0 - 1.5 * s, "a − 1   (= 3)", 12, anchor="start"))
    o.append(fk.note((A[0] + C[0]) / 2 - 18, (A[1] + C[1]) / 2 - 14, "a + 1   (= 5)", 12, anchor="end", color=BLUE))
    o.append(fk.lines(420, 60, ["tan φm = (a − 1)/(2√a)", "",
                                "hypotenuse² = (a − 1)² + 4a", "= a² + 2a + 1 = (a + 1)²", "",
                                "so sin φm = (a − 1)/(a + 1)", "a = 4: sin φm = 3/5, φm = 36.9°"], 12, anchor="start", gap=17))
    write("ct6-phi-triangle", svg(660, 240, "\n".join(o)))


def angle_arc(cx, cy, r, deg, color):
    ex, ey = cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))
    large = 1 if deg > 180 else 0
    return fk.path(f"M {cx + r:.1f} {cy:.1f} A {r} {r} 0 {large} 0 {ex:.1f} {ey:.1f}", color, 1.8)


def fig_pz_angles():
    o = []
    test = (-0.5, 2.0)
    for k, (title, zero, pole, tcol) in enumerate((("Lead: zero nearer the origin", -1, -4, BLUE),
                                                   ("Lag: pole nearer the origin", -4, -1, RED))):
        ox = 30 + k * 360
        X, Y, p = splane(ox, 40, 300, 170, -5, 0.8, -0.6, 2.6)
        o += p
        o.append(fk.note(ox + 150, 20, title, 13, weight="600", color=tcol))
        sx, sy = X(test[0]), Y(test[1])
        o.append(fk.dot(sx, sy, 4.5, fk.CC)); o.append(fk.note(sx + 8, sy - 8, "test point s₁", 11, anchor="start"))
        for (pt, kind) in ((zero, "z"), (pole, "p")):
            px, py = X(pt), Y(0)
            col = GREEN if kind == "z" else ORANGE
            o.append(fk.cline(px, py, sx, sy, col, 1.6))
            ang = math.degrees(math.atan2(test[1], test[0] - pt))
            near = pt == -1
            o.append(angle_arc(px, py, 26 if near else 40, ang, col))
            o.append(omark(px, py, GREEN) if kind == "z" else xmark(px, py, ORANGE))
            o.append(fk.note(px, py + 16, f"{pt}".replace("-", "−"), 11))
            lab = "θz" if kind == "z" else "θp"
            o.append(fk.note(px + (31 if near else 48), py - 10, lab, 12, anchor="start", color=col, italic=True))
        tz = math.degrees(math.atan2(test[1], test[0] - zero))
        tp = math.degrees(math.atan2(test[1], test[0] - pole))
        net = tz - tp
        o.append(fk.note(ox + 150, 232, f"θz = {tz:.0f}°, θp = {tp:.0f}°: angle added = θz − θp = {net:+.0f}°".replace("-", "−"), 12, weight="600", color=tcol))
        o.append(fk.note(ox + 150, 250, "positive: phase LEAD" if net > 0 else "negative: phase LAG", 12, color=tcol))
    write("ct6-pz-angles", svg(720, 266, "\n".join(o)))


def locus_points(num, den, kmax, n=1500):
    """Roots of den + K num for K from 0 to kmax (geometric steps), tracked into branches."""
    ks = [0.0] + [kmax * 10 ** (-6 + 6 * i / n) for i in range(n + 1)]
    prev = None
    branches = None
    for kk in ks:
        poly = np.polyadd(np.array(den, float), kk * np.array(num, float))
        r = np.roots(poly)
        if prev is None:
            r = sorted(r, key=lambda z: (z.real, z.imag))
            branches = [[z] for z in r]
        else:
            used, new = set(), []
            for z0 in prev:
                j = min((j for j in range(len(r)) if j not in used), key=lambda j: abs(r[j] - z0))
                used.add(j)
                new.append(r[j])
            r = new
            for b, z in zip(branches, r):
                b.append(z)
        prev = r
    return branches


def fig_rl_compare():
    o = []
    smin, smax, wmax = -12, 1.5, 11
    ppu = 13.0
    w, h = (smax - smin) * ppu, 2 * wmax * ppu
    cases = [
        ("No compensator", [1], [1, 2, 0], [], [0, -2], 400, [complex(-1, 6.245)], RED, "K = 40: ζ = 0.16"),
        ("With lead", [1, 4.417], np.polymul([1, 2, 0], [1, 17.666]), [-4.417], [0, -2, -17.666], 20000,
         [complex(-6.634, 8.150), complex(-6.399, 0)], BLUE, "ζ = 0.63, much further left"),
        ("With lag", [1, 0.1], np.polymul([1, 2, 0], [1, 0.01]), [-0.1], [0, -2, -0.01], 400,
         [complex(-0.953, 1.707), complex(-0.105, 0)], GREEN, "K = 4 kept: ζ ≈ 0.49"),
    ]
    for k, (title, num, den, zeros, poles, kmax, cl, col, lab) in enumerate(cases):
        ox = 25 + k * 235
        X, Y, p = splane(ox, 45, w, h, smin, smax, -wmax, wmax)
        o += p
        o.append(fk.note(ox + w / 2, 22, title, 13, weight="600", color=col))
        for b in locus_points(num, den, kmax):
            pts = [(X(z.real), Y(z.imag)) for z in b if smin <= z.real <= smax and abs(z.imag) <= wmax]
            if len(pts) > 1:
                o.append(polyline(pts, col, 2.4))
        for z in zeros:
            if z >= smin:
                o.append(omark(X(z), Y(0), fk.CC, 4))
        for q in poles:
            if q >= smin:
                o.append(xmark(X(q), Y(0), fk.CC, 4, 1.8))
        for c in cl:
            o.append(fk.dot(X(c.real), Y(c.imag), 5, PURPLE))
            if abs(c.imag) > 0.01:
                o.append(fk.dot(X(c.real), Y(-c.imag), 5, PURPLE))
        o.append(fk.note(ox + w / 2, 45 + h + 18, lab, 12, color=PURPLE))
        for g in (-10, -5):
            o.append(fk.note(X(g), Y(0) + 13, str(g).replace("-", "−"), 10))
        if k == 1:
            o.append(fk.note(X(smin) + 2, Y(0) - 12, "← pole at −17.7", 10, anchor="start"))
            o.append(fk.cline(X(-7.62), Y(-wmax), X(-7.62), Y(wmax), GRAY, 1, "4 4"))
        if k == 2:
            o.append(fk.note(X(-1.4), Y(-2.6), "lag pole −0.01 and", 10, anchor="end"))
            o.append(fk.note(X(-1.4), Y(-3.8), "zero −0.1: a tiny pair", 10, anchor="end"))
    o.append(fk.note(360, 45 + h + 40, "Purple dots: closed-loop poles at the design gain", 11))
    write("ct6-rl-compare", svg(720, int(45 + h + 52), "\n".join(o)))


def fig_step_compare():
    o = []
    X, Y, p = time_frame(60, 30, 520, 230, 10, 0, 1.7, [(0.5, "0.5"), (1, "1"), (1.5, "1.5")],
                         [(2, "2"), (4, "4"), (6, "6"), (8, "8")])
    o += p
    o.append(fk.cline(X(0), Y(1), X(10), Y(1), GRAY, 1, "5 4"))
    p_, z_ = 17.666, 4.417
    curves = [(step_tf([40], [1, 2, 40], T=10), RED),
              (step_tf([160, 160 * z_], np.polyadd(np.polymul([1, 2, 0], [1, p_]), [160, 160 * z_]), T=10), BLUE),
              (step_tf([4, 0.4], [1, 2.01, 4.02, 0.4], T=10), GREEN)]
    for pts, col in curves:
        o.append(polyline([(X(t), Y(v)) for t, v in pts], col, 2.3))
    o.append(legend(330, 30, [("no compensator (K = 40): 60% overshoot", RED, None),
                              ("lead: 22% overshoot, peak at 0.3 s (faster)", BLUE, None),
                              ("lag (K = 4): 22% overshoot, slower, slow tail", GREEN, None)], size=11))
    o.append(fk.note(X(8.5), Y(0.86), "slow creep to 1", 11, color=GREEN))
    o.append(fk.note(300, 296, "All three have Kv = 20 (ramp error 0.05). Plant K/(s(s + 2)), unit step.", 12))
    write("ct6-step-compare", svg(720, 310, "\n".join(o)))


def fig_lag_bode():
    b, T = 9.0, 6.0
    ws = [10 ** (-3 + 5 * k / 400) for k in range(401)]

    def G(w):
        return 40 / ((1j * w) * (1j * w + 2))

    def Gc(w):
        return (1 + 1j * w * T) / (1 + 1j * w * b * T)
    o = []
    X, Y, p = bode_frame(80, 40, 470, 150, 0.001, 100, -30, 90, [(0, "0"), (40, "40"), (80, "80")], "magnitude (dB)", xlabels=False)
    o += p
    o.append(polyline([(X(w), Y(20 * math.log10(abs(G(w))))) for w in ws if -30 <= 20 * math.log10(abs(G(w))) <= 90], GRAY, 2, "6 4"))
    o.append(polyline([(X(w), Y(20 * math.log10(abs(G(w) * Gc(w))))) for w in ws if -30 <= 20 * math.log10(abs(G(w) * Gc(w))) <= 90], RED, 2.5))
    o.append(fk.dot(X(6.17), Y(0), 4.5, GRAY)); o.append(fk.dot(X(1.70), Y(0), 4.5, RED))
    o.append(fk.note(X(6.17) + 6, Y(0) + 14, "old crossover 6.2", 11, anchor="start", color=GRAY))
    o.append(fk.note(X(1.70) - 6, Y(0) + 14, "new crossover 1.7", 11, anchor="end", color=RED))
    o.append(fk.vec(X(0.6), Y(20 * math.log10(abs(G(0.6)))), X(0.6), Y(20 * math.log10(abs(G(0.6) * Gc(0.6)))), PURPLE, 1.6, head=7))
    o.append(fk.note(X(0.9), Y(-22), "lag pushes the curve down by 20 log 9 = 19 dB", 11, anchor="end", color=PURPLE))
    X2, Y2, p2 = bode_frame(80, 225, 470, 150, 0.001, 100, -185, -85, [(-90, "−90°"), (-135, "−135°"), (-180, "−180°")], "phase", xlabels=True, zero_line=False)
    o += p2
    o.append(polyline([(X2(w), Y2(math.degrees(np.angle(G(w))))) for w in ws], GRAY, 2, "6 4"))
    o.append(polyline([(X2(w), Y2(max(-185, math.degrees(np.angle(G(w) * Gc(w)))))) for w in ws], RED, 2.5))
    o.append(fk.dot(X2(1.70), Y2(-135.4), 4.5, RED))
    o.append(fk.note(X2(1.70) + 8, Y2(-135.4) - 12, "PM ≈ 45°", 11, anchor="start", color=RED))
    o.append(fk.dot(X2(6.17), Y2(-162), 4.5, GRAY)); o.append(fk.note(X2(6.17) + 10, Y2(-150), "old PM 18°", 11, anchor="start", color=GRAY))
    zx, px = X2(1 / T), X2(1 / (b * T))
    o.append(fk.rbox(px, 225, zx, 375, PURPLE, PURPLE, 0.08, width=0.8))
    o.append(fk.note((px + zx) / 2, 360, "lag's dip", 11, color=PURPLE))
    o.append(fk.note(X2(100), 375 + 30, "ω (rad/s)", 11, anchor="end"))
    o.append(fk.lines(640, 62, ["dashed: 40/(s(s + 2))", "red: with lag", "(1 + 6s)/(1 + 54s)", "", "same gain at very low ω,", "so Kv is unchanged"], 12))
    o.append(fk.lines(640, 250, ["Zero corner 0.17 is", "a decade below the", "new crossover 1.7:", "the dip is over by", "then (only 5° left)"], 12, color=PURPLE))
    write("ct6-lag-bode", svg(740, 420, "\n".join(o)))


def fig_laglead_bode():
    ws = [10 ** (-3 + 6 * k / 480) for k in range(481)]

    def Gc(w):
        s = 1j * w
        return (1 + 10 * s) * (1 + 0.5 * s) / ((1 + 100 * s) * (1 + 0.05 * s))
    o = []
    X, Y, p = bode_frame(80, 40, 480, 130, 0.001, 1000, -25, 5, [(0, "0"), (-20, "−20")], "magnitude (dB)", xlabels=False)
    o += p
    o.append(polyline([(X(w), Y(20 * math.log10(abs(Gc(w))))) for w in ws], PURPLE, 2.5))
    o.append(polyline([(X(0.001), Y(0)), (X(0.01), Y(0)), (X(0.1), Y(-20)), (X(2), Y(-20)), (X(20), Y(0)), (X(1000), Y(0))], GRAY, 1.3, "6 4"))
    X2, Y2, p2 = bode_frame(80, 210, 480, 140, 0.001, 1000, -65, 65, [(-45, "−45°"), (0, "0°"), (45, "+45°")], "phase", xlabels=True)
    o += p2
    o.append(polyline([(X2(w), Y2(math.degrees(np.angle(Gc(w))))) for w in ws], PURPLE, 2.5))
    o.append(fk.rbox(X2(0.01), 210, X2(0.1), 350, RED, RED, 0.08, width=0.8))
    o.append(fk.rbox(X2(2), 210, X2(20), 350, BLUE, BLUE, 0.08, width=0.8))
    o.append(fk.note(X2(0.0316), 222, "lag part", 11, color=RED))
    o.append(fk.note(X2(6.32), 340, "lead part", 11, color=BLUE))
    o.append(fk.note(X2(1000), 350 + 30, "ω (rad/s)", 11, anchor="end"))
    o.append(fk.lines(650, 60, ["(1 + 10s)(1 + 0.5s)", "÷ (1 + 100s)(1 + 0.05s)", "", "corners in order:", "0.01 pole, 0.1 zero,", "2 zero, 20 pole"], 12))
    o.append(fk.lines(650, 230, ["pole before zero: lag", "zero before pole: lead", "gain 1 at both ends"], 12, color=PURPLE))
    write("ct6-laglead-bode", svg(760, 390, "\n".join(o)))


# ---------------- lesson 2: PID ----------------

def fig_pid_block():
    from bdkit import Diagram
    d = Diagram(720, 230)
    s = d.sum(95, 110, {"l": "+", "b": "−"})
    d.wire([(25, 110), s["l"]]); d.text(40, 95, "r(t)")
    d.wire([s["r"], (170, 110)], arrow=False); d.text(140, 95, "e(t)")
    d.dot(170, 110)
    bp = d.block(260, 45, "Kp", w=90); bi = d.block(260, 110, "Ki / s", w=90); bd = d.block(260, 175, "Kd s", w=90)
    d.wire([(170, 110), (170, 45), bp["l"]]); d.wire([(170, 110), bi["l"]]); d.wire([(170, 110), (170, 175), bd["l"]])
    s2 = d.sum(370, 110, {"t": "+", "l": "+", "b": "+"})
    d.wire([bp["r"], (370, 45), s2["t"]]); d.wire([bi["r"], s2["l"]]); d.wire([bd["r"], (370, 175), s2["b"]])
    g = d.block(490, 110, "Plant G(s)", w=110)
    d.wire([s2["r"], g["l"]]); d.text(420, 95, "u(t)")
    d.wire([g["r"], (690, 110)]); d.text(680, 95, "c(t)")
    d.dot(620, 110); d.wire([(620, 110), (620, 215), (95, 215), s["b"]])
    d.text(335, 33, "now", italic=False, size=11); d.text(335, 98, "past", italic=False, size=11); d.text(335, 163, "future", italic=False, size=11)
    d.text(260, 14, "PID controller", italic=False, size=13)
    d.items.append(f'<rect x="150" y="22" width="245" height="180" fill="none" stroke="{PURPLE}" stroke-width="1.2" stroke-dasharray="6 4"/>')
    write("ct6-pid-block", d.svg())


def fig_pid_actions():
    def e(t):
        if t < 2:
            return 1 - 0.3 * t
        if t < 4:
            return 0.4
        if t < 5:
            return 0.4 - 0.4 * (t - 4)
        return 0.0

    def de(t):
        if t < 2:
            return -0.3
        if 4 <= t < 5:
            return -0.4
        return 0.0
    ts = [7 * k / 700 for k in range(701)]
    integ, acc = [], 0.0
    for k, t in enumerate(ts):
        if k:
            acc += 0.5 * (e(t) + e(ts[k - 1])) * (t - ts[k - 1])
        integ.append(acc)
    rows = [("error e(t)", [e(t) for t in ts], -0.1, 1.1, fk.CC, "the gap between wish and result"),
            ("P part = Kp·e", [e(t) for t in ts], -0.1, 1.1, ORANGE, "copies the error NOW"),
            ("I part = Ki·∫e dt", integ, -0.2, 2.7, RED, "adds up the PAST; holds its value once e = 0"),
            ("D part = Kd·de/dt", [de(t) for t in ts], -0.5, 0.2, BLUE, "the slope; zero when e is constant")]
    o = []
    hh, gap = 70, 22
    for k, (name, vals, lo, hi, col, msg) in enumerate(rows):
        oy = 20 + k * (hh + gap)
        X = linmap(140, 360, 0, 7)
        Y = linmap(oy, hh, lo, hi, flip=True)
        o.append(fk.cline(X(0), Y(0), X(7) + 6, Y(0), fk.CC, 1.1)); o.append(fk.arrow_head(X(7) + 10, Y(0), "right"))
        o.append(fk.cline(X(0), oy, X(0), oy + hh, fk.CC, 1.1))
        o.append(polyline([(X(t), Y(v)) for t, v in zip(ts, vals)], col, 2.4))
        o.append(fk.note(130, oy + hh / 2, name, 12, anchor="end", color=col))
        o.append(fk.note(525, oy + hh / 2, msg, 11, anchor="start"))
        for x in (2, 4, 5):
            o.append(fk.cline(X(x), oy, X(x), oy + hh, GRAY, 0.7, "2 3"))
    X = linmap(140, 360, 0, 7)
    yb = 20 + 4 * (hh + gap) - gap + 8
    for x, lab in ((0, "0"), (2, "2"), (4, "4"), (5, "5"), (7, "t (s)")):
        o.append(fk.note(X(x), yb, lab, 11))
    o.append(fk.note(X(1), 14, "falling", 10, color=GRAY)); o.append(fk.note(X(3), 14, "stuck at 0.4", 10, color=GRAY))
    o.append(fk.note(X(6), 14, "gone", 10, color=GRAY))
    write("ct6-pid-actions", svg(800, yb + 12, "\n".join(o)))


def fig_integral_why():
    o = []
    ts = [2 * k / 400 for k in range(401)]
    X, Y, p = time_frame(55, 35, 270, 200, 2, 0, 1.2, [(0.8, "0.8"), (1, "1")], [(1, "1"), (2, "2")], "speed c(t)")
    o += p
    o.append(fk.cline(X(0), Y(1), X(2), Y(1), GRAY, 1, "5 4"))
    o.append(polyline([(X(t), Y(0.8 * (1 - math.exp(-5 * t)))) for t in ts], ORANGE, 2.4))
    o.append(polyline([(X(t), Y(1 - math.exp(-4 * t))) for t in ts], BLUE, 2.4))
    o.append(fk.note(X(1.3), Y(0.72), "P only: stops at 0.8", 11, color=ORANGE))
    o.append(fk.note(X(1.3), Y(1.08), "PI: reaches 1", 11, color=BLUE))
    o.append(fk.vec(X(1.9), Y(1), X(1.9), Y(0.8), ORANGE, 1.4, head=6)); o.append(fk.vec(X(1.9), Y(0.8), X(1.9), Y(1), ORANGE, 1.4, head=6))
    o.append(fk.note(X(1.9) - 4, Y(0.9), "error 0.2", 10, anchor="end", color=ORANGE))
    X2, Y2, p2 = time_frame(420, 35, 270, 200, 2, 0, 4.2, [(1, "1"), (4, "4")], [(1, "1"), (2, "2")], "effort u(t)")
    o += p2
    o.append(polyline([(X2(t), Y2(0.8 + 3.2 * math.exp(-5 * t))) for t in ts], ORANGE, 1.8, "6 4"))
    o.append(polyline([(X2(t), Y2(4 * math.exp(-4 * t))) for t in ts], ORANGE, 2.2))
    o.append(polyline([(X2(t), Y2(1 - math.exp(-4 * t))) for t in ts], RED, 2.2))
    o.append(polyline([(X2(t), Y2(1 + 3 * math.exp(-4 * t))) for t in ts], BLUE, 2.6))
    o.append(fk.note(X2(0.45), Y2(2.5), "PI total u", 11, anchor="start", color=BLUE))
    o.append(fk.note(X2(1.25), Y2(1.35), "I part climbs to 1 and stays", 11, color=RED))
    o.append(fk.note(X2(1.5), Y2(0.38), "P part fades to 0", 11, color=ORANGE))
    o.append(fk.note(X2(0.9), Y2(3.7), "dashed: P only, u settles at 0.8,", 10, anchor="start", color=ORANGE))
    o.append(fk.note(X2(0.9), Y2(3.7) + 13, "which needs e = 0.2", 10, anchor="start", color=ORANGE))
    o.append(fk.note(360, 288, "Car speed 1/(s + 1) at unit target. P only: Kp = 4. PI: Kp = 4, Ki = 4.", 12))
    o.append(fk.note(360, 306, "In the end the integral alone supplies the effort, so the error can be zero.", 12, weight="600"))
    write("ct6-integral-why", svg(750, 320, "\n".join(o)))


def fig_pd_damping():
    o = []
    X, Y, p = splane(40, 30, 250, 250, -3, 0.6, -2.5, 2.5)
    o += p
    r = 2.0
    o.append(fk.path(f"M {X(0):.1f} {Y(r):.1f} A {X(0) - X(-r):.1f} {Y(-r) - Y(0):.1f} 0 0 0 {X(0):.1f} {Y(-r):.1f}", GRAY, 1.2, dash="5 4"))
    b = complex(-0.5, math.sqrt(4 - 0.25))
    a = complex(-1.5, math.sqrt(4 - 2.25))
    for z, col in ((b, RED), (a, BLUE)):
        o.append(xmark(X(z.real), Y(z.imag), col, 6, 2.6)); o.append(xmark(X(z.real), Y(-z.imag), col, 6, 2.6))
    for sgn in (1, -1):
        o.append(fk.path(f"M {X(b.real):.1f} {Y(sgn * b.imag):.1f} A {X(0) - X(-r):.1f} {Y(-r) - Y(0):.1f} 0 0 {0 if sgn > 0 else 1} "
                         f"{X(a.real):.1f} {Y(sgn * a.imag):.1f}", PURPLE, 2))
    o.append(omark(X(-2), Y(0), GREEN, 5))
    o.append(fk.note(X(-2), Y(0) + 16, "PD zero −2", 11, color=GREEN))
    o.append(fk.note(X(0) + 8, Y(b.imag) - 14, "before: ζ = 0.25", 11, anchor="start", color=RED))
    o.append(fk.note(X(a.real) - 8, Y(a.imag) - 12, "after: ζ = 0.75", 11, anchor="end", color=BLUE))
    o.append(fk.note(165, 300, "same circle, radius ωn = 2", 11, color=GRAY))
    X2, Y2, p2 = time_frame(390, 40, 290, 220, 6, 0, 1.6, [(0.5, "0.5"), (1, "1"), (1.5, "1.5")], [(2, "2"), (4, "4")])
    o += p2
    o.append(fk.cline(X2(0), Y2(1), X2(6), Y2(1), GRAY, 1, "5 4"))
    o.append(polyline([(X2(t), Y2(v)) for t, v in step_tf([4], [1, 1, 4], T=6)], RED, 2.4))
    o.append(polyline([(X2(t), Y2(v)) for t, v in step_tf([2, 4], [1, 3, 4], T=6)], BLUE, 2.4))
    o.append(legend(450, 290, [("4/(s(s + 1)) alone: 44% overshoot", RED, None), ("with PD 1 + 0.5s: 8% overshoot", BLUE, None)], size=11))
    write("ct6-pd-damping", svg(740, 330, "\n".join(o)))


def fig_pid_four():
    o = []
    cases = [("P: Kp = 10", [10], [1, 3, 12], ORANGE, "steady error 1/6"),
             ("PI: Kp = 10, Ki = 8", [10, 8], [1, 3, 12, 8], RED, "error gone, more overshoot"),
             ("PD: Kp = 10, Kd = 4", [4, 10], [1, 7, 12], GREEN, "no overshoot, error stays 1/6"),
             ("PID: all three", [4, 10, 8], [1, 7, 12, 8], BLUE, "error gone and well damped")]
    for k, (title, num, den, col, msg) in enumerate(cases):
        ox = 50 + (k % 2) * 350
        oy = 40 + (k // 2) * 215
        X, Y, p = time_frame(ox, oy, 270, 120, 6, 0, 1.4, [(1, "1"), (0.833, "")], [(2, "2"), (4, "4")])
        o += p
        o.append(fk.cline(X(0), Y(1), X(6), Y(1), GRAY, 1, "5 4"))
        o.append(fk.cline(X(0), Y(0.833), X(6), Y(0.833), GRAY, 0.8, "2 3"))
        o.append(polyline([(X(t), Y(v)) for t, v in step_tf([10], [1, 3, 12], T=6)], GRAY, 1.4, "6 4"))
        o.append(polyline([(X(t), Y(v)) for t, v in step_tf(num, den, T=6)], col, 2.5))
        o.append(fk.note(ox + 135, oy - 18, title, 13, weight="600", color=col))
        o.append(fk.note(ox + 135, oy + 158, msg, 11, color=col))
    o.append(fk.note(370, 436, "Plant 1/((s + 1)(s + 2)), unit step. Grey dashed: P only, for comparison. Dotted line: 0.833.", 11))
    write("ct6-pid-four", svg(740, 450, "\n".join(o)))


def fig_dkick_noise():
    o = []
    # left: derivative kick
    X, Y, p = time_frame(50, 30, 260, 90, 4, -0.1, 1.3, [(1, "1")], [(1, "1")], "r(t)")
    o += p
    o.append(polyline([(X(0), Y(0)), (X(1), Y(0)), (X(1), Y(1)), (X(4), Y(1))], fk.CC, 2.2))
    X2, Y2, p2 = time_frame(50, 160, 260, 120, 4, -0.1, 1.3, [], [(1, "1")], "D part")
    o += p2
    o.append(polyline([(X2(0), Y2(0)), (X2(0.98), Y2(0)), (X2(1.0), Y2(1.25)), (X2(1.03), Y2(0)), (X2(4), Y2(0))], RED, 2.4))
    o.append(fk.note(X2(1.15), Y2(1.15), "a huge spike: 'derivative kick'", 11, anchor="start", color=RED))
    o.append(fk.note(180, 312, "a sudden change of set-point makes", 11))
    o.append(fk.note(180, 327, "de/dt jump: the actuator gets a hammer blow", 11))
    # right: noise
    ts = [4 * k / 1600 for k in range(1601)]
    X3, Y3, p3 = time_frame(420, 30, 260, 90, 4, -0.1, 1.3, [(1, "1")], [], "e(t) with noise")
    o += p3
    o.append(polyline([(X3(t), Y3(math.exp(-t) + 0.03 * math.sin(40 * t))) for t in ts], fk.CC, 1.8))
    X4, Y4, p4 = time_frame(420, 160, 260, 120, 4, -1.6, 1.6, [], [], "D part", "")
    o += p4
    o.append(polyline([(X4(t), Y4(-math.exp(-t) + 1.2 * math.cos(40 * t))) for t in ts], BLUE, 1.6))
    o.append(polyline([(X4(t), Y4(-math.exp(-t))) for t in ts], fk.CC, 1.4, "5 4"))
    o.append(fk.note(550, 312, "a ripple too small to see in e is", 11))
    o.append(fk.note(550, 327, "multiplied by its frequency ω in de/dt", 11))
    write("ct6-dkick-noise", svg(740, 340, "\n".join(o)))


def fig_onoff():
    o = []
    # left: relay with hysteresis
    X = linmap(60, 220, 19, 25)
    Y = linmap(40, 170, -0.2, 1.3, flip=True)
    o.append(fk.cline(X(19), Y(0), X(25) + 6, Y(0), fk.CC, 1.1)); o.append(fk.arrow_head(X(25) + 10, Y(0), "right"))
    o.append(fk.cline(X(19), Y(-0.2), X(19), Y(1.3) - 6, fk.CC, 1.1)); o.append(fk.arrow_head(X(19), Y(1.3) - 10, "up"))
    o.append(fk.note(X(25) + 10, Y(0) + 16, "room °C", 11, anchor="end")); o.append(fk.note(X(19) + 6, Y(1.3) - 6, "heater", 11, anchor="start"))
    o.append(fk.note(X(19) - 6, Y(1), "ON", 11, anchor="end")); o.append(fk.note(X(19) - 6, Y(0), "OFF", 11, anchor="end"))
    o.append(fk.poly([(X(19.2), Y(1)), (X(23), Y(1))], RED, 2.6)); o.append(fk.vec(X(23), Y(1), X(23), Y(0) - 3, RED, 2.2, head=8))
    o.append(fk.poly([(X(24.8), Y(0)), (X(21), Y(0))], BLUE, 2.6)); o.append(fk.vec(X(21), Y(0), X(21), Y(1) + 3, BLUE, 2.2, head=8))
    o.append(fk.vec(X(21.6), Y(1) - 10, X(22.4), Y(1) - 10, RED, 1.4, head=6)); o.append(fk.vec(X(22.4), Y(0) + 10, X(21.6), Y(0) + 10, BLUE, 1.4, head=6))
    o.append(fk.note(X(23), Y(0) + 16, "23", 11)); o.append(fk.note(X(21), Y(0) + 16, "21", 11))
    o.append(fk.note(X(22), Y(0.5), "dead band", 11, color=PURPLE))
    o.append(fk.note(170, 258, "warming: stays ON up to 23 °C", 11, color=RED))
    o.append(fk.note(170, 274, "cooling: stays OFF down to 21 °C", 11, color=BLUE))
    # right: temperature with time
    pts = [(0, 18), (10, 23), (18, 21), (22, 23), (30, 21), (34, 23), (40, 21.5)]
    X2, Y2, p2 = time_frame(390, 40, 300, 150, 40, 17, 24.5, [(21, "21"), (22, "22"), (23, "23"), (18, "18")],
                            [(10, "10"), (20, "20"), (30, "30")], "room °C", "t (min)")
    o += p2
    o.append(fk.cline(X2(0), Y2(23), X2(40), Y2(23), GRAY, 0.9, "4 4")); o.append(fk.cline(X2(0), Y2(21), X2(40), Y2(21), GRAY, 0.9, "4 4"))
    o.append(fk.cline(X2(0), Y2(22), X2(40), Y2(22), PURPLE, 0.9, "2 3"))
    o.append(polyline([(X2(t), Y2(v)) for t, v in pts], ORANGE, 2.4))
    o.append(fk.note(X2(40) + 4, Y2(22), "set 22", 10, anchor="start", color=PURPLE))
    yb = 235
    on = [(0, 10), (18, 22), (30, 34)]
    o.append(fk.note(X2(0) - 6, yb, "heater", 11, anchor="end"))
    o.append(fk.rbox(X2(0), yb - 8, X2(40), yb + 8, GRAY, width=0.8))
    for a, b in on:
        o.append(fk.rbox(X2(a), yb - 8, X2(b), yb + 8, RED, RED, 0.55, width=0.8))
    o.append(fk.note(X2(14), yb + 22, "ON 4 min (+0.5 °C/min), OFF 8 min (−0.25 °C/min)", 11))
    write("ct6-onoff", svg(770, 290, "\n".join(o)))


def fig_pi_pd_pz():
    o = []
    panels = [("Lag", [(-0.6, "x"), (-2.4, "o")], RED), ("PI", [(0, "x"), (-2.4, "o")], RED),
              ("Lead", [(-1.0, "o"), (-4.0, "x")], BLUE), ("PD", [(-1.0, "o")], BLUE)]
    for k, (title, pz, col) in enumerate(panels):
        ox = 25 + k * 175 + (20 if k >= 2 else 0)
        X, Y, p = splane(ox, 55, 140, 90, -5, 0.6, -1, 1, labels=False)
        o += p
        o.append(fk.note(ox + 70, 30, title, 14, weight="600", color=col))
        for v, kind in pz:
            o.append(xmark(X(v), Y(0), col, 6, 2.4) if kind == "x" else omark(X(v), Y(0), col, 6))
        if title == "PD":
            o.append(fk.note(X(-5) + 2, Y(0) - 16, "← pole gone to −∞", 10, anchor="start", color=col))
    o.append(fk.vec(150, 165, 205, 165, RED, 1.6, head=7)); o.append(fk.note(178, 182, "pole slides", 10, color=RED)); o.append(fk.note(178, 196, "to the origin", 10, color=RED))
    o.append(fk.vec(520, 165, 575, 165, BLUE, 1.6, head=7)); o.append(fk.note(548, 182, "pole slides", 10, color=BLUE)); o.append(fk.note(548, 196, "far to the left", 10, color=BLUE))
    o.append(fk.note(180, 226, "PI = Kp(s + Ki/Kp)/s: a lag with endless low-ω gain", 11, color=RED))
    o.append(fk.note(545, 226, "PD = Kp(1 + Td s): a lead with no top limit", 11, color=BLUE))
    write("ct6-pi-pd-pz", svg(740, 240, "\n".join(o)))


FIGS = {"ct6-leadlag": fig_leadlag, "ct6-pid": fig_pid,
        "ct6-one-knob": fig_one_knob, "ct6-rc-networks": fig_rc_networks, "ct6-opamp-comp": fig_opamp,
        "ct6-lead-bode": fig_lead_bode, "ct6-phi-triangle": fig_phi_triangle, "ct6-pz-angles": fig_pz_angles,
        "ct6-rl-compare": fig_rl_compare, "ct6-step-compare": fig_step_compare, "ct6-lag-bode": fig_lag_bode,
        "ct6-laglead-bode": fig_laglead_bode,
        "ct6-pid-block": fig_pid_block, "ct6-pid-actions": fig_pid_actions, "ct6-integral-why": fig_integral_why,
        "ct6-pd-damping": fig_pd_damping, "ct6-pid-four": fig_pid_four, "ct6-dkick-noise": fig_dkick_noise,
        "ct6-onoff": fig_onoff, "ct6-pi-pd-pz": fig_pi_pd_pz}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
