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


FIGS = {"ct2-poles": fig_poles, "ct2-first": fig_first, "ct2-second": fig_second, "ct2-zeta": fig_zeta}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
