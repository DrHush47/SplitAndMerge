"""Компоненты тёмного стиля 03-apple-anthropic-dark (Apple Keynote × Anthropic Dark Bento)."""

from __future__ import annotations

from pptx import Presentation
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from designs._shared.layout import (
    SLIDE_H,
    SLIDE_W,
    add_card,
    add_kicker,
    add_pill_badge,
    add_slide_footer,
    add_textbox,
    add_title,
    set_notes,
    set_slide_bg,
)
from designs._shared.theme_xml import apply_theme_to_presentation

try:
    from .theme import FONT_BODY, FONT_DISPLAY, PALETTE, THEME
except ImportError:  # pragma: no cover
    from theme import FONT_BODY, FONT_DISPLAY, PALETTE, THEME


def create_deck() -> tuple[Presentation, object]:
    """Создать dark-презентацию 16:9 с вшитой Theme XML (invert_bg_map=True)."""
    prs = Presentation()
    apply_theme_to_presentation(prs, THEME)
    return prs, prs.slide_layouts[6]


def style_kicker(slide, x: float, y: float, w: float, text: str, accent=None):
    return add_kicker(
        slide,
        x,
        y,
        w,
        text,
        font_name=FONT_BODY,
        color=accent or PALETTE["cyan"],
        font_size=10.5,
        char_spacing=140,
    )


def style_title(slide, x: float, y: float, w: float, h: float, text: str, size: float = 30.0, align=PP_ALIGN.LEFT):
    return add_title(
        slide,
        x,
        y,
        w,
        h,
        text,
        font_name=FONT_DISPLAY,
        color=PALETTE["text"],
        size=size,
        bold=True,
        line_spacing=1.08,
        align=align,
    )


def style_footer(slide, page_num: int, caption: str | None = None):
    add_slide_footer(
        slide,
        page_num,
        font_name=FONT_BODY,
        text_color=PALETTE["muted"],
        footer_left=caption,
        show_num=True,
    )


def add_keynote_cover(
    prs: Presentation,
    blank_layout,
    hero_img_path: str,
    pill_text: str,
    title: str,
    subtitle: str,
    meta_line: str,
    notes: str = "",
):
    """Титульный слайд в стиле Apple Keynote / Anthropic (чистый обсидиан + SEM/визуал справа)."""
    s = prs.slides.add_slide(blank_layout)
    set_slide_bg(s, PALETTE["bg"])
    s.shapes.add_picture(hero_img_path, Inches(0), Inches(0), width=Inches(SLIDE_W), height=Inches(SLIDE_H))

    add_pill_badge(
        s,
        0.84,
        1.15,
        4.30,
        0.34,
        pill_text.upper(),
        fill_color=PALETTE["pill_bg"],
        text_color=PALETTE["cyan"],
        font_name=FONT_BODY,
        font_size=9.5,
        char_spacing=110,
        border_color=PALETTE["border"],
    )
    add_textbox(s, 0.84, 1.80, 7.25, 2.35, title, FONT_DISPLAY, 44, PALETTE["text"], bold=True, line_spacing=1.06)
    add_textbox(s, 0.84, 4.32, 6.75, 0.95, subtitle, FONT_BODY, 18.5, PALETTE["silver"], line_spacing=1.30)
    add_textbox(s, 0.84, 6.26, 7.0, 0.56, meta_line, FONT_BODY, 12.0, PALETTE["muted"], line_spacing=1.28)
    set_notes(s, notes)
    return s


def add_dark_bento_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    kicker: str,
    stat_value: str,
    title: str,
    desc: str,
    accent=None,
    stat_size: float = 34.0,
    elevated: bool = False,
):
    """Bento-модуль с тёмной карточкой, тонкой обводкой и крупной метрикой."""
    fill = PALETTE["card2"] if elevated else PALETTE["card"]
    add_card(slide, x, y, w, h, fill, border_color=PALETTE["border"], border_pt=0.75, radius=0.06, shadow=False)
    add_kicker(slide, x + 0.28, y + 0.22, w - 0.56, kicker, FONT_BODY, PALETTE["muted"], font_size=9.5, char_spacing=115)
    add_textbox(
        slide, x + 0.28, y + 0.56, w - 0.56, 0.86,
        stat_value, FONT_DISPLAY, stat_size, accent or PALETTE["cyan"], bold=True, line_spacing=1.0,
    )
    add_textbox(slide, x + 0.28, y + 1.44, w - 0.56, 0.36, title, FONT_BODY, 15.0, PALETTE["text"], bold=True)
    add_textbox(slide, x + 0.28, y + 1.84, w - 0.56, h - 2.02, desc, FONT_BODY, 13.0, PALETTE["silver"], line_spacing=1.24)
