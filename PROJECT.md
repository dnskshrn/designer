# Правила для агента

Детальные правила — в `.cursor/rules/`, подключаются автоматически по типу задачи.
Скиллы — в `.cursor/skills/`.

## CBL Design System (LOCKED · Figma)

Файл: `97gvbGErGBko3au8jBzgYe` · фрейм `CBL Design System` (`6:70`) · лендинг `Desktop v2` (`40:14`).

### Цвета

| Роль | Hex | Токены |
|------|-----|--------|
| Основной чёрный / фон блоков | `#0D0D0C` | `color/primary`, `bg/page`, `bg/surface` |
| UI-акцент (CTA, dots, badges) | `#CCFF00` | `color/accent`, `fill/accent`, `text/accent`, `border/accent`, `text/on-accent` |
| Фото / иллюстрации / branding gradient | orange | `color/branding-orange`, `fill/photo`, gradient stops |
| Градиент бренда (изображения) | `#0D0D0C → #C10801 → #F16001 → #D9C3AB` | `color/gradient-1…4`, paint `CBL/Branding Gradient` |

**Правило:** lime — UI; orange + gradient — медиа и chrome-иконки. Не путать.

### Radius

| Токен | px | Применение |
|-------|-----|------------|
| `radius/none` | 0 | объекты внутри карточек/плиток |
| `radius/sm` | 4 | карточки, плитки, кнопки, FAQ |
| `radius/lg` | 8 | крупные объекты (media tiles, price card outer) |

Без pill / 16 / 24 / 32.

### Layout

Сайты и компоненты — **динамичные**: Auto Layout + дети `FILL` (не фиксированные px-ширины). Исключения: иконки, lime-dots 6×6, кнопки HUG по контенту.

### Эффекты через layout, не через Absolute

**Правило.** Если визуальный эффект можно получить auto-layout + sizing + clip — делай так. Absolute — исключение, не дефолт.

**Почему.** Absolute ломает динамичность макета: ручные `x/y`, хрупкость при ресайзе, расхождение с DS. Layout-подход переживает смену ширины колонки и контента.

**Паттерн corner-burst (и похожие «вылеты»):**
1. Родитель: auto-layout + `clipsContent`
2. Картинка: обычный child (`AUTO`), oversized `FIXED` или `FILL`
3. Выравнивание оси: `MAX` / `MIN` — куда «прижать» массу
4. Обрезка рамкой даёт «вылет из угла» — без отрицательных координат

**Когда Absolute ок:** оверлеи, декоративные слои без участия в потоке, маски/эффекты, которые layout принципиально не выражает. Не для «просто подвинуть картинку».

**Чеклист перед Absolute:**
- Можно ли тем же `HORIZONTAL`/`VERTICAL` + `FILL`/`HUG`/`FIXED`?
- Сработает ли oversized child + clip?
- Переживёт ли решение ресайз колонки?

Если да хотя бы на один пункт — Absolute не нужен.

### Typography

- Headings / buttons: **Play** (Bold) — замена LT Wave. У Play только Regular + Bold → бывший Black/Bold → Play Bold.
- Secondary (Title / Label / Eyebrow): Bebas Neue.
- Body: Inter.

### Плитки

Паттерны из Desktop v2 вынесены в DS: `Section Header`, `Tile / Media`, `Tile / Content`, `Tile / Stat`, Bento Row (FILL). Референс bento: `47:97`, `47:136`, `47:201`, `47:264`.

---

## Иконки CBL (LOCKED)

### Стиль

- **Y2K liquid chrome** — ртутный/зеркальный металл, шипы + плавные объёмы, starburst flares, высокий контраст.
- **Цвет материала** — фирменный градиент (`#0D0D0C / #C10801 / #F16001 / #D9C3AB`), не плоский lime.
- **Фон генерации** — чистый `#000000` (удобно вырезать).
- Победитель shootout (референс стиля): узел `63:127` / Magnific creation trophy C; пользовательский chrome-референс — liquid spiked glyph на чёрном.

### Критично: стиль ≠ форма

Кубок / референс chrome — **только материал и цвет**.  
У каждой иконки **своя читаемая форма** (ручка = ручка, не трофей в форме ручки).  
В промпте явно: `NOT a trophy / cup / crest` + описание силуэта предмета.

### Перспектива в карточках

Для step/feature cards — динамичный ракурс: объект «выходит из угла» карточки (foreshorten / corner burst). Делать через auto-layout + oversized image + `clipsContent` — **не Absolute** (см. «Эффекты через layout»). Референс: Process bento (`47:136`), карточка с ручкой.

### Пайплайн

1. Magnific `images_generate` (лучше `imagen-nano-banana-2` + refs: style chrome + gradient bar).
2. **Сразу** скачать PNG и `upload_assets` → положить в Figma-борд библиотеки генераций (см. ниже). Не ждать выбора победителя.
3. Вырез фона: Magnific `images_remove_background` (~**3 кредита**) — для цветного chrome отлично; cutout тоже сохранить в тот же борд.
4. Победитель → image fill в карточку/компонент (не SVG).
5. ALPHA-mask recolor — только для **чёрных** иконок на белом (скилл cutout-recolor). Цветной chrome **не** перекрашивать маской — оставлять как есть. После invert/recolor в макет — **flat PNG** (см. скилл).

### Лимит попыток (кредиты)

На один объект/задачу — **максимум 3 генерации** (`images_generate` calls; `count: 2` в одном call = 2 попытки).  
Remove-bg / upscale в лимит не входят, но тоже не спамить.

После 3 попыток: **не генерировать дальше**. Выбрать лучшее из сохранённых в Figma, вставить в макет, спросить пользователя.  
Перед каждой платной генерацией — кратко сказать, что спишутся кредиты (`unlimitedAppliesHere: false`).

### Библиотека генераций в Figma

Magnific creations после сессии агенту/пользователю неудобны — **каждая** генерация (и cutout) обязана жить в файле CBL.

- Борд на Page 1: `Library · Generations / <тема>` (чёрный фон, auto-layout, gap 24, tile 320×320).
- Имя слоя: `A · <что>`, `B · <что>`… + короткий тег (shape / perspective / cutout).
- Класть **сразу после** `images_generate` / `images_remove_background`, до правок карточек.
- Не удалять «неудачные» варианты — это архив для сравнения и реюза как refs.

### Нельзя

- Рисовать иконки вручную (SVG path, самописный `createNodeFromSvg`, shape «под иконку»).
- Тащить морфологию референс-кубка в каждый предмет.
- Забывать: в MCP-сессии Magnific **unlimited не действует** — генерации и remove-bg жрут кредиты.
- Жечь >3 генераций на один объект в надежде «ещё чуть-чуть».

Скилл B&W recolor / invert: `.cursor/skills/figma-icon-cutout-recolor/SKILL.md` — **дефолт deliverable:** flat baked PNG (один IMAGE-rect), не mask-фрейм.

---

## Уроки (CBL / Figma + Magnific)

1. Figma MCP **не** умеет Remove Background / Image Trace.
2. `upload_assets` — только растр (PNG/JPG/GIF/WebP), **не SVG**.
3. Вектор в файл — только `figma.createNodeFromSvg(svgString)`; большие path-строки неудобны → для B&W цвета: cutout → bake в цветной PNG → один IMAGE-rect (скейл нормальный). ALPHA-mask — только для live-перекраски.
4. Если всё же mask: **сначала** cutout (`isMask`, `maskType: 'ALPHA'`), **потом** цветной rect. Иначе сплошной квадрат. Финал в макете всё равно лучше flat PNG.
5. Pillow threshold — чистые B&W на белом; цветной chrome / фото — Magnific remove-bg или `rembg`.
6. Magnific MCP: `unlimitedAppliesHere: false` → кредиты. TTI ~60–75, remove-bg ~3.
7. После `images_*` / remove-bg — `creations_show` для превью; URL для цепочки — `creations_get` / `creations_wait`.
8. Локальный файл → Magnific: `creations_request_upload` → PUT bytes → `creations_finalize_upload` → identifier в `references`.
9. Не создавать текстовые лейблы над фреймами в Figma (имена слоёв достаточно) — см. `.cursor/rules/figma-design.mdc`.
10. `layoutSizing FILL/HUG` только после `appendChild` в auto-layout parent; `use_figma` мутации — последовательно, не параллельно.
11. Play вместо LT Wave: грузить `Play Regular` + `Play Bold`, маппить Black/Bold → Bold; обновить text styles + все TEXT-ноды + текстовые упоминания в DS docs.
12. Corner-burst / «вылет» картинки — через layout + clip, не Absolute с ручными `x/y`. См. «Эффекты через layout, не через Absolute».
13. Макс. **3** TTI-генерации на объект; дальше — лучшее из архива. Каждую генерацию сразу класть в Figma `Library · Generations`.
14. Figma → Telegram: дефолт всегда **JPG**. «Без сжатия» = `as_document: true`, формат всё равно JPG. PNG/др. — только по явной просьбе. См. `.cursor/rules/figma-telegram-send.mdc`.
