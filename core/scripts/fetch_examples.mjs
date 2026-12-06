// Fetch optional heavy media packs for examples/artemis-ii and examples/engineering-explainer
// Keeps the Git repository lean while letting producers download large NASA/SpaceX raw assets on demand.
// Usage: node core/scripts/fetch_examples.mjs --example=artemis-ii [--base-url=https://github.com/daddyjonas125/telemetry-split-doc/releases/download/v1.1.0]
import fs from 'fs';
import path from 'path';

const args = Object.fromEntries(process.argv.slice(2).map(a => a.replace(/^--/, '').split('=')));
const example = args.example || 'artemis-ii';
const baseUrl = (args['base-url'] || process.env.TELEMETRY_ASSETS_URL || 'https://github.com/daddyjonas125/telemetry-split-doc/releases/download/v1.1.0').replace(/\/$/, '');
const targetDir = path.resolve(process.cwd(), 'examples', example, 'assets');
const manifestPath = path.resolve(process.cwd(), 'examples', example, 'assets_manifest.json');

if (!fs.existsSync(manifestPath)) {
  console.log(`No assets_manifest.json found for "${example}".`);
  console.log(`Tip: examples/demo-minimal/ already bundles all CC0 assets locally -- run:`);
  console.log(`  make render E=examples/demo-minimal/episode.js O=demo.mp4`);
  process.exit(0);
}

const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf-8'));
fs.mkdirSync(targetDir, { recursive: true });
console.log(`Fetching ${manifest.files.length} assets for examples/${example}/ from ${baseUrl}...`);

for (const fname of manifest.files) {
  const dest = path.join(targetDir, fname);
  if (fs.existsSync(dest)) {
    console.log(`  [SKIP] ${fname} (already present)`);
    continue;
  }
  const url = `${baseUrl}/${encodeURIComponent(fname)}`;
  const res = await fetch(url);
  if (!res.ok) {
    console.error(`  [WARN] HTTP ${res.status} fetching ${url}`);
    continue;
  }
  const buf = Buffer.from(await res.arrayBuffer());
  fs.writeFileSync(dest, buf);
  console.log(`  [OK]   ${fname} (${(buf.length / 1024).toFixed(1)} KB)`);
}
