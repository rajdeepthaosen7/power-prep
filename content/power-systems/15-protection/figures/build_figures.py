"""Concept figures for Power Systems (protection).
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




def fig_zones():
    o = []
    y = 100
    xs = [70, 230, 420, 590]
    o.append(circle(40, y, 20)); o.append(ctext(40, y, "G", "currentColor", 12, italic=False))
    o.append(line(60, y, 650, y))
    for x in (150, 330, 510):
        o.append(f'<rect x="{x - 8}" y="{y - 8}" width="16" height="16" stroke="currentColor" fill="white" stroke-width="1.6"/>')
    o.append(circle(240, y, 14)); o.append(circle(256, y, 14)); o.append(ctext(248, y - 30, "transformer", "currentColor", 11, italic=False))
    o.append(line(420, y - 30, 420, y + 30, 'stroke="currentColor" stroke-width="5"')); o.append(ctext(420, y - 40, "bus", "currentColor", 11, italic=False))
    for x1, x2, col, lab in [(15, 165, RED, "generator zone"), (135, 345, BLUE, "transformer zone"), (315, 525, GREEN, "bus zone"), (495, 660, PURPLE, "line zone")]:
        o.append(f'<rect x="{x1}" y="{y - 52 if col in (RED, GREEN) else y - 44}" width="{x2 - x1}" height="{104 if col in (RED, GREEN) else 88}" rx="10" stroke="{col}" fill="none" stroke-width="1.6" stroke-dasharray="6 4"/>')
        o.append(ctext((x1 + x2) / 2, y + 70, lab, col, 12, italic=False))
    o.append(ctext(340, 200, "zones overlap at every breaker (small squares), so no part is left unprotected", "currentColor", 12, italic=False))
    write("c-ps15-zones", svg(680, 215, "\n".join(o)))


def fig_idmt():
    ms = [1.3 + i * 0.187 for i in range(101)]
    def curve(k, a): return [(m, min(k / (m ** a - 1), 9.8)) for m in ms]
    a = plot([curve(0.14, 0.02), curve(13.5, 1), curve(80, 2)], xmax=20.5, xmin=0, ymin=0, ymax=10, w=640, h=300,
             xlabel="PSM", ylabel="time (s)", left=55, xticks=[(10, "10"), (20, "20")],
             notes=[(10.5, 3.6, "normal inverse (IDMT)", "start"), (6.5, 1.6, "very inverse", "start"), (2.6, 0.6, "extremely inverse", "start"),
                    (4, 9.0, "higher current (plug setting multiplier) → faster trip", "start")])
    write("c-ps15-idmt", svg(690, 310, a))


def fig_mho():
    o = []
    ox, oy = 200, 250
    o.append(vec(ox - 150, oy, ox + 320, oy, "currentColor", 1.2, head=7)); o.append(vec(ox, oy + 30, ox, 15, "currentColor", 1.2, head=7))
    o.append(ctext(ox + 325, oy, "R", "currentColor", 13, anchor="start")); o.append(ctext(ox + 8, 18, "X", "currentColor", 13, anchor="start"))
    ang = math.radians(75)
    for reach, col, lab in [(110, RED, "zone 1 (80–90 % of line, instant)"), (165, ORANGE, "zone 2 (about 120 %, delayed)"), (230, BLUE, "zone 3 (backup, longer delay)")]:
        cx, cy = ox + reach / 2 * math.cos(ang), oy - reach / 2 * math.sin(ang)
        o.append(circle(cx, cy, reach / 2, f'stroke="{col}" fill="none" stroke-width="1.8"'))
        o.append(ctext(ox + 150, oy - reach * 0.95 + 40, lab, col, 12, anchor="start", italic=False))
    lx, ly = ox + 200 * math.cos(ang), oy - 200 * math.sin(ang)
    o.append(line(ox, oy, lx, ly, 'stroke="currentColor" stroke-width="2.4"')); o.append(ctext(lx - 6, ly, "line impedance", "currentColor", 11, anchor="end", italic=False))
    o.append(ctext(ox + 160, oy + 26, "mho relay: trips when the measured Z falls inside its circle", "currentColor", 12, italic=False))
    write("c-ps15-mho", svg(620, 290, "\n".join(o)))


def fig_diff():
    o = []
    y = 70
    o.append(line(20, y, 600, y))
    o.append(f'<rect x="230" y="{y - 30}" width="160" height="60" rx="6" stroke="currentColor" fill="{ORANGE}" fill-opacity="0.15" stroke-width="1.6"/>')
    o.append(ctext(310, y, "protected unit", "currentColor", 12, italic=False))
    for x in (130, 490):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="22" stroke="currentColor" fill="none" stroke-width="1.6"/>')
        o.append(ctext(x, y - 34, "CT", "currentColor", 11, italic=False))
    o.append(vec(40, y - 14, 100, y - 14, GREEN, 1.8)); o.append(ctext(70, y - 26, "I1 in", GREEN, 11, italic=False))
    o.append(vec(520, y - 14, 580, y - 14, GREEN, 1.8)); o.append(ctext(550, y - 26, "I2 out", GREEN, 11, italic=False))
    o.append(line(130, y + 22, 130, 170)); o.append(line(490, y + 22, 490, 170)); o.append(line(130, 170, 490, 170))
    o.append(line(310, 170, 310, 195)); o.append(f'<rect x="290" y="195" width="40" height="30" stroke="{RED}" fill="none" stroke-width="1.8"/>')
    o.append(ctext(310, 210, "R", RED, 13, italic=False)); o.append(line(310, 225, 310, 245))
    o.append(ctext(345, 210, "relay sees I1 − I2", RED, 12, anchor="start", italic=False))
    o.append(ctext(310, 265, "healthy or outside fault: I1 = I2, relay current 0; inside fault: I1 ≠ I2, relay trips", "currentColor", 12, italic=False))
    write("c-ps15-diff", svg(620, 280, "\n".join(o)))


FIGS = {"c-ps15-zones": fig_zones, "c-ps15-idmt": fig_idmt, "c-ps15-mho": fig_mho, "c-ps15-diff": fig_diff}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
