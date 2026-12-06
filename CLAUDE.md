# CLAUDE.md -- Claude Code Entry Point

Canonical production contract lives in [AGENTS.md](AGENTS.md) and [.claude/skills/telemetry-split-doc/SKILL.md](.claude/skills/telemetry-split-doc/SKILL.md).

**Claude-specific notes:**
* Place every new episode in `films/<topic-slug>/` with `assets/` and `episode.js`; never overwrite `examples/`.
* Always run `make verify E=films/<topic-slug>/episode.js` before rendering; use `make render-draft` for fast pacing passes and `make render` for final H.264/AAC delivery.
* For new schematic types, extend `renderViz()` in `core/engine/index.html` and mirror in `core/scripts/render_python.py` without changing existing module contracts.

---

Developed and maintained by Space Insight Org.
