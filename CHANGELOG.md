# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com/) using five strict verbs: `ADD`, `FIX`, `CHANGE`, `DEPRECATE`, `REMOVE`.

## V1.1.0 - Hardening Pass (2026-12-06)

### Fixed
* FIX: Scene lookup in `core/engine/index.html` hoisted `SCENE_STARTS` and `PART_SPANS` and eliminated final-frame drops at `t === EPISODE.duration` (`Act 1.1`).
* FIX: `core/scripts/verify_episode.mjs` now errors on scene overlaps > 50 ms, `scene.end > EPISODE.duration`, and `headlineAccentLine >= headline.length` (`Act 1.2`).
* FIX: `core/scripts/render.mjs` replaced `waitUntil: 'networkidle'` with `domcontentloaded` + `window.renderAt` + `document.fonts.ready` to prevent half-open MP3 hangs (`Act 1.3`).
* FIX: Local static server in `core/scripts/render.mjs` now rejects path-traversal requests with HTTP 403 (`Act 1.4`).
* FIX: `waitSeek` in `core/engine/index.html` rejects loudly after 2000 ms in render mode instead of silently capturing stale video frames (`Act 1.5`).
* FIX: `VideoClipStream` in `core/scripts/render_python.py` now rewinds and seeks cleanly across arbitrary `clipStart` jumps (`Act 1.6`).
* FIX: `render_viz` in `core/scripts/render_python.py` raises an explicit `ValueError` on unknown viz names instead of returning `None` (`Act 1.7`).
* FIX: Temp files (`.tmp_sfx*.wav` and `*.tmp_video.mp4`) are guaranteed cleanup in `try/finally` blocks on error paths (`Act 1.8`).
* FIX: Added `Math.tanh(buf[i] * 0.9)` soft-clipping limiter to `core/scripts/sfx.mjs` to eliminate pops when overlapping SFX sum above `|1|` (`Act 5.5`).
* FIX: Added `hookIndex` alias alongside `highlightIndex` on `roadmap_grid` across both engines to match `DIRECTOR.md` (`Act 6.2`).

### Added
* ADD: Expanded `core/engine/episode.schema.json` into a full single-source-of-truth Draft 2020-12 schema enumerating `mediaItem`, `z2_split`, `splitY`, `kenBurns`, `sfx`, and all 28 `viz` modules (`Act 2.1`).
* ADD: Re-plumbed `core/scripts/verify_episode.mjs` through `ajv`, plus optional `ffprobe` clip-bound shortfall warnings and missing-SFX grid-break nudges (`Act 2.2`, `Act 2.3`).
* ADD: Self-hosted SIL-OFL font parity in `core/assets/fonts/` + `core/scripts/fetch_fonts.sh` + local `@font-face` declarations (`Act 3.1`).
* ADD: 28-module golden-frame perceptual-hash test harness (`tests/golden/run_golden.py` + `tests/golden/hashes.json`) (`Act 3.2`).
* ADD: `.nvmrc` (`20`), `.python-version` (`3.11`), upper-bounded `requirements.txt`, hardened `.gitignore`, `Makefile` (six editorial verbs), and Linux GitHub Actions CI (`.github/workflows/ci.yml`) (`Act 4.1`, `4.2`, `4.5`, `4.6`).
* ADD: Immediately runnable 10-second `examples/demo-minimal/` with bundled CC0 MP3, still, and video clip + `core/scripts/fetch_examples.mjs` (`Act 4.4`).
* ADD: Four automated smoke test suites under `tests/` (`test_verify.spec.mjs`, `test_sfx.spec.mjs`, `test_analyze_audio.py`, `test_render_smoke.py`) (`Act 4.6`).
* ADD: `--draft` fast-preview render mode and `--captions=path.vtt` (`mov_text`) muxing on `core/scripts/render.mjs`, plus `--vtt` WebVTT export on `core/scripts/analyze_audio.py` (`Act 5.1`, `5.2`).
* ADD: Preview safe-area & `splitY` overlay (`[S]`) and JSON beat-mark export (`[E]`) in `core/engine/index.html` (`Act 5.3`, `5.4`).
* ADD: Automatic `avc1` (H.264) -> `mp4v` codec fallback in `core/scripts/render_python.py` (`Act 5.6`).
* ADD: `ROADMAP.md` capturing V1.2/V1.3 architectural previews (shared `viz_specs.json`, multi-aspect `9x16`/`16x9`/`1x1` layouts) (`Act 3.3`, `5.7`).

### Changed
* CHANGE: Collapsed `CLAUDE.md` and `GEMINI.md` into 10-line redirects pointing to canonical `AGENTS.md` (`Act 6.1`).

## V1.0.0 - Moon (2026-12-06)

* ADD: Initial public release of Telemetry Split-Doc by Space Insight Org (`1080x1920` elastic 4-zone grid, 5 layout modes, `z2_split`, 28 procedural motion modules, dual Playwright+FFmpeg and Python render pipelines, zero-FFmpeg MP3 pause extractor).
