"""Видео-студия — MCP-модуль для общего сервера скиллов.

Инструменты:
  video_studio_brief  — разобрать размытую просьбу в конкретное ТЗ ролика
  video_studio_build  — собрать вертикальный MP4 по ТЗ и папке кадров
  video_studio_qc     — проверить готовый ролик (ffprobe, яркость, freeze, звук)
  video_studio_check  — самопроверка: собрать тестовый ролик и напечатать метрики
"""
from __future__ import annotations

import json
import os
import sys

try:  # MCP 1.x+ (внутренний сервер)
    from mcp.server.mcpserver import MCPServer
except Exception:  # pragma: no cover — совместимость с FastMCP
    from mcp.server.fastmcp import FastMCP as MCPServer

SKILL_DIR = os.environ.get(
    "VIDEO_STUDIO_SKILL_DIR",
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                 "skills", "video-studio", "scripts"),
)
if SKILL_DIR not in sys.path:
    sys.path.insert(0, SKILL_DIR)

try:
    import video_core  # type: ignore
    import build_video_tz  # type: ignore
    import make_reel  # type: ignore
except Exception:  # pragma: no cover
    video_core = None
    build_video_tz = None
    make_reel = None


def _brief(request: str, duration: int | None = None, fmt: str | None = None,
           cta: str | None = None, markdown: bool = False) -> str:
    """Разобрать просьбу в ТЗ. Возвращает JSON (или Markdown)."""
    if build_video_tz is None:
        raise RuntimeError("Скрипты скилла недоступны: VIDEO_STUDIO_SKILL_DIR")
    squeeze = build_video_tz.try_squeeze(request)
    facts = build_video_tz.extract_facts(squeeze["squeezed"])
    for k, v in build_video_tz.extract_facts(request).items():
        if v and not facts.get(k):
            facts[k] = v
    tz = video_core.build_tz(request, facts=facts, duration=duration, fmt=fmt, cta=cta)
    tz["squeeze"] = {"source": squeeze["source"],
                     **video_core.estimate_savings(request, squeeze["squeezed"])}
    tz["needs_questions"] = video_core.missing_info(request, facts)
    if markdown:
        return video_core.tz_to_markdown(tz)
    return video_core.dumps(tz)


def _build(tz_path: str, frames_dir: str, out_path: str, music: str | None = None,
           voice: str | None = None, transition: float = 0.5) -> str:
    """Собрать ролик по ТЗ."""
    if make_reel is None:
        raise RuntimeError("Скрипты скилла недоступны: VIDEO_STUDIO_SKILL_DIR")
    with open(tz_path, encoding="utf-8") as f:
        tz = json.load(f)
    work = os.path.join(os.path.dirname(os.path.abspath(out_path)) or ".", "_vs_work")
    badge = make_reel.make_badge(os.path.join(work, "badge.png"), "S.T.")
    frame_list = make_reel.list_frames(frames_dir)
    if not frame_list:
        raise RuntimeError(f"В папке {frames_dir} нет кадров")
    w, h = video_core.parse_format(tz.get("format", "1080x1920"))
    fps = int(tz.get("fps", 30))
    clips = make_reel.build_clips(tz, frame_list, work, w, h, fps)
    merged = os.path.join(work, "merged.mp4")
    make_reel.xfade_chain(clips, merged, transition, fps)
    with_text = os.path.join(work, "with_text.mp4")
    make_reel.overlay_text_and_badge(merged, tz, with_text, badge, w, h)
    make_reel.add_audio(with_text, out_path, tz, music, voice)
    return video_core.dumps({"ok": True, "output": os.path.abspath(out_path),
                             "scenes": len(tz["scenes"]), "format": tz.get("format"),
                             "duration_sec": tz.get("duration_sec")})


def _qc(file_path: str, tz_path: str | None = None) -> str:
    """Проверить готовый ролик."""
    tz = None
    if tz_path:
        with open(tz_path, encoding="utf-8") as f:
            tz = json.load(f)
    metrics = video_core.probe_metrics(file_path)
    return video_core.dumps(video_core.qc_verdict(metrics, tz))


def _check() -> str:
    """Самопроверка: собрать настоящий короткий ролик и измерить его."""
    import subprocess
    import tempfile
    import shutil
    tmp = tempfile.mkdtemp(prefix="video-studio-check-")
    try:
        frames = os.path.join(tmp, "frames")
        os.makedirs(frames, exist_ok=True)
        for i, color in enumerate(["0x14304a", "0x2a4a6b", "0x3d2f1e", "0x1f3a2e"]):
            subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c={color}:s=1080x1920:d=1",
                            "-vf", f"drawtext=text='{i + 1}':fontcolor=white:fontsize=180:"
                                    "x=(w-text_w)/2:y=(h-text_h)/2,noise=alls=24:allf=t+u",
                            "-frames:v", "1", os.path.join(frames, f"frame{i + 1:02d}.png")],
                           capture_output=True)
        tz = {"format": "1080x1920", "fps": 30, "duration_sec": 4,
              "scenes": [{"n": 1, "t_start": 0.0, "t_end": 1.5, "shot": "drone",
                          "text_on_screen": "Хук: 5,9 млн ₽"},
                         {"n": 2, "t_start": 1.5, "t_end": 2.6, "shot": "interior", "text_on_screen": ""},
                         {"n": 3, "t_start": 2.6, "t_end": 3.4, "shot": "slide", "text_on_screen": "54 м²"},
                         {"n": 4, "t_start": 3.4, "t_end": 4.0, "shot": "cta",
                          "text_on_screen": "Напиши КУПИТЬ"}],
              "music": {"lufs": -18}, "badge": {"style": "жёлтый круг S.T."},
              "cta": "Напиши КУПИТЬ",
              "qc": {"yavg_min": 20, "yavg_max": 235}}
        out = os.path.join(tmp, "check.mp4")
        badge = make_reel.make_badge(os.path.join(tmp, "badge.png"), "S.T.")
        clips = make_reel.build_clips(tz, make_reel.list_frames(frames),
                                      os.path.join(tmp, "work"), 1080, 1920, 30)
        merged = os.path.join(tmp, "work", "merged.mp4")
        make_reel.xfade_chain(clips, merged, 0.4, 30)
        wt = os.path.join(tmp, "work", "with_text.mp4")
        make_reel.overlay_text_and_badge(merged, tz, wt, badge, 1080, 1920)
        make_reel.add_audio(wt, out, tz, None, None)
        metrics = video_core.probe_metrics(out)
        report = video_core.qc_verdict(metrics, tz)
        ok = report["failed"] == 0 and 2.0 <= metrics["duration_sec"] <= 6.0
        return video_core.dumps({"ffprobe": {k: metrics[k] for k in
                                             ("width", "height", "fps", "codec", "duration_sec",
                                              "size_bytes", "has_audio", "yavg_mean")},
                                 "qc": report, "result": "OK" if ok else "FAIL"})
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def create_server():
    """Создать MCP-сервер скилла «Видео-студия»."""
    server = MCPServer("video-studio")

    @server.tool(
        name="video_studio_brief",
        description=("Разобрать размытую просьбу в конкретное ТЗ ролика: формат, хронометраж, "
                     "планы по секундам, текст на экране, озвучка, музыка, бейдж S.T., CTA, "
                     "критерии QC. Возвращает JSON-ТЗ и до 3 уточняющих вопросов. / "
                     "Turn a vague video request into a concrete brief: format, duration, "
                     "second-by-second shots, on-screen text, voice, music, badge, CTA, QC."),
    )
    def video_studio_brief(request: str, duration: int | None = None, fmt: str | None = None,
                           cta: str | None = None, markdown: bool = False) -> str:
        return _brief(request, duration, fmt, cta, markdown)

    @server.tool(
        name="video_studio_build",
        description=("Собрать вертикальный ролик (1080x1920) по ТЗ из папки кадров: xfade-переходы, "
                     "текст на экране, бейдж S.T., музыка и озвучка. Возвращает путь к MP4. / "
                     "Assemble a vertical reel from frames according to the brief."),
    )
    def video_studio_build(tz_path: str, frames_dir: str, out_path: str,
                           music: str | None = None, voice: str | None = None,
                           transition: float = 0.5) -> str:
        return _build(tz_path, frames_dir, out_path, music, voice, transition)

    @server.tool(
        name="video_studio_qc",
        description=("Проверить готовый ролик перед отправкой: ffprobe-параметры, яркость YAVG, "
                     "статичные участки, размер, звук. Вердикт: готово к выдаче или нужен "
                     "перерендер. / Inspect a finished reel and give a QC verdict."),
    )
    def video_studio_qc(file_path: str, tz_path: str | None = None) -> str:
        return _qc(file_path, tz_path)

    @server.tool(
        name="video_studio_check",
        description=("Самопроверка скилла: собрать настоящий короткий ролик и измерить его "
                     "ffprobe-метриками. / Self-check: build a real short reel and measure it."),
    )
    def video_studio_check() -> str:
        return _check()

    return server
