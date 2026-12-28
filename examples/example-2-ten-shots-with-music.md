# Пример 2. Ролик из 10 кадров с музыкой

Сценарий: 10 кадров, каждый 1.7 с, вертикальный ролик 17 с с музыкой.

## ТЗ

```json
{
  "format": "1080x1920",
  "duration_sec": 17,
  "fps": 30,
  "scenes": [
    {"n": 1,  "t_start": 0.0,  "t_end": 1.7, "shot": "drone",     "text_on_screen": "ЖК у моря"},
    {"n": 2,  "t_start": 1.7,  "t_end": 3.4, "shot": "drone",     "text_on_screen": ""},
    {"n": 3,  "t_start": 3.4,  "t_end": 5.1, "shot": "facade",    "text_on_screen": "Сдан в 2026"},
    {"n": 4,  "t_start": 5.1,  "t_end": 6.8, "shot": "courtyard", "text_on_screen": ""},
    {"n": 5,  "t_start": 6.8,  "t_end": 8.5, "shot": "entrance",  "text_on_screen": "Въезд открыт"},
    {"n": 6,  "t_start": 8.5,  "t_end": 10.2,"shot": "interior",  "text_on_screen": ""},
    {"n": 7,  "t_start": 10.2,"t_end": 11.9,"shot": "interior",  "text_on_screen": "Открытый план"},
    {"n": 8,  "t_start": 11.9,"t_end": 13.6,"shot": "window",    "text_on_screen": ""},
    {"n": 9,  "t_start": 13.6,"t_end": 15.3,"shot": "slide",     "text_on_screen": "5,9 млн ₽"},
    {"n": 10, "t_start": 15.3,"t_end": 17.0,"shot": "cta",       "text_on_screen": "Напиши КУПИТЬ"}
  ],
  "music": {"style": "инструментальное, без вокала", "lufs": -18},
  "badge": {"style": "жёлтый круг S.T.", "position": "правый верхний угол"},
  "cta": "Напиши КУПИТЬ",
  "qc": {"yavg_min": 105, "yavg_max": 135}
}
```

## Сборка

Музыку готовит навык `music-generation` (жанр, темп, настроение), затем:

```bash
video-studio build --tz tz.json --frames ./frames --out reel.mp4 --music music.mp3 --transition 0.5
```

Цепочка: 10 клипов по 1.7 с → `xfade` 0.5 с между соседями → общая длина ≈ 17 − 9×0.5 = **12.5 с** (переходы съедают время). Если нужна ровная длительность — увеличьте `t_end` последнего плана или уменьшите число переходов (это видно в тайминге ТЗ: `duration_sec` = сумма планов минус переходы).

Звук: `-18 LUFS`, duck под голос `-6 dB` (`sidechaincompress`, см. `references/cli-recipes.md`), финальный `loudnorm=I=-18:TP=-1.5`.

## Проверка

```bash
video-studio qc --file reel.mp4 --tz tz.json
```

Обязательно: `ffprobe` (разрешение 1080×1920, 30 fps), `signalstats` (YAVG 105–135), `freezedetect` (нет статичных участков > 0.8 с), размер файла > 30 КБ/сек, звуковая дорожка на месте.
