# Пример 4. Бегущая строка (субтитры / скролл-текст)

Сценарий: в кадре едет текст — «5,9 млн ₽ · 54 м² · 7 этаж · ЖК у моря».

## ТЗ

```json
{
  "format": "1080x1920",
  "duration_sec": 17,
  "fps": 30,
  "scenes": [
    {"n": 1, "t_start": 0.0, "t_end": 5.0, "shot": "drone",
     "text_on_screen": "5,9 млн ₽ · 54 м² · 7 этаж · ЖК у моря", "text_scroll": true},
    {"n": 2, "t_start": 5.0, "t_end": 9.0, "shot": "interior", "text_on_screen": ""},
    {"n": 3, "t_start": 9.0, "t_end": 13.0, "shot": "courtyard", "text_on_screen": ""},
    {"n": 4, "t_start": 13.0, "t_end": 17.0, "shot": "cta",
     "text_on_screen": "Напиши КУПИТЬ", "text_scroll": true}
  ],
  "music": {"lufs": -18},
  "badge": {"style": "жёлтый круг S.T."},
  "cta": "Напиши КУПИТЬ",
  "qc": {"yavg_min": 105, "yavg_max": 135}
}
```

## Сборка

```bash
video-studio build --tz tz.json --frames ./frames --out reel.mp4
```

Флаг `"text_scroll": true` у плана включает режим бегущей строки: `drawtext` с `x='mod(t-t0,ширина+w)-ширина'` — текст едет слева направо и возвращается по кругу, пока активен `enable='between(t,t0,t1)'`.

Обычный текст на экране (без флага) статичен, по центру, на чёрной плашке `box=1:boxcolor=black@0.55`, внизу кадра (`y=h-260`).

## Обычные субтитры вместо бегущей строки

Если нужен классический субтитр по одной фразе на план — разбей текст по планам:

```json
{"n": 1, "t_start": 0.0, "t_end": 3.0, "text_on_screen": "Двадцать секунд до моря"},
{"n": 2, "t_start": 3.0, "t_end": 6.0, "text_on_screen": "Открытые планировки"}
```

## Проверка

```bash
video-studio qc --file reel.mp4 --tz tz.json
```

Текст читается (смотрим кадры через `look`), бейдж на месте, ничего лишнего в кадре нет.
