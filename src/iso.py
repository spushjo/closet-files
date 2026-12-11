# Фронтальная диметрическая (кабинетная) проекция для иллюстраций сборки.
# x — вдоль ниши от бетонной перегородки, y — глубина от плоскости фасада (0) к задней стене (450), z — от пола.
import math, functools
from common import FONT
K, A = 0.5, math.radians(40)
CX, CY = K * math.cos(A), K * math.sin(A)

def P(x, y, z):
    return (x + CX * y, -(z + CY * y))

def shade(hexc, f):
    c = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]
    c = [max(0, min(255, int(v * f))) for v in c]
    return "#%02x%02x%02x" % tuple(c)

COL = dict(new="#f2a33a", old="#e9e3d6", wall="#d9d6d0", floor="#efe9df", door="#cfd6dd", metal="#9aa3ab", ghost="none")

class Box:
    def __init__(s, x0, y0, z0, x1, y1, z1, kind="old", label=None, dash=False, col=None, op=1.0):
        s.b = (min(x0, x1), min(y0, y1), min(z0, z1), max(x0, x1), max(y0, y1), max(z0, z1))
        s.kind, s.label, s.dash, s.col, s.op = kind, label, dash, col, op

def _cmp(A, B):
    a, b = A.b, B.b
    if a[1] >= b[4]: return -1           # A дальше по глубине
    if b[1] >= a[4]: return 1
    if a[3] <= b[0]: return -1           # A левее
    if b[3] <= a[0]: return 1
    if a[5] <= b[2]: return -1           # A ниже
    if b[5] <= a[2]: return 1
    return 0

class Iso:
    def __init__(s, pad=120):
        s.boxes = []; s.over = []; s.pad = pad; s.pts = []
    def box(s, *a, **k):
        b = Box(*a, **k); s.boxes.append(b); return b
    def poly(s, pts, fill, stroke="#333", sw=2.2, dash=False, op=1.0):
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        s.pts += pts
        ex = ' stroke-dasharray="14 9"' if dash else ""
        return f'<polygon points="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{ex}/>'
    def _box_svg(s, b):
        x0, y0, z0, x1, y1, z1 = b.b
        base = b.col or COL.get(b.kind, "#ddd")
        out = []
        st = "#1f1f1f" if b.kind == "new" else "#555"
        sw = 3 if b.kind == "new" else 2
        if b.kind == "ghost":
            for f in ([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
                      [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)]):
                out.append(s.poly([P(*p) for p in f], "none", "#2c7a2c", 2.5, True))
            return out
        # задняя/левая/нижняя грани не видны; рисуем переднюю, верхнюю, правую
        right = [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)]
        top = [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
        front = [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)]
        out.append(s.poly([P(*p) for p in right], shade(base, 0.82), st, sw, b.dash, b.op))
        out.append(s.poly([P(*p) for p in top], shade(base, 1.07), st, sw, b.dash, b.op))
        out.append(s.poly([P(*p) for p in front], base, st, sw, b.dash, b.op))
        return out
    # --- наложения (поверх всех тел) ---
    def dot(s, x, y, z, r=9, fill="#c0392b"):
        X, Y = P(x, y, z); s.pts.append((X, Y))
        s.over.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="2"/>')
    def line3(s, p, q, col="#c0392b", sw=3, dash=None):
        a, b = P(*p), P(*q); s.pts += [a, b]
        ex = f' stroke-dasharray="{dash}"' if dash else ""
        s.over.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{col}" stroke-width="{sw}"{ex}/>')
    def poly3(s, pts, fill="#c0392b", op=0.25, stroke="none"):
        q = [P(*p) for p in pts]; s.pts += q
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in q)
        s.over.append(f'<polygon points="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="2"/>')
    def text2(s, X, Y, t, size=40, anchor="start", fill="#111", weight="normal"):
        t = str(t).replace("&", "&amp;").replace("<", "&lt;")
        s.pts.append((X, Y)); s.pts.append((X + (len(t) * size * 0.52 if anchor == "start" else -len(t) * size * 0.52 if anchor == "end" else 0), Y - size))
        s.over.append(f'<text x="{X:.1f}" y="{Y:.1f}" font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{t}</text>')
    def callout(s, p3, dx, dy, lines=None, num=None, size=64, col="#111"):
        """Выноска: от 3D-точки к номеру/короткой подписи со смещением (dx, dy) в экранных единицах (dy>0 — вверх)."""
        X, Y = P(*p3); TX, TY = X + dx, Y - dy
        s.pts += [(X, Y)]
        s.over.append(f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{TX:.1f}" y2="{TY:.1f}" stroke="#333" stroke-width="3"/>')
        s.over.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="9" fill="#333"/>')
        anchor = "start" if dx >= 0 else "end"
        off = 14 if dx >= 0 else -14
        if num is not None:
            cx = TX + (46 if dx >= 0 else -46)
            s.pts += [(cx - 50, TY - 50), (cx + 50, TY + 50)]
            s.over.append(f'<circle cx="{cx:.1f}" cy="{TY:.1f}" r="46" fill="#1f4e8c" stroke="#fff" stroke-width="4"/>')
            s.over.append(f'<text x="{cx:.1f}" y="{TY + 21:.1f}" font-family="{FONT}" font-size="60" font-weight="bold" text-anchor="middle" fill="#fff">{num}</text>')
            off = 104 if dx >= 0 else -104
        for i, t in enumerate(lines or []):
            s.text2(TX + off, TY + size * 0.35 + i * size * 1.15, t, size, anchor, col, "bold")
    def dim3(s, p, q, label, off=(0, 0, 0), size=36, col="#1a4f8a"):
        a = tuple(p[i] + off[i] for i in range(3)); b = tuple(q[i] + off[i] for i in range(3))
        if any(off):
            s.line3(p, a, col, 1.5); s.line3(q, b, col, 1.5)
        s.line3(a, b, col, 2.5)
        for e in (a, b):
            X, Y = P(*e); s.over.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="5" fill="{col}"/>')
        A2, B2 = P(*a), P(*b)
        mx, my = (A2[0] + B2[0]) / 2, (A2[1] + B2[1]) / 2
        ang = math.degrees(math.atan2(B2[1] - A2[1], B2[0] - A2[0]))
        if ang > 90: ang -= 180
        if ang < -90: ang += 180
        t = str(label)
        s.pts.append((mx, my))
        s.over.append(f'<g transform="translate({mx:.1f} {my:.1f}) rotate({ang:.1f})"><rect x="{-len(t)*size*0.29:.1f}" y="{-size*0.95:.1f}" width="{len(t)*size*0.58:.1f}" height="{size*1.15:.1f}" fill="#fff" fill-opacity="0.85"/>'
                      f'<text x="0" y="0" font-family="{FONT}" font-size="{size}" text-anchor="middle" fill="{col}">{t}</text></g>')
    def svg(s, title=None, w_px=None):
        boxes = sorted(s.boxes, key=functools.cmp_to_key(_cmp))
        # устойчивая топологическая сортировка (попарные отношения)
        order = topo(s.boxes)
        body = []
        for b in order:
            body += s._box_svg(b)
            x0, y0, z0, x1, y1, z1 = b.b
            for p in [(x0, y0, z0), (x1, y1, z1), (x1, y0, z0), (x0, y1, z1)]: s.pts.append(P(*p))
        xs = [p[0] for p in s.pts]; ys = [p[1] for p in s.pts]
        x0, x1, y0, y1 = min(xs) - s.pad, max(xs) + s.pad, min(ys) - s.pad, max(ys) + s.pad
        if title:
            y0 -= 90
            body.append(f'<text x="{x0 + 20:.1f}" y="{y0 + 60:.1f}" font-family="{FONT}" font-size="54" font-weight="bold" fill="#1f4e8c">{title}</text>')
        W, H = x1 - x0, y1 - y0
        w_px = w_px or 1400
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_px}" height="{w_px * H / W:.0f}" viewBox="{x0:.1f} {y0:.1f} {W:.1f} {H:.1f}">'
                f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{W:.1f}" height="{H:.1f}" fill="white"/>')
        return head + "\n".join(body + s.over) + "</svg>", (W, H)

def topo(boxes):
    n = len(boxes); before = {i: set() for i in range(n)}
    for i in range(n):
        for j in range(n):
            if i != j and _overlap2d(boxes[i], boxes[j]) and _cmp(boxes[i], boxes[j]) < 0:
                before[j].add(i)
    out, done = [], set()
    def visit(i, stack=()):
        if i in done: return
        if i in stack: return
        for k in sorted(before[i]): visit(k, stack + (i,))
        done.add(i); out.append(boxes[i])
    for i in range(n): visit(i)
    return out

def _proj_bbox(b):
    x0, y0, z0, x1, y1, z1 = b.b
    pts = [P(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    return min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)

def _overlap2d(a, b):
    A, B = _proj_bbox(a), _proj_bbox(b)
    return not (A[1] <= B[0] or B[1] <= A[0] or A[3] <= B[2] or B[3] <= A[2])
