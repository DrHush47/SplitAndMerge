"""Запись PowerPoint Theme XML (clrScheme + fontScheme + 16:9) для python-pptx."""

from __future__ import annotations

import re
from dataclasses import dataclass

import lxml.etree as ET
from pptx.dml.color import RGBColor
from pptx.util import Inches

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

THEME_SLOTS = (
    "dk1",
    "lt1",
    "dk2",
    "lt2",
    "accent1",
    "accent2",
    "accent3",
    "accent4",
    "accent5",
    "accent6",
    "hlink",
    "folHlink",
)
_HEX6_RE = re.compile(r"^[0-9A-Fa-f]{6}$")


def normalize_hex(color_hex: str) -> str:
    """Нормализовать hex-цвет в 6-символьный верхний регистр без '#'."""
    clean = str(color_hex).strip().lstrip("#").upper()
    if not _HEX6_RE.match(clean):
        raise ValueError(f"Ожидается 6-символьный hex без альфа-канала, получено: {color_hex!r}")
    return clean


def rgb(color_hex: str) -> RGBColor:
    """Создать pptx.dml.color.RGBColor из hex-строки вида '0F172A' или '#0F172A'."""
    h = normalize_hex(color_hex)
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


@dataclass(frozen=True)
class ThemeSpec:
    """Спецификация PowerPoint Theme XML (12 цветовых слотов + пара шрифтов)."""

    name: str
    major_font: str
    minor_font: str
    colors: dict[str, str]
    invert_bg_map: bool = False

    def validated_colors(self) -> dict[str, str]:
        missing = [slot for slot in THEME_SLOTS if slot not in self.colors]
        if missing:
            raise ValueError(f"В теме {self.name!r} отсутствуют слоты clrScheme: {missing}")
        return {slot: normalize_hex(self.colors[slot]) for slot in THEME_SLOTS}


def apply_theme_to_presentation(prs, theme: ThemeSpec) -> None:
    """Вшить ThemeSpec в ppt/theme/theme1.xml и настроить размер слайдов 16:9 (13.333 × 7.5 in)."""
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.500)
    slots = theme.validated_colors()

    theme_part = None
    for part in prs.part.package.iter_parts():
        if str(part.partname) == "/ppt/theme/theme1.xml":
            theme_part = part
            break

    if theme_part is None:
        raise RuntimeError("В пакете .pptx не найден /ppt/theme/theme1.xml")

    ns = {"a": A_NS}
    root = ET.fromstring(theme_part.blob)
    root.set("name", theme.name)

    clr_scheme = root.find(".//a:clrScheme", ns)
    if clr_scheme is None:
        raise RuntimeError("В theme1.xml отсутствует <a:clrScheme>")
    clr_scheme.set("name", theme.name)

    for slot, hex_val in slots.items():
        slot_el = clr_scheme.find(f"a:{slot}", ns)
        if slot_el is None:
            slot_el = ET.SubElement(clr_scheme, f"{{{A_NS}}}{slot}")
        for child in list(slot_el):
            slot_el.remove(child)
        srgb = ET.SubElement(slot_el, f"{{{A_NS}}}srgbClr")
        srgb.set("val", hex_val)

    font_scheme = root.find(".//a:fontScheme", ns)
    if font_scheme is None:
        raise RuntimeError("В theme1.xml отсутствует <a:fontScheme>")
    font_scheme.set("name", theme.name)

    major_latin = font_scheme.find("./a:majorFont/a:latin", ns)
    if major_latin is not None:
        major_latin.set("typeface", theme.major_font)
    minor_latin = font_scheme.find("./a:minorFont/a:latin", ns)
    if minor_latin is not None:
        minor_latin.set("typeface", theme.minor_font)

    theme_part._blob = ET.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

    if theme.invert_bg_map and prs.slide_masters:
        clr_map = prs.slide_masters[0]._element.find(f"{{{P_NS}}}clrMap")
        if clr_map is not None:
            clr_map.set("bg1", "dk1")
            clr_map.set("tx1", "lt1")
            clr_map.set("bg2", "dk2")
            clr_map.set("tx2", "lt2")
