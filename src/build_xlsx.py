import sys
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from smeta import *

OUT = sys.argv[1]
wb = Workbook()
thin = Side(style="thin", color="999999")
BRD = Border(left=thin, right=thin, top=thin, bottom=thin)
HF = PatternFill("solid", fgColor="DCE6F1")
GF = PatternFill("solid", fgColor="F2F2F2")
YF = PatternFill("solid", fgColor="FFF2CC")
WR = Alignment(wrap_text=True, vertical="top")
RUB = '#,##0.00" ₽"'

def header(ws, row, names, widths):
    for i, (n, w) in enumerate(zip(names, widths), 1):
        c = ws.cell(row=row, column=i, value=n); c.font = Font(bold=True); c.fill = HF; c.border = BRD
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 32

def cellw(ws, r, c, v, fmt=None, fill=None, bold=False):
    x = ws.cell(row=r, column=c, value=v); x.border = BRD; x.alignment = WR
    if fmt: x.number_format = fmt
    if fill: x.fill = fill
    if bold: x.font = Font(bold=True)
    return x

# ---------- Смета ----------
ws = wb.active; ws.title = "Смета"
ws["A1"] = "Смета: встроенный шкаф-купе 2600×2460×450, вариант А (ред.), Челябинск"; ws["A1"].font = Font(bold=True, size=13)
ws["A2"] = (f"Цены и наличие проверены на сайтах магазинов Челябинска {DATE}. Каждая позиция — со ссылкой на карточку товара. "
            "Резерв 15 % на крепёж и кромку уже заложен в колонке «К покупке». Жёлтые ячейки можно менять — суммы и итоги пересчитаются.")
ws["A2"].alignment = WR; ws.merge_cells("A2:O2"); ws.row_dimensions[2].height = 30
cols = ["№", "Группа", "Наименование", "Артикул", "Ссылка", "Ед.", "Кратность продажи", "Потребность", "К покупке",
        "Цена, ₽", "Сумма, ₽", "Статус", "Магазин (Челябинск)", "Наличие на дату проверки", "Дата проверки"]
header(ws, 4, cols, [5, 12, 50, 22, 34, 7, 13, 24, 9, 12, 14, 22, 40, 20, 11])
r0 = 5
for i, row in enumerate(ROWS):
    g, name, art, link, unit, mult, need, qty, price, st, shop, stock = row
    r = r0 + i
    vals = [i + 1, g, name, art, "открыть" if link else "—", unit, mult, need, qty, price, f"=I{r}*J{r}", st, shop, stock, DATE]
    for c, v in enumerate(vals, 1):
        x = cellw(ws, r, c, v, fill=YF if c in (9, 10) else None)
        if c in (10, 11): x.number_format = RUB
        if c == 5 and link: x.hyperlink = link; x.font = Font(color="1F4E8C", underline="single")
r_end = r0 + len(ROWS) - 1
rs = r_end + 2
ws.cell(row=rs, column=3, value="Итоги по группам").font = Font(bold=True)
rng = lambda col: f"{col}{r0}:{col}{r_end}"
lines = [(g, f'=SUMIF({rng("B")},"{g}",{rng("K")})') for g in GROUPS]
for k, (n, f) in enumerate(lines):
    rr = rs + 1 + k
    cellw(ws, rr, 3, n); x = cellw(ws, rr, 11, f, RUB)
rr_tot = rs + 1 + len(lines)
cellw(ws, rr_tot, 3, "ВСЕГО (без работы мастера)", bold=True, fill=GF); x = cellw(ws, rr_tot, 11, f"=SUM(K{rs+1}:K{rr_tot-1})", RUB, GF, True)
cellw(ws, rr_tot + 1, 3, "Контроль: сумма всех строк"); cellw(ws, rr_tot + 1, 11, f"=SUM({rng('K')})", RUB)
cellw(ws, rr_tot + 2, 3, "Бюджет без работы мастера"); cellw(ws, rr_tot + 2, 11, 100000, RUB)
cellw(ws, rr_tot + 3, 3, "Остаток бюджета"); cellw(ws, rr_tot + 3, 11, f"=K{rr_tot+2}-K{rr_tot}", RUB)
ws.freeze_panes = "D5"
SMETA_TOTAL_CELL = f"K{rr_tot}"

# ---------- Деталировка ----------
wd = wb.create_sheet("Деталировка")
wd["A1"] = "Деталировка для раскройного цеха (распил + кромление). Размеры — мм, после кромления (кромку цех учитывает сам). Присадку цех не делает."; wd["A1"].font = Font(bold=True, size=13)
wd["A2"] = ("L — размер вдоль длинной стороны; W — короткая сторона. Кромки: L1 — передняя длинная кромка, L2 — задняя длинная, W1 — верхний торец, W2 — нижний торец. "
            "«2» — ПВХ 2 мм, «0,4» — ПВХ/меламин 0,4 мм, «—» — без кромки. Декор белый без текстуры: направление волокон не нормируется.")
wd["A2"].alignment = WR; wd.merge_cells("A2:R2"); wd.row_dimensions[2].height = 45
hd = ["Поз.", "Наименование", "Материал / декор", "L, мм", "W, мм", "t, мм", "Кол-во", "Кромка L1", "Кромка L2", "Кромка W1", "Кромка W2",
      "Текстура", "Присадка (сверлит сборщик по листам деталей)", "Площадь, м²", "Кромка 2 мм, п.м.", "Кромка 0,4 мм, п.м.", "Лист", ""]
header(wd, 4, hd[:17], [6, 28, 30, 8, 8, 6, 7, 8, 8, 8, 8, 10, 70, 10, 11, 11, 10])
SHEET_OF = {}
for k, (nm, strips) in enumerate(LAYOUT16 + LAYOUT10, 1):
    for w, parts in strips:
        for pos, _ in parts: SHEET_OF.setdefault(pos, set()).add(k)
for i, p in enumerate(PARTS):
    r = 5 + i
    vals = [p["pos"], p["name"], p["mat"], p["L"], p["W"], p["t"], p["n"], *p["e"], "не нормируется", p["drill"],
            f"=D{r}*E{r}*G{r}/1000000",
            f'=(IF(H{r}="2",D{r},0)+IF(I{r}="2",D{r},0)+IF(J{r}="2",E{r},0)+IF(K{r}="2",E{r},0))*G{r}/1000',
            f'=(IF(H{r}="0,4",D{r},0)+IF(I{r}="0,4",D{r},0)+IF(J{r}="0,4",E{r},0)+IF(K{r}="0,4",E{r},0))*G{r}/1000',
            ", ".join(str(s) for s in sorted(SHEET_OF[p["pos"]]))]
    for c, v in enumerate(vals, 1):
        x = cellw(wd, r, c, v)
        if c in (14, 15, 16): x.number_format = "0.000"
de = 5 + len(PARTS) - 1
rt = de + 1
cellw(wd, rt, 2, "Итого", bold=True, fill=GF)
cellw(wd, rt, 7, f"=SUM(G5:G{de})", bold=True, fill=GF)
for col in "NOP": cellw(wd, rt, " NOP".index(col) + 13, f"=SUM({col}5:{col}{de})", "0.000", GF, True)
cellw(wd, rt + 1, 2, "Площадь ЛДСП 16, м²"); cellw(wd, rt + 1, 14, f'=SUMIF(F5:F{de},16,N5:N{de})', "0.000")
cellw(wd, rt + 2, 2, "Площадь ЛМДФ 10, м²"); cellw(wd, rt + 2, 14, f'=SUMIF(F5:F{de},10,N5:N{de})', "0.000")
wd.freeze_panes = "C5"
for r in range(5, de + 1): wd.row_dimensions[r].height = 75

# ---------- Раскрой ----------
wr = wb.create_sheet("Раскрой")
wr["A1"] = f"Карта раскроя (сводка). ЛДСП 16 — лист {SHEET16[0]}×{SHEET16[1]}, ЛМДФ 10 — лист {SHEET10[0]}×{SHEET10[1]}; обрезка {TRIM} мм по периметру, пропил {KERF} мм. Схемы — в документе, раздел 4."; wr["A1"].font = Font(bold=True, size=12)
header(wr, 3, ["Лист", "Материал", "Полосы (ширина, мм: детали)", "Площадь деталей, м²", "Площадь листа, м²", "Использование", "Длина резов, п.м."], [8, 22, 80, 12, 12, 12, 12])
r = 4
for k, ((nm, strips), st) in enumerate(zip(LAYOUT16 + LAYOUT10, ST16 + ST10), 1):
    desc = "; ".join(f"{w}: " + " + ".join(f"{pos} {l}" for pos, l in parts) for w, parts in strips)
    SH = SHEET16 if k <= N16 else SHEET10
    vals = [k, "ЛДСП 16 белая" if k <= N16 else "ЛМДФ 10 белая", desc, round(st["area"], 3), f"={SH[0]}*{SH[1]}/1000000", f"=D{r}/E{r}", round(st["cut"], 2)]
    for c, v in enumerate(vals, 1):
        x = cellw(wr, r, c, v)
        if c == 6: x.number_format = "0.0%"
    r += 1
cellw(wr, r, 2, "Итого 16 мм", bold=True); cellw(wr, r, 4, f"=SUM(D4:D{3+N16})", "0.000"); cellw(wr, r, 7, f"=SUM(G4:G{3+N16})", "0.00")
cellw(wr, r + 1, 2, "Итого 10 мм", bold=True); cellw(wr, r + 1, 4, f"=SUM(D{4+N16}:D{r-1})", "0.000"); cellw(wr, r + 1, 7, f"=SUM(G{4+N16}:G{r-1})", "0.00")
cellw(wr, r + 2, 2, "Листов в смете 16 / 10 мм"); cellw(wr, r + 2, 4, "=Смета!I5"); cellw(wr, r + 2, 5, "=Смета!I6")
cellw(wr, r + 3, 2, "Совпадает с раскроем"); cellw(wr, r + 3, 4, f'=IF(AND(D{r+2}={N16},E{r+2}={N10}),"да","НЕТ — проверить")')

# ---------- Пересчёт дверей ----------
wp = wb.create_sheet("Пересчёт дверей")
wp["A1"] = "Пересчёт дверей Aristo «Стандарт», профиль C, 4 двери, 3 перекрытия (по формулам производителя)"; wp["A1"].font = Font(bold=True, size=12)
wp["A2"] = "Ввести фактические минимальные размеры проёма после установки П1 (жёлтые ячейки). Двери заказывать по номиналу только при отклонениях ≤ 3 мм."
wp.merge_cells("A2:D2"); wp["A2"].alignment = WR; wp.row_dimensions[2].height = 30
for c, w in zip("ABCD", [48, 14, 10, 50]): wp.column_dimensions[c].width = w
rows = [
 ("Высота проёма H, мин. из 3 замеров", 2460, "мм", "слева / по центру / справа", True),
 ("Ширина проёма Wпр, мин. из 3 замеров", 2584, "мм", "внизу / посередине / вверху, между П2-бетоном и П1", True),
 ("Количество дверей", 4, "шт.", "", True),
 ("Количество перекрытий", 3, "шт.", "", True),
 ("Перекрытие на одно примыкание", 25, "мм", "профиль C со шлегелем", True),
 ("Вычет по высоте", 45, "мм", "45 — обычная нижняя направляющая AS0504; 39 — врезная", True),
 ("Высота двери Hд", "=B4-B9", "мм", "Hд = H − 45", False),
 ("Ширина двери Wд", "=ROUNDUP((B5-10+B7*B8)/B6,0)", "мм", "Wд = ⌈(Wпр − 10 + n·25)/N⌉", False),
 ("Вставка ЛМДФ 10: ширина", "=B11-36", "мм", "Wд − 36", False),
 ("Вставка ЛМДФ 10: высота", "=B10-57", "мм", "Hд − 57", False),
 ("Рамка верхняя/нижняя", "=B11-51", "мм", "Wд − 51", False),
 ("Направляющие верхняя/нижняя", "=B5-2", "мм", "Wпр − 2", False),
 ("Зазор у стенки (каждый)", "=(B5-(B6*B11-B7*B8))/2", "мм", "должен быть ≥ 0 и ≤ 5", False),
 ("Масса двери (ЛДСП 10, 8 кг/м² ×1,05 + профиль)", f"=(B12*B13/1000000*8+0.512*B10/1000*2+(0.241+0.493)*B14/1000)*1.05", "кг", "≤ 100 кг", False),
 ("Отношение Hд/Wд", "=B10/B11", "", "≤ 4 допустимо, ≤ 3 рекомендуется", False),
 ("Проверка ширины 500–1500", '=IF(AND(B11>=500,B11<=1500),"OK","НЕ ДОПУСКАЕТСЯ")', "", "", False),
 ("Шлегель, м", "=ROUNDUP(2*B6*B10/1000,0)", "м", "", False),
]
for i, (n, v, u, note, inp) in enumerate(rows):
    r = 4 + i
    cellw(wp, r, 1, n); x = cellw(wp, r, 2, v, fill=YF if inp else None); cellw(wp, r, 3, u); cellw(wp, r, 4, note)
    if r in (17, 18): x.number_format = "0.00"

# ---------- Проверить вручную ----------
wm = wb.create_sheet("Проверить вручную")
wm["A1"] = "Проверить вручную до закупки"; wm["A1"].font = Font(bold=True, size=12)
header(wm, 3, ["№", "Что проверить", "Результат / дата"], [5, 120, 30])
for i, t in enumerate(CHECK_MANUAL):
    cellw(wm, 4 + i, 1, i + 1); cellw(wm, 4 + i, 2, t); cellw(wm, 4 + i, 3, "", fill=YF)
    wm.row_dimensions[4 + i].height = 60
r = 6 + len(CHECK_MANUAL)
wm.cell(row=r, column=2, value="Сайты, которые не удалось использовать (цены оттуда в смету не брались)").font = Font(bold=True)
for i, (site, why) in enumerate(UNAVAILABLE):
    cellw(wm, r + 1 + i, 1, i + 1); cellw(wm, r + 1 + i, 2, f"{site}: {why}")
for w in wb.worksheets:
    w.sheet_view.zoomScale = 90
    w.page_setup.orientation = "landscape"; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0
    w.sheet_properties.pageSetUpPr.fitToPage = True
wb.save(OUT)
print("saved", OUT, SMETA_TOTAL_CELL)
