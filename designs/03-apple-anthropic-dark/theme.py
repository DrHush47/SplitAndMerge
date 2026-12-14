"""Палитра и ThemeSpec стиля 03-apple-anthropic-dark (Obsidian Bento & Keynote)."""

from designs._shared.theme_xml import ThemeSpec, rgb

THEME = ThemeSpec(
    name="Apple × Anthropic — Liquid Glass",
    major_font="Georgia",
    minor_font="Segoe UI",
    invert_bg_map=True,
    colors={
        "dk1": "0C0D11",      # Обсидиановый фон (bg1 через invert_bg_map)
        "lt1": "FAF7F1",      # Жемчужный основной текст (tx1 через invert_bg_map)
        "dk2": "191B22",      # Поднятая поверхность Bento-карточек (bg2)
        "lt2": "C6CAD2",      # Вторичный серебристый текст (tx2)
        "accent1": "98DEEF",  # Apple Ice Cyan
        "accent2": "FFAB86",  # Anthropic Warm Coral-Amber
        "accent3": "34D399",  # Clinical Emerald
        "accent4": "A78BFA",  # Soft Violet
        "accent5": "FBBF24",  # Warm Amber Gold
        "accent6": "9EA5B1",  # Muted Slate
        "hlink": "98DEEF",
        "folHlink": "A78BFA",
    },
)

PALETTE = {
    "bg_hex": "0C0D11",
    "card_hex": "191B22",
    "card2_hex": "22262E",
    "border_hex": "383D46",
    "text_hex": "FAF7F1",
    "silver_hex": "C6CAD2",
    "muted_hex": "9EA5B1",
    "cyan_hex": "98DEEF",
    "coral_hex": "FFAB86",
    "emerald_hex": "34D399",
    "violet_hex": "A78BFA",
    "pill_bg_hex": "1A2538",
    "bg": rgb("0C0D11"),
    "card": rgb("191B22"),
    "card2": rgb("22262E"),
    "border": rgb("383D46"),
    "text": rgb("FAF7F1"),
    "silver": rgb("C6CAD2"),
    "muted": rgb("9EA5B1"),
    "cyan": rgb("98DEEF"),
    "coral": rgb("FFAB86"),
    "emerald": rgb("34D399"),
    "violet": rgb("A78BFA"),
    "pill_bg": rgb("1A2538"),
}

FONT_DISPLAY = "Georgia"
FONT_BODY = "Segoe UI"
