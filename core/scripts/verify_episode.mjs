// Schema-backed pre-render validator for episode.js files (V1.1)
// Single source of truth: core/engine/episode.schema.json via ajv (Draft 2020-12).
// Usage: node core/scripts/verify_episode.mjs --episode=examples/demo-minimal/episode.js
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';
import { fileURLToPath, pathToFileURL } from 'url';
import Ajv2020 from 'ajv/dist/2020.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SCHEMA_PATH = path.resolve(__dirname, '../engine/episode.schema.json');
const schema = JSON.parse(fs.readFileSync(SCHEMA_PATH, 'utf-8'));

const ajv = new Ajv2020({ allErrors: true, strict: false });
const validateSchema = ajv.compile(schema);

function probeDuration(videoAbsPath) {
  try {
    const out = execFileSync(
      'ffprobe',
      ['-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', videoAbsPath],
      { encoding: 'utf-8', stdio: ['ignore', 'pipe', 'ignore'] }
    ).trim();
    const val = parseFloat(out);
    return Number.isFinite(val) ? val : null;
  } catch {
    return null; // ffprobe absent or unreadable: skip clip-bound check silently
  }
}

export function verifyEpisodeObject(EPISODE, epDir = process.cwd(), repoRoot = process.cwd()) {
  const errors = [];
  const warnings = [];

  // 1. JSON Schema validation (single source of truth for layouts, 28 viz names, splitY, mediaItem, sfx)
  const schemaOk = validateSchema(EPISODE);
  if (!schemaOk && validateSchema.errors) {
    for (const err of validateSchema.errors) {
      errors.push(`Schema ${err.instancePath || '/'}: ${err.message}${err.params?.allowedValues ? ` (${err.params.allowedValues.join(', ')})` : ''}`);
    }
  }

  // 2. Semantic checks that cannot be expressed cleanly in JSON Schema
  let prevEnd = 0;
  for (const [i, s] of (EPISODE.scenes || []).entries()) {
    if (s.start >= s.end) {
      errors.push(`Scene #${i} (${s.id}): start (${s.start}) >= end (${s.end})`);
    }
    if (typeof EPISODE.duration === 'number' && s.end > EPISODE.duration + 0.001) {
      errors.push(`Scene #${i} (${s.id}): end (${s.end}s) exceeds EPISODE.duration (${EPISODE.duration}s)`);
    }
    if (typeof s.headlineAccentLine === 'number' && Array.isArray(s.headline) && s.headlineAccentLine >= s.headline.length) {
      errors.push(`Scene #${i} (${s.id}): headlineAccentLine (${s.headlineAccentLine}) >= headline.length (${s.headline.length})`);
    }

    // Scene continuity: overlap > 50 ms is an ERROR; gap > 50 ms is a WARNING reporting its size
    if (i > 0) {
      const delta = s.start - prevEnd;
      if (delta < -0.05) {
        errors.push(`Scene #${i} (${s.id}): overlaps previous scene by ${Math.abs(delta).toFixed(3)}s (prevEnd=${prevEnd}s, start=${s.start}s)`);
      } else if (delta > 0.05) {
        warnings.push(`Scene #${i} (${s.id}): gap of ${delta.toFixed(3)}s after previous scene (prevEnd=${prevEnd}s, start=${s.start}s)`);
      }
    }
    prevEnd = s.end;

    // Friendly nudge: missing SFX on major grid breaks
    if ((s.layout === 'cold_open_full' || s.z3?.viz === 'orange_banner') && !s.sfx) {
      warnings.push(`Scene #${i} (${s.id}): grid break (${s.layout === 'cold_open_full' ? 'cold_open_full' : 'orange_banner'}) has no sfx field (set sfx: "woosh" / "stamp", or "none" for intentional silence)`);
    }

    // Media asset presence & optional ffprobe clip-bound check
    const sceneDur = Math.max(0, s.end - s.start);
    const mediaSlots = [
      ['z2', s.z2],
      ['z2_split.left', s.z2_split?.left],
      ['z2_split.right', s.z2_split?.right],
      ['z4', s.z4]
    ];
    for (const [slotName, media] of mediaSlots) {
      if (!media?.src) continue;
      const absMedia = path.resolve(epDir, media.src);
      if (!fs.existsSync(absMedia)) {
        warnings.push(`Scene #${i} (${s.id}) [${slotName}]: asset not found at ${path.relative(repoRoot, absMedia)}`);
      } else if (media.type === 'video') {
        const clipDur = probeDuration(absMedia);
        const neededEnd = (media.clipStart || 0) + sceneDur;
        if (clipDur !== null && neededEnd > clipDur + 0.05) {
          const shortfall = (neededEnd - clipDur).toFixed(2);
          warnings.push(`Scene #${i} (${s.id}) [${slotName}]: clip ends ${shortfall}s short (needs ${neededEnd.toFixed(2)}s, source is ${clipDur.toFixed(2)}s)`);
        }
      }
    }
  }

  if (EPISODE.scenes?.length && Math.abs(prevEnd - EPISODE.duration) > 0.1) {
    errors.push(`Last scene end (${prevEnd}) does not match EPISODE.duration (${EPISODE.duration})`);
  }
  if (EPISODE.audioFile) {
    const absAudio = path.resolve(epDir, EPISODE.audioFile);
    if (!fs.existsSync(absAudio)) {
      warnings.push(`Audio file not found at ${path.relative(repoRoot, absAudio)}`);
    }
  }

  return { errors, warnings };
}

// CLI entry point
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const args = Object.fromEntries(process.argv.slice(2).map(a => a.replace(/^--/, '').split('=')));
  const epAbs = path.resolve(process.cwd(), args.episode || 'examples/demo-minimal/episode.js');
  if (!fs.existsSync(epAbs)) {
    console.error(`[FAIL] Episode file not found: ${epAbs}`);
    process.exit(1);
  }
  const epDir = path.dirname(epAbs);
  const { EPISODE } = await import(pathToFileURL(epAbs).href);
  const { errors, warnings } = verifyEpisodeObject(EPISODE, epDir, process.cwd());

  console.log(`\nValidated ${path.relative(process.cwd(), epAbs)} (${EPISODE.scenes?.length || 0} scenes, ${EPISODE.duration}s)`);
  if (warnings.length) {
    console.log('\nWarnings:');
    warnings.forEach(w => console.log('  [WARN]', w));
  }
  if (errors.length) {
    console.error('\nErrors:');
    errors.forEach(e => console.error('  [FAIL]', e));
    process.exit(1);
  }
  console.log('[OK] Episode schema, timelines, layouts, splitY, z2_split, and viz modules are valid.\n');
}
