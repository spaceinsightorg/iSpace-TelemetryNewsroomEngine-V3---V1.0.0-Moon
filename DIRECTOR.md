# DIRECTOR.md -- Editorial Direction, Pacing & Self-Checks (V1.0.0 "Moon")

This guide defines how to **direct** a Telemetry Split-Doc film so it feels like a tightly edited investigative or engineering broadcast piece rather than a slideshow.

## 1. Narrative Architectures (90s - 180s Vertical Format)
* **Documentary Investigation (4-6 Parts):** Cold open contradiction (`cold_open_full` or `hook_full`) -> numbered `PART 1 OF N` chapters -> technical crisis (`double_deck` or `engine_cluster` + `step_bars`) -> peak milestone (`orange_banner` at `splitY: 1335`) -> 2-column debate (`binary_verdict`).
* **Engineering Listicle (6 Reasons / Stages):** Cold open (`cold_open_full`) -> `multiplier_compare` + `roadmap_grid` teasing the 6 items (flood-filling the hook item orange) -> `REASON 1 OF 6` through `REASON 6 OF 6` using visual physics proofs (`energy_grid`, `thermal_meter`, `orbit_loop`, `altitude_scale`) -> 3-column audience poll (`triple_poll`).

## 2. Visual Parallels & Grid-Break Discipline
* **Use `z2_split` for instant contrast:** Put two opposing states side by side in Zone 2 (`BOOSTER 22 WRECK` | `SHIP 42 SAVED`, `ONE TILE` | `FULL HEAT SHIELD`, `DART` | `SKYDIVER`), keeping each pill concise so it fits cleanly inside `540px`.
* **Use elastic `splitY` intentionally:** Pull the divider up (`838..931`) when Zone 3 carries a dense schematic (`roadmap_grid`, `energy_grid`, `engine_cluster`); push it down (`1241..1335`) when Zone 2 carries dramatic vertical footage or when Zone 3 is a punchy solid-orange milestone slab (`orange_banner`).
* **Ground Zone 4 meaningfully:** Pair archival history against modern counterparts (e.g., 1970 vs. 2026 splashdowns) or interior human context against exterior hardware.

## 3. Pre-Render Director Self-Check Checklist
- [ ] **No duplicate or fake assets:** Every photo is authentic to the event; zero movie props or unrelated stock images.
- [ ] **Clean video sub-clips:** Every `clipStart` has been frame-checked for zero baked-in YouTube titles or lower-thirds.
- [ ] **Voiceover-to-graphic number parity:** Every counter, triplet, and bar matches the exact spoken narration.
- [ ] **Eye-level portrait framing:** Every human subject has explicit `pos`/`ay` (`0.22-0.28`) so no heads are clipped.
- [ ] **Exact audio sync:** `EPISODE.duration` equals measured MP3 duration to `0.01s`; closing verdict/poll flips land on the exact spoken contrast.

---

Developed and maintained by Space Insight Org.
