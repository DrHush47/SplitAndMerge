"""Нативная полупрозрачная панель PowerPoint. Координаты в дюймах."""
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt


def _gradient(stops, angle):
    points = "".join(
        f'<a:gs pos="{position * 1000}"><a:srgbClr val="{color}">'
        f'<a:alpha val="{opacity * 1000}"/></a:srgbClr></a:gs>'
        for position, color, opacity in stops
    )
    return parse_xml(
        f'<a:gradFill {nsdecls("a")} rotWithShape="1"><a:gsLst>{points}</a:gsLst>'
        f'<a:lin ang="{angle * 60000}" scaled="1"/></a:gradFill>'
    )


def add_glass_panel(slide, x, y, w, h, *, dense=False, radius=0.32):
    """Создаёт редактируемую подложку. Добавляйте текст после неё."""
    panel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, *map(Inches, (x, y, w, h)))
    panel.name = f"Стекло {panel.shape_id}"
    panel.adjustments[0] = min(0.5, radius / min(w, h))
    panel.shadow.inherit = False
    panel.fill.solid()
    panel.line.fill.solid()
    panel.line.width = Pt(1.1)
    props = panel._element.spPr
    strength = 16 if dense else 0
    props.replace(props.solidFill, _gradient([
        (0, "7E889A", 48 + strength), (12, "272B38", 65 + strength),
        (48, "0C0E16", 77 + strength), (88, "121521", 65 + strength),
        (100, "576174", 50 + strength)], 62))
    line = props.ln
    line.replace(line.solidFill, _gradient([
        (0, "FFFFFF", 99), (16, "E6F8FF", 42), (35, "B6D7F0", 10),
        (58, "FFFFFF", 15), (83, "DBEBFF", 57), (100, "FFFFFF", 92)], 52))
    effects = props.find('{http://schemas.openxmlformats.org/drawingml/2006/main}effectLst')
    effects.append(parse_xml(
        f'<a:outerShdw {nsdecls("a")} blurRad="228600" dist="76200" dir="5400000" rotWithShape="0">'
        '<a:srgbClr val="000000"><a:alpha val="36000"/></a:srgbClr></a:outerShdw>'))
    return panel
