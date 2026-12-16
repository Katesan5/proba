# -*- coding: utf-8 -*-
"""Диаграммы для презентации «Цифровое мошенничество как социальная проблема»
Команда «СоциоЛеди», гр. М3О-237БВ-25
Запуск:  pip install openpyxl matplotlib   →   python diagrams.py
"""
import os, zipfile
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.series import DataPoint

OUT = "output"; PNG = os.path.join(OUT, "PNG_diagrams"); os.makedirs(PNG, exist_ok=True)
NAVY="1F4E79"; BLUE="2E75B6"; LBLUE="9DC3E6"; GREY="BFBFBF"; LGREY="E7E6E6"
RED="C00000"; ORANGE="ED7D31"; GREEN="2E7D32"; YELLOW="FFF2CC"; WHITE="FFFFFF"
SRC = "Источник: опрос команды «СоциоЛеди», n = 50, 28.11–14.12.2026"
thin = Side(style="thin", color="D9D9D9"); BORD = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = Workbook()

def style_header(ws, row, c1, c2):
    for c in range(c1, c2+1):
        cell = ws.cell(row=row, column=c)
        cell.font = Font(bold=True, color=WHITE, size=11)
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORD
    ws.row_dimensions[row].height = 32

def title(ws, text, sub=None, last_col=8):
    ws["A1"] = text; ws["A1"].font = Font(bold=True, size=14, color=NAVY)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=last_col); ws.row_dimensions[1].height = 24
    if sub:
        ws["A2"] = sub; ws["A2"].font = Font(size=10, italic=True, color="595959")
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=last_col); ws.row_dimensions[2].height = 18

def put_table(ws, start_row, headers, rows, widths=None, numfmt='0"%"', val_cols=(), todo_rows=()):
    for j, h in enumerate(headers, start=1): ws.cell(row=start_row, column=j, value=h)
    style_header(ws, start_row, 1, len(headers))
    for i, r in enumerate(rows, start=start_row+1):
        for j, v in enumerate(r, start=1):
            cell = ws.cell(row=i, column=j, value=v); cell.border = BORD
            cell.alignment = Alignment(vertical="center", wrap_text=(j == 1))
            if j in val_cols and isinstance(v, (int, float)):
                cell.number_format = numfmt; cell.alignment = Alignment(horizontal="center", vertical="center")
            if (i-start_row-1) in todo_rows: cell.fill = PatternFill("solid", fgColor=YELLOW)
        ws.row_dimensions[i].height = 22
    if widths:
        for j, w in enumerate(widths, start=1): ws.column_dimensions[get_column_letter(j)].width = w

def bar_chart(ws, anchor, cat_ref, val_ref, ttl, colors=None, maxval=100, numfmt='0"%"', w=17, h=9):
    ch = BarChart(); ch.type = "bar"; ch.style = 2; ch.title = ttl
    ch.add_data(val_ref, titles_from_data=True); ch.set_categories(cat_ref)
    ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True
    ch.dataLabels.numFmt = numfmt; ch.dataLabels.dLblPos = "outEnd"
    ch.y_axis.numFmt = numfmt; ch.y_axis.scaling.min = 0; ch.y_axis.scaling.max = maxval
    ch.y_axis.majorGridlines = None; ch.legend = None; ch.gapWidth = 60
    s = ch.series[0]; cols = colors or [NAVY]
    s.graphicalProperties.solidFill = cols[0]; s.graphicalProperties.line.noFill = True
    if len(cols) > 1:
        for i, c in enumerate(cols):
            dp = DataPoint(idx=i); dp.graphicalProperties.solidFill = c
            dp.graphicalProperties.line.noFill = True; s.data_points.append(dp)
    ch.x_axis.scaling.orientation = "maxMin"; ch.y_axis.crosses = "max"
    ch.width = w; ch.height = h; ws.add_chart(ch, anchor)

def doughnut(ws, anchor, cat_ref, val_ref, ttl, colors, hole=60, w=11, h=9):
    ch = DoughnutChart(); ch.title = ttl; ch.holeSize = hole
    ch.add_data(val_ref, titles_from_data=True); ch.set_categories(cat_ref)
    ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True; ch.dataLabels.numFmt = '0"%"'
    s = ch.series[0]
    for i, c in enumerate(colors):
        dp = DataPoint(idx=i); dp.graphicalProperties.solidFill = c
        dp.graphicalProperties.line.solidFill = WHITE; dp.graphicalProperties.line.width = 20000
        s.data_points.append(dp)
    ch.width = w; ch.height = h; ws.add_chart(ch, anchor)

# ---------- Инструкция ----------
ws = wb.active; ws.title = "Инструкция"
title(ws, "Данные для диаграмм · «Цифровое мошенничество как социальная проблема»",
      "Команда «СоциоЛеди», гр. М3О-237БВ-25 · 15 слайдов", last_col=6)
for r, t in enumerate([
 "", "ЧТО ВНУТРИ",
 "• Лист «Все данные» — единая таблица всех чисел презентации с фильтром.",
 "• Листы «С04»…«С14» — данные по слайдам и готовые диаграммы Excel. Значения в ПРОЦЕНТАХ (56 = 56%).",
 "• Папка PNG_diagrams — те же диаграммы картинками 200 dpi для вставки на слайды.",
 "", "КАК ПЕРЕНЕСТИ ДИАГРАММУ В POWERPOINT",
 "1. Кликните диаграмму в Excel, Ctrl+C.",
 "2. В PowerPoint Ctrl+V → «Сохранить исходное форматирование» (данные останутся редактируемыми) или «Рисунок».",
 "3. Правый клик по диаграмме → «Изменить данные» — правка чисел прямо в презентации.",
 "4. Самый быстрый путь: вставить готовый PNG из папки PNG_diagrams.",
 "", "ЖЁЛТЫЕ ЯЧЕЙКИ = ДАННЫХ НЕТ, ВОЗЬМИТЕ ИЗ ОТЧЁТА",
 "• Слайд 9: проценты для соцсетей, новостей и близких (известно только 12% — мероприятия вуза).",
 "• Слайд 10: остальные категории причин уязвимости (68% + 14% = 82%, остаток 18% не расшифрован).",
 "• Слайд 10: база круговой диаграммы. «12% = 5 человек» соответствует 41 ответившему, а 70% от 50 — это 35. Сверьте.",
 "", "ПАЛИТРА (hex)",
 "• Основной #1F4E79   • вспомогательный #2E75B6   • нейтральный #BFBFBF",
 "• Риск #C00000   • промежуточный исход #ED7D31   • защита #2E7D32",
 "", "ОФОРМЛЕНИЕ",
 "• Без 3D, без легенды при одном ряде, подписи данных на столбцах, сортировка по убыванию.",
 "• Под каждой диаграммой источник и база: n = 50, ноябрь–декабрь 2026.",
 "• Для вопросов с несколькими вариантами ответа: «сумма превышает 100%».",
 "• Столбец «Чел.» пересчитан из процентов и округлён — сверьте с отчётом.",
 "", "ГДЕ ДИАГРАММА НЕ НУЖНА",
 "Слайды 1, 2, 15 — фото, портреты, QR. Слайды 3, 5, 6 — схемы. Слайд 4 — таблица Мертона.",
 "Слайды 9 (90/94/88) и 14 — крупные цифры: значения слишком близки для столбцов."], start=4):
    c = ws.cell(row=r, column=1, value=t)
    c.font = Font(bold=t.isupper() and t != "", size=11, color=NAVY if (t.isupper() and t != "") else "000000")
ws.column_dimensions["A"].width = 135; ws.sheet_view.showGridLines = False

# ---------- Все данные ----------
SURVEY = "Опрос «СоциоЛеди», 2026"; CBR = "Банк России, 2025"; D = []
def add(sl, bl, cat, val, unit="%", ppl=None, base=50, gr="основной",
        ct="Горизонтальные столбцы", src=SURVEY, st="есть"):
    D.append([sl, bl, cat, val, unit, ppl, base, gr, ct, src, st])
add(7,"Выборка: пол","Девушки",56,ppl=28,gr="акцент",ct="Кольцо"); add(7,"Выборка: пол","Юноши",44,ppl=22,gr="нейтральный",ct="Кольцо")
add(7,"Выборка: направление","Техническое / IT",62,ppl=31,gr="акцент",ct="Кольцо"); add(7,"Выборка: направление","Другие направления",38,ppl=19,gr="нейтральный",ct="Кольцо")
add(7,"Выборка: курс","2 курс",66,ppl=33,gr="акцент",ct="Кольцо"); add(7,"Выборка: курс","Другие курсы",34,ppl=17,gr="нейтральный",ct="Кольцо")
add(8,"Возврат средств: 2024","Возвращено клиентам",9.9,base=None,gr="защита",ct="100% накопленные полосы",src=CBR)
add(8,"Возврат средств: 2024","Не возвращено",90.1,base=None,gr="нейтральный",ct="100% накопленные полосы",src=CBR)
add(8,"Возврат средств: 2025","Возвращено клиентам",5.9,base=None,gr="риск",ct="100% накопленные полосы",src=CBR)
add(8,"Возврат средств: 2025","Не возвращено",94.1,base=None,gr="нейтральный",ct="100% накопленные полосы",src=CBR)
add(8,"Динамика 2025","Рост числа операций без согласия",31.2,base=None,gr="риск",ct="Крупная цифра (KPI)",src=CBR)
add(9,"Восприятие проблемы","Считают распространённым",90,ppl=45,ct="Крупная цифра (KPI)")
add(9,"Восприятие проблемы","Серьёзная социальная проблема",94,ppl=47,ct="Крупная цифра (KPI)")
add(9,"Восприятие проблемы","Рост случаев за 2–3 года",88,ppl=44,ct="Крупная цифра (KPI)")
add(9,"Источники информации","Соцсети и мессенджеры",None,gr="нейтральный",st="ЗАПОЛНИТЬ из отчёта")
add(9,"Источники информации","Новости, СМИ",None,gr="нейтральный",st="ЗАПОЛНИТЬ из отчёта")
add(9,"Источники информации","Знакомые, близкие",None,gr="нейтральный",st="ЗАПОЛНИТЬ из отчёта")
add(9,"Источники информации","Мероприятия вуза",12,ppl=6,gr="риск")
add(10,"Опыт","Столкнулись с попыткой за год",70,ppl=35,ct="Крупная цифра (KPI)")
add(10,"Опыт","Знают о случаях у близких",80,ppl=40,ct="Крупная цифра (KPI)")
add(10,"Опыт","Близкие потеряли деньги / данные",24,ppl=12,ct="Крупная цифра (KPI)")
add(10,"Опыт","Считают студентов менее уязвимыми",64,ppl=32,ct="Крупная цифра (KPI)")
add(10,"Исход последней попытки","Сразу распознали",66,ppl=27,base=41,gr="защита",ct="Кольцо",st="сверить базу (41 или 35)")
add(10,"Исход последней попытки","Частично поддались, без потерь",22,ppl=9,base=41,gr="промежуточный",ct="Кольцо",st="сверить базу (41 или 35)")
add(10,"Исход последней попытки","Потеряли деньги / доступ",12,ppl=5,base=41,gr="риск",ct="Кольцо",st="сверить базу (41 или 35)")
add(10,"Причины уязвимости","Желание быстро заработать",68,ppl=34,gr="риск")
add(10,"Причины уязвимости","Незнание схем",14,ppl=7,gr="нейтральный")
add(10,"Причины уязвимости","Прочие причины (расшифровать)",None,gr="нейтральный",st="ЗАПОЛНИТЬ из отчёта")
add(11,"Меры защиты и знания","Положат трубку и перезвонят в банк",74,ppl=37,gr="поведение")
add(11,"Меры защиты и знания","Проверят просьбу «друга» другим способом",68,ppl=34,gr="поведение")
add(11,"Меры защиты и знания","Двухфакторная аутентификация",58,ppl=29,gr="техника")
add(11,"Меры защиты и знания","Разные надёжные пароли",44,ppl=22,gr="техника")
add(11,"Меры защиты и знания","Знают об ответственности за дропперство",42,ppl=21,gr="право")
add(11,"Меры защиты и знания","Точно знают, куда обращаться",36,ppl=18,gr="право")
add(11,"Меры защиты и знания","Антивирус",32,ppl=16,gr="техника")
add(11,"Риск","Продолжили бы разговор с «сотрудником банка»",18,ppl=9,gr="риск",ct="Крупная цифра (KPI)")
add(12,"H1: меры защиты","Высокая самооценка знаний",4.2,unit="меры защиты",base=None,gr="акцент",ct="Парные столбцы",st="p = 0,004 (значимо)")
add(12,"H1: меры защиты","Остальные",3.1,unit="меры защиты",base=None,gr="нейтральный",ct="Парные столбцы",st="p = 0,004 (значимо)")
add(12,"H2: столкнулись","Больше 6 ч в сети",77,gr="нейтральный",ct="Парные столбцы",st="p = 0,37 (незначимо)")
add(12,"H2: столкнулись","6 ч и меньше",64,gr="нейтральный",ct="Парные столбцы",st="p = 0,37 (незначимо)")
add(12,"H3: знания","Твёрдо знают об ответственности",42,ppl=21,gr="риск",ct="Кольцо",st="описательно")
add(12,"H4: куда обращаться","Мероприятия были",42,gr="нейтральный",ct="Парные столбцы",st="p = 0,33 (незначимо)")
add(12,"H4: куда обращаться","Мероприятий не было",24,gr="нейтральный",ct="Парные столбцы",st="p = 0,33 (незначимо)")
add(13,"Предпочитаемые форматы","Короткие посты",66,ppl=33,gr="акцент")
add(13,"Предпочитаемые форматы","Короткие видео",58,ppl=29,gr="акцент")
add(13,"Предпочитаемые форматы","Лекции в вузе",6,ppl=3,gr="риск")
add(13,"Канал доверия","Рассказывают о схемах старшим родственникам",94,ppl=47,gr="защита",ct="Крупная цифра (KPI)")
add(14,"Итоговые цифры","Столкнулись за год",70,ppl=35,ct="Крупная цифра (KPI)")
add(14,"Итоговые цифры","Мотив «быстро заработать»",68,ppl=34,ct="Крупная цифра (KPI)")
add(14,"Итоговые цифры","Знают об ответственности",42,ppl=21,ct="Крупная цифра (KPI)")
add(14,"Итоговые цифры","Знают, куда обращаться",36,ppl=18,ct="Крупная цифра (KPI)")
add(14,"Итоговые цифры","Размер выборки",50,unit="чел.",ct="Крупная цифра (KPI)")
ws = wb.create_sheet("Все данные")
title(ws, "Все числа презентации в одной таблице",
      "Значения в процентах, кроме отмеченных в столбце «Ед.». Жёлтое — данных нет, возьмите из отчёта.", last_col=11)
put_table(ws, 4, ["Слайд","Блок диаграммы","Категория","Значение","Ед.","Чел. (расчёт)","База, n","Группа / цвет","Тип визуала","Источник","Статус / примечание"],
          D, widths=[7,26,44,11,13,13,9,15,26,26,26], val_cols=(4,), todo_rows=[i for i,d in enumerate(D) if d[3] is None])
for i, d in enumerate(D, start=5):
    ws.cell(row=i, column=1).alignment = Alignment(horizontal="center", vertical="center")
    for c in (5,6,7,8): ws.cell(row=i, column=c).alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    if d[10].startswith("ЗАПОЛНИТЬ") or "сверить" in d[10]:
        ws.cell(row=i, column=11).fill = PatternFill("solid", fgColor=YELLOW)
        ws.cell(row=i, column=11).font = Font(bold=True, color="9C6500")
    ws.row_dimensions[i].height = 30
ws.freeze_panes = "D5"; ws.auto_filter.ref = f"A4:K{4+len(D)}"; ws.sheet_view.showGridLines = False

# ---------- С04 ----------
ws = wb.create_sheet("С04 Мертон")
title(ws, "Слайд 4 · Типы приспособления по Мертону", "Строку «Инновация» выделить акцентом и связать стрелкой с дропперством.", last_col=5)
put_table(ws, 4, ["Тип приспособления","Цели общества","Законные средства","Смысл","Привязка к теме"],
 [["Конформизм","+","+","Принимает цель и законные средства",""],
  ["Инновация","+","–","Цель принята, средства нарушают нормы","передача карты за вознаграждение = ДРОППЕРСТВО"],
  ["Ритуализм","–","+","Средства соблюдает, цель утратила смысл",""],
  ["Ретретизм","–","–","Отказ и от цели, и от средств",""],
  ["Бунт","±","±","Замена целей и средств новыми",""]], widths=[24,16,18,44,52])
for c in range(1,6):
    ws.cell(row=6, column=c).fill = PatternFill("solid", fgColor="FCE4D6"); ws.cell(row=6, column=c).font = Font(bold=True, color=RED)
for r in range(5,10):
    for c in (2,3):
        ws.cell(row=r, column=c).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(row=r, column=c).font = Font(bold=True, size=13, color=RED if r == 6 else NAVY)
ws.sheet_view.showGridLines = False

# ---------- С07 ----------
ws = wb.create_sheet("С07 Выборка")
title(ws, "Слайд 7 · Состав выборки (n = 50)", "Три кольца. Ниже — «вафля» из 50 клеток как альтернатива.", last_col=20)
ws.column_dimensions["A"].width = 30; ws.column_dimensions["B"].width = 12; ws.column_dimensions["C"].width = 3
for c in range(4,22): ws.column_dimensions[get_column_letter(c)].width = 11
for (r0, name, rows), anch in zip([(4,"Пол",[["Девушки",56],["Юноши",44]]),
                                   (9,"Направление",[["Техническое / IT",62],["Другие направления",38]]),
                                   (14,"Курс",[["2 курс",66],["Другие курсы",34]])], ["E4","K4","Q4"]):
    put_table(ws, r0, [name,"%"], rows, val_cols=(2,))
    doughnut(ws, anch, Reference(ws,min_col=1,min_row=r0+1,max_row=r0+2),
             Reference(ws,min_col=2,min_row=r0,max_row=r0+2), name, [NAVY,LGREY], hole=62, w=9.5, h=8)
k = 0
for r in range(19,24):
    for c in range(1,11):
        cell = ws.cell(row=r, column=c)
        cell.fill = PatternFill("solid", fgColor=NAVY if k < 28 else LGREY); k += 1
    ws.row_dimensions[r].height = 22
ws["A18"] = "Вафля: 50 клеток = 50 респондентов, закрашено 28 (56% девушек)."
ws["A25"] = SRC; ws["A25"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

# ---------- С08 ----------
ws = wb.create_sheet("С08 Банк России")
title(ws, "Слайд 8 · Контекст: данные Банка России за 2025 год", "Операций стало больше на треть, а вернули клиентам вдвое меньше.", last_col=12)
put_table(ws, 4, ["Год","Возвращено клиентам, %","Не возвращено, %"], [["2024",9.9,90.1],["2025",5.9,94.1]],
          widths=[14,26,22], numfmt='0.0"%"', val_cols=(2,3))
ch = BarChart(); ch.type = "bar"; ch.grouping = "percentStacked"; ch.overlap = 100
ch.title = "Доля возвращённых средств, % от объёма операций"
ch.add_data(Reference(ws,min_col=2,max_col=3,min_row=4,max_row=6), titles_from_data=True)
ch.set_categories(Reference(ws,min_col=1,min_row=5,max_row=6))
ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True; ch.dataLabels.numFmt = '0.0"%"'
ch.series[0].graphicalProperties.solidFill = GREEN; ch.series[0].graphicalProperties.line.noFill = True
ch.series[1].graphicalProperties.solidFill = LGREY; ch.series[1].graphicalProperties.line.noFill = True
ch.y_axis.numFmt = '0"%"'; ch.y_axis.majorGridlines = None; ch.gapWidth = 70
ch.x_axis.scaling.orientation = "maxMin"; ch.y_axis.crosses = "max"; ch.width = 18; ch.height = 7
ws.add_chart(ch, "E4")
ws["A10"] = "+31,2%"; ws["A10"].font = Font(bold=True, size=28, color=RED)
ws["B10"] = "число операций без согласия клиентов, 2025 к 2024"; ws.row_dimensions[10].height = 42
put_table(ws, 13, ["Дата","Норма","Что вводит"],
 [["01.04.2025","ФЗ № 41-ФЗ","Маркировка звонков, самозапрет на договоры связи"],
  ["24.06.2025","ФЗ № 176-ФЗ","Нормы против передачи карт и счетов третьим лицам"],
  ["июль 2025","Уголовная ответственность","Ответственность для дропперов"]], widths=[14,26,60])
ws["A19"] = "Источник: Банк России. Обзор операций, совершённых без добровольного согласия клиентов (2025)."
ws["A19"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

# ---------- С09 ----------
ws = wb.create_sheet("С09 Восприятие")
title(ws, "Слайд 9 · Как студенты видят проблему", "90/94/88% — это KPI-плашки, а не столбцы. Диаграмма нужна для источников информации.", last_col=12)
put_table(ws, 4, ["Оценка проблемы","%","Чел."],
 [["Мошенничество широко распространено",90,45],["Серьёзная социальная проблема",94,47],["Число случаев выросло за 2–3 года",88,44]],
 widths=[46,10,10], val_cols=(2,))
put_table(ws, 11, ["Откуда узнают о схемах","%"],
 [["Соцсети и мессенджеры",None],["Новости, СМИ",None],["Знакомые, близкие",None],["Мероприятия вуза",12]],
 widths=[46,10], val_cols=(2,), todo_rows=[0,1,2])
for r in (12,13,14): ws.cell(row=r, column=3, value="заполнить из отчёта").font = Font(bold=True, color="9C6500")
ws["C15"] = "6 человек из 50"
bar_chart(ws, "E11", Reference(ws,min_col=1,min_row=12,max_row=15), Reference(ws,min_col=2,min_row=11,max_row=15),
          "Источники информации о мошеннических схемах, %", colors=[GREY,GREY,GREY,RED], w=17, h=9)
ws["A19"] = SRC; ws["A19"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

# ---------- С10 ----------
ws = wb.create_sheet("С10 Опыт")
title(ws, "Слайд 10 · Опыт и уязвимость", "На слайд максимум два визуала: кольцо исходов и причины уязвимости.", last_col=14)
put_table(ws, 4, ["Показатель опыта","%","Чел."],
 [["Столкнулись с попыткой обмана за год",70,35],["Знают о случаях у близких",80,40],
  ["Близкие потеряли деньги или данные",24,12],["Считают студентов менее уязвимыми, чем других",64,32]],
 widths=[46,10,10], val_cols=(2,))
put_table(ws, 10, ["Исход последней попытки","%","Чел."],
 [["Сразу распознали",66,27],["Частично поддались, но без потерь",22,9],["Потеряли деньги или доступ",12,5]],
 widths=[46,10,10], val_cols=(2,))
ws["D11"] = "ВНИМАНИЕ: 12% = 5 человек соответствует 41 ответившему, а 70% от 50 = 35. Сверьте базу с отчётом."
ws["D11"].font = Font(bold=True, color="9C6500"); ws["D11"].fill = PatternFill("solid", fgColor=YELLOW)
ws["D11"].alignment = Alignment(wrap_text=True, vertical="center"); ws.row_dimensions[11].height = 46
ws.column_dimensions["D"].width = 34
doughnut(ws, "H10", Reference(ws,min_col=1,min_row=11,max_row=13), Reference(ws,min_col=2,min_row=10,max_row=13),
         "Исход последней попытки обмана", [GREEN,ORANGE,RED], hole=58, w=12, h=9)
put_table(ws, 16, ["Причина уязвимости","%"],
 [["Желание быстро заработать",68],["Незнание схем",14],["Прочие причины — расшифровать",None]],
 widths=[46,10], val_cols=(2,), todo_rows=[2])
bar_chart(ws, "E16", Reference(ws,min_col=1,min_row=17,max_row=19), Reference(ws,min_col=2,min_row=16,max_row=19),
          "Что делает студентов уязвимыми, %", colors=[RED,GREY,GREY], w=17, h=8)
ws["A22"] = SRC; ws["A22"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

# ---------- С11 ----------
ws = wb.create_sheet("С11 Меры защиты")
title(ws, "Слайд 11 · Защитное поведение и знания", "Три группы: поведение (синий), техника (серый), правовые знания (красный).", last_col=12)
meas = [["Положат трубку и перезвонят в банк",74,"поведение",NAVY],
        ["Проверят просьбу «друга» другим способом",68,"поведение",NAVY],
        ["Двухфакторная аутентификация",58,"техника",GREY],["Разные надёжные пароли",44,"техника",GREY],
        ["Знают об ответственности за дропперство",42,"право",RED],["Точно знают, куда обращаться",36,"право",RED],
        ["Антивирус",32,"техника",GREY]]
put_table(ws, 4, ["Действие / знание","%","Группа"], [[m[0],m[1],m[2]] for m in meas], widths=[48,10,14], val_cols=(2,))
for i, m in enumerate(meas, start=5): ws.cell(row=i, column=3).font = Font(bold=True, color=m[3])
bar_chart(ws, "E4", Reference(ws,min_col=1,min_row=5,max_row=11), Reference(ws,min_col=2,min_row=4,max_row=11),
          "Защитное поведение и знания, %", colors=[m[3] for m in meas], w=19, h=11)
ws["A14"] = "18%"; ws["A14"].font = Font(bold=True, size=24, color=RED)
ws["B14"] = "продолжили бы разговор с «сотрудником банка»"; ws.row_dimensions[14].height = 36
ws["A17"] = SRC; ws["A17"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

# ---------- С12 ----------
ws = wb.create_sheet("С12 Гипотезы")
title(ws, "Слайд 12 · Проверка гипотез", "Незначимые различия — одинаково-серые столбцы.", last_col=12)
put_table(ws, 4, ["Гипотеза","Группы","Значения","p","Итог","Комментарий"],
 [["H1","Высокая самооценка знаний / остальные","4,2 / 3,1 меры защиты","0,004","ПОДТВЕРЖДЕНА с оговорками","Обе переменные — самоотчёт"],
  ["H2","Больше 6 ч в сети / 6 ч и меньше","77% / 64%","0,37","НЕ подтверждена","Важен характер активности, а не часы"],
  ["H3","Твёрдо знают об ответственности за дропперство","42%","—","ПОДТВЕРЖДЕНА описательно","Перенести на всех студентов нельзя"],
  ["H4","Мероприятия были / не было","42% / 24%","0,33","НЕ подтверждена","На малой выборке различие незначимо"]],
 widths=[10,40,24,10,30,52])
for r0, name, rows, mx, nf, cols, anch in [
    (11,"H1 · Среднее число мер защиты",[["Высокая самооценка знаний",4.2],["Остальные",3.1]],5,'0.0',[NAVY,LBLUE],"D11"),
    (17,"H2 · Столкнулись с попыткой, %",[["Больше 6 ч в сети",77],["6 ч и меньше",64]],100,'0"%"',[GREY,GREY],"D17"),
    (23,"H4 · Точно знают, куда обращаться, %",[["Мероприятия были",42],["Мероприятий не было",24]],100,'0"%"',[GREY,GREY],"D23")]:
    put_table(ws, r0, [name,"Значение"], rows, widths=[40,14], numfmt=nf, val_cols=(2,))
    bar_chart(ws, anch, Reference(ws,min_col=1,min_row=r0+1,max_row=r0+2),
              Reference(ws,min_col=2,min_row=r0,max_row=r0+2), name, colors=cols, maxval=mx, numfmt=nf, w=13, h=6)
put_table(ws, 29, ["H3 · Знания об ответственности","%"], [["Твёрдо знают",42],["Не знают / не уверены",58]], widths=[40,14], val_cols=(2,))
doughnut(ws, "D29", Reference(ws,min_col=1,min_row=30,max_row=31), Reference(ws,min_col=2,min_row=29,max_row=31),
         "H3 · Знают об уголовной ответственности", [RED,LGREY], hole=62, w=13, h=6)
ws["A34"] = SRC + " · Точный критерий Фишера, критерий Манна — Уитни."
ws["A34"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

# ---------- С13 ----------
ws = wb.create_sheet("С13 Профилактика")
title(ws, "Слайд 13 · Рекомендации и план профилактики", "Диаграмма форматов, мокап памятки и план реализации.", last_col=12)
put_table(ws, 4, ["Предпочитаемый формат","%","Чел."], [["Короткие посты",66,33],["Короткие видео",58,29],["Лекции в вузе",6,3]],
          widths=[40,10,10], val_cols=(2,))
bar_chart(ws, "E4", Reference(ws,min_col=1,min_row=5,max_row=7), Reference(ws,min_col=2,min_row=4,max_row=7),
          "Какие форматы профилактики выбирают студенты, %", colors=[NAVY,BLUE,RED], w=16, h=8)
ws["A10"] = "94%"; ws["A10"].font = Font(bold=True, size=24, color=GREEN)
ws["B10"] = "хотя бы иногда рассказывают о схемах старшим родственникам"; ws.row_dimensions[10].height = 36
put_table(ws, 13, ["Мероприятие","Способ реализации","Периодичность"],
 [["Информирование о мошенничестве","Посты в Telegram и ВКонтакте","Раз в неделю"],
  ["Разбор распространённых схем","Видеоролики 1–2 минуты","Два раза в месяц"],
  ["Проверка знаний","Интерактивные тесты с жизненными ситуациями","Раз в месяц"],
  ["Профилактика дропперства","Памятки о подозрительных вакансиях и ответственности","В начале каждого семестра"],
  ["Помощь пострадавшим","Алгоритм действий на сайте вуза","Постоянно"],
  ["Оценка эффективности","Повторный опрос и практические задания","В конце семестра"]], widths=[36,52,28])
ws["A23"] = SRC; ws["A23"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

# ---------- С14 ----------
ws = wb.create_sheet("С14 Итоги")
title(ws, "Слайд 14 · Выводы: инфографика из пяти цифр", "На слайде лента крупных чисел.", last_col=8)
put_table(ws, 4, ["Цифра","Ед.","Подпись на слайде"],
 [[70,"%","столкнулись с попыткой обмана за год"],[68,"%","называют мотив «быстро заработать»"],
  [42,"%","знают об ответственности за дропперство"],[36,"%","точно знают, куда обращаться"],
  [50,"чел.","размер выборки, неслучайная"]], widths=[12,10,52], val_cols=(1,))
for r in range(5,10):
    ws.cell(row=r, column=1).font = Font(bold=True, size=20, color=NAVY if r < 9 else "808080"); ws.row_dimensions[r].height = 30
ws["A17"] = SRC; ws["A17"].font = Font(size=9, italic=True, color="808080"); ws.sheet_view.showGridLines = False

path_xlsx = os.path.join(OUT, "SocioLedi_diagram_data.xlsx"); wb.save(path_xlsx)

# ==================== КАРТИНКИ PNG ====================
plt.rcParams["font.family"] = "DejaVu Sans"; plt.rcParams["axes.unicode_minus"] = False
C_NAVY="#1F4E79"; C_BLUE="#2E75B6"; C_LBLUE="#9DC3E6"; C_GREY="#BFBFBF"; C_LGREY="#E7E6E6"
C_RED="#C00000"; C_ORANGE="#ED7D31"; C_GREEN="#2E7D32"; C_TXT="#262626"

def frame(t, sub=None, note=SRC, w=10, h=5.6):
    fig = plt.figure(figsize=(w,h), dpi=200); fig.patch.set_facecolor("white")
    fig.text(0.055,0.955,t,fontsize=19,fontweight="bold",color=C_NAVY,va="top")
    if sub: fig.text(0.055,0.865,sub,fontsize=11.5,color="#595959",va="top")
    if note: fig.text(0.055,0.045,note,fontsize=9,color="#8C8C8C",va="bottom")
    return fig

def hbar(ax, labels, vals, colors, xmax=100, fmt="{:.0f}%", fs=11.5, ticks=(0,20,40,60,80,100)):
    y = list(range(len(labels)))
    ax.barh(y, vals, color=colors, height=0.6, zorder=3)
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=fs, color=C_TXT)
    ax.invert_yaxis(); ax.set_xlim(0, xmax*1.14); ax.set_ylim(len(labels)-0.45, -0.55)
    ax.set_xticks(list(ticks)); ax.tick_params(axis="x", labelsize=9, colors="#8C8C8C", length=0)
    ax.xaxis.grid(True, color="#EDEDED", lw=0.9, zorder=0); ax.set_axisbelow(True)
    for s in ("top","right","left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#D9D9D9"); ax.tick_params(axis="y", length=0)
    for yi, v, c in zip(y, vals, colors):
        if v > 0: ax.text(v+xmax*0.02, yi, fmt.format(v), va="center", fontsize=12.5, fontweight="bold", color=c)

def kpi(fig, items, y=0.50, fsn=46, fsc=12.5):
    n = len(items); w = 0.90/n
    for i, (num, cap, col) in enumerate(items):
        x0 = 0.055+i*w
        fig.patches.append(FancyBboxPatch((x0+0.012, y-0.19), w-0.024, 0.38,
            boxstyle="round,pad=0.006,rounding_size=0.02", transform=fig.transFigure,
            facecolor="#F5F8FC", edgecolor="#DCE6F1", lw=1.2))
        fig.text(x0+w/2, y+0.075, num, ha="center", va="center", fontsize=fsn, fontweight="bold", color=col)
        fig.text(x0+w/2, y-0.095, cap, ha="center", va="center", fontsize=fsc, color=C_TXT, linespacing=1.5)

def save(fig, name):
    fig.savefig(os.path.join(PNG, name), facecolor="white"); plt.close(fig)

fig = frame("Кто участвовал в опросе", "Состав выборки, 50 респондентов")
for i, (lab, val, cnt) in enumerate([("Девушки",56,"28 из 50"),("Техническое / IT-направление",62,"31 из 50"),("2 курс",66,"33 из 50")]):
    ax = fig.add_axes([0.055+i*0.315, 0.30, 0.26, 0.46]); ax.set_aspect("equal")
    ax.pie([val,100-val], colors=[C_NAVY,C_LGREY], startangle=90, counterclock=False,
           wedgeprops=dict(width=0.36, edgecolor="white", linewidth=2))
    ax.text(0,0.06,f"{val}%",ha="center",va="center",fontsize=26,fontweight="bold",color=C_NAVY)
    ax.text(0,-0.28,cnt,ha="center",va="center",fontsize=11,color="#8C8C8C")
    fig.text(0.185+i*0.315,0.235,lab,ha="center",va="top",fontsize=12.5,color=C_TXT,wrap=True)
save(fig, "s07_sample_donuts.png")

fig = frame("Выборка — это 50 человек", "Каждая клетка — один респондент; закрашены 28 девушек (56%)")
ax = fig.add_axes([0.055,0.20,0.62,0.55]); ax.set_xlim(0,10); ax.set_ylim(0,5); ax.axis("off"); ax.set_aspect("equal"); k = 0
for r in range(5):
    for c in range(10):
        ax.add_patch(Rectangle((c+0.08,4-r+0.08),0.84,0.84,facecolor=C_NAVY if k<28 else C_LGREY,edgecolor="white",lw=1.5)); k += 1
fig.text(0.72,0.55,"28",fontsize=40,fontweight="bold",color=C_NAVY,va="center")
fig.text(0.72,0.42,"девушки\n56% выборки",fontsize=13,color=C_TXT,va="center")
fig.text(0.72,0.26,"22 юноши · 44%",fontsize=12,color="#8C8C8C",va="center")
save(fig, "s07_sample_waffle.png")

fig = frame("Мошенничества больше, а возвратов — меньше", "Операции без добровольного согласия клиентов, 2025 к 2024",
            note="Источник: Банк России. Обзор операций, совершённых без добровольного согласия клиентов (2025)")
fig.text(0.075,0.60,"+31,2%",fontsize=42,fontweight="bold",color=C_RED,va="center")
fig.text(0.075,0.44,"рост числа таких\nопераций за год",fontsize=13,color=C_TXT,va="center")
fig.text(0.075,0.28,"Доля возвращённого\nклиентам упала вдвое",fontsize=12,color="#8C8C8C",va="center")
ax = fig.add_axes([0.46,0.32,0.47,0.34]); ret = [9.9,5.9]
ax.barh([0,1],ret,color=C_GREEN,height=0.5,zorder=3,label="Возвращено клиентам")
ax.barh([0,1],[100-v for v in ret],left=ret,color=C_LGREY,height=0.5,zorder=3,label="Не возвращено")
ax.set_yticks([0,1]); ax.set_yticklabels(["2024","2025"],fontsize=14,fontweight="bold",color=C_TXT); ax.invert_yaxis()
ax.set_xlim(0,100); ax.set_xticks([0,25,50,75,100]); ax.set_xticklabels(["0%","25%","50%","75%","100%"],fontsize=9,color="#8C8C8C")
ax.tick_params(length=0)
for s in ("top","right","left","bottom"): ax.spines[s].set_visible(False)
for i, v in enumerate(ret): ax.text(v+1.5,i,f"{v}%".replace(".",","),va="center",fontsize=13,fontweight="bold",color=C_GREEN)
ax.legend(loc="upper center",bbox_to_anchor=(0.5,-0.18),ncol=2,frameon=False,fontsize=10.5)
save(fig, "s08_cbr_refunds.png")

fig = frame("Студенты не недооценивают проблему", "Доля согласных с каждым суждением")
kpi(fig, [("90%","мошенничество\nшироко распространено",C_NAVY),("94%","серьёзная\nсоциальная проблема",C_NAVY),
          ("88%","число случаев выросло\nза 2–3 года",C_NAVY)])
fig.text(0.5,0.20,"Оценка проблемы почти единодушная — поэтому цифры, а не столбцы",ha="center",fontsize=12,color="#8C8C8C",style="italic")
save(fig, "s09_perception_kpi.png")

fig = frame("Откуда студенты узнают о мошеннических схемах", "ШАБЛОН: три верхних значения возьмите из отчёта, нижнее известно")
ax = fig.add_axes([0.34,0.17,0.60,0.60])
hbar(ax, ["Соцсети и мессенджеры","Новости, СМИ","Знакомые, близкие","Мероприятия вуза"], [0,0,0,12], [C_GREY,C_GREY,C_GREY,C_RED])
for i in range(3):
    ax.add_patch(Rectangle((0,i-0.3),86,0.6,facecolor="#FFF8E7",edgecolor=C_ORANGE,lw=1.2,ls="--",zorder=4))
    ax.text(43,i,"? %  —  заполнить из отчёта",ha="center",va="center",fontsize=11.5,color="#9C6500",zorder=5)
fig.text(0.34,0.115,"Вуз почти не участвует в формировании норм безопасного поведения",fontsize=12.5,color=C_RED,style="italic")
save(fig, "s09_sources_template.png")

fig = frame("Чем закончилась последняя попытка обмана", "Среди тех, кто сталкивался с попыткой (базу уточнить в отчёте: 41 или 35)")
ax = fig.add_axes([0.06,0.14,0.46,0.62]); ax.set_aspect("equal")
ax.pie([66,22,12],colors=[C_GREEN,C_ORANGE,C_RED],startangle=90,counterclock=False,
       wedgeprops=dict(width=0.40,edgecolor="white",linewidth=2.5))
ax.text(0,0.08,"12%",ha="center",va="center",fontsize=30,fontweight="bold",color=C_RED)
ax.text(0,-0.24,"потеряли деньги\nили доступ",ha="center",va="center",fontsize=11.5,color="#8C8C8C",linespacing=1.4)
for i,(p,lab,cnt,col) in enumerate([("66%","Сразу распознали обман","27 человек",C_GREEN),
                                    ("22%","Частично поддались, но без потерь","9 человек",C_ORANGE),
                                    ("12%","Потеряли деньги или доступ к аккаунту","5 человек",C_RED)]):
    y = 0.66-i*0.17
    fig.patches.append(Rectangle((0.55,y-0.012),0.016,0.030,transform=fig.transFigure,facecolor=col,edgecolor="none"))
    fig.text(0.585,y,p,fontsize=19,fontweight="bold",color=col,va="center")
    fig.text(0.655,y+0.012,lab,fontsize=12.5,color=C_TXT,va="center")
    fig.text(0.655,y-0.035,cnt,fontsize=10.5,color="#8C8C8C",va="center")
save(fig, "s10_outcomes_donut.png")

fig = frame("Что делает студентов уязвимыми", "Главная причина — мотив быстрого заработка, а не незнание схем")
ax = fig.add_axes([0.33,0.22,0.61,0.50])
hbar(ax, ["Желание быстро заработать","Незнание схем","Прочие причины"], [68,14,0], [C_RED,C_GREY,C_GREY])
ax.add_patch(Rectangle((0,2-0.3),86,0.6,facecolor="#FFF8E7",edgecolor=C_ORANGE,lw=1.2,ls="--",zorder=4))
ax.text(43,2,"остаток 18% — расшифровать по отчёту",ha="center",va="center",fontsize=11.5,color="#9C6500",zorder=5)
fig.text(0.33,0.145,"Это согласуется с Мертоном: риск связывают с целью, а не с нехваткой информации",fontsize=12,color=C_NAVY,style="italic")
save(fig, "s10_vulnerability.png")

fig = frame("Правила осторожности есть, правовые знания — нет", "Доля студентов, которые применяют меру или обладают знанием", w=10.5, h=6.0)
ax = fig.add_axes([0.415,0.155,0.53,0.60])
hbar(ax, ["Перезвонят в банк сами","Проверят просьбу «друга»","Двухфакторная аутентификация","Разные надёжные пароли",
          "Знают об ответственности\nза дропперство","Точно знают, куда обращаться","Антивирус"],
     [74,68,58,44,42,36,32], [C_NAVY,C_NAVY,C_GREY,C_GREY,C_RED,C_RED,C_GREY])
ax.legend([plt.Rectangle((0,0),1,1,color=c) for c in (C_NAVY,C_GREY,C_RED)],
          ["поведение в ситуации","технические меры","правовые знания"],
          loc="upper center",bbox_to_anchor=(0.42,-0.10),ncol=3,frameon=False,fontsize=10.5)
fig.text(0.055,0.62,"18%",fontsize=34,fontweight="bold",color=C_RED,va="center")
fig.text(0.055,0.50,"продолжили бы разговор\nс «сотрудником банка»\nи дали бы мошеннику\nвремя давить",fontsize=12,color=C_TXT,va="center",linespacing=1.6)
save(fig, "s11_protection.png")

fig = frame("Проверка четырёх гипотез", "Серые столбцы = различие статистически незначимо, вывод о связи не делается", w=10.5, h=6.2)
def panel(rect, ttl, labels, vals, xmax, cols, fmt, verdict, vcol, note):
    ax = fig.add_axes(rect)
    hbar(ax, labels, vals, cols, xmax=xmax, fmt=fmt, fs=11, ticks=tuple(range(0,int(xmax)+1,max(1,int(xmax/5)))))
    ax.set_title(ttl, fontsize=13.5, fontweight="bold", color=C_NAVY, loc="left", pad=26)
    x0,y0,w0,h0 = rect
    fig.text(x0,y0+h0+0.075,verdict,fontsize=12,fontweight="bold",color=vcol,va="bottom")
    fig.text(x0,y0-0.055,note,fontsize=10.5,color="#8C8C8C",va="top")
panel([0.115,0.575,0.30,0.155],"H1 · Знания и меры защиты",["Высокая самооценка","Остальные"],[4.2,3.1],5,[C_NAVY,C_LBLUE],"{:.1f}",
      "✓ подтверждена с оговорками",C_GREEN,"p = 0,004 · среднее число мер защиты, обе переменные — самоотчёт")
panel([0.60,0.575,0.30,0.155],"H2 · Время в сети и столкновения",["Больше 6 ч в сети","6 ч и меньше"],[77,64],100,[C_GREY,C_GREY],"{:.0f}%",
      "✗ не подтверждена","#8C8C8C","p = 0,37 · важен характер активности, а не количество часов")
panel([0.60,0.185,0.30,0.155],"H4 · Мероприятия и знание, куда идти",["Мероприятия были","Мероприятий не было"],[42,24],100,[C_GREY,C_GREY],"{:.0f}%",
      "✗ не подтверждена","#8C8C8C","p = 0,33 · на выборке 50 человек различие незначимо")
ax = fig.add_axes([0.115,0.135,0.22,0.245]); ax.set_aspect("equal")
ax.pie([42,58],colors=[C_RED,C_LGREY],startangle=90,counterclock=False,wedgeprops=dict(width=0.38,edgecolor="white",linewidth=2))
ax.text(0,0,"42%",ha="center",va="center",fontsize=22,fontweight="bold",color=C_RED)
fig.text(0.115,0.44,"H3 · Знания об ответственности",fontsize=13.5,fontweight="bold",color=C_NAVY,va="bottom")
fig.text(0.355,0.30,"✓ подтверждена\nописательно",fontsize=12,fontweight="bold",color=C_GREEN,va="center",linespacing=1.5)
fig.text(0.355,0.185,"Твёрдо знают об уголовной\nответственности за дропперство.\nПеренос на всех студентов невозможен.",fontsize=10.5,color="#8C8C8C",va="center",linespacing=1.6)
save(fig, "s12_hypotheses.png")

fig = frame("Студенты выбирают короткие цифровые форматы", "Какие форматы профилактики респонденты считают эффективными")
ax = fig.add_axes([0.26,0.30,0.66,0.42])
hbar(ax, ["Короткие посты","Короткие видео","Лекции в вузе"], [66,58,6], [C_NAVY,C_BLUE,C_RED])
fig.text(0.055,0.55,"94%",fontsize=32,fontweight="bold",color=C_GREEN,va="center")
fig.text(0.055,0.42,"рассказывают\nо схемах старшим\nродственникам",fontsize=11.5,color=C_TXT,va="center",linespacing=1.6)
fig.text(0.26,0.20,"Вывод: рубрика в студенческих сообществах и материалы, которые легко переслать родителям",fontsize=12,color=C_NAVY,style="italic")
save(fig, "s13_formats.png")

fig = frame("Главные результаты исследования", "Цифровое мошенничество в студенческой среде: пять чисел")
kpi(fig, [("70%","столкнулись\nза год",C_NAVY),("68%","мотив «быстро\nзаработать»",C_RED),("42%","знают об\nответственности",C_RED),
          ("36%","знают, куда\nобращаться",C_RED),("50","человек,\nнеслучайная выборка","#8C8C8C")], fsn=36, fsc=11.5)
fig.text(0.5,0.22,"Дюркгейм: нормы не успевают за изменениями   +   Мертон: разрыв между целями и средствами",ha="center",fontsize=12.5,color=C_NAVY)
fig.text(0.5,0.155,"Ограничения: малая неслучайная выборка, самоотчёт — результаты относятся только к опрошенным",ha="center",fontsize=11,color="#8C8C8C",style="italic")
save(fig, "s14_summary.png")

fig = frame("Типы приспособления по Мертону", "Разрыв между одобряемыми целями и доступными законными средствами",
            note="Источник: Р. Мертон. Социальная структура и аномия (1938)")
cols = [(0.055,0.285,"Тип приспособления","left"),(0.285,0.40,"Цели","center"),
        (0.40,0.555,"Средства","center"),(0.555,0.945,"Что это значит","left")]
top = 0.755; hh = 0.075; rh = 0.098
fig.patches.append(Rectangle((0.055,top-hh),0.89,hh,transform=fig.transFigure,facecolor=C_NAVY,edgecolor="none"))
for x0,x1,name,al in cols:
    fig.text(x0+0.015 if al=="left" else (x0+x1)/2, top-hh/2, name, ha=al, va="center", fontsize=12.5, fontweight="bold", color="white")
for i,(t,g,m,mean,hl) in enumerate([("Конформизм","+","+","Принимает и цель, и законные средства",False),
                                    ("Инновация","+","–","Цель принята, средства нарушают нормы",True),
                                    ("Ритуализм","–","+","Средства соблюдает, цель утратила смысл",False),
                                    ("Ретретизм","–","–","Отказ и от цели, и от средств",False),
                                    ("Бунт","±","±","Замена целей и средств новыми",False)]):
    y = top-hh-(i+1)*rh
    fig.patches.append(Rectangle((0.055,y),0.89,rh,transform=fig.transFigure,
        facecolor="#FCE4D6" if hl else ("#F7F9FC" if i%2 else "white"), edgecolor="#E3E9F0", lw=0.8))
    fc = C_RED if hl else C_TXT
    fig.text(0.07,y+rh/2,t,ha="left",va="center",fontsize=13,fontweight="bold" if hl else "normal",color=fc)
    fig.text(0.3425,y+rh/2,g,ha="center",va="center",fontsize=17,fontweight="bold",color=fc)
    fig.text(0.4775,y+rh/2,m,ha="center",va="center",fontsize=17,fontweight="bold",color=fc)
    fig.text(0.57,y+rh/2,mean,ha="left",va="center",fontsize=12,color=fc)
fig.text(0.055,0.155,"«Инновация» в нашей теме: студент принимает цель «свой доход», но передаёт карту для чужих переводов",fontsize=12.5,color=C_RED,fontweight="bold")
fig.text(0.055,0.105,"Это и есть дропперство — с июля 2025 года за него предусмотрена уголовная ответственность",fontsize=11.5,color="#8C8C8C")
save(fig, "s04_merton_table.png")

fig = frame("Аномия по Дюркгейму: нормы не успевают за технологией", "Пример с подделкой голоса с помощью искусственного интеллекта",
            note="Схема построена по тексту выступления к слайду 3", h=6.2)
steps = [("Новые сервисы, ИИ-подделка голоса и видео","#F5F8FC",C_NAVY,"#DCE6F1"),
         ("Старая норма «голос знакомого = гарантия» больше не работает","#F5F8FC",C_NAVY,"#DCE6F1"),
         ("А Н О М И Я :  новые правила ещё не сложились","#FDECEC",C_RED,"#F3C6C6"),
         ("Новая норма: «перезвони сам по официальному номеру»","#EDF6EE",C_GREEN,"#CBE3CE")]
bh = 0.115; ys = [0.665,0.485,0.305,0.125]
for (txt,fc,tc,ec),y in zip(steps,ys):
    fig.patches.append(FancyBboxPatch((0.13,y),0.74,bh,boxstyle="round,pad=0.008,rounding_size=0.015",
        transform=fig.transFigure,facecolor=fc,edgecolor=ec,lw=1.5))
    fig.text(0.5,y+bh/2,txt,ha="center",va="center",fontsize=14,
             fontweight="bold" if "А Н О М И Я" in txt else "normal",color=tc)
for y in ys[:-1]:
    fig.patches.append(FancyArrowPatch((0.5,y-0.012),(0.5,y-0.055),transform=fig.transFigure,
        arrowstyle="-|>",mutation_scale=18,color="#9DB2C9",lw=2))
save(fig, "s03_anomie_scheme.png")

zp = os.path.join(OUT, "SocioLedi_diagrams.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(path_xlsx, "SocioLedi_diagram_data.xlsx")
    for f in sorted(os.listdir(PNG)): z.write(os.path.join(PNG,f), "PNG_diagrams/"+f)
print("Готово! Смотрите папку:", os.path.abspath(OUT))
print("Excel:", path_xlsx, "| картинок:", len(os.listdir(PNG)), "| архив:", zp)