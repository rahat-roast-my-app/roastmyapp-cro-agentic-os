#!/usr/bin/env node
// App Store reviews to CSV + XLSX, for the customer-voice-mining skill.
//   node .claude/skills/app-store-review-scraper/scripts/fetch.mjs <App Store URL or app id> [--out <dir>] [--countries us,gb,de]
// Default: every App Store country, merged and de-duplicated; files land in --out (default: the current directory):
//   <app>-<id>-app-store-reviews-<date>.csv and .xlsx (tabs "Reviews" and "Counts").
// Needs itunes.apple.com allowed on the cloud environment. In a cloud
// session Node's fetch must use the proxy: run it as NODE_USE_ENV_PROXY=1 node .claude/skills/app-store-review-scraper/scripts/fetch.mjs …
import fs from 'node:fs';
import path from 'node:path';
import { parseAppUrl, fetchAll, toCsv, toXlsx, fileStem, counts, STOREFRONTS } from './app-reviews.mjs';

const args = process.argv.slice(2);
const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args.splice(i, 2)[1] : undefined; };
const outDir = opt('--out') || '.';
const countries = opt('--countries')?.split(',').map((s) => s.trim().toLowerCase()) || STOREFRONTS;
if (!args[0]) { console.error('usage: node .claude/skills/app-store-review-scraper/scripts/fetch.mjs <App Store URL> [--out dir] [--countries us,gb]'); process.exit(1); }

const app = parseAppUrl(args[0]);
const probe = await fetch(`https://itunes.apple.com/us/rss/customerreviews/page=1/id=${app.id}/sortby=mostrecent/json`).catch((e) => e);
if (!probe.ok) { console.error(`Apple's feed is not reachable (${probe.status || probe.cause?.code || probe.message}). In a cloud session: NODE_USE_ENV_PROXY=1, and itunes.apple.com allowed.`); process.exit(2); }
console.log(`App ${app.name || ''} id ${app.id}: ${countries.length} countries`);
const t0 = Date.now();
const rows = await fetchAll(app.id, {
  countries,
  onProgress: ({ done, total, cc, rows: n, found }) => n && console.log(`  ${String(done).padStart(3)}/${total} ${cc}: ${n} (total ${found})`),
});
fs.mkdirSync(outDir, { recursive: true });
const stem = path.join(outDir, fileStem(app));
fs.writeFileSync(`${stem}.csv`, toCsv(rows));
fs.writeFileSync(`${stem}.xlsx`, await toXlsx(rows));
const c = counts(rows);
console.log(`${rows.length} reviews from ${c.country.length} countries in ${Math.round((Date.now() - t0) / 1000)} s`);
if (rows.missed?.length) console.log(`Apple did not answer for: ${rows.missed.join(', ')} (run again later to fill them in)`);
console.log(`stars: ${c.stars.map(([s, n]) => `${s}★ ${n}`).join(', ')}`);
console.log(`-> ${stem}.csv\n-> ${stem}.xlsx`);
