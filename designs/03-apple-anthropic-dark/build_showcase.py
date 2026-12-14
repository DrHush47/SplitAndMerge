"""Демонстрация Apple × Anthropic Dark. Запуск из корня репозитория."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")

from PIL import Image
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK
from pptx.enum.text import MSO_AUTO_SIZE
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from importlib import import_module
from designs._shared.layout import set_slide_bg, set_notes
from designs._shared.media import prep_cover, prep_side_hero, add_rounded_picture
from designs._shared.export_qa import audit_pptx, build_preview_sheet

kit = import_module("designs.03-apple-anthropic-dark.kit")
P = kit.PALETTE
FILES = [HERE / "assets" / f"{name}.jpg" for name in
         ("sem_blood_cells", "spongy_bone_polarized", "collagen_tem")]
NAMES = ["Клетки крови", "Губчатая кость", "Коллаген"]
OUT = HERE / "showcase.pptx"


def text(s, x, y, w, h, value, size, color="text", face="Segoe UI", bold=False, italic=False):
    f = s.shapes.add_textbox(*map(Inches, (x, y, w, h))).text_frame
    f.auto_size = MSO_AUTO_SIZE.NONE
    f.word_wrap = True
    f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0
    f.text = value
    for p in f.paragraphs:
        p.line_spacing = 1.0
        p.space_after = Pt(0)
        a = p.font
        a.name, a.size, a.bold, a.italic = face, Pt(size), bold, italic
        a.color.rgb = P[color]


def heading(s, number, label, title):
    text(s, .65, .43, 11, .32, f"0{number}    /    {label.upper()}", 12, "coral", bold=True)
    text(s, .62, .99, 12.1, .88, title, 36, face="Georgia")


def chart(s, values):
    data = CategoryChartData()
    data.categories = NAMES
    data.add_series("Высота в пикселях", values)
    ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(5.35), Inches(2.64),
                            Inches(7.18), Inches(3.36), data).chart
    ch.has_title = ch.has_legend = False
    ch.value_axis.visible = False
    ch.value_axis.maximum_scale = max(values) * 1.26
    ch.value_axis.has_major_gridlines = False
    ax = ch.category_axis
    ax.format.line.fill.background()
    ax.major_tick_mark = XL_TICK_MARK.NONE
    ax.reverse_order = True
    pl = ch.plots[0]
    pl.gap_width = 95
    pl.has_data_labels = True
    pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    for f in (ax.tick_labels.font, pl.data_labels.font):
        f.name, f.size, f.color.rgb = "Segoe UI", Pt(15), P["text"]
    for i, point in enumerate(ch.series[0].points):
        point.format.fill.solid()
        point.format.fill.fore_color.rgb = P["coral" if values[i] == max(values) else "cyan"]


def build_showcase():
    deck, blank = kit.create_deck()
    def page(note):
        s = deck.slides.add_slide(blank)
        set_slide_bg(s, P["bg"])
        set_notes(s, note)
        return s

    with TemporaryDirectory() as temp:
        def photo(s, i, x, y, w, h, rounded=4800):
            path = prep_cover(FILES[i], Path(temp) / f"{len(deck.slides)}-{i}.jpg", w, h)
            return add_rounded_picture(s, path, x, y, w, h, radius_val=rounded)

        def hero(s, i, start):
            path = prep_side_hero(FILES[i], Path(temp) / f"hero{i}.jpg",
                                  solid_until_px=start, fade_width_px=650,
                                  min_alpha=0, bg_rgb=(12, 13, 17))
            s.shapes.add_picture(path, 0, 0, Inches(13.333), Inches(7.5))

        s = page("В этом атласе три микрофотографии. Сначала сравним их композицию, затем посмотрим, как выбрать кадр и сохранить детали.")
        hero(s, 0, 490)
        text(s, .72, .63, 7, .4, "ВИЗУАЛЬНЫЙ АТЛАС     /     01", 12, "coral", bold=True)
        text(s, .66, 2.1, 8, 1.25, "Мир под", 68, face="Georgia")
        text(s, .63, 3.21, 9, 1.35, "микроскопом", 65, "coral", "Georgia", italic=True)
        text(s, .73, 5.35, 6.1, 1, "Как показать форму, цвет и фактуру\nна научных снимках", 20, "silver")
        kit.add_glass_panel(s, 8.88, 5.68, 3.93, 1.28, dense=True)
        text(s, 9.19, 5.89, 3.4, .4, NAMES[0], 18, bold=True)
        text(s, 9.19, 6.37, 3.45, .37, "Электронная микроскопия", 13, "silver")

        s = page("Для сравнения используем один и тот же набор снимков. Отдельные формы видны на первом кадре, цветовые границы на втором, повторяющиеся линии на третьем.")
        heading(s, 2, "Коллекция", "Три способа увидеть структуру")
        for i, (x, y, w, h, label) in enumerate([
            (.62, 2.04, 6.45, 4.9, "Форма"), (7.30, 2.04, 5.4, 2.34, "Цвет"),
            (7.30, 4.6, 5.4, 2.34, "Ритм")]):
            photo(s, i, x, y, w, h, 4900 if not i else 9000)
            kit.add_glass_panel(s, x+.21, y+h-.90, 3.92, .69, dense=True)
            text(s, x+.46, y+h-.72, 3.57, .42, f"{label}   /   {NAMES[i]}", 15, bold=True)

        s = page("На примере шлифа губчатой кости в поляризованном свете видно, как цветовые границы помогают проследить контур. При кадрировании важно оставить часть соседних структур.")
        photo(s, 1, 6.97, .38, 5.98, 6.74)
        text(s, .67, .66, 6, .4, "03    /    ПОЛЯРИЗОВАННЫЙ СВЕТ", 12, "coral", bold=True)
        text(s, .63, 1.77, 6.19, 2, "Цвет ведёт взгляд\nвдоль контура", 38, face="Georgia")
        text(s, .68, 4.05, 5.58, 1.75, "На шлифе губчатой кости яркие участки соседствуют с тёмными. Эта граница помогает различить отдельные структуры.", 19, "silver")
        text(s, .68, 6.42, 5.8, .52, "Фрагмент микрофотографии", 15, "cyan")

        s = page("Диаграмма построена по высоте трёх исходных файлов в пикселях. Это размер изображения, по нему нельзя судить о физических размерах объектов.")
        heading(s, 4, "Исходные файлы", "Какой снимок даёт запас для обрезки?")
        heights = []
        for path in FILES:
            with Image.open(path) as im:
                heights.append(im.height)
        text(s, .6, 2.51, 4.62, 1.32, str(max(heights)), 70, "coral", "Georgia")
        text(s, .68, 3.94, 4.53, .84, "пикселей по высоте", 20, bold=True)
        text(s, .68, 4.93, 4.32, 1.61, "У снимка клеток крови после обрезки на 920 пикселей по высоте останется 1080.", 17, "silver")
        chart(s, heights)
        text(s, 5.5, 6.4, 7, .42, "Высота исходных изображений в пикселях", 14, "silver")

        s = page("Снимок коллагена позволяет проследить направление волокон. При подготовке иллюстрации сохраняйте пропорции и сверяйте готовый фрагмент с оригиналом.")
        heading(s, 5, "Подготовка иллюстрации", "Как сохранить фактуру волокон")
        photo(s, 2, .63, 2, 12.07, 2.65, 6500)
        for i, (label, body) in enumerate([
            ("Выбрать участок", "Найдите фрагмент, на котором видны соседние волокна."),
            ("Задать пропорции", "Обрежьте края под формат слайда, сохранив форму волокон."),
            ("Сверить с оригиналом", "Проверьте направление линий и различимость мелких деталей.")]):
            x = .65 + 4.15*i
            text(s, x, 5.16, 3.9, .51, label, 19, "coral", bold=True)
            text(s, x, 5.89, 3.76, 1.26, body, 15.5, "silver")

        s = page("Выбор фрагмента зависит от вопроса доклада. Сначала сформулируйте, какую деталь аудитория должна увидеть, и только затем выберите масштаб.")
        hero(s, 1, 40)
        kit.add_glass_panel(s, .6, .75, 8.63, 6, dense=False, radius=.52)
        text(s, 1.15, 1.39, 7.7, .39, "06    /    ВЫВОД", 12, "coral", bold=True)
        text(s, 1.1, 2.32, 7.89, 2.65, "Что зритель должен\nувидеть первым?", 45, face="Georgia")
        text(s, 1.16, 5.08, 7.29, 1.3, "Выберите одну деталь и оставьте вокруг неё достаточно места, чтобы понять её форму.", 19, "text")
        deck.save(OUT)
    return OUT


def main():
    path = build_showcase()
    report = audit_pptx(path)
    if not report["passed"]:
        raise RuntimeError((report["issues"], report["validate_output"]))
    # Закрываем только собственную презентацию, сохраняя открытые окна пользователя.
    from win32com.client import Dispatch
    folder = HERE / "slides_png"
    folder.mkdir(exist_ok=True)
    pres = Dispatch("PowerPoint.Application").Presentations.Open(str(path), True, False, False)
    images = []
    try:
        for i, slide in enumerate(pres.Slides, 1):
            images.append(folder / f"slide_{i:02d}.png")
            slide.Export(str(images[-1]), "PNG", 1920, 1080)
    finally:
        pres.Close()
    build_preview_sheet(images, HERE / "preview.jpg", cols=2, bg_rgb=(12, 13, 17),
                        border_rgb=(56, 61, 70), label_rgb=(198, 202, 210))
    print("OK", path, flush=True)


if __name__ == "__main__":
    main()
