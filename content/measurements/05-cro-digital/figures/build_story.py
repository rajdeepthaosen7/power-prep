"""Figures of Measurements Ch 5 (CRO and digital meters), drawn fresh and narrow enough for a phone. Run: python3 build_story.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import *  # noqa: E402,F401,F403

write = writer(os.path.dirname(os.path.abspath(__file__)))


def crt():
    W, H = 440, 300
    y = 120
    o = [note(220, 14, "Inside the tube of a CRO", 13, weight="bold")]
    o.append(polygon([(20, y - 26), (250, y - 26), (386, y - 82), (400, y - 82), (400, y + 82), (386, y + 82), (250, y + 26), (20, y + 26)], CC, None, width=1.6))
    o.append(cline(394, y - 80, 394, y + 80, GREEN, 6))
    o.append(rbox(32, y - 12, 44, y + 12, CC, RED, 0.6) + rbox(54, y - 14, 72, y + 14, CC, GRAY, 0.5) + rbox(84, y - 14, 116, y + 14, CC, GRAY, 0.5))
    o.append(note(74, y + 42, "electron gun", 12) + note(74, y + 57, "(makes the beam)", 11))
    o.append(cline(136, y - 14, 180, y - 14, BLUE, 4) + cline(136, y + 14, 180, y + 14, BLUE, 4))
    o.append(note(168, y - 60, "Y plates: the signal", 12, color=BLUE, weight="bold") + cline(158, y - 52, 158, y - 18, BLUE, 1, "3 3"))
    o.append(rbox(200, y - 13, 236, y + 13, ORANGE, ORANGE, 0.35))
    o.append(note(218, y + 62, "X plates: the sweep", 12, color=ORANGE, weight="bold") + cline(218, y + 54, 218, y + 16, ORANGE, 1, "3 3"))
    o.append(poly([(44, y), (150, y), (392, y - 46)], PURPLE, 2) + dot(392, y - 46, 5, PURPLE))
    o.append(note(300, y - 6, "beam", 12, color=PURPLE))
    o.append(lines(360, y + 100, ["phosphor screen:", "glows where hit"], 12, color=GREEN))
    o.append(note(220, 266, "Y plates move the spot up and down, X plates left and right.", 12))
    o.append(note(220, 285, "Together they draw voltage against time.", 12, weight="bold"))
    write("me5-crt", svg(W, H, *o))


def sweep():
    W, H = 420, 390
    o = [note(210, 14, "What each pair of plates gets, and what you see", 13, weight="bold")]
    X, Y, p = axes(50, 40, 320, 60, 0, 3, -1.1, 1.1)
    o += p + [poly(curve(lambda t: math.sin(2 * math.pi * t), 0, 3, X, Y, 200), BLUE, 2.2), note(56, 32, "signal on the Y plates", 12, "start", BLUE)]
    X, Y, p = axes(50, 142, 320, 60, 0, 3, 0, 1.15)
    o += p + [note(56, 134, "saw-tooth on the X plates (time base)", 12, "start", ORANGE)]
    for k in range(3):
        o.append(cline(X(k), Y(0), X(k + 0.94), Y(1), ORANGE, 2.2) + cline(X(k + 0.94), Y(1), X(k + 1), Y(0), ORANGE, 1.6, "4 3"))
    o.append(note(X(0.35), Y(0) + 14, "sweep", 11) + note(X(1.0), Y(0) + 14, "fly back", 11))
    o.append(rbox(130, 236, 290, 336, CC, GREEN, 0.10, r=8))
    X, Y, _ = axes(134, 246, 152, 80, 0, 1, -1.1, 1.1)
    o.append(poly(curve(lambda t: math.sin(2 * math.pi * t), 0, 0.96, X, Y, 120), GREEN, 3))
    o.append(note(210, 354, "Every sweep starts at the same point of the wave (trigger),", 12))
    o.append(note(210, 372, "so the pictures fall on top of each other and stand still.", 12, weight="bold"))
    write("me5-sweep", svg(W, H, *o))


def lissajous():
    W, H = 420, 430
    o = []
    data = [("same f, 0°", 1, 1, 0, BLUE, "straight line, 45°"), ("same f, 45°", 1, 1, 45, GREEN, "ellipse"),
            ("same f, 90°", 1, 1, 90, PURPLE, "circle (equal heights)"), ("fy : fx = 1 : 2", 2, 1, 0, RED, "figure of eight")]
    for k, (ttl, fx, fy, ph, c, lab) in enumerate(data):
        cx, cy = 110 + 200 * (k % 2), 96 + 186 * (k // 2)
        r = 56
        o.append(rbox(cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8, CC, None, dash="4 4", width=1))
        pts = []
        for i in range(241):
            t = 2 * math.pi * i / 240
            pts.append((cx + r * math.sin(fx * t), cy - r * math.sin(fy * t + math.radians(ph))))
        o.append(poly(pts, c, 2.4) + note(cx, cy - r - 20, ttl, 12, weight="bold") + note(cx, cy + r + 22, lab, 12, color=c))
        if k == 1:
            y0 = r * math.sin(math.radians(45))
            o.append(cline(cx, cy - r - 8, cx, cy + r + 8, GRAY, 1, "3 3") + dot(cx, cy - y0, 4, RED) + note(cx - 8, cy - y0 - 10, "Y0", 11, "end", RED))
        if k == 3:
            o.append(dot(cx, cy - r, 4, CC) + dot(cx + r, cy - r * math.sin(math.pi / 4), 4, CC) + dot(cx + r, cy + r * math.sin(math.pi / 4), 4, CC))
    o.append(note(210, 392, "Ellipse: sin(phase) = Y0 ÷ Ymax.", 12, weight="bold"))
    o.append(note(210, 412, "Eight: touches the top once, the side twice, so fy : fx = 1 : 2.", 12, weight="bold"))
    write("me5-lissajous", svg(W, H, *o))


def dualslope():
    W, H = 420, 270
    X, Y, p = axes(50, 40, 330, 130, 0, 10, 0, 1.15)
    o = [note(210, 14, "Dual slope: up with the input, down with the reference", 12, weight="bold")] + p
    o.append(poly([(X(0), Y(0)), (X(4.5), Y(1)), (X(8.1), Y(0))], BLUE, 2.6) + poly([(X(0), Y(0)), (X(4.5), Y(0.5)), (X(6.3), Y(0))], GREEN, 2.2, "6 4"))
    o.append(cline(X(4.5), Y(0), X(4.5), Y(1.1), GRAY, 1, "4 4"))
    o.append(note(X(1.7), Y(0.72), "big input", 12, color=BLUE) + note(X(2.9), Y(0.13), "half the input", 12, color=GREEN))
    o.append(vec(X(2.2), 186, X(0.05), 186, CC, 1.2, head=7) + vec(X(2.2), 186, X(4.45), 186, CC, 1.2, head=7) + note(X(2.25), 202, "T1: always the same", 12))
    o.append(vec(X(6.3), 186, X(4.55), 186, CC, 1.2, head=7) + vec(X(6.3), 186, X(8.05), 186, CC, 1.2, head=7) + note(X(6.5), 202, "T2: measured", 12))
    o.append(note(X(6.9), Y(0.72), "same slope", 11, "start") + note(X(6.9), Y(0.72) + 14, "every time", 11, "start"))
    o.append(note(210, 232, "Twice the input climbs twice as high and needs twice the time to fall.", 11))
    o.append(note(210, 252, "Input = Vref × T2 / T1", 14, weight="bold"))
    write("me5-dualslope", svg(W, H, *o))


def digits():
    W, H = 420, 210
    o = [note(210, 14, "A 3½-digit display on its 1 V range", 13, weight="bold")]
    for k, (d, lab, c) in enumerate((("1", ["half digit:", "0 or 1"], ORANGE), ("9", ["", ""], BLUE), ("9", ["three full digits:", "0 to 9 each"], BLUE), ("9", ["", ""], BLUE))):
        x = 100 + 60 * k
        o.append(rbox(x, 36, x + 48, 104, c, c, 0.15, r=6) + note(x + 24, 71, d, 38, weight="bold"))
        o.append(lines(x + 24, 122, lab, 12, color=c))
    o.append(dot(154, 100, 4.5))
    o.append(note(350, 71, "V", 22))
    o.append(note(210, 166, "Largest number: 1.999 V. Smallest step: 0.001 V, one count.", 12))
    o.append(note(210, 186, "Resolution = one count of the last digit", 13, weight="bold"))
    write("me5-digits", svg(W, H, *o))


if __name__ == "__main__":
    crt(); sweep(); lissajous(); dualslope(); digits()
