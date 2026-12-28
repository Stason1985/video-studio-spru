'use strict';
/** Тесты скилла «Видео-студия»: node test/run.js */
const assert = require('assert');
const { spawnSync } = require('child_process');
const path = require('path');
const fs = require('fs');
const os = require('os');

const SCRIPTS = path.join(__dirname, '..', 'skills', 'video-studio', 'scripts');

function pythonBin() {
  const cands = [process.env.VIDEO_STUDIO_PYTHON, 'python3', 'python'];
  for (const c of cands) {
    if (!c) continue;
    if (spawnSync(c, ['--version'], { encoding: 'utf8' }).status === 0) return c;
  }
  return null;
}

let passed = 0;
function t(name, fn) {
  try { fn(); passed++; console.log('ok - ' + name); }
  catch (e) { console.error('FAIL - ' + name + ': ' + e.message); process.exitCode = 1; }
}

const py = pythonBin();

t('скрипты скилла на месте', () => {
  for (const f of ['video_core.py', 'build_video_tz.py', 'make_reel.py', 'video_studio.py']) {
    assert.ok(fs.existsSync(path.join(SCRIPTS, f)), 'нет ' + f);
  }
});

t('справочники в пакете', () => {
  const refs = path.join(__dirname, '..', 'skills', 'video-studio', 'references');
  for (const f of ['prompts-video.md', 'glossary-3d-video.md', 'cli-recipes.md']) {
    assert.ok(fs.existsSync(path.join(refs, f)), 'нет ' + f);
  }
});

t('размытая просьба превращается в ТЗ', () => {
  if (!py) return console.log('   (пропуск: нет python3)');
  const r = spawnSync(py, [path.join(SCRIPTS, 'video_studio.py'), 'tz',
    '--request', 'сделай хорошее видео, аккуратное и красивое, про наш ЖК у моря, цена от 5,9 млн ₽, 2-комнатная 54 м², 7 этаж'],
    { encoding: 'utf8' });
  assert.strictEqual(r.status, 0, r.stderr);
  const tz = JSON.parse(r.stdout);
  assert.strictEqual(tz.format, '1080x1920');
  assert.strictEqual(tz.duration_sec, 17);
  assert.ok(tz.scenes.length >= 5, 'мало планов: ' + tz.scenes.length);
  assert.ok(tz.cta, 'нет CTA');
  assert.ok(tz.needs_questions.length <= 3, 'больше 3 вопросов');
  assert.ok(tz.squeeze && tz.squeeze.saving_pct > 0, 'нет экономии токенов');
});

t('реальная сборка ролика и QC-метрики', () => {
  if (!py) return console.log('   (пропуск: нет python3)');
  const r = spawnSync(py, [path.join(SCRIPTS, 'video_studio.py'), 'check'],
    { encoding: 'utf8', timeout: 900000 });
  assert.strictEqual(r.status, 0, r.stdout.slice(-600) + r.stderr);
  const out = JSON.parse(r.stdout);
  assert.strictEqual(out.result, 'OK');
  assert.strictEqual(out.ffprobe.width, 1080);
  assert.strictEqual(out.ffprobe.height, 1920);
  assert.ok(out.ffprobe.has_audio, 'нет звука');
  assert.ok(out.ffprobe.duration_sec >= 2 && out.ffprobe.duration_sec <= 6);
  assert.strictEqual(out.ffprobe.freeze_segments, 0);
});

console.log('\n' + passed + ' тестов пройдено');
