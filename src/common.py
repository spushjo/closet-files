import math
FONT = "Liberation Sans, DejaVu Sans, Arial, sans-serif"
DIM = "#1a4f8a"
class Svg:
    def __init__(s, x0, y0, w, h, scale_px=0.5):
        s.x0, s.y0, s.w, s.h = x0, y0, w, h; s.items = []; s.scale_px = scale_px
    def add(s, t): s.items.append(t)
    def rect(s, x, y, w, h, fill="none", stroke="#222", sw=3, extra=""):
        s.add(f'<rect x="{x:.1f}" y="{-(y+h):.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
    def line(s, x1, y1, x2, y2, stroke="#222", sw=3, extra=""):
        s.add(f'<line x1="{x1:.1f}" y1="{-y1:.1f}" x2="{x2:.1f}" y2="{-y2:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
    def circle(s, x, y, r, fill="none", stroke="#222", sw=2):
        s.add(f'<circle cx="{x:.1f}" cy="{-y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def path(s, d, fill="none", stroke="#222", sw=3, extra=""):
        s.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
    def text(s, x, y, t, size=46, anchor="middle", fill="#111", weight="normal", rot=0):
        tr = f' transform="rotate({rot} {x:.1f} {-y:.1f})"' if rot else ""
        t = str(t).replace("&", "&amp;").replace("<", "&lt;")
        s.add(f'<text x="{x:.1f}" y="{-y:.1f}" font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{tr}>{t}</text>')
    def dimh(s, x1, x2, y, label, ext_from=None, size=34, col=DIM, tick=None):
        tick = tick or size * 0.3
        if ext_from is not None:
            d = 12 if y < ext_from else -12
            s.line(x1, ext_from, x1, y - d, col, 1.8); s.line(x2, ext_from, x2, y - d, col, 1.8)
        s.line(x1, y, x2, y, col, 2.2)
        for x in (x1, x2): s.line(x - tick, y - tick, x + tick, y + tick, col, 2.6)
        if label != "": s.text((x1 + x2) / 2, y + size * 0.3, label, size, fill=col)
    def dimv(s, y1, y2, x, label, ext_from=None, size=34, col=DIM, side="left", tick=None):
        tick = tick or size * 0.3
        if ext_from is not None:
            d = 12 if x < ext_from else -12
            s.line(ext_from, y1, x + d, y1, col, 1.8); s.line(ext_from, y2, x + d, y2, col, 1.8)
        s.line(x, y1, x, y2, col, 2.2)
        for y in (y1, y2): s.line(x - tick, y - tick, x + tick, y + tick, col, 2.6)
        if label != "":
            dx = -size * 0.35 if side == "left" else size * 1.0
            s.text(x + dx, (y1 + y2) / 2, label, size, fill=col, rot=-90)
    def hatch(s, x, y, w, h, stroke="#555"):
        s.rect(x, y, w, h, fill="url(#hatch)", stroke=stroke, sw=2)
    def svg(s):
        px_w = s.w * s.scale_px; px_h = s.h * s.scale_px
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{px_w:.0f}" height="{px_h:.0f}" '
                f'viewBox="{s.x0} {-(s.y0 + s.h)} {s.w} {s.h}">')
        defs = ('<defs><pattern id="hatch" width="30" height="30" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                '<line x1="0" y1="0" x2="0" y2="30" stroke="#999" stroke-width="3"/></pattern>'
                '<pattern id="hatchs" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                '<line x1="0" y1="0" x2="0" y2="8" stroke="#999" stroke-width="1"/></pattern>'
                '<pattern id="waste" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
                '<line x1="0" y1="0" x2="0" y2="40" stroke="#d9a3a3" stroke-width="3"/></pattern></defs>')
        bg = f'<rect x="{s.x0}" y="{-(s.y0 + s.h)}" width="{s.w}" height="{s.h}" fill="white"/>'
        return head + defs + bg + "\n".join(s.items) + "</svg>"
