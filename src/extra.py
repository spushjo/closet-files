# Поясняющие иллюстрации: сборка двери, регулировка, подъём П1
import os, sys, json, math
from common import Svg, DIM, FONT
from data import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
VB = {}
PROF = "#b9bec4"
def save(name, s):
    open(os.path.join(OUT, name), "w").write(s.svg()); VB[name] = (s.w, s.h)
def badge(s, x, y, n, r=48):
    s.circle(x, y, r, fill="#1f4e8c", stroke="#fff", sw=4)
    s.text(x, y - 21, str(n), 62, fill="#fff", weight="bold")

def dver_sborka():
    # условный масштаб по высоте 1:1 в единицах, «разнесённый» вид
    s = Svg(-720, -760, 3150, 3950, 0.3)
    Hd, Wd = HD, WD
    gap = 260
    # вставка
    s.rect(0, 0, INS[0], INS[1], fill="#f7f6f2", stroke="#555", sw=4)
    s.text(INS[0] / 2, INS[1] / 2 + 40, "вставка ЛМДФ 10", 70); s.text(INS[0] / 2, INS[1] / 2 - 60, f"{INS[0]} × {INS[1]}", 70)
    s.text(INS[0] / 2, INS[1] / 2 - 160, "белой стороной к себе", 56, fill="#2c7a2c")
    # вертикальные профили
    for x in (-gap - 25, INS[0] + gap):
        s.rect(x, -30, 25, Hd, fill=PROF, stroke="#444", sw=3)
        s.line(x + (25 if x < 0 else 0), 200, x + (25 if x < 0 else 0), Hd - 250, "#2c7a2c", 9, 'stroke-dasharray="30 14"')
    s.path(f"M {-gap+20} {-(INS[1]/2)} L {-30} {-(INS[1]/2)}", stroke="#c0392b", sw=8)
    s.path(f"M {-60} {-(INS[1]/2)-25} L {-20} {-(INS[1]/2)} L {-60} {-(INS[1]/2)+25}", stroke="#c0392b", sw=8)
    s.path(f"M {INS[0]+gap-20} {-(INS[1]/2)} L {INS[0]+30} {-(INS[1]/2)}", stroke="#c0392b", sw=8)
    s.path(f"M {INS[0]+60} {-(INS[1]/2)-25} L {INS[0]+20} {-(INS[1]/2)} L {INS[0]+60} {-(INS[1]/2)+25}", stroke="#c0392b", sw=8)
    # рамки
    s.rect(-5, INS[1] + gap, FRAME, 60, fill=PROF, stroke="#444", sw=3)
    s.rect(-5, -gap - 90, FRAME, 90, fill=PROF, stroke="#444", sw=3)
    for x in (60, FRAME - 140):
        s.rect(x, -gap - 160, 80, 60, fill="#555", stroke="#222", sw=2); s.circle(x + 40, -gap - 170, 26, fill="#333")
        s.rect(x, INS[1] + gap + 70, 80, 60, fill="#777", stroke="#222", sw=2)
    for y in (INS[1] + gap / 2, -gap / 2):
        s.path(f"M {FRAME/2} {-(y + (60 if y > 0 else -60))} L {FRAME/2} {-(y - (60 if y > 0 else -60))}", stroke="#c0392b", sw=8)
    # подписи: колонка справа, выноски от объектов
    items = [(1, INS[0] + gap + 25, Hd - 300, Hd - 150, "Шлегель — в паз обоих профилей", "по всей высоте, концы — прищепками"),
             (2, INS[0] + gap + 25, INS[1] / 2 + 300, INS[1] / 2 + 300, "Вертикальный профиль C", f"длина {HD}, 2 шт. на дверь"),
             (3, FRAME - 5, INS[1] + gap + 30, INS[1] + gap + 120, f"Рамка верхняя {FRAME}", "с верхними роликами"),
             (4, FRAME - 5, -gap - 45, -gap - 120, f"Рамка нижняя {FRAME}", "с нижними роликами (регулируемые)"),
             (5, INS[0], INS[1] / 2 - 400, INS[1] / 2 - 300, "Вставка — на ровном столе,", "на мягкой подложке")]
    for n, px, py, ly, t1, t2 in items:
        X = 1150
        s.line(px, py, X - 50, ly, "#333", 3); s.circle(px, py, 10, fill="#333", stroke="#333")
        badge(s, X, ly, n)
        s.text(X + 75, ly + 5, t1, 56, anchor="start", weight="bold"); s.text(X + 75, ly - 70, t2, 50, anchor="start")
    s.text(-680, Hd + 700, "Сборка двери (разнесённый вид, без масштаба)", 72, anchor="start", weight="bold")
    s.text(-680, Hd + 610, "Порядок: 5 → 1 → 2 → 3 и 4. Рамки крепить винтами из комплекта роликов.", 54, anchor="start")
    save("e01_dver_sborka.svg", s)

def regulirovka():
    s = Svg(-420, -260, 2050, 1200, 0.5)
    s.rect(-400, -60, 1400, 60, fill="#efe7da", stroke="#999", sw=2)
    s.rect(0, 0, 600, 12, fill="#d5d9dd", stroke="#555", sw=2)
    s.rect(0, 20, 40, 820, fill=PROF, stroke="#444", sw=3)
    s.rect(40, 20, 520, 70, fill=PROF, stroke="#444", sw=3)
    s.rect(40, 90, 520, 750, fill="#f7f6f2", stroke="#777", sw=2)
    s.circle(140, 18, 34, fill="#555", stroke="#222", sw=2)
    s.rect(80, 30, 140, 50, fill="#777", stroke="#222", sw=2)
    s.circle(20, 55, 12, fill="#fff", stroke="#222", sw=3)
    s.line(20, 55, -300, 220, "#222", 14); s.line(-300, 220, -300, 330, "#222", 14)
    s.text(-330, 360, "шестигранник", 44, anchor="start")
    s.path("M -250 -380 A 70 70 0 1 1 -170 -430", stroke="#c0392b", sw=8)
    s.path("M -190 -450 L -170 -430 L -196 -418", stroke="#c0392b", sw=8)
    s.text(700, 700, "По часовой — угол двери поднимается", 46, anchor="start", fill="#c0392b")
    s.text(700, 640, "Против часовой — опускается", 46, anchor="start", fill="#c0392b")
    s.text(700, 520, "1. Зазор у стенки — одинаковый", 46, anchor="start")
    s.text(700, 465, "   вверху и внизу", 46, anchor="start")
    s.text(700, 400, "2. Верх рамок соседних дверей —", 46, anchor="start")
    s.text(700, 345, "   на одной линии", 46, anchor="start")
    s.text(700, 280, "3. Дверь идёт от одного касания", 46, anchor="start")
    s.text(700, 225, "   и сама не откатывается", 46, anchor="start")
    s.text(160, 130, "ролик нижний", 40, anchor="start")
    s.text(610, -40, "направляющая нижняя", 40, anchor="start")
    s.text(-400, 880, "Регулировка двери нижним роликом", 60, anchor="start", weight="bold")
    save("e02_regulirovka.svg", s)

def podyom():
    s = Svg(-300, -560, 5500, 3350, 0.25)
    for k, ok in enumerate((True, False)):
        ox = k * 2800
        s.hatch(ox - 100, H, 2500, 80); s.line(ox - 100, 0, ox + 2400, 0, "#222", 5)
        s.text(ox + 1100, H + 140, "потолок", 70)
        if ok:
            # вид сбоку: деталь поворачивается вокруг широкой кромки, в сечении видна толщина 16
            for a in (40, 65, 90):
                r = math.radians(a)
                x2, y2 = ox + 200 + (H - 5) * math.cos(r), (H - 5) * math.sin(r)
                s.line(ox + 200, 0, x2, y2, "#2c7a2c" if a == 90 else "#9bbf9b", 22 if a == 90 else 14)
            s.path(f"M {ox+200+900} {-60} A 900 900 0 0 0 {ox+200+40} {-900}", stroke="#2c7a2c", sw=5, extra='stroke-dasharray="20 12"')
            s.text(ox + 900, 1500, "П1 видна торцом (16 мм)", 80, anchor="start")
            s.text(ox + 900, 1390, "крайняя точка: 2455 < 2460", 80, anchor="start", fill="#2c7a2c")
            s.text(ox + 1100, -180, "ПРАВИЛЬНО", 110, weight="bold", fill="#2c7a2c")
            s.text(ox + 1100, -320, "поднимать плашмя, пластью к фасаду", 80)
        else:
            Wp, Lp = D, H - 5
            diag = math.hypot(Wp, Lp)
            for a in (50, 79.6):
                r = math.radians(a)
                pts = [(0, 0), (Lp, 0), (Lp, Wp), (0, Wp)]
                q = [(ox + 300 + x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)) for x, y in pts]
                d = "M " + " L ".join(f"{x:.0f} {-y:.0f}" for x, y in q) + " Z"
                s.path(d, fill="#f4d6d2" if a > 70 else "none", stroke="#c0392b" if a > 70 else "#d9a3a3", sw=6)
            s.circle(ox + 300 - Wp * math.sin(math.radians(79.6)) + Lp * math.cos(math.radians(79.6)), H, 30, fill="#c0392b", stroke="#c0392b")
            s.text(ox + 900, 1500, f"диагональ {diag:.0f} > 2460", 80, anchor="start", fill="#c0392b")
            s.text(ox + 900, 1390, "угол упирается в потолок", 80, anchor="start", fill="#c0392b")
            s.text(ox + 1100, -180, "НЕПРАВИЛЬНО", 110, weight="bold", fill="#c0392b")
            s.text(ox + 1100, -320, "поднимать в плоскости детали", 80)
    s.text(-280, 2700, "Подъём П1 и П2 в нишу высотой 2460", 100, anchor="start", weight="bold")
    save("e03_podyom.svg", s)

dver_sborka(); regulirovka(); podyom()
json.dump(VB, open(os.path.join(OUT, "_viewbox_extra.json"), "w"))
print(VB)
