# Claude / Claude Code Episode Production Prompt

Copy and paste this prompt inside Claude Code (standing in the repo root) or Claude with the `telemetry-split-doc` skill enabled:

```text
Use the telemetry-split-doc skill to produce a complete 1080x1920 vertical broadcast-telemetry documentary reel for this topic.

Topic: <INSERT TOPIC TITLE>
Project folder: films/<topic-slug>/
Voiceover audio: films/<topic-slug>/assets/<voiceover.mp3>
Raw visual assets: films/<topic-slug>/assets/

Follow the exact production contract in .claude/skills/telemetry-split-doc/SKILL.md and AGENTS.md:
1. Inspect every uploaded image and sample every video clip to locate clean, text-free sub-clips (discard duplicates or off-topic files and list what you kept vs. discarded). Note strong pairs for 50/50 `z2_split` contrasts.
2. Run `python3 core/scripts/analyze_audio.py` on the voiceover MP3 to get exact duration and real speech pause timestamps.
3. Author `films/<topic-slug>/episode.js` following STYLE.md, LAYOUT_GRID.md, and MOTION_MODULES.md -- use a `cold_open_full` or `hook_full` opener, 4-6 numbered chapter/reason parts, elastic `splitY` / `z2_split` / `double_deck` / `orange_banner` grid breaks, and a `binary_verdict` or `triple_poll` closing card. Cross-check every on-screen stat against the spoken audio.
4. Validate with `node core/scripts/verify_episode.mjs --episode=films/<topic-slug>/episode.js`.
5. Render the broadcast 1080x1920 H.264/AAC MP4 with procedural UI SFX via `node core/scripts/render.mjs --episode=films/<topic-slug>/episode.js`.
6. Generate a 6-panel QC sheet with `python3 core/scripts/make_proof_sheet.py` and verify the final MP4 dimensions, duration, and audio track before delivering.
```
