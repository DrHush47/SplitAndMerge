"""Примитивы вёрстки 16:9, Bento-карточки, таблицы и нативные графики PowerPoint."""

from __future__ import annotations

from typing import Iterable, Sequence

from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

from .theme_xml import normalize_hex, rgb

SLIDE_W = 13.333
SLIDE_H = 7.500

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"


def set_slide_bg(slide, color: RGBColor) -> None:
    """Установить сплошной цвет фона слайда."""
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def disable_shadow(shape) -> None:
    """Отключить системную тень фигуры (обязательно для тонких линий и плоских карточек)."""
    shape.shadow.inherit = False
    sp_pr = shape._element.spPr
    for child in list(sp_pr):
        if child.tag.endswith("effectLst"):
            sp_pr.remove(child)
    sp_pr.append(parse_xml(f'<a:effectLst xmlns:a="{A_NS}"/>'))


def apply_soft_shadow(
    shape,
    blur_pt: float = 14.0,
    dist_pt: float = 4.0,
    alpha_pct: int = 10,
    color_hex: str = "0F172A",
) -> None:
    """Добавить деликатную мягкую тень Apple-уровня (strictly positive dist >= 0)."""
    shape.shadow.inherit = False
    sp_pr = shape._element.spPr
    for child in list(sp_pr):
        if child.tag.endswith("effectLst"):
            sp_pr.remove(child)
    blur_emu = max(0, int(round(blur_pt * 12700)))
    dist_emu = max(0, int(round(dist_pt * 12700)))
    alpha_val = max(1, min(100, int(alpha_pct))) * 1000
    c_hex = normalize_hex(color_hex)
    xml = (
        f'<a:effectLst xmlns:a="{A_NS}">'
        f'<a:outerShdw blurRad="{blur_emu}" dist="{dist_emu}" dir="5400000" rotWithShape="0">'
        f'<a:srgbClr val="{c_hex}"><a:alpha val="{alpha_val}"/></a:srgbClr>'
        f"</a:outerShdw>"
        f"</a:effectLst>"
    )
    sp_pr.append(parse_xml(xml))


def set_run_char_spacing(run, spc_hundredths: int) -> None:
    """Установить разрядку (letter-spacing) в сотых долях пункта (100 = +1 pt)."""
    if not spc_hundredths:
        return
    r_pr = run._r.get_or_add_rPr()
    r_pr.set("spc", str(int(spc_hundredths)))


def add_rect(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill_color: RGBColor,
    border_color: RGBColor | None = None,
    border_pt: float = 0.75,
):
    """Прямоугольник (разделительная линия / плашка) без системной тени."""
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if border_color is not None:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    disable_shadow(sh)
    return sh


def add_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill_color: RGBColor,
    border_color: RGBColor | None = None,
    border_pt: float = 0.75,
    radius: float = 0.055,
    shadow: bool = False,
    shadow_color_hex: str = "0F172A",
    shadow_alpha: int = 10,
):
    """Скруглённая Bento-карточка без боковых полосок и лишнего визуального шума."""
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if border_color is not None:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    if shadow:
        apply_soft_shadow(sh, alpha_pct=shadow_alpha, color_hex=shadow_color_hex)
    else:
        disable_shadow(sh)
    return sh


def add_pill_badge(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    fill_color: RGBColor,
    text_color: RGBColor,
    font_name: str,
    font_size: float = 10.0,
    bold: bool = True,
    char_spacing: int = 90,
    border_color: RGBColor | None = None,
):
    """Аккуратная капсула-бейдж (pill tag) для рубрикаторов и статусов."""
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.50
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if border_color is not None:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(0.75)
    else:
        sh.line.fill.background()
    disable_shadow(sh)

    tf = sh.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = text_color
    set_run_char_spacing(r, char_spacing)
    return sh


def add_textbox(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str = "",
    font_name: str = "Calibri",
    font_size: float = 15.0,
    color: RGBColor = RGBColor(15, 23, 42),
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    line_spacing: float = 1.22,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    char_spacing: int = 0,
    margin_lr: float = 0.0,
    margin_tb: float = 0.0,
):
    """Текстовый блок с нулевыми внутренними полями по умолчанию (margin=0)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = Inches(margin_lr)
    tf.margin_top = tf.margin_bottom = Inches(margin_tb)
    if text:
        for i, line in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = line_spacing
            r = p.add_run()
            r.text = line
            r.font.name = font_name
            r.font.size = Pt(font_size)
            r.font.bold = bold
            r.font.italic = italic
            r.font.color.rgb = color
            set_run_char_spacing(r, char_spacing)
    return tb


def add_kicker(
    slide,
    x: float,
    y: float,
    w: float,
    text: str,
    font_name: str,
    color: RGBColor,
    font_size: float = 10.5,
    char_spacing: int = 125,
    align: PP_ALIGN = PP_ALIGN.LEFT,
):
    """Верхний рубрикатор в верхнем регистре с разрядкой."""
    return add_textbox(
        slide,
        x,
        y,
        w,
        0.30,
        text.upper(),
        font_name=font_name,
        font_size=font_size,
        color=color,
        bold=True,
        align=align,
        line_spacing=1.0,
        char_spacing=char_spacing,
    )


def add_title(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    font_name: str,
    color: RGBColor,
    size: float = 28.0,
    bold: bool = True,
    line_spacing: float = 1.10,
    align: PP_ALIGN = PP_ALIGN.LEFT,
):
    """Заголовок слайда (без точки в конце и без подчёркивающих AI-полосок)."""
    return add_textbox(
        slide,
        x,
        y,
        w,
        h,
        text,
        font_name=font_name,
        font_size=size,
        color=color,
        bold=bold,
        align=align,
        line_spacing=line_spacing,
    )


def add_bullets(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items: Sequence[str | tuple[str, str]],
    font_name: str,
    color: RGBColor,
    lead_color: RGBColor | None = None,
    bullet_color: RGBColor | None = None,
    font_size: float = 15.0,
    space_after: float = 11.0,
    line_spacing: float = 1.24,
    bullet_char: str = "•  ",
):
    """Список тезисов с акцентным лидером (lead, rest) или простым текстом."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    b_col = bullet_color or color
    l_col = lead_color or color
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        if bullet_char:
            r_dot = p.add_run()
            r_dot.text = bullet_char
            r_dot.font.name = font_name
            r_dot.font.size = Pt(max(10.0, font_size - 1.5))
            r_dot.font.bold = True
            r_dot.font.color.rgb = b_col
        if isinstance(item, tuple):
            lead, rest = item
            r1 = p.add_run()
            r1.text = lead
            r1.font.name = font_name
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = l_col
            r2 = p.add_run()
            r2.text = rest
            r2.font.name = font_name
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = item
            r.font.name = font_name
            r.font.size = Pt(font_size)
            r.font.color.rgb = color
    return tb


def add_native_chart(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    chart_type: XL_CHART_TYPE,
    categories: Sequence[str],
    series_list: Sequence[tuple[str, Sequence[float]]],
    series_colors_hex: Sequence[str],
    text_color: RGBColor,
    muted_color: RGBColor,
    grid_hex: str,
    font_name: str,
    title: str | None = None,
    show_legend: bool = False,
    legend_pos: XL_LEGEND_POSITION = XL_LEGEND_POSITION.BOTTOM,
    show_data_labels: bool = True,
    label_pos: XL_LABEL_POSITION = XL_LABEL_POSITION.OUTSIDE_END,
    number_format: str = "0",
    value_min: float | None = None,
    value_max: float | None = None,
    major_unit: float | None = None,
    gap_width: int = 85,
    point_colors_hex: Sequence[str] | None = None,
):
    """
    Нативный редактируемый график PowerPoint с тихой сеткой, палитрой темы
    и едиными шрифтами/цветами подписей по стандарту pptx-скилла.
    """
    chart_data = CategoryChartData()
    chart_data.categories = list(categories)
    for s_name, s_vals in series_list:
        chart_data.add_series(s_name, tuple(s_vals))

    frame = slide.shapes.add_chart(chart_type, Inches(x), Inches(y), Inches(w), Inches(h), chart_data)
    chart = frame.chart
    chart.font.name = font_name
    chart.font.size = Pt(11.5)
    chart.font.color.rgb = muted_color

    if title:
        chart.has_title = True
        chart.chart_title.text_frame.text = title
        for p in chart.chart_title.text_frame.paragraphs:
            for r in p.runs:
                r.font.name = font_name
                r.font.size = Pt(14.0)
                r.font.bold = True
                r.font.color.rgb = text_color
    else:
        chart.has_title = False

    chart.has_legend = show_legend
    if show_legend and chart.legend is not None:
        chart.legend.position = legend_pos
        chart.legend.include_in_layout = False
        chart.legend.font.name = font_name
        chart.legend.font.size = Pt(11.0)
        chart.legend.font.color.rgb = muted_color

    plot = chart.plots[0]
    if hasattr(plot, "gap_width"):
        plot.gap_width = gap_width

    for idx, series in enumerate(plot.series):
        c_hex = series_colors_hex[idx % len(series_colors_hex)]
        if chart_type == XL_CHART_TYPE.LINE or chart_type == XL_CHART_TYPE.LINE_MARKERS:
            series.format.line.color.rgb = rgb(c_hex)
            series.format.line.width = Pt(2.75)
        else:
            series.format.fill.solid()
            series.format.fill.fore_color.rgb = rgb(c_hex)
            series.format.line.fill.background()
            if point_colors_hex and idx == 0:
                for pt_idx, point in enumerate(series.points):
                    pt_hex = point_colors_hex[pt_idx % len(point_colors_hex)]
                    point.format.fill.solid()
                    point.format.fill.fore_color.rgb = rgb(pt_hex)
                    point.format.line.fill.background()

    if show_data_labels:
        plot.has_data_labels = True
        dl = plot.data_labels
        dl.position = label_pos
        dl.number_format = number_format
        dl.font.name = font_name
        dl.font.size = Pt(11.0)
        dl.font.bold = True
        dl.font.color.rgb = text_color
    else:
        plot.has_data_labels = False

    grid_rgb = rgb(grid_hex)
    try:
        cat_axis = chart.category_axis
        cat_axis.has_major_gridlines = False
        cat_axis.has_minor_gridlines = False
        cat_axis.tick_labels.font.name = font_name
        cat_axis.tick_labels.font.size = Pt(11.0)
        cat_axis.tick_labels.font.color.rgb = muted_color
        cat_axis.format.line.color.rgb = grid_rgb
        cat_axis.format.line.width = Pt(0.75)
    except ValueError:
        pass

    try:
        val_axis = chart.value_axis
        val_axis.has_major_gridlines = True
        val_axis.has_minor_gridlines = False
        val_axis.major_gridlines.format.line.color.rgb = grid_rgb
        val_axis.major_gridlines.format.line.width = Pt(0.6)
        val_axis.format.line.fill.background()
        val_axis.tick_labels.font.name = font_name
        val_axis.tick_labels.font.size = Pt(10.5)
        val_axis.tick_labels.font.color.rgb = muted_color
        if value_min is not None:
            val_axis.minimum_scale = value_min
        if value_max is not None:
            val_axis.maximum_scale = value_max
        if major_unit is not None:
            val_axis.major_unit = major_unit
    except ValueError:
        pass

    return chart


def _set_cell_borders(
    cell,
    border_hex: str,
    width_pt: float = 0.75,
    sides: Iterable[str] = ("lnL", "lnR", "lnT", "lnB"),
) -> None:
    """Проставить тонкие границы ячейки таблицы (или только горизонтальные линии)."""
    tc_pr = cell._tc.get_or_add_tcPr()
    for side in ("lnL", "lnR", "lnT", "lnB"):
        old = tc_pr.find(qn(f"a:{side}"))
        if old is not None:
            tc_pr.remove(old)
    w_emu = int(round(width_pt * 12700))
    c_hex = normalize_hex(border_hex)
    active = set(sides)
    for side in ("lnL", "lnR", "lnT", "lnB"):
        if side in active:
            ln = parse_xml(
                f'<a:{side} xmlns:a="{A_NS}" w="{w_emu}" cap="flat" cmpd="sng" algn="ctr">'
                f'<a:solidFill><a:srgbClr val="{c_hex}"/></a:solidFill>'
                f'<a:prstDash val="solid"/>'
                f"</a:{side}>"
            )
        else:
            ln = parse_xml(f'<a:{side} xmlns:a="{A_NS}" w="0"><a:noFill/></a:{side}>')
        tc_pr.append(ln)


def add_styled_table(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    col_widths_in: Sequence[float],
    header_fill: RGBColor,
    header_text: RGBColor,
    row_fill_even: RGBColor,
    row_fill_odd: RGBColor,
    body_text: RGBColor,
    border_hex: str,
    font_name: str,
    font_size: float = 12.5,
    header_font_size: float = 12.0,
    horizontal_rules_only: bool = True,
    bold_first_col: bool = True,
    aligns: Sequence[PP_ALIGN] | None = None,
):
    """Чистая академическая таблица без дефолтной синей шапки PowerPoint."""
    n_rows = 1 + len(rows)
    n_cols = len(headers)
    shape = slide.shapes.add_table(n_rows, n_cols, Inches(x), Inches(y), Inches(w), Inches(h))
    table = shape.table
    table.first_row = False
    table.horz_banding = False
    table.vert_banding = False

    # Используем встроенный стиль PowerPoint "No Style, No Grid", чтобы убрать все дефолтные рамки
    tbl_pr = table._tbl.tblPr
    style_id = tbl_pr.find(qn("a:tableStyleId"))
    if style_id is None:
        style_id = parse_xml(f'<a:tableStyleId xmlns:a="{A_NS}">{{2D5ABB26-0587-4C30-8999-92F81FD0307C}}</a:tableStyleId>')
        tbl_pr.append(style_id)
    else:
        style_id.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"

    for c_idx, cw in enumerate(col_widths_in):
        table.columns[c_idx].width = Inches(cw)

    border_sides = ("lnT", "lnB") if horizontal_rules_only else ("lnL", "lnR", "lnT", "lnB")

    # Шапка
    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = header_fill
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.14)
        cell.margin_right = Inches(0.14)
        cell.margin_top = Inches(0.08)
        cell.margin_bottom = Inches(0.08)
        _set_cell_borders(cell, border_hex, width_pt=0.9, sides=("lnB",) if horizontal_rules_only else border_sides)
        p = cell.text_frame.paragraphs[0]
        p.alignment = aligns[c_idx] if aligns else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = font_name
        r.font.size = Pt(header_font_size)
        r.font.bold = True
        r.font.color.rgb = header_text

    # Строки данных
    for r_idx, row_vals in enumerate(rows):
        row_bg = row_fill_even if r_idx % 2 == 0 else row_fill_odd
        for c_idx, val in enumerate(row_vals):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = row_bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.14)
            cell.margin_right = Inches(0.14)
            cell.margin_top = Inches(0.07)
            cell.margin_bottom = Inches(0.07)
            _set_cell_borders(cell, border_hex, width_pt=0.6, sides=("lnB",) if horizontal_rules_only else border_sides)
            p = cell.text_frame.paragraphs[0]
            p.alignment = aligns[c_idx] if aligns else PP_ALIGN.LEFT
            p.line_spacing = 1.15
            r = p.add_run()
            r.text = str(val)
            r.font.name = font_name
            r.font.size = Pt(font_size)
            r.font.bold = bold_first_col and (c_idx == 0)
            r.font.color.rgb = body_text

    return table


def add_slide_footer(
    slide,
    page_num: int,
    font_name: str,
    text_color: RGBColor,
    footer_left: str | None = None,
    show_num: bool = True,
) -> None:
    """Скромный нижний колонтитул без тяжёлых рамок и фоновых полос."""
    if footer_left:
        add_textbox(
            slide,
            0.72,
            SLIDE_H - 0.42,
            10.2,
            0.28,
            footer_left,
            font_name=font_name,
            font_size=10.0,
            color=text_color,
            italic=True,
        )
    if show_num:
        add_textbox(
            slide,
            SLIDE_W - 1.15,
            SLIDE_H - 0.42,
            0.55,
            0.28,
            f"{page_num:02d}",
            font_name=font_name,
            font_size=10.0,
            color=text_color,
            align=PP_ALIGN.RIGHT,
        )


def set_notes(slide, text: str) -> None:
    """Записать текст выступления в заметки докладчика (notes_slide)."""
    if text:
        slide.notes_slide.notes_text_frame.text = text.strip()
