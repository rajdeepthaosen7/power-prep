"""Figures of Measurements Ch 4 (CT and PT), drawn fresh and narrow enough for a phone. Run: python3 build_story.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import *  # noqa: E402,F401,F403

write = writer(os.path.dirname(os.path.abspath(__file__)))


def ct():
    W, H = 420, 290
    cx, cy = 210, 100
    o = [note(210, 14, "A bar-type current transformer", 13, weight="bold")]
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="46" ry="66" fill="none" stroke="{GRAY}" stroke-width="18"/>')
    o.append(cline(20, cy, 154, cy, RED, 6) + cline(174, cy, 400, cy, RED, 6))
    o.append(vec(36, cy - 18, 84, cy - 18, RED, 2) + note(20, cy - 36, "line current, 100 A", 12, "start", RED))
    o.append(note(20, cy + 20, "primary: one turn,", 12, "start", RED) + note(20, cy + 36, "the line itself", 12, "start", RED))
    o.append(note(276, 50, "ring core", 12, "start"))
    for k in range(7):
        x = 183 + 9 * k
        o.append(cline(x, cy + 50, x - 3, cy + 82, BLUE, 3))
    o.append(poly([(183, cy + 82), (150, cy + 82), (150, 220), (194, 220)], BLUE, 2) + poly([(237, cy + 50), (270, cy + 60), (270, 220), (226, 220)], BLUE, 2))
    o.append(circle(210, 220, 16) + note(210, 220, "A", 14))
    o.append(lines(280, 170, ["secondary:", "many turns,", "5 A or 1 A"], 12, "start", BLUE))
    o.append(note(210, 256, "The ammeter is almost a short circuit.", 12))
    o.append(note(210, 276, "Line current = reading × 100/5", 12, weight="bold"))
    write("me4-ct", svg(W, H, *o))


def ct_open():
    W, H = 420, 262
    o = []
    for k, (ttl, sec, res, c, rows) in enumerate((("secondary closed", 86, 12, GREEN, ["small flux,", "safe"]), ("secondary open", 0, 100, RED, ["core saturates,", "thousands of volts"]))):
        x = 24 + 206 * k
        o.append(note(x + 90, 16, ttl, 13, weight="bold"))
        b = 200
        o.append(cline(x, b, x + 180, b, CC, 1.4))
        o.append(rbox(x + 12, b - 100, x + 52, b, RED, RED, 0.45) + note(x + 32, b + 14, "primary", 11, color=RED))
        if sec:
            o.append(rbox(x + 70, b - sec, x + 110, b, BLUE, BLUE, 0.45) + note(x + 90, b + 14, "secondary", 11, color=BLUE))
        else:
            o.append(note(x + 90, b - 10, "0", 14, color=BLUE) + note(x + 90, b + 14, "secondary", 11, color=BLUE))
        o.append(rbox(x + 128, b - res, x + 168, b, c, c, 0.55) + note(x + 148, b + 14, "left over", 11, color=c))
        o.append(lines(x + 90, 40, rows, 12, color=c))
    o.append(note(210, 236, "Bars: ampere-turns. The primary bar is fixed by the line.", 12))
    o.append(note(210, 253, "What the secondary does not cancel magnetises the core.", 12, weight="bold"))
    write("me4-ct-open", svg(W, H, *o))


def ct_error():
    W, H = 420, 210
    x0, y0 = 40, 60
    o = [vec(x0, y0, 316, y0, BLUE, 2.4) + note(180, y0 - 16, "secondary ampere-turns, 500", 12, color=BLUE)]
    o.append(vec(316, y0, 316, 150, ORANGE, 2.4) + lines(326, 98, ["exciting", "ampere-turns", "250"], 12, "start", ORANGE))
    o.append(vec(x0, y0, 316, 150, RED, 2.6) + note(112, 138, "primary: √(500² + 250²) = 559", 12, color=RED))
    o.append(path(f"M {x0 + 70} {y0} A 70 70 0 0 1 {x0 + 70 * math.cos(math.atan(90 / 290)):.1f} {y0 + 70 * math.sin(math.atan(90 / 290)):.1f}", GREEN, 2.2) + note(x0 + 84, y0 + 13, "θ", 13, color=GREEN))
    o.append(note(210, 178, "The core takes a small share for itself, 90° out of step.", 12))
    o.append(note(210, 196, "So size (ratio) and direction (angle) are both a little wrong.", 12, weight="bold"))
    write("me4-ct-error", svg(W, H, *o))


def pt():
    W, H = 420, 270
    o = [note(210, 14, "CT in series, PT across the line", 13, weight="bold")]
    o.append(cline(20, 60, 90, 60, CC, 3) + coil_h(90, 150, 60, 3, RED) + cline(150, 60, 400, 60, CC, 3) + cline(20, 210, 400, 210, CC, 3))
    o.append(note(24, 44, "11 kV", 12, "start"))
    o.append(note(120, 34, "CT primary", 12, color=RED) + coil_h(90, 150, 84, 5, RED) + poly([(90, 84), (90, 112), (108, 112)], RED, 1.6) + poly([(150, 84), (150, 112), (132, 112)], RED, 1.6)
             + circle(120, 112, 12, RED) + note(120, 112, "A", 12) + note(120, 136, "5 A", 12, color=RED))
    o.append(dot(260, 60) + dot(260, 210) + cline(260, 60, 260, 92, BLUE, 1.6) + coil_v(260, 92, 176, 6, BLUE) + cline(260, 176, 260, 210, BLUE, 1.6))
    o.append(cline(274, 92, 274, 176, GRAY, 2) + cline(280, 92, 280, 176, GRAY, 2))
    o.append(path("M 294 112 a 11 11 0 0 0 0 22 a 11 11 0 0 0 0 22", BLUE) + poly([(294, 112), (340, 112), (340, 120)], BLUE, 1.6) + poly([(294, 156), (340, 156), (340, 148)], BLUE, 1.6)
             + circle(340, 134, 13, BLUE) + note(340, 134, "V", 12) + note(360, 134, "110 V", 12, "start", BLUE))
    o.append(note(250, 134, "PT", 13, "end", BLUE, "bold"))
    o.append(note(210, 238, "Never open the CT's secondary. Never short the PT's.", 12, weight="bold"))
    o.append(note(210, 256, "Line power = wattmeter reading × CT ratio × PT ratio.", 12))
    write("me4-pt", svg(W, H, *o))


if __name__ == "__main__":
    ct(); ct_open(); ct_error(); pt()
