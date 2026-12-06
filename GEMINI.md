# GEMINI.md -- Gemini CLI & Sandbox Entry Point

Canonical production contract lives in [AGENTS.md](AGENTS.md) and [.claude/skills/telemetry-split-doc/SKILL.md](.claude/skills/telemetry-split-doc/SKILL.md).

**Gemini-specific notes:**
* **Local / Gemini CLI (Node + FFmpeg present):** Use `make verify` and `make render` (Playwright + FFmpeg H.264/AAC + procedural UI SFX).
* **Sandboxed Python environment (no Node/FFmpeg):** Use `python3 core/scripts/analyze_audio.py` + `python3 core/scripts/render_python.py` to render `1080x1920` MP4s with direct ISO-BMFF MP3 muxing.
* Always verify the rendered `.mp4` stream dimensions, frame count, and duration before delivering.

---

Developed and maintained by Space Insight Org.
