#!/usr/bin/env bash
set -euo pipefail

echo "=== Telemetry Split-Doc V1.1 Environment Check ==="
for cmd in node npm ffmpeg ffprobe python3; do
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "  [OK] $cmd -> $(command -v "$cmd")"
  else
    echo "  [MISSING] $cmd"
  fi
done

if command -v npm >/dev/null 2>&1; then
  echo ""
  echo "Installing Node dependencies (playwright + ajv) & Chromium..."
  npm install
  npx playwright install chromium
fi

if command -v curl >/dev/null 2>&1; then
  echo ""
  bash "$(dirname "$0")/fetch_fonts.sh"
fi

echo ""
echo "Setup complete. Verify the runnable 10-second demo with:"
echo "  make verify E=examples/demo-minimal/episode.js"
echo "  make render E=examples/demo-minimal/episode.js O=demo_out.mp4"
