#!/usr/bin/env python3
"""
Генератор showcase-презентации стиля 04-swiss-editorial-minimal («Швейцарский минимализм»).
6 различных макетов: White Swiss Cover, Heroic Stat + Hairline Rows, Selective-Accent Native Chart,
Full-Height Specimen + 2×2 Mist Grid, Minimal Evidence Table + Micrograph, Crisp White Closing.
"""

from __future__ import annotations

import io
import shutil
import sys
from pathlib import Path

from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

STYLE_DIR = Path(__file__).resolve().parent
REPO_ROOT = STYLE_DIR.parents[1]
for p in (str(REPO_ROOT), str(STYLE_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from designs._shared.export_qa import audit_pptx, build_preview_sheet, export_pptx_to_png
from designs._shared.layout import (
    SLIDE_H,
    SLIDE_W,
    add_card,
    add_native_chart,
    add_pill_badge,
    add_rect,
    add_styled_table,
    add_textbox,
    set_notes,
    set_slide_bg,
)
from designs._shared.media import add_rounded_picture, prep_cover
from kit import add_swiss_cell, add_swiss_cover, create_deck, style_footer, style_kicker, style_title
from theme import FONT_BODY, FONT_DISPLAY, PALETTE

ASSETS_DIR = STYLE_DIR / "assets"
PREP_DIR = STYLE_DIR / "_tmp_prep"
OUT_PPTX = STYLE_DIR / "showcase.pptx"
SLIDES_PNG_DIR = STYLE_DIR / "slides_png"
PREVIEW_IMG = STYLE_DIR / "preview.jpg"


def build_showcase() -> Path:
    PREP_DIR.mkdir(parents=True, exist_ok=True)
    prs, blank = create_deck()

    # =========================================================================
    # СЛАЙД 1: ЧИСТАЯ ШВЕЙЦАРСКАЯ ОБЛОЖКА (WHITE CANVAS + OSTEON BLEED)
    # =========================================================================
    img1 = prep_cover(
        ASSETS_DIR / "compact_bone_osteon.jpg",
        PREP_DIR / "s01_osteon.jpg",
        5.35,
        SLIDE_H,
        focal_x=0.52,
        focal_y=0.50,
    )
    add_swiss_cover(
        prs,
        blank,
        right_img_path=img1,
        tag="Методика морфометрии  ·  Опорные ткани",
        title="Количественный\nанализ архитектоники\nкостного матрикса",
        subtitle="Стандартизованная оценка остеонных систем, трабекулярной сети\nи стромальных волокон в доказательной медицине",
        footer_left="Стиль «04-swiss-editorial-minimal»  ·  Swiss Clinical Grid",
        footer_right="Split & Merge Design System  ·  Монохромная типографика Arial и один хирургический акцент",
        notes=(
            "Швейцарский минимализм на чистом белом фоне (#FFFFFF) с единственным хирургическим "
            "кобальтовым акцентом (#1D4ED8) и полновысотным шлифом остеона компактной кости."
        ),
    )

    # =========================================================================
    # СЛАЙД 2: ГИГАНТСКАЯ МЕТРИКА СЛЕВА + 3 СТРОКИ СЕТКИ СПРАВА
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2, PALETTE["bg"])

    style_kicker(s2, 0.78, 0.50, 10.0, "Опорная единица компактной кости")
    style_title(s2, 0.78, 0.84, 11.4, 0.65, "Гаверсова система как базовый объект измерения", size=30)

    # Левая Mist-карточка с якорным размером
    add_card(s2, 0.78, 1.80, 4.45, 4.95, PALETTE["mist"], border_color=None, radius=0.04, shadow=False)
    add_textbox(s2, 1.10, 2.15, 3.8, 0.30, "ДИАМЕТР ЗРЕЛОГО ОСТЕОНА", FONT_BODY, 10.0, PALETTE["cobalt"], bold=True)
    add_textbox(s2, 1.10, 2.58, 3.8, 1.10, "150–300", FONT_DISPLAY, 56, PALETTE["ink"], bold=True, line_spacing=1.0)
    add_textbox(s2, 1.10, 3.68, 3.8, 0.42, "микрометров (мкм)", FONT_DISPLAY, 20, PALETTE["cobalt"], bold=True)
    add_rect(s2, 1.10, 4.32, 3.8, 0.012, PALETTE["rule"])
    add_textbox(
        s2, 1.10, 4.56, 3.8, 1.85,
        "Вокруг центрального Гаверсова канала с сосудами располагаются 4–20 концентрических "
        "костных пластинок, отделённых от соседних систем линией цементации.",
        FONT_BODY, 13.8, PALETTE["slate"], line_spacing=1.28,
    )

    # Правый блок — чистая сетка из 3 горизонтальных строк без карточек
    rows2 = [
        ("01  Концентрические пластинки",
         "Направление коллагеновых фибрилл чередуется от пластинки к пластинке под углом, "
         "обеспечивая изотропную прочность диафиза на кручение и изгиб."),
        ("02  Лакунарно-канальцевая сеть",
         "Остеоциты залегают в лакунах и соединяются отростками по системе канальцев (canaliculi), "
         "поддерживая механотрансдукцию и обмен минералов."),
        ("03  Фолькмановские каналы",
         "Поперечные и косые сосудистые каналы связывают остеоны с надкостницей и эндостальной "
         "поверхностью, формируя единую систему кровоснабжения кости."),
    ]
    ry = 1.82
    for idx, (rhead, rbody) in enumerate(rows2):
        if idx > 0:
            add_rect(s2, 5.65, ry - 0.18, 6.90, 0.012, PALETTE["rule"])
        add_textbox(s2, 5.65, ry, 6.90, 0.38, rhead, FONT_DISPLAY, 17.0, PALETTE["ink"], bold=True)
        add_textbox(s2, 5.65, ry + 0.44, 6.90, 1.05, rbody, FONT_BODY, 14.0, PALETTE["slate"], line_spacing=1.28)
        ry += 1.66

    style_footer(s2, 2, caption="Швейцарская вёрстка: акцентный блок с числовой доминантой и текстовая сетка с горизонтальными линиями")
    set_notes(
        s2,
        "Контрастная композиция с одной крупной метрикой слева и строгими горизонтальными разделителями справа.",
    )

    # =========================================================================
    # СЛАЙД 3: НАТИВНЫЙ ГРАФИК С СЕЛЕКТИВНЫМ КОБАЛЬТОВЫМ АКЦЕНТОМ (TUFTE)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3, PALETTE["bg"])

    style_kicker(s3, 0.78, 0.50, 10.0, "Минеральный профиль  ·  Сравнительный ряд")
    style_title(s3, 0.78, 0.84, 11.4, 0.65, "Доля неорганических минералов в опорных тканях", size=30)

    add_textbox(
        s3, 0.78, 1.76, 4.10, 1.40,
        "Выделение ключевой ткани одним кобальтовым цветом (#1D4ED8) на фоне нейтрально-серого сравнения "
        "фокусирует внимание аудитории без перегрузки палитры.",
        FONT_BODY, 14.5, PALETTE["slate"], line_spacing=1.30,
    )
    add_rect(s3, 0.78, 3.38, 4.10, 0.012, PALETTE["rule"])
    add_textbox(s3, 0.78, 3.62, 4.10, 0.34, "Ключевой вывод", FONT_DISPLAY, 15.0, PALETTE["ink"], bold=True)
    add_textbox(
        s3, 0.78, 4.02, 4.10, 2.30,
        "В зрелой компактной кости гидроксиапатит составляет около 65–70 % массы. "
        "Нативная рентгеновская денситометрия и гистоморфометрия оценивают именно отношение "
        "минерализованного объёма к остеоиду.",
        FONT_BODY, 13.8, PALETTE["slate"], line_spacing=1.28,
    )

    add_native_chart(
        s3,
        5.25,
        1.72,
        7.35,
        4.95,
        chart_type=XL_CHART_TYPE.COLUMN_CLUSTERED,
        categories=["Гиалиновый\nхрящ (норма)", "Цемент\nзуба", "Компактная\nкость", "Дентин\nзуба"],
        series_list=[("Минеральная фаза (% сухой/общей массы, ориентир)", (2.0, 50.0, 67.0, 70.0))],
        series_colors_hex=[PALETTE["cobalt_hex"]],
        text_color=PALETTE["ink"],
        muted_color=PALETTE["muted"],
        grid_hex=PALETTE["rule_hex"],
        font_name=FONT_BODY,
        title="Типовые значения минерализации опорных тканей (%)",
        show_legend=False,
        show_data_labels=True,
        label_pos=XL_LABEL_POSITION.OUTSIDE_END,
        number_format="0",
        value_min=0,
        value_max=85,
        major_unit=20,
        gap_width=95,
        point_colors_hex=[
            PALETTE["comp_gray_hex"],
            PALETTE["comp_gray_hex"],
            PALETTE["cobalt_hex"],
            PALETTE["comp_gray_hex"],
        ],
    )

    style_footer(s3, 3, caption="Примечание: приведены базовые гистологические ориентиры степени минерализации; хрящ в норме не обызвествлён")
    set_notes(
        s3,
        "Нативный график PowerPoint с одним кобальтовым цветом и чистой сеткой по стандарту Tufte / Anthropic.",
    )

    # =========================================================================
    # СЛАЙД 4: ПОЛНОВЫСОТНЫЙ ПРЕПАРАТ СЛЕВА + МОДУЛЬНАЯ СЕТКА 2×2 СПРАВА
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4, PALETTE["bg"])

    img4 = prep_cover(
        ASSETS_DIR / "dense_fibrous_tissue.jpg",
        PREP_DIR / "s04_dense_fibrous.jpg",
        5.55,
        SLIDE_H,
        focal_x=0.50,
        focal_y=0.50,
    )
    s4.shapes.add_picture(img4, Inches(0), Inches(0), width=Inches(5.55), height=Inches(SLIDE_H))

    rx = 6.02
    style_kicker(s4, rx, 0.50, 6.5, "Морфология волокнистых структур")
    style_title(s4, rx, 0.84, 6.6, 1.05, "Четыре критерия оценки\nсоединительного каркаса", size=28)

    cw, ch = 3.16, 2.26
    add_swiss_cell(
        s4, rx, 2.15, cw, ch, "01",
        "Ориентация пучков",
        "Измерение параллельности и угла переплетения коллагеновых волокон относительно оси тяги.",
    )
    add_swiss_cell(
        s4, rx + cw + 0.22, 2.15, cw, ch, "02",
        "Плотность ядер",
        "Подсчёт числа фиброцитов и теноцитов на единицу площади стандартизованного поля зрения.",
    )
    add_swiss_cell(
        s4, rx, 2.15 + ch + 0.22, cw, ch, "03",
        "Сосудистый индекс",
        "Оценка микроциркуляторного русла в прослойках рыхлой ткани (эндотеноний, перимизий).",
    )
    add_swiss_cell(
        s4, rx + cw + 0.22, 2.15 + ch + 0.22, cw, ch, "04",
        "Окраска и контраст",
        "Совместное чтение H&E и трихромной окраски по Массону для точной границы волокна и клетки.",
    )

    add_textbox(
        s4, rx, SLIDE_H - 0.42, 6.2, 0.28,
        "Слева: плотная оформленная волокнистая соединительная ткань",
        FONT_BODY, 9.8, PALETTE["muted"], italic=True,
    )
    style_footer(s4, 4, caption=None, show_num=True)
    set_notes(
        s4,
        "Контрастная швейцарская композиция: полная левая фотография препарата от края до края "
        "и четыре равных модуля без теней и контурных рамок справа.",
    )

    # =========================================================================
    # СЛАЙД 5: МИНИМАЛИСТИЧНАЯ ТАБЛИЦА + РЕТИКУЛЯРНАЯ СТРОМА
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5, PALETTE["bg"])

    style_kicker(s5, 0.78, 0.50, 8.0, "Стандарт гистологической верификации")
    style_title(s5, 0.78, 0.84, 8.2, 0.62, "Методы окраски компонентов матрикса", size=28)

    headers = ["Мишень", "Метод окраски", "Визуальный результат"]
    rows = [
        ["Коллаген I и III", "Трихром по Массону", "Синее / зелёное окрашивание пучков"],
        ["Ретикулярные волокна", "Импрегнация серебром", "Чёткая чёрная аргирофильная сеть"],
        ["Эластические волокна", "Орсеин / резорцин-фуксин", "Тёмно-коричневые или фиолетовые нити"],
        ["Протеогликаны / ГАГ", "Альциановый синий / ШИК", "Бирюзовый или пурпурный матрикс"],
        ["Ядра и цитоплазма", "Гематоксилин и эозин (H&E)", "Базовая архитектоника клеток и ткани"],
    ]
    add_styled_table(
        s5,
        0.78,
        1.72,
        7.85,
        4.95,
        headers=headers,
        rows=rows,
        col_widths_in=(2.20, 2.55, 3.10),
        header_fill=PALETTE["ink"],
        header_text=PALETTE["bg"],
        row_fill_even=PALETTE["bg"],
        row_fill_odd=PALETTE["mist"],
        body_text=PALETTE["slate"],
        border_hex=PALETTE["rule_hex"],
        font_name=FONT_BODY,
        font_size=12.5,
        header_font_size=12.0,
        horizontal_rules_only=True,
        bold_first_col=True,
    )

    img5 = prep_cover(
        ASSETS_DIR / "reticular_stroma.jpg",
        PREP_DIR / "s05_reticular.jpg",
        3.68,
        4.95,
        focal_x=0.50,
        focal_y=0.50,
    )
    add_rounded_picture(s5, img5, 8.88, 1.72, 3.68, 4.95, radius_val=3200)
    add_textbox(
        s5, 8.88, 6.76, 3.68, 0.28,
        "Ретикулярная строма (импрегнация серебром)",
        FONT_BODY, 9.8, PALETTE["muted"], italic=True, align=PP_ALIGN.CENTER,
    )

    style_footer(s5, 5, caption="Табличная матрица без вертикальных перегородок в паре со скруглённым препаратом")
    set_notes(
        s5,
        "Таблица гистохимических окрасок с горизонтальными разделителями и подлинным препаратом "
        "аргирофильной стромы лимфатического узла справа.",
    )

    # =========================================================================
    # СЛАЙД 6: ЧИСТЫЙ ШВЕЙЦАРСКИЙ ФИНАЛ
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6, PALETTE["bg"])

    add_pill_badge(
        s6, 0.78, 1.32, 3.85, 0.34, "SWISS EDITORIAL MINIMAL  ·  ИТОГ",
        fill_color=PALETTE["soft_cobalt"], text_color=PALETTE["cobalt"],
        font_name=FONT_BODY, font_size=9.8, char_spacing=105,
    )
    add_textbox(
        s6, 0.78, 1.96, 11.4, 2.15,
        "Когда на слайде нет ничего\nлишнего — работают только\nфакты и доказательства.",
        FONT_DISPLAY, 44, PALETTE["ink"], bold=True, line_spacing=1.08,
    )
    add_rect(s6, 0.78, 4.58, 11.77, 0.015, PALETTE["rule"])

    cols6 = [
        ("Гарнитура Arial", "100 % совпадение ширины строк в PowerPoint, LibreOffice и печати."),
        ("Селективный акцент", "Один кобальтовый цвет выделяет главное решение без пестроты."),
        ("Свобода кастомизации", "Любые параметры сетки и палитры открыты к правке под задачу."),
    ]
    cx = 0.78
    for chead, cbody in cols6:
        add_textbox(s6, cx, 4.92, 3.65, 0.36, chead, FONT_DISPLAY, 16.0, PALETTE["cobalt"], bold=True)
        add_textbox(s6, cx, 5.34, 3.65, 1.05, cbody, FONT_BODY, 13.5, PALETTE["slate"], line_spacing=1.26)
        cx += 4.05

    style_footer(s6, 6, caption="04-swiss-editorial-minimal  ·  Рекомендован для обзоров литературы, лекций и отчётов")
    set_notes(
        s6,
        "Финальный слайд швейцарского минимализма на чистом белом листе: 44 pt заголовок и три равновесных вывода.",
    )

    prs.save(str(OUT_PPTX))
    shutil.rmtree(PREP_DIR, ignore_errors=True)
    return OUT_PPTX


def main() -> None:
    pptx_path = build_showcase()
    print(f"[OK] Generated: {pptx_path}")
    report = audit_pptx(pptx_path)
    print(f"[AUDIT] validate_ok={report['validate_ok']} | passed={report['passed']} | issues={report['issues']}")
    if not report["passed"]:
        print(report["validate_output"])
        sys.exit(1)
    pngs = export_pptx_to_png(pptx_path, SLIDES_PNG_DIR)
    print(f"[OK] Exported {len(pngs)} PNG slides to {SLIDES_PNG_DIR}")
    sheet = build_preview_sheet(pngs, PREVIEW_IMG, cols=3, bg_rgb=(243, 245, 248), border_rgb=(221, 227, 236), label_rgb=(17, 20, 27))
    print(f"[OK] Preview sheet: {sheet}")


if __name__ == "__main__":
    main()
