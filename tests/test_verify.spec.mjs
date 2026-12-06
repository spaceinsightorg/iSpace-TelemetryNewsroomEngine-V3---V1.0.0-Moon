import test from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import { verifyEpisodeObject } from '../core/scripts/verify_episode.mjs';

function baseEpisode() {
  return {
    title: 'Unit_Test',
    width: 1080,
    height: 1920,
    fps: 30,
    duration: 10.0,
    audioFile: 'assets/narration_10s.mp3',
    totalParts: 2,
    scenes: [
      {
        id: 's1', start: 0.0, end: 5.0, layout: 'standard', part: 1,
        eyebrow: 'PART 1 OF 2', headline: ['ONE'],
        z2: { type: 'image', src: 'assets/orbital_hero.png' },
        z3: { viz: 'odometer_stamp', targetNumber: 100 },
        z4: { type: 'image', src: 'assets/orbital_hero.png' },
        sfx: 'click'
      },
      {
        id: 's2', start: 5.0, end: 10.0, layout: 'standard', part: 2,
        eyebrow: 'PART 2 OF 2', headline: ['TWO'],
        z2: { type: 'image', src: 'assets/orbital_hero.png' },
        z3: { viz: 'quote_card', line1: 'DONE' },
        z4: { type: 'image', src: 'assets/orbital_hero.png' },
        sfx: 'ping'
      }
    ]
  };
}

test('valid demo-minimal-shaped episode passes with zero errors', () => {
  const demoDir = path.resolve(process.cwd(), 'examples/demo-minimal');
  const { errors } = verifyEpisodeObject(baseEpisode(), demoDir, process.cwd());
  assert.equal(errors.length, 0, `Unexpected errors: ${errors.join('; ')}`);
});

test('overlapping scenes (>50ms) produce an error (Act 1.2)', () => {
  const ep = baseEpisode();
  ep.scenes[1].start = 4.8; // 200ms overlap
  const { errors } = verifyEpisodeObject(ep);
  assert.ok(errors.some(e => /overlaps previous scene/i.test(e)), `Expected overlap error, got: ${errors}`);
});

test('scene.end exceeding EPISODE.duration produces an error (Act 1.2)', () => {
  const ep = baseEpisode();
  ep.scenes[1].end = 11.0;
  const { errors } = verifyEpisodeObject(ep);
  assert.ok(errors.some(e => /exceeds EPISODE\.duration/i.test(e)), `Expected duration error, got: ${errors}`);
});

test('headlineAccentLine >= headline.length produces an error (Act 1.2)', () => {
  const ep = baseEpisode();
  ep.scenes[0].headlineAccentLine = 1; // headline has length 1
  const { errors } = verifyEpisodeObject(ep);
  assert.ok(errors.some(e => /headlineAccentLine/i.test(e)), `Expected accent error, got: ${errors}`);
});

test('unknown viz name rejected by JSON Schema via ajv (Act 2.2)', () => {
  const ep = baseEpisode();
  ep.scenes[0].z3.viz = 'totally_fake_viz';
  const { errors } = verifyEpisodeObject(ep);
  assert.ok(errors.some(e => /Schema/i.test(e)), `Expected schema error, got: ${errors}`);
});

test('missing SFX on cold_open_full emits a friendly nudge warning (Act 2.3)', () => {
  const ep = baseEpisode();
  ep.scenes[0].layout = 'cold_open_full';
  delete ep.scenes[0].sfx;
  const { warnings } = verifyEpisodeObject(ep);
  assert.ok(warnings.some(w => /has no sfx field/i.test(w)), `Expected SFX nudge warning, got: ${warnings}`);
});
