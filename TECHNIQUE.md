# TECHNIQUE.md -- Rendering Engines, Audio Sync & Delivery Pipeline

This repository ships with **two synchronized rendering engines** that share the same visual specification and `1080x1920` 4-zone geometry:

## 1. Primary Engine: Headless Chromium (Playwright) + FFmpeg (`core/scripts/render.mjs`)
Best for local machines, CI runners, and Claude Code / Gemini CLI environments with Node 18+ and `ffmpeg`.

* **How it works:**
  1. Verifies every media path referenced in `episode.js`.
  2. Runs `core/scripts/sfx.mjs` to synthesize a frame-accurate 44.1 kHz 16-bit WAV track containing procedural UI clicks, radar pings, alert pulses, and transition sub-wooshes aligned to every scene start.
  3. Starts an internal localhost HTTP server with **HTTP Byte-Range (`206 Partial Content`)** support so Chromium can seek `<video>` elements deterministically frame-by-frame.
  4. Launches headless Chromium at `1080x1920` (`deviceScaleFactor: 1`), loads `core/engine/index.html?render=1`, waits for `document.fonts.ready`, and calls `window.renderAt(t)` for every frame `i / FPS`.
  5. Pipes lossless PNG screenshots directly into `ffmpeg` stdin, encoding `libx264` (`-crf 18`, `-pix_fmt yuv420p`, `+faststart`) and mixing the voiceover (`1.0`) + SFX (`0.35`) into `192k` AAC audio.
* **Commands:**
  ```bash
  npm run preview                                               # Live audio preview + [T] beat logger
  node core/scripts/render.mjs --episode=path/to/episode.js     # 1080x1920 @ 30fps H.264/AAC MP4
  node core/scripts/render.mjs --episode=path/to/episode.js --draft               # Fast 12fps ultrafast iteration
  node core/scripts/render.mjs --episode=path/to/episode.js --captions=script.vtt # Mux WebVTT mov_text captions
  node core/scripts/render.mjs --episode=path/to/episode.js --fps=60 --crf=17
  ```

## 2. Fallback Engine: Pure Python (`core/scripts/render_python.py`)
Designed specifically for sandboxed AI environments (such as cloud Python interpreters) where Node.js, Playwright, and the `ffmpeg` CLI binary are not installed.

* **How it works:**
  1. Uses `PIL` (`NotoSans-Black`, `NotoSansMono-Bold`) + `OpenCV` (`cv2`) to render pixel-matched `1080x1920` frames with `0.28s` hard wipes, Ken Burns zoom, translucent RGBA HUD pills, `-2 deg` tilted alert stamps, and sequential video stream decoding.
  2. Prefers H.264 (`avc1`) when OpenCV is built with OpenH264 (`opencv-contrib-python` ships this codec on most platforms) and falls back cleanly to `mp4v` (`~15 fps` render throughput on CPU).
  3. **Pure-Python ISO-BMFF MP4/MP3 Muxer:** Parses raw MPEG-1 Layer III frames from the voiceover MP3, appends an audio `mdat` box, constructs valid `tkhd`, `mdia`, `mp4a`, `esds` (`0x6B`), `stts`, `stsc`, `stsz`, and `stco` atoms, and merges them into the `moov` box--producing a verified dual-stream `.mp4` with zero external muxing binaries.
* **Social Platform Re-Encode (Optional):**
  If rendering via the Python `mp4v` fallback and uploading to Instagram Reels / YouTube Shorts / TikTok, transcode to H.264 + AAC in one command:
  ```bash
  ffmpeg -i output.mp4 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart output_h264.mp4
  ```

## 3. Zero-Dependency MP3 Pause Extraction (`core/scripts/analyze_audio.py`)
Parses the MPEG-1 Layer III side-information `global_gain` fields directly from the MP3 bitstream to detect every natural speech pause (`>= 0.25s` and `>= 0.45s`) and exact track duration (`0.01s` precision) without decoding PCM or requiring `ffmpeg`/`librosa`.

---

Developed and maintained by Space Insight Org.
