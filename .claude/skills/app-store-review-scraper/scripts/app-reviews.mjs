// App Store reviews: one App Store URL in, its public reviews out (rows, CSV, XLSX, counts).
// No dependencies: the same file runs in Node 18+ (scripts/fetch.mjs) and in the browser
// (a copy in the website repo, public/assets/js/app-reviews-v3.js; keep both the same; a changed copy there gets a new version in its name).
// Source: Apple's public reviews feed, 50 reviews a page, 10 pages, so at most 500 newest reviews per country
// (page 11 answers HTTP 400; tested 22 Nov 2026 on Moovit). Stars given without a written review are not in it.
// Roastmyapp, 22 Nov 2026.

// Apple App Store storefronts (ISO 3166-1 alpha-2, lower case). A code without a store just returns nothing.
export const STOREFRONTS = ('us gb ca au nz ie in de fr es it nl br jp kr ' +
  'ae ag ai al am ao ar at az ba bb be bf bg bh bj bm bn bo bs bt bw by bz cd cg ch ci cl cm cn co cr cv cy cz dk dm do dz ' +
  'ec ee eg fi fj fm ga gd ge gh gm gr gt gw gy hk hn hr hu id il iq is jm jo ke kg kh kn kw ky kz la lb lc lk lr lt lu lv ly ' +
  'ma md me mg mk ml mn mo mr ms mt mu mv mw mx my mz na ne ng ni no np nr om pa pe pg ph pk pl pt pw py qa ro rs ru rw sa sb ' +
  'sc se sg si sk sl sn sr st sv sz tc td th tj tm tn to tr tt tw tz ua ug uy uz vc ve vg vn vu xk ye za zm zw').split(' ');

export const COLUMNS = ['date', 'country', 'stars', 'title', 'review', 'app_version', 'votes_helpful', 'votes_total'];

/** The numeric app id and the country of an App Store URL (or a bare id). Throws on anything else. */
export function parseAppUrl(input) {
  const s = String(input || '').trim();
  const id = (s.match(/(?:^|\/id|[?&]id=)(\d{6,12})(?:$|[/?&#])/) || [])[1];
  if (!id) throw new Error('Paste an App Store link like https://apps.apple.com/us/app/name/id123456789');
  const country = (s.match(/apps\.apple\.com\/([a-z]{2})\//i) || [])[1]?.toLowerCase() || 'us';
  const name = (s.match(/\/app\/([^/]+)\/id\d/) || [])[1] || '';
  return { id, country, name: decodeURIComponent(name) };
}

const feedUrl = (id, cc, page) =>
  `https://itunes.apple.com/${cc}/rss/customerreviews/page=${page}/id=${id}/sortby=mostrecent/json`;
const label = (o) => (o && o.label) || '';

function toRow(e, cc) {
  return {
    id: label(e.id), date: label(e.updated).slice(0, 10), country: cc.toUpperCase(),
    stars: Number(label(e['im:rating'])) || 0, title: label(e.title), review: label(e.content),
    app_version: label(e['im:version']), votes_helpful: Number(label(e['im:voteSum'])) || 0,
    votes_total: Number(label(e['im:voteCount'])) || 0,
  };
}

/** How many pages the feed says it has (from its "last" link); 1 when it does not say. */
function lastPage(feed) {
  const last = (feed.link || []).find((l) => l.attributes?.rel === 'last')?.attributes?.href || '';
  return Math.min(10, Number((last.match(/page=(\d+)/) || [])[1]) || 1);
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const FAILED = Symbol('failed');
// A run once sat "stuck" at 173 of 173 for 5 minutes, so every request ends after 12 s, answer
// read included, so one request Apple never answers cannot hold the run.
const TIMEOUT_MS = 12000;
async function getJson(url, fetchFn, tries = 3) {
  for (let i = 0; i < tries; i++) {
    const ctl = typeof AbortController === 'function' ? new AbortController() : null;
    const timer = setTimeout(() => ctl?.abort(), TIMEOUT_MS);
    try {
      const res = await fetchFn(url, ctl ? { signal: ctl.signal } : undefined).catch(() => null);
      if (res && res.ok) { const j = await res.json().catch(() => null); if (j) return j; }
      else if (res && res.status === 400) return null; // past the last page
    } finally { clearTimeout(timer); }
    await sleep(800 * (i + 1));
  }
  return FAILED;
}

// Apple sometimes answers a page with valid JSON and no reviews, then the full page a moment later: an empty page is
// asked again twice (1.5 s, then 3 s) before it counts as empty.
async function getPage(id, cc, page, fetchFn) {
  let got = await getJson(feedUrl(id, cc, page), fetchFn);
  for (const wait of [1500, 3000]) {
    if (got === null || (got !== FAILED && got?.feed?.entry)) return got;
    await sleep(wait);
    got = await getJson(feedUrl(id, cc, page), fetchFn);
  }
  return got;
}

/** Every review of one app in one country (up to 500); null when Apple did not answer (worth a later retry). */
export async function fetchCountry(id, cc, { fetchFn = fetch, delayMs = 250, first } = {}) {
  const rows = [];
  first ??= await getPage(id, cc, 1, fetchFn);
  if (first === FAILED) return null;
  const feed = first?.feed;
  if (!feed?.entry) return rows;
  const pages = lastPage(feed);
  const add = (f) => [].concat(f.entry || []).filter((e) => e['im:rating']).forEach((e) => rows.push(toRow(e, cc)));
  add(feed);
  for (let p = 2; p <= pages; p++) {
    await sleep(delayMs);
    const got = await getPage(id, cc, p, fetchFn);
    const next = got === FAILED ? null : got?.feed;
    if (got === null) break; // past the last page
    if (next?.entry) add(next); // an empty or failed page in the middle: skip it, keep reading the next ones
  }
  return rows;
}

/** Ratings per storefront from Apple's lookup ({cc: n}; 0 = the app is not sold there or has no ratings; -1 = no answer).
 *  The smart pass (speed board round 1, A1, 25 Nov 2026): about 2 s for all 155 storefronts. */
export async function storeRatings(id, { countries = STOREFRONTS, concurrency = 12, fetchFn = fetch } = {}) {
  const queue = [...countries], out = {};
  async function worker() {
    while (queue.length) {
      const cc = queue.shift();
      const j = await getJson(`https://itunes.apple.com/lookup?id=${id}&country=${cc}`, fetchFn, 2);
      out[cc] = j === FAILED || !j ? -1 : Number(j.results?.[0]?.userRatingCount) || 0;
    }
  }
  await Promise.all(Array.from({ length: concurrency }, worker));
  return out;
}

// The smart pass (speed board round 1, A1): countries Apple's lookup says have no ratings are not asked; every other country
// gets its first page asked once, biggest first; a country whose first page came back empty is asked again in two sweeps
// after the pass (Apple's flaky empty answer, R369), as many asks as before but without waiting in line. Pages after the
// first are read as before (an empty page in the middle asked again after 1.5 s and 3 s). The 10-app test of 25 Nov 2026
// showed a single ask loses small countries (Evoday: 23 countries instead of 27), so no country with ratings is skipped.
const SWEEPS = [1500, 3000];
// R447: the retry stage (the sweeps and the last pass) ends 60 s after the first pass at the latest; a country Apple has
// still not answered is named in the result (missed), a first page still empty counts as no reviews.
const RETRY_MS = 60000;

/** Every country, biggest first, several at a time.
 *  onProgress({done, total, cc, rows, found}) after each country; onCountry(cc, rows) with that country's rows (for saving
 *  progress and the live strip); skip: countries already read (a resumed run, board round 1, B2). */
export async function fetchAll(id, { countries = STOREFRONTS, concurrency = 6, onProgress, onCountry, skip = [], fetchFn = fetch, delayMs = 150, ratings } = {}) {
  const seen = new Set(), all = [], failed = [];
  ratings ||= await storeRatings(id, { countries, fetchFn });
  const order = (list) => list.sort((a, b) => (ratings[b] ?? -1) - (ratings[a] ?? -1) || countries.indexOf(a) - countries.indexOf(b));
  const done0 = countries.filter((cc) => skip.includes(cc) || ratings[cc] === 0);
  let done = done0.length;
  const total = countries.length;
  onProgress?.({ done, total, cc: '', rows: 0, found: 0 });
  const take = (rows) => { for (const r of rows) if (!seen.has(r.id)) { seen.add(r.id); all.push(r); } };
  // a country counts as done once, when the first pass has asked it; the sweeps and the last pass then say "retry"
  const finish = (cc, rows, retry, deadline) => { take(rows); onCountry?.(cc, rows); onProgress?.({ done, total, cc, rows: rows.length, found: all.length, retry, deadline }); };
  const step = (cc) => { done++; onProgress?.({ done, total, cc, rows: 0, found: all.length }); };
  const pool = async (list, fn) => { const q = [...list]; await Promise.all(Array.from({ length: concurrency }, async () => { while (q.length) { await fn(q.shift()); await sleep(delayMs); } })); };
  // pass 1: first pages once; a country with reviews is read to its last page right away
  let empty = [];
  await pool(order(countries.filter((cc) => !done0.includes(cc))), async (cc) => {
    const first = await getJson(feedUrl(id, cc, 1), fetchFn);
    if (first === FAILED) { failed.push(cc); step(cc); return; }
    if (!first?.feed?.entry) { empty.push(cc); step(cc); return; }
    const rows = await fetchCountry(id, cc, { fetchFn, delayMs, first });
    done++; finish(cc, rows);
  });
  // sweeps: the empty first pages asked again, after a pause; every progress call of the retry stage carries its deadline
  const deadline = Date.now() + RETRY_MS, open = () => Date.now() < deadline;
  const later = [];
  if (empty.length || failed.length) onProgress?.({ done, total, cc: '', rows: 0, found: all.length, retry: true, deadline });
  for (const wait of SWEEPS) {
    if (!empty.length || !open()) break;
    await sleep(wait);
    const again = order(empty); empty = [];
    await pool(again, async (cc) => {
      if (!open()) { later.push(cc); return; }
      const first = await getJson(feedUrl(id, cc, 1), fetchFn);
      if (first === FAILED) { failed.push(cc); return; }
      if (!first?.feed?.entry) { empty.push(cc); return; }
      finish(cc, await fetchCountry(id, cc, { fetchFn, delayMs, first }), true, deadline);
    });
  }
  for (const cc of [...empty, ...later]) finish(cc, [], true, deadline); // empty every time asked: no written reviews there
  // last pass: the countries Apple did not answer, 3 at a time after a pause, until the deadline
  const missed = [];
  if (failed.length && open()) await sleep(2000);
  const q = [...failed];
  await Promise.all(Array.from({ length: 3 }, async () => {
    while (q.length) {
      const cc = q.shift();
      if (!open()) { missed.push(cc); continue; }
      const rows = await fetchCountry(id, cc, { fetchFn, delayMs: delayMs * 2 });
      if (rows === null) missed.push(cc); else finish(cc, rows, true, deadline);
    }
  }));
  all.missed = missed; // countries still without an answer (shown to the user)
  return all.sort((a, b) => b.date.localeCompare(a.date) || a.country.localeCompare(b.country));
}

/** Counts by stars, by country and by month (the Excel file's second tab). */
export function counts(rows) {
  const tally = (key) => Object.entries(rows.reduce((m, r) => ((m[key(r)] = (m[key(r)] || 0) + 1), m), {}));
  return {
    stars: tally((r) => r.stars).sort((a, b) => b[0] - a[0]),
    country: tally((r) => r.country).sort((a, b) => b[1] - a[1]),
    month: tally((r) => r.date.slice(0, 7)).sort((a, b) => b[0].localeCompare(a[0])),
  };
}

function summaryRows(rows) {
  const c = counts(rows), out = [['Reviews', rows.length], [], ['Stars', 'Reviews']];
  c.stars.forEach(([k, v]) => out.push([Number(k), v]));
  out.push([], ['Country', 'Reviews']); c.country.forEach((x) => out.push(x));
  out.push([], ['Month', 'Reviews']); c.month.forEach((x) => out.push(x));
  out.push([], ['Source', "Apple's public App Store reviews feed: up to the 500 newest written reviews per country."]);
  return out;
}

// A text cell that starts with = + - @ (or a tab / return) would run as a formula when the CSV opens in Excel or Sheets;
// a leading ' makes it plain text (OWASP CSV injection). Numbers stay numbers. The XLSX writes inline strings, never formulas.
const cell = (v) => {
  let s = v == null ? '' : String(v);
  if (typeof v === 'string' && /^[=+\-@\t\r]/.test(s)) s = "'" + s;
  return /[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
};

/** CSV text with a BOM, so Excel opens accents and emoji correctly. */
export function toCsv(rows) {
  return '﻿' + [COLUMNS.join(','), ...rows.map((r) => COLUMNS.map((k) => cell(r[k])).join(','))].join('\r\n') + '\r\n';
}

// ---- A minimal XLSX writer: inline strings, a bold header row, a zip (deflate where CompressionStream exists). ----
const xmlEsc = (s) => String(s).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f￾￿]/g, '')
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const colName = (i) => { let s = ''; for (i++; i; i = Math.floor((i - 1) / 26)) s = String.fromCharCode(65 + ((i - 1) % 26)) + s; return s; };

function sheetXml(matrix, widths, boldRows) {
  const rowsXml = matrix.map((row, r) => `<row r="${r + 1}">` + row.map((v, c) => {
    const ref = colName(c) + (r + 1), st = boldRows.has(r) ? ' s="1"' : '';
    if (typeof v === 'number') return `<c r="${ref}"${st}><v>${v}</v></c>`;
    return `<c r="${ref}" t="inlineStr"${st}><is><t xml:space="preserve">${xmlEsc(v)}</t></is></c>`;
  }).join('') + '</row>').join('');
  const cols = widths.map((w, i) => `<col min="${i + 1}" max="${i + 1}" width="${w}" customWidth="1"/>`).join('');
  return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">' +
    '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>' +
    `<cols>${cols}</cols><sheetData>${rowsXml}</sheetData></worksheet>`;
}

const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
const crc32 = (b) => { let c = 0xffffffff; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };

async function deflateRaw(data) {
  if (typeof CompressionStream === 'undefined') return null;
  const stream = new Blob([data]).stream().pipeThrough(new CompressionStream('deflate-raw'));
  return new Uint8Array(await new Response(stream).arrayBuffer());
}

async function zip(files) {
  const enc = new TextEncoder(), parts = [], central = [];
  let offset = 0;
  const u16 = (v) => [v & 0xff, (v >>> 8) & 0xff], u32 = (v) => [v & 0xff, (v >>> 8) & 0xff, (v >>> 16) & 0xff, (v >>> 24) & 0xff];
  for (const [name, text] of files) {
    const raw = enc.encode(text), nm = enc.encode(name), crc = crc32(raw);
    const packed = await deflateRaw(raw), data = packed || raw, method = packed ? 8 : 0;
    const common = [...u16(20), ...u16(0x0800), ...u16(method), ...u16(0), ...u16(0x21), ...u32(crc), ...u32(data.length), ...u32(raw.length), ...u16(nm.length), ...u16(0)];
    const local = new Uint8Array([...u32(0x04034b50), ...common]);
    parts.push(local, nm, data);
    central.push(new Uint8Array([...u32(0x02014b50), ...u16(20), ...common, ...u16(0), ...u16(0), ...u16(0), ...u32(0), ...u32(offset)]), nm);
    offset += local.length + nm.length + data.length;
  }
  const size = central.reduce((s, p) => s + p.length, 0);
  const end = new Uint8Array([...u32(0x06054b50), ...u16(0), ...u16(0), ...u16(files.length), ...u16(files.length), ...u32(size), ...u32(offset), ...u16(0)]);
  const all = [...parts, ...central, end], out = new Uint8Array(all.reduce((s, p) => s + p.length, 0));
  let o = 0; for (const p of all) { out.set(p, o); o += p.length; }
  return out;
}

/** An .xlsx file (Promise of a Uint8Array): tab "Reviews" with every row, tab "Counts" with stars, countries and months. */
export async function toXlsx(rows) {
  const reviews = [COLUMNS, ...rows.map((r) => COLUMNS.map((k) => r[k]))];
  const sum = summaryRows(rows), bold = new Set(sum.map((r, i) => (typeof r[1] === 'string' && i > 0 ? i : -1)));
  const ns = 'http://schemas.openxmlformats.org', head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>';
  return zip([
    ['[Content_Types].xml', `${head}<Types xmlns="${ns}/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>`],
    ['_rels/.rels', `${head}<Relationships xmlns="${ns}/package/2006/relationships"><Relationship Id="rId1" Type="${ns}/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>`],
    ['xl/workbook.xml', `${head}<workbook xmlns="${ns}/spreadsheetml/2006/main" xmlns:r="${ns}/officeDocument/2006/relationships"><sheets><sheet name="Reviews" sheetId="1" r:id="rId1"/><sheet name="Counts" sheetId="2" r:id="rId2"/></sheets></workbook>`],
    ['xl/_rels/workbook.xml.rels', `${head}<Relationships xmlns="${ns}/package/2006/relationships"><Relationship Id="rId1" Type="${ns}/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${ns}/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Type="${ns}/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>`],
    ['xl/styles.xml', `${head}<styleSheet xmlns="${ns}/spreadsheetml/2006/main"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>`],
    ['xl/worksheets/sheet1.xml', sheetXml(reviews, [12, 9, 7, 32, 90, 12, 14, 12], new Set([0]))],
    ['xl/worksheets/sheet2.xml', sheetXml(sum, [16, 90], bold)],
  ]);
}

/** A file name stem like "moovit-498477945-app-store-reviews-2026-11-22". */
export function fileStem(app, today = new Date().toISOString().slice(0, 10)) {
  const slug = (app.name || 'app').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'app';
  return `${slug}-${app.id}-app-store-reviews-${today}`;
}
