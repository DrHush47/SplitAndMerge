"""Обработка и бездеформационная вставка подлинных изображений в .pptx."""

from __future__ import annotations

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Inches


def prep_cover(
    src_path: str | os.PathLike,
    out_path: str | os.PathLike,
    target_w_in: float,
    target_h_in: float,
    focal_x: float = 0.5,
    focal_y: float = 0.5,
    trim: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0),
    dpi: int = 160,
    scrim: tuple[str, int] | None = None,
    scrim_rgb: tuple[int, int, int] = (12, 20, 32),
    quality: int = 93,
) -> str:
    """
    Умный cover-кроп с фокусом (focal_x, focal_y) под заданный контейнер в дюймах
    и опциональным градиентным scrim ('left', 'right', 'bottom', 'top').
    """
    out_str = str(out_path)
    Path(out_str).parent.mkdir(parents=True, exist_ok=True)
    tw = max(1, int(round(target_w_in * dpi)))
    th = max(1, int(round(target_h_in * dpi)))
    scale_floor = max(1.0, 400.0 / tw, 300.0 / th)
    if scale_floor > 1.0:
        tw = int(round(tw * scale_floor))
        th = int(round(th * scale_floor))

    with Image.open(src_path) as im:
        im = im.convert("RGB")
        w, h = im.size
        tl, tt, tr, tb = trim
        if any(trim):
            im = im.crop((int(w * tl), int(h * tt), int(w * (1 - tr)), int(h * (1 - tb))))
            w, h = im.size

        target_ar = tw / th
        src_ar = w / h
        if src_ar > target_ar:
            new_w = max(1, int(round(h * target_ar)))
            cx = int(round(w * focal_x))
            x0 = max(0, min(w - new_w, cx - new_w // 2))
            im = im.crop((x0, 0, x0 + new_w, h))
        else:
            new_h = max(1, int(round(w / target_ar)))
            cy = int(round(h * focal_y))
            y0 = max(0, min(h - new_h, cy - new_h // 2))
            im = im.crop((0, y0, w, y0 + new_h))

        im = im.resize((tw, th), Image.Resampling.LANCZOS)

        if scrim:
            mode, max_a = scrim
            im = im.convert("RGBA")
            overlay = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)
            r, g, b = scrim_rgb
            if mode == "left":
                for x in range(tw):
                    t = x / tw
                    if t < 0.42:
                        a = int(max_a)
                    elif t < 0.78:
                        frac = (t - 0.42) / 0.36
                        a = int(max_a * ((1 - frac) ** 1.35) + 22 * frac)
                    else:
                        a = 22
                    draw.line([(x, 0), (x, th)], fill=(r, g, b, a))
            elif mode == "right":
                for x in range(tw):
                    t = 1.0 - (x / tw)
                    if t < 0.42:
                        a = int(max_a)
                    elif t < 0.78:
                        frac = (t - 0.42) / 0.36
                        a = int(max_a * ((1 - frac) ** 1.35) + 22 * frac)
                    else:
                        a = 22
                    draw.line([(x, 0), (x, th)], fill=(r, g, b, a))
            elif mode == "bottom":
                for y in range(th):
                    t = 1.0 - (y / th)
                    if t < 0.38:
                        a = int(max_a)
                    elif t < 0.75:
                        frac = (t - 0.38) / 0.37
                        a = int(max_a * ((1 - frac) ** 1.35) + 18 * frac)
                    else:
                        a = 18
                    draw.line([(0, y), (tw, y)], fill=(r, g, b, a))
            elif mode == "top":
                for y in range(th):
                    t = y / th
                    if t < 0.38:
                        a = int(max_a)
                    elif t < 0.75:
                        frac = (t - 0.38) / 0.37
                        a = int(max_a * ((1 - frac) ** 1.35) + 18 * frac)
                    else:
                        a = 18
                    draw.line([(0, y), (tw, y)], fill=(r, g, b, a))
            im = Image.alpha_composite(im, overlay).convert("RGB")

        im.save(out_str, "JPEG", quality=quality, optimize=True)
    return out_str


def prep_side_hero(
    src_path: str | os.PathLike,
    out_path: str | os.PathLike,
    crop_box_frac: tuple[float, float, float, float] = (0.0, 0.0, 1.0, 1.0),
    solid_until_px: int = 960,
    fade_width_px: int = 440,
    min_alpha: int = 24,
    shift_right_px: int = 0,
    bg_rgb: tuple[int, int, int] = (14, 22, 34),
    side: str = "right",
    tw: int = 2133,
    th: int = 1200,
    quality: int = 94,
) -> str:
    """
    Бесшовная hero-композиция 16:9: изображение плавно растворяется
    в сплошной фон по косинусоидальной S-кривой без стыков.
    """
    out_str = str(out_path)
    Path(out_str).parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src_path) as im:
        im = im.convert("RGB")
        w, h = im.size
        l, t, r, b = crop_box_frac
        im = im.crop((int(w * l), int(h * t), int(w * r), int(h * b)))
        nw = max(1, int(round(im.width * (th / im.height))))
        im = im.resize((nw, th), Image.Resampling.LANCZOS)

    canvas = Image.new("RGB", (tw, th), bg_rgb)
    if side == "right":
        paste_x = tw - nw + shift_right_px
        canvas.paste(im, (paste_x, 0))
        fade_start = max(solid_until_px, paste_x + 30)
        fade_end = min(tw, fade_start + fade_width_px)
    else:
        paste_x = -shift_right_px
        canvas.paste(im, (paste_x, 0))
        img_right = paste_x + nw
        fade_start = max(0, min(tw - solid_until_px, img_right - 30) - fade_width_px)
        fade_end = min(tw - solid_until_px, img_right - 30)

    c_rgba = canvas.convert("RGBA")
    ov = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    r_bg, g_bg, b_bg = bg_rgb
    for x in range(tw):
        if side == "right":
            if x <= fade_start:
                a = 255
            elif x < fade_end:
                frac = (x - fade_start) / float(max(1, fade_end - fade_start))
                smooth = 0.5 * (1 + math.cos(math.pi * frac))
                a = int(round(min_alpha + (255 - min_alpha) * smooth))
            else:
                a = min_alpha
        else:
            if x >= fade_end:
                a = 255
            elif x > fade_start:
                frac = (fade_end - x) / float(max(1, fade_end - fade_start))
                smooth = 0.5 * (1 + math.cos(math.pi * frac))
                a = int(round(min_alpha + (255 - min_alpha) * smooth))
            else:
                a = min_alpha
        dr.line([(x, 0), (x, th)], fill=(r_bg, g_bg, b_bg, a))

    Image.alpha_composite(c_rgba, ov).convert("RGB").save(out_str, "JPEG", quality=quality, optimize=True)
    return out_str


def prep_clean_trim(
    src_path: str | os.PathLike,
    out_path: str | os.PathLike,
    trim: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0),
    max_dim: int = 2000,
    quality: int = 93,
) -> str:
    """Обрезка технических полей документа/атласа без деформации пропорций."""
    out_str = str(out_path)
    Path(out_str).parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src_path) as im:
        im = im.convert("RGB")
        w, h = im.size
        tl, tt, tr, tb = trim
        if any(trim):
            im = im.crop((int(w * tl), int(h * tt), int(w * (1 - tr)), int(h * (1 - tb))))
        im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
        im.save(out_str, "JPEG", quality=quality, optimize=True)
    return out_str


def add_fitted_picture(slide, image_path: str | os.PathLike, box_left: float, box_top: float,
                       box_width: float, box_height: float):
    """
    Канонический алгоритм fit_in_box (координаты в дюймах):
    вписывает изображение в контейнер без искажения Aspect Ratio и центрирует его.
    """
    with Image.open(image_path) as img:
        orig_w, orig_h = img.size
    aspect_img = orig_w / orig_h
    aspect_box = box_width / box_height
    if aspect_img > aspect_box:
        final_w = box_width
        final_h = box_width / aspect_img
        ox = 0.0
        oy = (box_height - final_h) / 2.0
    else:
        final_h = box_height
        final_w = box_height * aspect_img
        oy = 0.0
        ox = (box_width - final_w) / 2.0
    return slide.shapes.add_picture(
        str(image_path),
        Inches(box_left + ox),
        Inches(box_top + oy),
        width=Inches(final_w),
        height=Inches(final_h),
    )


def add_rounded_picture(
    slide,
    image_path: str | os.PathLike,
    x: float,
    y: float,
    w: float,
    h: float,
    radius_val: int = 4500,
):
    """
    Вставить изображение (предварительно подготовленное через prep_cover под w × h)
    с нативным скруглением углов OOXML (roundRect) без рамки-карточки.
    """
    pic = slide.shapes.add_picture(str(image_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    sp_pr = pic._element.spPr
    prst = sp_pr.find(qn("a:prstGeom"))
    if prst is not None:
        prst.set("prst", "roundRect")
        av_lst = prst.find(qn("a:avLst"))
        if av_lst is None:
            av_lst = parse_xml('<a:avLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>')
            prst.append(av_lst)
        for child in list(av_lst):
            av_lst.remove(child)
        av_lst.append(
            parse_xml(
                f'<a:gd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="adj" fmla="val {int(radius_val)}"/>'
            )
        )
    return pic
