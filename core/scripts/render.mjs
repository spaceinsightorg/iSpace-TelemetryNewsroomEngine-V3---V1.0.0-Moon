// Universal Playwright + FFmpeg 1080x1920 Broadcast Renderer (V1.1)
// Usage:
//   node core/scripts/render.mjs --episode=examples/demo-minimal/episode.js [--out=output.mp4] [--fps=30] [--crf=18]
//   node core/scripts/render.mjs --episode=... --draft
//   node core/scripts/render.mjs --episode=... --captions=path/to/script.vtt
import fs from 'fs';
import path from 'path';
import http from 'http';
import { pathToFileURL } from 'url';
import { spawn } from 'child_process';
import { chromium } from 'playwright';
import { buildSfxTrack } from './sfx.mjs';

const args = Object.fromEntries(
  process.argv.slice(2).map(a => {
    const [k, ...rest] = a.replace(/^--/, '').split('=');
    return [k, rest.length ? rest.join('=') : 'true'];
  })
);

const REPO_ROOT = path.resolve(process.cwd());
const EPISODE_REL = args.episode || 'examples/demo-minimal/episode.js';
const EPISODE_ABS = path.resolve(REPO_ROOT, EPISODE_REL);
if (!fs.existsSync(EPISODE_ABS)) {
  console.error(`[ERROR] Episode file not found: ${EPISODE_ABS}`);
  process.exit(1);
}

const EPISODE_DIR = path.dirname(EPISODE_ABS);
const { EPISODE } = await import(pathToFileURL(EPISODE_ABS).href);

const DRAFT = args.draft === 'true';
const FPS = Number(args.fps || (DRAFT ? 12 : (EPISODE.fps || 30)));
const CRF = String(args.crf || (DRAFT ? 28 : 18));
const PRESET = DRAFT ? 'ultrafast' : (args.preset || 'medium');
const USE_SFX = !DRAFT && args['no-sfx'] !== 'true';
const CAPTIONS_ABS = args.captions ? path.resolve(REPO_ROOT, args.captions) : null;
const OUT_MP4 = path.resolve(REPO_ROOT, args.out || path.join(EPISODE_DIR, `${EPISODE.title}${DRAFT ? '_draft' : ''}.mp4`));
const SFX_WAV = path.join(EPISODE_DIR, `.tmp_sfx_${process.pid}.wav`);

const resAsset = rel => path.resolve(EPISODE_DIR, rel);

// 1. Pre-flight asset check (supports z2, z2_split.left/right, z4, captions)
const required = new Set();
if (EPISODE.audioFile) required.add(resAsset(EPISODE.audioFile));
if (CAPTIONS_ABS) required.add(CAPTIONS_ABS);
for (const s of EPISODE.scenes) {
  if (s.z2?.src) required.add(resAsset(s.z2.src));
  if (s.z2_split?.left?.src) required.add(resAsset(s.z2_split.left.src));
  if (s.z2_split?.right?.src) required.add(resAsset(s.z2_split.right.src));
  if (s.z4?.src) required.add(resAsset(s.z4.src));
}
const missing = [...required].filter(f => !fs.existsSync(f));
if (missing.length) {
  console.error('\n[ERROR] Missing required asset files:');
  missing.forEach(m => console.error('  -', path.relative(REPO_ROOT, m)));
  process.exit(1);
}

const MIME = {
  '.html': 'text/html', '.js': 'application/javascript', '.mjs': 'application/javascript',
  '.css': 'text/css', '.json': 'application/json', '.vtt': 'text/vtt',
  '.ttf': 'font/ttf', '.otf': 'font/otf', '.woff2': 'font/woff2',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp',
  '.mp4': 'video/mp4', '.mov': 'video/quicktime', '.webm': 'video/webm',
  '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.m4a': 'audio/mp4'
};

let server = null;
let browser = null;

try {
  // 2. Procedural SFX track
  if (USE_SFX) {
    console.log('[1/4] Synthesizing procedural telemetry SFX...');
    buildSfxTrack(EPISODE.scenes, EPISODE.duration, SFX_WAV);
  } else {
    console.log(`[1/4] Skipping SFX (${DRAFT ? '--draft mode' : '--no-sfx'})`);
  }

  // 3. Hardened local static server (path-traversal guard + Byte-Range support)
  server = http.createServer((req, res) => {
    const cleanUrl = decodeURIComponent((req.url || '/').split('?')[0]);
    const relTarget = cleanUrl === '/' ? 'core/engine/index.html' : cleanUrl.replace(/^\/+/, '');
    const resolved = path.resolve(REPO_ROOT, relTarget);
    if (!resolved.startsWith(REPO_ROOT + path.sep) && resolved !== REPO_ROOT) {
      res.writeHead(403);
      return res.end('Forbidden');
    }
    if (!fs.existsSync(resolved) || fs.statSync(resolved).isDirectory()) {
      res.writeHead(404);
      return res.end('Not found');
    }
    const stat = fs.statSync(resolved);
    const ext = path.extname(resolved).toLowerCase();
    const range = req.headers.range;
    if (range) {
      const [s, e] = range.replace(/bytes=/, '').split('-');
      const start = parseInt(s, 10);
      const end = e ? parseInt(e, 10) : stat.size - 1;
      res.writeHead(206, {
        'Content-Range': `bytes ${start}-${end}/${stat.size}`,
        'Accept-Ranges': 'bytes',
        'Content-Length': end - start + 1,
        'Content-Type': MIME[ext] || 'application/octet-stream'
      });
      fs.createReadStream(resolved, { start, end }).pipe(res);
    } else {
      res.writeHead(200, { 'Content-Length': stat.size, 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(resolved).pipe(res);
    }
  });

  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const port = server.address().port;
  const epUrlPath = '/' + path.relative(REPO_ROOT, EPISODE_ABS).split(path.sep).join('/');
  console.log(`[2/4] Local server at http://127.0.0.1:${port} | episode=${epUrlPath}`);

  // 4. Launch Chromium (domcontentloaded + explicit renderAt & fonts readiness — never networkidle)
  browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: EPISODE.width, height: EPISODE.height }, deviceScaleFactor: 1 });
  const renderUrl = `http://127.0.0.1:${port}/core/engine/index.html?render=1${DRAFT ? '&draft=1' : ''}&episode=${encodeURIComponent(epUrlPath)}`;
  await page.goto(renderUrl, { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => typeof window.renderAt === 'function', { timeout: 15000 });
  await page.evaluate(() => document.fonts.ready);

  const totalFrames = Math.ceil(EPISODE.duration * FPS);
  console.log(`[3/4] Rendering ${totalFrames} frames (${EPISODE.width}x${EPISODE.height} @ ${FPS}fps, preset=${PRESET}, crf=${CRF}) -> ${path.relative(REPO_ROOT, OUT_MP4)}`);

  const ffArgs = ['-y', '-f', 'image2pipe', '-vcodec', 'png', '-r', String(FPS), '-i', '-'];
  const hasAudio = Boolean(EPISODE.audioFile);
  let nextInputIdx = 1;
  let audioIdx = null;
  let sfxIdx = null;
  let capIdx = null;

  if (hasAudio) {
    ffArgs.push('-i', resAsset(EPISODE.audioFile));
    audioIdx = nextInputIdx++;
  }
  if (USE_SFX) {
    ffArgs.push('-i', SFX_WAV);
    sfxIdx = nextInputIdx++;
  }
  if (CAPTIONS_ABS) {
    ffArgs.push('-i', CAPTIONS_ABS);
    capIdx = nextInputIdx++;
  }

  if (audioIdx !== null && sfxIdx !== null) {
    ffArgs.push(
      '-filter_complex', `[${audioIdx}:a]volume=1.0[vo];[${sfxIdx}:a]volume=0.35[sfx];[vo][sfx]amix=inputs=2:duration=first:dropout_transition=0[aout]`,
      '-map', '0:v:0', '-map', '[aout]'
    );
  } else if (audioIdx !== null) {
    ffArgs.push('-map', '0:v:0', '-map', `${audioIdx}:a:0`);
  } else if (sfxIdx !== null) {
    ffArgs.push('-map', '0:v:0', '-map', `${sfxIdx}:a:0`);
  } else {
    ffArgs.push('-map', '0:v:0');
  }

  if (capIdx !== null) {
    ffArgs.push('-map', `${capIdx}:0`, '-c:s', 'mov_text', '-metadata:s:s:0', 'language=eng');
  }

  ffArgs.push('-c:v', 'libx264', '-preset', PRESET, '-crf', CRF, '-pix_fmt', 'yuv420p');
  if (audioIdx !== null || sfxIdx !== null) {
    ffArgs.push('-c:a', 'aac', '-b:a', '192k');
  }
  ffArgs.push('-movflags', '+faststart', '-shortest', OUT_MP4);

  const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'inherit', 'inherit'] });

  for (let i = 0; i < totalFrames; i++) {
    await page.evaluate(sec => window.renderAt(sec), i / FPS);
    const png = await page.screenshot({ type: 'png' });
    if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0 || i === totalFrames - 1) {
      process.stdout.write(`\r    Frame ${i + 1}/${totalFrames} (${((i + 1) / totalFrames * 100).toFixed(1)}%)`);
    }
  }
  console.log('\n[4/4] Finalizing H.264/AAC MP4...');
  ff.stdin.end();
  await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error(`ffmpeg exited ${c}`))));
  console.log(`Done! Output written to ${OUT_MP4}`);
} finally {
  if (browser) await browser.close().catch(() => {});
  if (server) server.close();
  if (fs.existsSync(SFX_WAV)) fs.unlinkSync(SFX_WAV);
}
