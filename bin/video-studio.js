#!/usr/bin/env node
/* Видео-студия — CLI. Тонкая обёртка над Python-скриптами скилла. */
const { spawnSync } = require('child_process');
const path = require('path');
const fs = require('fs');

const SKILL_DIR = path.join(__dirname, '..', 'skills', 'video-studio', 'scripts');

function pythonBin() {
  const candidates = [process.env.VIDEO_STUDIO_PYTHON, 'python3', 'python'];
  for (const c of candidates) {
    if (!c) continue;
    const r = spawnSync(c, ['--version'], { encoding: 'utf8' });
    if (r.status === 0) return c;
  }
  return null;
}

const HELP = `Видео-студия (video-studio-spru)

  video-studio tz --request "сделай хорошее видео про ЖК" [--out tz.json] [--markdown]
  video-studio build --tz tz.json --frames ./frames --out reel.mp4 [--music music.mp3] [--voice voice.wav]
  video-studio qc --file reel.mp4 [--tz tz.json]
  video-studio check
  video-studio demo

Требуются python3 и ffmpeg/ffprobe в PATH. Скрипты: ${SKILL_DIR}
`;

function main() {
  const args = process.argv.slice(2);
  if (!args.length || args[0] === '--help' || args[0] === '-h' || args[0] === 'help') {
    console.log(HELP);
    process.exit(0);
  }
  if (args[0] === '--check') {
    args[0] = 'check';
  }
  const py = pythonBin();
  if (!py) {
    console.error('Нужен python3 в PATH (или VIDEO_STUDIO_PYTHON)');
    process.exit(2);
  }
  const script = path.join(SKILL_DIR, 'video_studio.py');
  if (!fs.existsSync(script)) {
    console.error('Не найден скрипт скилла: ' + script);
    process.exit(2);
  }
  const r = spawnSync(py, [script, ...args], { stdio: 'inherit' });
  process.exit(r.status === null ? 1 : r.status);
}

main();
