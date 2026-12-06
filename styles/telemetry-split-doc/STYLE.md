# Visual Style & Design System (`telemetry-split-doc`)

All visual tokens below were measured directly across three broadcast telemetry vertical documentary reels (`1080x1920`, `9:16`, `30fps`) and serve as **immutable style invariants** unless the user explicitly asks to rebrand the palette.

## 1. Color Tokens

| Token | Hex | RGB | Semantic Role |
| :--- | :--- | :--- | :--- |
| `--bg` | `#080D15` | `8, 13, 21` | Master canvas, Zone 1 masthead, Zone 3 telemetry backdrop |
| `--card-bg` | `#0D1422` | `13, 20, 34` | Unselected roster cards, step boxes, inactive poll/verdict columns |
| `--grid` | `#10171F` | `16, 23, 31` | Subtle `40px x 40px` engineering coordinate mesh (Zone 3 / telemetry decks only) |
| `--divider` | `#1E293B` | `30, 41, 59` | Crisp `1px` cell borders separating zones and `z2_split` halves |
| `--orange` | `#FD591E` | `253, 89, 30` | Primary signal accent (`#F8581B`-`#FD591E`): hook line 2, active progress bar, tension titles, active poll/verdict flood-fill, solid milestone slab, `DATA` pill bullet |
| `--red` | `#EF4444` | `239, 68, 68` | Critical failures: strikeout `X` overlays, `-2 deg` tilted stamps, slashed myths, low-fuel bars, signal flatline |
| `--green` | `#22C55E` | `34, 197, 94` | Positive deltas, copper-flame/pass indicators, re-acquired signals, verified checkmarks |
| `--blue` | `#38BDF8` | `56, 189, 248` | Orbital/atmosphere glows, altitude callouts, live telemetry waveform, water/cryo gauges, `ONBOARD` badge square |
| `--amber` | `#F59E0B` | `245, 158, 11` | Archival, eyewitness/reported, and `WHAT IF` hypothetical source squares; caution gauges |
| `--white` | `#FFFFFF` | `255, 255, 255` | Primary display headlines, big odometer numerals, primary pill source name |
| `--muted` | `#8B95A5` | `139, 149, 165` | Secondary eyebrows, dates, pill descriptors, axis labels, attributions |
| `--slate` | `#94A3B8` | `148, 163, 184` | Official agency/footage source pill square (`NASA`, `SPACEX`, `FILM`, `PHOTO`, `ANIMATION`) |

## 2. Typography System

* **Display & Hero Numerals:** Heavy geometric neo-grotesk in **ALL CAPS** (`Inter` 800/900 in Playwright; `NotoSans-Black` / `DejaVuSans-Bold` in Python fallback).
  * Single-line chapter title: `66px`, line-height `1.05`, tracking `-0.025em`.
  * Two-line cold open hook: `52px-56px`, line-height `1.08`.
  * Odometer / multiplier / hero stat: `96px-128px`, `font-variant-numeric: tabular-nums` so rolling integers never jitter horizontally.
* **Eyebrows, Badges, Axis Labels & Telemetry Readouts:** Crisp uppercase monospace (`IBM Plex Mono` 500/600/700 in Playwright; `NotoSansMono-Bold` in Python fallback).
  * Zone 1 Eyebrow: `23px-24px`, tracking `+0.14em`.
  * Source Credit Pill: `17px`, tracking `+0.08em`.
  * Zone 3 Sub-labels & Attributions: `18px-26px`.
* **Zero Generic Subtitles:** Never render karaoke/TikTok word-by-word captions across the video. Zone 3 procedural motion graphics *are* the visual script.

## 3. Source Credit Pill Anatomy

Every media panel (Zone 2, both halves of `z2_split`, and Zone 4) and every telemetry deck carries a top-left translucent HUD pill inset `16px` from top and left:

```text
+--------------------------------------------------+
| [10x10 SQ]  BOLD WHITE SOURCE   MUTED DESCRIPTOR |
+--------------------------------------------------+
```

* Fill: `rgba(8, 13, 21, 0.88)` with `1px solid rgba(255, 255, 255, 0.08)`.
* Height: `36px`, padding `7px 14px`.
* Bullet square `badgeType` encodes authority:
  * `nasa` / `film` (`#94A3B8`): Official contemporary agency footage, CGI, SpaceX/NASA feeds, or clean photos.
  * `onboard` (`#38BDF8`): Onboard spacecraft telemetry or vehicle-mounted camera perspective.
  * `archive` / `hypothetical` (`#F59E0B`): Historical archival photography, unverified/reported clips, or `WHAT IF` scenario schematics.
  * `data` / `poll` (`#FD591E`): Procedural telemetry canvas (`DATA <CATEGORY>`) or closing audience poll (`YOU PICK ONE`).

## 4. Motion Grammar & Transitions

* **Easing Curve:** Exponential ease-out (`cubic-bezier(0.16, 1, 0.3, 1)` / `1 - 2^(-10t)`). Never use bouncy overshoot or soft cross-dissolves.
* **Scene Media Transitions:** Crisp `0.28s` left-to-right hard horizontal mask wipe (`clip-path: inset(0 X% 0 0)`).
* **Still Photo Motion:** Subtle continuous Ken Burns drift (`1.00 -> 1.07` or `1.06 -> 1.00`), anchored explicitly to the subject (`pos: "50% 24%"` for portraits, `"50% 22%"` for high-horizon parachutes).
* **Alert Stamps & Quote Boxes:** Rotated `-2 deg`, double-bordered red stamp (`NO LANDING`, `BORN OUT OF FAILURE`) or crisp white-bordered quote box (`HEADLINES: "HALF-SUCCESS"`).
* **Milestone Slabs & Polls:** Full-bleed `#FD591E` orange flood-fill with inverted `#080D15` black type on peak moments (`orange_banner`) and sequential 2-column (`binary_verdict`) or 3-column (`triple_poll`) endings.

## 5. Audio & Procedural SFX Layering

* **Narration:** Primary voiceover track at `0 dB` (`volume=1.0`).
* **Procedural UI SFX (`sfx.mjs`):** Mixed cleanly at `-9 dB` (`volume=0.35`) underneath narration:
  * `woosh`: Low filtered sub-sweep (`160 Hz -> 48 Hz`, `0.42s`) on cold open / major visual wipes.
  * `chapter`: Sub-sweep + crisp `1180 Hz` telemetry tick on chapter/reason transitions.
  * `ping`: Clean `1560 Hz -> 1520 Hz` radar ping (`0.14s`) on quote reveals, milestone locks, and tributes.
  * `click`: Short mechanical `920 Hz -> 420 Hz` UI tick (`0.05s`) on bar/stat/checklist reveals.
  * `stamp`: Low percussive thud (`120 Hz -> 38 Hz`) on tilted stamp slaps or orange slab impacts.
  * `alert`: Two-pulse descending warning tone (`520 -> 440 Hz`, `440 -> 390 Hz`) on failures, aborts, or signal loss.
