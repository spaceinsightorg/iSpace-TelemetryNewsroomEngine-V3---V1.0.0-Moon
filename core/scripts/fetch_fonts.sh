#!/usr/bin/env bash
set -euo pipefail
FONT_DIR="$(cd "$(dirname "$0")/../assets/fonts" && pwd)"
mkdir -p "$FONT_DIR"

fetch_if_missing() {
  local name="$1"
  local url="$2"
  if [ ! -f "$FONT_DIR/$name" ]; then
    echo "  Fetching $name..."
    curl -fsSL "$url" -o "$FONT_DIR/$name" || echo "  [WARN] Could not fetch $name (offline? Falling back to bundled SIL-OFL Noto fonts)."
  fi
}

echo "Checking self-hosted Inter + IBM Plex Mono TTFs in $FONT_DIR..."
fetch_if_missing "Inter-Black.ttf"       "https://github.com/google/fonts/raw/main/ofl/inter/static/Inter_28pt-Black.ttf"
fetch_if_missing "Inter-Bold.ttf"        "https://github.com/google/fonts/raw/main/ofl/inter/static/Inter_28pt-Bold.ttf"
fetch_if_missing "IBMPlexMono-Bold.ttf"  "https://github.com/google/fonts/raw/main/ofl/ibmplexmono/IBMPlexMono-Bold.ttf"
fetch_if_missing "IBMPlexMono-Medium.ttf" "https://github.com/google/fonts/raw/main/ofl/ibmplexmono/IBMPlexMono-Medium.ttf"
