"""Палитра и ThemeSpec стиля 04-swiss-editorial-minimal (Swiss Grid & Selective Cobalt)."""

from designs._shared.theme_xml import ThemeSpec, rgb

THEME = ThemeSpec(
    name="Swiss Editorial Minimal",
    major_font="Arial",
    minor_font="Arial",
    colors={
        "dk1": "11141B",      # Глубокий титановый чёрный
        "lt1": "FFFFFF",      # Чистая бумага
        "dk2": "475467",      # Вторичный сланец
        "lt2": "F3F5F8",      # Холодный туман (Bento-ячейки)
        "accent1": "1D4ED8",  # Хирургический кобальт (единственный яркий акцент)
        "accent2": "CBD5E1",  # Приглушённый серый для сравнительных серий графиков
        "accent3": "0F172A",  # Тёмный уголь
        "accent4": "3B82F6",  # Поддерживающий синий
        "accent5": "94A3B8",  # Линии сетки
        "accent6": "667085",  # Подписи
        "hlink": "1D4ED8",
        "folHlink": "1E40AF",
    },
)

PALETTE = {
    "bg_hex": "FFFFFF",
    "mist_hex": "F3F5F8",
    "ink_hex": "11141B",
    "slate_hex": "475467",
    "muted_hex": "667085",
    "rule_hex": "DDE3EC",
    "cobalt_hex": "1D4ED8",
    "soft_cobalt_hex": "EFF4FF",
    "comp_gray_hex": "CBD5E1",
    "bg": rgb("FFFFFF"),
    "mist": rgb("F3F5F8"),
    "ink": rgb("11141B"),
    "slate": rgb("475467"),
    "muted": rgb("667085"),
    "rule": rgb("DDE3EC"),
    "cobalt": rgb("1D4ED8"),
    "soft_cobalt": rgb("EFF4FF"),
    "comp_gray": rgb("CBD5E1"),
}

FONT_DISPLAY = "Arial"
FONT_BODY = "Arial"
