#!/usr/bin/env python3
"""Тесты дизайн-системы презентаций designs/ (Theme XML, валидация showcase и хелперы)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

pptx = pytest.importorskip("pptx")
pytest.importorskip("PIL")

from pptx import Presentation  # noqa: E402
from pptx.util import Inches  # noqa: E402

from designs._shared.export_qa import audit_pptx  # noqa: E402
from designs._shared.layout import add_card, add_native_chart, add_pill_badge, add_styled_table  # noqa: E402
from designs._shared.media import add_rounded_picture, prep_cover  # noqa: E402
from designs._shared.theme_xml import ThemeSpec, apply_theme_to_presentation, normalize_hex, rgb  # noqa: E402
from pptx.enum.chart import XL_CHART_TYPE  # noqa: E402
from pptx.oxml.ns import qn  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
DESIGNS_DIR = REPO_ROOT / "designs"

STYLE_DIRS = [
    "01-museum-editorial",
    "02-clinical-academic",
    "03-apple-anthropic-dark",
    "04-swiss-editorial-minimal",
]


def test_normalize_hex_and_theme_xml_injection(tmp_path):
    assert normalize_hex("#0f766e") == "0F766E"
    with pytest.raises(ValueError):
        normalize_hex("00000020")

    theme = ThemeSpec(
        name="Unit Test Theme",
        major_font="Cambria",
        minor_font="Calibri",
        invert_bg_map=True,
        colors={
            "dk1": "0B0F17",
            "lt1": "F4F6FA",
            "dk2": "131B29",
            "lt2": "A5B4C9",
            "accent1": "0F766E",
            "accent2": "1E40AF",
            "accent3": "B91C1C",
            "accent4": "5AC8FA",
            "accent5": "34D399",
            "accent6": "64748B",
            "hlink": "1D4ED8",
            "folHlink": "6D28D9",
        },
    )
    prs = Presentation()
    apply_theme_to_presentation(prs, theme)
    assert round(prs.slide_width.inches, 3) == 13.333
    assert round(prs.slide_height.inches, 3) == 7.500

    clr_map = prs.slide_masters[0]._element.find(qn("p:clrMap"))
    assert clr_map is not None and clr_map.get("bg1") == "dk1" and clr_map.get("tx1") == "lt1"

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_card(slide, 0.8, 1.0, 4.0, 2.5, rgb("131B29"), border_color=rgb("26334A"), shadow=True)
    add_pill_badge(slide, 1.0, 1.2, 1.8, 0.34, "TEST BADGE", rgb("1A2538"), rgb("5AC8FA"), "Calibri")
    add_native_chart(
        slide,
        5.2,
        1.0,
        7.0,
        4.5,
        chart_type=XL_CHART_TYPE.COLUMN_CLUSTERED,
        categories=["A", "B"],
        series_list=[("S1", (10.0, 25.0))],
        series_colors_hex=["0F766E"],
        text_color=rgb("F4F6FA"),
        muted_color=rgb("A5B4C9"),
        grid_hex="26334A",
        font_name="Calibri",
    )
    add_styled_table(
        slide,
        0.8,
        4.0,
        4.0,
        2.0,
        headers=["K", "V"],
        rows=[["X", "1"], ["Y", "2"]],
        col_widths_in=(2.0, 2.0),
        header_fill=rgb("0F172A"),
        header_text=rgb("FFFFFF"),
        row_fill_even=rgb("FFFFFF"),
        row_fill_odd=rgb("F6F8FB"),
        body_text=rgb("0F172A"),
        border_hex="DCE4EE",
        font_name="Calibri",
    )
    sample_src = DESIGNS_DIR / "02-clinical-academic" / "assets" / "hyaline_cartilage.jpg"
    cropped = prep_cover(sample_src, tmp_path / "crop.jpg", 3.0, 1.0)
    pic = add_rounded_picture(slide, cropped, 0.8, 6.1, 3.0, 1.0)
    assert pic._element.spPr.find(qn("a:prstGeom")).get("prst") == "roundRect"

    slide.notes_slide.notes_text_frame.text = "Заметка для проверки."
    out_pptx = tmp_path / "unit_test.pptx"
    prs.save(out_pptx)

    report = audit_pptx(out_pptx)
    assert report["validate_ok"] is True
    assert report["passed"] is True, report["issues"]

    # Проверяем, что audit_pptx отлавливает умышленное искажение пропорций
    bad_prs = Presentation()
    bad_s = bad_prs.slides.add_slide(bad_prs.slide_layouts[6])
    bad_s.shapes.add_picture(cropped, Inches(0.5), Inches(0.5), width=Inches(3.0), height=Inches(2.0))
    bad_s.notes_slide.notes_text_frame.text = "Заметка."
    bad_pptx = tmp_path / "bad_ar.pptx"
    bad_prs.save(bad_pptx)
    bad_report = audit_pptx(bad_pptx)
    assert bad_report["passed"] is False
    assert any("AR_err" in issue for issue in bad_report["issues"])


@pytest.mark.parametrize("style_name", STYLE_DIRS)
def test_style_kit_structure_and_showcase_valid(style_name):
    style_dir = DESIGNS_DIR / style_name
    for req in ("README.md", "theme.py", "kit.py", "build_showcase.py", "showcase.pptx", "preview.jpg"):
        assert (style_dir / req).is_file(), f"Отсутствует {req} в {style_dir}"

    pngs = sorted((style_dir / "slides_png").glob("slide_*.png"))
    assert len(pngs) == 6

    report = audit_pptx(style_dir / "showcase.pptx")
    assert report["validate_ok"] is True, report["validate_output"]
    assert report["passed"] is True, report["issues"]
    assert report["slide_count"] == 6

    # Проверка импорта theme.py и ThemeSpec
    spec = importlib.util.spec_from_file_location(f"theme_{style_name}", style_dir / "theme.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert len(mod.THEME.validated_colors()) == 12
