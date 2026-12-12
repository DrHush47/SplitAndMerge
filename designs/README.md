# Каталог стилей презентаций (`designs/`)

> **Как смотреть стили:** откройте этот файл (превью ниже) или перейдите в любую подпапку стиля и откройте `preview.jpg`, `slides_png/` либо готовый `showcase.pptx` в PowerPoint.
>
> **Стили — это ориентир, а не граница.** Вы не обязаны ограничиваться четырьмя готовыми пресетами: пользователь всегда может своими словами описать желаемый визуальный вид презентации (цвета, шрифты, настроение, структуру или палитру из `.agents/skills/theme-factory/`), а ведущий агент соберёт индивидуальный дизайн на базе движка [`_shared/`](_shared/).

---

## Быстрый выбор стиля

| Папка стиля | Характер и эстетика | Палитра и шрифты | Когда выбирать |
|---|---|---|---|
| [`01-museum-editorial/`](01-museum-editorial/) | **Музейно-исторический** (эталон [`истмед`](../workspace/истмед/)) | Тёплый слоновый `#F8F4EC`, полуночный `#0E1622`, сапфир `#1B3B5F`, бордо `#7D2330`, золото `#E8C68A` · `Georgia` + `Segoe UI` | История медицины и науки, биографии, гуманитарные и архивные доклады |
| [`02-clinical-academic/`](02-clinical-academic/) | **Строгий медицинский** (*NEJM × Anthropic*) | Алебастр `#F6F8FB`, белый `#FFFFFF`, оксфордский `#0F172A`, бирюзовый `#0F766E`, кобальт `#1E40AF` · `Cambria` + `Calibri` | Клинические разборы, гистология/патология, диссертации, фарм- и медконференции |
| [`03-apple-anthropic-dark/`](03-apple-anthropic-dark/) | **Apple Keynote & Anthropic Dark Bento** | Обсидиан `#0B0F17`, Bento `#131B29`, жемчужный `#F4F6FA`, Ice Cyan `#5AC8FA`, Coral `#E88D67` · `Segoe UI` | Пленарные доклады, защита грантов, биотехи, тёмнопольная/СЭМ/ТЭМ-визуализация |
| [`04-swiss-editorial-minimal/`](04-swiss-editorial-minimal/) | **Швейцарский минимализм** (*Swiss Grid*) | Чистая бумага `#FFFFFF`, туман `#F3F5F8`, уголь `#11141B`, один кобальт `#1D4ED8` · `Arial` | Лекции, методологические обзоры, строгая аналитика и доказательная медицина |

---

## Визуальная галерея

### 1. [`01-museum-editorial`](01-museum-editorial/) — Музейно-исторический
![01-museum-editorial preview](01-museum-editorial/preview.jpg)

### 2. [`02-clinical-academic`](02-clinical-academic/) — Строгий клинико-академический
![02-clinical-academic preview](02-clinical-academic/preview.jpg)

### 3. [`03-apple-anthropic-dark`](03-apple-anthropic-dark/) — Apple Keynote & Anthropic Dark Bento
![03-apple-anthropic-dark preview](03-apple-anthropic-dark/preview.jpg)

### 4. [`04-swiss-editorial-minimal`](04-swiss-editorial-minimal/) — Швейцарский минимализм
![04-swiss-editorial-minimal preview](04-swiss-editorial-minimal/preview.jpg)

---

## Что внутри каждой папки стиля

Каждая папка полностью самодостаточна и объединяет инструментарий, тему и готовые примеры:
- `README.md` — паспорт стиля (цвета, шрифты, сценарии применения, архетипы слайдов).
- `theme.py` — `ThemeSpec` для вшивания в `ppt/theme/theme1.xml` (12 слотов `clrScheme` + `fontScheme`) и словарь `PALETTE`.
- `kit.py` — готовые функции макетов, которые можно импортировать в рабочий скрипт `workspace/<тема>/скрипты/build_presentation.py`.
- `build_showcase.py` — генератор эталонной презентации с проверкой через `.agents/skills/pptx/scripts/office/validate.py` и экспортом PNG.
- `showcase.pptx` — готовый файл для просмотра в PowerPoint (при открытии в PowerPoint палитра и шрифты уже вшиты в Тему документа).
- `slides_png/` и `preview.jpg` — полноразмерные рендеры 1920×1080 PNG и сводный контакт-лист.
- `assets/` — подлинные изображения высокого разрешения (≥ 1080p) из открытых научных и музейных архивов.

## Как использовать в новой задаче (или с нуля по описанию пользователя)

1. Выберите папку стиля (или сформулируйте собственный образ презентации + при желании палитру из `.agents/skills/theme-factory/themes/`).
2. В рабочем скрипте `workspace/<тема>/скрипты/build_presentation.py` импортируйте ядро [`designs/_shared/`](_shared/) и нужный стиль (`theme.py` / `kit.py`), либо переопределите цвета и шрифты под индивидуальный запрос.
3. После сборки прогоните `audit_pptx()` (OOXML-валидация скилла `pptx`) и `export_pptx_to_png()` для визуальной проверки каждого слайда.

## Пересборка всех showcase-презентаций

```powershell
foreach ($s in @("01-museum-editorial", "02-clinical-academic", "03-apple-anthropic-dark", "04-swiss-editorial-minimal")) {
    .venv\Scripts\python.exe "designs\$s\build_showcase.py"
}
```
