"""Figures of the GATE papers written as a short text, one part per line (hand-drawn SVG, currentColor, light and dark mode).

    fig("q-gate2010-q34", '''
    v 0,0 0,2 5 V
    r 0,2 2,2 10 Ω
    w 2,2 2,0 0,0
    ''')

Positions are grid units (1 unit = 46 px), x to the right, y up. A two-end part goes from the first point to the second:
  w p q ...   wire through the points      wd p q ...  dashed wire       a p q [label]  arrow (ad: dashed, aa: both ends)
  r l c z     resistor, inductor, capacitor, plain box (impedance)       cp polarised capacitor (+ at the second end)
  v i         voltage source (+ at the second end), current source (arrow to the second end); ac = sine source
  ev ei       dependent sources (diamond)  b battery (+ at the second end)
  d zd scr    diode, zener, thyristor (conduct towards the second end)   led
  so sc       switch open, closed          m  circle with the label inside (meter, machine)
Others:
  . p         joint dot     o p [text]  open terminal     g p  ground
  t p text    text (tl: starts at p, tr: ends at p, tb: bold)
  bx x1,y1 x2,y2 text       box with centred text ("|" = new line)      ci p radius [text]  circle
  op p [s]    op-amp, tip at p, inputs at (x-1.6, y+0.4) = "-" and (x-1.6, y-0.4) = "+" (opi: "+" on top)
  npn p / pnp p   transistor, base end at p, collector and emitter at (x+0.7, y+-0.7) (pnp: emitter on top)
  npnl p / pnpl p   the same, facing left (collector and emitter at (x-0.7, y+-0.7))
  nmos p / pmos p gate end at p, drain/source at (x+0.7, y+-0.7)
  and or nand nor xor xnor not buf p    gate, output at p, inputs at x-1.2 (y+-0.25; not/buf: y)
  pg fill p q r ...  closed polygon, fill 0 or 1 (light grey) or 2 (black)
  f x(t) ; y(t) ; t0 t1     curve (fd: dashed)
A label that starts with "<" goes on the other side of the part. a_b or a_{bc} = subscript, a^b or a^{bc} = superscript.
"""
import math
import os
import re

U = 46.0
HERE = os.path.dirname(os.path.abspath(__file__))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rich(s, size):
    s = esc(s)
    out, pos = "", 0
    for m in re.finditer(r"([_^])(\{([^}]*)\}|(\w|[+\-*∞]))", s):
        out += s[pos:m.start()]
        dy = 4 if m.group(1) == "_" else -5
        body = m.group(3) if m.group(3) is not None else m.group(4)
        out += f'<tspan dy="{dy}" font-size="{size - 3}">{body}</tspan><tspan dy="{-dy}">&#8203;</tspan>'
        pos = m.end()
    return out + s[pos:]


class Pic:
    def __init__(self):
        self.o, self.box = [], [1e9, 1e9, -1e9, -1e9]

    def see(self, x, y, r=0):
        b = self.box
        b[0], b[1], b[2], b[3] = min(b[0], x - r), min(b[1], y - r), max(b[2], x + r), max(b[3], y + r)

    def line(self, pts, w=1.6, dash=False, close=False, fill="none"):
        for p in pts:
            self.see(*p, 2)
        da = ' stroke-dasharray="5 4"' if dash else ""
        fi = {"none": 'fill="none"', "1": 'fill="currentColor" fill-opacity="0.15"', "2": 'fill="currentColor"'}[fill]
        tag = "polygon" if close else "polyline"
        s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.o.append(f'<{tag} points="{s}" {fi} stroke="currentColor" stroke-width="{w}" stroke-linejoin="round"{da}/>')

    def path(self, d, w=1.6):
        self.o.append(f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linejoin="round"/>')

    def circ(self, x, y, r, fill=False):
        self.see(x, y, r + 1)
        self.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{"currentColor" if fill else "none"}" stroke="currentColor" stroke-width="1.5"/>')

    def text(self, x, y, s, anchor="middle", size=13, bold=False):
        n = len(re.sub(r"[_^{}]", "", s)) * size * 0.56
        x0 = x - n / 2 if anchor == "middle" else x if anchor == "start" else x - n
        self.see(x0, y - 9)
        self.see(x0 + n, y + 9)
        wt = ' font-weight="bold"' if bold else ""
        self.o.append(f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" text-anchor="{anchor}" fill="currentColor"{wt}>{rich(s, size)}</text>')

    def head(self, x1, y1, x2, y2, s=8):
        a = math.atan2(y2 - y1, x2 - x1)
        p = [(x2, y2)] + [(x2 - s * math.cos(a + k), y2 - s * math.sin(a + k)) for k in (0.4, -0.4)]
        self.line(p, w=1, close=True, fill="2")

    def two(self, kind, p, q, label):
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        nx, ny = uy, -ux                                    # left-hand normal on screen (up for a part going right)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2

        def P(a, b=0.0):
            return (mx + ux * a + nx * b, my + uy * a + ny * b)
        half, off = {"r": 16, "l": 18, "c": 3, "cp": 3, "z": 17, "b": 3, "so": 12, "sc": 12}.get(kind, 14), 15
        if kind in ("d", "zd", "scr", "led"):
            half = 6
        self.line([p, P(-half)])
        self.line([P(half), q])
        if kind == "r":
            n = 6
            self.line([P(-half)] + [P(-half + 2 * half * (k + 0.5) / n, 6 if k % 2 == 0 else -6) for k in range(n)] + [P(half)])
        elif kind == "l":
            h, d = 2 * half / 4, ""
            for k in range(4):
                a, b, c = P(-half + k * h, 0), P(-half + (k + .1) * h, 11), P(-half + (k + .9) * h, 11)
                e = P(-half + (k + 1) * h, 0)
                d += (f"M {a[0]:.1f} {a[1]:.1f} " if k == 0 else "") + f"C {b[0]:.1f} {b[1]:.1f} {c[0]:.1f} {c[1]:.1f} {e[0]:.1f} {e[1]:.1f} "
            self.path(d)
            off = 18
        elif kind in ("c", "cp"):
            self.line([P(-half, 11), P(-half, -11)], w=2)
            self.line([P(half, 11), P(half, -11)], w=2)
            off = 21
            if kind == "cp":
                self.text(*P(11, 9), "+", size=12)
        elif kind == "b":
            self.line([P(-half, 6), P(-half, -6)], w=3)
            self.line([P(half, 13), P(half, -13)], w=1.6)
            self.text(*P(11, -10), "+", size=12)
            off = 22
        elif kind == "z":
            self.line([P(-half, 8), P(half, 8), P(half, -8), P(-half, -8)], close=True)
            off = 19
        elif kind in ("v", "i", "ac", "m"):
            self.circ(mx, my, 14)
            off = 25
        elif kind in ("ev", "ei"):
            self.line([P(-14), P(0, 14), P(14), P(0, -14)], close=True)
            off = 25
        elif kind in ("d", "zd", "scr", "led"):
            self.line([P(-6, 8), P(-6, -8), P(6)], close=True)
            bar = [P(6, 8), P(6, -8)]
            if kind == "zd":
                bar = [P(2, 11)] + bar + [P(10, -11)]
            self.line(bar, w=1.9)
            if kind == "scr":
                self.line([P(6), P(14, -10)])
            if kind == "led":
                for k in (0, 7):
                    s, e = P(-3 + k, 11), P(4 + k, 20)
                    self.line([s, e], w=1.2)
                    self.head(*s, *e, 5)
            off = 21
        elif kind == "so":
            self.circ(*P(-half), 2, True)
            self.circ(*P(half), 2, True)
            self.line([P(-half), P(half - 3, 12)])
            off = 24
        elif kind == "sc":
            self.circ(*P(-half), 2, True)
            self.circ(*P(half), 2, True)
            self.line([P(-half), P(half)])
        if kind in ("v", "ev"):
            self.text(*P(7), "+", size=13)
            self.text(*P(-7), "−", size=13)
        if kind in ("i", "ei"):
            self.line([P(-8), P(6)])
            self.head(*P(-8), *P(8), 7)
        if kind == "ac":
            self.path(f"M {mx - 8:.1f} {my:.1f} q 4 -9 8 0 q 4 9 8 0")
        if label and kind == "m":
            self.text(mx, my, label, size=12)
        elif label:
            side = 1
            if label.startswith("<"):
                side, label = -1, label[1:]
            # default side: above a horizontal part, right of a vertical one
            up = -1 if (ny > 0.3 or (abs(ny) <= 0.3 and nx < 0)) else 1
            x, y = P(0, off * side * up)
            dx = nx * side * up
            self.text(x, y, label, "start" if dx > 0.5 else "end" if dx < -0.5 else "middle")

    def gate(self, k, x, y):
        inv = k in ("nand", "nor", "xnor", "not")
        r = 4 if inv else 0
        tip, w, h = x - 2 * r - 4, 32, 15
        self.line([(tip + 2 * r, y), (x, y)])
        if inv:
            self.circ(tip + r, y, r)
        b = tip - w
        if k in ("not", "buf"):
            b = tip - 22
            self.line([(b, y - 12), (tip, y), (b, y + 12)], close=True)
            self.line([(x - 1.2 * U, y), (b, y)])
            return
        if k in ("and", "nand"):
            self.path(f"M {b} {y - h} L {tip - h} {y - h} A {h} {h} 0 0 1 {tip - h} {y + h} L {b} {y + h} Z")
            e = b
        else:
            self.path(f"M {b} {y - h} Q {b + 9} {y} {b} {y + h} Q {b + 22} {y + h} {tip} {y} Q {b + 22} {y - h} {b} {y - h} Z")
            if k in ("xor", "xnor"):
                self.path(f"M {b - 5} {y - h} Q {b + 4} {y} {b - 5} {y + h}")
            e = b + 4 - (5 if k in ("xor", "xnor") else 0)
        self.see(b, y - h)
        self.see(tip, y + h)
        for s in (-1, 1):
            self.line([(x - 1.2 * U, y + s * 0.25 * U), (e, y + s * 0.25 * U)])

    def svg(self):
        x0, y0, x1, y1 = self.box
        w, h = x1 - x0 + 16, y1 - y0 + 12
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(w * 1.1)}" viewBox="{x0 - 8:.1f} {y0 - 6:.1f} {w:.1f} {h:.1f}" '
                f'font-family="sans-serif">\n' + "\n".join(self.o) + "\n</svg>\n")


TWO = "r l c cp z v i ac ev ei b d zd scr led so sc m".split()
NUM = re.compile(r"^-?[\d.]+,-?[\d.]+$")


def fig(name, text, out=HERE):
    p = Pic()

    def px(s):
        a, b = s.split(",")
        return float(a) * U, -float(b) * U
    for raw in text.strip().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        try:
            cmd, _, rest = raw.partition(" ")
            if cmd in ("f", "fd"):
                fx, fy, rng = [s.strip() for s in rest.split(";")]
                t0, t1 = [float(eval(s, vars(math))) for s in rng.split()]
                cx, cy = (compile(s, "f", "eval") for s in (fx, fy))
                pts = []
                for k in range(121):
                    env = dict(vars(math), t=t0 + (t1 - t0) * k / 120)
                    pts.append((eval(cx, env) * U, -eval(cy, env) * U))
                p.line(pts, w=2, dash=cmd == "fd")
                continue
            if cmd == "pg":
                fill, _, rest = rest.partition(" ")
                p.line([px(s) for s in rest.split()], close=True, fill="none" if fill == "0" else fill)
                continue
            pts = []
            while rest and NUM.match(rest.split(" ", 1)[0]):
                s, _, rest = rest.partition(" ")
                pts.append(px(s))
            label = rest.strip()
            if cmd in TWO:
                p.two(cmd, pts[0], pts[1], label)
            elif cmd in ("w", "wd"):
                p.line(pts, dash=cmd == "wd")
            elif cmd in ("a", "ad", "aa"):
                p.line(pts, w=1.4, dash=cmd == "ad")
                p.head(*pts[-2], *pts[-1])
                if cmd == "aa":
                    p.head(*pts[1], *pts[0])
                if label:
                    (x1, y1), (x2, y2) = pts[-2], pts[-1]
                    side = 1
                    if label.startswith("<"):
                        side, label = -1, label[1:]
                    if abs(x2 - x1) >= abs(y2 - y1):
                        p.text((x1 + x2) / 2, (y1 + y2) / 2 - 12 * side, label)
                    else:
                        p.text((x1 + x2) / 2 + 9 * side, (y1 + y2) / 2, label, "start" if side > 0 else "end")
            elif cmd == ".":
                for q in pts:
                    p.circ(*q, 2.6, True)
            elif cmd == "o":
                p.circ(*pts[0], 3.2)
                if label:
                    left = label.startswith("<")
                    p.text(pts[0][0] + (-9 if left else 9), pts[0][1], label.lstrip("<"), "end" if left else "start")
            elif cmd == "g":
                for x, y in pts:
                    p.line([(x, y), (x, y + 8)])
                    for k, w in enumerate((10, 6, 3)):
                        p.line([(x - w, y + 8 + 4 * k), (x + w, y + 8 + 4 * k)])
            elif cmd in ("t", "tl", "tr", "tb"):
                rows = label.split("|")
                for k, r in enumerate(rows):
                    p.text(pts[0][0], pts[0][1] + (k - (len(rows) - 1) / 2) * 17, r.strip(),
                           {"tl": "start", "tr": "end"}.get(cmd, "middle"), bold=cmd == "tb")
            elif cmd == "bx":
                (x1, y1), (x2, y2) = pts
                p.line([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], close=True)
                rows = label.split("|") if label else []
                for k, r in enumerate(rows):
                    p.text((x1 + x2) / 2, (y1 + y2) / 2 + (k - (len(rows) - 1) / 2) * 17, r.strip())
            elif cmd == "ci":
                rad, _, lab = label.partition(" ")
                p.circ(*pts[0], float(rad) * U)
                if lab:
                    p.text(*pts[0], lab)
            elif cmd in ("op", "opi"):
                x, y = pts[0]
                b = x - 1.3 * U
                p.line([(b, y - 0.8 * U), (x, y), (b, y + 0.8 * U)], close=True)
                for s, sg in ((-1, "−" if cmd == "op" else "+"), (1, "+" if cmd == "op" else "−")):
                    p.line([(x - 1.6 * U, y + s * 0.4 * U), (b, y + s * 0.4 * U)])
                    p.text(b + 9, y + s * 0.4 * U, sg)
            elif cmd in ("npn", "pnp", "npnl", "pnpl"):
                x, y = pts[0]
                k = -1 if cmd.endswith("l") else 1
                bx, ex = x + k * 0.35 * U, x + k * 0.7 * U
                p.line([(x, y), (bx, y)])
                p.line([(bx, y - 14), (bx, y + 14)], w=2.4)
                for s in (-1, 1):
                    p.line([(bx, y + s * 6), (ex, y + s * 20), (ex, y + s * 0.7 * U)])
                if cmd.startswith("npn"):
                    p.head(bx, y + 6, bx + k * 14, y + 18, 7)
                else:
                    p.head(ex, y - 20, bx + k * 2, y - 8, 7)
            elif cmd in ("nmos", "pmos"):
                x, y = pts[0]
                gx, cx, ex = x + 0.3 * U, x + 0.42 * U, x + 0.7 * U
                if cmd == "pmos":
                    p.circ(gx - 4, y, 3.2)
                p.line([(x, y), (gx - (8 if cmd == "pmos" else 0), y)])
                p.line([(gx, y - 12), (gx, y + 12)], w=2)
                p.line([(cx, y - 15), (cx, y + 15)], w=2)
                for s in (-1, 1):
                    p.line([(cx, y + s * 11), (ex, y + s * 11), (ex, y + s * 0.7 * U)])
            elif cmd in ("and", "or", "nand", "nor", "xor", "xnor", "not", "buf"):
                p.gate(cmd, *pts[0])
            else:
                raise ValueError("unknown part")
        except Exception as e:
            raise ValueError(f"{name}: {raw!r}: {e}") from e
    with open(os.path.join(out, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(p.svg())
