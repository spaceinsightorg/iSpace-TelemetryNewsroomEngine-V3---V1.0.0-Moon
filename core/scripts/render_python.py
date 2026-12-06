#!/usr/bin/env python3
"""
Standalone Python Fallback Renderer + Pure-Python ISO-BMFF MP4/MP3 Muxer.
Features: 5 layouts (standard, hook_full, cold_open_full, tall_media, double_deck),
elastic splitY, 50/50 z2_split dual media, expanded source pills, and all 28 procedural
Zone 3 motion modules -- using ONLY Pillow, NumPy, and OpenCV.

Usage:
  python3 core/scripts/render_python.py --episode examples/artemis-ii/episode_python.json --out final.mp4
"""
import argparse
import glob
import json
import math
import os
import struct
import time
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920

BG      = (8, 13, 21)
BG_BGR  = (21, 13, 8)
GRID    = (16, 23, 31)
DIVIDER = (30, 41, 59)
ORANGE  = (253, 89, 30)
RED     = (239, 68, 68)
GREEN   = (34, 197, 94)
BLUE    = (56, 189, 248)
AMBER   = (245, 158, 11)
WHITE   = (255, 255, 255)
MUTED   = (139, 149, 165)
SLATE   = (148, 163, 184)
CARD_BG = (13, 20, 34)


def hex_to_rgb(h, fallback=WHITE):
    if not isinstance(h, str):
        return tuple(h) if isinstance(h, (list, tuple)) else fallback
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def find_font(candidates):
    for c in candidates:
        if os.path.exists(c):
            return c
    for root in ('/usr/share/fonts', '/System/Library/Fonts', '/Library/Fonts', 'C:\\Windows\\Fonts'):
        if os.path.exists(root):
            hits = glob.glob(os.path.join(root, '**', '*.ttf'), recursive=True)
            if hits:
                return hits[0]
    return None


_REPO_FONTS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'fonts'))

F_BLACK = find_font([
    os.path.join(_REPO_FONTS, 'Inter-Black.ttf'),
    os.path.join(_REPO_FONTS, 'NotoSans-Black.ttf'),
    '/usr/share/fonts/truetype/noto/NotoSans-Black.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/System/Library/Fonts/Supplemental/Arial Black.ttf',
    'C:\\Windows\\Fonts\\ariblk.ttf',
])
F_BOLD = find_font([
    os.path.join(_REPO_FONTS, 'Inter-Bold.ttf'),
    os.path.join(_REPO_FONTS, 'NotoSans-Bold.ttf'),
    '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/System/Library/Fonts/Supplemental/Arial Bold.ttf',
    'C:\\Windows\\Fonts\\arialbd.ttf',
])
F_MBOLD = find_font([
    os.path.join(_REPO_FONTS, 'IBMPlexMono-Bold.ttf'),
    os.path.join(_REPO_FONTS, 'NotoSansMono-Bold.ttf'),
    '/usr/share/fonts/truetype/noto/NotoSansMono-Bold.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',
    '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf',
    '/System/Library/Fonts/Menlo.ttc',
    'C:\\Windows\\Fonts\\consolab.ttf',
])
F_MREG = find_font([
    os.path.join(_REPO_FONTS, 'IBMPlexMono-Medium.ttf'),
    os.path.join(_REPO_FONTS, 'NotoSansMono-Medium.ttf'),
    '/usr/share/fonts/truetype/noto/NotoSansMono-Medium.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
    F_MBOLD,
])

_font_cache = {}
def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size) if path else ImageFont.load_default()
    return _font_cache[key]


def clamp(v, a=0.0, b=1.0): return a if v < a else (b if v > b else v)
def ease_out_expo(t):
    t = clamp(t)
    return 1.0 if t >= 1.0 else 1.0 - (2.0 ** (-10.0 * t))
def ease_out_cubic(t):
    t = clamp(t)
    return 1.0 - ((1.0 - t) ** 3)
def lerp(a, b, t): return a + (b - a) * clamp(t)
def blend_col(c1, c2, t):
    t = clamp(t)
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
def fmt_num(n, dec=0):
    return f"{n:,.{dec}f}" if dec > 0 else f"{int(round(n)):,}"


def bezier_pts(p0, p1, p2, p3, n=55):
    pts = []
    for i in range(n + 1):
        u = i / n
        mu = 1.0 - u
        x = (mu**3)*p0[0] + 3*(mu**2)*u*p1[0] + 3*mu*(u**2)*p2[0] + (u**3)*p3[0]
        y = (mu**3)*p0[1] + 3*(mu**2)*u*p1[1] + 3*mu*(u**2)*p2[1] + (u**3)*p3[1]
        pts.append((x, y))
    return pts

FREE_RETURN_PTS = (
    bezier_pts((220, 322), (430, 165), (735, 175), (888, 272), 55) +
    bezier_pts((888, 272), (962, 318), (962, 362), (888, 412), 30)[1:] +
    bezier_pts((888, 412), (735, 505), (430, 500), (220, 350), 55)[1:]
)


def make_grid_base(w, h):
    im = Image.new('RGB', (w, h), BG)
    d = ImageDraw.Draw(im)
    for gx in range(0, w, 40):
        d.line([(gx, 0), (gx, h)], fill=GRID, width=1)
    for gy in range(0, h, 40):
        d.line([(0, gy), (w, gy)], fill=GRID, width=1)
    return im


def make_tilted_stamp(text, w=360, h=64, border_col=RED, fill_alpha=32, font_sz=32):
    im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([20, 20, 20 + w, 20 + h], fill=(*border_col, fill_alpha), outline=(*border_col, 255), width=4)
    d.rectangle([26, 26, 20 + w - 6, 20 + h - 6], outline=(*border_col, 140), width=1)
    f = font(F_BLACK, font_sz)
    tw = d.textlength(text, font=f)
    d.text((20 + (w - tw) / 2, 20 + (h - font_sz) / 2 - 4), text, font=f, fill=(*border_col, 255))
    return im.rotate(2.2, resample=Image.BICUBIC, expand=True)


def paste_rgba_alpha(base_rgb, overlay_rgba, x, y, alpha_mult=1.0):
    if alpha_mult <= 0.01:
        return
    ov = overlay_rgba
    if alpha_mult < 0.99:
        ov = ov.copy()
        a = ov.split()[3].point(lambda v: int(v * alpha_mult))
        ov.putalpha(a)
    base_rgb.paste(ov, (int(x), int(y)), ov)


class VideoClipStream:
    def __init__(self, path, clip_start):
        self.cap = cv2.VideoCapture(path)
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
        self.clip_start = clip_start
        self.cur_idx = -1
        self.last_frame = None
        start_f = int(clip_start * self.fps)
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, start_f)
        ok, f = self.cap.read()
        if ok:
            self.cur_idx, self.last_frame = start_f, f

    def get_cover_bgr(self, local_t, tw, th):
        target_idx = max(0, int((self.clip_start + local_t) * self.fps))
        if target_idx < self.cur_idx or (target_idx - self.cur_idx) > 10:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, target_idx)
            self.cur_idx = target_idx - 1
        while self.cur_idx < target_idx:
            ok, f = self.cap.read()
            if ok:
                self.cur_idx += 1
                self.last_frame = f
            else:
                break
        if self.last_frame is None:
            return np.full((th, tw, 3), BG_BGR, dtype=np.uint8)
        src = self.last_frame
        ih, iw = src.shape[:2]
        sc = max(tw / iw, th / ih)
        cw, ch = int(tw / sc), int(th / sc)
        x0, y0 = (iw - cw) // 2, (ih - ch) // 2
        return cv2.resize(src[y0:y0 + ch, x0:x0 + cw], (tw, th), interpolation=cv2.INTER_LINEAR)

    def release(self):
        self.cap.release()


# ── PURE-PYTHON ISO-BMFF MP4/MP3 MUXER ──
def _box(typ: bytes, payload: bytes) -> bytes:
    return struct.pack('>I4s', 8 + len(payload), typ) + payload

def _fullbox(typ: bytes, version: int, flags: int, payload: bytes) -> bytes:
    return _box(typ, struct.pack('>I', (version << 24) | (flags & 0xFFFFFF)) + payload)

def parse_mp3_frames(mp3_path):
    data = open(mp3_path, 'rb').read()
    pos = 10 + (((data[6]&0x7f)<<21)|((data[7]&0x7f)<<14)|((data[8]&0x7f)<<7)|(data[9]&0x7f)) if data[:3] == b'ID3' else 0
    br_tbl = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0]
    sr_tbl = [44100, 48000, 32000, 0]
    frames, sr_out, ch_out, br_out = [], 44100, 1, 128000
    while pos + 4 <= len(data):
        b0, b1, b2, b3 = data[pos:pos + 4]
        if b0 == 0xFF and (b1 & 0xE0) == 0xE0:
            ver, layer = (b1 >> 3) & 3, (b1 >> 1) & 3
            br_idx, sr_idx, pad, ch_mode = (b2 >> 4) & 15, (b2 >> 2) & 3, (b2 >> 1) & 1, (b3 >> 6) & 3
            if ver == 3 and layer == 1 and br_idx not in (0, 15) and sr_idx != 3:
                br, sr = br_tbl[br_idx] * 1000, sr_tbl[sr_idx]
                flen = int(144 * br / sr) + pad
                if flen > 0 and pos + flen <= len(data):
                    fb = data[pos:pos + flen]
                    if len(frames) == 0 and (b'Xing' in fb[:64] or b'Info' in fb[:64]):
                        pos += flen
                        continue
                    frames.append(fb)
                    sr_out, ch_out, br_out = sr, (1 if ch_mode == 3 else 2), br
                    pos += flen
                    continue
        pos += 1
    return frames, sr_out, ch_out, br_out

def mux_mp4_with_mp3(video_mp4, mp3_path, out_mp4):
    vdata = open(video_mp4, 'rb').read()
    p, boxes = 0, []
    while p + 8 <= len(vdata):
        sz, typ = struct.unpack('>I4s', vdata[p:p + 8])
        hdr = 8
        if sz == 1:
            sz = struct.unpack('>Q', vdata[p + 8:p + 16])[0]
            hdr = 16
        elif sz == 0:
            sz = len(vdata) - p
        boxes.append((typ, p, sz, hdr))
        p += sz

    moov_idx = [i for i, b in enumerate(boxes) if b[0] == b'moov'][0]
    moov_pos, moov_sz, moov_hdr = boxes[moov_idx][1], boxes[moov_idx][2], boxes[moov_idx][3]
    pre_moov = vdata[:moov_pos]
    moov_body = bytearray(vdata[moov_pos + moov_hdr:moov_pos + moov_sz])

    mp, mvhd_ts = 0, 1000
    while mp + 8 <= len(moov_body):
        csz, ctyp = struct.unpack('>I4s', moov_body[mp:mp + 8])
        if ctyp == b'mvhd':
            ver = moov_body[mp + 8]
            mvhd_ts = struct.unpack('>I', moov_body[mp + (20 if ver == 0 else 28):mp + (24 if ver == 0 else 32)])[0]
            struct.pack_into('>I', moov_body, mp + csz - 4, 3)
            break
        mp += csz

    frames, sr, ch, br = parse_mp3_frames(mp3_path)
    n_frames = len(frames)
    total_samples = n_frames * 1152
    audio_payload = b''.join(frames)
    audio_data_start = len(pre_moov) + 8
    audio_mdat = _box(b'mdat', audio_payload)

    track_dur_mvhd = int(round((total_samples / sr) * mvhd_ts))
    unity = struct.pack('>9I', 0x00010000, 0, 0, 0, 0x00010000, 0, 0, 0, 0x40000000)
    tkhd = _fullbox(b'tkhd', 0, 3, struct.pack('>IIIIIIHH', 0, 0, 2, 0, track_dur_mvhd, 0, 0, 0) + struct.pack('>HHHH', 0, 0, 0x0100, 0) + unity + struct.pack('>II', 0, 0))
    mdhd = _fullbox(b'mdhd', 0, 0, struct.pack('>IIIIHH', 0, 0, sr, total_samples, 0x55C4, 0))
    hdlr = _fullbox(b'hdlr', 0, 0, struct.pack('>I4sIII', 0, b'soun', 0, 0, 0) + b'SoundHandler\x00')
    smhd = _fullbox(b'smhd', 0, 0, struct.pack('>HH', 0, 0))
    dinf = _box(b'dinf', _fullbox(b'dref', 0, 0, struct.pack('>I', 1) + _fullbox(b'url ', 0, 1, b'')))
    dec_cfg = struct.pack('>BB3sII', 0x6B, 0x15, b'\x00\x06\x00', br, br)
    es_payload = struct.pack('>HB', 2, 0) + struct.pack('>BB', 0x04, len(dec_cfg)) + dec_cfg + bytes([0x06, 0x01, 0x02])
    esds = _fullbox(b'esds', 0, 0, struct.pack('>BB', 0x03, len(es_payload)) + es_payload)
    mp4a = _box(b'mp4a', b'\x00'*6 + struct.pack('>H', 1) + b'\x00'*8 + struct.pack('>HH', ch, 16) + struct.pack('>HH', 0, 0) + struct.pack('>I', sr << 16) + esds)
    stsd = _fullbox(b'stsd', 0, 0, struct.pack('>I', 1) + mp4a)
    stts = _fullbox(b'stts', 0, 0, struct.pack('>III', 1, n_frames, 1152))
    stsc = _fullbox(b'stsc', 0, 0, struct.pack('>IIII', 1, 1, n_frames, 1))
    stsz = _fullbox(b'stsz', 0, 0, struct.pack('>II', 0, n_frames) + b''.join(struct.pack('>I', len(fr)) for fr in frames))
    stco = _fullbox(b'stco', 0, 0, struct.pack('>II', 1, audio_data_start))
    stbl = _box(b'stbl', stsd + stts + stsc + stsz + stco)
    trak = _box(b'trak', tkhd + _box(b'mdia', mdhd + hdlr + _box(b'minf', smhd + dinf + stbl)))
    new_moov = _box(b'moov', bytes(moov_body) + trak)
    with open(out_mp4, 'wb') as f:
        f.write(pre_moov)
        f.write(audio_mdat)
        f.write(new_moov)


def render_episode(ep_json_path: str, out_mp4: str, fps_override: int = None):
    t0 = time.time()
    ep_dir = os.path.dirname(os.path.abspath(ep_json_path))
    ep = json.load(open(ep_json_path, encoding='utf-8'))
    fps = fps_override or int(ep.get('fps', 24))
    duration = float(ep['duration'])
    total_frames = int(round(duration * fps))
    total_parts = int(ep.get('totalParts', 6))
    scenes = ep['scenes']

    def res(rel):
        return rel if os.path.isabs(rel) else os.path.normpath(os.path.join(ep_dir, rel))

    part_spans = {}
    for pn in range(1, total_parts + 1):
        ps = [s for s in scenes if s.get('part') == pn]
        if ps:
            part_spans[pn] = (ps[0]['start'], ps[-1]['end'])

    grid_cache, img_cache, badge_cache, stamp_cache = {}, {}, {}, {}

    def get_grid(deck_h):
        if deck_h not in grid_cache:
            grid_cache[deck_h] = make_grid_base(W, deck_h)
        return grid_cache[deck_h]

    def load_bgr(path):
        if path not in img_cache:
            im = cv2.imread(path)
            if im is None:
                im = cv2.cvtColor(np.array(Image.open(path).convert('RGB')), cv2.COLOR_RGB2BGR)
            img_cache[path] = im
        return img_cache[path]

    def get_stamp(txt, col=RED, fill_alpha=32):
        key = (txt, col, fill_alpha)
        if key not in stamp_cache:
            w_box = max(310, int(len(txt) * 24 + 70))
            stamp_cache[key] = make_tilted_stamp(txt, min(720, w_box), 66, col, fill_alpha, 32)
        return stamp_cache[key]

    def badge_sq_col(btype):
        if btype in ('archive', 'hypothetical'):
            return AMBER
        if btype in ('data', 'poll'):
            return ORANGE
        if btype == 'onboard':
            return BLUE
        return SLATE

    def stamp_badge_bgr(frame_bgr, x, y, btype, bsrc, bdesc, max_w=None):
        sq = badge_sq_col(btype)
        key = (sq, bsrc, bdesc, max_w)
        if key not in badge_cache:
            f1, f2 = font(F_MBOLD, 17), font(F_MREG, 17)
            tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
            w1, w2 = tmp.textlength(bsrc, font=f1), tmp.textlength(bdesc, font=f2)
            pw = int(14 + 10 + 10 + w1 + (12 + w2 if bdesc else 0) + 18)
            if max_w:
                pw = min(pw, max_w)
            ph = 36
            im = Image.new('RGBA', (pw, ph), (8, 13, 21, 224))
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, pw - 1, ph - 1], outline=(255, 255, 255, 26), width=1)
            d.rectangle([13, 13, 23, 23], fill=(*sq, 255))
            d.text((33, 7), bsrc, font=f1, fill=(255, 255, 255, 255))
            if bdesc:
                d.text((33 + w1 + 12, 7), bdesc, font=f2, fill=(139, 149, 165, 255))
            arr = np.array(im)
            badge_cache[key] = (arr[:, :, :3][:, :, ::-1].astype(np.float32), arr[:, :, 3:4].astype(np.float32) / 255.0, pw, ph)
        bgr, alpha, pw, ph = badge_cache[key]
        pw = min(pw, frame_bgr.shape[1] - x)
        if pw <= 0:
            return
        roi = frame_bgr[y:y + ph, x:x + pw].astype(np.float32)
        frame_bgr[y:y + ph, x:x + pw] = (bgr[:, :pw] * alpha[:, :pw] + roi * (1.0 - alpha[:, :pw])).astype(np.uint8)

    def draw_badge_pil(im_rgb, x, y, btype, bsrc, bdesc):
        sq = badge_sq_col(btype)
        f1, f2 = font(F_MBOLD, 17), font(F_MREG, 17)
        d = ImageDraw.Draw(im_rgb)
        w1, w2 = d.textlength(bsrc, font=f1), d.textlength(bdesc, font=f2)
        pw = int(14 + 10 + 10 + w1 + (12 + w2 if bdesc else 0) + 18)
        ph = 36
        d.rectangle([x, y, x + pw, y + ph], fill=BG, outline=(36, 46, 62), width=1)
        d.rectangle([x + 13, y + 13, x + 23, y + 23], fill=sq)
        d.text((x + 33, y + 7), bsrc, font=f1, fill=WHITE)
        if bdesc:
            d.text((x + 33 + w1 + 12, y + 7), bdesc, font=f2, fill=MUTED)

    def render_still_bgr(path, tw, th, ay=0.5, zoom=1.0):
        src = load_bgr(path)
        ih, iw = src.shape[:2]
        eff_scale = max(tw / iw, th / ih) * zoom
        cw, ch = min(iw, tw / eff_scale), min(ih, th / eff_scale)
        x0 = int(max(0, min(iw - cw, iw * 0.5 - cw * 0.5)))
        y0 = int(max(0, min(ih - ch, ch * 0.5 + (ih - ch) * ay - ch * 0.5)))
        return cv2.resize(src[y0:int(min(ih, y0 + ch)), x0:int(min(iw, x0 + cw))], (tw, th), interpolation=cv2.INTER_LINEAR)

    def parse_ay(pos_str):
        if not pos_str:
            return 0.5
        parts = str(pos_str).replace('%', '').split()
        return float(parts[1]) / 100.0 if len(parts) > 1 else 0.5

    def render_header(sc, t):
        im = Image.new('RGB', (W, 359), BG)
        d = ImageDraw.Draw(im)
        part = sc.get('part', 0)
        d.text((48, 148), sc['eyebrow'], font=font(F_MBOLD, 23), fill=ORANGE if part > 0 else MUTED)
        lines = sc['headline']
        acc = sc.get('headlineAccentLine', -1)
        if len(lines) == 1:
            d.text((48, 214), lines[0], font=font(F_BLACK, 66), fill=ORANGE if acc == 0 else WHITE)
        else:
            for i, ln in enumerate(lines):
                d.text((48, 196 + i * 64), ln, font=font(F_BLACK, 52), fill=ORANGE if i == acc else WHITE)
        if part > 0 and part in part_spans:
            p0, p1 = part_spans[part]
            pprog = clamp((t - p0) / max(0.01, p1 - p0))
            seg_w = (W - 96 - 12 * (total_parts - 1)) // total_parts
            for i in range(total_parts):
                sx, sy = 48 + i * (seg_w + 12), 330
                d.rectangle([sx, sy, sx + seg_w, sy + 9], fill=(27, 36, 51), outline=(42, 53, 72))
                if i + 1 < part:
                    d.rectangle([sx, sy, sx + seg_w, sy + 9], fill=ORANGE)
                elif i + 1 == part:
                    fw = int(seg_w * pprog)
                    if fw > 0:
                        d.rectangle([sx, sy, sx + fw, sy + 9], fill=ORANGE)
        arr = np.asarray(im)[:, :, ::-1].copy()
        arr[358:359, :] = DIVIDER[::-1]
        return arr

    def render_viz(cfg, t, sc, deck_h):
        viz = cfg['viz']
        local_t = t - sc['start']
        dur = max(0.01, sc['end'] - sc['start'])
        p = clamp(local_t / dur)
        cy = deck_h // 2

        if viz == 'orange_banner':
            im = Image.new('RGB', (W, deck_h), ORANGE)
            d = ImageDraw.Draw(im)
            lines = cfg.get('lines', [cfg.get('headline', 'MILESTONE ACHIEVED')])
            fsz = 48 if deck_h < 290 else 64
            step = int(fsz * 1.18)
            block_h = len(lines) * step + (44 if cfg.get('eyebrow') else 0) + (40 if cfg.get('sub') else 0)
            y = (deck_h - block_h) // 2
            if cfg.get('eyebrow'):
                ew = d.textlength(cfg['eyebrow'], font=font(F_MBOLD, 22))
                d.text(((W - ew) / 2, y), cfg['eyebrow'], font=font(F_MBOLD, 22), fill=BG)
                y += 44
            for ln in lines:
                lw = d.textlength(ln, font=font(F_BLACK, fsz))
                d.text(((W - lw) / 2, y), ln, font=font(F_BLACK, fsz), fill=BG)
                y += step
            if cfg.get('sub'):
                sw = d.textlength(cfg['sub'], font=font(F_MBOLD, 21))
                d.text(((W - sw) / 2, y + 6), cfg['sub'], font=font(F_MBOLD, 21), fill=BG)
            return np.asarray(im)[:, :, ::-1]

        im = get_grid(deck_h).copy()
        d = ImageDraw.Draw(im)
        btype = cfg.get('badgeType', 'poll' if viz == 'triple_poll' else 'data')
        bsrc = cfg.get('badgeSource', 'YOU' if viz == 'triple_poll' else 'DATA')
        bcat = cfg.get('category', 'PICK ONE' if viz == 'triple_poll' else 'TELEMETRY')
        draw_badge_pil(im, 16, 16, btype, bsrc, bcat)

        if viz == 'crew_roster':
            a0 = ease_out_expo(local_t / 0.55)
            d.text((48, 86), cfg.get('dateLabel', ''), font=font(F_MBOLD, 22), fill=blend_col(BG, MUTED, a0))
            d.text((48, 122), cfg.get('vessel', ''), font=font(F_BLACK, 44), fill=blend_col(BG, WHITE, a0))
            for idx, c in enumerate(cfg.get('crew', [])):
                col, row = idx % 2, idx // 2
                x, y = 48 + col * 502, 200 + row * 124
                rev = c.get('revealAt', 0.25 + idx * 0.14)
                active = p >= rev
                cp = ease_out_expo((p - rev) / 0.12)
                dy = int((1.0 - cp) * 16) if active else 0
                d.rectangle([x, y + dy, x + 482, y + dy + 104], fill=CARD_BG, outline=blend_col(DIVIDER, ORANGE, cp) if active else DIVIDER, width=2 if active else 1)
                d.rectangle([x, y + dy, x + 9, y + dy + 104], fill=blend_col((24, 34, 52), ORANGE, cp) if active else (24, 34, 52))
                d.text((x + 28, y + dy + 16), c['name'], font=font(F_BLACK, 30), fill=blend_col((60, 72, 92), WHITE, cp) if active else (60, 72, 92))
                d.text((x + 28, y + dy + 60), c['role'], font=font(F_MREG, 18), fill=blend_col((45, 55, 72), MUTED, cp) if active else (45, 55, 72))
            if cfg.get('alertBanner') and p >= cfg.get('alertAt', 0.84):
                tp = ease_out_expo((p - cfg.get('alertAt', 0.84)) / 0.08)
                ay = min(deck_h - 56, 458)
                d.rectangle([48, ay, 1032, ay + 38], fill=(24, 16, 14), outline=blend_col(BG, ORANGE, tp), width=1)
                d.ellipse([66, ay + 13, 78, ay + 25], fill=ORANGE)
                d.text((94, ay + 8), cfg['alertBanner'], font=font(F_MBOLD, 19), fill=blend_col(BG, ORANGE, tp))

        elif viz == 'quote_timeline':
            a0 = ease_out_expo(local_t / 0.5)
            q_at, tl_at = cfg.get('quoteRevealAt', 0.0), cfg.get('timelineRevealAt', 0.60)
            if p >= q_at:
                qp = ease_out_expo((p - q_at) / 0.12)
                ql = cfg.get('quoteLines', [cfg.get('quote', '')])
                d.text((48, 108), '//', font=font(F_BLACK, 64), fill=blend_col(BG, ORANGE, qp))
                for i, ln in enumerate(ql):
                    d.text((48, 188 + i * 62), ln, font=font(F_BLACK, 52), fill=blend_col(BG, WHITE, qp))
                d.text((48, 200 + len(ql) * 62), cfg.get('attrib', ''), font=font(F_MREG, 20), fill=blend_col(BG, MUTED, qp))
            else:
                d.text((48, 148), cfg.get('preTitle', ''), font=font(F_BLACK, 72), fill=blend_col(BG, WHITE, a0))
                d.text((48, 238), cfg.get('preSub', ''), font=font(F_MBOLD, 26), fill=blend_col(BG, ORANGE, a0))
            if p >= tl_at:
                tp = ease_out_expo((p - tl_at) / 0.22)
                bx1 = int(48 + 984 * tp)
                ty = max(390, deck_h - 76)
                d.line([(48, ty), (1032, ty)], fill=DIVIDER, width=6)
                d.line([(48, ty), (bx1, ty)], fill=ORANGE, width=6)
                d.ellipse([38, ty - 10, 58, ty + 10], fill=ORANGE)
                d.ellipse([bx1 - 10, ty - 10, bx1 + 10, ty + 10], fill=ORANGE)
                d.text((48, ty - 42), cfg.get('startYear', ''), font=font(F_MBOLD, 22), fill=WHITE)
                sp_txt = cfg.get('spanLabel', '')
                d.text(((W - d.textlength(sp_txt, font=font(F_MBOLD, 23))) / 2, ty - 42), sp_txt, font=font(F_MBOLD, 23), fill=ORANGE)
                ew = d.textlength(cfg.get('endYear', ''), font=font(F_MBOLD, 22))
                d.text((1032 - ew, ty - 42), cfg.get('endYear', ''), font=font(F_MBOLD, 22), fill=blend_col(BG, WHITE, tp))

        elif viz == 'quote_card':
            q_in = ease_out_expo(local_t / 0.55)
            d.text((48, 86), '//', font=font(F_BLACK, 72), fill=blend_col(BG, ORANGE, q_in))
            d.text((48, 178), cfg.get('line1', cfg.get('quote', '')), font=font(F_BLACK, 54), fill=blend_col(BG, WHITE, q_in))
            if cfg.get('line2'):
                d.text((48, 252), cfg['line2'], font=font(F_BLACK, 54), fill=blend_col(BG, ORANGE, q_in))
            d.text((48, 356), cfg.get('attrib', ''), font=font(F_MREG, 20), fill=blend_col(BG, MUTED, q_in))

        elif viz == 'viewfinder_tribute':
            b_in = ease_out_expo(local_t / 0.8)
            lbl = cfg.get('labelTop', '')
            d.text(((W - d.textlength(lbl, font=font(F_MBOLD, 24))) / 2, 92), lbl, font=font(F_MBOLD, 24), fill=blend_col(BG, MUTED, b_in))
            bx0, bx1 = int(lerp(360, 210, b_in)), int(lerp(720, 870, b_in))
            for (x, y, dx, dy) in [(bx0, 152, 46, 46), (bx1, 152, -46, 46), (bx0, 344, 46, -46), (bx1, 344, -46, -46)]:
                d.line([(x, y), (x + dx, y)], fill=ORANGE, width=5)
                d.line([(x, y), (x, y + dy)], fill=ORANGE, width=5)
            h_at = cfg.get('heroRevealAt', 0.35)
            if p >= h_at:
                cp = ease_out_expo((p - h_at) / 0.12)
                ht = cfg.get('heroText', '')
                d.text(((W - d.textlength(ht, font=font(F_BLACK, 114))) / 2, 174), ht, font=font(F_BLACK, 114), fill=blend_col(BG, WHITE, cp))
                s1 = cfg.get('sub1', '')
                d.text(((W - d.textlength(s1, font=font(F_MBOLD, 23))) / 2, 386), s1, font=font(F_MBOLD, 23), fill=blend_col(BG, ORANGE, cp))
            elif cfg.get('preLabel'):
                wt = cfg['preLabel']
                d.text(((W - d.textlength(wt, font=font(F_MBOLD, 30))) / 2, 230), wt, font=font(F_MBOLD, 30), fill=SLATE)
            if p >= cfg.get('sub2RevealAt', 0.68):
                s2 = cfg.get('sub2', '')
                d.text(((W - d.textlength(s2, font=font(F_BOLD, 25))) / 2, 438), s2, font=font(F_BOLD, 25), fill=MUTED)

        elif viz == 'strikethrough_reframe':
            a0 = ease_out_expo(local_t / 0.45)
            s_at = cfg.get('strikeAt', 0.25)
            sp = ease_out_expo((p - s_at) / 0.16) if p >= s_at else 0.0
            r_in = ease_out_expo((p - s_at - 0.12) / 0.18) if p >= s_at + 0.12 else 0.0
            stxt = cfg.get('struckText', 'RANDOM?')
            by = 138 if deck_h > 560 else 108
            sw = d.textlength(stxt, font=font(F_BLACK, 82))
            d.text(((W - sw) / 2, by), stxt, font=font(F_BLACK, 82), fill=blend_col(BG, MUTED if sp > 0.2 else WHITE, a0))
            if sp > 0:
                d.line([(220, by + 48), (int(lerp(220, 860, sp)), by + 48)], fill=RED, width=10)
            for i, ln in enumerate(cfg.get('reframeLines', [])):
                lw = d.textlength(ln, font=font(F_BLACK, 52))
                d.text(((W - lw) / 2, by + 132 + i * 64), ln, font=font(F_BLACK, 52), fill=blend_col(BG, ORANGE if i == 0 else WHITE, r_in))
            if cfg.get('footerArrow'):
                ft = f"-> {cfg['footerArrow']}"
                d.text(((W - d.textlength(ft, font=font(F_MBOLD, 24))) / 2, deck_h - 68), ft, font=font(F_MBOLD, 24), fill=blend_col(BG, ORANGE, r_in))

        elif viz == 'binary_verdict':
            right_active = p >= cfg.get('flipAt', 0.56)
            l_fill, r_fill = (CARD_BG, ORANGE) if right_active else (ORANGE, CARD_BG)
            l_ink, r_ink = (WHITE, BG) if right_active else (BG, WHITE)
            l_sub, r_sub = (MUTED, BG) if right_active else (BG, MUTED)
            d.rectangle([0, 70, 539, deck_h], fill=l_fill)
            d.text((44, 128), cfg.get('leftYear', ''), font=font(F_MBOLD, 22), fill=l_sub)
            d.text((44, 178), cfg.get('leftTitle', ''), font=font(F_BLACK, 52), fill=l_ink)
            for i, ln in enumerate(cfg.get('leftLines', [cfg.get('leftBody', '')])):
                d.text((44, 282 + i * 44), ln, font=font(F_BLACK, 30), fill=l_ink)
            d.line([(540, 70), (540, deck_h)], fill=DIVIDER, width=2)
            d.rectangle([541, 70, W, deck_h], fill=r_fill)
            d.text((584, 128), cfg.get('rightYear', ''), font=font(F_MBOLD, 22), fill=r_sub)
            d.text((584, 178), cfg.get('rightTitle', ''), font=font(F_BLACK, 52), fill=r_ink)
            for i, ln in enumerate(cfg.get('rightLines', [cfg.get('rightBody', '')])):
                d.text((584, 282 + i * 44), ln, font=font(F_BLACK, 30), fill=r_ink)

        elif viz == 'triple_poll':
            cols = cfg.get('columns', [{'num': '01', 'title': 'OPTION 1', 'sub': ''}, {'num': '02', 'title': 'OPTION 2', 'sub': ''}, {'num': '03', 'title': 'OPTION 3', 'sub': ''}])
            acts = cfg.get('activateAt', [0.12, 0.44, 0.72])
            active_idx = -1
            for i, th in enumerate(acts):
                if p >= th:
                    active_idx = i
            cw = 360
            for i, c in enumerate(cols[:3]):
                x = i * cw
                is_act = (i == active_idx)
                bg, ink, sub = (ORANGE, BG, BG) if is_act else (CARD_BG, WHITE, MUTED)
                d.rectangle([x, 70, x + cw - 1, deck_h], fill=bg)
                if i > 0:
                    d.line([(x, 70), (x, deck_h)], fill=DIVIDER, width=2)
                d.text((x + 30, 128), c.get('num', f'0{i+1}'), font=font(F_MBOLD, 24), fill=sub)
                d.text((x + 30, cy - 18), c.get('title', ''), font=font(F_BLACK, 42), fill=ink)
                d.text((x + 30, cy + 44), c.get('sub', ''), font=font(F_MBOLD, 20), fill=sub)

        elif viz == 'crossed_failure':
            a0 = ease_out_expo(local_t / 0.5)
            s_at = cfg.get('strikeAt', 0.55)
            d.text((48, 86), cfg.get('eyebrowRed', ''), font=font(F_MBOLD, 22), fill=blend_col(BG, RED, a0))
            if cfg.get('icon') == 'button':
                d.ellipse([98, 184, 262, 348], fill=(30, 41, 59), outline=SLATE, width=4)
                d.ellipse([124, 210, 236, 322], fill=(127, 29, 29), outline=RED, width=4)
            elif cfg.get('icon') == 'nozzle':
                d.polygon([(155, 175), (205, 175), (218, 228), (255, 355), (105, 355), (142, 228)], fill=(71, 85, 105), outline=SLATE)
            else:
                d.polygon([(145, 168), (215, 168), (242, 230), (225, 290), (135, 290), (118, 230)], fill=(71, 85, 105), outline=SLATE)
                d.line([(135, 290), (88, 372)], fill=SLATE, width=6)
                d.line([(225, 290), (272, 372)], fill=SLATE, width=6)
            if p >= s_at:
                xp = ease_out_expo((p - s_at) / 0.14)
                d.line([(72, 152), (lerp(72, 288, xp), lerp(152, 382, xp))], fill=RED, width=15)
                d.line([(288, 152), (lerp(288, 72, xp), lerp(152, 382, xp))], fill=RED, width=15)
                if cfg.get('stamp'):
                    paste_rgba_alpha(im, get_stamp(cfg['stamp'], RED), 336, 336, xp)
            hl = cfg.get('headlineLines', [cfg.get('headline', '')])
            for i, ln in enumerate(hl):
                d.text((352, 158 + i * 60), ln, font=font(F_BLACK, 46), fill=RED if (i == len(hl) - 1 and len(hl) > 1) else WHITE)
            d.text((352, 168 + len(hl) * 60), cfg.get('sub', ''), font=font(F_MBOLD, 21), fill=MUTED)

        elif viz == 'survival_gauges':
            for i, g in enumerate(cfg.get('gauges', [])):
                y = 104 + i * 150
                gp = ease_out_cubic((p - g.get('startAt', i * 0.12)) / 0.45)
                val = lerp(g['startVal'], g['endVal'], gp)
                col = hex_to_rgb(g.get('color', '#EF4444'))
                d.text((48, y), g['label'], font=font(F_MBOLD, 23), fill=MUTED)
                vt = f"{int(round(val))}{g.get('unit', '')}"
                d.text((1032 - d.textlength(vt, font=font(F_MBOLD, 40)), y - 10), vt, font=font(F_MBOLD, 40), fill=col)
                d.rectangle([48, y + 42, 1032, y + 84], fill=(15, 23, 42), outline=DIVIDER, width=2)
                d.rectangle([48, y + 42, 48 + max(14, int(984 * clamp(val / 100.0))), y + 84], fill=col)

        elif viz == 'signal_loss':
            flat_at, rec_at = cfg.get('flatAt', 0.20), cfg.get('reconnectAt', 0.80)
            is_back = rec_at < 1.0 and p >= rec_at
            amp = 28.0 * ease_out_expo((p - rec_at) / 0.10) if is_back else (46.0 * (1.0 - p / flat_at) if p < flat_at else 0.0)
            wcol = GREEN if is_back else (BLUE if amp > 5 else RED)
            mins = min(cfg.get('minutes', 40), int(round(cfg.get('minutes', 40) * ease_out_expo(local_t / 2.2))))
            d.text((48, 76), f"{mins} {cfg.get('unit', 'MINUTES')}", font=font(F_BLACK, 92), fill=GREEN if is_back else RED)
            pts = [(48 + x, 250 + math.sin(x * 0.075 + t * 18.0) * amp * math.sin((x / 984.0) * math.pi)) for x in range(0, 985, 8)]
            d.line(pts, fill=wcol, width=4)
            d.text((48, 336), cfg.get('statusGain' if is_back else 'statusLoss', ''), font=font(F_MBOLD, 26), fill=GREEN if is_back else WHITE)
            d.text((48, 386), cfg.get('subGain' if is_back else 'subLoss', ''), font=font(F_BOLD, 34), fill=MUTED)

        elif viz == 'free_return_arc':
            d.text((48, 86), cfg.get('labelTop', ''), font=font(F_BLACK, 42), fill=WHITE)
            d.text((48, 144), cfg.get('labelBottom', ''), font=font(F_MBOLD, 20), fill=ORANGE)
            d.ellipse([104, 266, 240, 402], fill=(12, 42, 74), outline=BLUE, width=4)
            d.text((135, 420), cfg.get('earthLabel', 'EARTH'), font=font(F_MBOLD, 22), fill=BLUE)
            d.ellipse([804, 300, 876, 372], fill=(51, 65, 85), outline=SLATE, width=3)
            d.text((806, 392), cfg.get('moonLabel', 'MOON'), font=font(F_MBOLD, 22), fill=MUTED)
            d.text((920, 326), cfg.get('farSideLabel', 'FAR SIDE'), font=font(F_MBOLD, 19), fill=ORANGE)
            for i in range(0, len(FREE_RETURN_PTS) - 1, 2):
                d.line([FREE_RETURN_PTS[i], FREE_RETURN_PTS[i + 1]], fill=(38, 50, 70), width=3)
            arc_p = ease_out_cubic(clamp((p - cfg.get('startAt', 0.2)) / 0.70))
            n_draw = max(2, int(len(FREE_RETURN_PTS) * arc_p))
            d.line(FREE_RETURN_PTS[:n_draw], fill=ORANGE, width=6)
            tip = FREE_RETURN_PTS[min(n_draw - 1, len(FREE_RETURN_PTS) - 1)]
            d.ellipse([tip[0] - 9, tip[1] - 9, tip[0] + 9, tip[1] + 9], fill=WHITE, outline=ORANGE, width=3)

        elif viz == 'checklist_stamp':
            items = cfg.get('items', [])
            for i, it in enumerate(items):
                y = 104 + i * 116
                rev = it.get('revealAt', 0.15 + i * 0.25)
                ip = ease_out_expo((p - rev) / 0.14) if p >= rev else 0.0
                col = ORANGE if it.get('ok') else RED
                d.rectangle([48, y, 1032, y + 92], fill=CARD_BG, outline=col if ip > 0 else DIVIDER, width=2)
                d.rectangle([72, y + 22, 120, y + 70], fill=BG, outline=col if ip > 0 else MUTED, width=3)
                if ip > 0:
                    if it.get('ok'):
                        d.line([(82, y + 46), (94, y + 58), (112, y + 34)], fill=col, width=6)
                    else:
                        d.line([(82, y + 32), (110, y + 60)], fill=col, width=6)
                        d.line([(110, y + 32), (82, y + 60)], fill=col, width=6)
                d.text((144, y + 22), it.get('label', ''), font=font(F_BLACK, 38), fill=WHITE)
                st = it.get('status', '')
                sw = d.textlength(st, font=font(F_MBOLD, 28))
                d.text((1002 - sw, y + 28), st, font=font(F_MBOLD, 28), fill=blend_col(CARD_BG, col, ip))
            b_at = cfg.get('boxRevealAt', 0.65)
            if cfg.get('boxText') and p >= b_at:
                bp = ease_out_expo((p - b_at) / 0.14)
                by = min(deck_h - 132, 118 + len(items) * 116)
                paste_rgba_alpha(im, get_stamp(cfg['boxText'], WHITE, 18), 160, by, bp)

        elif viz == 'proximity_fuel':
            fuel = lerp(cfg.get('fuelStart', 45), cfg.get('fuelEnd', 4), ease_out_cubic(p))
            d.rectangle([96, 156, 216, 228], fill=(15, 23, 42), outline=BLUE, width=3)
            d.text((112, 180), cfg.get('leftCraft', 'CRAFT A'), font=font(F_MBOLD, 18), fill=WHITE)
            d.rectangle([864, 156, 984, 228], fill=(15, 23, 42), outline=ORANGE, width=3)
            d.text((880, 180), cfg.get('rightCraft', 'CRAFT B'), font=font(F_MBOLD, 18), fill=WHITE)
            for dx in range(226, 854, 20):
                d.line([(dx, 192), (min(dx + 10, 854), 192)], fill=MUTED, width=3)
            dl = cfg.get('distanceLabel', '~15 KM')
            d.text(((W - d.textlength(dl, font=font(F_BLACK, 40))) / 2, 132), dl, font=font(F_BLACK, 40), fill=ORANGE)
            d.text((48, 316), 'PROPELLANT REMAINING', font=font(F_MBOLD, 22), fill=MUTED)
            ft = f"{int(round(fuel))}%"
            d.text((1032 - d.textlength(ft, font=font(F_MBOLD, 30)), 310), ft, font=font(F_MBOLD, 30), fill=RED)
            d.rectangle([48, 358, 1032, 396], fill=(15, 23, 42), outline=DIVIDER, width=2)
            d.rectangle([48, 358, 48 + max(10, int(984 * fuel / 100.0)), 396], fill=RED)
            d.text((48, 430), cfg.get('statusLabel', ''), font=font(F_MBOLD, 22), fill=WHITE)

        elif viz == 'odometer_stamp':
            d.text((48, 86), cfg.get('sub', ''), font=font(F_MBOLD, 23), fill=MUTED)
            roll_p = ease_out_expo(clamp(p / cfg.get('lockAt', 0.55)))
            num = int(round(cfg.get('targetNumber', 0) * roll_p))
            d.text((48, 134), f"{cfg.get('prefix', '')}{num:,}{cfg.get('suffix', '')}", font=font(F_BLACK, 120), fill=ORANGE)
            d.text((48, 282), cfg.get('unit', ''), font=font(F_MBOLD, 28), fill=WHITE)
            st_at = cfg.get('stampRevealAt', 0.72)
            if cfg.get('stampText') and p >= st_at:
                sp = ease_out_expo((p - st_at) / 0.12)
                paste_rgba_alpha(im, get_stamp(cfg['stampText'], hex_to_rgb(cfg.get('stampColor', '#EF4444'))), 36, 356, sp)

        elif viz == 'gap_bar':
            bp = ease_out_expo(local_t / 2.0)
            d.text((48, 92), f"{int(round(cfg.get('years', 0) * bp))} {cfg.get('unit', 'YEARS')}", font=font(F_BLACK, 100), fill=WHITE)
            d.text((48, 220), cfg.get('caption', ''), font=font(F_MBOLD, 26), fill=ORANGE)
            d.rectangle([48, 294, 1032, 344], fill=(15, 23, 42), outline=DIVIDER, width=2)
            d.rectangle([48, 294, 48 + max(8, int(984 * bp)), 344], fill=ORANGE)
            d.text((48, 366), cfg.get('leftLabel', ''), font=font(F_MBOLD, 22), fill=MUTED)
            rt = cfg.get('rightLabel', '')
            d.text((1032 - d.textlength(rt, font=font(F_MBOLD, 22)), 366), rt, font=font(F_MBOLD, 22), fill=WHITE)

        elif viz == 'record_surpass':
            old_w = 780
            d.text((48, 82), cfg.get('oldLabel', ''), font=font(F_MBOLD, 20), fill=MUTED)
            d.rectangle([48, 112, 48 + old_w, 146], fill=(51, 65, 85))
            bp = ease_out_cubic(clamp(p / 0.52))
            d.text((48, 168), cfg.get('newLabel', ''), font=font(F_MBOLD, 22), fill=ORANGE)
            d.rectangle([48, 200, 48 + max(8, int(960 * bp)), 246], fill=ORANGE)
            for dy in range(104, 260, 12):
                d.line([(48 + old_w, dy), (48 + old_w, min(dy + 6, 260))], fill=WHITE, width=2)
            cur = int(round(lerp(cfg['oldVal'], cfg['newVal'], ease_out_expo(clamp((p - 0.30) / 0.28)))))
            d.text((48, 274), f"{cur:,}", font=font(F_BLACK, 96), fill=WHITE)
            nw = d.textlength(f"{cur:,}", font=font(F_BLACK, 96))
            d.text((64 + nw, 330), cfg.get('unit', 'MI'), font=font(F_BLACK, 38), fill=MUTED)
            if p >= cfg.get('deltaAt', 0.56):
                d.text((48, 404), cfg.get('deltaLabel', ''), font=font(F_MBOLD, 26), fill=GREEN)
            if p >= cfg.get('secondaryAt', 0.72) and (cfg.get('secondaryLabel') or cfg.get('lunarAlt')):
                d.text((48, 448), f"^ {cfg.get('secondaryLabel') or cfg.get('lunarAlt')}", font=font(F_MBOLD, 22), fill=BLUE)

        elif viz == 'lifespan_bar':
            bp = ease_out_expo(local_t / 1.8)
            ratio = clamp(cfg.get('designVal', 2) / max(1, cfg.get('actualVal', 22)))
            d.text((48, 92), f"{int(round(cfg.get('actualVal', 22) * bp))} {cfg.get('unit', 'YRS')}", font=font(F_BLACK, 90), fill=WHITE)
            d.text((48, 198), cfg.get('caption', ''), font=font(F_MBOLD, 22), fill=MUTED)
            d.rectangle([48, 268, 1032, 322], fill=(15, 23, 42), outline=DIVIDER, width=2)
            d.rectangle([48, 268, 48 + max(8, int(984 * bp)), 322], fill=ORANGE)
            d.rectangle([48, 268, 48 + max(8, int(984 * ratio)), 322], fill=BLUE)
            d.line([(48 + int(984 * ratio), 256), (48 + int(984 * ratio), 340)], fill=WHITE, width=2)
            d.text((48, 344), cfg.get('designLabel', 'DESIGN LIFE'), font=font(F_MBOLD, 20), fill=BLUE)
            al = cfg.get('actualLabel', 'ACTUAL SERVICE')
            d.text((1032 - d.textlength(al, font=font(F_MBOLD, 20)), 344), al, font=font(F_MBOLD, 20), fill=ORANGE)

        elif viz == 'stat_triplet':
            stats = cfg.get('stats', [])
            roll_p = ease_out_expo(clamp(p / cfg.get('lockAt', 0.55)))
            cw = 328
            for i, st in enumerate(stats[:3]):
                x = 48 + i * cw
                if i > 0:
                    d.line([(x - 16, 112), (x - 16, deck_h - 64)], fill=DIVIDER, width=2)
                col = hex_to_rgb(st.get('color'), ORANGE if i == 0 else WHITE)
                val_s = f"{st.get('prefix', '')}{fmt_num(st['value'] * roll_p, st.get('decimals', 0))}{st.get('suffix', '')}"
                d.text((x, cy - 72), val_s, font=font(F_BLACK, 88), fill=col)
                d.text((x, cy + 44), st.get('label', ''), font=font(F_MBOLD, 24), fill=WHITE)
                d.text((x, cy + 82), st.get('sub', ''), font=font(F_MREG, 19), fill=MUTED)

        elif viz == 'multiplier_compare':
            top_y = 76 if deck_h < 380 else 104
            mid_y = 132 if deck_h < 380 else cy - 68
            d.text((48, top_y), cfg.get('leftTitle', ''), font=font(F_MBOLD, 20), fill=MUTED)
            d.text((48, top_y + 28), cfg.get('leftSub', ''), font=font(F_MREG, 18), fill=WHITE)
            rt, rs = cfg.get('rightTitle', ''), cfg.get('rightSub', '')
            d.text((1032 - d.textlength(rt, font=font(F_MBOLD, 20)), top_y), rt, font=font(F_MBOLD, 20), fill=ORANGE)
            d.text((1032 - d.textlength(rs, font=font(F_MREG, 18)), top_y + 28), rs, font=font(F_MREG, 18), fill=WHITE)
            mult = cfg.get('multiplier', '~30x')
            fsz = 104 if deck_h < 380 else 132
            d.text(((W - d.textlength(mult, font=font(F_BLACK, fsz))) / 2, mid_y), mult, font=font(F_BLACK, fsz), fill=ORANGE)
            cap = cfg.get('caption', '')
            d.text(((W - d.textlength(cap, font=font(F_MBOLD, 24))) / 2, mid_y + fsz + 14), cap, font=font(F_MBOLD, 24), fill=WHITE)

        elif viz == 'line_chart':
            pts = cfg.get('points', [{'x': 0, 'y': 9}, {'x': 0.5, 'y': 8.2}, {'x': 0.62, 'y': 2.1}, {'x': 1, 'y': 1.47}])
            max_y = max(pt['y'] for pt in pts) * 1.15
            map_x = lambda nx: int(72 + nx * 936)
            map_y = lambda vy: int((deck_h - 130) - (vy / max(0.01, max_y)) * (deck_h - 265))
            d.line([(72, deck_h - 130), (1008, deck_h - 130)], fill=DIVIDER, width=2)
            d.line([(72, 130), (72, deck_h - 130)], fill=DIVIDER, width=2)
            evx = map_x(cfg.get('eventX', 0.55))
            for dy in range(120, deck_h - 130, 14):
                d.line([(evx, dy), (evx, min(dy + 8, deck_h - 130))], fill=BLUE, width=2)
            d.text((evx + 12, 128), cfg.get('eventLabel', 'UPDATE'), font=font(F_MBOLD, 19), fill=BLUE)
            spts = [(map_x(pt['x']), map_y(pt['y'])) for pt in pts]
            n_show = max(2, int(round(len(spts) * ease_out_cubic(clamp(p / 0.78)))))
            d.line(spts[:n_show], fill=ORANGE, width=6)
            d.text((86, 102), cfg.get('yStartLabel', ''), font=font(F_MBOLD, 24), fill=WHITE)
            ye = cfg.get('yEndLabel', '')
            d.text((996 - d.textlength(ye, font=font(F_MBOLD, 28)), deck_h - 172), ye, font=font(F_MBOLD, 28), fill=ORANGE)
            d.text((72, deck_h - 76), cfg.get('footnote', ''), font=font(F_MREG, 19), fill=MUTED)

        elif viz == 'roadmap_grid':
            items = cfg.get('items', [])
            hi, h_at = cfg.get('hookIndex', cfg.get('highlightIndex', 3)), cfg.get('highlightAt', 0.50)
            pad_x, gap = 48, 18
            cw = (1080 - pad_x * 2 - gap * 2) // 3
            top_y = 92
            ch = min(220, (deck_h - top_y - 44 - gap) // 2)
            for idx, it in enumerate(items[:6]):
                col, row = idx % 3, idx // 3
                x, y = pad_x + col * (cw + gap), top_y + row * (ch + gap)
                is_hi = (idx == hi and p >= h_at)
                bg, ink, nc = (ORANGE, BG, BG) if is_hi else (CARD_BG, WHITE, ORANGE)
                d.rectangle([x, y, x + cw, y + ch], fill=bg, outline=ORANGE if is_hi else DIVIDER, width=2)
                d.text((x + 24, y + 20), str(it.get('num', idx + 1)), font=font(F_MBOLD, 34), fill=nc)
                d.text((x + 24, y + ch - 58), it.get('title', ''), font=font(F_BLACK, 26), fill=ink)

        elif viz == 'step_bars':
            steps = cfg.get('steps', [])
            n = max(1, len(steps))
            gap = 14
            bw = (984 - gap * (n - 1)) // n
            for i, st in enumerate(steps):
                x = 48 + i * (bw + gap)
                rev = st.get('revealAt', i * 0.18)
                act = p >= rev
                ap = ease_out_expo((p - rev) / 0.12) if act else 0.0
                d.rectangle([x, 108, x + bw, 264], fill=CARD_BG, outline=ORANGE if act else DIVIDER, width=2 if act else 1)
                if act:
                    d.rectangle([x, 254, x + int(bw * ap), 264], fill=ORANGE)
                d.text((x + 18, 126), f"0{i + 1}", font=font(F_MBOLD, 18), fill=ORANGE if act else MUTED)
                d.text((x + 18, 174), st.get('label', ''), font=font(F_BLACK, 24), fill=WHITE if act else MUTED)
                d.text((x + 18, 214), st.get('sub', ''), font=font(F_MREG, 17), fill=MUTED)
            p_at = cfg.get('punchAt', 0.72)
            if cfg.get('punchLines') and p >= p_at:
                pp = ease_out_expo((p - p_at) / 0.14)
                for i, ln in enumerate(cfg['punchLines']):
                    lw = d.textlength(ln, font=font(F_BLACK, 48))
                    d.text(((W - lw) / 2, 320 + i * 60), ln, font=font(F_BLACK, 48), fill=blend_col(BG, ORANGE if i == 0 else WHITE, pp))

        elif viz == 'energy_grid':
            cols, rows = int(cfg.get('cols', 7)), int(cfg.get('rows', 4))
            total_cells = cols * rows
            cell = min(72, (deck_h - 210) // max(1, rows))
            gap = 8
            lit_count = int(round(total_cells * ease_out_cubic(clamp(p / 0.65))))
            grid_w = cols * (cell + gap) - gap
            gx0 = 1032 - grid_w
            gy0 = 128
            ly = gy0 + (rows * (cell + gap) - cell) // 2
            d.rectangle([110, ly, 110 + cell, ly + cell], fill=(71, 85, 105), outline=SLATE, width=2)
            lv, ll = cfg.get('leftVal', '~1 MJ'), cfg.get('leftLabel', 'BOOSTER')
            d.text((110 + (cell - d.textlength(lv, font=font(F_BLACK, 38))) / 2, ly - 54), lv, font=font(F_BLACK, 38), fill=WHITE)
            d.text((110 + (cell - d.textlength(ll, font=font(F_MBOLD, 20))) / 2, ly + cell + 14), ll, font=font(F_MBOLD, 20), fill=MUTED)
            d.text(((110 + cell + gx0) / 2 - 20, ly + cell // 2 - 14), 'VS', font=font(F_MBOLD, 26), fill=MUTED)
            for r in range(rows):
                for c in range(cols):
                    idx = r * cols + c
                    cx_b, cy_b = gx0 + c * (cell + gap), gy0 + r * (cell + gap)
                    lit = idx < lit_count
                    d.rectangle([cx_b, cy_b, cx_b + cell, cy_b + cell], fill=ORANGE if lit else (21, 30, 46), outline=(255, 139, 94) if lit else DIVIDER, width=1)
            rv, rl = cfg.get('rightVal', '~28 MJ'), cfg.get('rightLabel', 'SHIP')
            d.text((gx0 + (grid_w - d.textlength(rv, font=font(F_BLACK, 42))) / 2, gy0 - 56), rv, font=font(F_BLACK, 42), fill=ORANGE)
            d.text((gx0 + (grid_w - d.textlength(rl, font=font(F_MBOLD, 20))) / 2, gy0 + rows * (cell + gap) + 12), rl, font=font(F_MBOLD, 20), fill=WHITE)

        elif viz == 'thermal_meter':
            min_v, max_v = cfg.get('minVal', 0), cfg.get('maxVal', 1600)
            cur = lerp(cfg.get('startVal', 900), cfg.get('endVal', 1400), ease_out_cubic(p))
            frac = clamp((cur - min_v) / max(1, max_v - min_v))
            bar_y = int(deck_h * 0.56)
            d.text((48, 96), cfg.get('label', 'PEAK PLASMA HEATING'), font=font(F_MBOLD, 22), fill=MUTED)
            d.text((48, 136), f"~{int(round(cur)):,} {cfg.get('unit', 'C')}", font=font(F_BLACK, 108), fill=ORANGE)
            # Horizontal gradient bar
            for sx in range(984):
                u = sx / 983.0
                if u < 0.5:
                    col = blend_col(BLUE, AMBER, u * 2.0)
                elif u < 0.8:
                    col = blend_col(AMBER, ORANGE, (u - 0.5) / 0.3)
                else:
                    col = blend_col(ORANGE, RED, (u - 0.8) / 0.2)
                d.line([(48 + sx, bar_y), (48 + sx, bar_y + 44)], fill=col, width=1)
            d.rectangle([48, bar_y, 1032, bar_y + 44], outline=DIVIDER, width=2)
            nx = int(48 + 984 * frac)
            d.polygon([(nx, bar_y - 2), (nx - 12, bar_y - 18), (nx + 12, bar_y - 18)], fill=WHITE)
            d.line([(nx, bar_y), (nx, bar_y + 56)], fill=WHITE, width=4)
            d.text((48, bar_y + 62), f"{int(min_v):,}", font=font(F_MBOLD, 22), fill=MUTED)
            mx = f"{int(max_v):,} {cfg.get('unit', 'C')}"
            d.text((1032 - d.textlength(mx, font=font(F_MBOLD, 22)), bar_y + 62), mx, font=font(F_MBOLD, 22), fill=RED)

        elif viz == 'orbit_loop':
            cx, ocy = 270, int(deck_h * 0.54)
            r_orb = min(148, int(deck_h * 0.30))
            r_pl = int(r_orb * 0.55)
            d.ellipse([cx - r_orb, ocy - r_orb, cx + r_orb, ocy + r_orb], outline=DIVIDER, width=3)
            d.ellipse([cx - r_pl, ocy - r_pl, cx + r_pl, ocy + r_pl], fill=(12, 42, 74), outline=BLUE, width=4)
            pl = cfg.get('planetLabel', 'EARTH')
            d.text((cx - d.textlength(pl, font=font(F_MBOLD, 22)) / 2, ocy - 12), pl, font=font(F_MBOLD, 22), fill=BLUE)
            ang = -math.pi / 2 + p * math.pi * 2 * cfg.get('laps', 2.2)
            sx, sy = cx + math.cos(ang) * r_orb, ocy + math.sin(ang) * r_orb
            d.ellipse([sx - 12, sy - 12, sx + 12, sy + 12], fill=ORANGE, outline=WHITE, width=3)
            m1 = lerp(cfg.get('metric1Start', 10), cfg.get('metric1End', 14), ease_out_cubic(p))
            m2 = lerp(cfg.get('metric2Start', 15.3), cfg.get('metric2End', 22.5), ease_out_cubic(p))
            d.text((540, ocy - 124), cfg.get('metric1Label', 'ORBITS'), font=font(F_MBOLD, 22), fill=MUTED)
            d.text((540, ocy - 92), f"{fmt_num(m1, cfg.get('metric1Decimals', 0))}{cfg.get('metric1Suffix', '')}", font=font(F_BLACK, 90), fill=WHITE)
            d.text((540, ocy + 32), cfg.get('metric2Label', 'MISSION TIME'), font=font(F_MBOLD, 22), fill=MUTED)
            d.text((540, ocy + 64), f"{fmt_num(m2, cfg.get('metric2Decimals', 1))}{cfg.get('metric2Suffix', ' H')}", font=font(F_BLACK, 84), fill=ORANGE)

        elif viz == 'engine_cluster':
            rings = cfg.get('rings', [3, 10, 20])
            failed = set(cfg.get('failedIndices', [28]))
            radii = [32, 82, 134]
            cx, ecy = 250, int(deck_h * 0.55)
            total = sum(rings)
            lit = int(round(total * ease_out_expo(clamp(p / 0.45))))
            d.ellipse([cx - 164, ecy - 164, cx + 164, ecy + 164], fill=(11, 18, 32), outline=DIVIDER, width=3)
            idx = 0
            for ri, count in enumerate(rings):
                r = radii[ri] if ri < len(radii) else (32 + ri * 50)
                for k in range(count):
                    a = (k / count) * math.pi * 2 - math.pi / 2
                    ex, ey = cx + math.cos(a) * r, ecy + math.sin(a) * r
                    is_fail = idx in failed
                    is_lit = (idx < lit) and not is_fail
                    fill = (24, 30, 43) if is_fail else (ORANGE if is_lit else (35, 48, 68))
                    out = RED if is_fail else ((255, 154, 112) if is_lit else DIVIDER)
                    d.ellipse([ex - 13, ey - 13, ex + 13, ey + 13], fill=fill, outline=out, width=2)
                    idx += 1
            fuel = lerp(cfg.get('gaugeStart', 68), cfg.get('gaugeEnd', 14), ease_out_cubic(p))
            d.text((470, ecy - 128), cfg.get('headline', f"{total - len(failed)} / {total} RELIT"), font=font(F_BLACK, 60), fill=WHITE)
            d.text((470, ecy - 52), cfg.get('sub', '1 OUTER ENGINE FAILED'), font=font(F_MBOLD, 22), fill=RED)
            d.text((470, ecy + 20), cfg.get('gaugeLabel', 'PROPELLANT MARGIN'), font=font(F_MBOLD, 21), fill=MUTED)
            ft = f"{int(round(fuel))}%"
            d.text((1032 - d.textlength(ft, font=font(F_MBOLD, 28)), ecy + 14), ft, font=font(F_MBOLD, 28), fill=RED)
            d.rectangle([470, ecy + 58, 1032, ecy + 94], fill=(15, 23, 42), outline=DIVIDER, width=2)
            d.rectangle([470, ecy + 58, 470 + max(10, int(562 * fuel / 100.0)), ecy + 94], fill=RED)
            d.text((470, ecy + 114), cfg.get('gaugeSub', 'BURN ENDED EARLY'), font=font(F_MBOLD, 21), fill=WHITE)

        elif viz == 'altitude_scale':
            cps = cfg.get('checkpoints', [{'alt': '600 KM', 'label': 'NOMINAL ORBIT', 'color': '#38BDF8'}])
            top_y, span = 112, max(180, deck_h - 220)
            step = span // max(1, len(cps) - 1)
            d.line([(112, top_y), (112, deck_h - 70)], fill=DIVIDER, width=4)
            for i, c in enumerate(cps):
                y = top_y + i * step
                col = hex_to_rgb(c.get('color'), ORANGE)
                d.ellipse([100, y - 12, 124, y + 12], fill=col)
                d.text((156, y - 24), c.get('alt', ''), font=font(F_BLACK, 48), fill=col)
                d.text((470, y - 12), c.get('label', ''), font=font(F_MBOLD, 23), fill=MUTED)
            d.rectangle([0, deck_h - 50, W, deck_h], fill=(16, 38, 56))
            d.line([(0, deck_h - 50), (W, deck_h - 50)], fill=BLUE, width=3)
            hl = cfg.get('horizonLabel', 'ATMOSPHERIC INTERFACE')
            d.text(((W - d.textlength(hl, font=font(F_MBOLD, 20))) / 2, deck_h - 36), hl, font=font(F_MBOLD, 20), fill=BLUE)
        else:
            raise ValueError(f"unknown viz: {viz!r} in scene {sc.get('id', '?')!r}")

        return np.asarray(im)[:, :, ::-1]

    # Open sequential video streams for z2, z2_split.left/right, and z4
    streams = {}
    for sc in scenes:
        for key, cfg in [('z2', sc.get('z2')), ('z2L', (sc.get('z2_split') or {}).get('left')), ('z2R', (sc.get('z2_split') or {}).get('right')), ('z4', sc.get('z4'))]:
            if cfg and cfg.get('type') == 'video':
                streams[(sc['id'], key)] = VideoClipStream(res(cfg['src']), cfg.get('clipStart', 0.0))

    def get_media_bgr(sc, key, cfg, tw, th, local_t, dur):
        if cfg['type'] == 'video':
            return streams[(sc['id'], key)].get_cover_bgr(local_t, tw, th)
        kb = cfg.get('kenBurns', [1.0, 1.0])
        return render_still_bgr(res(cfg['src']), tw, th, parse_ay(cfg.get('pos')), lerp(kb[0], kb[1], local_t / dur))

    scene_starts = [s['start'] for s in scenes]
    canvas = np.full((H, W, 3), BG_BGR, dtype=np.uint8)
    prev_z2, prev_z4, cur_id = None, None, None

    def compose_frame(t):
        nonlocal prev_z2, prev_z4, cur_id
        t = clamp(t, 0.0, duration)
        s_idx = 0
        while s_idx + 1 < len(scene_starts) and t >= scene_starts[s_idx + 1]:
            s_idx += 1
        sc = scenes[s_idx]
        local_t = t - sc['start']
        dur = max(0.01, sc['end'] - sc['start'])

        if sc['id'] != cur_id:
            if cur_id is not None:
                prev_z2 = canvas[368:1046, :].copy()
                prev_z4 = canvas[1582:1920, :].copy()
            cur_id = sc['id']
            canvas[:] = BG_BGR

        canvas[0:359, :] = render_header(sc, t)
        wipe_x = int(W * ease_out_expo(local_t / 0.28))
        layout = sc.get('layout', 'standard')

        if layout == 'cold_open_full':
            z2_h, show_z3, show_z4 = 1552, False, False
        elif layout == 'hook_full':
            z2_h, show_z3, show_z4 = 1205, False, True
        elif layout == 'double_deck':
            z2_h, z3_y, z3_h, show_z3, show_z4 = 585, 962, 611, True, True
        elif layout == 'tall_media':
            z2_h, z3_y, z3_h, show_z3, show_z4 = 892, 1269, 304, True, True
        else:
            sy = int(clamp(sc.get('splitY', 1055), 760, 1380))
            z2_h, z3_y, z3_h, show_z3, show_z4 = sy - 9 - 368, sy, 1573 - sy, True, True

        if layout == 'double_deck' and sc.get('z2_deck'):
            canvas[368:368 + z2_h, :] = render_viz(sc['z2_deck'], t, sc, z2_h)
        elif sc.get('z2_split'):
            cL, cR = sc['z2_split']['left'], sc['z2_split']['right']
            imgL = get_media_bgr(sc, 'z2L', cL, 540, z2_h, local_t, dur)
            imgR = get_media_bgr(sc, 'z2R', cR, 540, z2_h, local_t, dur)
            canvas[368:368 + z2_h, 0:540] = imgL
            canvas[368:368 + z2_h, 540:1080] = imgR
            canvas[368:368 + z2_h, 540:541] = DIVIDER[::-1]
            stamp_badge_bgr(canvas, 16, 384, cL.get('badgeType', 'nasa'), cL['badgeSource'], cL.get('badgeDesc', ''), max_w=508)
            stamp_badge_bgr(canvas, 556, 384, cR.get('badgeType', 'nasa'), cR['badgeSource'], cR.get('badgeDesc', ''), max_w=508)
        elif sc.get('z2'):
            c2 = sc['z2']
            z2_new = get_media_bgr(sc, 'z2', c2, W, z2_h, local_t, dur)
            if prev_z2 is not None and z2_h == 678 and wipe_x < W:
                canvas[368:1046, :wipe_x] = z2_new[:, :wipe_x]
                canvas[368:1046, wipe_x:] = prev_z2[:, wipe_x:]
            else:
                canvas[368:368 + z2_h, :] = z2_new
            stamp_badge_bgr(canvas, 16, 384, c2.get('badgeType', 'nasa'), c2['badgeSource'], c2.get('badgeDesc', ''))
        canvas[368:369, :] = DIVIDER[::-1]
        if 368 + z2_h < H:
            canvas[368 + z2_h - 1:368 + z2_h, :] = DIVIDER[::-1]

        if show_z3 and sc.get('z3'):
            canvas[z3_y:z3_y + z3_h, :] = render_viz(sc['z3'], t, sc, z3_h)
            canvas[z3_y:z3_y + 1, :] = DIVIDER[::-1]
            canvas[z3_y + z3_h - 1:z3_y + z3_h, :] = DIVIDER[::-1]

        if show_z4 and sc.get('z4'):
            c4 = sc['z4']
            z4_new = get_media_bgr(sc, 'z4', c4, W, 338, local_t, dur)
            if prev_z4 is not None and wipe_x < W:
                canvas[1582:1920, :wipe_x] = z4_new[:, :wipe_x]
                canvas[1582:1920, wipe_x:] = prev_z4[:, wipe_x:]
            else:
                canvas[1582:1920, :] = z4_new
            stamp_badge_bgr(canvas, 16, 1598, c4.get('badgeType', 'nasa'), c4['badgeSource'], c4.get('badgeDesc', ''))
            canvas[1582:1583, :] = DIVIDER[::-1]

        return canvas

    # Fast single-frame PNG export mode (used by golden-frame parity tests)
    if out_mp4.lower().endswith('.png'):
        try:
            fr = compose_frame(fps_override if isinstance(fps_override, float) else (duration * 0.5))
            Image.fromarray(fr[:, :, ::-1]).save(out_mp4)
            return out_mp4
        finally:
            for vs in streams.values():
                vs.release()

    raw_vid = f"{out_mp4}.{os.getpid()}.tmp_video.mp4"
    writer = None
    try:
        # Act 5.6: prefer H.264 (avc1) when OpenH264 is available; fall back cleanly to mp4v
        used_codec = None
        for codec in ('avc1', 'mp4v'):
            cand = cv2.VideoWriter(raw_vid, cv2.VideoWriter_fourcc(*codec), fps, (W, H))
            if cand.isOpened():
                writer = cand
                used_codec = codec
                break
            cand.release()
        if writer is None:
            raise RuntimeError("Failed to initialize cv2.VideoWriter with avc1 or mp4v")

        print(f"Rendering {total_frames} frames ({W}x{H} @ {fps}fps, codec={used_codec}, {duration:.2f}s)...")
        for fi in range(total_frames):
            fr = compose_frame(fi / fps)
            writer.write(fr)
            if (fi + 1) % 500 == 0 or fi == total_frames - 1:
                el = time.time() - t0
                print(f"  Frame {fi+1:4d}/{total_frames} ({(fi+1)/total_frames*100:5.1f}%) | {el:5.1f}s ({(fi+1)/el:4.1f} fps)")

        writer.release()
        writer = None

        audio_abs = res(ep['audioFile']) if ep.get('audioFile') else ''
        if audio_abs and audio_abs.lower().endswith('.mp3') and os.path.exists(audio_abs):
            mux_mp4_with_mp3(raw_vid, audio_abs, out_mp4)
        else:
            os.replace(raw_vid, out_mp4)
        print(f"Done! Written to {out_mp4} ({os.path.getsize(out_mp4)/(1024*1024):.2f} MB)")
    finally:
        if writer is not None:
            writer.release()
        for vs in streams.values():
            vs.release()
        if os.path.exists(raw_vid):
            try:
                os.remove(raw_vid)
            except OSError:
                pass


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--episode', required=True, help='Path to episode JSON file')
    ap.add_argument('--out', default='output_reel.mp4', help='Output MP4 (or .png for single-frame golden render)')
    ap.add_argument('--fps', type=int, default=24, help='Frames per second (default: 24)')
    ap.add_argument('--at', type=float, default=None, help='Timestamp in seconds when --out ends with .png')
    args = ap.parse_args()
    render_episode(args.episode, args.out, args.at if args.out.lower().endswith('.png') else args.fps)
