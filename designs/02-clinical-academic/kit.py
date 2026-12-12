"""Компоненты вёрстки стиля 02-clinical-academic (без AI-полосок, на Bento-сетках)."""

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
    from .theme import FONT_SANS, FONT_SERIF, PALETTE, THEME
except ImportError:  # pragma: no cover
    from theme import FONT_SANS, FONT_SERIF, PALETTE, THEME


def create_deck() -> tuple[Presentation, object]:
    """Создать презентацию 16:9 с вшитой Theme XML стиля Clinical Academic."""
    prs = Presentation()
    apply_theme_to_presentation(prs, THEME)
    return prs, prs.slide_layouts[6]


def style_kicker(slide, x: float, y: float, w: float, text: str, dark: bool = False):
    col = PALETTE["mint"] if dark else PALETTE["teal"]
    return add_kicker(slide, x, y, w, text, font_name=FONT_SANS, color=col, font_size=10.5, char_spacing=130)


def style_title(slide, x: float, y: float, w: float, h: float, text: str, size: float = 28.0, dark: bool = False):
    col = PALETTE["light_text"] if dark else PALETTE["ink"]
    return add_title(slide, x, y, w, h, text, font_name=FONT_SERIF, color=col, size=size, bold=True, line_spacing=1.08)


def style_footer(slide, page_num: int, caption: str | None = None, dark: bool = False):
    col = PALETTE["light_muted"] if dark else PALETTE["muted"]
    add_slide_footer(slide, page_num, font_name=FONT_SANS, text_color=col, footer_left=caption, show_num=True)


def add_clinical_hero_cover(
    prs: Presentation,
    blank_layout,
    hero_img_path: str,
    pill_text: str,
    title: str,
    subtitle: str,
    meta_top: str,
    meta_bottom: str,
    notes: str = "",
):
    """Титульный слайд в глубоком оксфордском синем (#0B1320) без декоративных линеек."""
    s = prs.slides.add_slide(blank_layout)
    set_slide_bg(s, PALETTE["dark"])
    s.shapes.add_picture(hero_img_path, Inches(0), Inches(0), width=Inches(SLIDE_W), height=Inches(SLIDE_H))

    add_pill_badge(
        s,
        0.82,
        1.15,
        4.45,
        0.34,
        pill_text.upper(),
        fill_color=PALETTE["dark_card"],
        text_color=PALETTE["mint"],
        font_name=FONT_SANS,
        font_size=9.5,
        char_spacing=105,
        border_color=PALETTE["dark_border"],
    )
    add_textbox(s, 0.82, 1.78, 7.2, 2.15, title, FONT_SERIF, 42, PALETTE["light_text"], bold=True, line_spacing=1.08)
    add_textbox(s, 0.82, 4.10, 6.9, 0.90, subtitle, FONT_SANS, 19, PALETTE["light_muted"], line_spacing=1.28)

    add_textbox(s, 0.82, 6.08, 7.1, 0.32, meta_top, FONT_SANS, 13.5, PALETTE["light_text"], bold=True)
    add_textbox(s, 0.82, 6.44, 7.1, 0.56, meta_bottom, FONT_SANS, 11.0, PALETTE["light_muted"], line_spacing=1.25)
    set_notes(s, notes)
    return s


def add_bento_metric_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    tag: str,
    value: str,
    title: str,
    desc: str,
    accent_color=None,
    dark: bool = False,
):
    """Bento-карточка клинического показателя без боковой полосы (чистая геометрия и тень)."""
    fill = PALETTE["dark_card"] if dark else PALETTE["card"]
    border = PALETTE["dark_border"] if dark else PALETTE["border"]
    val_col = accent_color or (PALETTE["mint"] if dark else PALETTE["teal"])
    title_col = PALETTE["light_text"] if dark else PALETTE["ink"]
    body_col = PALETTE["light_muted"] if dark else PALETTE["slate"]

    add_card(slide, x, y, w, h, fill, border_color=border, border_pt=0.75, radius=0.06, shadow=not dark, shadow_alpha=7)
    add_kicker(slide, x + 0.24, y + 0.20, w - 0.48, tag, FONT_SANS, PALETTE["muted"] if not dark else PALETTE["light_muted"], font_size=9.5, char_spacing=110)
    add_textbox(slide, x + 0.24, y + 0.52, w - 0.48, 0.62, value, FONT_SERIF, 30, val_col, bold=True, line_spacing=1.0)
    add_textbox(slide, x + 0.24, y + 1.18, w - 0.48, 0.34, title, FONT_SANS, 14.5, title_col, bold=True)
    add_textbox(slide, x + 0.24, y + 1.54, w - 0.48, h - 1.72, desc, FONT_SANS, 12.8, body_col, line_spacing=1.22)


def add_numbered_insight_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    num_label: str,
    title: str,
    desc: str,
    badge_bg=None,
    badge_fg=None,
):
    """Аналитическая карточка с пилюлей-номером вместо боковой цветной полосы."""
    add_card(slide, x, y, w, h, PALETTE["card"], border_color=PALETTE["border"], border_pt=0.75, radius=0.07, shadow=True, shadow_alpha=6)
    add_pill_badge(
        slide,
        x + 0.22,
        y + 0.22,
        0.54,
        0.34,
        num_label,
        fill_color=badge_bg or PALETTE["soft_teal"],
        text_color=badge_fg or PALETTE["teal"],
        font_name=FONT_SANS,
        font_size=11.0,
        bold=True,
        char_spacing=40,
    )
    add_textbox(slide, x + 0.90, y + 0.22, w - 1.12, 0.34, title, FONT_SANS, 14.5, PALETTE["ink"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_textbox(slide, x + 0.90, y + 0.62, w - 1.12, h - 0.78, desc, FONT_SANS, 13.0, PALETTE["slate"], line_spacing=1.22)


def add_bento_pillar_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    tag: str,
    title: str,
    desc: str,
    dark: bool = True,
):
    """Карточка опорного тезиса для резюме и выводов (без пустых KPI-слотов)."""
    fill = PALETTE["dark_card"] if dark else PALETTE["card"]
    border = PALETTE["dark_border"] if dark else PALETTE["border"]
    tag_col = PALETTE["mint"] if dark else PALETTE["teal"]
    title_col = PALETTE["light_text"] if dark else PALETTE["ink"]
    body_col = PALETTE["light_muted"] if dark else PALETTE["slate"]

    add_card(slide, x, y, w, h, fill, border_color=border, border_pt=0.75, radius=0.06, shadow=not dark, shadow_alpha=7)
    add_kicker(slide, x + 0.26, y + 0.24, w - 0.52, tag, FONT_SANS, tag_col, font_size=9.5, char_spacing=110)
    add_textbox(slide, x + 0.26, y + 0.62, w - 0.52, 0.72, title, FONT_SERIF, 18.0, title_col, bold=True, line_spacing=1.14)
    add_textbox(slide, x + 0.26, y + 1.50, w - 0.52, h - 1.70, desc, FONT_SANS, 13.4, body_col, line_spacing=1.28)
