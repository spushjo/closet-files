# Штамп под каждым SVG: номер рисунка/листа, название, масштаб, проект и редакция, где в документе.
# Запуск после генераторов: python3 stamp.py <svgdir>. Повторный запуск штамп не дублирует.
import json, os, re, sys, textwrap
from xml.sax.saxutils import escape
from figs import FIGS, REV, PROJECT

D = sys.argv[1]
VBF = ["_viewbox.json", "_viewbox_parts.json", "_viewbox_extra.json", "_iso.json"]
vbs = {}
for f in VBF:
    p = os.path.join(D, f)
    j = json.load(open(p))
    vbs[f] = j

def sizes(f):
    return vbs[f]["sizes"] if f == "_iso.json" else vbs[f]

def fmt_scale(s):
    return ("1:" + (str(s).replace(".", ",") if s != int(s) else str(int(s))))

for name, (kind, num, title, scale, wmm, sec) in FIGS.items():
    fn = os.path.join(D, name + ".svg")
    svg = open(fn, encoding="utf-8").read()
    if 'id="stamp"' in svg:
        continue
    m = re.search(r'<svg[^>]*width="([\d.]+)" height="([\d.]+)" viewBox="([-\d. ]+)"', svg)
    W, H = float(m.group(1)), float(m.group(2))
    x, y, w, h = map(float, m.group(3).split())
    k = scale if scale else w / wmm          # единиц SVG на 1 мм бумаги
    fs = 2.6 * k                              # шрифт 2,6 мм на бумаге
    paper_w = w / k
    chars = max(20, int(paper_w / (2.6 * 0.56)) - 4)
    head = f"{kind} {num}. {title}"
    lines = textwrap.wrap(head, chars)
    tail = (f"М {fmt_scale(scale)}" if scale else "без масштаба") + f" · {PROJECT} · {REV} · раздел {sec} документации"
    lines2 = textwrap.wrap(tail, int(chars * 1.12))
    lh = fs * 1.35
    pad = 1.2 * k
    sh = pad * 2 + lh * len(lines) + lh * 0.9 * len(lines2) + 1.0 * k
    gap = 2.0 * k
    y0 = y + h + gap
    g = [f'<g id="stamp" font-family="Arial, sans-serif">',
         f'<rect x="{x:.1f}" y="{y + h:.1f}" width="{w:.1f}" height="{gap + sh:.1f}" fill="white"/>',
         f'<rect x="{x + 0.6 * k:.1f}" y="{y0:.1f}" width="{w - 1.2 * k:.1f}" height="{sh - 0.6 * k:.1f}" fill="#f4f7fb" stroke="#1f4e8c" stroke-width="{0.35 * k:.1f}"/>']
    ty = y0 + pad + fs
    for i, ln in enumerate(lines):
        g.append(f'<text x="{x + 2.0 * k:.1f}" y="{ty:.1f}" font-size="{fs:.1f}" font-weight="bold" fill="#1f3a5f">{escape(ln)}</text>')
        ty += lh
    for ln in lines2:
        g.append(f'<text x="{x + 2.0 * k:.1f}" y="{ty - lh * 0.1:.1f}" font-size="{fs * 0.82:.1f}" fill="#444">{escape(ln)}</text>')
        ty += lh * 0.9
    g.append('</g>')
    nh = h + gap + sh
    svg = svg.replace(m.group(0), m.group(0).replace(f'height="{m.group(2)}"', f'height="{H * nh / h:.0f}"')
                      .replace(f'viewBox="{m.group(3)}"', f'viewBox="{x:g} {y:g} {w:g} {nh:.1f}"'), 1)
    svg = svg.replace("</svg>", "".join(g) + "</svg>")
    open(fn, "w", encoding="utf-8").write(svg)
    for f in VBF:
        s = sizes(f)
        if name + ".svg" in s:
            s[name + ".svg"] = [w, round(nh, 1)]
for f in VBF:
    json.dump(vbs[f], open(os.path.join(D, f), "w"), ensure_ascii=False)
print("stamped")
