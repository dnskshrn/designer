# AGENTS.md

## Cursor Cloud specific instructions

### Что это за репозиторий

Это **не** приложение с сервером/сборкой/тестами, а репозиторий дизайн-документации
и агентских инструкций для дизайн-системы **CBL** в Figma. Основное содержимое:

- Markdown-документы: `PROJECT.md` (LOCKED дизайн-система + пайплайн иконок),
  `SKILLS.md` (каталог скиллов/правил), `Designer-project.md` (правила по SVG).
- Cursor rules: `.cursor/rules/*.mdc` (подключаются по типу задачи).
- Cursor skills: `.cursor/skills/**` (единственный исполняемый код — Python).

`PROJECT.md` читается первым в каждой задаче (см. user rule). Ответы — на русском.

### Единственный запускаемый локально код

Скрипт выреза фона: `.cursor/skills/figma-icon-cutout-recolor/scripts/cutout.py`.

```bash
python3 .cursor/skills/figma-icon-cutout-recolor/scripts/cutout.py input.png output-cutout.png [threshold=200]
```

Зависимости: **Pillow** (нужна для `cutout.py`) и **numpy** (нужна для шага bake
цвета из `SKILL.md`). Обе ставит update script. Полный пайплайн (cutout → bake
в фирменный цвет → flat PNG) описан в
`.cursor/skills/figma-icon-cutout-recolor/SKILL.md`.

### Нет привычной devex-инфраструктуры

- Нет `package.json`, lockfile, `requirements.txt`, Makefile, Dockerfile.
- Нет сервисов/веб-приложения для запуска, нет автотестов, нет линтера/сборки.
- «Запуск приложения» = прогон `cutout.py` на PNG (см. выше).

### Внешние зависимости (вне VM)

Рабочий процесс завязан на MCP-серверы (**Figma**, **Magnific**, **Telegram**),
которые не являются частью локального окружения и требуют настройки/кредитов вне
этой VM. Локально можно проверять только Python-пайплайн cutout/recolor.
Важные ограничения (кредиты Magnific, лимит 3 генерации, SVG-блокеры) — в
`PROJECT.md` и `Designer-project.md`.

### Замечания

- `.gitignore` игнорирует все растры/векторы (`*.png`, `*.svg`, …), кроме
  скриптов/доков под `.cursor/skills/`. Тестовые изображения держите вне репо
  (например, в `/tmp`), иначе они не попадут в git — это ожидаемо.
