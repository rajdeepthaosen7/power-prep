"""Concept figures for sampling and DTFT.
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import figkit as fk  # noqa: E402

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


def cplot(cser, **kw):
    """plot() axes plus coloured series. cser: [(points, colour, dashed?)]"""
    g = plot([], **kw)
    xmin = kw.get("xmin", 0.0); xmax = kw["xmax"]; ymin = kw["ymin"]; ymax = kw["ymax"]
    w = kw.get("w", 240); h = kw.get("h", 130); ox = kw.get("ox", 0); oy = kw.get("oy", 0)
    Lm = kw.get("left", 40); Rm = 26 + 7.5 * len(kw.get("xlabel", "t") or ""); T, B = 18, 26
    pw, ph = w - Lm - Rm, h - T - B
    X = lambda x: ox + Lm + (x - xmin) / (xmax - xmin) * pw
    Y = lambda y: oy + T + (ymax - y) / (ymax - ymin) * ph
    out = [g]
    for pts, col, d in cser:
        p = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
        extra = ' stroke-dasharray="5 4" opacity="0.8"' if d else ""
        out.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{1.3 if d else 2.2}" stroke-linejoin="round"{extra}/>')
    return "\n".join(out), X, Y


def rng(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


PI = math.pi
def tri_s(c, fm, col):
    return ([(c - fm, 0), (c, 1), (c + fm, 0)], col, False)


def ss6():
    fm = 1
    a = [tri_s(k * 3, fm, BLUE if k == 0 else GREEN) for k in (-1, 0, 1)]
    g1, X1, Y1 = cplot(a, xmin=-4.5, xmax=4.5, ymin=0, ymax=1.3, w=320, h=150, ox=0, oy=30, xlabel="f", label_origin=False,
                       xticks=[(0, "0"), (3, "fs"), (-3, "−fs")])
    b = [tri_s(k * 1.6, fm, BLUE if k == 0 else RED) for k in (-2, -1, 0, 1, 2)]
    g2, X2, Y2 = cplot(b, xmin=-4.5, xmax=4.5, ymin=0, ymax=1.3, w=320, h=150, ox=340, oy=30, xlabel="f", label_origin=False,
                       xticks=[(0, "0"), (1.6, "fs"), (-1.6, "−fs")])
    o = [g1, g2]
    o.append(ctext(160, 22, "fs > 2fm: copies stay apart", GREEN, 13, italic=False))
    o.append(ctext(500, 22, "fs < 2fm: copies overlap (aliasing)", RED, 13, italic=False))
    o.append(ctext(330, 205, "sampling repeats the spectrum at every multiple of fs; a low-pass filter", "currentColor", 12, italic=False))
    o.append(ctext(330, 223, "gets the original back only if the copies don't overlap. Nyquist rate = 2 fm", "currentColor", 12, italic=False))
    write("ss6-alias", svg(680, 235, "\n".join(o)))


# ---------------------------------------------------------------------------
# Concept figures for the rewritten lessons (Dec 2026). Helpers come from figkit (fk).
# ---------------------------------------------------------------------------
CC = "currentColor"
GRAY = fk.GRAY
TEAL = fk.TEAL


def T(x, y, s, size=12, anchor="middle", color=CC, italic=False, weight=None):
    return fk.ctext(x, y, s, color, size, anchor=anchor, italic=italic, weight=weight)


def TS(x, y, parts, size=12, anchor="middle", color=CC, weight=None):
    """Text with subscripts/superscripts. parts: [(text, "" | "sub" | "sup"), ...]."""
    wt = f' font-weight="{weight}"' if weight else ""
    out, cur = [], 0.0
    for s, kind in parts:
        target = {"": 0.0, "sub": size * 0.35, "sup": -size * 0.45}[kind]
        fs = size if kind == "" else round(size * 0.72)
        out.append(f'<tspan dy="{target - cur:.1f}" font-size="{fs}">{fk.esc(s)}</tspan>')
        cur = target
    if cur:
        out.append(f'<tspan dy="{-cur:.1f}"> </tspan>')
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{wt}>' + "".join(out) + "</text>")


class Ax:
    """A plotting area: data (x, y) -> pixels. ox, oy = top-left; w, h = size of the data area."""

    def __init__(self, ox, oy, w, h, xmin, xmax, ymin, ymax):
        self.ox, self.oy, self.w, self.h = ox, oy, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax

    def X(self, x):
        return self.ox + (x - self.xmin) / (self.xmax - self.xmin) * self.w

    def Y(self, y):
        return self.oy + (self.ymax - y) / (self.ymax - self.ymin) * self.h

    def axes(self, xlabel="", ylabel="", yaxis=0.0, show_y=True):
        y0 = self.Y(0) if self.ymin <= 0 <= self.ymax else self.Y(self.ymin)
        out = [fk.cline(self.X(self.xmin), y0, self.X(self.xmax) + 10, y0, CC, 1.2),
               arrow_head(self.X(self.xmax) + 12, y0, "right")]
        if show_y:
            xa = self.X(yaxis)
            out += [fk.cline(xa, self.Y(self.ymin), xa, self.Y(self.ymax) - 8, CC, 1.2),
                    arrow_head(xa, self.Y(self.ymax) - 10, "up")]
            if ylabel:
                out.append(T(xa + 6, self.Y(self.ymax) - 8, ylabel, 12, "start", italic=True))
        if xlabel:
            out.append(T(self.X(self.xmax) + 18, y0, xlabel, 12, "start", italic=True))
        return "\n".join(out)

    def xtick(self, v, label, color=CC, dy=14):
        y0 = self.Y(0) if self.ymin <= 0 <= self.ymax else self.Y(self.ymin)
        return (fk.cline(self.X(v), y0 - 3, self.X(v), y0 + 3, CC, 1.2) +
                T(self.X(v), y0 + dy, label, 11, color=color))

    def ytick(self, v, label, xa=0.0, color=CC):
        return (fk.cline(self.X(xa) - 3, self.Y(v), self.X(xa) + 3, self.Y(v), CC, 1.2) +
                T(self.X(xa) - 6, self.Y(v), label, 11, "end", color=color))

    def curve(self, f, a, b, color=CC, width=2.0, dash=None, n=300):
        pts = [(self.X(a + (b - a) * i / n), self.Y(f(a + (b - a) * i / n))) for i in range(n + 1)]
        return fk.poly(pts, color, width, dash)

    def pl(self, pts, color=CC, width=2.0, dash=None, fill="none", op=1.0):
        return fk.poly([(self.X(a), self.Y(b)) for a, b in pts], color, width, dash, fill, op)

    def stem(self, n, v, color=CC, r=3.4, width=1.6):
        return (fk.cline(self.X(n), self.Y(0), self.X(n), self.Y(v), color, width) +
                fk.dot(self.X(n), self.Y(v), r, color))

    def imp(self, x, hgt, color=CC, width=2.0):
        tip = self.Y(hgt)
        return (fk.cline(self.X(x), self.Y(0), self.X(x), tip + 6, color, width) +
                f'<polygon points="{self.X(x):.1f},{tip:.1f} {self.X(x) - 4:.1f},{tip + 8:.1f} '
                f'{self.X(x) + 4:.1f},{tip + 8:.1f}" fill="{color}"/>')

    def vguide(self, x, y1=None, y2=None, color=CC):
        y1 = self.ymin if y1 is None else y1
        y2 = self.ymax if y2 is None else y2
        return fk.cline(self.X(x), self.Y(y1), self.X(x), self.Y(y2), color, 1.0, "4 3")


def tri(c, half, h=1.0):
    return [(c - half, 0), (c, h), (c + half, 0)]


def tri_f(f, c, half):
    return max(0.0, 1 - abs(f - c) / half)


def fig_sample_process():
    def x(t):
        return 0.55 + 0.28 * math.sin(0.62 * t) + 0.12 * math.sin(1.7 * t + 1.0)
    o = []
    a1 = Ax(30, 40, 170, 100, 0, 10, 0, 1.15)
    o += [a1.axes("t"), a1.curve(x, 0, 10, BLUE, 2.2), T(115, 22, "signal x(t)", 13, color=BLUE, weight="bold")]
    a2 = Ax(255, 40, 170, 100, 0, 10, 0, 1.15)
    o.append(a2.axes("t"))
    for n in range(11):
        o.append(a2.imp(n, 1.0, CC, 1.6))
    o += [T(340, 22, "impulse train p(t)", 13, weight="bold"),
          fk.cline(a2.X(3), a2.Y(1.08), a2.X(4), a2.Y(1.08), ORANGE, 1.4),
          T(a2.X(3.5), a2.Y(1.08) - 9, "Ts", 12, color=ORANGE, italic=True)]
    a3 = Ax(480, 40, 170, 100, 0, 10, 0, 1.15)
    o += [a3.axes("t"), a3.curve(x, 0, 10, BLUE, 1.2, "5 4")]
    for n in range(11):
        o.append(a3.imp(n, x(n), RED, 2.0))
    o.append(T(565, 22, "sampled xs(t)", 13, color=RED, weight="bold"))
    o += [T(228, 95, "×", 24), T(452, 95, "=", 24)]
    o.append(T(340, 178, "each spike keeps the value of x(t) at its instant nTs; between spikes the result is zero", 12))
    write("ss6-sample-process", svg(680, 195, "\n".join(o)))


def fig_comb_spectrum():
    o = []
    a1 = Ax(30, 45, 250, 100, -3.4, 3.4, 0, 1.3)
    o.append(a1.axes("t"))
    for n in range(-3, 4):
        o.append(a1.imp(n, 1.0, BLUE, 2.0))
    for v, lab in [(-2, "−2Ts"), (-1, "−Ts"), (0, "0"), (1, "Ts"), (2, "2Ts")]:
        o.append(a1.xtick(v, lab))
    o += [T(155, 24, "time: a spike (area 1) every Ts", 13, color=BLUE, weight="bold")]
    a2 = Ax(390, 45, 250, 100, -3.4, 3.4, 0, 1.3)
    o.append(a2.axes("f"))
    for k in range(-3, 4):
        o.append(a2.imp(k, 1.0, PURPLE, 2.0))
    for v, lab in [(-2, "−2fs"), (-1, "−fs"), (0, "0"), (1, "fs"), (2, "2fs")]:
        o.append(a2.xtick(v, lab))
    o += [T(515, 24, "frequency: a spike (area fs) at every kfs", 13, color=PURPLE, weight="bold")]
    o += [fk.vec(300, 95, 372, 95, CC, 1.6), T(336, 82, "Fourier", 11)]
    o.append(T(340, 182, "every harmonic of fs is present, all with the same strength fs", 12))
    write("ss6-comb-spectrum", svg(680, 198, "\n".join(o)))


def fig_nyquist_gap():
    fm, fs = 1.0, 2.7
    a = Ax(40, 40, 560, 110, -1.9, 4.0, 0, 1.25)
    o = [a.axes("f")]
    o.append(a.pl(tri(0, fm), BLUE, 2.4))
    o.append(a.pl(tri(fs, fm), GREEN, 2.4))
    o.append(fk.rbox(a.X(fm), a.Y(1.18), a.X(fs - fm), a.Y(0), ORANGE, ORANGE, 0.14, width=1.0, dash="4 3"))
    o.append(T(a.X((fs) / 2), a.Y(0.65), "gap", 12, color=ORANGE, weight="bold"))
    o.append(T(a.X((fs) / 2), a.Y(0.5), "(guard band)", 11, color=ORANGE))
    for v, lab, c in [(-fm, "−fm", BLUE), (fm, "fm", BLUE), (fs - fm, "fs − fm", GREEN), (fs, "fs", GREEN),
                      (fs + fm, "fs + fm", GREEN)]:
        o.append(a.xtick(v, lab, c))
    o.append(T(a.X(0) - 10, a.Y(1.0), "original (copy at 0)", 12, "end", BLUE))
    o.append(T(a.X(fs), a.Y(1.1) - 6, "copy at fs", 12, color=GREEN))
    o.append(T(320, 192, "no overlap needs   fs − fm ≥ fm,   that is   fs ≥ 2fm", 13, weight="bold"))
    write("ss6-nyquist-gap", svg(660, 208, "\n".join(o)))


def fig_three_cases():
    fm = 1.0
    o = []
    rows = [(3.0, "over-sampling: fs > 2fm", GREEN, "copies apart, guard band between"),
            (2.0, "critical: fs = 2fm", ORANGE, "copies just touch"),
            (1.4, "under-sampling: fs < 2fm", RED, "copies overlap: their sum (thick) is a wrong shape")]
    for i, (fs, title, col, sub) in enumerate(rows):
        oy = 30 + i * 125
        a = Ax(40, oy, 540, 80, -4.3, 4.3, 0, 1.6)
        o.append(a.axes("f"))
        for k in range(-3, 4):
            c = k * fs
            if c - fm > 4.3 or c + fm < -4.3:
                continue
            pts = [(max(-4.3, c - fm), tri_f(max(-4.3, c - fm), c, fm)), (c, 1.0), (min(4.3, c + fm), tri_f(min(4.3, c + fm), c, fm))]
            if k == 0:
                o.append(a.pl(pts, BLUE, 2.2))
            else:
                o.append(a.pl(pts, col, 1.4, "5 3" if i == 2 else None))
        if i == 2:
            o.append(a.curve(lambda f: sum(tri_f(f, k * fs, fm) for k in range(-5, 6)), -4.3, 4.3, RED, 2.6))
        for v, lab in [(0, "0"), (fs, "fs"), (-fs, "−fs")]:
            o.append(a.xtick(v, lab))
        o.append(T(40, oy - 10, title, 13, "start", col, weight="bold"))
        o.append(T(660, oy - 10, sub, 12, "end"))
    write("ss6-three-cases", svg(680, 400, "\n".join(o)))


def fig_wagon_wheel():
    o = []
    r = 46
    for i in range(5):
        cx, cy = 75 + i * 132, 95
        o.append(fk.circle(cx, cy, r, CC, None, width=2.0))
        for s in range(8):
            px, py = pol(cx, cy, r, s * 45 + 22.5)
            o.append(fk.cline(cx, cy, px, py, GRAY, 0.8))
        ang = 90 + 15 * i   # seen: moves back (anticlockwise) by 15 degrees a frame
        if i > 0:
            gx, gy = pol(cx, cy, r - 4, 90 + 15 * (i - 1))
            o.append(fk.cline(cx, cy, gx, gy, RED, 1.4, "4 3"))
        px, py = pol(cx, cy, r - 4, ang)
        o.append(fk.cline(cx, cy, px, py, RED, 3.6))
        o.append(fk.dot(cx, cy, 4, CC))
        o.append(T(cx, cy + r + 16, f"frame {i}", 12))
        o.append(T(cx, cy + r + 31, f"t = {i}/24 s", 11, color=GRAY))
    # true motion arrow (clockwise almost a full turn) on frame 1
    o.append(T(340, 18, "true motion: 23/24 of a turn clockwise between frames", 12, color=BLUE, weight="bold"))
    o.append(T(340, 196, "what the eye sees: the painted spoke (red) creeps back 1/24 of a turn (15°) each frame", 12, color=RED))
    o.append(T(340, 214, "23 turns/s filmed at 24 frames/s looks like 23 − 24 = −1 turn/s: slowly backwards", 12))
    write("ss6-wagon-wheel", svg(680, 228, "\n".join(o)))


def fig_alias_time():
    a = Ax(50, 35, 560, 150, 0, 1.0, -1.25, 1.25)
    o = [a.axes("t (s)")]
    o.append(a.curve(lambda t: math.cos(2 * PI * 9 * t), 0, 1.0, GRAY, 1.2, n=900))
    o.append(a.curve(lambda t: math.cos(2 * PI * 1 * t), 0, 1.0, BLUE, 2.6))
    for n in range(11):
        t = n / 10
        o.append(fk.dot(a.X(t), a.Y(math.cos(2 * PI * 9 * t)), 5, RED))
    for v in (0.5, 1.0):
        o.append(a.xtick(v, f"{v:g}"))
    o.append(a.ytick(-1, "−1"))
    o.append(T(50, 18, "true signal: 9 Hz (thin grey)", 12, "start", GRAY, weight="bold"))
    o.append(T(330, 18, "samples at fs = 10 Hz (red dots)", 12, "middle", RED, weight="bold"))
    o.append(T(640, 18, "alias: 1 Hz (blue)", 12, "end", BLUE, weight="bold"))
    o.append(T(340, 212, "every red dot lies on both curves: from the samples alone, 9 Hz and 1 Hz cannot be told apart", 12))
    write("ss6-alias-time", svg(680, 226, "\n".join(o)))


def fig_folding():
    fs = 1.0
    a = Ax(70, 40, 520, 130, 0, 2.6, 0, 0.62)
    o = [a.axes("true f", "apparent f")]
    def app(f):
        r = f % fs
        return min(r, fs - r)
    o.append(a.curve(app, 0, 2.6, BLUE, 2.6, n=520))
    for v, lab in [(0.5, "fs/2"), (1.0, "fs"), (1.5, "3fs/2"), (2.0, "2fs"), (2.5, "5fs/2")]:
        o.append(a.xtick(v, lab))
        o.append(a.vguide(v, 0, 0.55, GRAY))
    o.append(a.ytick(0.5, "fs/2"))
    # example 70 Hz at 100 Hz
    o.append(fk.cline(a.X(0.7), a.Y(0), a.X(0.7), a.Y(0.3), RED, 1.2, "4 3"))
    o.append(fk.cline(a.X(0), a.Y(0.3), a.X(0.7), a.Y(0.3), RED, 1.2, "4 3"))
    o.append(fk.dot(a.X(0.7), a.Y(0.3), 5, RED))
    o.append(T(a.X(0.74), a.Y(0.32), "70 Hz → 30 Hz", 12, "start", RED, weight="bold"))
    for v in (0.5, 1.5, 2.5):
        o.append(T(a.X(v), a.Y(0.5) - 12, "fold", 11, color=ORANGE, weight="bold"))
    o.append(T(330, 212, "true frequencies above fs/2 fold back into 0 to fs/2, like paper folded at every multiple of fs/2", 12))
    o.append(T(330, 230, "red example: fs = 100 Hz, so a 70 Hz tone appears at 30 Hz", 12, color=RED))
    write("ss6-folding", svg(680, 244, "\n".join(o)))


def fig_ideal_lpf():
    fm, fs = 1.0, 3.4
    a = Ax(40, 45, 560, 110, -4.6, 4.6, 0, 1.4)
    o = [a.axes("f")]
    o.append(fk.rbox(a.X(-fs / 2), a.Y(1.25), a.X(fs / 2), a.Y(0), PURPLE, PURPLE, 0.08, width=1.8, dash="6 4"))
    o.append(a.pl(tri(0, fm), BLUE, 2.4))
    for k in (-1, 1):
        o.append(a.pl(tri(k * fs, fm), GRAY, 1.8))
        o.append(T(a.X(k * fs), a.Y(1.1), "removed", 12, color=GRAY))
    o.append(T(a.X(0), a.Y(1.25) - 10, "ideal LPF: gain Ts, cut-off fc", 12, color=PURPLE, weight="bold"))
    o.append(T(a.X(0) + 32, a.Y(0.55), "kept", 12, "start", BLUE, weight="bold"))
    for v, lab in [(-fs, "−fs"), (-fs / 2, "−fs/2"), (-fm, "−fm"), (fm, "fm"), (fs / 2, "fs/2"), (fs - fm, "fs − fm"), (fs, "fs")]:
        o.append(a.xtick(v, lab))
    o.append(T(320, 196, "any cut-off between fm and fs − fm works; the usual choice is fc = fs/2", 12))
    write("ss6-ideal-lpf", svg(660, 210, "\n".join(o)))


def sinc(u):
    return 1.0 if abs(u) < 1e-9 else math.sin(PI * u) / (PI * u)


def fig_sinc_recon():
    xs = [0.3, 0.8, 1.0, 0.55, 0.1, -0.35, -0.2]
    a = Ax(50, 44, 560, 170, -1.6, 7.6, -0.6, 1.25)
    o = [a.axes("t / Ts")]
    cols = [BLUE, GREEN, PURPLE, ORANGE, TEAL, RED, GRAY]
    for n, v in enumerate(xs):
        o.append(a.curve(lambda t, n=n, v=v: v * sinc(t - n), -1.6, 7.6, cols[n], 1.1, "4 3", n=400))
    o.append(a.curve(lambda t: sum(v * sinc(t - n) for n, v in enumerate(xs)), -1.6, 7.6, CC, 2.8, n=400))
    for n, v in enumerate(xs):
        o.append(a.stem(n, v, RED, 4.2, 2.0))
        o.append(a.xtick(n, str(n), dy=14 if v >= 0 else -12))
    o.append(T(340, 16, "dashed: one sinc per sample, each zero at every other sample time;  thick: their sum", 12))
    o.append(T(340, 242, "the sum passes exactly through every sample (red dots) and fills in the smooth curve between them", 12))
    write("ss6-sinc-recon", svg(680, 256, "\n".join(o)))


def fig_bandpass():
    a = Ax(40, 50, 580, 100, 0, 40, 0, 1.3)
    o = [a.axes("f (kHz)")]
    def ramp_up(lo):   # the original band shape: rising from fL to fH
        return [(lo, 0), (lo, 0.35), (lo + 5, 1.0), (lo + 5, 0)]
    def ramp_down(lo):  # mirror image
        return [(lo, 0), (lo, 1.0), (lo + 5, 0.35), (lo + 5, 0)]
    for lo in (0, 10, 30):
        o.append(a.pl(ramp_up(lo), GREEN, 1.6, fill=GREEN, op=0.15))
    for lo in (5, 15, 25, 35):
        o.append(a.pl(ramp_down(lo), ORANGE, 1.6, fill=ORANGE, op=0.15))
    o.append(a.pl(ramp_up(20), BLUE, 2.6, fill=BLUE, op=0.25))
    for v in range(0, 41, 5):
        o.append(a.xtick(v, str(v)))
    o.append(T(a.X(22.5), a.Y(1.0) - 14, "original 20–25", 12, color=BLUE, weight="bold"))
    o.append(T(50, 22, "copies of the band (green) and of its mirror image (orange), every fs = 10 kHz", 12, "start"))
    o.append(T(330, 196, "they fill the axis edge to edge with no overlap, so a 20–25 kHz band-pass filter recovers the original", 12))
    write("ss6-bandpass", svg(680, 210, "\n".join(o)))


def fig_zoh():
    def x(t):
        return 0.55 + 0.35 * math.sin(0.7 * t) + 0.1 * math.sin(1.9 * t)
    a = Ax(50, 30, 560, 140, 0, 9, 0, 1.15)
    o = [a.axes("t")]
    o.append(a.curve(x, 0, 9, BLUE, 1.4, "5 4"))
    pts = []
    for n in range(9):
        pts += [(n, x(n)), (n + 1, x(n))]
    o.append(a.pl(pts, RED, 2.6))
    for n in range(9):
        o.append(fk.cline(a.X(n), a.Y(x(n - 1) if n else 0), a.X(n), a.Y(x(n)), RED, 2.6))
        o.append(fk.dot(a.X(n), a.Y(x(n)), 4, RED))
    for n in range(0, 10, 2):
        o.append(a.xtick(n, f"{n}Ts" if n else "0"))
    o.append(T(60, 16, "dashed: original signal", 12, "start", BLUE))
    o.append(T(640, 16, "solid: zero-order hold (staircase)", 12, "end", RED))
    o.append(T(340, 208, "each sample is held flat for Ts: a box-shaped pulse, so the spectrum is multiplied by sinc(fTs)", 12))
    write("ss6-zoh", svg(680, 222, "\n".join(o)))


# ---------- lesson 2: DTFT ----------

def fig_dtft_periodic():
    av = 0.6
    def mag(w):
        return 1 / math.sqrt(1 - 2 * av * math.cos(w) + av * av)
    a = Ax(40, 56, 580, 120, -3 * PI, 3 * PI, 0, 2.9)
    o = [a.axes("ω")]
    o.append(fk.rbox(a.X(-PI), a.Y(2.75), a.X(PI), a.Y(0), BLUE, BLUE, 0.10, width=1.0, dash="4 3"))
    o.append(a.curve(mag, -3 * PI, 3 * PI, BLUE, 2.4, n=900))
    for k, lab in [(-3, "−3π"), (-2, "−2π"), (-1, "−π"), (0, "0"), (1, "π"), (2, "2π"), (3, "3π")]:
        o.append(a.xtick(k * PI, lab))
    o.append(T(a.X(0), 28, "one period: −π to π", 12, color=BLUE, weight="bold"))
    o.append(T(a.X(-2 * PI), 28, "the same again", 12, color=GRAY))
    o.append(T(a.X(2 * PI), 28, "the same again", 12, color=GRAY))
    o.append(T(330, 216, "example: |X| of (0.6)ⁿu[n]. Moving ω by 2π changes nothing, so the curve repeats", 12))
    write("ss6-dtft-periodic", svg(660, 230, "\n".join(o)))


def fig_unit_circle():
    cx, cy, r = 200, 135, 90
    o = [fk.cline(cx - r - 30, cy, cx + r + 30, cy, CC, 1.0), fk.cline(cx, cy - r - 25, cx, cy + r + 25, CC, 1.0),
         fk.circle(cx, cy, r, CC, None, width=1.8)]
    # point at omega
    w = 50
    px, py = pol(cx, cy, r, w)
    o.append(fk.vec(cx, cy, px, py, PURPLE, 2.2))
    o.append(T(px + 8, py - 8, "e^(jω)", 13, "start", PURPLE, italic=True))
    # angle arc
    pts = [pol(cx, cy, 28, d) for d in range(0, w + 1, 2)]
    o.append(fk.poly(pts, PURPLE, 1.4))
    o.append(T(cx + 38, cy - 13, "ω", 13, color=PURPLE, italic=True))
    o.append(fk.dot(cx + r, cy, 6, GREEN))
    o.append(fk.dot(cx - r, cy, 6, RED))
    o.append(T(cx + r + 8, cy + 16, "ω = 0 (z = 1)", 12, "start", GREEN, weight="bold"))
    o.append(T(cx - r - 8, cy + 16, "ω = π (z = −1)", 12, "end", RED, weight="bold"))
    o.append(T(cx, cy - r - 32, "ω = π/2", 12))
    # direction arrow arc
    pts = [pol(cx, cy, r + 14, d) for d in range(100, 171, 3)]
    o.append(fk.poly(pts, CC, 1.4))
    ex, ey = pol(cx, cy, r + 14, 172)
    o.append(arrow_head(ex, ey + 2, "down", 7))
    o.append(T(470, 70, "ω = 0: lowest frequency (no change)", 12, color=GREEN))
    o.append(T(470, 100, "ω = π: highest (flips every sample)", 12, color=RED))
    o.append(T(470, 140, "as ω goes from 0 to 2π the point", 12))
    o.append(T(470, 157, "goes once round the circle;", 12))
    o.append(T(470, 174, "after that the same points repeat", 12))
    o.append(T(470, 191, "(period 2π)", 12, weight="bold"))
    write("ss6-unit-circle", svg(640, 270, "\n".join(o)))


def fig_low_high():
    o = []
    for i, (w, lab, col) in enumerate([(0.0, "ω = 0: constant", GREEN), (PI / 4, "ω = π/4: 8 samples a cycle", BLUE),
                                       (PI, "ω = π: (−1)ⁿ, flips every sample", RED)]):
        a = Ax(30 + i * 220, 40, 180, 110, 0, 15.5, -1.25, 1.25)
        o.append(a.axes("n"))
        if w == PI / 4:
            o.append(a.curve(lambda t: math.cos(w * t), 0, 15.5, col, 1.0, "4 3"))
        for n in range(16):
            o.append(a.stem(n, math.cos(w * n), col, 2.8, 1.4))
        o.append(T(a.X(7.75), 22, lab, 12, color=col, weight="bold"))
    o.append(T(340, 180, "cos(ωn): from no change at all (ω = 0) to the fastest possible change (ω = π)", 12))
    write("ss6-low-high", svg(680, 195, "\n".join(o)))


def fig_anu_mag():
    def mag(w, av):
        return 1 / math.sqrt(1 - 2 * av * math.cos(w) + av * av)
    a = Ax(70, 35, 500, 150, -PI, PI, 0, 2.3)
    o = [a.axes("ω", "|X|", yaxis=-PI)]
    o.append(a.curve(lambda w: mag(w, 0.5), -PI, PI, BLUE, 2.6))
    o.append(a.curve(lambda w: mag(w, -0.5), -PI, PI, RED, 2.6))
    for v, lab in [(-PI, "−π"), (-PI / 2, "−π/2"), (PI / 2, "π/2"), (PI, "π")]:
        o.append(a.xtick(v, lab))
    o.append(a.xtick(0, "0"))
    o.append(a.ytick(2, "2", xa=-PI))
    o.append(a.ytick(2 / 3, "0.67", xa=-PI))
    o.append(T(a.X(0.35), a.Y(2.0) - 4, "a = 0.5: low-pass", 12, "start", BLUE, weight="bold"))
    o.append(T(a.X(PI) - 30, a.Y(2.2) - 6, "a = −0.5: high-pass", 12, "end", RED, weight="bold"))
    o.append(T(320, 226, "|1/(1 − a e^(−jω))|: 1/(1 − a) at ω = 0 and 1/(1 + a) at ω = π", 12))
    write("ss6-anu-mag", svg(640, 240, "\n".join(o)))


def fig_rect_seq():
    o = []
    a1 = Ax(30, 50, 210, 110, -2.5, 7.5, 0, 1.3)
    o.append(a1.axes("n"))
    for n in range(-2, 8):
        o.append(a1.stem(n, 1.0 if 0 <= n <= 4 else 0.0, BLUE if 0 <= n <= 4 else GRAY, 3.4))
    for n in (0, 4):
        o.append(a1.xtick(n, str(n)))
    o.append(T(a1.X(2.5), 28, "N = 5 ones", 13, color=BLUE, weight="bold"))
    N = 5
    def mag(w):
        return N if abs(w) < 1e-9 else abs(math.sin(N * w / 2) / math.sin(w / 2))
    a2 = Ax(320, 50, 300, 110, -PI, PI, 0, 5.6)
    o += [a2.axes("ω"), a2.curve(mag, -PI, PI, PURPLE, 2.4, n=600)]
    for k, lab in [(-2, "−4π/5"), (-1, "−2π/5"), (1, "2π/5"), (2, "4π/5")]:
        o.append(a2.xtick(k * 2 * PI / 5, lab, RED))
        o.append(fk.dot(a2.X(k * 2 * PI / 5), a2.Y(0), 4, RED))
    o.append(a2.ytick(5, "5"))
    o.append(T(a2.X(-PI) - 10, a2.Y(-0.1) + 14, "−π", 11))
    o.append(T(a2.X(PI), a2.Y(-0.1) + 14, "π", 11))
    o.append(T(470, 28, "|sin(5ω/2) / sin(ω/2)|", 13, color=PURPLE, weight="bold"))
    o.append(T(340, 205, "height N = 5 at ω = 0 (sum of the ones); zeros (red) at every multiple of 2π/5", 12))
    write("ss6-rect-seq", svg(680, 220, "\n".join(o)))


def fig_two_point():
    a = Ax(60, 35, 460, 150, 0, PI, 0, 2.45)
    o = [a.axes("ω", "|H|")]
    o.append(a.curve(lambda w: 2 * math.cos(w / 2), 0, PI, BLUE, 2.6))
    o.append(a.curve(lambda w: 2 * math.sin(w / 2), 0, PI, RED, 2.6))
    for v, lab in [(PI / 2, "π/2"), (PI, "π")]:
        o.append(a.xtick(v, lab))
    o.append(a.ytick(2, "2"))
    o.append(a.ytick(math.sqrt(2), "1.41"))
    o.append(a.vguide(PI / 2, 0, math.sqrt(2), GRAY))
    o.append(T(a.X(0.15), a.Y(2.1) - 4, "{1, 1}: 2|cos(ω/2)|, low-pass", 12, "start", BLUE, weight="bold"))
    o.append(T(a.X(PI), a.Y(2.25), "{1, −1}: 2|sin(ω/2)|, high-pass", 12, "end", RED, weight="bold"))
    o.append(T(310, 218, "the two curves cross at ω = π/2, where both sizes are √2", 12))
    write("ss6-two-point", svg(620, 232, "\n".join(o)))


def fig_moving_avg():
    a = Ax(60, 35, 480, 150, 0, PI, 0, 1.2)
    o = [a.axes("ω", "|H|")]
    for M, col in [(2, BLUE), (4, GREEN), (8, PURPLE)]:
        o.append(a.curve(lambda w, M=M: 1.0 if w < 1e-9 else abs(math.sin(M * w / 2) / (M * math.sin(w / 2))),
                         0, PI, col, 2.4, n=600))
    for v, lab in [(PI / 4, "π/4"), (PI / 2, "π/2"), (3 * PI / 4, "3π/4"), (PI, "π")]:
        o.append(a.xtick(v, lab))
    o.append(a.ytick(1, "1"))
    o.append(T(a.X(PI), a.Y(1.12), "M = 2 (zero at π)", 12, "end", BLUE, weight="bold"))
    o.append(T(a.X(PI), a.Y(1.0), "M = 4 (zeros at π/2, π)", 12, "end", GREEN, weight="bold"))
    o.append(T(a.X(PI), a.Y(0.88), "M = 8 (zeros at π/4, π/2, 3π/4, π)", 12, "end", PURPLE, weight="bold"))
    o.append(T(320, 218, "all pass a constant (1 at ω = 0); the larger M, the narrower the pass band", 12))
    write("ss6-moving-avg", svg(640, 232, "\n".join(o)))


# ---------- lesson 3: DFT ----------

def fig_dft_samples():
    N = 8
    def mag(w):
        return 3.0 if abs(math.sin(w / 2)) < 1e-9 else abs(math.sin(3 * w / 2) / math.sin(w / 2))
    o = []
    a1 = Ax(30, 50, 170, 110, -0.6, 7.6, 0, 1.3)
    o.append(a1.axes("n"))
    xs = [1, 1, 1, 0, 0, 0, 0, 0]
    for n, v in enumerate(xs):
        o.append(a1.stem(n, v, BLUE))
    for n in (0, 7):
        o.append(a1.xtick(n, str(n)))
    o.append(T(115, 28, "block of N = 8 samples", 12, color=BLUE, weight="bold"))
    a2 = Ax(270, 50, 360, 110, 0, 2 * PI, 0, 3.4)
    o += [a2.axes("ω", "|X|"), a2.curve(mag, 0, 2 * PI, GRAY, 1.6, n=600)]
    for k in range(N):
        w = 2 * PI * k / N
        o.append(a2.vguide(w, 0, mag(w), RED))
        o.append(fk.dot(a2.X(w), a2.Y(mag(w)), 5, RED))
        o.append(T(a2.X(w), a2.Y(0) + 26, f"k={k}", 10, color=RED))
    for v, lab in [(PI, "π"), (2 * PI, "2π")]:
        o.append(a2.xtick(v, lab))
    o.append(T(450, 28, "DTFT (grey curve) and the 8 DFT values (red dots)", 12, weight="bold"))
    o.append(T(340, 212, "the N-point DFT keeps the DTFT only at ω = 2πk/N, k = 0, 1, ..., N − 1", 12))
    write("ss6-dft-samples", svg(680, 226, "\n".join(o)))


def fig_twiddle():
    cx, cy, r = 190, 140, 92
    o = [fk.cline(cx - r - 30, cy, cx + r + 30, cy, CC, 1.0), fk.cline(cx, cy - r - 25, cx, cy + r + 25, CC, 1.0),
         fk.circle(cx, cy, r, CC, None, width=1.6)]
    sup = "⁰¹²³⁴⁵⁶⁷"
    vals = ["1", "", "−j", "", "−1", "", "j", ""]
    for m in range(8):
        deg = -45 * m
        px, py = pol(cx, cy, r, deg)
        col = RED if m % 2 == 0 else BLUE
        o.append(fk.dot(px, py, 5, col))
        lab = "W" + sup[m] + (f" = {vals[m]}" if vals[m] else "")
        if m == 0:
            o.append(T(cx + r + 12, cy - 14, lab, 12, "start", col, weight="bold"))
        elif m == 4:
            o.append(T(cx - r - 12, cy - 14, lab, 12, "end", col, weight="bold"))
        else:
            lx, ly = pol(cx, cy, r + 26, deg)
            o.append(T(lx, ly, lab, 12, color=col, weight="bold"))
    pts = [pol(cx, cy, 45, d) for d in range(-5, -82, -3)]
    o.append(fk.poly(pts, PURPLE, 1.6))
    ex, ey = pol(cx, cy, 45, -84)
    o.append(arrow_head(ex - 1, ey, "left", 7))
    o.append(T(cx + 48, cy + 50, "clockwise", 11, "start", PURPLE))
    o.append(T(470, 80, "W₈ = e^(−j2π/8): one step of 1/8 turn", 12))
    o.append(T(470, 100, "clockwise from 1", 12))
    o.append(T(470, 135, "W₈⁸ = 1 (full turn): powers repeat", 12, color=RED))
    o.append(T(470, 160, "W₈⁴ = −1 (half a turn)", 12, color=RED))
    o.append(T(470, 195, "for N = 4 every step is a quarter turn:", 12))
    o.append(T(470, 213, "W₄ = −j,  W₄² = −1,  W₄³ = j", 12, weight="bold"))
    write("ss6-twiddle", svg(640, 280, "\n".join(o)))


def fig_dft_repeat():
    a = Ax(30, 40, 600, 120, -4.6, 11.6, 0, 4.6)
    o = [a.axes("n")]
    xs = [1, 2, 3, 4]
    for n in range(-4, 12):
        v = xs[n % 4]
        col = BLUE if 0 <= n <= 3 else GRAY
        o.append(a.stem(n, v, col, 3.8 if col == BLUE else 3.0, 2.2 if col == BLUE else 1.2))
    for lo, lab, col in [(-4, "copy", GRAY), (0, "the block (N = 4)", BLUE), (4, "copy", GRAY), (8, "copy", GRAY)]:
        o.append(fk.rbox(a.X(lo - 0.38), a.Y(4.45), a.X(lo + 3.38), a.Y(0) + 4, col, None, dash="5 4", width=1.1))
        o.append(T(a.X(lo + 1.5), a.Y(4.45) - 10, lab, 12, color=col, weight="bold" if col == BLUE else None))
    for n in (-4, 0, 4, 8):
        o.append(a.xtick(n, str(n)))
    o.append(T(330, 192, "the inverse DFT gives x[n + N] = x[n]: the block repeats on both sides like a wallpaper pattern", 12))
    write("ss6-dft-repeat", svg(660, 206, "\n".join(o)))


def fig_circular_shift():
    o = []
    a1 = Ax(30, 40, 160, 90, -0.6, 4.4, 0, 4.6)
    o.append(a1.axes("n"))
    for n, v in enumerate([1, 2, 3, 4]):
        o.append(a1.stem(n, v, RED if n == 3 else BLUE))
        o.append(a1.xtick(n, str(n)))
    o.append(T(110, 22, "x[n] = {1, 2, 3, 4}", 12, color=BLUE, weight="bold"))
    a2 = Ax(250, 40, 160, 90, -0.6, 4.4, 0, 4.6)
    o.append(a2.axes("n"))
    for n, v in enumerate([4, 1, 2, 3]):
        o.append(a2.stem(n, v, RED if n == 0 else BLUE))
        o.append(a2.xtick(n, str(n)))
    o.append(T(330, 22, "shifted by 1: {4, 1, 2, 3}", 12, color=BLUE, weight="bold"))
    o.append(fk.vec(200, 85, 240, 85, CC, 1.6))
    o.append(T(330, 160, "the last sample (red) wraps round to the front", 12, color=RED))
    # clock faces
    for i, (vals, title) in enumerate([([1, 2, 3, 4], "before"), ([4, 1, 2, 3], "after one step")]):
        cx, cy, r = 505 + i * 105, 95, 38
        for m in range(4):
            arc = [pol(cx, cy, r, 90 - 90 * m - d) for d in range(20, 71, 2)]
            o.append(fk.poly(arc, CC, 1.4))
        for m, v in enumerate(vals):
            px, py = pol(cx, cy, r, 90 - 90 * m)
            o.append(fk.circle(px, py, 11, RED if v == 4 else BLUE, "white" if False else None, width=1.4))
            o.append(T(px, py + 1, str(v), 12, color=RED if v == 4 else BLUE, weight="bold"))
        o.append(T(cx, cy + r + 26, title, 11))
    o.append(T(557, 22, "on a circle: just a turn", 12, weight="bold"))
    o.append(T(340, 190, "position n = 0 is at the top; positions count clockwise", 11, color=GRAY))
    write("ss6-circular-shift", svg(680, 204, "\n".join(o)))


def fig_circ_conv():
    o = []
    a1 = Ax(40, 45, 270, 110, -0.6, 5.4, 0, 8.2)
    o.append(a1.axes("n"))
    for n, v in enumerate([1, 3, 5, 7, 4]):
        o.append(a1.stem(n, v, RED if n == 4 else BLUE))
        o.append(T(a1.X(n) + (10 if n == 0 else 0), a1.Y(v) - 12, str(v), 11, color=RED if n == 4 else BLUE))
        o.append(a1.xtick(n, str(n)))
    o.append(fk.rbox(a1.X(-0.45), a1.Y(8.0), a1.X(3.45), a1.Y(0) + 4, GRAY, None, dash="5 4", width=1.0))
    o.append(T(a1.X(3.45), a1.Y(8.0) - 9, "room for N = 4 points", 11, "end", GRAY))
    o.append(T(175, 16, "linear convolution: 5 terms", 12, color=BLUE, weight="bold"))
    # wrap arrow from n = 4, under the axis, back to n = 0
    x4, x0, yb = a1.X(4), a1.X(0), a1.Y(0) + 26
    o.append(fk.path(f"M {x4:.1f} {yb:.1f} C {x4 - 20:.1f} {yb + 34:.1f} {x0 + 20:.1f} {yb + 34:.1f} {x0:.1f} {yb + 4:.1f}",
                     RED, 1.6, dash="5 3"))
    o.append(arrow_head(x0, yb + 2, "up", 7))
    o.append(T((x4 + x0) / 2, yb + 36, "the 4 at n = 4 wraps round to n = 0", 11, color=RED, weight="bold"))
    a2 = Ax(400, 45, 220, 110, -0.6, 4.4, 0, 8.2)
    o.append(a2.axes("n"))
    for n, v in enumerate([5, 3, 5, 7]):
        o.append(a2.stem(n, v, PURPLE))
        o.append(T(a2.X(n) + (10 if n == 0 else 0), a2.Y(v) - 12, str(v), 11, color=PURPLE))
        o.append(a2.xtick(n, str(n)))
    o.append(T(510, 22, "4-point circular: {5, 3, 5, 7}", 12, color=PURPLE, weight="bold"))
    o.append(T(a2.X(0) - 8, a2.Y(5), "1 + 4", 11, "end", RED, weight="bold"))
    o.append(T(340, 242, "x₁ = {1, 2, 3, 4}, x₂ = {1, 1, 0, 0}: the 5th term (4) lands on n = 0 and adds to the 1 there", 12))
    write("ss6-circ-conv", svg(680, 256, "\n".join(o)))


def fig_zero_pad():
    def mag(w):
        return 5.0 if abs(math.sin(w / 2)) < 1e-9 else abs(math.sin(5 * w / 2) / math.sin(w / 2))
    a = Ax(60, 35, 540, 150, 0, 2 * PI, 0, 5.6)
    o = [a.axes("ω", "|X|"), a.curve(mag, 0, 2 * PI, GRAY, 1.4, n=800)]
    for k in range(32):
        w = 2 * PI * k / 32
        o.append(fk.dot(a.X(w), a.Y(mag(w)), 3, BLUE))
    for k in range(8):
        w = 2 * PI * k / 8
        o.append(fk.circle(a.X(w), a.Y(mag(w)), 7, RED, None, width=2.2))
    for v, lab in [(PI / 2, "π/2"), (PI, "π"), (3 * PI / 2, "3π/2"), (2 * PI, "2π")]:
        o.append(a.xtick(v, lab))
    o.append(T(330, 18, "block: 5 ones then 3 zeros (N = 8);  grey: its DTFT", 12))
    o.append(T(a.X(PI) - 30, a.Y(4.6), "big red rings: 8-point DFT", 12, "start", RED, weight="bold"))
    o.append(T(a.X(PI) - 30, a.Y(3.9), "small blue dots: 32-point DFT", 12, "start", BLUE, weight="bold"))
    o.append(T(a.X(PI) - 30, a.Y(3.25), "(same block + 24 more zeros)", 11, "start", BLUE))
    o.append(T(330, 218, "padding takes more samples of the same curve: a clearer picture, not a sharper spectrum", 12))
    write("ss6-zero-pad", svg(660, 232, "\n".join(o)))


def fig_butterfly():
    o = []
    xl, xr = 120, 470
    ye, yo = 70, 190
    o.append(fk.tbox(20, ye - 18, 110, ye + 18, ["E[k]"], BLUE, BLUE, 13, "bold"))
    o.append(fk.tbox(20, yo - 18, 110, yo + 18, ["O[k]"], GREEN, GREEN, 13, "bold"))
    # multiplier
    o.append(fk.cline(110, yo, 170, yo, CC, 1.6))
    o.append(fk.circle(195, yo, 22, PURPLE, PURPLE, 0.12, 1.8))
    o.append(TS(178, yo, [("×W", ""), ("N", "sub"), ("k", "sup")], 12, "start", PURPLE, "bold"))
    o.append(T(195, yo + 36, "the only multiplication", 11, color=PURPLE))
    o.append(fk.cline(110, ye, 240, ye, CC, 1.6))
    o.append(fk.cline(217, yo, 240, yo, CC, 1.6))
    # butterfly crossing
    o.append(fk.vec(240, ye, 452, ye, CC, 1.8))
    o.append(fk.vec(240, ye, 452, yo, CC, 1.8))
    o.append(fk.vec(240, yo, 452, ye, CC, 1.8))
    o.append(fk.vec(240, yo, 452, yo, RED, 1.8))
    o.append(T(390, yo + 14, "× (−1)", 12, color=RED, weight="bold"))
    o.append(fk.circle(462, ye, 9, CC, None, width=1.6))
    o.append(T(462, ye + 1, "+", 14))
    o.append(fk.circle(462, yo, 9, CC, None, width=1.6))
    o.append(T(462, yo + 1, "+", 14))
    o.append(fk.cline(471, ye, 500, ye, CC, 1.6))
    o.append(fk.cline(471, yo, 500, yo, CC, 1.6))
    o.append(TS(508, ye, [("X[k] = E[k] + W", ""), ("N", "sub"), ("k", "sup"), ("·O[k]", "")], 13, "start", BLUE, "bold"))
    o.append(TS(508, yo, [("X[k + N/2] = E[k] − W", ""), ("N", "sub"), ("k", "sup"), ("·O[k]", "")], 13, "start", RED, "bold"))
    o.append(TS(170, 250, [("one product serves two outputs, because W", ""), ("N", "sub"), ("N/2", "sup"), (" = −1", "")], 12, "start"))
    o.append(T(360, 272, "log₂N stages, N/2 butterflies in each: (N/2)·log₂N multiplications in all", 12))
    write("ss6-butterfly", svg(720, 280, "\n".join(o)))


NEW_FIGS = {
    "ss6-sample-process": fig_sample_process, "ss6-comb-spectrum": fig_comb_spectrum,
    "ss6-nyquist-gap": fig_nyquist_gap, "ss6-three-cases": fig_three_cases, "ss6-wagon-wheel": fig_wagon_wheel,
    "ss6-alias-time": fig_alias_time, "ss6-folding": fig_folding, "ss6-ideal-lpf": fig_ideal_lpf,
    "ss6-sinc-recon": fig_sinc_recon, "ss6-bandpass": fig_bandpass, "ss6-zoh": fig_zoh,
    "ss6-dtft-periodic": fig_dtft_periodic, "ss6-unit-circle": fig_unit_circle, "ss6-low-high": fig_low_high,
    "ss6-anu-mag": fig_anu_mag, "ss6-rect-seq": fig_rect_seq, "ss6-two-point": fig_two_point,
    "ss6-moving-avg": fig_moving_avg,
    "ss6-dft-samples": fig_dft_samples, "ss6-twiddle": fig_twiddle, "ss6-dft-repeat": fig_dft_repeat,
    "ss6-circular-shift": fig_circular_shift, "ss6-circ-conv": fig_circ_conv, "ss6-zero-pad": fig_zero_pad,
    "ss6-butterfly": fig_butterfly,
}


FIGS = {"ss6-alias": ss6}
FIGS.update(NEW_FIGS)


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
