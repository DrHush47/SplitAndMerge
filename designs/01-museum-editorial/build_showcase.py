#!/usr/bin/env python3
"""
Генератор showcase-презентации стиля 01-museum-editorial («Музейно-исторический»).
Эталон из workspace/истмед (Н. Ф. Филатов, 6 разнообразных макетов, 100% реальные данные).
"""

from __future__ import annotations

import io
import os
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
    add_native_chart,
    add_rect,
    add_textbox,
    set_notes,
    set_slide_bg,
)
from designs._shared.media import add_fitted_picture, prep_clean_trim, prep_cover, prep_side_hero
from kit import (
    add_dark_hero_cover,
    add_kpi_trio_row,
    create_deck,
    style_bullets,
    style_footer,
    style_kicker,
    style_title,
)
from theme import FONT_SANS, FONT_SERIF, PALETTE

ASSETS_DIR = STYLE_DIR / "assets"
PREP_DIR = STYLE_DIR / "_tmp_prep"
OUT_PPTX = STYLE_DIR / "showcase.pptx"
SLIDES_PNG_DIR = STYLE_DIR / "slides_png"
PREVIEW_IMG = STYLE_DIR / "preview.jpg"


def build_showcase() -> Path:
    PREP_DIR.mkdir(parents=True, exist_ok=True)
    prs, blank = create_deck()

    # =========================================================================
    # СЛАЙД 1: ТИТУЛЬНЫЙ — ТЁМНЫЙ FULL-BLEED HERO С КОСИНУСНЫМ SCRIM
    # =========================================================================
    hero1 = prep_side_hero(
        ASSETS_DIR / "hero_monument.jpg",
        PREP_DIR / "s01_hero.jpg",
        crop_box_frac=(0.0, 0.0, 1.0, 1.0),
        solid_until_px=1260,
        fade_width_px=390,
        min_alpha=24,
        shift_right_px=35,
        bg_rgb=(14, 22, 34),
    )
    add_dark_hero_cover(
        prs,
        blank,
        hero_img_path=hero1,
        kicker="ИСТОРИЯ МЕДИЦИНЫ  ·  1847–1902",
        title="Нил Фёдорович\nФилатов",
        subtitle="Основоположник отечественной педиатрии",
        author_line="Музейно-журнальный стиль  ·  Эталон «01-museum-editorial»",
        org_line="Split & Merge Design System  ·  Материалы доклада с источниками и оцифровками",
        notes=(
            "Титульный слайд музейного стиля: полноэкранный тёмно-полуночный фон (#0E1622) "
            "с плавным косинусным переходом к портрету памятника Н. Ф. Филатову. "
            "Антикварное золото (#E8C68A) и антиква Georgia формируют торжественную музейную интонацию."
        ),
    )

    # =========================================================================
    # СЛАЙД 2: ЭПОХА ДО ПЕДИАТРИИ (ПРАВЫЙ FULL-HEIGHT BLEED + KPI ТРИО)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2, PALETTE["bg"])
    img2 = prep_cover(
        ASSETS_DIR / "makovsky_children.jpg",
        PREP_DIR / "s02_makovsky.jpg",
        5.15,
        SLIDE_H,
        focal_x=0.52,
        focal_y=0.38,
    )
    s2.shapes.add_picture(img2, Inches(SLIDE_W - 5.15), Inches(0), width=Inches(5.15), height=Inches(SLIDE_H))

    style_kicker(s2, 0.72, 0.55, 7.0, "Контекст эпохи  ·  XIX век")
    style_title(s2, 0.72, 0.88, 7.1, 1.05, "Детская медицина в России\nдо Н. Ф. Филатова", size=27)

    add_kpi_trio_row(
        s2,
        0.72,
        2.20,
        [
            ("250–270 ‰", "средняя младенческая\nсмертность в Европейской России", 2.50),
            ("до 430 ‰", "смертность младенцев\nв отдельных губерниях", 2.20),
            ("≥ 50 %", "всех умерших в стране —\nдети младше 5 лет", 2.15),
        ],
    )
    add_rect(s2, 0.72, 3.84, 7.05, 0.015, PALETTE["rule"])

    style_bullets(
        s2,
        0.72,
        4.10,
        7.05,
        2.60,
        [
            ("Ребёнок как «маленький взрослый»: ", "лечением детей попутно занимались акушеры и терапевты без учёта возрастной физиологии."),
            ("Первые стационары (1834, 1842): ", "Николаевская больница в Петербурге и первая детская больница Москвы на Малой Бронной."),
            ("«Педиятрика» С. Ф. Хотовицкого (1847): ", "первое русское руководство вышло в год рождения Филатова; в 1866 г. Н. А. Тольский начал курс в МГУ."),
        ],
        font_size=15.0,
        space_after=12,
    )
    style_footer(
        s2,
        2,
        caption="Иллюстрация справа: К. Е. Маковский «Дети, бегущие от грозы» (1872)",
        num_dark=True,
    )
    set_notes(
        s2,
        "Во второй половине XIX века младенческая смертность в Европейской России составляла "
        "250–270 на 1000 новорождённых, достигая 350–430 ‰ в отдельных губерниях. Картина К. Е. Маковского "
        "занимает всю высоту правой зоны без рамок и искажений пропорций.",
    )

    # =========================================================================
    # СЛАЙД 3: ЧЕТЫРЕ ОТКРЫТИЯ — СЕТКА 2×2 С ТОНКИМИ РАЗДЕЛИТЕЛЯМИ
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3, PALETTE["bg"])
    style_kicker(s3, 0.72, 0.48, 10.0, "Мировой научный приоритет")
    style_title(s3, 0.72, 0.80, 11.9, 0.58, "Четыре открытия, вошедшие в мировую медицину", size=26)

    add_rect(s3, 0.72, 1.54, 11.88, 0.018, PALETTE["sapphire"])
    add_rect(s3, 0.72, 4.24, 11.88, 0.012, PALETTE["rule"])
    add_rect(s3, 6.66, 1.78, 0.012, 4.95, PALETTE["rule"])

    eponyms = [
        (0.72, 1.82, "1885", "Инфекционный мононуклеоз", "«Болезнь Филатова»",
         "Впервые в мире описал самостоятельную инфекцию («идиопатическое воспаление шейных лимфатических желез») — за 4 года до Э. Пфейффера (1889)."),
        (7.02, 1.82, "1885", "Скарлатинозная краснуха", "«Болезнь Филатова–Дьюкса»",
         "Выделил особую острую сыпную инфекцию, сходную со скарлатиной, но отличающуюся течением; позднее её описал британский врач К. Дьюкс."),
        (0.72, 4.48, "1887–1890", "Симптом Филатова при скарлатине", "Дифференциальная диагностика",
         "Описал резкую бледность носогубного треугольника на фоне пылающих щёк и доказал (1887), что «скарлатинозный дифтерит» — не дифтерия."),
        (7.02, 4.48, "1895", "Пятна Бельского–Филатова–Коплика", "Ранняя диагностика кори",
         "Описал серовато-белые точки на слизистой губ и щёк в катаральном периоде за 1–2 дня до кожной сыпи (независимо от А. П. Бельского, 1890)."),
    ]
    for ex, ey, yr, name, ep, desc in eponyms:
        add_textbox(s3, ex, ey, 2.2, 0.44, yr, FONT_SERIF, 24, PALETTE["burgundy"], bold=True)
        add_textbox(s3, ex + 2.15, ey + 0.08, 3.45, 0.34, ep.upper(), FONT_SANS, 10.5, PALETTE["sapphire"], bold=True)
        add_textbox(s3, ex, ey + 0.50, 5.55, 0.40, name, FONT_SERIF, 18, PALETTE["ink"], bold=True)
        add_textbox(s3, ex, ey + 0.96, 5.55, 1.25, desc, FONT_SANS, 14.5, PALETTE["slate"], line_spacing=1.28)

    style_footer(
        s3,
        3,
        caption="Кроме того, Н. Ф. Филатов исследовал патогенез отёчного синдрома и описал затяжные безлихорадочные формы гриппа у детей.",
    )
    set_notes(
        s3,
        "Сетка 2×2 с тонкими разделителями без тяжёлых карточек и декоративных рамок. "
        "Все 4 эпонима подтверждены первоисточниками из корпуса Моргошия (2018) и Kutzsche (2024).",
    )

    # =========================================================================
    # СЛАЙД 4: АРХИВНЫЙ ДОКУМЕНТ + НАТИВНЫЙ ГРАФИК ИЗДАНИЙ ТРУДОВ
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4, PALETTE["bg"])

    dip_path = prep_clean_trim(ASSETS_DIR / "diploma_1876.jpg", PREP_DIR / "s04_diploma.jpg", max_dim=1800)
    add_fitted_picture(s4, dip_path, 8.20, 0.32, 4.65, 6.52)
    add_textbox(
        s4,
        8.25,
        6.92,
        4.55,
        0.34,
        "Диплом доктора медицины Н. Ф. Филатова (19 авг. 1876 г.)",
        FONT_SANS,
        9.8,
        PALETTE["muted"],
        italic=True,
        align=PP_ALIGN.CENTER,
    )

    style_kicker(s4, 0.72, 0.52, 7.1, "1876–1900  ·  Научная школа и более 70 трудов")
    style_title(s4, 0.72, 0.84, 7.1, 0.95, "Учебники, по которым\nучилась вся Европа", size=26)
    add_textbox(
        s4,
        0.72,
        1.88,
        7.1,
        0.72,
        "Наследие Филатова объединило клиническую практику в больнице на Малой Бронной, "
        "кафедру МГУ и фундаментальные руководства, переведённые на 5 европейских языков.",
        FONT_SANS,
        14.2,
        PALETTE["slate"],
        line_spacing=1.24,
    )

    add_textbox(
        s4,
        0.72,
        2.92,
        7.1,
        0.34,
        "ЧИСЛО ИЗДАНИЙ ФУНДАМЕНТАЛЬНЫХ РУКОВОДСТВ",
        FONT_SANS,
        11.0,
        PALETTE["sapphire"],
        bold=True,
    )
    add_native_chart(
        s4,
        0.68,
        3.26,
        7.10,
        3.50,
        chart_type=XL_CHART_TYPE.BAR_CLUSTERED,
        categories=[
            "«Лекции об острых инфекциях» (1885)",
            "«Семиотика и диагностика» (1890)",
            "«Краткий учебник» (1893)",
        ],
        series_list=[("Издания", (4, 9, 12))],
        series_colors_hex=[PALETTE["sapphire_hex"]],
        text_color=PALETTE["ink"],
        muted_color=PALETTE["slate"],
        grid_hex=PALETTE["rule_hex"],
        font_name=FONT_SANS,
        title=None,
        show_legend=False,
        show_data_labels=True,
        label_pos=XL_LABEL_POSITION.OUTSIDE_END,
        number_format="0",
        value_min=0,
        value_max=14,
        major_unit=4,
    )

    style_footer(s4, 4, caption="Справа: подлинный архивный диплом МГУ (вписан через fit_in_box без обрезки полей)")
    set_notes(
        s4,
        "Комбинация подлинного архивного документа (fit_in_box справа) и нативного редактируемого "
        "горизонтального графика PowerPoint, оформленного в музейной палитре.",
    )

    # =========================================================================
    # СЛАЙД 5: ХЛУДОВСКАЯ КЛИНИКА — ВЕРХНИЙ BLEED + ТОНИРОВАННАЯ ЛЕНТА ВЕХ
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5, PALETTE["bg"])
    img5 = prep_cover(
        ASSETS_DIR / "khludov_clinic.jpg",
        PREP_DIR / "s05_khludov.jpg",
        7.40,
        4.75,
        focal_x=0.50,
        focal_y=0.48,
        trim=(0.0, 0.0, 0.0, 0.032),
    )
    s5.shapes.add_picture(img5, Inches(SLIDE_W - 7.40), Inches(0), width=Inches(7.40), height=Inches(4.75))

    style_kicker(s5, 0.72, 0.55, 5.0, "1891–1902  ·  Девичье поле")
    style_title(s5, 0.72, 0.88, 5.0, 1.45, "Хлудовская клиника\nи Московское общество\nдетских врачей", size=25)
    add_textbox(
        s5,
        0.72,
        2.52,
        4.90,
        2.05,
        "Возглавив кафедру детских болезней Московского университета и новую Хлудовскую клинику, "
        "Филатов превратил Девичье поле в главный научный и учебный центр отечественной педиатрии.",
        FONT_SANS,
        15.2,
        PALETTE["ink"],
        line_spacing=1.30,
    )

    add_rect(s5, 0, 4.75, SLIDE_W, 2.75, PALETTE["tint"])
    milestones = [
        ("1891", "Кафедра и клиника", "Избран профессором Московского университета и директором Хлудовской детской клиники."),
        ("5 марта 1892", "Общество детских врачей", "Основал и возглавил Московское общество детских врачей (30 врачей-учредителей)."),
        ("1900", "Общественные комиссии", "Участвовал в комиссиях по борьбе с дифтерией и организации приютов для покинутых детей."),
    ]
    bx = 0.72
    for idx, (yr, hd, desc) in enumerate(milestones):
        if idx > 0:
            add_rect(s5, bx - 0.18, 5.10, 0.015, 1.75, PALETTE["rule"])
        add_textbox(s5, bx, 5.05, 3.65, 0.42, yr, FONT_SERIF, 22, PALETTE["burgundy"], bold=True)
        add_textbox(s5, bx, 5.50, 3.65, 0.34, hd, FONT_SANS, 14.5, PALETTE["sapphire"], bold=True)
        add_textbox(s5, bx, 5.88, 3.65, 1.05, desc, FONT_SANS, 13.8, PALETTE["ink"], line_spacing=1.22)
        bx += 4.02

    style_footer(s5, 5, caption="Вверху справа: почтовая открытка 1890-х гг. «Москва. Девичье Поле. Детская Клиника»")
    set_notes(
        s5,
        "Архетип асимметричной верхней композиции и нижней тонированной (#EFE9DD) хронологической ленты. "
        "Тёмная верхняя часть открытки освобождена от нижней рамки за счёт trim.",
    )

    # =========================================================================
    # СЛАЙД 6: 13 ОКТЯБРЯ 1894 — ПОБЕДА НАД ДИФТЕРИЕЙ (DARK FULL-BLEED IMPACT)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6, PALETTE["dark"])
    img6 = prep_cover(
        ASSETS_DIR / "diphtheria_wellcome.jpg",
        PREP_DIR / "s06_diphtheria.jpg",
        SLIDE_W,
        SLIDE_H,
        focal_x=0.60,
        focal_y=0.52,
        scrim=("left", 225),
        scrim_rgb=(12, 20, 32),
    )
    s6.shapes.add_picture(img6, Inches(0), Inches(0), width=Inches(SLIDE_W), height=Inches(SLIDE_H))

    style_kicker(s6, 0.78, 0.55, 6.8, "13 октября 1894 года  ·  Хлудовская клиника", dark=True)
    add_textbox(
        s6,
        0.78,
        0.94,
        6.5,
        1.55,
        "«Вылечите их, тогда поверю в лечебное свойство сыворотки»",
        FONT_SERIF,
        27,
        PALETTE["cream"],
        bold=True,
        italic=True,
        line_spacing=1.14,
    )
    add_textbox(s6, 0.78, 2.72, 6.4, 0.68, "30–50 %  →  10–15 %", FONT_SERIF, 36, PALETTE["gold"], bold=True)
    add_textbox(
        s6,
        0.78,
        3.42,
        6.1,
        0.55,
        "Смертность от дифтерии рухнула в 3–4 раза (при крупе ранее достигала 60–90 %)",
        FONT_SANS,
        14,
        PALETTE["light_muted"],
        line_spacing=1.22,
    )
    add_rect(s6, 0.78, 4.14, 5.8, 0.018, PALETTE["gold"])

    style_bullets(
        s6,
        0.78,
        4.36,
        6.05,
        2.55,
        [
            "Г. Н. Габричевский доставил в клинику Филатова первые ампулы сыворотки Э. Ру из Института Пастера.",
            "Первые инъекции обречённым детям спасли их; в 1894–1895 гг. Филатов поддержал выпуск отечественной сыворотки в Москве.",
            "Анализ совместной комиссии по 51 губернии России (1894–1897) подтвердил перелом в борьбе с болезнью.",
        ],
        font_size=14.5,
        space_after=11,
        dark=True,
    )
    style_footer(
        s6,
        6,
        caption="Гравюра 1894 г.: инъекция противодифтерийной сыворотки ребёнку в больнице Труссо (Wellcome Collection)",
        dark=True,
    )
    set_notes(
        s6,
        "Заключительный акцентный слайд в режиме Dark Impact: полноэкранная историческая гравюра "
        "под левосторонним градиентным scrim обеспечивает высокий контраст светлого текста.",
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
    sheet = build_preview_sheet(pngs, PREVIEW_IMG, cols=3, bg_rgb=(239, 233, 221), border_rgb=(214, 205, 190), label_rgb=(23, 33, 46))
    print(f"[OK] Preview sheet: {sheet}")


if __name__ == "__main__":
    main()
