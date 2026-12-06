#!/usr/bin/env python3
"""
Extracts 6 evenly spaced QC frames directly from a rendered MP4 (or samples 6 beats)
into a crisp 3x2 visual proof sheet PNG for Director inspection.

Usage:
  python3 core/scripts/make_proof_sheet.py --video Artemis_II_Apollo_13_Record_Reel.mp4 --out proof_qc.png
"""
import argparse
import cv2
from PIL import Image, ImageDraw, ImageFont


def make_video_qc(video_path: str, out_png: str, times=None):
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    dur = n_frames / fps

    if not times:
        times = [dur * f for f in (0.04, 0.22, 0.42, 0.64, 0.80, 0.98)]

    tw, th, pad = 360, 640, 20
    sheet = Image.new('RGB', (tw * 3 + pad * 4, th * 2 + pad * 3 + 48), (4, 6, 10))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 16), f"VISUAL PROOF QC // {video_path} ({dur:.2f}s @ {fps:.1f}fps)", fill=(255, 255, 255))

    for idx, sec in enumerate(times[:6]):
        cap.set(cv2.CAP_PROP_POS_FRAMES, min(n_frames - 1, int(sec * fps)))
        ok, fr = cap.read()
        if not ok:
            continue
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((tw, th), Image.LANCZOS)
        c, r = idx % 3, idx // 3
        x, y = pad + c * (tw + pad), 48 + pad + r * (th + pad)
        sheet.paste(im, (x, y))
        d.rectangle([x - 1, y - 1, x + tw, y + th], outline=(45, 58, 78), width=2)
        d.rectangle([x + 6, y + th - 26, x + 92, y + th - 6], fill=(8, 13, 21))
        d.text((x + 12, y + th - 22), f"t={sec:5.1f}s", fill=(248, 88, 27))

    cap.release()
    sheet.save(out_png, optimize=True)
    print(f"Saved 6-panel QC proof sheet: {out_png}")


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--video', required=True, help='Rendered MP4 video path')
    ap.add_argument('--out', default='proof_sheet.png', help='Output PNG path')
    ap.add_argument('--times', nargs='*', type=float, help='Optional 6 timestamps in seconds')
    args = ap.parse_args()
    make_video_qc(args.video, args.out, args.times)
