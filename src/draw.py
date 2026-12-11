import os, sys
from common import Svg
from data import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def save(name, s):
    open(os.path.join(OUT, name), "w").write(s.svg()); VB[name] = (s.w, s.h)
VB = {}
PROF = "#b9bec4"; WOOD = "#f3efe6"; LDSP = "#ece3d3"

def env(s, right_open=True):
    s.hatch(-150, -60, 150, H + 140)
    s.hatch(-150, H, L + 420, 90)
    s.rect(-150, -60, L + 420, 60, fill="#efe7da", stroke="#999", sw=2)
    s.line(-150, 0, L + 270, 0, "#222", 4)
    s.text(-75, H / 2, "Бетонная перегородка", 38, rot=-90, fill="#333")
    s.text(L / 2, H + 30, "Потолок — бетонная плита", 30, fill="#333")
    s.text(L + 250, 2200, "коридор", 30, fill="#666")

# ---------- 1. Фасад ----------
def fasad():
    s = Svg(-430, -560, L + 980, H + 1000, 0.4)
    env(s)
    s.rect(WPR, 0, T, H - 5, fill=WOOD, stroke="#222", sw=4)
    s.rect(0, H - 30, TRACK, 30, fill="#d5d9dd", stroke="#555", sw=2)
    s.rect(0, 0, TRACK, 10, fill="#d5d9dd", stroke="#555", sw=2)
    order = [1, 3, 0, 2]
    for i in order:
        x = DOOR_X[i]; y0 = 15
        s.rect(x + 25, y0 + 23, WD - 50, HD - 46, fill="#f7f6f2", stroke="#777", sw=2)
        for xx in (x, x + WD - 25): s.rect(xx, y0, 25, HD, fill=PROF, stroke="#555", sw=2)
        s.rect(x + 25, y0, WD - 50, 23, fill=PROF, stroke="#555", sw=1.5)
        s.rect(x + 25, y0 + HD - 23, WD - 50, 23, fill=PROF, stroke="#555", sw=1.5)
        s.text(x + WD / 2, 1500, f"Д{i+1}", 64, weight="bold", fill="#333")
        s.text(x + WD / 2, 1430, f"{LANE[i]} полоса", 30, fill="#444")
    for i in range(4):
        yy = H + 190 + (0 if i % 2 == 0 else 90)
        s.dimh(DOOR_X[i], DOOR_X[i] + WD, yy, f"Д{i+1} = {WD}", ext_from=H + 95, size=32)
    for i in range(3):
        a = DOOR_X[i + 1]; b = DOOR_X[i] + WD
        s.text((a + b) / 2, 700, "25", 28, fill="#a33"); s.line(a, 740, b, 740, "#a33", 3)
    s.text(DOOR_X[1] + 12, 640, "перекрытие 25", 26, fill="#a33", anchor="start")
    s.dimh(0, WPR, -110, f"ширина проёма Wпр = {WPR}", ext_from=0, size=32)
    s.dimh(0, L, -190, f"L = {L}", ext_from=0, size=36)
    for k, (a, b) in enumerate(WIN):
        yy = -290 - 70 * k
        s.dimh(a, b, yy, f"окно {k+1}: {a:g}–{b:g} (открыто {b-a:g})", size=28, col="#2c7a2c")
    s.text(L / 2, -530, "Окна открывания: все двери сдвинуты в пакеты — открыты две соседние секции целиком", 30, fill="#2c7a2c")
    s.dimv(0, H, -260, f"H = {H}", ext_from=-150)
    s.dimv(15, 15 + HD, L + 150, f"дверь {HD}", ext_from=L, side="right", size=32)
    s.text(L + 70, 1000, "Боковина П1", 30, rot=-90, fill="#333")
    s.path(f"M {L+420} {-900} L {L+300} {-900} M {L+330} {-880} L {L+300} {-900} L {L+330} {-920}", stroke="#c0392b", sw=5)
    s.text(L + 360, 950, "Вход", 34, fill="#c0392b")
    save("d01_fasad.svg", s)

def node(s, x, y, r, tx, ty, label, anchor):
    """Метка узла: окружность вокруг места, выноска и подпись со ссылкой на рисунок узла."""
    s.circle(x, y, r, stroke="#c0392b", sw=3)
    s.line(x + (r if tx > x else -r) * 0.7, y + (r if ty > y else -r) * 0.7, tx, ty, "#c0392b", 2.5)
    s.text(tx + (8 if anchor == "start" else -8), ty - 10, label, 28, anchor=anchor, fill="#c0392b", weight="bold")

# ---------- 2. План ----------
def plan():
    # y = расстояние от фасадной плоскости (0) к задней стене (450)
    s = Svg(-330, -700, L + 820, 1380, 0.45)
    s.hatch(-150, D, L + 400, 90); s.text(L / 2, D + 120, "Стена коридора (задняя)", 32, fill="#333")
    s.hatch(-150, -40, 150, D + 40); s.text(-75, 200, "Бетон", 30, rot=-90)
    s.rect(WPR, 0, T, D, fill=WOOD, stroke="#222", sw=3)
    s.rect(0, D - 350, 16, 300, fill=LDSP, stroke="#222", sw=2.5)
    for a, b in X_ST: s.rect(a, D - 350, T, DEPTH_IN, fill=LDSP, stroke="#222", sw=2.5)
    labels = ["С1 полки", "С2 полки", "С3 одежда", "С4 одежда"]
    for i, (a, b) in enumerate(SEC):
        s.rect(a, D - 350, b - a, DEPTH_IN, fill="none", stroke="#888", sw=1.5, extra='stroke-dasharray="12 8"')
        s.text((a + b) / 2 - (140 if i >= 2 else 0), 400 if i >= 2 else 300, labels[i], 34, weight="bold", fill="#333")
        if i >= 2:
            c = (a + b) / 2
            s.rect(c - 12, D - 330, 24, 300, fill="#999", stroke="#333", sw=1.5)
            for k in range(3):
                yy = D - 120 - k * 80
                s.line(c - 220, yy, c + 220, yy, "#2c7a2c", 5)
            s.text(c, 120 + 30, "штанга 300", 26, fill="#2c7a2c")
    # двери и направляющая
    s.rect(0, 0, TRACK, 80, fill="#eef0f2", stroke="#999", sw=1.5, extra='stroke-dasharray="10 6"')
    for i in range(4):
        y = 12 if LANE[i] == "передняя" else 48
        s.rect(DOOR_X[i], y, WD, 20, fill=PROF, stroke="#444", sw=2)
        s.text(DOOR_X[i] + WD / 2, y + 24 if y == 48 else y - 34, f"Д{i+1}", 26, fill="#333")
    # размеры
    xx = 0; chain = [16] + sum([[w, 16] for w in S], [])
    for w in chain:
        s.dimh(xx, xx + w, -110, "" if w == 16 else str(w), ext_from=0, size=30); xx += w
    for xx_ in [0, 726, 1452, 2018, 2584]: s.text(xx_ + 8, -160, "16", 22, fill="#1a4f8a")
    s.dimh(0, L, -230, f"{L}", ext_from=0, size=34)
    for k, (a, b) in enumerate(WIN):
        s.dimh(a, b, -330 - 70 * k, f"окно {k+1}", size=26, col="#2c7a2c")
    s.dimv(0, 100, L + 120, "100", ext_from=L, side="right", size=26)
    s.dimv(100, 440, L + 120, "340", ext_from=L, side="right", size=26)
    s.dimv(440, 450, L + 120, "", ext_from=L, side="right", size=26)
    s.text(L + 175, 445, "10", 22, fill="#1a4f8a", anchor="start")
    s.dimv(0, D, L + 230, f"D = {D}", ext_from=L + 140, side="right", size=30)
    s.dimv(100, 400, -220, "П2: 300", ext_from=0, size=26)
    s.path(f"M {L+400} 330 L {L+200} 330 M {L+240} 305 L {L+200} 330 L {L+240} 355", stroke="#c0392b", sw=5)
    s.text(L + 300, -290, "Вход", 34, fill="#c0392b")
    s.text(L / 2, -620, "Коридор (проход 1050)", 32, fill="#555")
    node(s, 8, 50, 70, 60, 175, "У3 → рис. 2.9", "start")
    node(s, L - 8, 225, 70, L + 255, 130, "У4 → рис. 2.10", "start")
    save("d02_plan.svg", s)

# ---------- 3. Разрез по С4 ----------
def razrez():
    s = Svg(-330, -260, 1150, H + 420, 0.5)
    s.hatch(-150, -60, 150, H + 150); s.text(-75, 1200, "Задняя стена", 34, rot=-90)
    s.hatch(-150, H, 800, 90)
    s.rect(-150, -60, 800, 60, fill="#efe7da", stroke="#999", sw=2)
    s.line(-150, 0, 650, 0, "#222", 4)
    s.rect(10, 5, DEPTH_IN, H_ANT - 5, fill="#f7f3ea", stroke="#aaa", sw=1.5)          # стойка П3.3 (за секцией)
    s.rect(10, H_ANT + T, DEPTH_IN, H_UP, fill="#f7f3ea", stroke="#aaa", sw=1.5)
    for yb, lab in [(313, "П7"), (844, "П7"), (H_ANT, "П4")]:
        s.rect(10, yb, DEPTH_IN, T, fill=LDSP, stroke="#222", sw=2.5)
        s.text(180, yb + 30, lab, 24)
    s.rect(30, H_ANT - 35, 300, 35, fill="#999", stroke="#333", sw=2)
    s.text(180, H_ANT - 90, "штанга выдвижная 300", 24)
    for k in range(5):
        s.rect(60 + k * 55, 960, 38, 880, fill="#f1ede6", stroke="#aaa", sw=1.5)
    s.rect(350, 0, 100, H, fill="#fdeeee", stroke="none", sw=0)
    s.rect(370, H - 30, 80, 30, fill="#d5d9dd", stroke="#555", sw=2)
    s.rect(375, 0, 70, 10, fill="#d5d9dd", stroke="#555", sw=2)
    s.rect(388, 15, 18, HD, fill=PROF, stroke="#555", sw=1.5)
    s.rect(424, 15, 18, HD, fill=PROF, stroke="#555", sw=1.5)
    s.text(470, 1300, "двери Д1–Д4 (2 полосы)", 26, rot=-90, anchor="middle", fill="#444")
    # размеры по высоте
    chain = [(0, 313), (313, 329), (329, 844), (844, 860), (860, H_ANT), (H_ANT, H_ANT + T), (H_ANT + T, 2450), (2450, H)]
    for a, b in chain:
        lab = str(b - a) if b - a > 12 else ""
        s.dimv(a, b, -230, lab, ext_from=-150, size=26)
    for a, b in [(313, 329), (844, 860), (H_ANT, H_ANT + T), (2450, H)]:
        s.text(-270, (a + b) / 2 - 8, str(b - a), 20, fill="#1a4f8a", anchor="end")
    s.dimv(15, 15 + HD, 560, f"дверь {HD}", ext_from=450, side="right", size=28)
    s.dimv(0, H, 660, f"H = {H}", ext_from=560, side="right", size=30)
    s.dimh(0, 10, -110, "", ext_from=0); s.dimh(10, 350, -110, "340", ext_from=0, size=26)
    s.dimh(350, 450, -110, "100", ext_from=0, size=26); s.dimh(0, 450, -180, "D = 450", ext_from=0, size=30)
    s.text(5, -60, "10", 20, fill="#1a4f8a")
    s.text(180, 600, "обувь, сумки", 24, fill="#555"); s.text(180, 180, "обувь", 24, fill="#555")
    s.text(180, 2200, "коробки", 24, fill="#555")
    node(s, 410, H - 20, 55, 300, 2370, "У1 → рис. 2.7", "end")
    node(s, 410, 18, 55, 300, 95, "У2 → рис. 2.8", "end")
    save("d03_razrez.svg", s)

# ---------- 4. Наполнение ----------
def napoln():
    s = Svg(-470, -330, L + 1000, H + 520, 0.4)
    env(s)
    s.rect(0, 10, 16, 2440, fill=LDSP, stroke="#222", sw=3); s.text(8, 2380, "П2", 22, rot=-90)
    s.rect(WPR, 0, T, H - 5, fill=WOOD, stroke="#222", sw=3); s.text(L - 8, 2380, "П1", 22, rot=-90)
    for k, (a, b) in enumerate(X_ST):
        s.rect(a, 5, T, H_ANT - 5, fill=LDSP, stroke="#222", sw=3)
        s.rect(a, H_ANT + T, T, H_UP, fill=LDSP, stroke="#222", sw=3)
        s.text(a + 8, 1100, f"П3.{k+1}", 22, rot=-90)
        s.text(a + 8, 2250, "П5", 22, rot=-90)
    s.rect(16, H_ANT, ANT_LEN, T, fill=LDSP, stroke="#222", sw=3); s.text(L / 2, H_ANT + 30, "П4 антресоль", 24)
    for i in (0, 1):
        a, b = SEC[i]
        for yb in SH_LEFT:
            s.rect(a, yb, b - a, T, fill=LDSP, stroke="#222", sw=2.5)
        s.text((a + b) / 2, SH_LEFT[2] + 160, "полки П6", 28, fill="#555")
    for i in (2, 3):
        a, b = SEC[i]; c = (a + b) / 2
        for yb in SH_RIGHT: s.rect(a, yb, b - a, T, fill=LDSP, stroke="#222", sw=2.5)
        s.rect(c - 14, H_ANT - 40, 28, 40, fill="#888", stroke="#333", sw=2)
        s.line(c, H_ANT - 40, c, H_ANT - 110, "#555", 4)
        s.path(f"M {c-220} {-(H_ANT-190)} L {c} {-(H_ANT-110)} L {c+220} {-(H_ANT-190)} Z", stroke="#777", sw=4)
        s.path(f"M {c-220} {-(H_ANT-190)} L {c-240} {-900} L {c+240} {-900} L {c+220} {-(H_ANT-190)} Z", fill="#f1ede6", stroke="#aaa", sw=3, extra='stroke-dasharray="16 10"')
        s.text(c, 1450, "штанга", 28); s.text(c, 1410, "выдвижная 300", 28)
        s.text(c, 600, "П7", 26, fill="#555"); s.text(c, 180, "П7", 26, fill="#555")
    for i in range(4):
        a, b = SEC[i]; s.text((a + b) / 2, 2220, "антресоль", 26, fill="#555")
    # ширины
    xx = 0
    for w in [16] + sum([[w, 16] for w in S], []):
        s.dimh(xx, xx + w, -110, "" if w == 16 else str(w), ext_from=0, size=30); xx += w
    s.dimh(0, L, -190, str(L), ext_from=0, size=34)
    s.text(L / 2, -270, "толщина всех стоек, П1 и П2 — 16", 26, fill="#1a4f8a")
    # высоты С1 (слева)
    y = 0; chain = []
    for g in GAPS_LEFT: chain.append((y, y + g)); y += g + T
    for a, b in chain: s.dimv(a, b, -260, str(b - a), ext_from=-150, size=26)
    s.dimv(H_ANT + T, H, -260, str(H - H_ANT - T), ext_from=-150, size=26)
    s.dimv(0, H_ANT, -380, str(H_ANT), ext_from=-270, size=30)
    # высоты С4 (справа)
    for a, b in [(0, 313), (329, 844), (860, H_ANT), (H_ANT + T, H)]:
        s.dimv(a, b, L + 140, str(b - a), ext_from=L, side="right", size=26)
    s.text(L / 2, -310, "", 10)
    save("d04_napolnenie.svg", s)

# ---------- 5. Узлы ----------
def u1():
    s = Svg(240, 2230, 420, 440, 1.6)
    s.hatch(240, H, 420, 160)
    s.rect(240, 2305, 210, H - 5 - 2305, fill="none", stroke="#888", sw=1.2, extra='stroke-dasharray="6 4"')
    s.text(300, 2400, "боковина П1", 11, fill="#666")
    s.text(300, 2388, "(за сечением)", 9, fill="#666")
    s.rect(370, H - 30, 80, 30, fill="#d5d9dd", stroke="#333", sw=1.5)
    for xx in (390, 410, 430): s.line(xx, H - 30, xx, H - 8, "#555", 1)
    s.rect(406, H, 8, 40, fill="#fff3c4", stroke="#333", sw=1); s.line(410, H - 2, 410, H + 45, "#000", 2)
    s.text(470, H + 60, "дюбель 6×50 + шуруп 4,5×50", 10, anchor="start")
    s.text(470, H + 48, "шаг ≤ 400, от торцов 50", 10, anchor="start")
    s.rect(388, 2305, 18, H - 32 - 2305, fill="#b9bec4", stroke="#555", sw=1)
    s.rect(424, 2305, 18, H - 32 - 2305, fill="#b9bec4", stroke="#555", sw=1)
    s.circle(397, H - 20, 6, fill="#666"); s.circle(433, H - 20, 6, fill="#666")
    s.line(450, 2305, 450, H + 5, "#c0392b", 1.5, 'stroke-dasharray="6 4"')
    s.text(458, 2290, "плоскость фасада = передняя", 10, anchor="start", fill="#c0392b")
    s.text(458, 2278, "кромка П1 = край направляющей", 10, anchor="start", fill="#c0392b")
    s.text(458, 2256, "* ширина профиля AS0713 — уточнить", 9, anchor="start", fill="#1f4e8c")
    s.text(458, 2245, "у дилера при заказе", 9, anchor="start", fill="#1f4e8c")
    s.dimh(370, 450, 2272, "≈80*", ext_from=2305, size=11)
    s.text(246, H - 20, "зазор 5 над П1 —", 9, anchor="start"); s.text(246, H - 31, "акриловый герметик", 9, anchor="start")
    s.line(340, H - 5, 349, H - 5, "#333", 1)
    s.text(480, H - 20, "подкладки при перепаде", 9, anchor="start"); s.text(480, H - 31, "потолка > 3 мм", 9, anchor="start")
    s.rect(240, 2620, 420, 50, fill="white", stroke="none", sw=0)
    s.text(450, 2638, "У1. Верхняя направляющая к бетонному потолку", 13, weight="bold")
    save("d05_u1.svg", s)
def u2():
    s = Svg(240, -130, 420, 330, 1.6)
    s.rect(240, -8, 420, 8, fill="#d9c3a0", stroke="#777", sw=1); s.text(250, -5, "ламинат", 7, anchor="start")
    s.rect(240, -11, 420, 3, fill="#bbb", stroke="none", sw=0)
    s.hatch(240, -70, 420, 59); s.text(260, -50, "стяжка — не сверлить", 10, anchor="start", fill="#c0392b")
    s.rect(375, 0, 70, 10, fill="#d5d9dd", stroke="#333", sw=1.5)
    s.rect(375, 0, 70, 1.5, fill="#e67e22", stroke="none", sw=0)
    s.text(460, 25, "скотч двусторонний,", 10, anchor="start"); s.text(460, 13, "2 полосы, по обезжиренному полу", 10, anchor="start")
    s.rect(388, 15, 18, 160, fill="#b9bec4", stroke="#555", sw=1); s.rect(424, 15, 18, 160, fill="#b9bec4", stroke="#555", sw=1)
    s.circle(397, 12, 5, fill="#666"); s.circle(433, 12, 5, fill="#666")
    s.rect(250, 5, 100, 170, fill="#f7f3ea", stroke="#888", sw=1)
    s.rect(250, 0, 100, 5, fill="#e8e0a0", stroke="#555", sw=0.8)
    s.text(300, 90, "стойка П3", 10); s.text(300, 78, "на подкладках", 10); s.text(300, 66, "1–10 мм", 10)
    s.text(460, 120, "положение — по отвесу от верхней", 10, anchor="start")
    s.text(460, 108, "направляющей, после навески дверей", 10, anchor="start")
    s.text(460, 96, "(контроль: отступ 18 или 9 мм от", 10, anchor="start")
    s.text(460, 84, "кромки П1 по инструкции Aristo)", 10, anchor="start")
    s.text(450, 185, "У2. Нижняя направляющая на плавающем ламинате", 13, weight="bold")
    save("d05_u2.svg", s)
def u3():
    s = Svg(-330, -110, 620, 690, 1.1)
    s.hatch(-140, -40, 140, D + 40); s.text(-70, 120, "бетонная перегородка", 12, rot=-90)
    s.hatch(-140, D, 420, 60); s.text(140, D + 30, "задняя стена", 12)
    s.rect(0, 100, 16, 300, fill=LDSP, stroke="#222", sw=1.5); s.text(28, 300, "П2", 12, anchor="start")
    s.rect(-55, 244, 55, 12, fill="#fff3c4", stroke="#333", sw=1); s.line(-60, 250, 16, 250, "#000", 2)
    s.line(-150, 268, -60, 250, "#333", 0.8); s.text(-150, 285, "дюбель 6×50 + шуруп 5×70,", 10, anchor="end"); s.text(-150, 273, "4 шт. по высоте,", 10, anchor="end"); s.text(-150, 261, "150 от кромки", 10, anchor="end")
    s.rect(16, 100, 260, 340, fill="none", stroke="#999", sw=1, extra='stroke-dasharray="6 4"'); s.text(150, 280, "полка П6 (С1)", 11, fill="#666")
    s.rect(0, 0, 280, 80, fill="#eef0f2", stroke="#bbb", sw=1, extra='stroke-dasharray="6 4"')
    s.rect(3.5, 12, 276, 20, fill="#b9bec4", stroke="#444", sw=1); s.text(140, 40, "Д1 (передняя полоса)", 10)
    s.path("M 0 -14 L 3.5 -18 L 0 -22 L 3.5 -26 L 0 -30", stroke="#2c7a2c", sw=1.5)
    s.text(10, -10, "шлегель — закрывает зазор 3,5 и неровность бетона до 5 мм", 9, anchor="start", fill="#2c7a2c")
    s.dimv(100, 400, 300, "300", side="right", size=11); s.dimv(0, 100, 300, "100", side="right", size=11)
    s.text(-320, -60, "Если бетон отклоняется от вертикали > 5 мм на высоту — добор ЛДСП 16 по всей", 10, anchor="start", fill="#c0392b")
    s.text(-320, -75, "высоте у фасада (из остатка листа 2); Wпр уменьшить на 16 и пересчитать двери.", 10, anchor="start", fill="#c0392b")
    s.text(-20, 555, "У3. Примыкание к бетонной перегородке (план)", 13, weight="bold")
    save("d05_u3.svg", s)
def u4():
    s = Svg(-200, -200, 1500, 2950, 0.3)
    s.hatch(-150, -60, 150, H + 120); s.text(-75, 1000, "задняя стена", 48, rot=-90)
    s.hatch(-150, H, 800, 80)
    s.rect(0, 0, D, H - 5, fill=WOOD, stroke="#222", sw=3)
    s.text(225, 1500, "П1", 64, weight="bold"); s.text(225, 1430, "вид изнутри", 40); s.text(225, 1380, "(сторона С4)", 40)
    LX = 680
    def lab(x, y, lines, col="#111"):
        s.line(x, y, LX - 15, y, "#555", 1.5)
        for i, t in enumerate(lines): s.text(LX, y + 12 - i * 50, t, 40, anchor="start", fill=col)
    for h in (200, 1200, 2200):
        s.rect(0, h - 20, 40, 40, fill="#888", stroke="#222", sw=2); lab(40, h, [f"уголок к задней стене, h = {h}"])
    s.rect(280, H - 45, 40, 40, fill="#888", stroke="#222", sw=2); lab(320, H - 25, ["уголок к потолку, на глубине 300", "(не перекрывать направляющую;", "ставится на шаге 2, до антресоли)"])
    for xx in (100, 250):
        s.rect(xx, H_ANT - 40, 40, 40, fill="#888", stroke="#222", sw=2)
    lab(290, H_ANT - 20, ["2 уголка к антресоли П4", "(под П4, низ П4 = 1960)"])
    s.line(10, H_ANT, 350, H_ANT, "#555", 2, 'stroke-dasharray="10 6"'); s.line(10, H_ANT + 16, 350, H_ANT + 16, "#555", 2, 'stroke-dasharray="10 6"')
    for yb in (310, 841):
        for xx in (450 - 37, 450 - 263): s.circle(xx, yb, 9, fill="#fff", stroke="#c0392b", sw=3)
        lab(450, yb, [f"полкодержатели, ось {yb} от пола", "(сверлить по месту, Ø5×10)"], col="#c0392b")
    s.rect(370, H - 35, 80, 30, fill="#d5d9dd", stroke="#555", sw=2, extra='stroke-dasharray="8 5"')
    s.dimh(0, D, -110, "450", ext_from=0, size=44)
    s.dimv(0, H - 5, 560, str(H - 5), ext_from=D, side="right", size=44)
    s.text(550, 2650, "У4. Крепление боковины П1 (вид изнутри шкафа)", 60, weight="bold")
    save("d05_u4.svg", s)

# ---------- 6. Дверь ----------
def dver():
    s = Svg(-330, -300, WD + 1350, HD + 460, 0.45)
    s.rect(0, 0, WD, HD, fill="none", stroke="#222", sw=2)
    s.rect(25, 23, WD - 50, HD - 46, fill="#f7f6f2", stroke="#666", sw=2)
    for xx in (0, WD - 25): s.rect(xx, 0, 25, HD, fill=PROF, stroke="#444", sw=2)
    s.rect(25, 0, WD - 50, 23, fill=PROF, stroke="#444", sw=1.5); s.rect(25, HD - 23, WD - 50, 23, fill=PROF, stroke="#444", sw=1.5)
    for xx in (80, WD - 80): s.circle(xx, 12, 12, fill="#666"); s.circle(xx, HD - 12, 12, fill="#666")
    s.text(WD / 2, HD / 2 + 80, "вставка ЛМДФ 10", 46); s.text(WD / 2, HD / 2 + 30, f"{INS[0]} × {INS[1]}", 46)
    s.text(WD / 2, HD - 70, "рамка верхняя AS0720", 40); s.text(WD / 2, 60, "рамка нижняя AS0721", 40)
    s.text(12, HD / 2, "профиль C AS0731", 36, rot=-90, fill="#222")
    s.dimh(0, WD, -90, f"Wд = {WD}", ext_from=0, size=44)
    s.dimh(25, WD - 25, -160, f"рамка {FRAME} (Wд − 51)", size=38)
    s.dimh((WD - INS[0]) / 2, (WD + INS[0]) / 2, HD + 90, f"вставка {INS[0]} (Wд − 36)", ext_from=HD, size=38)
    s.dimv(0, HD, -110, f"Hд = {HD}", ext_from=0, size=44)
    s.dimv(23, HD - 23, WD + 100, f"вставка {INS[1]} (Hд − 57)", ext_from=WD, side="right", size=38)
    s.text(WD + 200, HD - 100, "ролики верхние", 42, anchor="start"); s.text(WD + 200, 100, "ролики нижние (регулировка)", 42, anchor="start")
    s.text(WD + 200, 1500, "Состав одной двери:", 46, anchor="start", weight="bold")
    for k, t in enumerate(["профиль C — 2 × 2415", "рамка верхняя — 612", "рамка нижняя — 612", "вставка 627 × 2358", "ролики AS0160 — 1 компл.", "шлегель — 2 × 2415", "прищепки шлегеля — 4", f"вес ≈ {W_DOOR:.0f} кг"]):
        s.text(WD + 200, 1420 - k * 80, t, 42, anchor="start")
    save("d06_dver.svg", s)

# ---------- 7. Раскрой ----------
def raskroy(layout, fname, col, SHEET=SHEET16):
    sheets = len(layout)
    gap = 420
    t = 16 if "16" in layout[0][0] else 10
    s = Svg(-150, -260, SHEET[0] + 300, sheets * (SHEET[1] + gap) + 100, 0.42)
    stats, _ = check_layout(layout, t, SHEET)
    for k, (name, strips) in enumerate(layout):
        oy = (sheets - 1 - k) * (SHEET[1] + gap)
        s.rect(0, oy, SHEET[0], SHEET[1], fill="url(#waste)", stroke="#222", sw=3)
        s.rect(TRIM, oy + TRIM, SHEET[0] - 2 * TRIM, SHEET[1] - 2 * TRIM, fill="#fbe9e9", stroke="#c55", sw=1.5, extra='stroke-dasharray="10 6"')
        y = oy + SHEET[1] - TRIM
        for w, parts in strips:
            y -= w; x = TRIM
            for pos, l in parts:
                s.rect(x, y, l, w, fill=col, stroke="#222", sw=2.5)
                s.text(x + l / 2, y + w / 2 + 10, f"{pos}  {l}×{w}", 42 if l > 900 else 34, weight="bold")
                x += l + KERF
            y -= KERF
        if t == 10 and k == len(layout) - 1:
            s.text(SHEET[0] / 2, oy + (y - oy) / 2, "остаток: подкладки 10 мм, шаблон для полкодержателей", 40, fill="#7a3b3b")
        st = stats[k]
        s.text(0, oy + SHEET[1] + 40, f"{name}: {SHEET[0]} × {SHEET[1]}; обрезка 10 по периметру, пропил 4; использование {st['util']*100:.1f} %", 44, anchor="start", weight="bold")
        s.dimh(0, SHEET[0], oy - 70, str(SHEET[0]), ext_from=oy, size=34)
        s.dimv(oy, oy + SHEET[1], -60, str(SHEET[1]), ext_from=0, size=34)
    save(fname, s)
    return stats

fasad(); plan(); razrez(); napoln(); u1(); u2(); u3(); u4(); dver()
raskroy(LAYOUT16, "d07_raskroy16.svg", "#ece3d3")
raskroy(LAYOUT10, "d08_raskroy10.svg", "#f4f4f0", SHEET10)
import json; json.dump(VB, open(os.path.join(OUT, "_viewbox.json"), "w"))
print(VB)
