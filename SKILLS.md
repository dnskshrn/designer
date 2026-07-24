# Скиллы и правила агента (Anver / Designer)

Каталог всего, что зафиксировали в этом проекте для Cursor-агента: скиллы (`.cursor/skills/`) и правила (`.cursor/rules/`).

Связанные документы: [`PROJECT.md`](./PROJECT.md), [`Designer-project.md`](./Designer-project.md).

---

## Скиллы

### 1. `figma-icon-cutout-recolor`

| | |
|---|---|
| Путь | [`.cursor/skills/figma-icon-cutout-recolor/SKILL.md`](./.cursor/skills/figma-icon-cutout-recolor/SKILL.md) |
| Скрипт | [`.cursor/skills/figma-icon-cutout-recolor/scripts/cutout.py`](./.cursor/skills/figma-icon-cutout-recolor/scripts/cutout.py) |
| Назначение | Вырез белого фона у чёрных иконок/лого, инверсия / перекраска, вставка в Figma |

**Когда включать:** вырезание фона, «сделай белым», recolor, cutout, mask, scalable logo.

**Дефолт deliverable (LOCKED):** bake плоский цветной PNG → один `RECTANGLE` с `IMAGE` fill. Не оставлять ALPHA-mask frame как финальный лого в макете.

**Пайплайн коротко:**
1. `cutout.py` (или Pillow threshold) — белый → transparent, чёрное → opaque.
2. Bake цвета локально (белый / lime / brand), сохранить alpha.
3. `upload_assets` → один IMAGE-rect в Figma.
4. ALPHA-mask — только если нужна live-перекраска; рядом всё равно класть flat bake.

**Не делать:** ручной SVG path, `upload_assets` для SVG, трассировку только ради смены цвета.

---

## Правила (Cursor Rules)

Правила подключаются по типу задачи (см. `description` / globs в frontmatter). Не всегда `alwaysApply`.

### 2. `figma-design`

| | |
|---|---|
| Путь | [`.cursor/rules/figma-design.mdc`](./.cursor/rules/figma-design.mdc) |
| Назначение | Базовые правила макета в Figma |

**Ключевые нормы:**
- Не создавать текстовые лейблы над фреймами — достаточно имён слоёв.
- Иконки: Magnific AI (PNG) или открытые паки (Simple Icons, Lucide, Phosphor, Heroicons) через `createNodeFromSvg`.
- Перекраска B&W → скилл `figma-icon-cutout-recolor`.
- Запрет ручной отрисовки SVG path / самописных shape «под иконку».
- `upload_assets` — только растр; SVG — только через `createNodeFromSvg`.

---

### 3. `figma-telegram-send`

| | |
|---|---|
| Путь | [`.cursor/rules/figma-telegram-send.mdc`](./.cursor/rules/figma-telegram-send.mdc) |
| Назначение | Экспорт Figma → Telegram |

**Ключевые нормы:**
- Дефолт всегда **JPG**.
- Другой формат — только по явной просьбе.
- «Без сжатия» = `as_document: true`, формат при этом всё равно JPG.

---

### 4. `cbl-photo-concept`

| | |
|---|---|
| Путь | [`.cursor/rules/cbl-photo-concept.mdc`](./.cursor/rules/cbl-photo-concept.mdc) |
| Назначение | Locked фотостиль CBL Landing |

**Стиль:** orange chiaroscuro / documentary 16:9 — чёрный зал + брендовый оранжевый свет, 35mm film, candid esports / LAN.

**Обязательно:** CS2 на мониторах, dark casual, European appearance, motion blur, orange rim/flare.

**Не делать:** iPhone Stories look, джерси, RGB-неон, светлая арена, пустые экраны.

**Опорные типы:** Victory leap, Overhead arena, (опц.) Macro hands.

---

### 5. `mockups-ai-reference`

| | |
|---|---|
| Путь | [`.cursor/rules/mockups-ai-reference.mdc`](./.cursor/rules/mockups-ai-reference.mdc) |
| Назначение | Фотомокапы готового фрейма в сцене |

**Правило:** никогда не собирать мокап вручную (PIL, Figma-оверлеи, «перерисовать»).

**Как:** экспорт фрейма → image reference в нейросеть (Nano Banana и т.п.) → короткий промпт про постановку и реалистичный масштаб, **без** описания дизайна с референса.

Лицо/оборот: один промпт, разные референсы.

---

### 6. `print-tiff-cmyk`

| | |
|---|---|
| Путь | [`.cursor/rules/print-tiff-cmyk.mdc`](./.cursor/rules/print-tiff-cmyk.mdc) |
| Назначение | Подготовка макета к типографии |

**Цель по умолчанию:** TIFF · CMYK · 300 dpi · ICC **ISO Coated v2 (ECI)**.

**Шаги:** экспорт PNG 4×+ из Figma → flatten alpha → resize по мм↔px → RGB→CMYK (Little CMS) → TIFF с встроенным ICC в `~/Downloads`.

Формула: `px = mm × dpi / 25.4`.

---

## Связь с PROJECT.md

Глобальный лок дизайн-системы CBL, пайплайн иконок (Y2K liquid chrome), лимит 3 генерации, библиотека генераций в Figma и уроки сессий — в [`PROJECT.md`](./PROJECT.md).

Правила SVG-блокеров (стоп после 2 неудачных попыток, не жечь кредиты) — в [`Designer-project.md`](./Designer-project.md).
