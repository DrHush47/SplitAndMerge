"""Палитра и ThemeSpec стиля 01-museum-editorial (эталон workspace/истмед)."""

from designs._shared.theme_xml import ThemeSpec, rgb

THEME = ThemeSpec(
    name="Museum Editorial",
    major_font="Georgia",
    minor_font="Segoe UI",
    colors={
        "dk1": "17212E",      # Глубокий графит (основной текст)
        "lt1": "F8F4EC",      # Тёплый слоновый (светлый фон)
        "dk2": "1B3B5F",      # Академический сапфировый
        "lt2": "EFE9DD",      # Музейный тонированный фон
        "accent1": "1B3B5F",  # Сапфировый
        "accent2": "7D2330",  # Винно-бордовый
        "accent3": "E8C68A",  # Антикварное золото (для тёмных обложек)
        "accent4": "0E1622",  # Глубокий полуночный
        "accent5": "4A5568",  # Приглушённый сланец
        "accent6": "717A88",  # Вторичный серый
        "hlink": "1B3B5F",
        "folHlink": "7D2330",
    },
)

PALETTE = {
    "bg_hex": "F8F4EC",
    "tint_hex": "EFE9DD",
    "ink_hex": "17212E",
    "sapphire_hex": "1B3B5F",
    "burgundy_hex": "7D2330",
    "slate_hex": "4A5568",
    "muted_hex": "717A88",
    "rule_hex": "D6CDBE",
    "dark_hex": "0E1622",
    "cream_hex": "FAF6EE",
    "gold_hex": "E8C68A",
    "light_muted_hex": "CBD3DE",
    "bg": rgb("F8F4EC"),
    "tint": rgb("EFE9DD"),
    "ink": rgb("17212E"),
    "sapphire": rgb("1B3B5F"),
    "burgundy": rgb("7D2330"),
    "slate": rgb("4A5568"),
    "muted": rgb("717A88"),
    "rule": rgb("D6CDBE"),
    "dark": rgb("0E1622"),
    "cream": rgb("FAF6EE"),
    "gold": rgb("E8C68A"),
    "light_muted": rgb("CBD3DE"),
}

FONT_SERIF = "Georgia"
FONT_SANS = "Segoe UI"
