#!/usr/bin/env node
// @ts-check
// shoot — the film's own places, people, creatures and machines as dots for a thumbnail. No browser, no GPU, about 2 to 10 s each.
//
//   node tools/thumbs/shoot.mjs jobs.json          [{ "out": "x.png", "stage": {…} | "cut": {…} | "chapter": {…} }, …]
//
//   stage    a place built for this one picture on scene3d.js, in the light of the film: { build: "file.mjs", W: 320, H: 180, ...camera of createSpace }
//            the file exports default build(space, { KIT, RAMPS, dress, spec }) and may export live(r, t, space, kit) for people and lamps drawn on top
//   chapter  a chapter as an episode writes it (one shot of the film's own engine, 480 x 270), e.g. { biome: { kind: 'ward' }, … }; look: camera x, y; t: second
//   cut      one body in its own colours with nothing behind it (transparent): { what: 'person' | 'actor' | 'thing', … } see cut() below
//
// The code of the film is looked for beside this folder; MYSTERY_PIXELCORE=<folder> takes another copy.

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url)), CORE = path.resolve(process.env.MYSTERY_PIXELCORE || path.join(HERE, '..', '..', 'pixelcore'));
const of = (/** @type {string} */ f) => import(pathToFileURL(path.join(CORE, f)).href);

/** a sheet of dots with the calls of the engine's batch: bodies draw on it in their own ramps, without the light of a place */
function paper(/** @type {number} */ w, /** @type {number} */ h) {
  const d = new Uint8Array(w * h * 4), set = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => { if (x >= 0 && y >= 0 && x < w && y < h) { const i = (y * w + x) * 4; d[i] = c >> 16 & 255; d[i + 1] = c >> 8 & 255; d[i + 2] = c & 255; d[i + 3] = 255; } };
  /** @type {any} */ const b = {
    style: () => b, flush: () => b, clear: () => b,
    rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ ww, /** @type {number} */ hh, /** @type {number} */ c) { x = Math.round(x); y = Math.round(y); for (let j = 0; j < hh; j++) for (let i = 0; i < ww; i++) set(x + i, y + j, c); return b; },
    line(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ t, /** @type {number} */ c) { const n = Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1)), q = Math.floor(t / 2); for (let i = 0; i <= n; i++) b.rect(Math.round(x0 + (x1 - x0) * i / n) - q, Math.round(y0 + (y1 - y0) * i / n) - q, t, t, c); return b; },
    circle(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ c) { for (let j = -Math.ceil(r); j <= r; j++) for (let i = -Math.ceil(r); i <= r; i++) if (i * i + j * j <= r * r + 0.5) set(Math.round(x) + i, Math.round(y) + j, c); return b; },
  };
  b.px = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => b.rect(x, y, 1, 1, c);
  /** @type {any} */ const fx = new Proxy({}, { get: (_, k) => (k === 'ramps' ? { loose: true } : () => fx) });
  return { w, h, d, r: { batch: b, fx, time: 0, width: w, height: h, camera: { x: 0, y: 0 }, lights: [], addLight() {}, setDarkMap() {}, registerRamps() {}, addLiveLayer: () => ({ touch() {}, remove() {} }) } };
}

async function cut(/** @type {any} */ q) {
  const W = q.W ?? 320, H = q.H ?? 180, c = paper(W, H), P = await of('sets/people.js'), { RESEARCHER_ROW } = await of('sets/palette.js');
  if (q.what === 'person') {
    const row = q.role === 'researcher' || !q.role ? { row: RESEARCHER_ROW } : {}, p = P.createPerson({ role: q.role ?? 'researcher', size: q.size ?? 160, seed: q.seed ?? 3, ...row, ...(q.make ?? {}) });
    const s = { groundY: H - 4, x: W / 2, dir: 1, pose: 'stand', hold: null, ...q.state };
    for (let i = 0; i < 90; i++) p.update(1 / 60, { ...s, t: (q.t ?? 1) + i / 60 });
    p.draw(c.r);
    return { ...c, joints: Object.fromEntries(['head', 'eye', 'hand', 'handFar', 'chest', 'hip', 'foot'].map((n) => { try { const j = p.joint(n); return [n, [Math.round(j.x), Math.round(j.y)]]; } catch { return [n, null]; } })) };
  }
  if (q.what === 'portrait') {                                                       // a head of people.js alone: yaw 0 side .. 1.5 front, light [x, y, z], face: one of FACES
    const role = q.role ?? 'researcher', f = P.createPortrait({ ...P.ROLES[role], ...(role === 'researcher' ? { row: RESEARCHER_ROW } : {}) }, P.HEADS[role], q.size ?? 54, q.seed ?? 3);
    f.build({ yaw: q.yaw ?? 1, nod: q.nod ?? 0.02, tilt: q.tilt ?? 0, dir: q.dir ?? 1, face: { ...P.FACES[q.face ?? 'calm'], ...(q.with ?? {}) }, light: q.light ?? [0.3, -0.9, 0.3], key: 1, ambient: q.ambient ?? 0.12, rim: null, sweat: 0, drop: 0 });
    for (const k of [0, 1]) f.draw(c.r.batch, W >> 1, H >> 1, k); return c;
  }
  if (q.what === 'actor') {
    const tables = Object.assign({}, ...(await Promise.all(['creatures', 'vehicles', 'anomalies', 'people'].map((f) => of(`sets/${f}.js`)))).flatMap((m) => Object.entries(m).filter(([k]) => /_(ACTORS|EFFECTS)$/.test(k)).map(([, v]) => v)));
    const d = tables[q.kind]; if (!d) throw new Error(`no actor "${q.kind}" (have: ${Object.keys(tables).join(' ')})`);
    const ctx = { W, H, worldW: W, worldH: H, ground: q.ground ?? H - 6, seed: q.seed ?? 3, grade: 'night', marks: {}, life: { add: (/** @type {any} */ k) => k }, wind: { at: () => 0, x: 0 }, clock: {}, L: {}, layer: () => null };
    const a = d.make(ctx, { x: W / 2, y: ctx.ground, ground: ctx.ground, seed: ctx.seed, id: 'cut', ...q.opts }), shot = { camX: 0, camY: 0, zoom: 1, localT: 0, shotDur: 10, since: () => -1 };
    a.reset?.(); const n = Math.round((q.t ?? 1) * 60); for (let i = 0; i <= n; i++) a.update?.(1 / 60, i / 60, shot, null); c.r.time = q.t ?? 1; a.draw(c.r, q.t ?? 1, shot); return c;
  }
  throw new Error(`cut: what "${q.what}"?`);
}

async function one(/** @type {any} */ job) {
  const { encodePNG } = await of('scripts/lib/png.mjs'), write = (/** @type {any} */ img) => { fs.mkdirSync(path.dirname(path.resolve(job.out)), { recursive: true }); fs.writeFileSync(job.out, encodePNG(img)); };
  const { installDomShim } = await of('scripts/node-run.mjs');
  if (job.cut) { installDomShim('?x=1'); const c = await cut(job.cut); write({ width: c.w, height: c.h, data: c.d }); if (/** @type {any} */ (c).joints) fs.writeFileSync(job.out.replace(/\.png$/, '.json'), JSON.stringify(/** @type {any} */ (c).joints)); return; }
  /** @type {any} */ (globalThis).__thumb = { ...job, core: pathToFileURL(CORE).href };
  // the page has to lie beside the engine it imports: the previewer finds the engine by the path
  const page = path.join(CORE, 'scripts', '..', '.thumb_stage.mjs'), src = fs.readFileSync(path.join(HERE, 'stage.mjs'), 'utf8');
  if (!fs.existsSync(page) || fs.readFileSync(page, 'utf8') !== src) fs.writeFileSync(page, src);
  const { drawPage } = await of('scripts/preview.mjs'), pg = await drawPage(page, { params: 'mute=1&paused=1', timeout: 300 });
  await pg.frame({ to: Math.round((job.t ?? 1) * 60) });
  const v = pg.view(job.view ?? 'final'); write({ width: v.width, height: v.height, data: v.data.slice() }); await pg.stop();
}

const a = process.argv.slice(2);
if (a[0] === '--one') one(JSON.parse(fs.readFileSync(a[1], 'utf8'))[Number(a[2])]).then(() => process.exit(0), (e) => { console.error(`shoot: ${process.env.DEBUG ? e.stack : e.message}`); process.exit(1); });
else { const jobs = JSON.parse(fs.readFileSync(a[0], 'utf8')); let bad = 0; jobs.forEach((/** @type {any} */ _, /** @type {number} */ i) => { try { execFileSync(process.execPath, [fileURLToPath(import.meta.url), '--one', a[0], String(i)], { stdio: 'inherit' }); } catch { bad++; } }); process.exit(bad ? 1 : 0); }
