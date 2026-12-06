# Self-Hosted Fonts (SIL Open Font License 1.1)

To guarantee exact cross-engine font parity between Playwright (Chromium) and Python (`Pillow`), both engines load TTFs from this directory first:

1. **Bundled offline fallback (included):** `NotoSans-Black.ttf`, `NotoSans-Bold.ttf`, `NotoSansMono-Bold.ttf`, `NotoSansMono-Medium.ttf` (SIL-OFL 1.1).
2. **Preferred editorial pairing (fetched by `make setup` / `bash core/scripts/fetch_fonts.sh`):** `Inter-Black.ttf`, `Inter-Bold.ttf`, `IBMPlexMono-Bold.ttf`, `IBMPlexMono-Medium.ttf` (SIL-OFL 1.1).

Once fetched, both `core/engine/index.html` (`@font-face`) and `core/scripts/render_python.py` (`find_font`) automatically prioritize Inter and IBM Plex Mono with zero configuration changes.
