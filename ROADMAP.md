# Roadmap

Upcoming milestones deferred intentionally out of the V1.1 Hardening Pass to keep the `episode.js` data contract stable:

## V1.2 -- Engine Parity & Manifests
* **Shared Viz Manifest (`core/engine/viz_specs.json`):** Declarative schema for each module's required fields and animation phases so both Playwright and Python iterate a single manifest rather than 28 separate branches.
* **Cross-Engine CI Golden Comparison:** Extend `tests/golden/run_golden.py` in GitHub Actions to render both Playwright and Python frames and assert cross-engine pHash Hamming distance directly.
* **Cross-Platform CI Matrix:** Expand GitHub Actions beyond Linux to macOS and Windows runners if demand warrants.

## V1.3 -- Multi-Aspect Content Leverage
* **Multi-Aspect Layout Descriptors (`core/engine/layouts/9x16.json`, `16x9.json`, `1x1.json`):** Render YouTube widescreen (`1920x1080`) and Instagram square (`1080x1080`) variants from the exact same `episode.js` with zero per-episode rework.

---

Developed and maintained by Space Insight Org.
