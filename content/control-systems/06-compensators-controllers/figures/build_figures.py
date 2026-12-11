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


FIGS = {"ct6-leadlag": fig_leadlag, "ct6-pid": fig_pid}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
