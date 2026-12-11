# Деталировочные чертежи (по листу на деталь) и зональные виды. 1 ед. = 1 мм.
import os, sys, json
from common import Svg, DIM
from data import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
VB = {}
def save(name, s):
    open(os.path.join(OUT, name), "w").write(s.svg()); VB[name] = (s.w, s.h)

E2C, E04C = "#c0392b", "#1f78b4"
FS = 52          # основной шрифт (≈3 мм при 1:15)
def edge(s, x1, y1, x2, y2, code):
    if code.startswith("2"): s.line(x1, y1, x2, y2, E2C, 16)
    elif code.startswith("0,4"): s.line(x1, y1, x2, y2, E04C, 8)

def legend(s, x, y, fs=40):
    items = [("e2", "кромка 2 мм"), ("e04", "кромка 0,4 мм"), ("thr", "сквозное Ø5"), ("blind", "глухое Ø5 × 8 на этой пласти"),
             ("site", "сверлить по месту"), ("wall", "Ø5,5 с зенковкой (к бетону)")]
    for i, (k, t) in enumerate(items):
        cx = x + (i % 2) * 950; cy = y - (i // 2) * 70
        if k == "e2": s.line(cx, cy, cx + 90, cy, E2C, 16)
        elif k == "e04": s.line(cx, cy, cx + 90, cy, E04C, 8)
        else: hole(s, cx + 45, cy, k)
        s.text(cx + 120, cy - fs * 0.35, t, fs, anchor="start")
    return y - 3 * 70

import textwrap
def wrap(notes, width_units, fs):
    n = max(30, int(width_units / (fs * 0.52)))
    out = []
    for t in notes: out += textwrap.wrap(t, n)
    return out

def hole(s, x, y, kind):
    if kind == "thr": s.circle(x, y, 14, fill="#222", stroke="#222")
    elif kind == "blind": s.circle(x, y, 14, fill="#fff", stroke="#222", sw=5)
    elif kind == "site":
        s.circle(x, y, 16, fill="none", stroke="#c0392b", sw=5)
        s.line(x - 22, y, x + 22, y, "#c0392b", 3); s.line(x, y - 22, x, y + 22, "#c0392b", 3)
    elif kind == "wall":
        s.circle(x, y, 18, fill="#222", stroke="#222"); s.circle(x, y, 32, fill="none", stroke="#222", sw=3)

def vpart(name, pos, title, Lp, Wp, e, faces, notes, extra=None):
    """Вертикальная деталь: передняя кромка слева (x=0), верхний торец сверху (y=Lp).
    faces: список (подпись вида, [(x_от_передней, y_от_верха, вид)], ordinate=True)"""
    nf = len(faces)
    gapx = 900
    notes = wrap(notes, max(nf * (Wp + gapx) + 520 + 260, 2050) - 100, FS)
    bot = 200 + 68 * len(notes) + 300
    s = Svg(-520, -bot, max(nf * (Wp + gapx) + 520 + 260, 2050), Lp + 680 + bot, 0.35)
    for k, (cap, holes) in enumerate(faces):
        ox = k * (Wp + gapx)
        s.rect(ox, 0, Wp, Lp, fill="#f3efe6", stroke="#222", sw=4)
        edge(s, ox, 0, ox, Lp, e[0]); edge(s, ox + Wp, 0, ox + Wp, Lp, e[1])
        edge(s, ox, Lp, ox + Wp, Lp, e[2]); edge(s, ox, 0, ox + Wp, 0, e[3])
        s.text(ox + Wp / 2, Lp + 440, cap, FS + 4, weight="bold")
        s.text(ox - 60, Lp / 2, "передняя кромка (к дверям)", FS, rot=-90, fill="#333")
        s.text(ox + Wp + 70, 330, "задняя кромка", FS - 8, rot=-90, fill="#333")
        s.text(ox + Wp / 2, -80, "нижний торец", FS - 6, fill="#333")
        s.dimh(ox, ox + Wp, Lp + 330, str(Wp), ext_from=Lp, size=FS)
        s.dimv(0, Lp, ox - 210, str(Lp), ext_from=ox, size=FS)
        ys = sorted({y for _, y, _ in holes})
        xs = sorted({x for x, _, _ in holes if x not in (0,)})
        for x, y, kd in holes: hole(s, ox + x, Lp - y, kd)
        if ys:
            rx = ox + Wp + 260
            s.line(rx, Lp, rx, Lp - max(ys), DIM, 2.2)
            s.line(ox + Wp + 20, Lp, rx + 20, Lp, DIM, 1.8)
            s.text(rx + 40, Lp - 15, "0 (верхний торец)", FS, anchor="start", fill=DIM)
            last = Lp + 1e9
            for y in ys:
                s.line(ox + Wp + 20, Lp - y, rx + 20, Lp - y, DIM, 1.5, 'stroke-dasharray="10 8"')
                s.line(rx - 14, Lp - y - 14, rx + 14, Lp - y + 14, DIM, 2.6)
                ty = min(Lp - y - 15, last - FS * 1.1); last = ty
                s.text(rx + 40, ty, f"{y:g}", FS, anchor="start", fill=DIM)
            s.text(rx + 10, Lp + 110, "от верхнего торца", FS - 8, anchor="middle", fill=DIM)
            ytop = min(ys)
            for k2, x in enumerate(xs):
                yy = Lp + 80 + 75 * k2
                if x < 80:
                    s.dimh(ox, ox + x, yy, "", ext_from=Lp - ytop, size=FS - 6)
                    s.text(ox - 30, yy - 15, f"{x:g}", FS - 6, anchor="end", fill=DIM)
                else:
                    s.dimh(ox, ox + x, yy, f"{x:g}", ext_from=Lp - ytop, size=FS - 6)
    for i, t in enumerate(notes):
        s.text(-500, -200 - i * 68, t, FS, anchor="start")
    s.text(-500, Lp + 580, f"{pos} — {title}", 64, anchor="start", weight="bold")
    legend(s, -480, -200 - len(notes) * 68 - 40)
    if extra: extra(s)
    save(name, s)

def hpart(name, pos, title, Lp, Wp, e, holes, notes, sc=0.35):
    """Горизонтальная деталь: передняя кромка снизу (y=0), левый торец слева."""
    notes = wrap(notes, max(Lp + 760, 2150) - 100, FS)
    bot = 330 + 66 * len(notes) + 280
    s = Svg(-380, -bot, max(Lp + 760, 2150), Wp + 520 + bot, sc)
    s.rect(0, 0, Lp, Wp, fill="#f3efe6", stroke="#222", sw=4)
    edge(s, 0, 0, Lp, 0, e[0]); edge(s, 0, Wp, Lp, Wp, e[1]); edge(s, 0, 0, 0, Wp, e[2]); edge(s, Lp, 0, Lp, Wp, e[3])
    s.text(Lp / 2, -70, "передняя кромка (к дверям)", FS, fill="#333")
    s.text(Lp / 2, Wp + 30, "задняя кромка", FS, fill="#333")
    s.dimh(0, Lp, -210, str(Lp), ext_from=0, size=FS)
    s.dimv(0, Wp, -150, str(Wp), ext_from=0, size=FS)
    for x, y, kd in holes: hole(s, x, y, kd)
    xs = sorted({x for x, _, _ in holes})
    if xs:
        for x in xs:
            s.line(x, Wp, x, Wp + 140, DIM, 1.5, 'stroke-dasharray="10 8"')
            s.text(x, Wp + 160, f"{x:g}", FS - 4, fill=DIM)
        s.text(-30, Wp + 160, "от левого торца:", FS - 4, anchor="end", fill=DIM)
        ys = sorted({y for _, y, _ in holes})
        for y in ys:
            s.line(Lp + 20, y, Lp + 150, y, DIM, 1.5); s.text(Lp + 170, y - 15, f"{y:g}", FS - 6, anchor="start", fill=DIM)
        s.text(Lp + 120, Wp + 70, "от передней", FS - 10, anchor="start", fill=DIM)
    for i, t in enumerate(notes): s.text(-360, -330 - i * 66, t, FS, anchor="start")
    legend(s, -360, -330 - len(notes) * 66 - 40)
    s.text(-360, Wp + 400, f"{pos} — {title}", 64, anchor="start", weight="bold")
    save(name, s)

P = {p["pos"]: p for p in PARTS}
HL = lambda ys, kind: [(x, y, kind) for y in ys for x in (37, 263)]

vpart("q01_p1.svg", "П1", "боковина правая видимая, 1 шт.", P["П1"]["L"], D, P["П1"]["e"],
      [("Пласть со стороны С4 (внутренняя)", [(37, P["П1"]["L"] - z, "site") for z in (310, 841)] + [(263, P["П1"]["L"] - z, "site") for z in (310, 841)])],
      ["Из цеха — без отверстий. Отверстия Ø5 × 8 под полки С4 сверлить после установки П1 (раздел 7.5, шаг 10):",
       "высоту переносить лазером с отверстий П3.3 (оси 310 и 841 от пола), 37 и 263 от передней кромки.",
       "Задняя кромка без кромки — подгонка по стене. Внешняя пласть видна из коридора: беречь от царапин.",
       "Уголки: к стене h 200 / 1200 / 2200, к потолку на глубине 300, 2 — под П4 (узел У4, рис. 2.10)."])
vpart("q02_p2.svg", "П2", "стойка пристенная, 1 шт.", 2440, P2_DEPTH, P["П2"]["e"],
      [("Пласть со стороны С1 (к полкам)", HL(holes_P2, "blind") + [(150, y, "wall") for y in (100, 700, 1300, 2100)])],
      ["Крупные точки с ободком — 4 сквозных Ø5,5 с зенковкой со стороны С1 (крепление к бетону шурупами 5 × 70).",
       "Линия на 490 от верхнего торца — низ антресоли (нанести карандашом).",
       "Сверлить на ровном полу, лицом вверх, по шаблону (лист 3.11), ограничитель глубины 8 мм (шаг 3)."],
      extra=lambda s: (s.line(0, 2440 - 490, P2_DEPTH, 2440 - 490, "#c0392b", 4, 'stroke-dasharray="20 10"'),
                       s.text(P2_DEPTH / 2, 2440 - 490 + 20, "низ П4", 40, fill="#c0392b")))
for k, pos in enumerate(["П3.1", "П3.3"]):
    ys = holes_L if pos == "П3.1" else holes_R
    vpart(f"q03_{'p31' if k == 0 else 'p33'}.svg", pos, P[pos]["name"].lower() + ", 1 шт.", P[pos]["L"], DEPTH_IN, P[pos]["e"],
          [("Вид на любую пласть (отверстия сквозные)", HL(ys, "thr"))],
          ["Все отверстия сквозные Ø5: сверлить с подложкой из обрезка, чтобы не было скола на выходе.",
           "Верхний торец без кромки: в него при монтаже идут 2 конфирмата через П4 (раздел 7.5, шаг 6; лист 3.6).",
           "Отверстия считать от верхнего торца: он стоит на отметке 1960, низ — на подкладках."])
vpart("q04_p32.svg", "П3.2", "стойка между С2 и С3, 1 шт.", P["П3.2"]["L"], DEPTH_IN, P["П3.2"]["e"],
      [("Пласть со стороны С2 (левая)", HL([holes_L[0]], "thr") + HL(holes_L[1:], "blind")),
       ("Пласть со стороны С3 (правая)", HL([holes_L[0]], "thr") + HL([holes_R[1]], "blind"))],
      ["Две пласти сверлятся по-разному: 4 ряда глухих — со стороны С2, 1 ряд глухих — со стороны С3.",
       "Сквозной ряд 1650 общий: на него опираются нижние полки С2 и С3.",
       "Перед сверлением подписать пласти карандашом: «С2» и «С3». Шаблон — лист 3.11."])
# П4: конфирматы по месту
hp = []
for c in ANT_X:
    hp += [(round(c), 50, "site"), (round(c), 290, "site")]
hpart("q05_p4.svg", "П4", "антресоль цельная, 1 шт.", ANT_LEN, DEPTH_IN, P["П4"]["e"], hp,
      ["Из цеха — без отверстий. Конфирматы сверлить по месту сверлом под конфирмат (раздел 7.5, шаг 6):",
       "сверху в торцы П3 — 50 и 290 от передней кромки (показано). Головки утопить заподлицо: на них встанут П5.",
       "Оси стоек от левого торца П4: 718, 1444, 2010. П5 ставятся на те же оси и крепятся уголками (шаг 7)."])
hpart("q06_p5.svg", "П5", "стойка антресоли, 3 шт.", H_UP, DEPTH_IN, ("2", "0,4", "0,4", "—"), [],
      ["Без отверстий. Нижний торец (без кромки) стоит на П4 над стойкой П3. Крепление — уголки 50×50:",
       "2 к П4 (у передней и задней кромки) и 1 к задней стене на ≈ 2200 (раздел 7.5, шаг 7).",
       "На чертеже деталь повёрнута: длина 474 — это высота стойки, кромка 0,4 — на верхнем торце (слева)."], sc=0.5)
hpart("q07_p6.svg", "П6", "полка С1/С2, 10 шт.", S[0] - 2, DEPTH_IN, P["П6"]["e"], [],
      ["Без отверстий. Кромка 2 мм — передняя (к дверям), 0,4 — задняя. Торцы без кромки (к стойкам)."], sc=0.5)
hpart("q08_p7.svg", "П7", "полка С3/С4, 4 шт.", S[2] - 2, DEPTH_IN, P["П7"]["e"], [],
      ["Без отверстий. Кромка 2 мм — передняя, 0,4 — задняя."], sc=0.5)
vpart("q09_v.svg", "В", "вставка двери ЛМДФ 10, 4 шт.", INS[1], INS[0], ("—", "—", "—", "—"),
      [("Лицевая сторона (белая)", [])],
      ["Без кромки и без отверстий. Лицевая — белая ламинированная сторона; обратная (шлифованный МДФ) смотрит внутрь.",
       "Сколы по периметру до 2 мм допустимы: торцы закрыты профилем. Хранить плашмя."])

# Шаблон для полкодержателей (из обрезка ЛМДФ 10 мм)
def shablon():
    s = Svg(-260, -420, 1640, 920, 0.8)
    s.rect(0, 0, 340, 80, fill="#f3efe6", stroke="#222", sw=4)
    s.rect(-20, -20, 20, 120, fill="#d9c9a8", stroke="#222", sw=3)
    for x in (37, 263): hole(s, x, 40, "thr")
    s.dimh(0, 37, 150, "37", ext_from=80, size=40); s.dimh(0, 263, 230, "263", ext_from=80, size=40)
    s.dimh(0, 340, -110, "340", ext_from=0, size=40); s.dimv(0, 80, 420, "80", ext_from=340, side="right", size=40)
    s.dimv(0, 40, 380, "40", ext_from=340, side="right", size=34)
    s.text(-40, 40, "упор", 36, rot=-90)
    s.text(-240, 445, "Шаблон для отверстий под полки", 48, anchor="start", weight="bold")
    s.text(-240, 390, "Обрезок ЛМДФ 10 мм, 340 × 80 + упор из полосы 20 мм.", 38, anchor="start")
    s.text(-240, -250, "Упор прижимается к передней кромке детали, ось отверстий — на высотной", 38, anchor="start")
    s.text(-240, -300, "отметке. Отверстия Ø5 в шаблоне сверлить строго перпендикулярно (стойка", 38, anchor="start")
    s.text(-240, -350, "для дрели или кондуктор). Сверло Ø5 с ограничителем: глухие — 8 мм.", 38, anchor="start")
    save("q10_shablon.svg", s)
shablon()

# Зональные виды фасада (без дверей): С1–С2 и С3–С4
LDSP = "#ece3d3"
def zone(name, sec_ids, title):
    xa = 0 if 0 in sec_ids else X_ST[1][0]
    xb = X_ST[1][1] if 1 in sec_ids else L
    s = Svg(xa - 520, -320, xb - xa + 1000, H + 760, 0.35)
    s.rect(xa, 0, xb - xa, H, fill="none", stroke="#bbb", sw=2, extra='stroke-dasharray="12 8"')
    if xa == 0:
        s.hatch(-150, 0, 150, H); s.rect(0, 10, 16, 2440, fill=LDSP, stroke="#222", sw=3)
    else:
        s.rect(xa, 5, T, H_ANT - 5, fill=LDSP, stroke="#222", sw=3)
    if xb == L: s.rect(WPR, 0, T, H - 5, fill="#f3efe6", stroke="#222", sw=3)
    else: s.rect(xb - T, 5, T, H_ANT - 5, fill=LDSP, stroke="#222", sw=3)
    for k in range(3):
        a, b = X_ST[k]
        if xa < a < xb - T: s.rect(a, 5, T, H_ANT - 5, fill=LDSP, stroke="#222", sw=3)
        if xa <= a < xb: s.rect(a, H_ANT + T, T, H_UP, fill=LDSP, stroke="#222", sw=3)
    s.rect(max(16, xa), H_ANT, min(WPR, xb) - max(16, xa), T, fill=LDSP, stroke="#222", sw=3)
    for i in sec_ids:
        a, b = SEC[i]; c = (a + b) / 2
        shelves = SH_LEFT if i < 2 else SH_RIGHT
        for yb in shelves: s.rect(a + 1, yb, b - a - 2, T, fill=LDSP, stroke="#222", sw=2.5)
        s.text(c, 1450 if i < 2 else 1300, f"С{i+1}", 90, weight="bold", fill="#1f4e8c")
        if i >= 2:
            s.rect(c - 15, H_ANT - 35, 30, 35, fill="#888", stroke="#333", sw=2)
            s.text(c, H_ANT - 110, "штанга", 44); s.text(c, H_ANT - 165, "выдвижная", 44)
        s.dimh(a, b, -120, str(b - a), ext_from=0, size=50)
    # высоты: цепочка слева
    shelves = SH_LEFT if sec_ids[0] < 2 else SH_RIGHT
    y = 0; xd = xa - 260
    for yb in shelves:
        s.dimv(y, yb, xd, str(yb - y), ext_from=xa, size=44); y = yb + T
    s.dimv(y, H_ANT, xd, str(H_ANT - y), ext_from=xa, size=44)
    s.dimv(H_ANT + T, 2450, xd, str(2450 - H_ANT - T), ext_from=xa, size=44)
    # отметки низа полок справа
    xr = xb + 140
    for yb in shelves + [H_ANT]:
        s.line(xb, yb, xr + 20, yb, DIM, 1.5, 'stroke-dasharray="10 8"')
        s.text(xr + 30, yb - 15, f"{yb}", 44, anchor="start", fill=DIM)
    s.text(xr + 30, H_ANT + 120, "низ полок", 38, anchor="start", fill=DIM)
    s.text(xr + 30, H_ANT + 75, "от пола", 38, anchor="start", fill=DIM)
    s.text(xa - 500, H + 330, title, 60, anchor="start", weight="bold")
    s.text(xa - 500, H + 250, "Вид спереди без дверей. Толщина всех стенок и полок 16.", 42, anchor="start")
    save(name, s)
zone("z01_s12.svg", [0, 1], "Секции С1 и С2 — полки")
zone("z02_s34.svg", [2, 3], "Секции С3 и С4 — одежда и полки")

json.dump(VB, open(os.path.join(OUT, "_viewbox_parts.json"), "w"))
print(VB)
