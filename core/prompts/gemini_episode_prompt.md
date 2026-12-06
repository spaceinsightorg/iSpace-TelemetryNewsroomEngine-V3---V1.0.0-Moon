# Gemini / Gemini CLI Episode Production Prompt

Copy and paste this prompt when attaching this repository (or working in Gemini CLI) alongside a new voiceover MP3 and raw images/videos:

```text
Follow GEMINI.md, AGENTS.md, and .claude/skills/telemetry-split-doc/SKILL.md in this repository to build a 1080x1920 vertical broadcast-telemetry documentary reel for my attached voiceover audio and raw visual assets.

Topic: <INSERT TOPIC TITLE>

Steps to execute:
1. Audit and curate my attached photos and videos -- keep the best non-redundant archival/agency shots, identify pairs for 50/50 `z2_split` contrast, inspect videos for clean text-free timestamps, and note what you discarded.
2. Run `python3 core/scripts/analyze_audio.py` on my MP3 voiceover to extract the exact duration and speech pause boundaries.
3. Build the complete audio-synced storyboard (`cold_open_full`/`hook_full` -> numbered parts -> elastic `splitY` / `z2_split` / `double_deck` / `orange_banner` grid breaks -> `binary_verdict` or `triple_poll` outro) matching every on-screen figure to my spoken audio.
4. If Node + Playwright + FFmpeg are available, render with `node core/scripts/render.mjs`. If running in a Python-only sandbox without FFmpeg, render directly via `python3 core/scripts/render_python.py` so I receive a playable 1080x1920 MP4 with synced voiceover plus the reusable episode.js config.
5. Generate a 6-panel QC proof sheet and verify the final video before handing it over.
```
