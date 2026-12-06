#!/usr/bin/env python3
"""
Zero-dependency MPEG-1 Layer III (MP3) exact duration, speech pause extractor,
and optional WebVTT caption generator (--vtt).

Reads MPEG side-information `global_gain` fields directly from the bitstream
so no FFmpeg, librosa, or PCM decoding is required.

Usage:
  python3 core/scripts/analyze_audio.py path/to/voiceover.mp3 [--min-pause 0.45] [--transcript script.txt] [--vtt out.vtt]
"""
import argparse
import json
import numpy as np


def _fmt_vtt_ts(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60.0
    return f"{h:02d}:{m:02d}:{s:06.3f}"


def analyze_mp3(mp3_path: str, min_pause: float = 0.45, percentile: float = 18.0):
    data = open(mp3_path, 'rb').read()
    pos = 0
    if data[:3] == b'ID3':
        sz = ((data[6] & 0x7F) << 21) | ((data[7] & 0x7F) << 14) | ((data[8] & 0x7F) << 7) | (data[9] & 0x7F)
        pos = 10 + sz

    br_tbl = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0]
    sr_tbl = [44100, 48000, 32000, 0]

    ts, gains = [], []
    sr_detected, br_detected, ch_mode_detected = 44100, 128000, 3
    t = 0.0

    while pos + 4 <= len(data):
        b0, b1, b2, b3 = data[pos:pos + 4]
        if b0 == 0xFF and (b1 & 0xE0) == 0xE0:
            ver = (b1 >> 3) & 0x03
            layer = (b1 >> 1) & 0x03
            prot = b1 & 0x01
            br_idx = (b2 >> 4) & 0x0F
            sr_idx = (b2 >> 2) & 0x03
            pad = (b2 >> 1) & 0x01
            ch_mode = (b3 >> 6) & 0x03
            if ver == 3 and layer == 1 and br_idx not in (0, 15) and sr_idx != 3:
                br = br_tbl[br_idx] * 1000
                sr = sr_tbl[sr_idx]
                flen = int(144 * br / sr) + pad
                if flen > 0 and pos + flen <= len(data):
                    si_off = pos + (4 if prot else 6)
                    if ch_mode == 3:
                        si = data[si_off:si_off + 17]
                        bits = int.from_bytes(si, 'big')
                        g0 = (bits >> (136 - 18 - 12 - 9 - 8)) & 0xFF
                        g1 = (bits >> (136 - 77 - 12 - 9 - 8)) & 0xFF
                    else:
                        si = data[si_off:si_off + 32]
                        bits = int.from_bytes(si, 'big')
                        g0 = (bits >> (256 - 20 - 12 - 9 - 8)) & 0xFF
                        g1 = (bits >> (256 - 138 - 12 - 9 - 8)) & 0xFF
                    ts.append(t)
                    gains.append((g0 + g1) / 2.0)
                    sr_detected, br_detected, ch_mode_detected = sr, br, ch_mode
                    t += 1152 / sr
                    pos += flen
                    continue
        pos += 1

    if not ts:
        raise RuntimeError(f"No valid MPEG-1 Layer III frames found in {mp3_path}")

    ts_arr = np.array(ts)
    gains_arr = np.array(gains)
    smooth = np.convolve(gains_arr, np.ones(6) / 6.0, mode='same')
    thresh = float(np.percentile(smooth, percentile) + 5.0)
    is_sil = smooth < thresh

    pauses = []
    in_s, s0 = False, 0
    for i, s in enumerate(is_sil):
        if s and not in_s:
            in_s, s0 = True, i
        elif not s and in_s:
            in_s = False
            dur = float(ts_arr[i] - ts_arr[s0])
            if dur >= min_pause:
                pauses.append({
                    "start": round(float(ts_arr[s0]), 2),
                    "end": round(float(ts_arr[i]), 2),
                    "duration": round(dur, 2),
                    "mid": round(float((ts_arr[s0] + ts_arr[i]) / 2.0), 2),
                })

    return {
        "file": mp3_path,
        "frames": len(ts),
        "sample_rate": sr_detected,
        "bitrate": br_detected,
        "channels": 1 if ch_mode_detected == 3 else 2,
        "duration": round(t, 2),
        "silence_threshold": round(thresh, 2),
        "pauses": pauses,
    }


def write_vtt(lines, duration: float, pauses: list, out_vtt_path: str):
    """Generates WebVTT cues snapping word-proportional estimates to nearest speech pause."""
    total_w = max(1, sum(len(ln.split()) for ln in lines))
    pause_mids = [p["mid"] for p in pauses]
    boundaries = [0.0]
    cum = 0
    for ln in lines[:-1]:
        cum += len(ln.split())
        est = cum / total_w * duration
        # Snap to nearest real speech pause within +/- 1.5s if available
        best = est
        if pause_mids:
            nearest = min(pause_mids, key=lambda m: abs(m - est))
            if abs(nearest - est) <= 1.5 and nearest > boundaries[-1] + 0.2:
                best = nearest
        boundaries.append(round(best, 3))
    boundaries.append(round(duration, 3))

    out = ["WEBVTT", ""]
    for idx, ln in enumerate(lines):
        out.append(str(idx + 1))
        out.append(f"{_fmt_vtt_ts(boundaries[idx])} --> {_fmt_vtt_ts(boundaries[idx + 1])}")
        out.append(ln)
        out.append("")
    with open(out_vtt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def main():
    ap = argparse.ArgumentParser(description="Extract exact duration, speech pauses, and optional WebVTT from an MP3 narration file.")
    ap.add_argument("mp3", help="Path to MP3 voiceover file")
    ap.add_argument("--min-pause", type=float, default=0.45, help="Minimum pause duration in seconds (default: 0.45)")
    ap.add_argument("--transcript", help="Optional path to plain-text script (one sentence/beat per line)")
    ap.add_argument("--vtt", help="Optional output WebVTT path (requires --transcript)")
    ap.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = ap.parse_args()

    res = analyze_mp3(args.mp3, min_pause=args.min_pause)
    if args.vtt:
        if not args.transcript:
            raise SystemExit("[ERROR] --vtt requires --transcript <script.txt>")
        lines = [ln.strip() for ln in open(args.transcript, encoding='utf-8') if ln.strip()]
        write_vtt(lines, res['duration'], res['pauses'], args.vtt)
        if not args.json:
            print(f"Wrote WebVTT captions ({len(lines)} cues) -> {args.vtt}\n")

    if args.json:
        print(json.dumps(res, indent=2))
        return

    print(f"File:     {res['file']}")
    print(f"Duration: {res['duration']:.2f}s ({int(res['duration']//60)}:{res['duration']%60:05.2f}) | {res['sample_rate']} Hz | {res['bitrate']//1000} kbps | {'mono' if res['channels']==1 else 'stereo'}")
    print(f"Detected {len(res['pauses'])} speech pauses (>= {args.min_pause:.2f}s):\n")
    for idx, p in enumerate(res['pauses'], 1):
        print(f"  {idx:2d}. {p['start']:6.2f}s .. {p['end']:6.2f}s  (dur={p['duration']:.2f}s, cut_mid={p['mid']:6.2f}s)")

    if args.transcript:
        lines = [ln.strip() for ln in open(args.transcript, encoding='utf-8') if ln.strip()]
        total_w = max(1, sum(len(ln.split()) for ln in lines))
        cum = 0
        print(f"\nWord-Proportional Transcript Estimate ({total_w} words, {total_w/res['duration']*60:.1f} WPM):\n")
        for idx, ln in enumerate(lines, 1):
            w = len(ln.split())
            t0 = cum / total_w * res['duration']
            cum += w
            t1 = cum / total_w * res['duration']
            print(f"  L{idx:02d} | {t0:6.2f}s -> {t1:6.2f}s | {ln[:72]}")


if __name__ == "__main__":
    main()
