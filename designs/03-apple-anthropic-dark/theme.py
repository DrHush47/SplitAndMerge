"""Палитра и ThemeSpec стиля 03-apple-anthropic-dark (Obsidian Bento & Keynote)."""

from designs._shared.theme_xml import ThemeSpec, rgb

THEME = ThemeSpec(
    name="Apple Anthropic Dark",
    major_font="Segoe UI",
    minor_font="Segoe UI",
    invert_bg_map=True,
    colors={
        "dk1": "0B0F17",      # Обсидиановый фон (bg1 через invert_bg_map)
        "lt1": "F4F6FA",      # Жемчужный основной текст (tx1 через invert_bg_map)
        "dk2": "131B29",      # Поднятая поверхность Bento-карточек (bg2)
        "lt2": "A5B4C9",      # Вторичный серебристый текст (tx2)
        "accent1": "5AC8FA",  # Apple Ice Cyan
        "accent2": "E88D67",  # Anthropic Warm Coral-Amber
        "accent3": "34D399",  # Clinical Emerald
        "accent4": "A78BFA",  # Soft Violet
        "accent5": "FBBF24",  # Warm Amber Gold
        "accent6": "6E7F9B",  # Muted Slate
        "hlink": "5AC8FA",
        "folHlink": "A78BFA",
    },
)

PALETTE = {
    "bg_hex": "0B0F17",
    "card_hex": "131B29",
    "card2_hex": "1A2436",
    "border_hex": "26334A",
    "text_hex": "F4F6FA",
    "silver_hex": "A5B4C9",
    "muted_hex": "6E7F9B",
    "cyan_hex": "5AC8FA",
    "coral_hex": "E88D67",
    "emerald_hex": "34D399",
    "violet_hex": "A78BFA",
    "pill_bg_hex": "1A2538",
    "bg": rgb("0B0F17"),
    "card": rgb("131B29"),
    "card2": rgb("1A2436"),
    "border": rgb("26334A"),
    "text": rgb("F4F6FA"),
    "silver": rgb("A5B4C9"),
    "muted": rgb("6E7F9B"),
    "cyan": rgb("5AC8FA"),
    "coral": rgb("E88D67"),
    "emerald": rgb("34D399"),
    "violet": rgb("A78BFA"),
    "pill_bg": rgb("1A2538"),
}

FONT_DISPLAY = "Segoe UI"
FONT_BODY = "Segoe UI"
