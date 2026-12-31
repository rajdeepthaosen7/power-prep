"""Pictures of the Assam story lessons (31 Dec 2026). Run: python3 build_story.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "tools"))
from figkit import *  # noqa: E402,F401,F403

write = writer(os.path.dirname(os.path.abspath(__file__)))


def head(x, y, dx, dy, color=CC, size=9):
    """Arrow head with its tip at (x, y), pointing along (dx, dy)."""
    n = math.hypot(dx, dy) or 1
    ux, uy = dx / n, dy / n
    bx, by = x - ux * size, y - uy * size
    return (f'<polygon points="{x:.1f},{y:.1f} {bx - uy * size * 0.45:.1f},{by + ux * size * 0.45:.1f} '
            f'{bx + uy * size * 0.45:.1f},{by - ux * size * 0.45:.1f}" fill="{color}"/>')


def arr(x1, y1, x2, y2, color=CC, width=1.8, dash=None):
    return cline(x1, y1, x2, y2, color, width, dash) + head(x2, y2, x2 - x1, y2 - y1, color)


def dot(x, y, c, r=6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'


def river():
    """The trip drawn top to bottom, so that it can be read on a phone."""
    W, H = 440, 640
    x = 220
    o = [f'<path d="M {x} 44 L {x} 612" stroke="{BLUE}" stroke-width="16" stroke-opacity="0.28" fill="none"/>',
         note(100, 14, "NORTH BANK", 12, color=GRAY, weight="bold"), note(340, 14, "SOUTH BANK", 12, color=GRAY, weight="bold"),
         note(x, 34, "Sadiya (east)", 13, weight="bold"), note(x, 630, "Dhubri (west), then Bangladesh", 13, weight="bold")]
    stops = [
        (72, "Siang and Dibang join", "Lohit joins", GRAY, GRAY, None),
        (112, "", "Dhola–Sadiya bridge, 2017", RED, RED, "b1"),
        (156, "Dhemaji", "Dibrugarh", CC, CC, None),
        (156, None, None, RED, RED, "b"),
        (180, "Bogibeel bridge, 2018", "", RED, RED, None),
        (226, "Majuli (island)", "Jorhat", GREEN, CC, "i"),
        (266, "Subansiri joins", "", GRAY, GRAY, None),
        (306, "", "Golaghat, Dhansiri joins", GRAY, GRAY, None),
        (346, "", "Kaziranga", GREEN, GREEN, None),
        (386, "Tezpur, Jia Bharali joins", "Kaliabor", CC, CC, "b"),
        (410, "Kolia Bhomora bridge, 1987", "", RED, RED, None),
        (456, "North Guwahati", "Guwahati", CC, CC, "b"),
        (480, "Saraighat bridge, 1962 (first)", "Umananda, tiny island", RED, GREEN, None),
        (530, "Jogighopa, Manas joins", "Pancharatna", CC, CC, "b"),
        (554, "Naranarayan bridge, 1998", "Goalpara", RED, CC, None),
    ]
    for y, l, r, cl, cr, kind in stops:
        if l:
            o.append(note(x - 22, y, l, 13, "end", color=cl))
        if r:
            o.append(note(x + 22, y, r, 13, "start", color=cr))
        if kind == "b":
            o.append(cline(x - 16, y, x + 16, y, RED, 5))
        if kind == "b1":
            o.append(cline(x - 4, y, x + 16, y, RED, 5))
        if kind == "i":
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="20" fill="{GREEN}"/>')
    o.append(dot(x, 480, GREEN, 4))
    o.append(head(x, 596, 0, 1, BLUE, 16))
    write("gs6-river", svg(W, H, "".join(o)))


def parks():
    W, H = 460, 270
    o = [f'<path d="M 18 196 C 110 150, 190 190, 260 140 S 380 90, 440 44" fill="none" stroke="{BLUE}" stroke-width="12" stroke-opacity="0.3"/>',
         note(36, 222, "Dhubri", 12, color=GRAY), note(420, 20, "Sadiya", 12, color=GRAY), note(150, 196, "Guwahati", 12, color=GRAY),
         note(160, 14, "Bhutan and Arunachal hills", 12, color=GRAY)]
    pts = [(34, 112, "Raimona", "langur", GREEN), (92, 92, "Sikhna Jwhwlao", "joins two", GREEN), (150, 112, "Manas", "pygmy hog", GREEN),
           (206, 128, "Orang", "rhino", RED), (262, 86, "Nameri", "wood duck", PURPLE), (276, 176, "Kaziranga", "rhino", RED),
           (392, 58, "Dibru-Saikhowa", "horses", ORANGE), (418, 116, "Dehing Patkai", "rainforest", PURPLE)]
    lab = [(34, 134), (92, 60), (146, 134), (206, 92), (262, 50), (276, 196), (330, 32), (400, 138)]
    for (x, y, n, w, c), (lx, ly) in zip(pts, lab):
        o.append(dot(x, y, c))
        o.append(note(lx, ly, n, 12, color=c, weight="bold"))
        o.append(note(lx, ly + 15, w, 11))
    o.append(note(230, 256, "West: langurs. River grass: rhinos. East: rain forest.", 13))
    write("gs6-parks", svg(W, H, "".join(o)))


def bar(parts, name, foot, W=440, H=130):
    o, x, total = [], 12, W - 24
    for v, a, b, c in parts:
        w = total * v / 100
        o.append(f'<rect x="{x:.1f}" y="34" width="{w - 3:.1f}" height="44" rx="4" fill="{c}" fill-opacity="0.22" stroke="{c}" stroke-width="1.6"/>')
        o.append(note(x + w / 2 - 1, 56, a, 15, color=c, weight="bold"))
        o.append(note(x + w / 2 - 1, 20, b, 12))
        x += w
    o.append(note(W / 2, 106, foot, 13))
    write(name, svg(W, H, "".join(o)))


def power():
    W, H = 440, 220
    o = [tbox(130, 8, 310, 44, ["ASEB: one board"], CC, GRAY, 14, "bold"), note(220, 66, "December 2004: divided by job", 12)]
    for k, (n, j, w, c) in enumerate((("APGCL", "makes", "Generation", ORANGE), ("AEGCL", "carries", "Grid", RED), ("APDCL", "sells", "Distribution", BLUE))):
        x = 76 + k * 144
        o += [tbox(x - 58, 92, x + 58, 128, [n], CC, c, 15, "bold"), note(x, 146, w, 13, color=c), note(x, 166, j, 13)]
        if k < 2:
            o.append(arr(x + 60, 110, x + 84, 110))
    o.append(note(220, 200, "machine → tall towers → your fan", 13))
    write("gs6-power", svg(W, H, "".join(o)))


def deficit():
    W, H = 440, 250
    o = []
    rows = [("1. Only daily living", 5, RED, "5", "revenue deficit"), ("2. Everything we must borrow", 30, ORANGE, "30", "fiscal deficit"), ("3. Take out the old interest", 18, GREEN, "18", "primary deficit")]
    for k, (q, v, c, t, n) in enumerate(rows):
        y = 34 + k * 72
        o.append(note(10, y - 16, q, 13, "start", weight="bold"))
        w = v * 8.4
        o.append(f'<rect x="10" y="{y}" width="{w:.0f}" height="26" rx="4" fill="{c}" fill-opacity="0.3" stroke="{c}" stroke-width="1.6"/>')
        if k == 2:
            o.append(rbox(10 + w, y, 10 + 252, y + 26, GRAY, GRAY, r=4, dash="4 4", op=0.08))
            o.append(note(10 + w + 50, y + 13, "interest 12", 12, color=GRAY))
        o.append(note(276, y + 13, f"{t}  {n}", 13, "start", color=c, weight="bold"))
    o.append(note(220, 238, "Receipts 100, daily spending 105, new building 25", 12))
    write("gs6-deficit", svg(W, H, "".join(o)))


river()
parks()
bar([(20.5, "20", "farming", GREEN), (35.5, "36", "industry", ORANGE), (44, "44", "services", BLUE)], "gs6-sectors", "2025-26. But most village people live by the green part.")
bar([(36, "36", "Assam's own", GREEN), (40, "40", "share in taxes", BLUE), (24, "24", "grants", PURPLE)], "gs6-budget", "Budget 2026-27: blue and purple come from the Centre, 64.")
power()
deficit()
