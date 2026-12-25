"""Figures of Measurements Ch 6 (transducers), drawn fresh and narrow enough for a phone. Run: python3 build_story.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import *  # noqa: E402,F401,F403

write = writer(os.path.dirname(os.path.abspath(__file__)))


def grid(x, y, w, h, n, color):
    """A strain gauge grid: long thin wires joined at the ends."""
    pts = []
    for k in range(n):
        yy = y + h * k / (n - 1)
        pts += [(x, yy), (x + w, yy)] if k % 2 == 0 else [(x + w, yy), (x, yy)]
    return poly(pts, color, 1.8)


def gauge():
    W, H = 420, 270
    o = [note(210, 14, "A strain gauge glued on a beam", 13, weight="bold")]
    o.append(rbox(90, 40, 330, 90, CC, GRAY, 0.3) + grid(160, 50, 100, 30, 7, RED))
    o.append(note(210, 104, "no load: length l, resistance R", 12))
    o.append(rbox(70, 134, 350, 180, CC, GRAY, 0.3) + grid(150, 145, 120, 24, 7, RED))
    o.append(vec(66, 157, 24, 157, BLUE, 3, head=11) + vec(354, 157, 396, 157, BLUE, 3, head=11))
    o.append(note(210, 196, "pulled: the wire is longer and thinner, so R rises", 12))
    o.append(note(210, 226, "strain ε = Δl / l        gauge factor G = (ΔR/R) / ε".replace("        ", ",   "), 13, weight="bold"))
    o.append(note(210, 250, "Many thin lines in series, so a tiny strain acts on a long wire.", 12))
    write("me6-gauge", svg(W, H, *o))


def lvdt_build():
    W, H = 420, 330
    o = [note(210, 14, "How an LVDT is built", 13, weight="bold")]
    for y0 in (52, 122):
        for a, b, c in ((70, 150, GREEN), (170, 250, RED), (270, 350, BLUE)):
            o.append(rbox(a, y0, b, y0 + 22, c, c, 0.35))
            for k in range(6):
                o.append(circle(a + 8 + (b - a - 16) * k / 5, y0 + 11, 5, c, c, 0.6, width=1))
    o.append(rbox(150, 84, 270, 112, CC, GRAY, 0.75, r=3) + cline(270, 98, 400, 98, CC, 3) + note(210, 98, "soft-iron core", 12))
    o.append(vec(360, 84, 400, 84, CC, 1.8) + vec(396, 112, 356, 112, CC, 1.8))
    o.append(note(110, 40, "secondary 1", 12, color=GREEN) + note(210, 40, "primary (ac)", 12, color=RED) + note(310, 40, "secondary 2", 12, color=BLUE))
    o.append(note(210, 164, "Secondaries joined back to back: output = V1 − V2", 12, weight="bold"))
    X, Y, p = axes(110, 196, 200, 84, -1, 1, 0, 1.1)
    o.append(cline(X(-1), Y(0), X(1) + 10, Y(0), CC, 1.2) + cline(X(0), Y(0), X(0), Y(1.1), GRAY, 1, "3 3"))
    o.append(poly([(X(-0.9), Y(0.95)), (X(0), Y(0)), (X(0.9), Y(0.95))], ORANGE, 2.6))
    o.append(note(X(0), Y(0) + 13, "centre: 0 V (null)", 12) + note(X(-0.86), Y(1.12), "one phase", 12) + note(X(0.86), Y(1.12), "opposite phase", 12))
    o.append(note(210, 314, "Size: how far the core moved. Phase: which way.", 12, weight="bold"))
    write("me6-lvdt", svg(W, H, *o))


def temp():
    W, H = 420, 290
    X, Y, p = axes(50, 36, 320, 180, 0, 10, 0, 1.1)
    o = [note(210, 14, "Three temperature sensors", 13, weight="bold")] + p
    o.append(note(386, Y(0) + 14, "temperature", 12, "end"))
    o.append(poly(curve(lambda t: 0.95 * math.exp(-0.62 * t) + 0.02, 0, 9.6, X, Y), BLUE, 2.6) + note(X(1.1), Y(0.95), "thermistor: R falls fast", 12, "start", BLUE) + note(X(1.1), Y(0.95) + 14, "(very sensitive, curved)", 11, "start", BLUE))
    o.append(cline(X(0), Y(0.3), X(9.6), Y(0.62), GREEN, 2.6) + note(X(9.6), Y(0.62) - 26, "platinum RTD: R rises", 12, "end", GREEN) + note(X(9.6), Y(0.62) - 12, "(almost straight)", 11, "end", GREEN))
    o.append(poly(curve(lambda t: 0.028 * t + 0.0012 * t * t, 0, 9.6, X, Y), RED, 2.6) + note(X(9.6), Y(0.47), "thermocouple:", 12, "end", RED) + note(X(9.6), Y(0.47) + 14, "small volts, its own", 11, "end", RED))
    o.append(note(210, 256, "RTD and thermistor change resistance and need a supply (passive).", 12))
    o.append(note(210, 275, "The thermocouple gives a voltage by itself (active).", 12, weight="bold"))
    write("me6-temp", svg(W, H, *o))


if __name__ == "__main__":
    gauge(); lvdt_build(); temp()
