# video-studio-spru — Video Studio

<!-- skills.sh -->
[![skills.sh](https://skills.sh/Stason1985/video-studio-spru)](https://skills.sh/Stason1985/video-studio-spru) · [skills.sh listing](https://skills.sh/Stason1985/video-studio-spru) · [video-studio-spru on npm](https://www.npmjs.com/package/video-studio-spru)

## Install into an AI agent (skills.sh)

```bash
npx skills add Stason1985/video-studio-spru
```

### All 21 S.T. skills in one command

```bash
npx -y @szhmi/st-skills
```
npx -y @szhmi/st-skills

Or from GitHub (the same set of 21 skills):
```bash
npx -y skills add Stason1985/st-skills
```

Installs the whole line (21 skills) into `~/.agents/skills`: meeting notes, SQL, cold email, video,
design, landing pages, motion, brand, documents, leads, research, price tracking and checks.
Site: <https://st-skills.ru> · agent catalog: <https://spru-skills-mcp.spru.run/.well-known/ai-catalog.json>

Размытая просьба → ТЗ → вертикальный ролик 1080x1920 → проверка качества. Installing the skill is free.

The same skill as an npm package (npx, nothing to install in your project):

```bash
npx video-studio-spru --help
```


One installable skill for an AI agent: **vague request → concrete brief → finished vertical reel → quality report**.

Everything runs locally and free: `ffmpeg`, `ffprobe`, Python. No paid APIs.

## Why

The hard part of video is not rendering, it is the **vague prompt**. "Make a good video, neat and beautiful" means nothing to a machine. The skill handles this first: it squeezes the request through the Prompt Compressor (`spru_squeeze`, level medium), extracts facts and numbers, builds a brief with a fixed structure, and asks **at most 3 clarifying questions**. With no answers it uses defaults: 1080×1920, 17 s, 6 shots, hook = the key number, CTA at the end.

## Install

```bash
npm i -g video-studio-spru
video-studio --help
video-studio check     # builds a real short reel and prints ffprobe metrics
```

Requires Node.js ≥ 18, Python 3.10+, `ffmpeg`/`ffprobe` in PATH. See [INSTALL.md](./INSTALL.md).

## Commands

```bash
video-studio tz    --request "make a good video about the housing complex" [--out tz.json] [--markdown]
video-studio build --tz tz.json --frames ./frames --out reel.mp4 [--music m.mp3] [--voice v.wav]
video-studio qc    --file reel.mp4 [--tz tz.json]
video-studio check          # real build of a test reel + ffprobe metrics
video-studio demo           # example: vague request → brief
```

## Output

- finished **MP4** 1080×1920 (or 720×1280), 30 fps, H.264 + AAC;
- **storyboard/timing** (`tz.json` or Markdown);
- **texts**: hook, on-screen captions, CTA, voice-over script;
- **QC report**: YAVG (brightness), resolution, fps, file size, frozen segments, audio, verdict.

## Build rules

- 1080×1920, 30 fps; a new shot every 1.5–3 s (6 shots in 17 s);
- `xfade` 0.5 s between shots, scale progression (zoom + pan);
- on-screen text via `drawtext` with `enable='between(t,start,end)'`;
- S.T. badge — yellow circle, top-right corner, on every shot;
- music at −18 LUFS, ducked −6 dB under voice, final `loudnorm`.

## Prompt library

Ready-made AI-video prompts (10 scenes: drone, interior, window view, courtyard, facade with number, evening courtyard, entrance, floor plan, number slide, CTA), negative prompts, transition parameters, brief template and the rule for vague requests:
[skills/video-studio/references/prompts-video.md](./skills/video-studio/references/prompts-video.md)

## References

| File | Contents |
|---|---|
| [prompts-video.md](./skills/video-studio/references/prompts-video.md) | prompt library: 10 scenes, negative prompt, transitions, brief template |
| [glossary-3d-video.md](./skills/video-studio/references/glossary-3d-video.md) | 3D-video jargon (Cycles/Eevee, HDRI, PBR, dolly, xfade, LUFS, YAVG, dollhouse) + typical beginner mistakes |
| [cli-recipes.md](./skills/video-studio/references/cli-recipes.md) | ready commands: `blender -b` render, ffmpeg xfade chain, music + `sidechaincompress`, QC with YAVG/SATAVG |

## Examples

1. [Vague request → brief → MP4](./examples/example-1-vague-to-reel.md)
2. [Reel from 10 frames with music](./examples/example-2-ten-shots-with-music.md)
3. [Reel with voice-over](./examples/example-3-voiceover.md)
4. [Scrolling text / subtitles](./examples/example-4-scrolling-text.md)
5. [Preview image and QC of a finished reel](./examples/example-5-preview-and-qc.md)

## MCP

Also available as an MCP server: `io.github.Stason1985/video-studio-spru`, endpoint `/mcp/video-studio/mcp`.
Tools: `video_studio_brief`, `video_studio_build`, `video_studio_qc`, `video_studio_check`.

## License

MIT. Author: Stas (Stason1985).

### The full S.T. line (21 skills)

| Skill | npm | Repository |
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
| trust-check | `@szhmi/trust-check-spru` | pending |
| text-humanizer | `@szhmi/text-humanizer-spru` | pending |
| model-router | `@szhmi/model-router-spru` | pending |
| project-map | `@szhmi/project-map-spru` | pending |
| minimal-code | `@szhmi/minimal-code-spru` | pending |
| plan-verify | `@szhmi/plan-verify-spru` | pending |

Install everything with one command: `npx -y @szhmi/st-skills`
