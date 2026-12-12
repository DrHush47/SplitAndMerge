"""Переиспользуемые макеты и компоненты стиля 01-museum-editorial."""

from __future__ import annotations

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from designs._shared.layout import (
    SLIDE_H,
    SLIDE_W,
    add_bullets,
    add_kicker,
    add_rect,
    add_slide_footer,
    add_textbox,
    add_title,
    set_notes,
    set_slide_bg,
)
from designs._shared.theme_xml import apply_theme_to_presentation

try:
    from .theme import FONT_SANS, FONT_SERIF, PALETTE, THEME
except ImportError:  # pragma: no cover - прямой запуск без пакетного контекста
    from theme import FONT_SANS, FONT_SERIF, PALETTE, THEME


def create_deck() -> tuple[Presentation, object]:
    """Создать презентацию 16:9 с вшитой Theme XML стиля Museum Editorial."""
    prs = Presentation()
    apply_theme_to_presentation(prs, THEME)
    blank = prs.slide_layouts[6]
    return prs, blank


def style_kicker(slide, x: float, y: float, w: float, text: str, dark: bool = False):
    col = PALETTE["gold"] if dark else PALETTE["burgundy"]
    return add_kicker(slide, x, y, w, text, font_name=FONT_SANS, color=col, font_size=10.5, char_spacing=110)


def style_title(slide, x: float, y: float, w: float, h: float, text: str, size: float = 26.0, dark: bool = False):
    col = PALETTE["cream"] if dark else PALETTE["ink"]
    return add_title(slide, x, y, w, h, text, font_name=FONT_SERIF, color=col, size=size, bold=True, line_spacing=1.12)


def style_bullets(slide, x: float, y: float, w: float, h: float, items, font_size: float = 15.0,
                  space_after: float = 12.0, dark: bool = False):
    return add_bullets(
        slide,
        x,
        y,
        w,
        h,
        items,
        font_name=FONT_SANS,
        color=PALETTE["cream"] if dark else PALETTE["ink"],
        lead_color=PALETTE["gold"] if dark else PALETTE["sapphire"],
        bullet_color=PALETTE["gold"] if dark else PALETTE["burgundy"],
        font_size=font_size,
        space_after=space_after,
        line_spacing=1.22,
        bullet_char="▪  ",
    )


def style_footer(slide, page_num: int, caption: str | None = None, dark: bool = False, num_dark: bool | None = None):
    if caption:
        add_textbox(
            slide,
            0.72,
            SLIDE_H - 0.44,
            9.6,
            0.28,
            caption,
            font_name=FONT_SANS,
            font_size=10.0,
            color=PALETTE["light_muted"] if dark else PALETTE["muted"],
            italic=True,
        )
    nd = dark if num_dark is None else num_dark
    add_slide_footer(
        slide,
        page_num,
        font_name=FONT_SANS,
        text_color=PALETTE["light_muted"] if nd else PALETTE["muted"],
        footer_left=None,
        show_num=True,
    )


def add_dark_hero_cover(
    prs: Presentation,
    blank_layout,
    hero_img_path: str,
    kicker: str,
    title: str,
    subtitle: str,
    author_line: str,
    org_line: str,
    notes: str = "",
):
    """Титульный тёмный full-bleed слайд с антикварной золотой планкой."""
    s = prs.slides.add_slide(blank_layout)
    set_slide_bg(s, PALETTE["dark"])
    s.shapes.add_picture(hero_img_path, Inches(0), Inches(0), width=Inches(SLIDE_W), height=Inches(SLIDE_H))

    add_kicker(s, 0.90, 1.30, 7.2, kicker, FONT_SANS, PALETTE["gold"], font_size=11.5, char_spacing=120)
    add_textbox(s, 0.88, 1.80, 7.5, 1.85, title, FONT_SERIF, 48, PALETTE["cream"], bold=True, line_spacing=1.06)
    add_rect(s, 0.90, 3.84, 1.35, 0.045, PALETTE["gold"])
    add_textbox(s, 0.90, 4.08, 7.2, 0.72, subtitle, FONT_SANS, 20.5, PALETTE["light_muted"], line_spacing=1.2)

    add_textbox(s, 0.90, 6.08, 7.1, 0.32, author_line, FONT_SANS, 13.5, PALETTE["cream"], bold=True)
    add_textbox(s, 0.90, 6.44, 7.1, 0.62, org_line, FONT_SANS, 10.5, PALETTE["light_muted"], line_spacing=1.28)
    set_notes(s, notes)
    return s


def add_kpi_trio_row(slide, x: float, y: float, kpis: list[tuple[str, str, float]]):
    """Три показателя в строку с тонкими вертикальными разделителями."""
    kx = x
    for idx, (val, lbl, kw) in enumerate(kpis):
        if idx > 0:
            add_rect(slide, kx - 0.14, y + 0.06, 0.015, 1.18, PALETTE["rule"])
        add_textbox(slide, kx, y, kw, 0.52, val, FONT_SERIF, 25, PALETTE["burgundy"], bold=True)
        add_textbox(slide, kx, y + 0.60, kw, 0.78, lbl, FONT_SANS, 12.2, PALETTE["slate"], line_spacing=1.22)
        kx += kw + 0.20
