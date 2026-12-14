"""Concept figures for emotional intelligence.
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


def box(o, x, y, w, h, t1, t2, col):
    o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="10" stroke="%s" fill="%s" fill-opacity="0.08" stroke-width="1.8"/>' % (x, y, w, h, col, col))
    o.append(ctext(x + w / 2, y + 24, t1, col, 13, italic=False, weight="600"))
    o.append(ctext(x + w / 2, y + 44, t2, "currentColor", 12, italic=False))


def gs1():
    o = []
    o.append(ctext(160, 30, "about YOURSELF", BLUE, 14, italic=False, weight="600"))
    o.append(ctext(500, 30, "about OTHERS", GREEN, 14, italic=False, weight="600"))
    box(o, 40, 50, 240, 60, "1. Self-awareness", "know what you feel and why", BLUE)
    box(o, 40, 125, 240, 60, "2. Self-regulation", "manage those feelings", BLUE)
    box(o, 40, 200, 240, 60, "3. Motivation", "drive from inside", BLUE)
    box(o, 380, 80, 240, 60, "4. Empathy", "sense what others feel", GREEN)
    box(o, 380, 170, 240, 60, "5. Social skills", "handle relationships", GREEN)
    o.append(ctext(330, 292, "Goleman's five components; later grouped as four domains: self-awareness, self-management,", "currentColor", 12, italic=False))
    o.append(ctext(330, 310, "social awareness and relationship management", "currentColor", 12, italic=False))
    write("gs1-goleman", svg(660, 322, "\n".join(o)))


def rbox(o, x, y, w, h, col, t1, t2=None, size=13):
    o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="10" stroke="%s" fill="%s" fill-opacity="0.08" stroke-width="1.8"/>' % (x, y, w, h, col, col))
    if t2:
        o.append(ctext(x + w / 2, y + h / 2 - 10, t1, col, size, italic=False, weight="600"))
        o.append(ctext(x + w / 2, y + h / 2 + 10, t2, "currentColor", 12, italic=False))
    else:
        o.append(ctext(x + w / 2, y + h / 2, t1, col, size, italic=False, weight="600"))


def gs1_hijack():
    o = []
    rbox(o, 20, 130, 120, 56, "currentColor", "Eyes / ears", "snake? rope?")
    rbox(o, 200, 130, 120, 56, BLUE, "Thalamus", "relay station")
    rbox(o, 430, 30, 170, 56, GREEN, "Neocortex", "looks carefully")
    rbox(o, 430, 230, 170, 56, RED, "Amygdala", "alarm: fear, anger")
    rbox(o, 650, 230, 130, 56, ORANGE, "Body reacts", "jump, shout")
    o.append(vec(140, 158, 198, 158))
    o.append(vec(320, 145, 428, 62, GREEN))
    o.append(ctext(250, 60, "HIGH ROAD: slow, accurate", GREEN, 13, italic=False, weight="600"))
    o.append(vec(320, 172, 428, 254, RED, width=3))
    o.append(ctext(250, 250, "LOW ROAD: fast, rough", RED, 13, italic=False, weight="600"))
    o.append(vec(515, 86, 515, 228, GREEN, dash=True))
    o.append(ctext(525, 158, "'it is only a rope': calms it", GREEN, 12, anchor="start"))
    o.append(vec(600, 258, 648, 258, RED))
    o.append(ctext(400, 318, "Amygdala hijack: the low road fires the body before the high road has finished looking.", "currentColor", 12, italic=False))
    write("gs1-hijack", svg(800, 334, "\n".join(o)))


def gs1_model_map():
    o = []
    o.append(ctext(400, 24, "What kind of thing is EI?", "currentColor", 15, italic=False, weight="600"))
    cols = [(30, BLUE, "ABILITY MODEL", ["Mayer, Salovey, Caruso", "EI = mental ability", "like IQ"], "MSCEIT", "right and wrong answers"),
            (290, PURPLE, "TRAIT MODEL", ["K. V. Petrides", "EI = self-perceptions,", "part of personality"], "TEIQue", "self-report"),
            (550, GREEN, "MIXED MODELS", ["Goleman, Bar-On (and Genos)", "EI = abilities +", "personality traits"], "ESCI, EQ-i, Genos", "self-report + 360-degree")]
    for x, col, title, lines, test, how in cols:
        o.append('<rect x="%d" y="44" width="220" height="150" rx="10" stroke="%s" fill="%s" fill-opacity="0.08" stroke-width="1.8"/>' % (x, col, col))
        o.append(ctext(x + 110, 68, title, col, 14, italic=False, weight="600"))
        for i, s in enumerate(lines):
            o.append(ctext(x + 110, 98 + 22 * i, s, "currentColor", 12, italic=False))
        o.append(vec(x + 110, 196, x + 110, 228, col))
        rbox(o, x, 230, 220, 56, col, test, how)
    o.append(ctext(400, 310, "Quick test: right answers = ability; rate yourself, EI as personality = trait; long mix of skills and traits = mixed", "currentColor", 12, italic=False))
    write("gs1-model-map", svg(800, 326, "\n".join(o)))


def gs1_four_branches():
    o = []
    steps = [("1. Perceiving emotions", "notice and name feelings in faces, voices, yourself", BLUE),
             ("2. Using emotions", "let the right mood help your thinking", GREEN),
             ("3. Understanding emotions", "causes, blends, how feelings change", ORANGE),
             ("4. Managing emotions", "regulate in yourself and others", RED)]
    for i, (t1, t2, col) in enumerate(steps):
        x = 30 + i * 150
        y = 250 - i * 62
        rbox(o, x, y, 300, 54, col, t1, t2, size=13)
    o.append(vec(800, 300, 800, 70, "currentColor"))
    o.append(ctext(812, 180, "more advanced", "currentColor", 12, anchor="start"))
    o.append(ctext(390, 330, "Each branch needs the ones below it. Managing is the highest branch (Mayer and Salovey).", "currentColor", 12, italic=False))
    write("gs1-four-branches", svg(920, 346, "\n".join(o)))


def gs1_reliable_valid():
    o = []
    import random
    random.seed(4)
    panels = [("Reliable, not valid", "grouped, off-centre", 45, -40, 7, ORANGE),
              ("Valid and reliable", "grouped on the centre", 0, 0, 7, GREEN),
              ("Neither", "scattered", 0, 0, 55, RED)]
    for i, (t1, t2, dx, dy, spread, col) in enumerate(panels):
        cx, cy = 130 + i * 250, 130
        for r in (90, 60, 30):
            o.append(circle(cx, cy, r))
        o.append(circle(cx, cy, 6, 'stroke="currentColor" fill="currentColor"'))
        for _ in range(7):
            x = cx + dx + random.uniform(-spread, spread)
            y = cy + dy + random.uniform(-spread, spread)
            o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x, y, col))
        o.append(ctext(cx, 244, t1, col, 14, italic=False, weight="600"))
        o.append(ctext(cx, 264, t2, "currentColor", 12, italic=False))
    o.append(ctext(380, 296, "Reliable = shots land together (consistent). Valid = they land on the true centre.", "currentColor", 12, italic=False))
    write("gs1-reliable-valid", svg(760, 312, "\n".join(o)))


def gs1_clusters():
    o = []
    cols = [(30, PURPLE, "CLUSTER A", "odd, eccentric", ["paranoid", "schizoid", "schizotypal"]),
            (290, RED, "CLUSTER B", "dramatic, emotional, erratic", ["antisocial", "borderline", "histrionic", "narcissistic"]),
            (550, BLUE, "CLUSTER C", "anxious, fearful", ["avoidant", "dependent", "obsessive-compulsive"])]
    for x, col, title, desc, items in cols:
        o.append('<rect x="%d" y="20" width="220" height="230" rx="10" stroke="%s" fill="%s" fill-opacity="0.08" stroke-width="1.8"/>' % (x, col, col))
        o.append(ctext(x + 110, 46, title, col, 15, italic=False, weight="600"))
        o.append(ctext(x + 110, 70, desc, "currentColor", 12, italic=False))
        o.append(line(x + 20, 86, x + 200, 86, DASH))
        for i, s in enumerate(items):
            o.append(ctext(x + 110, 112 + 30 * i, s, "currentColor", 13, italic=False))
    o.append(ctext(400, 276, "Not personality disorders: schizophrenia (psychotic), bipolar (mood), OCD, dissociative identity disorder", "currentColor", 12, italic=False))
    write("gs1-clusters", svg(800, 292, "\n".join(o)))


def gs1_360():
    o = []
    cx, cy = 380, 200
    rbox(o, cx - 70, cy - 28, 140, 56, BLUE, "The person", "also rates self")
    around = [(cx, 50, "Boss", "above", PURPLE, cx, cy - 30),
              (cx, 350, "Juniors", "below", GREEN, cx, cy + 30),
              (110, 200, "Peers", "beside", ORANGE, cx - 72, cy),
              (650, 200, "Peers", "beside", ORANGE, cx + 72, cy),
              (150, 80, "Other teams", "outside", RED, cx - 50, cy - 30),
              (610, 80, "Customers", "outside", RED, cx + 50, cy - 30)]
    for x, y, t1, t2, col, tx, ty in around:
        rbox(o, x - 60, y - 24, 120, 48, col, t1, t2)
        if y < cy - 40:
            sx, sy = x, y + 26
        elif y > cy + 40:
            sx, sy = x, y - 26
        else:
            sx, sy = (x + 62, y) if x < cx else (x - 62, y)
        if t1 in ("Other teams", "Customers"):
            sx, sy = (x + 40, y + 26) if x < cx else (x - 40, y + 26)
        o.append(vec(sx, sy, tx, ty, col))
    o.append(ctext(cx, 396, "360-degree rating: feedback from every side of the person, not only from the boss", "currentColor", 12, italic=False))
    write("gs1-360", svg(760, 412, "\n".join(o)))

FIGS = {"gs1-goleman": gs1, "gs1-hijack": gs1_hijack, "gs1-model-map": gs1_model_map,
        "gs1-four-branches": gs1_four_branches, "gs1-reliable-valid": gs1_reliable_valid,
        "gs1-clusters": gs1_clusters, "gs1-360": gs1_360}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
