"""Компоненты швейцарской модульной вёрстки 04-swiss-editorial-minimal."""

from __future__ import annotations

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from designs._shared.layout import (
    SLIDE_H,
    SLIDE_W,
    add_card,
    add_kicker,
    add_pill_badge,
    add_rect,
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
    """Создать презентацию 16:9 в стиле швейцарского минимализма."""
    prs = Presentation()
    apply_theme_to_presentation(prs, THEME)
    return prs, prs.slide_layouts[6]


def style_kicker(slide, x: float, y: float, w: float, text: str, cobalt: bool = True):
    return add_kicker(
        slide,
        x,
        y,
        w,
        text,
        font_name=FONT_BODY,
        color=PALETTE["cobalt"] if cobalt else PALETTE["muted"],
        font_size=9.8,
        char_spacing=145,
    )


def style_title(slide, x: float, y: float, w: float, h: float, text: str, size: float = 30.0):
    return add_title(
        slide,
        x,
        y,
        w,
        h,
        text,
        font_name=FONT_DISPLAY,
        color=PALETTE["ink"],
        size=size,
        bold=True,
        line_spacing=1.08,
    )


def style_footer(slide, page_num: int, caption: str | None = None, show_num: bool = True):
    add_slide_footer(
        slide,
        page_num,
        font_name=FONT_BODY,
        text_color=PALETTE["muted"],
        footer_left=caption,
        show_num=show_num,
    )


def add_swiss_cover(
    prs: Presentation,
    blank_layout,
    right_img_path: str,
    tag: str,
    title: str,
    subtitle: str,
    footer_left: str,
    footer_right: str,
    notes: str = "",
):
    """Ультрачистый белый титул с полновысотной правой фотографией и швейцарской сеткой."""
    s = prs.slides.add_slide(blank_layout)
    set_slide_bg(s, PALETTE["bg"])
    s.shapes.add_picture(right_img_path, Inches(SLIDE_W - 5.35), Inches(0), width=Inches(5.35), height=Inches(SLIDE_H))

    add_pill_badge(
        s, 0.78, 1.05, 4.35, 0.34, tag.upper(),
        fill_color=PALETTE["soft_cobalt"], text_color=PALETTE["cobalt"],
        font_name=FONT_BODY, font_size=9.8, char_spacing=105,
    )
    add_textbox(s, 0.78, 1.72, 6.65, 2.40, title, FONT_DISPLAY, 40, PALETTE["ink"], bold=True, line_spacing=1.08)
    add_textbox(s, 0.78, 4.24, 6.50, 1.05, subtitle, FONT_BODY, 17.5, PALETTE["slate"], line_spacing=1.30)

    add_rect(s, 0.78, 5.98, 6.50, 0.012, PALETTE["rule"])
    add_textbox(s, 0.78, 6.20, 6.50, 0.30, footer_left, FONT_BODY, 12.5, PALETTE["ink"], bold=True)
    add_textbox(s, 0.78, 6.54, 6.50, 0.42, footer_right, FONT_BODY, 10.5, PALETTE["muted"])
    set_notes(s, notes)
    return s


def add_swiss_cell(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    index_str: str,
    title: str,
    body: str,
):
    """Модульная ячейка Mist (#F3F5F8) без теней и лишних рамок."""
    add_card(slide, x, y, w, h, PALETTE["mist"], border_color=None, radius=0.04, shadow=False)
    add_textbox(s := slide, x + 0.24, y + 0.20, 0.8, 0.30, index_str, FONT_DISPLAY, 11.5, PALETTE["cobalt"], bold=True)
    add_textbox(s, x + 0.24, y + 0.54, w - 0.48, 0.48, title, FONT_DISPLAY, 14.5, PALETTE["ink"], bold=True)
    add_textbox(s, x + 0.24, y + 1.04, w - 0.48, h - 1.18, body, FONT_BODY, 13.0, PALETTE["slate"], line_spacing=1.24)
