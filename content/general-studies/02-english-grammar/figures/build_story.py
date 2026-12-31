"""Pictures of the English grammar story lessons (31 Dec 2026). Run: python3 build_story.py"""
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


def agree():
    W, H = 420, 170
    o = [tbox(8, 66, 118, 104, ["The prices"], CC, BLUE, 15, "bold"),
         rbox(126, 66, 294, 104, GRAY, GRAY, r=6, dash="5 4", op=0.10),
         note(210, 85, "of essential commodities", 13, color=GRAY),
         tbox(302, 66, 412, 104, ["have risen"], CC, GREEN, 15, "bold"),
         f'<path d="M 63 62 C 90 14, 330 14, 357 56" fill="none" stroke="{GREEN}" stroke-width="2"/>',
         head(357, 60, 8, 30, GREEN),
         note(210, 14, "many → many: the two must agree", 13, color=GREEN, weight="bold"),
         note(63, 122, "real subject", 12), note(210, 122, "noise: cover it", 12, color=GRAY), note(357, 122, "verb", 12),
         note(210, 152, "What has risen? The prices.", 13)]
    write("gs2-agree", svg(W, H, "".join(o)))


def times():
    W, H = 420, 330
    o = []
    x0, x1, now = 20, 330, 300

    def row(y, name, words):
        o.append(note(10, y - 34, name, 13, "start", weight="bold"))
        o.append(cline(x0, y, x1, y, GRAY, 1.4))
        o.append(cline(now, y - 14, now, y + 10, GRAY, 1.2, "3 3"))
        o.append(note(now, y + 19, "now", 11, color=GRAY))
        o.append(lines(344, y - 7, words, 12, "start"))

    dot = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>'  # noqa: E731
    row(44, "The older bead", ["fire had gone out", "when he came"])
    o += [dot(110, 44, PURPLE), dot(210, 44, BLUE), note(110, 63, "had gone", 12, color=PURPLE, weight="bold"), note(210, 63, "came", 12, color=BLUE)]
    row(124, "The bridge to now", ["I have lost", "my key"])
    o += [dot(120, 124, GREEN), f'<path d="M 120 118 C 160 92, 260 92, 296 116" fill="none" stroke="{GREEN}" stroke-width="2"/>',
          head(298, 119, 20, 16, GREEN), note(120, 143, "have lost", 12, color=GREEN, weight="bold")]
    row(204, "A line up to now", ["She has been", "working"])
    o += [f'<rect x="100" y="199" width="{now - 100}" height="10" rx="4" fill="{ORANGE}"/>', note(100, 223, "since 5 am", 12), note(200, 188, "has been working", 12, color=ORANGE, weight="bold")]
    row(284, "A line up to a past moment", ["She had been", "working, so", "she felt tired"])
    o += [f'<rect x="60" y="279" width="150" height="10" rx="4" fill="{RED}"/>', note(60, 303, "since 5 am", 12), dot(212, 284, BLUE),
          note(212, 303, "felt", 12, color=BLUE), note(135, 270, "had been working", 12, color=RED, weight="bold")]
    write("gs2-time", svg(480, H, "".join(o)))


def ladder():
    W, H = 440, 250
    o = []
    steps = [("It may happen", "rains", "will stay", GREEN), ("Only a dream", "were", "would buy", ORANGE), ("Chance is gone", "had come", "would have met", RED)]
    for k, (t, a, b, c) in enumerate(steps):
        y = 42 + k * 74
        o.append(rbox(118, y - 20, 432, y + 26, c, c, r=6, op=0.12))
        o.append(note(8, y + 3, t, 13, "start", weight="bold"))
        o.append(note(190, y + 3, a, 15, color=c, weight="bold"))
        o.append(note(350, y + 3, b, 15, color=c, weight="bold"))
        if k < 2:
            for x in (190, 350):
                o.append(arr(x, y + 30, x, y + 50))
            o.append(note(270, y + 41, "one step back", 12))
    o += [note(190, 10, "if …", 13), note(350, 10, "result", 13), note(275, 240, "Both verbs always stand on the same step.", 13)]
    write("gs2-ladder", svg(W, H, "".join(o)))


def voice():
    W, H = 430, 190
    o = [tbox(8, 20, 118, 56, ["Someone"], CC, GRAY, 14), tbox(160, 20, 270, 56, ["has picked"], CC, GREEN, 14, "bold"), tbox(312, 20, 422, 56, ["my pocket"], CC, BLUE, 14),
         tbox(8, 128, 118, 164, ["My pocket"], CC, BLUE, 14), tbox(140, 128, 290, 164, ["has been picked"], CC, GREEN, 14, "bold"), tbox(312, 128, 422, 164, ["(by someone)"], CC, GRAY, 13, dash="5 4"),
         arr(360, 60, 76, 123, BLUE), arr(64, 60, 354, 123, GRAY, 1.6, "5 4"), arr(215, 60, 215, 123, GREEN),
         note(215, 8, "active", 12), note(215, 180, "passive: has stays has", 13, color=GREEN, weight="bold")]
    write("gs2-voice", svg(W, H, "".join(o)))


def aton():
    W, H = 420, 180
    o = [f'<circle cx="70" cy="80" r="7" fill="{RED}"/>', f'<circle cx="70" cy="80" r="22" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="4 4"/>',
         cline(155, 96, 265, 96, BLUE, 4), rbox(188, 66, 232, 93, CC, BLUE, r=3, op=0.25),
         rbox(300, 48, 400, 112, GREEN, None, r=3, width=3), f'<circle cx="350" cy="82" r="11" fill="{GREEN}"/>']
    for x, w, a, b, c in ((70, "at", "at the station", "at 9 PM", RED), (210, "on", "on the platform", "on Monday", BLUE), (350, "in", "in the coach", "in May", GREEN)):
        o += [note(x, 22, w, 20, color=c, weight="bold"), note(x, 138, a, 13), note(x, 158, b, 13)]
    write("gs2-aton", svg(W, H, "".join(o)))


def venn():
    W, H = 430, 160
    c = lambda x, y, r, col: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="2"/>'  # noqa: E731
    o = [c(72, 66, 48, BLUE), c(72, 80, 22, ORANGE), note(72, 80, "A", 14, weight="bold"), note(72, 38, "B", 14, weight="bold"), note(72, 134, "All A are B", 13), note(72, 151, "some B are A", 12, color=GRAY),
         c(190, 68, 36, ORANGE), c(232, 68, 36, BLUE), note(174, 68, "A", 14, weight="bold"), note(248, 68, "B", 14, weight="bold"), note(211, 134, "Some A are B", 13),
         c(328, 68, 30, ORANGE), c(394, 68, 30, BLUE), note(328, 68, "A", 14, weight="bold"), note(394, 68, "B", 14, weight="bold"), note(361, 134, "No A is B", 13)]
    write("gs2-venn", svg(W, H, "".join(o)))


for f in (agree, times, ladder, voice, aton, venn):
    f()
