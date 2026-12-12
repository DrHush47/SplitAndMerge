#!/usr/bin/env python3
"""
Генератор showcase-презентации стиля 02-clinical-academic («Строгий клинико-академический»).
6 различных макетов: Dark Hero, Bento KPI + Micrograph, Нативный график + Инсайты,
Панорама препарата + Протокол, Клиническая таблица + Прибор, Тёмный синтез выводов.
"""

from __future__ import annotations

import io
import shutil
import sys
from pathlib import Path

from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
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
    add_styled_table,
    add_textbox,
    set_notes,
    set_slide_bg,
)
from designs._shared.media import add_rounded_picture, prep_cover, prep_side_hero
from kit import (
    add_bento_metric_card,
    add_bento_pillar_card,
    add_clinical_hero_cover,
    add_numbered_insight_card,
    create_deck,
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
    # СЛАЙД 1: АВТОРИТЕТНЫЙ OXFORD HERO (БЕЗ ПОДЧЁРКИВАНИЙ)
    # =========================================================================
    hero1 = prep_side_hero(
        ASSETS_DIR / "chondrogenesis.jpg",
        PREP_DIR / "s01_hero.jpg",
        solid_until_px=1080,
        fade_width_px=420,
        min_alpha=36,
        bg_rgb=(11, 19, 32),
    )
    add_clinical_hero_cover(
        prs,
        blank,
        hero_img_path=hero1,
        pill_text="Клиническая гистология  ·  Скелетные ткани",
        title="Гистоархитектоника\nи матрикс хрящевой\nткани человека",
        subtitle="Структурные основы упругости, трофики и ограничения\nпосттравматической регенерации суставного хряща",
        meta_top="Академический медицинский стиль  ·  «02-clinical-academic»",
        meta_bottom="Split & Merge Design System  ·  Совместим с PowerPoint Theme XML (Cambria + Calibri)",
        notes=(
            "Титульный слайд медицинского стиля: тёмный оксфордский фон (#0B1320), капсула-тег, "
            "крупный заголовок Cambria 42 pt без подчёркивающих полос и реальная микрофотография "
            "развивающегося гиалинового хряща справа."
        ),
    )

    # =========================================================================
    # СЛАЙД 2: BENTO KPI 2×2 + СКРУГЛЁННЫЙ FULL-HEIGHT ПРЕПАРАТ
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2, PALETTE["bg"])

    style_kicker(s2, 0.68, 0.46, 6.8, "Морфофункциональный профиль")
    style_title(s2, 0.68, 0.80, 6.9, 1.05, "Гиалиновый хрящ:\nбиология аваскулярной опоры", size=28)

    img2 = prep_cover(
        ASSETS_DIR / "hyaline_cartilage.jpg",
        PREP_DIR / "s02_cartilage.jpg",
        5.05,
        6.26,
        focal_x=0.52,
        focal_y=0.50,
    )
    add_rounded_picture(s2, img2, 7.68, 0.50, 5.05, 6.26, radius_val=4200)

    cw, ch = 3.24, 2.38
    add_bento_metric_card(
        s2, 0.68, 2.02, cw, ch,
        tag="Гидратация ЭКМ",
        value="65–80 %",
        title="Связанная вода матрикса",
        desc="Удерживается полианионными агрегатами протеогликанов и обеспечивает упругость при сжатии.",
        accent_color=PALETTE["teal"],
    )
    add_bento_metric_card(
        s2, 0.68 + cw + 0.22, 2.02, cw, ch,
        tag="Фибриллярный каркас",
        value="Коллаген II",
        title="Около 10–15 % массы",
        desc="Тонкие фибриллы формируют аркадную сеть, сдерживающую набухание аггрекана.",
        accent_color=PALETTE["cobalt"],
    )
    add_bento_metric_card(
        s2, 0.68, 2.02 + ch + 0.22, cw, ch,
        tag="Клеточная организация",
        value="2–8 кл.",
        title="Изогенные группы",
        desc="Хондроциты делятся внутри лакун, окружённых базофильной территориальной капсулой.",
        accent_color=PALETTE["teal"],
    )
    add_bento_metric_card(
        s2, 0.68 + cw + 0.22, 2.02 + ch + 0.22, cw, ch,
        tag="Клинический барьер",
        value="0 сосудов",
        title="Аваскулярная диффузия",
        desc="Трофика идёт через синовиальную жидкость и надхрящницу; на суставной поверхности её нет.",
        accent_color=PALETTE["crimson"],
    )

    style_footer(s2, 2, caption="Справа: гиалиновый хрящ трахеи (окраска гематоксилин-эозином, Wikimedia Commons / OpenStax)")
    set_notes(
        s2,
        "Bento-сетка 2×2 из белых карточек с мягкой тенью и скруглённой иллюстрацией без тяжёлой белой рамки. "
        "Кармин (#B91C1C) используется строго семантически — только для клинического ограничения регенерации.",
    )

    # =========================================================================
    # СЛАЙД 3: НАТИВНЫЙ ГРАФИК POWERPOINT + 3 АНАЛИТИЧЕСКИХ ИНСАЙТА
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3, PALETTE["bg"])

    style_kicker(s3, 0.68, 0.46, 10.5, "Сравнительная морфометрия  ·  Нативный график")
    style_title(s3, 0.68, 0.80, 11.8, 0.60, "Баланс фаз матрикса в разных типах хрящевой ткани", size=28)

    # Левая Bento-подложка под нативный график
    add_card(s3, 0.68, 1.66, 6.72, 5.18, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.04, shadow=True, shadow_alpha=6)
    add_native_chart(
        s3,
        0.90,
        1.88,
        6.28,
        4.76,
        chart_type=XL_CHART_TYPE.COLUMN_CLUSTERED,
        categories=["Вода\nматрикса", "Коллаген\n(сухая доля)", "Протеогликаны\nи ГАГ", "Клеточный\nобъём"],
        series_list=[
            ("Гиалиновый хрящ (%)", (75.0, 14.0, 9.0, 2.0)),
            ("Волокнистый хрящ (%)", (68.0, 23.0, 4.0, 5.0)),
        ],
        series_colors_hex=[PALETTE["teal_hex"], PALETTE["cobalt_hex"]],
        text_color=PALETTE["ink"],
        muted_color=PALETTE["muted"],
        grid_hex=PALETTE["border_hex"],
        font_name=FONT_SANS,
        title="Типичное распределение основных компонентов (% от массы)",
        show_legend=True,
        legend_pos=XL_LEGEND_POSITION.BOTTOM,
        show_data_labels=True,
        label_pos=XL_LABEL_POSITION.OUTSIDE_END,
        number_format="0",
        value_min=0,
        value_max=90,
        major_unit=20,
        gap_width=95,
    )

    add_numbered_insight_card(
        s3, 7.64, 1.66, 5.00, 1.58, "01",
        "Гидродинамический демпфер",
        "Высокая доля воды (до 75–80 %) и аггрекана позволяет гиалиновому хрящу перераспределять циклическую осевую нагрузку.",
        badge_bg=PALETTE["soft_teal"], badge_fg=PALETTE["teal"],
    )
    add_numbered_insight_card(
        s3, 7.64, 3.46, 5.00, 1.58, "02",
        "Прочность на разрыв в волокнистом",
        "Пучки коллагена I типа повышают устойчивость к растяжению в межпозвоночных дисках и менисках за счёт меньшей гидратации.",
        badge_bg=PALETTE["soft_cobalt"], badge_fg=PALETTE["cobalt"],
    )
    add_numbered_insight_card(
        s3, 7.64, 5.26, 5.00, 1.58, "03",
        "Патогенез остеоартрита",
        "Деградация протеогликанов опережает разрыв коллагенового каркаса, вызывая отёк ткани и снижение модуля упругости.",
        badge_bg=PALETTE["soft_teal"], badge_fg=PALETTE["teal"],
    )

    style_footer(s3, 3, caption="Примечание: на графике приведены типовые учебные морфометрические ориентиры для сопоставления профилей тканей")
    set_notes(
        s3,
        "Слайд демонстрирует нативный редактируемый график PowerPoint (можно менять числа прямо в Excel-таблице слайда) "
        "в сочетании с нумерованными аналитическими карточками без декоративных боковых полосок.",
    )

    # =========================================================================
    # СЛАЙД 4: ГОРИЗОНТАЛЬНАЯ ПАНОРАМА КУЛЬТУРЫ КЛЕТОК + 3 КОЛОНКИ МЕХАНИЗМОВ
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4, PALETTE["bg"])

    style_kicker(s4, 0.68, 0.44, 9.0, "Клеточный уровень  ·  Микропрепарат культуры (масштаб 10 мкм)")
    style_title(s4, 0.68, 0.78, 11.8, 0.58, "Фибробластический дифферон и ремоделирование матрикса", size=28)

    img4 = prep_cover(
        ASSETS_DIR / "fibroblasts_culture.jpg",
        PREP_DIR / "s04_fibro.jpg",
        11.97,
        2.90,
        focal_x=0.50,
        focal_y=0.92,
    )
    add_rounded_picture(s4, img4, 0.68, 1.56, 11.97, 2.90, radius_val=3600)

    cols = [
        ("Синтез проколлагена", PALETTE["teal"],
         "Развитая гранулярная ЭПС и комплекс Гольджи обеспечивают секрецию α-цепей коллагена, фибронектина и гликозаминогликанов."),
        ("Пролиферация и покой", PALETTE["cobalt"],
         "Активные фибробласты (видны фигуры митоза на препарате) после заживления дефекта переходят в зрелые малоактивные фиброциты."),
        ("Миофибробласты и рубец", PALETTE["crimson"],
         "При глубоком повреждении суставного хряща дефект заполняется фиброзно-хрящевой тканью с преобладанием коллагена I типа."),
    ]
    cx = 0.68
    cw4 = 3.82
    for idx, (ctitle, ccol, cdesc) in enumerate(cols):
        add_card(s4, cx, 4.72, cw4, 2.12, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.06, shadow=True, shadow_alpha=6)
        add_pill_badge(
            s4, cx + 0.22, 4.92, 0.88, 0.28, f"ЭТАП {idx + 1}",
            fill_color=PALETTE["soft_teal"] if idx != 1 else PALETTE["soft_cobalt"],
            text_color=ccol,
            font_name=FONT_SANS,
            font_size=9.8,
            char_spacing=85,
        )
        add_textbox(s4, cx + 0.22, 5.28, cw4 - 0.44, 0.34, ctitle, FONT_SANS, 15.0, PALETTE["ink"], bold=True)
        add_textbox(s4, cx + 0.22, 5.66, cw4 - 0.44, 1.05, cdesc, FONT_SANS, 12.8, PALETTE["slate"], line_spacing=1.22)
        cx += cw4 + 0.255

    style_footer(s4, 4, caption="Микропрепарат: культура фибробластов (метафаза и анафаза митоза, масштабная метка 10 мкм сохранена)")
    set_notes(
        s4,
        "Широкоформатная панорама препарата культуры фибробластов с сохранением калибровочной линейки 10 мкм "
        "над тремя карточками-колонками с одинаковой высотой и выравниванием.",
    )

    # =========================================================================
    # СЛАЙД 5: ДИАГНОСТИЧЕСКАЯ ТАБЛИЦА + СТУДИЙНЫЙ МИКРОСКОП
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5, PALETTE["bg"])

    style_kicker(s5, 0.68, 0.46, 7.6, "Дифференциальная диагностика тканей")
    style_title(s5, 0.68, 0.80, 7.8, 0.60, "Сравнительная сводка трёх видов хряща", size=28)

    headers = ["Параметр", "Гиалиновый", "Эластический", "Волокнистый"]
    rows = [
        ["Волокна матрикса", "Коллаген II типа (невидимы в СМ)", "Эластические сети + коллаген II", "Плотные пучки коллагена I типа"],
        ["Надхрящница", "Есть (кроме суставных поверхностей)", "Выражена, с сосудами", "Отсутствует (переход в сухожилие)"],
        ["Хондроциты", "Изогенные группы 2–8 клеток", "Реже в крупных группах, в лакунах", "Вытянутые цепочки между пучками"],
        ["Типичная локализация", "Суставы, ребра, трахея, бронхи", "Ушная раковина, надгортанник", "Межпозвоночные диски, симфиз"],
        ["Механическая роль", "Упругость и скольжение", "Гибкая обратимая деформация", "Сопротивление разрыву и сдвигу"],
    ]
    add_styled_table(
        s5,
        0.68,
        1.68,
        8.25,
        5.00,
        headers=headers,
        rows=rows,
        col_widths_in=(1.85, 2.25, 2.05, 2.10),
        header_fill=PALETTE["ink"],
        header_text=PALETTE["light_text"],
        row_fill_even=PALETTE["card"],
        row_fill_odd=PALETTE["bg"],
        body_text=PALETTE["slate"],
        border_hex=PALETTE["border_hex"],
        font_name=FONT_SANS,
        font_size=12.0,
        header_font_size=12.5,
        horizontal_rules_only=True,
        bold_first_col=True,
    )

    img5 = prep_cover(
        ASSETS_DIR / "zeiss_microscope.jpg",
        PREP_DIR / "s05_zeiss.jpg",
        3.48,
        5.00,
        focal_x=0.50,
        focal_y=0.45,
    )
    add_rounded_picture(s5, img5, 9.18, 1.68, 3.48, 5.00, radius_val=4200)
    add_textbox(
        s5, 9.18, 6.76, 3.48, 0.28,
        "Бинокулярный микроскоп Carl Zeiss Jena",
        FONT_SANS, 10.0, PALETTE["muted"], italic=True, align=PP_ALIGN.CENTER,
    )

    style_footer(s5, 5, caption="Нативная таблица PowerPoint с горизонтальными линиями вместо тяжёлой сетки")
    set_notes(
        s5,
        "Таблица оформлена по академическому журнальному стандарту (horizontal rules only, "
        "без дефолтной синей заливки PowerPoint), справа — скруглённый студийный снимок микроскопа.",
    )

    # =========================================================================
    # СЛАЙД 6: ЗАКЛЮЧЕНИЕ — ТЁМНЫЙ КОНТРАСТ С ТРЕМЯ ОПОРНЫМИ ВЫВОДАМИ
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6, PALETTE["dark"])

    style_kicker(s6, 0.80, 0.72, 10.0, "Резюме для клинической практики", dark=True)
    style_title(
        s6,
        0.80,
        1.10,
        11.2,
        1.25,
        "Ключевые выводы по морфологии\nи восстановлению хрящевой ткани",
        size=34,
        dark=True,
    )

    pillars = [
        ("01  ·  БАЛАНС МАТРИКСА", "Союз коллагена II и аггрекана",
         "Устойчивость суставного хряща определяется осмотическим давлением протеогликанов, "
         "удерживаемых нерастяжимой аркадной сеткой коллагена II типа."),
        ("02  ·  ОГРАНИЧЕНИЕ РЕПАРАЦИИ", "Дефицит надхрящницы",
         "Гиалиновый хрящ суставных поверхностей лишён надхрящницы и прямого кровотока, "
         "поэтому глубокие дефекты замещаются неполноценным волокнистым хрящом."),
        ("03  ·  ДИАГНОСТИЧЕСКИЙ ОРИЕНТИР", "Ранняя потеря ГАГ",
         "Снижение базофилии территориального матрикса и дезорганизация изогенных групп "
         "служат ранними гистологическими маркерами дегенерации до рентген-признаков."),
    ]
    px = 0.80
    pw = 3.72
    for tag, ptitle, pdesc in pillars:
        add_bento_pillar_card(s6, px, 2.86, pw, 3.25, tag=tag, title=ptitle, desc=pdesc, dark=True)
        px += pw + 0.28

    style_footer(s6, 6, caption="02-clinical-academic  ·  Готовый шаблон стиля для медицинских докладов и диссертаций", dark=True)
    set_notes(
        s6,
        "Финальный слайд-резюме замыкает цикл Dark-Light-Dark («сэндвич» из pptx-скилла) "
        "и фиксирует три проверяемых гистологических тезиса.",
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
    sheet = build_preview_sheet(pngs, PREVIEW_IMG, cols=3, bg_rgb=(235, 240, 246), border_rgb=(203, 213, 225), label_rgb=(15, 23, 42))
    print(f"[OK] Preview sheet: {sheet}")


if __name__ == "__main__":
    main()
