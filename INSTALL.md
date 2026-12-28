# Установка video-studio-spru

## Требования

- Node.js ≥ 18 (только для CLI-обёртки; Python-скрипты можно вызвать напрямую)
- Python 3.10+
- `ffmpeg` и `ffprobe` в PATH (нужны фильтры `xfade`, `drawtext`, `zoompan`, `signalstats`, `freezedetect`, `loudnorm`)
- Linux / macOS / Windows (WSL)

Проверить:

```bash
ffmpeg -version
ffprobe -version
python3 --version
```

## Установка

```bash
npm i -g video-studio-spru
```

или локально в проект:

```bash
npm i video-studio-spru
npx video-studio --help
```

Если `python3` не найден, укажите интерпретатор:

```bash
export VIDEO_STUDIO_PYTHON=/usr/bin/python3
```

## Проверка установки

```bash
video-studio --check
```

Команда реально собирает короткий ролик (3–5 с) из сгенерированных кадров, прогоняет ffprobe и печатает метрики (разрешение, fps, кодек, длительность, размер, звук, YAVG, статичные участки) и вердикт QC. Ожидаемый итог: `"result": "OK"`.

## Использование без Node

```bash
python3 skills/video-studio/scripts/video_studio.py tz --request "сделай ролик про ЖК" --out tz.json
python3 skills/video-studio/scripts/video_studio.py build --tz tz.json --frames ./frames --out reel.mp4
python3 skills/video-studio/scripts/video_studio.py qc --file reel.mp4
```

## MCP

```json
{
  "mcpServers": {
    "video-studio": { "url": "https://spru-skills-mcp.spru.run/mcp/video-studio/mcp" }
  }
}
```

Инструменты: `video_studio_brief`, `video_studio_build`, `video_studio_qc`, `video_studio_check`.

## Дополнительно (необязательно)

- **Промпт-компрессор** (`spru_squeeze`, level medium) — если MCP доступен, ТЗ строится сжатием просьбы; иначе используются локальные правила (`strip_fillers`).
- **Blender** — для 3D-рендеров кадров (см. `references/cli-recipes.md`).
- **Озвучка/музыка** — навыки `speech-generation` и `music-generation`.

## Проблемы

| Симптом | Что делать |
|---|---|
| `No such filter: ''` | старая версия ffmpeg; нужна версия с `xfade`/`drawtext`/`zoompan` (проверьте `ffmpeg -filters`) |
| `нужен перерендер` по яркости | YAVG вне 105–135 — поправьте экспозицию кадров или снизьте `boxcolor` плашки |
| статичный участок > 0.8 с | кадры без текстуры (гладкая заливка) — добавьте шум/детали или ускорьте зум |
| нет звука в ролике | передайте `--music`/`--voice`; без них дорожка всё равно создаётся (тишина) |
