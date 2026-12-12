"""Палитра и ThemeSpec стиля 02-clinical-academic (медицинский академический стандарт)."""

from designs._shared.theme_xml import ThemeSpec, rgb

THEME = ThemeSpec(
    name="Clinical Academic",
    major_font="Cambria",
    minor_font="Calibri",
    colors={
        "dk1": "0F172A",      # Глубокий оксфордский сланец (основной текст)
        "lt1": "F6F8FB",      # Холодный алебастровый фон
        "dk2": "334155",      # Вторичный текст
        "lt2": "FFFFFF",      # Чистая бумага (поверхность Bento-карточек)
        "accent1": "0F766E",  # Глубокий клинический бирюзовый (WCAG AAA)
        "accent2": "1E40AF",  # Академический кобальт
        "accent3": "B91C1C",  # Клинический кармин (только для акцентов риска/порога)
        "accent4": "0B1320",  # Глубокий ночной медицинский синий (титул / финал)
        "accent5": "2DD4BF",  # Светлая мята (акцент на тёмных слайдах)
        "accent6": "64748B",  # Приглушённые подписи и оси
        "hlink": "1E40AF",
        "folHlink": "0F766E",
    },
)

PALETTE = {
    "bg_hex": "F6F8FB",
    "card_hex": "FFFFFF",
    "tint_hex": "EBF0F6",
    "ink_hex": "0F172A",
    "slate_hex": "334155",
    "muted_hex": "64748B",
    "border_hex": "DCE4EE",
    "teal_hex": "0F766E",
    "cobalt_hex": "1E40AF",
    "crimson_hex": "B91C1C",
    "dark_hex": "0B1320",
    "dark_card_hex": "152033",
    "dark_border_hex": "26354D",
    "mint_hex": "2DD4BF",
    "soft_teal_hex": "E6F4F1",
    "soft_cobalt_hex": "E8EEFB",
    "light_text_hex": "F8FAFC",
    "light_muted_hex": "CBD5E1",
    "bg": rgb("F6F8FB"),
    "card": rgb("FFFFFF"),
    "tint": rgb("EBF0F6"),
    "ink": rgb("0F172A"),
    "slate": rgb("334155"),
    "muted": rgb("64748B"),
    "border": rgb("DCE4EE"),
    "teal": rgb("0F766E"),
    "cobalt": rgb("1E40AF"),
    "crimson": rgb("B91C1C"),
    "dark": rgb("0B1320"),
    "dark_card": rgb("152033"),
    "dark_border": rgb("26354D"),
    "mint": rgb("2DD4BF"),
    "soft_teal": rgb("E6F4F1"),
    "soft_cobalt": rgb("E8EEFB"),
    "light_text": rgb("F8FAFC"),
    "light_muted": rgb("CBD5E1"),
}

FONT_SERIF = "Cambria"
FONT_SANS = "Calibri"
