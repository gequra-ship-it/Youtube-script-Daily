#!/usr/bin/env node
// @ts-check
// film_check — the edit of an episode, checked without a browser and without a picture: every chapter's shots, people and marks as
// episode.js plans them, at the real length of the chapter.
//
//   node tools/check/film_check.mjs videos/<slug> [--chapter N] [--shots] [--seconds S] [--timing timing.json]
//   node tools/check/film_check.mjs videos/<slug> --chapter N --sheet out.png [--cols 5] [--at 3,20,41]     the middle of every shot, drawn on the CPU
//
// Errors (exit 1): shots that do not tile the chapter, a shot over 30 s, the same mark and size twice running, a jolt under 40 px, a
// move or walk that ends long before its shot, a frame in which nothing at all can move for more than 6 s, an unknown mark, kind or
// role (the plan throws), somebody off the floor or outside the world, a shot of a person whose head is not in the picture, or who
// is not there. Notes: things to look at. Times: timing.json of the last render, else the words of the script at 2.15 a second.

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { installDomShim } from '../../pixelcore/scripts/node-run.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '..', '..');
/** words a second of the narrator, pauses included */
const WPS = 2.15;
/** how long a picture may hold in which nothing can move, s */
const FROZEN = 6;

function args(/** @type {string[]} */ argv) {
  const o = /** @type {any} */ ({ dir: '', chapter: null, shots: false, seconds: 0, timing: '', sheet: '', cols: 5, at: null });
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i], next = () => { if (argv[i + 1] === undefined) throw new Error(`${a} needs a value`); return argv[++i]; };
    if (a === '--chapter') o.chapter = Number(next()); else if (a === '--shots') o.shots = true; else if (a === '--seconds') o.seconds = Number(next());
    else if (a === '--timing') o.timing = next(); else if (a === '--sheet') o.sheet = next(); else if (a === '--cols') o.cols = Number(next());
    else if (a === '--at') o.at = next().split(',').map(Number); else if (!a.startsWith('-')) o.dir = a; else throw new Error(`unknown option ${a}`);
  }
  if (!o.dir) throw new Error('film_check: which folder? node tools/check/film_check.mjs videos/<slug>');
  return o;
}

/** words of each paragraph of the episode's script, or null */
function wordsOf(/** @type {string} */ dir) {
  const used = path.join(ROOT, 'scripts', 'daily', 'used'), slug = path.basename(dir);
  let file = '';
  try { const own = JSON.parse(fs.readFileSync(path.join(dir, 'video.json'), 'utf8')).script; if (own) file = path.join(dir, own); } catch { /* no video.json */ }
  if (!file && fs.existsSync(used)) { const f = fs.readdirSync(used).find((q) => q.startsWith(`${slug}__`)); if (f) file = path.join(used, f); }
  if (!file || !fs.existsSync(file)) return null;
  const body = fs.readFileSync(file, 'utf8').split('=== 1부: TTS 입력용 전문 ===')[1]?.split(/^=== .* ===\s*$/m)[0];
  return body ? body.trim().split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean).map((p) => p.split(/\s+/).length) : null;
}

/** seconds of a chapter and where its paragraphs start @param {any} c a chapter of film.json @param {any} o */
export function clockOf(c, o) {
  const real = o.timing?.chapters?.find((/** @type {any} */ q) => q.id === c.id);
  if (real && !o.seconds) return { seconds: real.seconds, extra: real.extra, from: 'timing.json' };
  const [a, b] = c.paras ?? [1, 1];
  if (!c.paras) return { seconds: o.seconds || c.seconds || 24, extra: c.extra ?? '', from: 'no paragraphs' };
  const w = Array.from({ length: b - a + 1 }, (_, i) => o.words?.[a - 1 + i] ?? 45), sum = w.reduce((x, y) => x + y, 0), seconds = o.seconds || c.seconds || sum / WPS;
  let t = 0;
  const pt = w.map((n) => { const at = t; t += (n / sum) * seconds; return Math.round(at * 100) / 100; });
  return { seconds: Math.round(seconds * 100) / 100, extra: [c.extra, `p0=${a}`, `pt=${pt.join(',')}`].filter(Boolean).join('&'), from: c.seconds ? 'film.json' : o.words ? 'words' : '45 words a paragraph' };
}

/** The plan of a page: its createMysteryFilm() call, caught. @param {string} page the scene.js @param {string} search @returns {Promise<any>} */
export async function planOf(page, search) {
  installDomShim(`?${search}`);
  const g = /** @type {any} */ (globalThis);
  let got = null;
  g.__filmSink = (/** @type {any} */ q) => { got = q; };
  try { await import(`${pathToFileURL(page).href}?${search}&n=${planOf.n++}`); } finally { delete g.__filmSink; }
  if (!got) throw new Error(`${page} made no film (runEpisode or createMysteryFilm)`);
  return got;
}
planOf.n = 0;

/** All that can be said about a planned chapter. @param {any} film what planOf() caught @param {{ evalShot: any, auditShots: any, frameOf: any }} lib */
export function judge(film, lib) {
  const { shots, duration, W, H, worldW, worldH, seed } = film, plan = film.cfg.plan ?? null;
  const errors = /** @type {string[]} */ ([]), notes = /** @type {string[]} */ ([]);
  if (!shots?.length) return { errors: ['no shots (cameraKeys: a sample)'], notes, seconds: 0 };
  const a = lib.auditShots(shots, duration, { W, H, minShots: plan ? plan.C.minShots ?? Math.floor(duration / 22) : 0 });
  errors.push(...a.errors); notes.push(...a.notes);
  const t0 = (/** @type {any} */ s) => s.t0 ?? s.u0 * duration, t1 = (/** @type {any} */ s) => s.t1 ?? s.u1 * duration;
  const name = (/** @type {any} */ s, /** @type {number} */ i) => `shot ${i + 1} (p${s.p ?? '?'} ${t0(s).toFixed(1)}-${t1(s).toFixed(1)} s ${s.type} ${s.on ?? ''} ${s.size ?? ''})`;
  let frozen = 0, dark = 0, longDark = 0;
  /** who is in a shot, in px of the picture: [left, top, right, bottom, head row] */
  const seen = (/** @type {any} */ q, /** @type {any} */ st, /** @type {number} */ t) => {
    const l = q.lane, [sx, sy] = l.shift(st.camX, st.camY), x = q.track.at(t).x + sx - st.camX, feet = l.y + sy - st.camY + (q.rec.dy ?? 0), low = ['sit', 'drive', 'row', 'kneel', 'crouch'].includes(q.rec.pose), lying = ['sleep', 'lie'].includes(q.rec.pose);
    const high = l.size * (lying ? 0.25 : low ? 0.75 : 1), cw = W / st.zoom, ch = H / st.zoom, x0 = Math.max(0, Math.min(W - cw, st.focusX * W - cw / 2)), y0 = Math.max(0, Math.min(H - ch, st.focusY * H - ch / 2));
    return { left: x - 8 - x0, right: x + 8 - x0, top: feet - high - y0, bottom: feet - y0, head: feet - high * 0.9 - y0, cw, ch };
  };
  const there = (/** @type {any} */ q, /** @type {number} */ m) => !q.window || (m >= q.window[0] && m < q.window[1]);
  shots.forEach((/** @type {any} */ s, /** @type {number} */ i) => {
    const a0 = t0(s), a1 = t1(s), mid = (a0 + a1) / 2, n = Math.max(1, Math.round((a1 - a0) * 24));
    let last = '', still = 0, worst = 0;
    const people = plan ? plan.people.filter((/** @type {any} */ q) => there(q, mid)) : [];
    for (let f = 0; f < n; f++) {
      const t = a0 + (f + 0.5) / 24, st = lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), key = `${st.camX},${st.camY},${st.zoom}`;
      dark = st.cutFade > 0.5 ? dark + 1 : 0; longDark = Math.max(longDark, dark);
      let alive = key !== last;
      if (!alive && plan) {
        alive = Boolean(s.closeup) || Boolean(s.bay && plan.inserts.find((/** @type {any} */ q) => q.id === s.bay)?.def.draw);
        if (!alive && !s.bay) {
          alive = people.some((/** @type {any} */ q) => { const b = seen(q, st, t); return b.right > 0 && b.left < b.cw; })
            || plan.effects.some((/** @type {any} */ q) => q.whole && (!q.window || (t >= q.window[0] && t < q.window[1]))) || plan.places.some((/** @type {any} */ b) => b.def.movers)
            || [...plan.actors, ...plan.effects].some((/** @type {any} */ q) => { if (!there(q, mid)) return false; const x = (q.mark.at ? q.mark.at(t).x : q.mark.x) * q.lane.p + q.lane.shift(st.camX, st.camY)[0] - st.camX; return x > -60 && x < W + 60; });
        }
      } else if (!alive) alive = st.walking;
      still = alive ? 0 : still + 1; worst = Math.max(worst, still); last = key;
    }
    worst /= 24;
    if (worst > FROZEN) { frozen += worst; (plan ? errors : notes).push(`${name(s, i)}: ${plan ? 'nothing can move' : 'the camera and the walker stand'} for ${worst.toFixed(1)} s`); }
    if (!plan || s.bay) return;
    // the one a shot is about is there, and the face is in the picture
    const who = plan.people.find((/** @type {any} */ q) => q.id === (s.who ?? s.on));
    if (!who) return;
    if (!there(who, mid)) { errors.push(`${name(s, i)}: ${who.id} is not there then (p ${JSON.stringify(who.rec.p)})`); return; }
    for (const t of [a0 + 0.1, mid, a1 - 0.1]) {
      const b = seen(who, lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), t), room = 3;
      if (b.right < room || b.left > b.cw - room) { (t === mid ? errors : notes).push(`${name(s, i)}: ${who.id} is out of the picture at ${t.toFixed(1)} s`); break; }
      if (b.head < room || b.head > b.ch - room) { errors.push(`${name(s, i)}: the head of ${who.id} is cut off`); break; }
      if (t === mid && ['wide', 'full'].includes(s.size) && b.bottom > b.ch + 1 && !who.lane.depth) notes.push(`${name(s, i)}: the feet of ${who.id} are cut off in a ${s.size} shot`);
    }
  });
  if (longDark / 24 > 0.2) errors.push(`near-black for ${(longDark / 24).toFixed(2)} s at a cut`);
  if (plan) {
    for (const q of plan.people) {
      const x = /** @type {number[]} */ ([]);
      for (let t = 0; t <= duration; t += 0.5) if (!q.window || (t >= q.window[0] && t < q.window[1])) x.push(q.track.at(t).x / q.lane.p);
      if (x.length && !q.lane.depth && (Math.min(...x) < 0 || Math.max(...x) > plan.playW)) errors.push(`${q.id}: walks out of the world (x ${Math.round(Math.min(...x))} to ${Math.round(Math.max(...x))}, the world is 0 to ${plan.playW})`);
      if (q.rec.dy) notes.push(`${q.id}: stands ${q.rec.dy} px beside the floor on purpose (dy)`);
      if (!q.lane.depth && (q.lane.y > worldH - 4 || q.lane.y < 60)) errors.push(`${q.id}: the floor row ${q.lane.y} is not in the picture (world ${worldH} px high)`);
      if (plan.space && Math.abs(plan.space.laneAt(plan.space.lane + q.lane.depth).y - q.lane.y) > 1.01) errors.push(`${q.id}: feet on row ${q.lane.y}, the floor of that lane is ${plan.space.laneAt(plan.space.lane + q.lane.depth).y.toFixed(1)}`);
      if (q.lane.size < 14) notes.push(`${q.id}: ${q.lane.size.toFixed(0)} px tall at depth ${q.lane.depth}: too small to read as a person`);
    }
    for (const q of [...plan.actors, ...plan.effects]) if (!q.whole && !q.lane.depth && (q.mark.x < -80 || q.mark.x > plan.playW + 80)) errors.push(`${q.id}: at x ${Math.round(q.mark.x)}, outside the world`);
    const hero = plan.people[0];
    if (hero && shots.length > 5) {
      const n = shots.filter((/** @type {any} */ s) => { const m = (t0(s) + t1(s)) / 2; if (s.closeup === hero.id) return true; if (s.bay || !there(hero, m)) return false; const b = seen(hero, lib.evalShot(shots, m, duration, W, H, worldW, worldH, seed), m); return b.right > 0 && b.left < b.cw; }).length;
      if (n < shots.length * 0.25) notes.push(`${hero.id} is in ${n} of ${shots.length} shots`);
    }
    const wide = shots.filter((/** @type {any} */ s) => s.size === 'wide' && !s.bay).length; if (wide > shots.length * 0.7) notes.push(`${wide} of ${shots.length} shots are wide: cut closer now and then`);
  }
  return { errors, notes, frozen };
}

/** a line a shot */
const table = (/** @type {any[]} */ shots, /** @type {number} */ D) => shots.map((s, i) => `  ${String(i + 1).padStart(3)} ${(s.t0 ?? s.u0 * D).toFixed(1).padStart(6)} ${((s.t1 ?? s.u1 * D) - (s.t0 ?? s.u0 * D)).toFixed(1).padStart(5)}s p${String(s.p ?? '-').padEnd(4)} ${String(s.type).padEnd(8)} ${String(s.on ?? '').padEnd(16)} ${String(s.size ?? s.zoom ?? '').padEnd(8)} x ${s.x0}${s.auto ? '  (auto)' : ''}${s.cut === 'dip' ? '  dip' : ''}`).join('\n');

/** The middle of every shot, as the film will frame it, drawn by the page's own renderer on the CPU. */
async function sheet(/** @type {string} */ page, /** @type {string} */ search, /** @type {any} */ film, /** @type {any} */ o) {
  const { drawPage } = await import('../../pixelcore/scripts/preview.mjs'), { encodePNG } = await import('../../pixelcore/scripts/lib/png.mjs'), { expandFrame } = await import('../build/zoom.mjs');
  const D = film.duration, times = o.at?.slice().sort((/** @type {number} */ a, /** @type {number} */ b) => a - b) ?? film.shots.map((/** @type {any} */ s) => ((s.t0 ?? s.u0 * D) + (s.t1 ?? s.u1 * D)) / 2), pg = await drawPage(page, { params: search, timeout: 600 });
  const cols = Math.min(o.cols, times.length), rows = Math.ceil(times.length / cols), cw = 480, ch = 270, gap = 4, TW = cols * (cw + gap) + gap, TH = rows * (ch + gap) + gap, out = new Uint32Array(TW * TH).fill(0xff18120c);
  const cell = new Uint32Array(cw * ch);
  // (in rising order: played on, not sought)
  for (let i = 0; i < times.length; i++) {
    await pg.frame({ to: Math.round(times[i] * 60) });
    const img = pg.view('final'), src = new Uint32Array(img.data.buffer, img.data.byteOffset, img.width * img.height);
    expandFrame(src, img.width, img.height, /** @type {any} */ (globalThis).__shotZoom, cell, cw, ch);
    const ox = gap + (i % cols) * (cw + gap), oy = gap + Math.floor(i / cols) * (ch + gap);
    for (let y = 0; y < ch; y++) out.set(cell.subarray(y * cw, (y + 1) * cw), (oy + y) * TW + ox);
  }
  fs.mkdirSync(path.dirname(path.resolve(o.sheet)), { recursive: true });
  fs.writeFileSync(o.sheet, encodePNG({ width: TW, height: TH, data: new Uint8Array(out.buffer) }));
  await pg.stop();
  console.log(`sheet: ${o.sheet} (${times.length} frames, ${TW}x${TH}, left to right, top to bottom in time)`);
}

async function main() {
  const o = args(process.argv.slice(2)), dir = path.resolve(fs.existsSync(path.resolve(o.dir)) ? '.' : ROOT, o.dir), film = JSON.parse(fs.readFileSync(path.join(dir, 'film.json'), 'utf8'));
  const cached = o.timing || (process.env.MYSTERY_CACHE ? path.join(process.env.MYSTERY_CACHE, path.basename(dir), 'timing.json') : '');
  o.timing = cached && fs.existsSync(cached) ? JSON.parse(fs.readFileSync(cached, 'utf8')) : null; o.words = wordsOf(dir);
  const lib = { .../** @type {any} */ (await import('../../pixelcore/sets/film.js')), .../** @type {any} */ (await import('../../pixelcore/sets/director.js')) };
  const list = film.chapters.map((/** @type {any} */ c, /** @type {number} */ i) => ({ c, n: i + 1 })).filter((/** @type {any} */ q) => o.chapter === null || q.n === o.chapter);
  if (!list.length) throw new Error(`no chapter ${o.chapter}: film.json has ${film.chapters.length}`);
  let bad = 0;
  const page = path.join(dir, 'scene.js');
  for (const { c, n } of list) {
    const k = clockOf(c, o), search = `mute=1&paused=1&duration=${k.seconds}&${k.extra}`, warn = console.warn, said = /** @type {string[]} */ ([]);
    let got, r;
    console.warn = (/** @type {any[]} */ ...a) => said.push(a.join(' ').replace('[episode] ', ''));
    try { got = await planOf(page, search); r = judge(got, lib); } catch (e) { r = { errors: [/** @type {Error} */ (e).message], notes: [] }; if (process.env.DEBUG) console.error(e); } finally { console.warn = warn; }
    bad += r.errors.length;
    const len = (got?.shots ?? []).map((/** @type {any} */ s) => (s.t1 ?? s.u1 * k.seconds) - (s.t0 ?? s.u0 * k.seconds));
    console.log(`${r.errors.length ? 'FAIL' : 'ok  '} ${n} ${c.id}: ${k.seconds.toFixed(0)} s (${k.from}), ${len.length} shots${len.length ? `, ${(len.reduce((/** @type {number} */ a, /** @type {number} */ b) => a + b, 0) / len.length).toFixed(1)} s on average, longest ${Math.max(...len).toFixed(1)} s` : ''}`);
    if (o.shots && got) console.log(table(got.shots, k.seconds));
    for (const e of r.errors) console.log(`     x ${e}`);
    for (const e of [...said, ...r.notes]) console.log(`     - ${e}`);
    if (o.sheet && got) await new Promise((res, rej) => { try { execFileSync(process.execPath, [fileURLToPath(import.meta.url), '--draw', page, search, JSON.stringify({ sheet: list.length > 1 ? o.sheet.replace(/(\.\w+)$/, `_${n}$1`) : o.sheet, cols: o.cols, at: o.at })], { stdio: 'inherit' }); res(null); } catch (e) { rej(e); } });
  }
  console.log(bad ? `film_check: ${bad} errors` : 'film_check: OK');
  process.exitCode = bad ? 1 : 0;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const i = process.argv.indexOf('--draw');
  const run = i > 0 ? (async () => { const [page, search, o] = process.argv.slice(i + 1); await sheet(page, search, await planOf(page, search), JSON.parse(o)); process.exit(0); })() : main();
  run.catch((e) => { console.error(`film_check: ${process.env.DEBUG ? e.stack : e.message}`); process.exit(2); });
}
