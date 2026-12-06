import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { buildSfxTrack } from '../core/scripts/sfx.mjs';

test('buildSfxTrack writes valid 44.1kHz RIFF/WAVE PCM with soft limiter (Act 5.5)', () => {
  const outWav = path.join(os.tmpdir(), `sfx_test_${process.pid}.wav`);
  try {
    // Fire 5 loud overlapping SFX at the exact same timestamp to stress the tanh limiter
    const scenes = [
      { start: 0.2, sfx: 'woosh' },
      { start: 0.2, sfx: 'chapter' },
      { start: 0.2, sfx: 'stamp' },
      { start: 0.2, sfx: 'alert' },
      { start: 0.2, sfx: 'ping' }
    ];
    const info = buildSfxTrack(scenes, 2.0, outWav);
    const buf = fs.readFileSync(outWav);

    assert.equal(buf.toString('ascii', 0, 4), 'RIFF');
    assert.equal(buf.toString('ascii', 8, 12), 'WAVE');
    assert.equal(buf.toString('ascii', 36, 40), 'data');
    assert.equal(info.sampleRate, 44100);
    assert.equal(info.totalSamples, 88200);
    assert.equal(buf.length, 44 + info.totalSamples * 2);

    // Verify peak stays strictly below hard-clipping ceiling thanks to Math.tanh(x * 0.9)
    let maxAbs = 0;
    for (let i = 44; i < buf.length; i += 2) {
      const s = Math.abs(buf.readInt16LE(i));
      if (s > maxAbs) maxAbs = s;
    }
    assert.ok(maxAbs > 1000, 'Expected non-silent waveform');
    assert.ok(maxAbs < 32767, `Expected soft-limited peak < 32767, got ${maxAbs}`);
  } finally {
    if (fs.existsSync(outWav)) fs.unlinkSync(outWav);
  }
});
