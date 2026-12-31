"""Figures of the lesson on stepper, servo and brushless motors (em7-stepper). Run: python3 build_stepper.py"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from notekit import (BLUE, GREEN, INK, ORANGE, PURPLE, RED, arc, arrow, axes, box, circle, curve, dot,  # noqa: E402
                     line, lines, pol, poly, save, t)


def block(cx, cy, r1, r2, deg, half, **k):
    """A pole or tooth: a straight piece from radius r1 to r2 at the angle deg."""
    a = math.radians(deg)
    ux, uy, px, py = math.cos(a), -math.sin(a), math.sin(a), math.cos(a)
    return poly([(cx + r * ux + s * px, cy + r * uy + s * py) for r, s in ((r1, -half), (r2, -half), (r2, half), (r1, half))], close=True, **k)


def vr():
    """Six stator poles, four rotor teeth: phases A, B, C on one after the other."""
    p, phases = [], (("A", 90), ("B", 30), ("C", -30))
    for i, (on, _) in enumerate(phases):
        cx, cy, rot = 105 + i * 205, 118, i * 30
        p += [circle(cx, cy, 88), circle(cx, cy, 72, w=1.1)]
        for name, ang in phases:
            for a in (ang, ang + 180):
                hot = name == on
                p.append(block(cx, cy, 45, 73, a, 10, color=ORANGE if hot else INK, fill=ORANGE if hot else "none", op=0.35))
                x, y = pol(cx, cy, 100, a)
                p.append(t(x, y, name, ORANGE if hot else INK, 13, bold=hot))
        for k in range(4):
            p.append(block(cx, cy, 14, 41, 90 + rot + 90 * k, 8, color=BLUE, fill=BLUE, op=0.3))
        p += [circle(cx, cy, 16, BLUE, fill=BLUE, op=0.3)]
        x, y = pol(cx, cy, 30, 90 + rot)
        p += [dot(x, y, RED, 4)]
        if i:
            p.append(arc(cx, cy, 57, 90, 90 + rot, GREEN, 1.8, end=True))
        p.append(t(cx, 236, f"{on} on: rotor at {rot}°", size=13, bold=True))
    save(HERE, "em7-step-vr", 620, 252, p)


def static():
    x0, y0, w = 60, 118, 440
    p = [axes(x0, y0, w, 98, "rotor angle", "torque", down=92)]
    f = lambda n, a: (lambda u: (x0 + 20 + u * 400, y0 + a * math.sin(2 * math.pi * n * (u - 0.5))))  # noqa: E731
    p += [curve(f(1, 74), 0, 1, 100, color=ORANGE, w=2.4), curve(f(1, 15), 0, 1, 100, color=BLUE, w=2.2)]
    p += [dot(x0 + 220, y0, GREEN, 4.5), t(x0 + 226, y0 + 100, "step position: torque zero, rotor rests here", GREEN, 12.5)]
    p += [line(x0 + 220, y0 + 8, x0 + 220, y0 + 90, GREEN, 1.1, True)]
    p += [line(x0 + 60, y0 - 74, x0 + 182, y0 - 74, ORANGE, 1, True), t(x0 + 236, y0 - 76, "holding torque (current on)", ORANGE, 12.5, "start")]
    p += [arrow(x0 + 232, y0 - 76, x0 + 126, y0 - 75, ORANGE, 1.2, head=7)]
    p += [t(x0 + 236, y0 - 46, "detent torque (no current, magnet only)", BLUE, 12.5, "start"), arrow(x0 + 232, y0 - 46, x0 + 124, y0 - 17, BLUE, 1.2, head=7)]
    save(HERE, "em7-step-static", 590, 232, p)


def speed():
    x0, y0 = 60, 190
    p = [axes(x0, y0, 400, 165, "pulses per second", "torque")]
    out = [(x0, y0 - 112), (x0 + 90, y0 - 108), (x0 + 180, y0 - 88), (x0 + 260, y0 - 56), (x0 + 320, y0 - 24), (x0 + 345, y0)]
    inn = [(x0, y0 - 92), (x0 + 60, y0 - 84), (x0 + 120, y0 - 58), (x0 + 165, y0 - 26), (x0 + 185, y0)]
    p += [poly(inn + [(x0, y0)], "none", 0, fill=GREEN, op=0.16, close=True), poly(out + inn[::-1], "none", 0, fill=ORANGE, op=0.14, close=True)]
    p += [poly(out, ORANGE, 2.4), poly(inn, GREEN, 2.4), dot(x0, y0 - 140, RED, 5), t(x0 + 12, y0 - 138, "holding torque (standing still)", RED, 12.5, "start")]
    p += [t(x0 + 240, y0 - 108, "pull-out torque", ORANGE, 13, "start", bold=True), t(x0 + 66, y0 - 40, "start-stop", INK, 12.5), t(x0 + 66, y0 - 24, "area", INK, 12.5)]
    p += [t(x0 + 215, y0 - 30, "slew", INK, 12.5), t(x0 + 215, y0 - 14, "area", INK, 12.5), t(x0 + 138, y0 - 72, "pull-in", GREEN, 13, "start", bold=True)]
    save(HERE, "em7-step-speed", 600, 212, p)


def servo():
    x0, y0, w, h = 60, 186, 330, 150
    tq = lambda s, r: 2 / (s / r + r / s)  # noqa: E731
    f = lambda r, a: (lambda n: (x0 + n * (w - 30), y0 - a * tq(max(1 - n, 1e-6), r)))  # noqa: E731
    p = [axes(x0, y0, w, h, "speed", "torque")]
    p += [curve(f(0.2, 112), 0, 1, 120, color=INK, w=2.2), curve(f(3.0, 175), 0, 1, 100, color=GREEN, w=2.6)]
    p += [t(x0 + w - 28, y0 + 15, "synchronous speed", size=12), line(x0 + w - 30, y0 - 4, x0 + w - 30, y0 + 5)]
    p += [t(x0 + 14, y0 - 124, "servo: R larger than X", GREEN, 13, "start", bold=True), t(x0 + 12, y0 - 26, "normal motor: R small", INK, 12.5, "start")]
    save(HERE, "em7-servo", 500, 216, p)


def bldc():
    cx, cy = 440, 100
    p = [circle(cx, cy, 80), circle(cx, cy, 52, w=1.1)]
    for i, a in enumerate((90, 30, -30, -90, -150, 150)):
        x, y = pol(cx, cy, 66, a)
        p += [circle(x, y, 9, (ORANGE, PURPLE, GREEN)[i % 3], fill=(ORANGE, PURPLE, GREEN)[i % 3], op=0.3), t(x, y, "ABC"[i % 3], size=11)]
    p += [curve(lambda a: pol(cx, cy, 44, a), 0, 180, 40, color=RED, fill=RED, op=0.25), curve(lambda a: pol(cx, cy, 44, a), 180, 360, 40, color=BLUE, fill=BLUE, op=0.25)]
    p += [t(cx, cy - 20, "N", RED, 16, bold=True), t(cx, cy + 20, "S", BLUE, 16, bold=True), line(cx - 44, cy, cx + 44, cy)]
    p += [box(20, 74, 90, 48, ["DC supply"]), box(170, 66, 120, 64, ["6 transistor", "switches"], ORANGE), arrow(110, 98, 168, 98), arrow(290, 98, 358, 98)]
    p += [t(324, 86, "A, B, C", size=12), t(cx, 196, "coils outside, magnet inside", size=12.5)]
    p += [line(cx - 60, cy + 53, cx - 60, 166, PURPLE, 1.5, True), line(cx - 60, 166, 230, 166, PURPLE, 1.5, True), arrow(230, 166, 230, 132, PURPLE, 1.5), t(250, 182, "position sensor: where is the magnet?", PURPLE, 12.5)]
    save(HERE, "em7-bldc", 540, 212, p)


for fig in (vr, static, speed, servo, bldc):
    fig()
