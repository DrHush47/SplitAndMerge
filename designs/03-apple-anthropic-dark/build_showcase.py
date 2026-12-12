#!/usr/bin/env python3
"""
Генератор showcase-презентации стиля 03-apple-anthropic-dark («Apple Keynote & Anthropic Dark Bento»).
6 различных dark-макетов: Obsidian Hero (SEM), Asymmetric Bento 1+4, Polarized Split,
Dark Native Chart, TEM Backdrop + 4-Step Workflow, Keynote Closing.
"""

from __future__ import annotations

import io
import shutil
import sys
from pathlib import Path

from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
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
    add_kicker,
    add_native_chart,
    add_pill_badge,
    add_textbox,
    set_notes,
    set_slide_bg,
)
from designs._shared.media import add_rounded_picture, prep_cover, prep_side_hero
from kit import add_dark_bento_card, add_keynote_cover, create_deck, style_footer, style_kicker, style_title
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
    # СЛАЙД 1: APPLE KEYNOTE OBSIDIAN HERO (SEM КЛЕТОК КРОВИ + COSINE SCRIM)
    # =========================================================================
    hero1 = prep_side_hero(
        ASSETS_DIR / "sem_blood_cells.jpg",
        PREP_DIR / "s01_sem_hero.jpg",
        solid_until_px=1060,
        fade_width_px=430,
        min_alpha=24,
        bg_rgb=(11, 15, 23),
    )
    add_keynote_cover(
        prs,
        blank,
        hero_img_path=hero1,
        pill_text="Keynote  ·  Мультимодальная визуализация",
        title="Микроскопия\nсверхвысокого\nразрешения",
        subtitle="От световой и поляризационной оптики к сканирующей\nи трансмиссионной электронной морфометрии",
        meta_line="Стиль «03-apple-anthropic-dark»  ·  Obsidian Bento & PowerPoint Theme XML\nСЭМ-скан эритроцитов, лейкоцитов и тромбоцитов (NIH / Public Domain)",
        notes=(
            "Открывающий Keynote-слайд на обсидиановом фоне (#0B0F17) с реальной сканирующей "
            "электронной микрофотографией форменных элементов крови и плавным косинусным переходом."
        ),
    )

    # =========================================================================
    # СЛАЙД 2: ASYMMETRIC BENTO GRID 1 + 4 (ФИЗИЧЕСКИЕ ПРЕДЕЛЫ МЕТОДОВ)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2, PALETTE["bg"])

    style_kicker(s2, 0.72, 0.48, 10.0, "Масштабы разрешения", accent=PALETTE["cyan"])
    style_title(s2, 0.72, 0.82, 11.8, 0.62, "Четыре оптических режима визуализации", size=28)

    # Левая высокая якорная Bento-карточка
    add_card(s2, 0.72, 1.72, 4.15, 5.10, PALETTE["card2"], border_color=PALETTE["border"], border_pt=0.75, radius=0.05)
    add_pill_badge(
        s2, 1.00, 2.02, 2.35, 0.32, "НАНОУРОВЕНЬ  ·  ТЭМ",
        fill_color=PALETTE["pill_bg"], text_color=PALETTE["coral"], font_name=FONT_BODY,
        font_size=9.8, char_spacing=95, border_color=PALETTE["border"],
    )
    add_textbox(s2, 1.00, 2.58, 3.60, 1.05, "67 нм", FONT_DISPLAY, 58, PALETTE["coral"], bold=True, line_spacing=1.0)
    add_textbox(s2, 1.00, 3.74, 3.60, 0.64, "Характерный D-период\nколлагеновой фибриллы", FONT_DISPLAY, 19, PALETTE["text"], bold=True, line_spacing=1.15)
    add_textbox(
        s2, 1.00, 4.58, 3.60, 1.95,
        "Поперечная исчерченность фибрилл обусловлена ступенчатым сдвигом молекул тропоколлагена "
        "и напрямую измеряется при трансмиссионной электронной микроскопии.",
        FONT_BODY, 13.5, PALETTE["silver"], line_spacing=1.28,
    )

    # Правая сетка 2×2 Bento-карточек
    bw, bh = 3.74, 2.43
    bx0, by0 = 5.12, 1.72
    add_dark_bento_card(
        s2, bx0, by0, bw, bh,
        kicker="Световая микроскопия",
        stat_value="~0.2 мкм",
        title="Дифракционный предел Аббе",
        desc="Обзорная оценка архитектуры тканей, митозов и окрашенных мазков (H&E, Массон).",
        accent=PALETTE["cyan"], stat_size=32,
    )
    add_dark_bento_card(
        s2, bx0 + bw + 0.24, by0, bw, bh,
        kicker="Поляризационный режим",
        stat_value="Анизотропия",
        title="Двойное лучепреломление",
        desc="Выявляет пространственную ориентацию костных пластинок и коллагеновых трабекул.",
        accent=PALETTE["violet"], stat_size=30,
    )
    add_dark_bento_card(
        s2, bx0, by0 + bh + 0.24, bw, bh,
        kicker="Сканирующая ЭМ (СЭМ)",
        stat_value="3D-рельеф",
        title="Глубина резкости до мкм",
        desc="Визуализирует нативную поверхность клеток, тромбоцитарные агрегаты и поры матрикса.",
        accent=PALETTE["emerald"], stat_size=32,
    )
    add_dark_bento_card(
        s2, bx0 + bw + 0.24, by0 + bh + 0.24, bw, bh,
        kicker="Трансмиссионная ЭМ",
        stat_value="0.2–2 нм",
        title="Ультраструктура органелл",
        desc="Разрешает мембраны, десмосомы, митохондриальные кристы и фибриллярный матрикс.",
        accent=PALETTE["coral"], stat_size=32,
    )

    style_footer(s2, 2, caption="Bento-сетка 1+4 с тёмными поверхностями (#131B29 / #1A2436) без декоративных боковых полос")
    set_notes(
        s2,
        "Ключевой слайд-сетка в эстетике Apple Bento: одна акцентная левая карточка (67 нм D-период коллагена) "
        "и четыре сопоставительные карточки оптических режимов справа.",
    )

    # =========================================================================
    # СЛАЙД 3: ПОЛЯРИЗАЦИОННАЯ МИКРОСКОПИЯ (СПРАВА СКРУГЛЁННЫЙ БИОПРЕПАРАТ)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3, PALETTE["bg"])

    img3 = prep_cover(
        ASSETS_DIR / "spongy_bone_polarized.jpg",
        PREP_DIR / "s03_polarized.jpg",
        5.35,
        6.28,
        focal_x=0.50,
        focal_y=0.45,
    )
    add_rounded_picture(s3, img3, 7.26, 0.50, 5.35, 6.28, radius_val=4200)

    style_kicker(s3, 0.72, 0.48, 6.2, "Поляризационная визуализация", accent=PALETTE["violet"])
    style_title(s3, 0.72, 0.82, 6.2, 1.15, "Трабекулы губчатой кости\nв поляризованном свете", size=29)

    items3 = [
        ("01", PALETTE["violet"], "Картирование линий нагрузки",
         "Скрещённые поляризаторы превращают упорядоченные волокна коллагена I типа в яркие анизотропные полосы, "
         "повторяющие векторы механического сжатия и растяжения."),
        ("02", PALETTE["cyan"], "Пластинчатая vs грубоволокнистая",
         "Метод безошибочно отличает зрелую пластинчатую кость с регулярным ходом фибрилл от незрелого регенерата "
         "при заживлении переломов."),
        ("03", PALETTE["emerald"], "Ранняя детекция остеопении",
         "Истончение и разрыв поперечных трабекул в поляризованном режиме проявляются задолго до потери суммарной минеральной плотности."),
    ]
    iy = 2.24
    for num, col, head, body in items3:
        add_card(s3, 0.72, iy, 6.18, 1.40, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.07)
        add_pill_badge(
            s3, 0.94, iy + 0.20, 0.52, 0.32, num,
            fill_color=PALETTE["pill_bg"], text_color=col, font_name=FONT_BODY,
            font_size=10.5, char_spacing=40, border_color=PALETTE["border"],
        )
        add_textbox(s3, 1.60, iy + 0.20, 5.10, 0.32, head, FONT_DISPLAY, 15.0, PALETTE["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s3, 1.60, iy + 0.58, 5.10, 0.74, body, FONT_BODY, 12.8, PALETTE["silver"], line_spacing=1.22)
        iy += 1.56

    style_footer(s3, 3, caption="Справа: шлиф губчатой костной ткани в поляризованном свете (двулучепреломление костных балок)")
    set_notes(
        s3,
        "Правое изображение без рамок со скруглением углов гармонирует по цветовой температуре с тёмно-синим "
        "обсидианом и фиолетовым акцентом (#A78BFA).",
    )

    # =========================================================================
    # СЛАЙД 4: НАТИВНЫЙ DARK-ГРАФИК В BENTO-КОНТЕЙНЕРЕ
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4, PALETTE["bg"])

    style_kicker(s4, 0.72, 0.48, 10.0, "Количественная оценка ЭКМ", accent=PALETTE["coral"])
    style_title(s4, 0.72, 0.82, 11.8, 0.62, "Доля коллагена в сухом матриксе тканей", size=28)

    # Левая колонка: ключевые цифры
    add_card(s4, 0.72, 1.72, 4.10, 2.40, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.06)
    add_kicker(s4, 1.00, 1.94, 3.5, "Органика кости", FONT_BODY, PALETTE["muted"], font_size=9.5)
    add_textbox(s4, 1.00, 2.26, 3.5, 0.80, "~90 %", FONT_DISPLAY, 48, PALETTE["cyan"], bold=True)
    add_textbox(
        s4, 1.00, 3.12, 3.5, 0.85,
        "органической фазы костного матрикса приходится на коллаген I типа.",
        FONT_BODY, 13.2, PALETTE["silver"], line_spacing=1.24,
    )

    add_card(s4, 0.72, 4.34, 4.10, 2.46, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.06)
    add_kicker(s4, 1.00, 4.56, 3.5, "Сухожилие и дерма", FONT_BODY, PALETTE["muted"], font_size=9.5)
    add_textbox(s4, 1.00, 4.88, 3.5, 0.80, "70–85 %", FONT_DISPLAY, 44, PALETTE["coral"], bold=True)
    add_textbox(
        s4, 1.00, 5.74, 3.5, 0.85,
        "сухого остатка сухожилий формируют параллельные пучки плотного коллагена.",
        FONT_BODY, 13.2, PALETTE["silver"], line_spacing=1.24,
    )

    # Правый тёмный контейнер с нативным редактируемым графиком
    add_card(s4, 5.08, 1.72, 7.53, 5.08, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.04)
    add_native_chart(
        s4,
        5.30,
        1.94,
        7.08,
        4.64,
        chart_type=XL_CHART_TYPE.BAR_CLUSTERED,
        categories=[
            "Гиалиновый хрящ",
            "Ретикулярная строма",
            "Дерма кожи",
            "Сухожилие",
            "Органика кости",
        ],
        series_list=[("Доля коллагена в сухом матриксе (%)", (55.0, 62.0, 72.0, 82.0, 90.0))],
        series_colors_hex=[PALETTE["cyan_hex"]],
        text_color=PALETTE["text"],
        muted_color=PALETTE["silver"],
        grid_hex=PALETTE["border_hex"],
        font_name=FONT_BODY,
        title="Типовые ориентиры содержания коллагена (% сухой массы ЭКМ)",
        show_legend=False,
        show_data_labels=True,
        label_pos=XL_LABEL_POSITION.OUTSIDE_END,
        number_format="0",
        value_min=0,
        value_max=105,
        major_unit=25,
        gap_width=75,
    )

    style_footer(s4, 4, caption="Нативный график PowerPoint адаптирован под тёмную тему (светлые метки данных и тихая сетка #26334A)")
    set_notes(
        s4,
        "Демонстрация нативного графика на тёмной подложке: единый акцентный цвет серии (#5AC8FA), "
        "светлые читаемые подписи значений и отсутствие визуального мусора.",
    )

    # =========================================================================
    # СЛАЙД 5: ПОЛОСА ТЭМ-ПРЕПАРАТА + 4 ЭТАПА ЦИФРОВОГО ПРОТОКОЛА
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5, PALETTE["bg"])

    style_kicker(s5, 0.72, 0.44, 10.0, "Ультраструктурный конвейер  ·  ТЭМ фибрилл коллагена (масштаб 200 нм)", accent=PALETTE["emerald"])
    style_title(s5, 0.72, 0.78, 11.8, 0.58, "От биоптата к воспроизводимому индексу", size=28)

    img5 = prep_cover(
        ASSETS_DIR / "collagen_tem.jpg",
        PREP_DIR / "s05_tem.jpg",
        11.89,
        2.78,
        focal_x=0.50,
        focal_y=0.50,
    )
    add_rounded_picture(s5, img5, 0.72, 1.54, 11.89, 2.78, radius_val=3400)

    steps = [
        ("01", "Фиксация", PALETTE["cyan"], "Стабилизация глутаровым альдегидом и OsO4 сохраняет нативную геометрию фибрилл."),
        ("02", "Калибровка", PALETTE["emerald"], "Привязка пикселя к эталонной шкале (10 мкм или 200 нм) исключает дрейф увеличения."),
        ("03", "Сегментация", PALETTE["violet"], "Выделение диаметра волокон, площади лакун и анизотропии ориентации."),
        ("04", "Верификация", PALETTE["coral"], "Сопоставление количественных метрик с клинической шкалой без искажений."),
    ]
    sx = 0.72
    sw = 2.80
    for num, stitle, scol, sdesc in steps:
        add_card(s5, sx, 4.58, sw, 2.26, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.06)
        add_pill_badge(
            s5, sx + 0.22, 4.80, 0.50, 0.30, num,
            fill_color=PALETTE["pill_bg"], text_color=scol, font_name=FONT_BODY,
            font_size=10.0, char_spacing=40, border_color=PALETTE["border"],
        )
        add_textbox(s5, sx + 0.84, 4.80, sw - 1.04, 0.30, stitle, FONT_DISPLAY, 15.0, PALETTE["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s5, sx + 0.22, 5.26, sw - 0.44, 1.40, sdesc, FONT_BODY, 12.6, PALETTE["silver"], line_spacing=1.24)
        sx += sw + 0.23

    style_footer(s5, 5, caption="Вверху: трансмиссионная электронная микроскопия фибрилл коллагена с шагом 67 нм (Wikimedia Commons)")
    set_notes(
        s5,
        "Широкоформатный срез ТЭМ-препарата (шкала 200 нм слева внизу) и 4 унифицированных модуля рабочего процесса.",
    )

    # =========================================================================
    # СЛАЙД 6: ЗАКЛЮЧИТЕЛЬНЫЙ KEYNOTE-СЛАЙД
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6, PALETTE["bg"])

    add_pill_badge(
        s6, 0.84, 1.38, 3.60, 0.34, "APPLE KEYNOTE  ×  ANTHROPIC BENTO",
        fill_color=PALETTE["pill_bg"], text_color=PALETTE["coral"], font_name=FONT_BODY,
        font_size=9.5, char_spacing=110, border_color=PALETTE["border"],
    )
    add_textbox(
        s6, 0.84, 2.02, 11.4, 2.15,
        "Визуальная ясность — это\nинструмент научной точности.",
        FONT_DISPLAY, 48, PALETTE["text"], bold=True, line_spacing=1.08,
    )
    add_textbox(
        s6, 0.84, 4.30, 9.8, 0.82,
        "Объединяйте подлинную микроскопию, строгую Bento-иерархию и нативные графики — "
        "или опишите свой собственный визуальный стиль для любой задачи.",
        FONT_BODY, 18.0, PALETTE["silver"], line_spacing=1.30,
    )

    anchors = [
        ("Тёмная сцена", "Глубокий контраст без утомления глаз в аудитории", PALETTE["cyan"]),
        ("Реальные препараты", "Никаких синтетических схем — только СМ, СЭМ и ТЭМ", PALETTE["emerald"]),
        ("Theme XML", "Мгновенная адаптация цветов и шрифтов в PowerPoint", PALETTE["coral"]),
    ]
    ax = 0.84
    aw = 3.72
    for ahead, adesc, acol in anchors:
        add_card(s6, ax, 5.48, aw, 1.18, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.08)
        add_textbox(s6, ax + 0.24, 5.66, aw - 0.48, 0.30, ahead, FONT_DISPLAY, 14.5, acol, bold=True)
        add_textbox(s6, ax + 0.24, 6.02, aw - 0.48, 0.52, adesc, FONT_BODY, 12.2, PALETTE["silver"], line_spacing=1.20)
        ax += aw + 0.25

    style_footer(s6, 6, caption="03-apple-anthropic-dark  ·  Готовый профиль для конференций, грантов и научных докладов")
    set_notes(
        s6,
        "Заключительный Keynote-слайд с крупной типографикой 48 pt и тремя якорными принципами дизайна.",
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
    sheet = build_preview_sheet(pngs, PREVIEW_IMG, cols=3, bg_rgb=(11, 15, 23), border_rgb=(38, 51, 74), label_rgb=(165, 180, 201))
    print(f"[OK] Preview sheet: {sheet}")


if __name__ == "__main__":
    main()
