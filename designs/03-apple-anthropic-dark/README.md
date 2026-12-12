# 03-apple-anthropic-dark — Apple Keynote & Anthropic Dark Bento

![Превью стиля 03-apple-anthropic-dark](preview.jpg)

> **Эстетика:** высококонтрастная тёмная презентация уровня Apple Keynote и технологических докладов Anthropic — крупные числовые якоря, Bento-модули `#131B29` на обсидиановом фоне `#0B0F17`, электронная и поляризационная микроскопия.

## Визуальная палитра и типографика

| Элемент | Значение | Hex / Гарнитура |
|---|---|---|
| Основной фон | Глубокий обсидиан | `#0B0F17` |
| Bento-карточки (1 / 2 уровень) | Графитовые поверхности | `#131B29` / `#1A2436` |
| Контур модулей и сетка | Приглушённый сине-серый | `#26334A` |
| Основной текст | Жемчужный белый | `#F4F6FA` |
| Вторичный текст | Холодное серебро | `#A5B4C9` |
| Акцент 1 (данные / оптика) | Apple Ice Cyan | `#5AC8FA` |
| Акцент 2 (ключевые метрики) | Anthropic Warm Coral | `#E88D67` |
| Акценты 3 / 4 | Emerald / Violet | `#34D399` / `#A78BFA` |
| Шрифты | Display + Body | `Segoe UI` |

*(В `ThemeSpec` включён `invert_bg_map=True`: `clrMap` на `slideMaster` корректно связывает тёмный фон с `dk1` и светлый текст с `lt1` в PowerPoint.)*

## Архетипы слайдов в `showcase.pptx`

1. **Obsidian Keynote Cover:** скан СЭМ форменных элементов крови (NIH / Public Domain) с плавным косинусным переходом в обсидиан.
2. **Asymmetric Bento Grid 1 + 4:** крупная левая карточка (`67 нм` D-период коллагена) + сетка 2×2 справа.
3. **Polarized Light Split:** скруглённый шлиф губчатой кости в поляризованном свете и 3 тёмные карточки-инсайта с цветными пилюлями.
4. **Dark-Mode Native Chart:** два числовых KPI-блока слева и нативный горизонтальный бар-чарт PowerPoint на тёмной Bento-подложке справа.
5. **Широкоформатная ТЭМ-полоса + 4 этапа конвейера:** ТЭМ коллагеновых фибрилл (`200 нм`) над четырьмя равными шагами протокола.
6. **Keynote Closing:** крупный тезис `48 pt` и три нижние якорные карточки.

## Состав папки

- [`theme.py`](theme.py), [`kit.py`](kit.py), [`build_showcase.py`](build_showcase.py), [`showcase.pptx`](showcase.pptx), [`slides_png/`](slides_png/), [`preview.jpg`](preview.jpg).
- [`assets/`](assets/) — подлинные изображения Public Domain / Wikimedia Commons (`sem_blood_cells.jpg`, `spongy_bone_polarized.jpg`, `collagen_tem.jpg`).

## Как пересобрать

```bash
.venv/Scripts/python.exe designs/03-apple-anthropic-dark/build_showcase.py
```
