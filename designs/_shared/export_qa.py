"""Экспорт 1080p PNG через PowerPoint COM, контакт-лист preview.jpg и программный QA-аудит."""

from __future__ import annotations

import io
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation

REPO_ROOT = Path(__file__).resolve().parents[2]
VALIDATE_SCRIPT = REPO_ROOT / ".agents" / "skills" / "pptx" / "scripts" / "office" / "validate.py"
SLIDE_TEXT_SCRIPT = REPO_ROOT / ".agents" / "skills" / "pptx" / "scripts" / "slide_text.py"

_PLACEHOLDER_RE = re.compile(r"\b(?:lorem|ipsum|TODO|xxx{1,})\b|\[insert", re.IGNORECASE)


def export_pptx_to_png(
    pptx_path: str | os.PathLike,
    out_dir: str | os.PathLike,
    width: int = 1920,
    height: int = 1080,
) -> list[Path]:
    """
    Экспортировать все слайды .pptx в PNG заданного разрешения через установленный PowerPoint COM.
    Использует WithWindow = msoTrue для предотвращения ошибки 0x80004004 E_ABORT.
    """
    src = Path(pptx_path).resolve()
    dst_dir = Path(out_dir).resolve()
    if not src.is_file():
        raise FileNotFoundError(f"PPTX не найден: {src}")
    dst_dir.mkdir(parents=True, exist_ok=True)
    for old in dst_dir.glob("slide_*.png"):
        old.unlink()

    ps_src = str(src).replace("'", "''")
    ps_dst = str(dst_dir).replace("'", "''")
    ps_code = f"""$ErrorActionPreference = "Stop"
$ppt = New-Object -ComObject PowerPoint.Application
try {{
    $pres = $ppt.Presentations.Open('{ps_src}', [Microsoft.Office.Core.MsoTriState]::msoTrue, [Microsoft.Office.Core.MsoTriState]::msoFalse, [Microsoft.Office.Core.MsoTriState]::msoTrue)
    $index = 1
    foreach ($slide in $pres.Slides) {{
        $pngPath = Join-Path '{ps_dst}' ("slide_{{0:D2}}.png" -f $index)
        $slide.Export($pngPath, "PNG", {int(width)}, {int(height)})
        $index++
    }}
    $pres.Close()
}}
finally {{
    $ppt.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
    Start-Sleep -Milliseconds 800
}}
"""
    with tempfile.NamedTemporaryFile("w", suffix=".ps1", encoding="utf-8-sig", delete=False) as tf:
        tf.write(ps_code)
        ps_path = tf.name

    try:
        res = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps_path],
            capture_output=True,
            text=True,
            timeout=90,
            check=False,
        )
        if res.returncode != 0:
            raise RuntimeError(f"PowerPoint COM export failed (rc={res.returncode}): {res.stderr.strip()}")
    finally:
        if os.path.exists(ps_path):
            os.remove(ps_path)

    exported = sorted(dst_dir.glob("slide_*.png"))
    if not exported:
        raise RuntimeError(f"Экспорт завершился без PNG в {dst_dir}")
    return exported


def build_preview_sheet(
    png_paths: list[str | os.PathLike],
    out_path: str | os.PathLike,
    cols: int = 3,
    bg_rgb: tuple[int, int, int] = (241, 245, 249),
    border_rgb: tuple[int, int, int] = (203, 213, 225),
    label_rgb: tuple[int, int, int] = (71, 85, 105),
    thumb_w: int = 640,
    thumb_h: int = 360,
    pad: int = 28,
) -> Path:
    """Собрать единый контакт-лист preview.jpg для быстрого визуального просмотра всех слайдов стиля."""
    paths = [Path(p) for p in png_paths]
    if not paths:
        raise ValueError("Список PNG для preview.jpg пуст")
    rows = math.ceil(len(paths) / cols)
    label_h = 26
    canvas_w = pad + cols * (thumb_w + pad)
    canvas_h = pad + rows * (thumb_h + label_h + pad)
    sheet = Image.new("RGB", (canvas_w, canvas_h), bg_rgb)
    draw = ImageDraw.Draw(sheet)

    try:
        font = ImageFont.truetype("segoeui.ttf", 15)
    except OSError:
        font = ImageFont.load_default()

    for idx, p in enumerate(paths):
        r = idx // cols
        c = idx % cols
        x0 = pad + c * (thumb_w + pad)
        y0 = pad + r * (thumb_h + label_h + pad)
        with Image.open(p) as im:
            thumb = im.convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (x0, y0))
        draw.rectangle([x0 - 1, y0 - 1, x0 + thumb_w, y0 + thumb_h], outline=border_rgb, width=1)
        draw.text((x0, y0 + thumb_h + 5), f"Слайд {idx + 1:02d}", fill=label_rgb, font=font)

    out_p = Path(out_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_p, "JPEG", quality=92, optimize=True)
    return out_p


def audit_pptx(
    pptx_path: str | os.PathLike,
    check_notes: bool = True,
    min_font_pt: float = 9.5,
    max_ar_err_pct: float = 1.5,
) -> dict:
    """
    Программный Quality Gate:
    1) Валидация OOXML XSD / relationships через .agents/skills/pptx/scripts/office/validate.py.
    2) Проверка размеров 16:9, AR_err картинок, диапазона шрифтов, заметок докладчика и заглушек.
    """
    src = Path(pptx_path).resolve()
    if not src.is_file():
        raise FileNotFoundError(f"PPTX не найден: {src}")

    validate_ok = True
    validate_output = ""
    if VALIDATE_SCRIPT.is_file():
        proc = subprocess.run(
            [sys.executable, str(VALIDATE_SCRIPT), str(src)],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        validate_ok = proc.returncode == 0
        validate_output = (proc.stdout + "\n" + proc.stderr).strip()

    prs = Presentation(str(src))
    issues: list[str] = []
    if abs(prs.slide_width.inches - 13.333) > 0.02 or abs(prs.slide_height.inches - 7.500) > 0.02:
        issues.append(f"Неверный размер слайда: {prs.slide_width.inches:.3f}x{prs.slide_height.inches:.3f} in")

    slides_summary = []
    for idx, slide in enumerate(prs.slides, 1):
        min_fs = 999.0
        max_fs = 0.0
        pic_count = 0
        max_err = 0.0
        slide_texts = []
        for sh in slide.shapes:
            if sh.shape_type == 13:  # PICTURE
                pic_count += 1
                with Image.open(io.BytesIO(sh.image.blob)) as im:
                    iw, ih = im.size
                disp_ar = sh.width.inches / sh.height.inches
                nat_ar = iw / ih
                err_pct = abs(disp_ar - nat_ar) / nat_ar * 100.0
                max_err = max(max_err, err_pct)
                if err_pct > max_ar_err_pct:
                    issues.append(f"Слайд {idx}: искажение пропорций картинки AR_err={err_pct:.2f}% > {max_ar_err_pct}%")
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    txt = p.text.strip()
                    if txt:
                        slide_texts.append(txt)
                        if _PLACEHOLDER_RE.search(txt):
                            issues.append(f"Слайд {idx}: найден текст-заглушка: {txt[:60]!r}")
                    for r in p.runs:
                        if r.font.size:
                            pt = r.font.size.pt
                            min_fs = min(min_fs, pt)
                            max_fs = max(max_fs, pt)
        if min_fs < 999.0 and min_fs < min_font_pt:
            issues.append(f"Слайд {idx}: слишком мелкий шрифт {min_fs:.1f} pt < {min_font_pt} pt")
        notes_len = len((slide.notes_slide.notes_text_frame.text or "").strip())
        if check_notes and notes_len == 0:
            issues.append(f"Слайд {idx}: пустые speaker notes (notes_slide)")
        slides_summary.append(
            {
                "slide": idx,
                "pics": pic_count,
                "max_ar_err_pct": round(max_err, 3),
                "min_pt": None if min_fs == 999.0 else round(min_fs, 1),
                "max_pt": None if max_fs == 0.0 else round(max_fs, 1),
                "notes_chars": notes_len,
                "lead": slide_texts[0][:60] if slide_texts else "",
            }
        )

    return {
        "path": str(src),
        "validate_ok": validate_ok,
        "validate_output": validate_output,
        "slide_count": len(prs.slides),
        "issues": issues,
        "passed": validate_ok and len(issues) == 0,
        "slides": slides_summary,
    }
