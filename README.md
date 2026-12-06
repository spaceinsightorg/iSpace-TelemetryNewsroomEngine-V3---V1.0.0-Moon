# Telemetry Split-Doc V1.1

**Developer:** [Space Insight Org](https://github.com/daddyjonas125)

> **A complete, code-rendered `9:16` (`1080x1920`) vertical broadcast-telemetry documentary & engineering explainer studio + Agent Skill for Claude Code, Claude, and Gemini.**

Telemetry Split-Doc turns any voiceover MP3 plus raw archival images and video clips into a broadcast-grade vertical documentary or engineering reel -- entirely in deterministic HTML/SVG/CSS/JS (or pure Python fallback), with **zero video-generation models**.

---

## What's Inside V1.1

* **Elastic 4-Zone Vertical Telemetry Grid (`1080x1920`):**
  1. **Zone 1 (`0-359px`):** Safe-area header masthead, uppercase eyebrow, display headline, and live N-segment progress bar (4, 6, or any chapter count).
  2. **Zone 2 (`368..splitY-9`):** Primary A-roll video, Ken Burns still, or **`z2_split` 50/50 side-by-side footage** with independent top-left translucent source credit pills.
  3. **Zone 3 (`splitY..1573`):** `#080D15` backdrop with `40px` `#10171F` coordinate mesh and **28 voice-synced procedural SVG/Canvas modules** (plus full-bleed `#FD591E` solid-orange milestone slabs).
  4. **Zone 4 (`1582-1920px`):** Grounding context strip / historical parallel visual with matching source pill.
* **5 Structural Layout Modes + Elastic `splitY`:** `standard` (with optional per-scene `splitY` from `760..1380`), `cold_open_full` (flush `368-1920`), `hook_full` (`368-1573`), `tall_media`, and `double_deck` (dual stacked telemetry decks).
* **28 Built-In Procedural Motion Primitives:**
  * *Narrative & Polls (8):* `crew_roster`, `quote_timeline`, `quote_card`, `viewfinder_tribute`, `orange_banner`, `strikethrough_reframe`, `binary_verdict`, `triple_poll`.
  * *Crisis & Diagnostics (6):* `crossed_failure`, `survival_gauges`, `signal_loss`, `free_return_arc`, `checklist_stamp`, `proximity_fuel`.
  * *Quantitative & Records (7):* `odometer_stamp`, `gap_bar`, `record_surpass`, `lifespan_bar`, `stat_triplet`, `multiplier_compare`, `line_chart`.
  * *Engineering & Listicle (7):* `roadmap_grid`, `step_bars`, `energy_grid`, `thermal_meter`, `orbit_loop`, `engine_cluster`, `altitude_scale`.
* **Exact Audio Beat Sync:** Zero-dependency MPEG-1 Layer III pause extractor (`core/scripts/analyze_audio.py`) reads real speech pauses directly from your MP3 bitstream.
* **Dual Render Pipeline:**
  * **Primary:** Headless Chromium (`Playwright`) -> `FFmpeg` H.264/AAC (`30`/`60fps`) + procedural telemetry UI SFX (`woosh`, `chapter`, `ping`, `click`, `alert`, `stamp`).
  * **Fallback:** Pure Python (`Pillow` + `OpenCV` + built-in ISO-BMFF MP4/MP3 muxer) for cloud/sandboxed environments with no Node or `ffmpeg`.

---

## Installation & Agent Integration

### Option 1 -- Claude Code Plugin / Skill (Recommended)
```bash
git clone https://github.com/daddyjonas125/telemetry-split-doc.git
cd telemetry-split-doc
bash core/scripts/setup.sh
```
Claude Code automatically reads `CLAUDE.md` and `.claude/skills/telemetry-split-doc/SKILL.md`. You can also install it globally as a Claude Code plugin:
```bash
claude plugin marketplace add daddyjonas125/telemetry-split-doc
claude plugin install telemetry-split-doc@telemetry-split-doc-marketplace
```

### Option 2 -- Claude.ai / Cursor / Codex Skill Upload
Upload **`telemetry-split-doc-claude-skill-v1.1.0.zip`** directly into Claude.ai Skills settings or drop `.claude/skills/telemetry-split-doc/` into any Agent Skills workspace.

### Option 3 -- Gemini / Gemini CLI
Open the repo in Gemini CLI (reads `GEMINI.md` and `AGENTS.md`) or attach the repo ZIP with `core/prompts/gemini_episode_prompt.md`. Uses `render.mjs` locally or `render_python.py` automatically in Python-only sandboxes.

---

## Quick Start: 10-Second Demo in Under 5 Minutes

`examples/demo-minimal/` ships with bundled CC0 audio, still, and clip assets so you can verify your setup immediately:

```bash
make setup
make verify E=examples/demo-minimal/episode.js
make render E=examples/demo-minimal/episode.js O=demo_out.mp4
# Fast iteration draft mode (12fps, ultrafast, no SFX):
make render-draft E=examples/demo-minimal/episode.js O=demo_draft.mp4
```

Preview shortcuts: `[Space]` Play/Pause, `[N]`/`[P]` Next/Prev Scene, `[S]` Safe-Area & `splitY` Overlay, `[T]` Log Beat Mark, `[E]` Export `beat_marks.json`.

## Render a New Episode in 4 Commands

```bash
# 1. Install dependencies (Node 18+, ffmpeg, Python 3.9+)
npm install && npx playwright install chromium && pip install -r requirements.txt

# 2. Extract exact MP3 pauses & verify your episode config
python3 core/scripts/analyze_audio.py films/<topic>/assets/voiceover.mp3
node core/scripts/verify_episode.mjs --episode=films/<topic>/episode.js

# 3. Preview live in browser with real audio ([Space] Play, [N]/[P] Scene, [T] Log Timestamp)
npm run preview
# Open: http://localhost:4173/core/engine/index.html?episode=/films/<topic>/episode.js

# 4. Render 1080x1920 H.264/AAC MP4 with synthesized telemetry SFX
node core/scripts/render.mjs --episode=films/<topic>/episode.js --out=films/<topic>/final.mp4
```

*(Python-only sandbox fallback: `python3 core/scripts/render_python.py --episode=films/<topic>/episode_python.json --out=films/<topic>/final.mp4`)*

---

## Repository Structure

```text
telemetry-split-doc/
|-- README.md / CHANGELOG.md           # Documentation & V1.0.0 "Moon" release notes
|-- AUTHORS / NOTICE / LICENSE         # Space Insight Org attribution & MIT license
|-- CLAUDE.md / GEMINI.md / AGENTS.md  # Auto-loaded agent instructions
|-- DIRECTOR.md / TECHNIQUE.md         # Editorial & dual-engine manuals
|-- package.json / requirements.txt    # Dependencies & npm scripts
|-- .claude-plugin/
|   |-- plugin.json                    # Claude Code plugin manifest (V1.0.0)
|   `-- marketplace.json               # Marketplace manifest
|-- .claude/skills/telemetry-split-doc/
|   |-- SKILL.md                       # Strict spec-compliant Agent Skill (V1.0.0)
|   `-- references/
|       |-- STYLE.md                   # Exact color, type, badge & wipe invariants
|       |-- LAYOUT_GRID.md             # 5 layouts, elastic splitY & z2_split specs
|       |-- MOTION_MODULES.md          # Catalog of all 28 Zone 3 viz modules
|       `-- PRODUCTION_STEPS.md        # 7-step deterministic agent checklist
|-- styles/telemetry-split-doc/
|   |-- style.json                     # Machine-readable design tokens
|   |-- STYLE.md                       # Style sheet
|   `-- DEMO.md                        # Reference episode breakdown
|-- core/
|   |-- engine/
|   |   |-- index.html                 # Universal 1080x1920 HTML/SVG/JS engine
|   |   `-- episode.schema.json        # Episode JSON schema
|   |-- scripts/
|   |   |-- render.mjs                 # Playwright + FFmpeg H.264/AAC renderer
|   |   |-- sfx.mjs                    # Procedural UI SFX synthesizer
|   |   |-- verify_episode.mjs         # Schema, layout, viz & z2_split checker
|   |   |-- analyze_audio.py           # Zero-FFmpeg MP3 pause extractor
|   |   |-- render_python.py           # Standalone Python renderer + MP4/MP3 muxer
|   |   |-- make_proof_sheet.py        # 6-panel 3x2 visual QC sheet generator
|   |   `-- setup.sh                   # Environment check & installer
|   `-- prompts/
|       |-- claude_episode_prompt.md   # Copy-paste prompt for Claude
|       `-- gemini_episode_prompt.md   # Copy-paste prompt for Gemini
`-- examples/
    |-- artemis-ii/                    # Complete 2:58.13 space-history reference
    |-- engineering-explainer/         # Complete investigative & engineering showcase
    `-- starter-template/              # Blank annotated starter scaffold
```

## License

MIT License -- Copyright (c) 2026 Space Insight. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
