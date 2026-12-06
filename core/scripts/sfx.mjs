// Procedural documentary telemetry UI SFX synthesizer (44.1 kHz 16-bit mono WAV, zero external deps)
import fs from 'fs';

export function buildSfxTrack(scenes, durationSec, outWavPath) {
  const sr = 44100;
  const totalSamples = Math.ceil(durationSec * sr);
  const buf = new Float32Array(totalSamples);

  const addTone = (startSec, durSec, freqStart, freqEnd, gain, noiseMix = 0) => {
    const startIdx = Math.floor(startSec * sr);
    const len = Math.floor(durSec * sr);
    let phase = 0;
    for (let i = 0; i < len && startIdx + i < totalSamples; i++) {
      const u = i / len;
      const env = Math.sin(Math.min(1, u * 18) * Math.PI * 0.5) * Math.pow(1 - u, 2.2);
      const freq = freqStart + (freqEnd - freqStart) * u;
      phase += (2 * Math.PI * freq) / sr;
      const sig = Math.sin(phase) * (1 - noiseMix) + (Math.random() * 2 - 1) * noiseMix;
      buf[startIdx + i] += sig * env * gain;
    }
  };

  for (const s of scenes) {
    if (!s.sfx || s.sfx === 'none') continue;
    if (s.sfx === 'woosh')   addTone(s.start, 0.42, 160, 48, 0.32, 0.45);
    if (s.sfx === 'chapter') { addTone(s.start, 0.30, 140, 52, 0.28, 0.35); addTone(s.start + 0.04, 0.09, 1180, 1180, 0.14); }
    if (s.sfx === 'ping')    addTone(s.start + 0.05, 0.14, 1560, 1520, 0.16);
    if (s.sfx === 'click')   addTone(s.start + 0.02, 0.05, 920, 420, 0.18, 0.20);
    if (s.sfx === 'stamp')   addTone(s.start + 0.02, 0.18, 120, 38, 0.35, 0.30);
    if (s.sfx === 'alert')   { addTone(s.start + 0.04, 0.12, 520, 440, 0.20); addTone(s.start + 0.19, 0.12, 440, 390, 0.18); }
  }

  const pcm = Buffer.alloc(44 + totalSamples * 2);
  pcm.write('RIFF', 0);
  pcm.writeUInt32LE(36 + totalSamples * 2, 4);
  pcm.write('WAVEfmt ', 8);
  pcm.writeUInt32LE(16, 16);
  pcm.writeUInt16LE(1, 20);
  pcm.writeUInt16LE(1, 22);
  pcm.writeUInt32LE(sr, 24);
  pcm.writeUInt32LE(sr * 2, 28);
  pcm.writeUInt16LE(2, 32);
  pcm.writeUInt16LE(16, 34);
  pcm.write('data', 36);
  pcm.writeUInt32LE(totalSamples * 2, 40);
  for (let i = 0; i < totalSamples; i++) {
    // Soft-clipping limiter prevents hard-clip pops when overlapping SFX sum > |1|
    const v = Math.tanh(buf[i] * 0.9);
    pcm.writeInt16LE(Math.round(v * 32767), 44 + i * 2);
  }
  fs.writeFileSync(outWavPath, pcm);
  return { sampleRate: sr, totalSamples, outWavPath };
}
