# Исходные данные, расчёт и деталировка. Все размеры — мм.
import math
L, H, D, T = 2600, 2460, 450, 16
WPR = L - T                       # ширина проёма под двери
N_DOORS, N_OV = 4, 3              # 4 двери, 3 перекрытия (схема I-----____-----____I)
HD = H - 45                       # Aristo «Стандарт», обычная нижняя направляющая
WD = math.ceil((WPR - 10 + N_OV * 25) / N_DOORS)   # профиль C, шлегель
INS = (WD - 36, HD - 57)          # вставка ЛДСП 10 мм
FRAME = WD - 51                   # рамка верхняя/нижняя
TRACK = WPR - 2                   # направляющие
GAP_SIDE = (WPR - (N_DOORS * WD - N_OV * 25)) / 2
DOOR_X = [GAP_SIDE + i * (WD - 25) for i in range(N_DOORS)]
LANE = ["передняя", "задняя", "передняя", "задняя"]
prof_kg = 0.512 * HD / 1000 * 2 + (0.241 + 0.493) * FRAME / 1000
W_DOOR = (INS[0] * INS[1] / 1e6 * 8 + prof_kg) * 1.05
# окна открывания (все двери сдвинуты в пакеты)
WIN = [(0, WPR - GAP_SIDE - 2 * WD), (GAP_SIDE + WD, WPR - GAP_SIDE - WD), (GAP_SIDE + 2 * WD, WPR)]

# Секции и стойки (x от плоскости бетонной перегородки)
S = [710, 710, 550, 550]
X_P2 = (0, 16)
X_ST = []      # (лев, прав) нижних стоек
x = 16
SEC = []
for i, w in enumerate(S):
    SEC.append((x, x + w)); x += w
    if i < 3: X_ST.append((x, x + T)); x += T
assert x == WPR, x
X_SIDE = (WPR, L)
# Высоты
H_ANT = 1960                      # низ антресоли
SH_LEFT = [313, 642, 971, 1300, 1630]   # низ полок С1, С2
SH_RIGHT = [313, 844]                   # низ полок С3, С4
H_UP = 2450 - (H_ANT + T)               # верхние стойки 474
DEPTH_IN = 340; BACK_GAP = 10
P2_DEPTH = 300

def chk():
    gaps = [SH_LEFT[0]] + [SH_LEFT[i+1] - SH_LEFT[i] - T for i in range(4)] + [H_ANT - SH_LEFT[-1] - T]
    assert sum(gaps) + 5 * T == H_ANT, gaps
    assert SH_RIGHT[0] + T + (SH_RIGHT[1] - SH_RIGHT[0] - T) + T + (H_ANT - SH_RIGHT[1] - T) == H_ANT
    assert 16 * 5 + sum(S) == L
    return gaps
GAPS_LEFT = chk()

# Деталировка: поз, наименование, L, W, t, кол-во, кромки (L1 перед, L2 зад, W1, W2), примечание присадки
def hole_from_top(top_elev, sb): return top_elev - (sb - 3)
P3_TOP = H_ANT
holes_L = [hole_from_top(P3_TOP, s) for s in SH_LEFT]        # 1650, 1321, ...
holes_R = [hole_from_top(P3_TOP, s) for s in SH_RIGHT]       # 1650, 1119
P2_TOP = 2450
holes_P2 = [hole_from_top(P2_TOP, s) for s in SH_LEFT]
ANT_X = [ (a + b) / 2 - 16 for a, b in X_ST ]                 # центры стоек от левого торца антресоли
ANT_LEN = WPR - 16

PARTS = [
 dict(pos="П1", name="Боковина правая (видимая)", L=H - 5, W=D, t=16, n=1, e=("2", "—*", "0,4", "0,4"),
      drill="Из цеха без отверстий. Отверстия Ø5×8 под полки С4 сверлит сборщик по месту (лист П1, шаг 10). *Задняя кромка без кромки — подгонка по стене."),
 dict(pos="П2", name="Стойка пристенная (к бетону)", L=2440, W=P2_DEPTH, t=16, n=1, e=("2", "0,4", "0,4", "0,4"),
      drill=f"Сверлит сборщик по листу П2. Правая пласть: 10 глухих Ø5×8 под полкодержатели — от верхнего торца {', '.join(str(h) for h in holes_P2)}; от передней кромки 37 и 263. "
            "4 сквозных Ø5,5 с зенковкой со стороны правой пласти (крепление к бетону) — от верхнего торца 100, 700, 1300, 2100; от передней кромки 150. "
            "Метка низа антресоли — 490 от верхнего торца."),
 dict(pos="П3.1", name="Стойка нижняя между С1 и С2", L=H_ANT - 5, W=DEPTH_IN, t=16, n=1, e=("2", "0,4", "—", "0,4"),
      drill=f"Сверлит сборщик по листу П3.1. Сквозные Ø5 — от верхнего торца {', '.join(str(h) for h in holes_L)}; от передней кромки 37 и 263. Торец под конфирматы — по месту через П4."),
 dict(pos="П3.2", name="Стойка нижняя между С2 и С3", L=H_ANT - 5, W=DEPTH_IN, t=16, n=1, e=("2", "0,4", "—", "0,4"),
      drill=f"Сверлит сборщик по листу П3.2. Сквозные Ø5 — {holes_L[0]} от верхнего торца. Левая пласть (сторона С2), глухие Ø5×8 — {', '.join(str(h) for h in holes_L[1:])}. Правая пласть (сторона С3), глухие Ø5×8 — {holes_R[1]}. Все — 37 и 263 от передней кромки."),
 dict(pos="П3.3", name="Стойка нижняя между С3 и С4", L=H_ANT - 5, W=DEPTH_IN, t=16, n=1, e=("2", "0,4", "—", "0,4"),
      drill=f"Сверлит сборщик по листу П3.3. Сквозные Ø5 — от верхнего торца {holes_R[0]} и {holes_R[1]}; 37 и 263 от передней кромки."),
 dict(pos="П4", name="Антресоль (цельная)", L=ANT_LEN, W=DEPTH_IN, t=16, n=1, e=("2", "0,4", "—", "—"),
      drill=f"Из цеха без отверстий. Конфирматы сверлит сборщик по месту сверлом под конфирмат: оси стоек от левого торца {', '.join(str(int(a)) for a in ANT_X)}; сверху в П3 — 50 и 290 от передней кромки. П5 крепится к П4 уголками, без конфирматов."),
 dict(pos="П5", name="Стойка верхняя (антресоль)", L=H_UP, W=DEPTH_IN, t=16, n=3, e=("2", "0,4", "0,4", "—"),
      drill="Без присадки. Крепится уголками: 2 к П4 и 1 к задней стене (шаг 7). Конфирматы снизу через П4 невозможны — под П5 стоит П3."),
 dict(pos="П6", name="Полка С1/С2", L=S[0] - 2, W=DEPTH_IN, t=16, n=10, e=("2", "0,4", "—", "—"), drill="Без присадки."),
 dict(pos="П7", name="Полка С3/С4", L=S[2] - 2, W=DEPTH_IN, t=16, n=4, e=("2", "0,4", "—", "—"), drill="Без присадки."),
 dict(pos="В", name="Вставка двери", L=INS[1], W=INS[0], t=10, n=N_DOORS, e=("—", "—", "—", "—"), drill="Без присадки. Лицевая — белая сторона; обратная сторона (без покрытия) — внутрь шкафа."),
]
MAT16 = "ЛДСП 16 мм белая гладкая SwissKrono K110 SM, лист 2750×1830"
MAT10 = "ЛМДФ 10 мм односторонняя белая гладкая Kastamonu, лист 2800×2070"
for p in PARTS: p["mat"] = MAT10 if p["t"] == 10 else MAT16

def edge_len(code):
    tot = 0
    for p in PARTS:
        for i, e in enumerate(p["e"]):
            if e == code: tot += (p["L"] if i < 2 else p["W"]) * p["n"]
    return tot
E2 = edge_len("2"); E04 = edge_len("0,4")
AREA16 = sum(p["L"] * p["W"] * p["n"] for p in PARTS if p["t"] == 16) / 1e6
AREA10 = sum(p["L"] * p["W"] * p["n"] for p in PARTS if p["t"] == 10) / 1e6

# Раскрой: лист 2750×1830, обрезка 10 мм по периметру, пропил 4 мм
SHEET = SHEET16 = (2750, 1830); SHEET10 = (2800, 2070); TRIM = 10; KERF = 4
LAYOUT16 = [
  ("Лист 1 — ЛДСП 16", [ (450, [("П1", H - 5)]), (340, [("П4", ANT_LEN)]), (340, [("П3.1", H_ANT - 5), ("П7", S[2] - 2)]),
                          (340, [("П3.2", H_ANT - 5), ("П7", S[2] - 2)]), (300, [("П2", 2440)]) ]),
  ("Лист 2 — ЛДСП 16", [ (340, [("П3.3", H_ANT - 5), ("П7", S[2] - 2)]), (340, [("П6", S[0] - 2)] * 3 + [("П7", S[2] - 2)]),
                          (340, [("П6", S[0] - 2)] * 3 + [("П5", H_UP)]), (340, [("П6", S[0] - 2)] * 3 + [("П5", H_UP)]),
                          (340, [("П6", S[0] - 2), ("П5", H_UP)]) ]),
]
LAYOUT10 = [
  ("Лист 3 — ЛМДФ 10", [ (INS[0], [("В", INS[1])]), (INS[0], [("В", INS[1])]), (INS[0], [("В", INS[1])]) ]),
  ("Лист 4 — ЛМДФ 10", [ (INS[0], [("В", INS[1])]) ]),
]
def check_layout(layouts, t, SHEET=SHEET16):
    use_w = SHEET[1] - 2 * TRIM; use_l = SHEET[0] - 2 * TRIM
    count = {}; stats = []; cut_total = 0
    for name, strips in layouts:
        wsum = sum(w for w, _ in strips) + KERF * (len(strips) - 1)
        assert wsum <= use_w, (name, wsum)
        area = 0
        cut = 2 * SHEET[0] + 2 * SHEET[1]            # обрезка по периметру
        for w, parts in strips:
            lsum = sum(l for _, l in parts) + KERF * (len(parts) - 1)
            assert lsum <= use_l, (name, lsum)
            cut += use_l                              # продольный рез полосы
            cut += w * len(parts)                     # поперечные резы
            for pos, l in parts:
                count[pos] = count.get(pos, 0) + 1; area += l * w
        cut_total += cut
        stats.append(dict(name=name, area=area / 1e6, util=area / (SHEET[0] * SHEET[1]), wsum=wsum, cut=cut / 1000))
    for p in PARTS:
        if p["t"] == t: assert count.get(p["pos"], 0) == p["n"], (p["pos"], count.get(p["pos"]))
    assert set(count) == {p["pos"] for p in PARTS if p["t"] == t}
    return stats, cut_total / 1000
ST16, CUT16 = check_layout(LAYOUT16, 16)
ST10, CUT10 = check_layout(LAYOUT10, 10, SHEET10)
N16, N10 = len(LAYOUT16), len(LAYOUT10)

# Присадка: число отверстий
HOLES = 14 + 10 + 12 + 4   # сверлит сборщик: П2, П3.1, П3.2, П3.3 (без конфирматов и П1)

if __name__ == "__main__":
    print(dict(WPR=WPR, HD=HD, WD=WD, INS=INS, FRAME=FRAME, TRACK=TRACK, GAP_SIDE=GAP_SIDE, DOOR_X=DOOR_X, W_DOOR=round(W_DOOR, 1), WIN=WIN))
    print("SEC", SEC, "ST", X_ST, "gaps", GAPS_LEFT, "holesL", holes_L, "holesR", holes_R, "P2", holes_P2, "ANT_X", ANT_X, ANT_LEN)
    print("E2", E2, "E04", E04, "A16", AREA16, "A10", AREA10)
    print(ST16, CUT16); print(ST10, CUT10)
    # окна: проверить, что секции целиком в окнах
    for i, (a, b) in enumerate(SEC):
        ok = [j for j, (u, v) in enumerate(WIN) if u <= a and b <= v]
        print("секция", i + 1, (a, b), "окна", ok)
    for i in (2, 3):
        c = sum(SEC[i]) / 2; print("штанга", i + 1, c, "плечики", c - 220, c + 220, [j for j, (u, v) in enumerate(WIN) if u <= c - 230 and c + 230 <= v])
