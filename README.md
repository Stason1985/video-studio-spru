# video-studio-spru — Видео-студия

<!-- skills.sh -->
[![skills.sh](https://skills.sh/Stason1985/video-studio-spru)](https://skills.sh/Stason1985/video-studio-spru) · [каталог skills.sh](https://skills.sh/Stason1985/video-studio-spru) · [video-studio-spru на npm](https://www.npmjs.com/package/video-studio-spru)

## Установка в ИИ-агента (skills.sh)

```bash
npx skills add Stason1985/video-studio-spru
```

### Все 21 навык S.T. одной командой

```bash
npx -y @szhmi/st-skills
```
npx -y @szhmi/st-skills

Или из GitHub (тот же набор из 21 навыка):
```bash
npx -y skills add Stason1985/st-skills
```

Ставит всю линейку (21 навык) в `~/.agents/skills`: конспекты, SQL, рассылки, видео, дизайн,
лендинги, анимация, бренд, документы, лиды, исследования, цены и проверки.
Сайт линейки: <https://st-skills.ru> · каталог для агентов: <https://spru-skills-mcp.spru.run/.well-known/ai-catalog.json>

Размытая просьба → ТЗ → вертикальный ролик 1080x1920 → проверка качества. Установка скилла бесплатная.

Тот же скилл как npm-пакет (npx, без установки в проект):

```bash
npx video-studio-spru --help
```


Один устанавливаемый скилл для ИИ-агента: **размытая просьба → конкретное ТЗ → готовый вертикальный ролик → проверка качества**.

Всё локально и бесплатно: `ffmpeg`, `ffprobe`, Python. Платных API нет.

## Зачем

Главная сложность в видео — не рендер, а **размытый промпт**. «Сделай хорошее видео, аккуратное, красивое» машине непонятно. Скилл решает это первым шагом: сжимает просьбу через Промпт-компрессор (`spru_squeeze`, level medium), вытаскивает факты и цифры, собирает ТЗ по фиксированной структуре и задаёт **не более 3 уточняющих вопросов**. Если ответов нет — берёт умолчания: 1080×1920, 17 с, 6 планов, хук = главная цифра, CTA в конце.

## Установка

```bash
npm i -g video-studio-spru
video-studio --help
video-studio check     # собирает настоящий короткий ролик и печатает ffprobe-метрики
```

Требуются Node.js ≥ 18, Python 3.10+, `ffmpeg`/`ffprobe` в PATH. Подробнее — [INSTALL.md](./INSTALL.md).

## Команды

```bash
video-studio tz    --request "сделай хорошее видео про ЖК" [--out tz.json] [--markdown]
video-studio build --tz tz.json --frames ./frames --out reel.mp4 [--music m.mp3] [--voice v.wav]
video-studio qc    --file reel.mp4 [--tz tz.json]
video-studio check          # реальная сборка тестового ролика + ffprobe-метрики
video-studio demo           # пример: размытая просьба → ТЗ
```

## Что на выходе

- готовый **MP4** 1080×1920 (или 720×1280), 30 fps, H.264 + AAC;
- **раскадровка/тайминг** — `tz.json` (или Markdown);
- **тексты**: хук, подписи на экране, CTA, текст озвучки;
- **отчёт проверки качества**: YAVG (яркость), разрешение, fps, размер, статичные участки, звук, вердикт «готово к выдаче» / «нужен перерендер».

## Структура ТЗ

```jsonc
{
  "format": "1080x1920", "duration_sec": 17, "fps": 30,
  "scenes": [{ "n": 1, "t_start": 0, "t_end": 3, "shot": "drone",
               "prompt": "...", "negative": "...", "text_on_screen": "5,9 млн ₽" }],
  "voice": { "gender": "female", "tone": "спокойно", "pace_wpm": 150, "text": "..." },
  "music": { "style": "инструментальное", "lufs": -18, "duck_under_voice_db": -6 },
  "badge": { "style": "жёлтый круг S.T.", "position": "правый верхний угол" },
  "cta": "Напиши КУПИТЬ",
  "qc": { "yavg_min": 105, "yavg_max": 135, "badge_present": true },
  "needs_questions": []
}
```

## Правила сборки

- 1080×1920, 30 fps; смена плана каждые 1.5–3 с (6 планов на 17 с);
- `xfade` 0.5 с между планами, прогрессия масштаба (зум + пан);
- текст на экране через `drawtext` с `enable='between(t,start,end)'`;
- бейдж S.T. — жёлтый круг, правый верхний угол, на каждом плане;
- музыка −18 LUFS, duck под голос −6 dB, финальный `loudnorm`.

## Библиотека промтов

Готовые промты для AI-видео (10 сцен: дрон, интерьер, вид из окна, двор, фасад с цифрой, вечерний двор, въезд, план квартиры, слайд с цифрой, CTA), негативные промты, параметры переходов, шаблон ТЗ и правило работы с размытой просьбой:
[skills/video-studio/references/prompts-video.md](./skills/video-studio/references/prompts-video.md)

## Справочники

| Файл | Что внутри |
|---|---|
| [prompts-video.md](./skills/video-studio/references/prompts-video.md) | библиотека промтов: 10 сцен, негативный промт, переходы, шаблон ТЗ |
| [glossary-3d-video.md](./skills/video-studio/references/glossary-3d-video.md) | сленг и аббревиатуры 3D-видео (Cycles/Eevee, HDRI, PBR, dolly, xfade, LUFS, YAVG, dollhouse) + типовые ошибки новичка |
| [cli-recipes.md](./skills/video-studio/references/cli-recipes.md) | готовые команды: `blender -b` рендер (preview 32 / final 128–256 samples + denoise), цепочка ffmpeg xfade, музыка + `sidechaincompress`, QC с YAVG/SATAVG |

## Примеры

1. [Размытая просьба → ТЗ → MP4](./examples/example-1-vague-to-reel.md) — главный сценарий.
2. [Ролик из 10 кадров с музыкой](./examples/example-2-ten-shots-with-music.md).
3. [Ролик с озвучкой](./examples/example-3-voiceover.md).
4. [Бегущая строка / субтитры](./examples/example-4-scrolling-text.md).
5. [Превью-картинка и проверка готового ролика](./examples/example-5-preview-and-qc.md).

## MCP

Скилл также доступен как MCP-сервер: `io.github.Stason1985/video-studio-spru`, эндпоинт `/mcp/video-studio/mcp`.
Инструменты: `video_studio_brief`, `video_studio_build`, `video_studio_qc`, `video_studio_check`.

```json
{
  "mcpServers": {
    "video-studio": { "url": "https://spru-skills-mcp.spru.run/mcp/video-studio/mcp" }
  }
}
```

## Лицензия

MIT. Автор: Stas (Stason1985).

### Все навыки линейки S.T. (21)

| Навык | npm | Репозиторий |
|---|---|---|
| meeting-notes | `meeting-notes-spru` | github.com/Stason1985/meeting-notes |
| sql-assistant | `sql-assistant-spru` | github.com/Stason1985/sql-assistant-spru |
| cold-email | `cold-email-spru` | github.com/Stason1985/cold-email-spru |
| video-studio | `video-studio-spru` | github.com/Stason1985/video-studio-spru |
| design-audit | `design-audit-spru` | github.com/Stason1985/design-audit |
| landing-composer | `landing-composer-spru` | github.com/Stason1985/landing-composer |
| motion-rules | `motion-rules-spru` | github.com/Stason1985/motion-rules |
| brand-system | `brand-system-spru` | github.com/Stason1985/brand-system |
| page-anatomy | `@szhmi/page-anatomy-spru` | github.com/Stason1985/page-anatomy |
| doc-extract | `@szhmi/doc-extract-spru` | github.com/Stason1985/doc-extract |
| pdf-report | `@szhmi/pdf-report-spru` | github.com/Stason1985/pdf-report |
| spreadsheet-insights | `@szhmi/spreadsheet-insights-spru` | github.com/Stason1985/spreadsheet-insights |
| lead-qualifier | `@szhmi/lead-qualifier-spru` | github.com/Stason1985/lead-qualifier |
| research-brief | `@szhmi/research-brief-spru` | github.com/Stason1985/research-brief |
| price-tracker | `@szhmi/price-tracker-spru` | github.com/Stason1985/price-tracker |
| trust-check | `@szhmi/trust-check-spru` | готовится |
| text-humanizer | `@szhmi/text-humanizer-spru` | готовится |
| model-router | `@szhmi/model-router-spru` | готовится |
| project-map | `@szhmi/project-map-spru` | готовится |
| minimal-code | `@szhmi/minimal-code-spru` | готовится |
| plan-verify | `@szhmi/plan-verify-spru` | готовится |

Установить всё одной командой: `npx -y @szhmi/st-skills`
