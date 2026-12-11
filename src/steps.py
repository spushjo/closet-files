# Иллюстрации пошаговой сборки (аксонометрия) — i01…i12
import os, sys, json
from iso import Iso, P, COL
from data import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SIZES = {}
FR, BK = 100, 440            # передняя и задняя кромки корпуса (от плоскости фасада)
ST_C = [(a + b) / 2 for a, b in X_ST]   # оси стоек 734, 1460, 2026

def room(s, ceiling=True):
    s.box(-120, 0, 0, 0, 450, H, kind="wall")                 # бетонная перегородка
    s.box(-120, 450, 0, L + 60, 560, H, kind="wall")           # задняя стена
    s.box(-120, -420, -40, L + 260, 450, 0, kind="floor")      # пол (ламинат)
    if ceiling:
        s.line3((0, 0, H), (0, 450, H), "#777", 2.5, "18 10")
        s.line3((0, 450, H), (L + 60, 450, H), "#777", 2.5, "18 10")
        s.text2(*_p(-100, 450, H + 50), "потолок (бетон)", 34, "start", "#666")

def _p(x, y, z):
    X, Y = P(x, y, z); return X, Y

def add_p2(s, k="old"): s.box(0, FR, 10, 16, FR + P2_DEPTH, 2450, kind=k)
def add_p3(s, k="old"):
    for a, b in X_ST: s.box(a, FR, 5, b, BK, H_ANT, kind=k)
def add_p4(s, k="old"): s.box(16, FR, H_ANT, WPR, BK, H_ANT + T, kind=k)
def add_p5(s, k="old"):
    for a, b in X_ST: s.box(a, FR, H_ANT + T, b, BK, 2450, kind=k)
def add_p1(s, k="old"): s.box(WPR, 0, 0, L, D, H - 5, kind=k)
def add_shelves(s, k="old"):
    for i in (0, 1):
        a, b = SEC[i]
        for z in SH_LEFT: s.box(a + 1, FR, z, b - 1, BK, z + T, kind=k)
    for i in (2, 3):
        a, b = SEC[i]
        for z in SH_RIGHT: s.box(a + 1, FR, z, b - 1, BK, z + T, kind=k)
def add_rods(s, k="metal"):
    for i in (2, 3):
        c = sum(SEC[i]) / 2
        s.box(c - 15, FR + 10, H_ANT - 35, c + 15, FR + 310, H_ANT, kind=k)
def add_top_track(s, k="metal"): s.box(0, 0, H - 30, TRACK, 80, H, kind=k, col="#c9ced3" if k == "new" else None)
def add_bot_track(s, k="metal"): s.box(0, 5, 0, TRACK, 75, 10, kind=k)
def add_doors(s, k="door", only=None, op=0.92):
    for i in range(4):
        if only is not None and i not in only: continue
        y = 12 if LANE[i] == "передняя" else 48
        s.box(DOOR_X[i], y, 15, DOOR_X[i] + WD, y + 20, 15 + HD, kind=k, col="#cfd6dd", op=op)

def save(name, s, title):
    svg, wh = s.svg(title, 1600)
    open(os.path.join(OUT, name + ".svg"), "w").write(svg); SIZES[name + ".svg"] = wh

LEG = {}
def C(s, name, p3, dx, dy, num, text, label=None):
    s.callout(p3, dx, dy, [label] if label else None, num=num)
    LEG.setdefault(name, []).append((num, text))

# ---- Общий вид с позициями ----
def i00():
    s = Iso(); room(s); n = "i00_obshiy"
    add_p2(s); add_p3(s); add_p4(s); add_p5(s); add_p1(s); add_shelves(s); add_rods(s); add_top_track(s); add_bot_track(s)
    lab = lambda p, dx, dy, t: s.callout(p, dx, dy, [t])
    lab((8, FR, 2300), -300, 160, "П2")
    lab((ST_C[0], FR, 1200), -420, -380, "П3.1")
    lab((ST_C[1], FR, 1000), -300, -620, "П3.2")
    lab((ST_C[2], FR, 700), -200, -820, "П3.3")
    lab((900, FR, H_ANT + T), -200, 560, "П4")
    lab((ST_C[2], FR, 2250), 180, 520, "П5")
    lab((L, D / 2, 1300), 260, 0, "П1")
    lab((370, FR, SH_LEFT[2] + T), -620, 160, "П6")
    lab((SEC[3][0] + 200, FR, SH_RIGHT[1] + T), 700, -300, "П7")
    lab((sum(SEC[3]) / 2, FR + 10, H_ANT - 20), 760, 60, "штанги")
    lab((1300, 0, H - 15), 200, 420, "направляющая верхняя")
    lab((1300, 5, 10), 260, -260, "направляющая нижняя")
    for k, (a, b) in enumerate(SEC):
        s.text2(*_p((a + b) / 2, FR, 1450 if k < 2 else 1250), f"С{k+1}", 96, "middle", "#1f4e8c", "bold")
    save(n, s, None)

def i01():
    s = Iso(); room(s); n = "i01_razmetka"; red = "#c0392b"
    s.line3((0, 450, H_ANT), (L, 450, H_ANT), red, 6, "30 12"); s.line3((0, 0, H_ANT), (0, 450, H_ANT), red, 6, "30 12")
    C(s, n, (2100, 450, H_ANT), 300, 300, 1, "Горизонт 1960 (низ антресоли) — лазером на задней стене и перегородке. Отсчёт от наивысшей точки пола в нише.", "1960")
    for k, x in enumerate(ST_C):
        s.line3((x, 450, 0), (x, 450, H_ANT), "#1f4e8c", 5, "18 9")
        s.text2(*_p(x - 10, 450, 2120), f"{x:g}", 64, "middle", "#1f4e8c", "bold")
    C(s, n, (ST_C[1], 450, 900), 420, -60, 2, "Оси стоек П3 на задней стене: 734, 1460, 2026 от перегородки (вертикальные линии от пола до горизонта 1960).")
    s.line3((-120, 0, 0), (L + 220, 0, 0), red, 6, "30 12")
    C(s, n, (500, 0, 0), -200, -320, 3, "Линия фасада на полу и на потолке: 450 от задней стены. По ней встанут передняя кромка П1 и передний край верхней направляющей.")
    s.line3((WPR, 0, 0), (WPR, 450, 0), red, 6); s.line3((WPR, 0, H), (WPR, 450, H), red, 6, "20 10")
    s.line3((WPR, 0, 0), (WPR, 0, H), red, 3, "10 12")
    C(s, n, (WPR, 220, 0), 340, -300, 4, f"Линия внутренней пласти П1: {WPR} от перегородки на полу; на потолок перенести отвесом или лазерным крестом.")
    s.line3((0, 100, 0), (L, 100, 0), "#2c7a2c", 5, "14 10")
    C(s, n, (1300, 100, 0), -260, -560, 5, "Линия передних кромок корпуса: 100 от линии фасада (П2, П3, П4, П5 и полки стоят передними кромками на ней).")
    s.dim3((L + 300, 0, 0), (L + 300, 450, 0), "450", size=60)
    save(n, s, None)

def i02():
    s = Iso(); room(s); n = "i02_p2"
    add_p2(s, "new")
    for h in (100, 700, 1300, 2100): s.dot(16, FR + 150, 2450 - h, 14)
    C(s, n, (16, FR + 150, 2450 - 700), 420, 160, 1, "4 крепления к бетону: дюбель 6×50 + шуруп 5×70 через отверстия Ø5,5 с зенковкой в П2 (100, 700, 1300 и 2100 от верхнего торца, 150 от передней кромки).", "П2")
    C(s, n, (16, FR, 10), 420, -160, 2, "Под низ П2 — подкладки 10 мм (обрезки ЛМДФ): верх П2 должен быть на 2450, метка «низ антресоли» на П2 — на горизонте 1960.")
    s.dim3((16, 0, 40), (16, FR, 40), "100", size=60)
    C(s, n, (16, FR, 1500), 600, 420, 3, "Передняя кромка П2 — на линии 5 (100 от фасада). Ряды отверстий под полки смотрят в сторону С1.")
    save(n, s, None)

def corner(s, x, z, side, k="new"):
    if side < 0: s.box(x - 4, BK - 50, z, x, BK + 10, z + 35, kind=k, col="#7f8a94")
    else: s.box(x, BK - 50, z, x + 4, BK + 10, z + 35, kind=k, col="#7f8a94")

def i03():
    s = Iso(); room(s); n = "i03_p3"
    add_p2(s); add_p3(s, "new")
    for (a, b) in X_ST:
        for z in (200, 1500): corner(s, b, z, 1)
    C(s, n, (X_ST[2][1] + 4, BK - 20, 1500), 480, 360, 1, "На каждую стойку 2 уголка 50×50 на высоте ≈ 200 и ≈ 1500, справа от стойки: к стене — дюбель 6×50 + шуруп 4,5×50, к стойке — 2 шурупа 4×16.")
    for (a, b) in X_ST: s.dot((a + b) / 2, FR + 170, 5, 12, "#e67e22")
    C(s, n, (X_ST[1][1], FR + 170, 5), 560, -260, 2, "Подкладки под стойки так, чтобы верхний торец был ровно на горизонте 1960 (номинально 5 мм).")
    for k, (a, b) in enumerate(SEC[:3]):
        s.dim3((a, FR, 260), (b, FR, 260), str(b - a), size=64)
    s.dim3((L - 40, FR, 0), (L - 40, FR, H_ANT), "1960", size=64)
    C(s, n, (X_ST[0][0], FR, 1800), -420, 240, 3, "Передние кромки стоек — на линии 100 от фасада, сзади зазор 10 до стены. Ширины в свету внизу и вверху: 710, 710, 550.")
    save(n, s, None)

def i04():
    s = Iso(); room(s); n = "i04_p4"
    add_p2(s); add_p3(s); add_p4(s, "new")
    for c in ST_C:
        for y in (50, 290): s.dot(c, FR + y, H_ANT + T, 13)
    C(s, n, (ST_C[1], FR + 50, H_ANT + T), 300, 460, 1, "6 конфирматов 7×50 сверху в торцы стоек П3: сверлить сверлом под конфирмат прямо через П4 в торец, 50 и 290 от передней кромки, по осям стоек.", "П4")
    C(s, n, (16, FR, H_ANT), -360, -300, 2, "Левый торец П4 — вплотную к П2; снизу 2 уголка 50×50 П2–П4 (шурупы 4×16).")
    C(s, n, (2300, FR, H_ANT + T), 300, 300, 3, "П4 длиной 2568 поднимать и укладывать вдвоём.")
    save(n, s, None)

def i05():
    s = Iso(); room(s); n = "i05_p5"
    add_p2(s); add_p3(s); add_p4(s); add_p5(s, "new")
    for c in ST_C:
        for y in (110, 230): s.dot(c, FR + y, H_ANT, 13)
    C(s, n, (ST_C[2], FR + 110, H_ANT), 460, -340, 1, "Снизу через П4 — по 2 конфирмата 7×50 в нижний торец каждой П5 (110 и 230 от передней кромки). Отверстия не совпадают с конфирматами шага 6.")
    C(s, n, (ST_C[0], FR, 2300), -400, 300, 2, "П5 высотой 474 задвигать спереди в просвет 484 и ставить точно над стойкой П3.", "П5")
    save(n, s, None)

def i06():
    s = Iso(); room(s); n = "i06_p1"
    add_p2(s); add_p3(s); add_p4(s); add_p5(s)
    s.box(WPR, 0, 0, L, D, H - 5, kind="new", op=0.45)
    for z in (200, 1200, 2200): s.dot(WPR - 2, BK - 20, z + 17, 18, "#55606a")
    s.dot(WPR - 2, 300, H - 30, 18, "#55606a")
    for y in (FR + 60, FR + 280): s.dot(WPR - 2, y, H_ANT - 20, 18, "#55606a")
    C(s, n, (WPR - 2, BK - 20, 1217), 420, 480, 1, "3 уголка к задней стене на высоте 200, 1200 и 2200 — изнутри, со стороны С4.")
    C(s, n, (WPR - 2, 300, H - 30), -620, 240, 2, "1 уголок к потолку на глубине 300 от фасада — так он не мешает верхней направляющей.")
    C(s, n, (L, 0, 1300), 380, -80, 3, "Передняя кромка П1 — в плоскости фасада; вертикаль не хуже 1 мм на 2 м.", "П1")
    C(s, n, (L, D, H - 5), 380, 200, 4, "Зазор 5 мм над П1 — белый акриловый герметик после монтажа.")
    C(s, n, (WPR - 2, FR + 60, H_ANT - 20), -560, -420, 5, "2 уголка П1–П4 под антресолью.")
    save(n, s, None)

def i07():
    s = Iso(); room(s); n = "i07_polki"
    add_p2(s); add_p3(s); add_p4(s); add_p5(s); add_p1(s); add_shelves(s, "new")
    C(s, n, (SEC[0][0] + 100, FR, SH_LEFT[4] + T), -340, 340, 1, "С1 и С2: по 5 полок П6 (708 × 340), низ полок на 313, 642, 971, 1300, 1630 от пола.", "П6")
    C(s, n, (SEC[3][1] - 80, FR, SH_RIGHT[1] + T), 340, 300, 2, "С3 и С4: по 2 полки П7 (548 × 340), низ полок на 313 и 844.", "П7")
    C(s, n, (SEC[3][1], FR + 37, SH_RIGHT[0] - 3), 420, -200, 3, "В П1 отверстия Ø5 × 10 сверлить по месту: лазером перенести высоту с отверстий П3.3, 37 и 263 от передней кромки.")
    C(s, n, (SEC[1][0] + 300, FR, SH_LEFT[0]), -240, -420, 4, "Кромка 2 мм у полок — вперёд, к дверям.")
    save(n, s, None)

def i08():
    s = Iso(); room(s); n = "i08_shtangi"
    add_p2(s); add_p3(s); add_p4(s); add_p5(s); add_p1(s); add_shelves(s); add_rods(s, "new")
    C(s, n, (sum(SEC[2]) / 2, FR + 10, H_ANT - 30), -300, -460, 1, "Штанга С3 — по центру секции, ось 1743 от перегородки.")
    C(s, n, (sum(SEC[3]) / 2, FR + 10, H_ANT - 30), 340, -260, 2, "Штанга С4 — ось 2309 от перегородки. Обе: от 110 до 410 от плоскости фасада (10 от передней кромки П4), шурупы 4×16 в П4.")
    save(n, s, None)

def i09():
    s = Iso(); room(s); n = "i09_verh"
    add_p2(s); add_p3(s); add_p4(s); add_p5(s); add_p1(s); add_shelves(s); add_rods(s); add_top_track(s, "new")
    for x in [50 + 400 * k for k in range(7)] + [TRACK - 50]: s.dot(x, 40, H - 30, 12)
    C(s, n, (1250, 40, H - 30), 240, -420, 1, "Крепление к бетонному потолку: дюбели 6×50 + шурупы 4,5×50, шаг не более 400, 50 от торцов. Перед каждой точкой — детектор проводки.")
    C(s, n, (0, 0, H - 15), -300, 200, 2, f"Длина направляющей {TRACK} (Wпр − 2), зазоры у торцов по 1 мм.")
    C(s, n, (WPR, 0, H - 30), 340, -60, 3, "Передний край направляющей — в плоскости передней кромки П1 (линия фасада).")
    save(n, s, None)

def i10():
    s = Iso(); room(s); n = "i10_dveri"
    add_p2(s); add_p3(s); add_p4(s); add_p5(s); add_p1(s); add_shelves(s); add_rods(s); add_top_track(s); add_bot_track(s, "new")
    add_doors(s, "new", only=[1, 2], op=0.55)
    C(s, n, (DOOR_X[1] + WD / 2, 48, 1200), -460, 300, 1, "Д2 и Д4 — в заднюю полосу направляющих.", "Д2")
    C(s, n, (DOOR_X[2] + WD / 2, 12, 900), 300, 380, 2, "Д1 и Д3 — в переднюю полосу.", "Д3")
    C(s, n, (1900, 5, 10), 440, -240, 3, "Нижняя направляющая: сначала без скотча найти положение, при котором двери стоят по отвесу, обвести, затем 2 полосы скотча. Пол не сверлить.")
    save(n, s, None)

for f in (i00, i01, i02, i03, i04, i05, i06, i07, i08, i09, i10): f()
json.dump(dict(sizes=SIZES, legend=LEG), open(os.path.join(OUT, "_iso.json"), "w"), ensure_ascii=False)
print(SIZES)
