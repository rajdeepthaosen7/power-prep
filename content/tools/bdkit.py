"""Block diagrams and signal flow graphs as clean, theme-aware SVG (strokes and text in currentColor).

    from bdkit import Diagram
    d = Diagram(520, 160)
    a = d.block(200, 80, "G(s)")            # returns ports: a["l"], a["r"], a["t"], a["b"] (x, y)
    s = d.sum(110, 80, {"l": "+", "b": "−"})  # a summing junction, signs next to its inputs
    d.wire([(30, 80), s["l"]], arrow=True)   # polyline, arrow head at the end
    d.node(40, 60, "R(s)", "above")          # signal-flow-graph node with a label
    d.branch((40, 60), (120, 60), "G₁", bend=0)   # straight or curved branch, arrow in the middle
    open("fig.svg", "w").write(d.svg())
"""
import math


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Diagram:
    def __init__(self, w, h, font=13):
        self.w, self.h, self.font, self.items = w, h, font, []

    # ---------- basic pieces ----------
    def text(self, x, y, s, anchor="middle", size=None, italic=True):
        st = ' font-style="italic"' if italic else ""
        self.items.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size or self.font}" text-anchor="{anchor}" '
                          f'dominant-baseline="middle" fill="currentColor"{st}>{_esc(s)}</text>')

    def head(self, x, y, angle, size=7):
        """Filled arrow head with its tip at (x, y), pointing along angle (radians)."""
        a1, a2 = angle + math.pi - 0.42, angle + math.pi + 0.42
        pts = [(x, y), (x + size * math.cos(a1), y + size * math.sin(a1)), (x + size * math.cos(a2), y + size * math.sin(a2))]
        self.items.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" fill="currentColor"/>')

    def wire(self, pts, arrow=True, lw=1.4, dashed=False):
        p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        da = ' stroke-dasharray="5 4"' if dashed else ""
        self.items.append(f'<polyline points="{p}" fill="none" stroke="currentColor" stroke-width="{lw}"{da}/>')
        if arrow:
            (x1, y1), (x2, y2) = pts[-2], pts[-1]
            self.head(x2, y2, math.atan2(y2 - y1, x2 - x1))

    def dot(self, x, y, r=2.8):
        self.items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="currentColor"/>')

    # ---------- block diagrams ----------
    def block(self, cx, cy, label, w=None, h=34):
        w = w or max(46, 9 * len(label) + 18)
        self.items.append(f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h}" fill="none" '
                          f'stroke="currentColor" stroke-width="1.4"/>')
        self.text(cx, cy + 1, label)
        return {"l": (cx - w / 2, cy), "r": (cx + w / 2, cy), "t": (cx, cy - h / 2), "b": (cx, cy + h / 2), "c": (cx, cy)}

    def sum(self, cx, cy, signs=None, r=11):
        self.items.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.4"/>')
        ports = {"l": (cx - r, cy), "r": (cx + r, cy), "t": (cx, cy - r), "b": (cx, cy + r), "c": (cx, cy)}
        off = {"l": (-r - 6, -9), "r": (r + 6, -9), "t": (9, -r - 7), "b": (9, r + 8)}
        for side, sg in (signs or {}).items():
            dx, dy = off[side]
            self.text(cx + dx, cy + dy, sg, size=self.font + 1, italic=False)
        return ports

    # ---------- signal flow graphs ----------
    def node(self, x, y, label=None, pos="above", r=3.2):
        self.items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.3"/>')
        if label:
            dx, dy, anc = {"above": (0, -13, "middle"), "below": (0, 14, "middle"), "left": (-8, 0, "end"),
                           "right": (8, 0, "start")}[pos]
            self.text(x + dx, y + dy, label, anchor=anc)
        return (x, y)

    def branch(self, p, q, label="", bend=0.0, lpos=None, r=3.2):
        """Branch from node p to node q. bend > 0 bows the branch to the left of the direction of travel
        (upwards for a left-to-right branch), bend < 0 to the right; |bend| is the bow height in px."""
        (x1, y1), (x2, y2) = p, q
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L          # unit along
        nx, ny = uy, -ux                                # unit normal, to the left of travel (screen y down)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        cx, cy = mx + nx * 2 * bend, my + ny * 2 * bend   # control point (curve peak = bend)
        # start and end just outside the node circles
        sx, sy = x1 + ux * r, y1 + uy * r
        ex, ey = x2 - ux * r, y2 - uy * r
        self.items.append(f'<path d="M {sx:.1f} {sy:.1f} Q {cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}" fill="none" '
                          f'stroke="currentColor" stroke-width="1.4"/>')
        # arrow head at the middle of the curve, pointing along the tangent
        t = 0.5
        px = (1 - t) ** 2 * sx + 2 * (1 - t) * t * cx + t * t * ex
        py = (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy + t * t * ey
        tx = 2 * (1 - t) * (cx - sx) + 2 * t * (ex - cx)
        ty = 2 * (1 - t) * (cy - sy) + 2 * t * (ey - cy)
        ang = math.atan2(ty, tx)
        self.head(px + 4 * math.cos(ang), py + 4 * math.sin(ang), ang, size=8)
        if label:
            side = 1 if bend >= 0 else -1
            if lpos is None:
                lx, ly = px + nx * 13 * side, py + ny * 13 * side
            else:
                lx, ly = lpos
            self.text(lx, ly, label)

    def selfloop(self, p, label="", up=True, size=26):
        x, y = p
        s = -1 if up else 1
        self.items.append(f'<path d="M {x - 3:.1f} {y + s * 3:.1f} C {x - size:.1f} {y + s * 1.6 * size:.1f} '
                          f'{x + size:.1f} {y + s * 1.6 * size:.1f} {x + 3:.1f} {y + s * 3:.1f}" fill="none" stroke="currentColor" stroke-width="1.4"/>')
        self.head(x + 2, y + s * 1.2 * size, 0 if up else math.pi, size=7)
        if label:
            self.text(x, y + s * (1.2 * size + 13), label)

    def svg(self):
        body = "\n".join(self.items)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" viewBox="0 0 {self.w} {self.h}">\n{body}\n</svg>\n')
