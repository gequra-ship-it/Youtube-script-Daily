#!/usr/bin/env node
// @ts-check
// verify_foundation — the shared sets, run and DRAWN in Node with a renderer that writes down what it is given. No browser, no GPU.
//
//   node tools/check/verify_foundation.mjs [--only people,effects] [--lab 1-12] [--write-lab]
//
//   files      every set loads, one kind of line end, no Math.random / Date, every LIGHT_COLORS name exists
//   people     every role, pose and size draws; a planted foot moves < 0.05 px, a walk that ends moves no boot by more than 1 px a
//              tick, the body's drawn feet are where they were laid down, a replay is the same to the px
//   kinds      every ACTOR and EFFECT, in the hero's lane and at two depths: finite numbers, lights with three finite colours, no px that
//              jumps alone (> 6 px between two still frames, the sawtooth fault), drawing twice draws the same, a replay is the same
//   physics    falling bodies come to rest flat and stay, pendulum periods follow the cord
//   staging    what a picture is about is seen; people come, do things and go; two places stay apart; beds and blows for the mixer
//   film       the edit rules over 400 made-up chapters; a followed walker stands at one px of the picture; even cadence; cut dips < 0.25 s; a whip is over in nine frames
//   emotes     every sign at every size and side: whole px, colours of its own ramps, there and gone in one frame, twice the same, inside the picture
//   lab        every chapter of the foundation lab: planned, painted, drawn in each shot, and the same again after a seek
//   seams      no hard vertical seam in any outdoor place (seam_check.mjs, in three shares at once: about a minute)
//   beats      startle, dread, reveal, relief in 300 made-up chapters: the blow falls on its moment, the camera is dead before it, shakes are whole px
//              and end, no crop leaves the picture, cues have times
// --write-lab writes foundation_lab/film.json from the dispatch tables.

import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { execFile } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { installDomShim } from '../../pixelcore/scripts/node-run.mjs';

installDomShim('?mute=1&paused=1');
const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '..', '..'), SETS = path.join(ROOT, 'pixelcore', 'sets');
const from = (/** @type {string} */ f) => import(pathToFileURL(path.join(ROOT, f)).href);
const argv = process.argv.slice(2), only = argv.includes('--only') ? new Set(argv[argv.indexOf('--only') + 1].split(',')) : null;
const TICK = 1 / 60, W = 480, H = 270;

// ---- the renderer that writes down ----------------------------------------------------------------------------------------
/** how many numbers of a call are places and sizes, and which of them may be left out */
const SHAPES = /** @type {Record<string, number>} */ ({ rect: 5, line: 6, circle: 4, pixel: 3, ellipse: 6, capsule: 7, tri: 7, quad: 9, facet: 6 });
function mock(cam = { x: 0, y: 0 }) {
  const M = /** @type {any} */ ({ prims: [], lights: [], bad: [], camera: cam, time: 0, width: W, height: H });
  const say = (/** @type {string} */ m) => { if (M.bad.length < 8 && !M.bad.includes(m)) M.bad.push(m); };
  /** @type {any} */ const batch = {};
  const any = new Set(['resetStyle', 'styleZ', 'rectAt', 'poly', 'strip', 'sprite', 'text', 'flush', 'push', 'pop', 'flow', 'style', 'lines', 'polyline', 'runs', 'rects', 'field', 'clip', 'unclip']);
  const B = new Proxy(batch, { get(_, /** @type {string} */ k) {
    if (SHAPES[k]) return (/** @type {any[]} */ ...a) => { for (let i = 0; i < SHAPES[k]; i++) if (!Number.isFinite(a[i])) { say(`batch.${k}: argument ${i + 1} is ${a[i]}`); break; } if (k === 'rect' && a[5] !== undefined && !Number.isFinite(a[5])) say(`batch.rect: rotation ${a[5]}`); M.prims.push([k, ...a]); return B; };
    if (k === 'style') return (/** @type {any} */ s) => { if (s.z !== undefined && !Number.isFinite(s.z)) say(`batch.style: z ${s.z}`); if (s.emis !== undefined && !(s.emis >= 0)) say(`batch.style: emis ${s.emis}`); return B; };
    if (any.has(k)) return (/** @type {any[]} */ ...a) => { M.prims.push([k, ...a.filter((v) => typeof v === 'number')]); return B; };
    return undefined;
  } });
  const soft = (/** @type {string} */ name) => { /** @type {any} */ const P = new Proxy(() => P, { get: (_, k) => (k === Symbol.toPrimitive ? () => 0 : k === 'then' ? undefined : P), apply: (_, __, a) => { M.prims.push([name, ...a.filter((/** @type {any} */ v) => typeof v === 'number')]); return P; } }); return P; };
  return Object.assign(M, {
    batch: B, fx: soft('fx'),
    addLight(/** @type {any} */ l) {
      if (!Number.isFinite(l.x) || !Number.isFinite(l.y)) say(`light ${l.name}: at ${l.x}, ${l.y}`);
      for (const k of ['intensity', 'radius', 'dir', 'angle', 'scatter', 'gi']) if (l[k] !== undefined && !Number.isFinite(l[k])) say(`light ${l.name}: ${k} ${l[k]}`);
      if (!l.color || l.color.length !== 3 || !Array.from(l.color).every(Number.isFinite)) say(`light ${l.name}: color ${l.color}`);
      M.lights.push({ ...l });
    },
    lens() {}, setScreenShake() {}, setEnvironment() {}, addAreaLight() {}, setDarkMap() {}, clear() { M.prims = []; M.lights = []; },
    print() { return JSON.stringify([M.prims, M.lights.map((/** @type {any} */ l) => [l.x, l.y, l.intensity])]); },
  });
}
/** everything else a kit may ask a renderer for: a thing that takes any call */
const tolerant = (/** @type {any} */ M) => new Proxy(M, { get: (t, k) => (k in t || typeof k === 'symbol' || k === 'then' ? t[k] : () => undefined), has: () => true });

// ---- the checks ------------------------------------------------------------------------------------------------------------
/** @type {{ name: string, errors: string[], said: string }[]} */
const results = [];
async function check(/** @type {string} */ name, /** @type {(fail: (m: string) => void) => Promise<string | void> | string | void} */ run) {
  if (only && !only.has(name)) return;
  const errors = /** @type {string[]} */ ([]);
  let said = '';
  try { said = (await run((m) => { if (errors.length < 40) errors.push(m); })) ?? ''; } catch (e) { errors.push(process.env.DEBUG ? String(/** @type {Error} */ (e).stack) : String(/** @type {Error} */ (e).message)); }
  results.push({ name, errors, said });
  console.log(`${errors.length ? 'FAIL' : 'ok  '} ${name}${said ? `: ${said}` : ''}`);
  for (const m of errors) console.log(`     x ${m}`);
}

const pal = await from('pixelcore/sets/palette.js');
await check('files', async (fail) => {
  const files = fs.readdirSync(SETS).filter((f) => f.endsWith('.js')), scenes = fs.readdirSync(path.join(ROOT, 'videos'), { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => path.join(ROOT, 'videos', d.name, 'scene.js')).filter((f) => fs.existsSync(f));
  const have = new Set(Object.keys(pal.LIGHT_COLORS));
  for (const f of [...files.map((q) => path.join(SETS, q)), ...scenes]) {
    const s = fs.readFileSync(f, 'utf8'), name = path.relative(ROOT, f).replace(/\\/g, '/'), code = s.replace(/^\s*(\/\/|\*|\/\*).*$/gm, '');
    const crlf = s.split('\r\n').length - 1, lf = s.split('\n').length - 1; if (crlf && crlf !== lf) fail(`${name}: two kinds of line ends (${crlf} CR LF, ${lf - crlf} LF)`);
    const clock = /\bMath\.random\b|\bDate\.now\b|\bnew Date\b|\bperformance\.now\b/.exec(code); if (clock && !(clock[0] === 'performance.now' && /bakeMs: /.test(code))) fail(`${name}: ${clock[0]} (a film is a function of its time and seed)`);
    for (const m of code.matchAll(/LIGHT_COLORS\.(\w+)/g)) if (!have.has(m[1])) fail(`${name}: LIGHT_COLORS.${m[1]} does not exist`);
    if (f.startsWith(SETS)) try { await import(pathToFileURL(f).href); } catch (e) { fail(`${name}: ${/** @type {Error} */ (e).message}`); }
  }
  for (const k of have) { const c = pal.LIGHT_COLORS[k]; if (c.length !== 3 || !Array.from(c).every(Number.isFinite)) fail(`LIGHT_COLORS.${k} is ${c}`); }
  return `${files.length} sets, ${scenes.length} scenes, ${have.size} light colours`;
});

await check('people', async (fail) => {
  const { ROLES, POSES, createPerson } = await from('pixelcore/sets/people.js'), roles = Object.keys(ROLES);
  let n = 0;
  const look = (/** @type {any} */ p, /** @type {string} */ what) => { const r = mock(); p.draw(r); if (!r.prims.length) fail(`${what}: draws nothing`); for (const b of r.bad) fail(`${what}: ${b}`); const one = r.print(); r.clear(); p.draw(r); if (r.print() !== one) fail(`${what}: drawing twice gives two pictures`); n++; return one; };
  for (const role of roles) for (const pose of POSES) {
    const p = createPerson({ role, size: 62, seed: 3 }); p.reset(200, 216);
    for (let i = 0; i < 20; i++) p.update(TICK, { x: 200, groundY: 216, dir: 1, pose, t: i * TICK });
    look(p, `${role} ${pose}`);
  }
  for (const size of [24, 40, 90, 120, 230]) for (const more of [{}, { silhouette: true }]) { const p = createPerson({ role: 'researcher', size, seed: 2, ...more }); p.reset(200, 216); p.update(TICK, { x: 200, groundY: 216, dir: -1, pose: 'stand', t: 0 }); look(p, `size ${size} ${Object.keys(more)}`); }
  // feet
  let worst = 0, worstPop = 0, worstGap = 0;
  for (const role of ['researcher', roles[roles.length - 1]]) for (const size of [36, 62, 100]) for (const dir of [1, -1]) for (const speed of [12, 24, 45]) {
    const p = createPerson({ role, size, seed: 1 }), run = () => {
      p.reset(300, 216);
      /** @type {any[]} */ let was = []; const planted = [NaN, NaN]; let x = 300; const marks = [];
      for (let i = 0; i < 60 * 7; i++) {
        const t = i * TICK, go = t > 0.5 && t < 4.3; if (go) x += dir * speed * TICK;
        p.update(TICK, { x, groundY: 216, dir, pose: 'stand', walking: go, t });
        const f = p.feet();
        // (the two feet change places when a body turns; here it never does)
        f.forEach((/** @type {any} */ q, /** @type {number} */ k) => {
          if (q.air) planted[k] = NaN; else { if (Number.isFinite(planted[k])) worst = Math.max(worst, Math.abs(q.x - planted[k])); else planted[k] = q.x; }
          if (was[k]) worstPop = Math.max(worstPop, Math.abs(q.x - was[k].x) - (speed * TICK) * 5);
        });
        was = f; if (i % 50 === 0) marks.push(x, f[0].x, f[1].x);
        if (i % 25 === 0 && size === 62) { const r = mock(); p.draw(r); const a = [p.joint('foot'), p.joint('footFar')]; f.forEach((/** @type {any} */ q, /** @type {number} */ k) => { if (!q.air && go) worstGap = Math.max(worstGap, Math.abs(a[k].x - q.x)); }); }
      }
      return marks.join();
    };
    const a = run(), b = run(); if (a !== b) fail(`${role} size ${size} dir ${dir} speed ${speed}: a replay walks another way`);
  }
  if (worst >= 0.05) fail(`a planted foot slides ${worst.toFixed(3)} px`);
  if (worstPop >= 1) fail(`a boot jumps ${worstPop.toFixed(2)} px in one tick beyond its swing`);
  if (worstGap >= 4) fail(`a drawn foot is ${worstGap.toFixed(2)} px from where it was laid down`);
  return `${roles.length} roles x ${POSES.length} poses, ${n} drawn; slip ${worst.toFixed(3)} px, boot ${Math.max(0, worstPop).toFixed(2)} px, drawn foot ${worstGap.toFixed(2)} px off`;
});

const { createWind, createLife } = await from('pixelcore/engine/pixelcore.js');
const ep = await from('pixelcore/sets/episode.js').catch((e) => { console.log(`FAIL episode.js does not load: ${process.env.DEBUG ? e.stack : e.message}`); results.push({ name: 'episode', errors: [e.message], said: '' }); return null; });
const film = await from('pixelcore/sets/film.js'), dir = await from('pixelcore/sets/director.js');

/** one kind by itself, `secs` long: what it drew at 24 frames a second */
function play(/** @type {any} */ def, /** @type {any} */ opts, /** @type {number} */ secs, /** @type {(m: string) => void} */ fail, /** @type {string} */ name) {
  const wind = createWind({ x: -12, gust: 14, seed: 5 }), life = createLife({ wind, view: [W, H], seed: 5 }), ctx = { W, H, worldW: 1440, worldH: H, ground: 216, seed: 5, wind, life, grade: 'night', air: 'mist', space: null, marks: {}, layer: () => null };
  const kit = def.make(ctx, { id: 'x', seed: 5, ground: 216, track: null, ...opts }), shotAt = (/** @type {number} */ t) => ({ index: 0, type: 'hold', localT: t, localU: t / secs, shotDur: secs, camX: 400, camY: 0, zoom: 1, iris: 1, lamp: 1, tag: '', p: 1, bay: null, cutFade: 0, t, since: () => -1, shot: { t0: 0, t1: secs } });
  const run = (/** @type {boolean} */ full) => {
    kit.reset?.(); life.reset(); wind.time = 0;
    /** @type {any[][]} */ const frames = []; let last = '', lights = 0, t = 0;
    for (let i = 0; i <= secs * 60; i++) {
      const dt = i ? TICK : 0; t = i * TICK; wind.update(dt); kit.update?.(dt, t, shotAt(t), wind);
      if (i % 5 && i !== secs * 60) { if (!(i % 5 === 2)) continue; }
      if (i !== secs * 60 && !full) continue;
      const r = mock({ x: 400, y: 0 }); r.time = t; kit.draw(tolerant(r), t, shotAt(t)); kit.lights?.(tolerant(r), t);
      for (const b of r.bad) fail(`${name}: ${b}`);
      lights = Math.max(lights, r.lights.length);
      if (i === secs * 60) { last = r.print(); const q = mock({ x: 400, y: 0 }); q.time = t; kit.draw(tolerant(q), t, shotAt(t)); kit.lights?.(tolerant(q), t); if (q.print() !== last) fail(`${name}: drawing twice gives two pictures`); }
      frames.push(r.prims);
    }
    return { frames, last, lights };
  };
  const a = run(true), b = run(false);
  if (a.last !== b.last) fail(`${name}: a replay ends in another picture`);
  return a;
}
/** marks that stand still, jump, and stand still again: [how many, the longest] */
function pops(/** @type {any[][]} */ frames) {
  let n = 0, far = 0;
  const at = (/** @type {any[]} */ p) => [p[1], p[2]], same = (/** @type {any[]} */ a, /** @type {any[]} */ b) => a && b && a[0] === 'rect' && b[0] === 'rect' && a[3] === b[3] && a[4] === b[4] && a[5] === b[5];
  /** (the list only changed its order: another mark just like it stands there) */
  const twin = (/** @type {any[]} */ list, /** @type {any[]} */ p) => list.some((q) => same(q, p) && Math.hypot(q[1] - p[1], q[2] - p[2]) < 4);
  const edge = (/** @type {number[]} */ q) => q[0] < 412 || q[0] > 868 || q[1] < 12 || q[1] > 258;
  for (let f = 1; f + 2 < frames.length; f++) {
    const [a, b, c, d] = [frames[f - 1], frames[f], frames[f + 1], frames[f + 2]];
    if (a.length !== b.length || b.length !== c.length || c.length !== d.length || b.length > 400) continue;
    for (let i = 0; i < b.length; i++) {
      if (!same(a[i], b[i]) || !same(b[i], c[i]) || !same(c[i], d[i])) continue;
      const m = (/** @type {any[]} */ p, /** @type {any[]} */ q) => Math.hypot(at(q)[0] - at(p)[0], at(q)[1] - at(p)[1]), j = m(b[i], c[i]);
      if (j > 6 && m(a[i], b[i]) < 2 && m(c[i], d[i]) < 2 && !edge(at(b[i])) && !edge(at(c[i])) && !twin(c, b[i]) && !twin(b, c[i])) { n++; far = Math.max(far, j); }
    }
  }
  return [n, far];
}
/** kinds whose marks are meant to change place at once */
const LEAPS = /glitch|signal|static|spark|lightning|ember|fire|flame|swarm/i;

for (const [what, table] of ep ? /** @type {[string, any][]} */ ([['actors', ep.ACTORS], ['effects', ep.EFFECTS]]) : []) await check(what, (fail) => {
  const kinds = Object.keys(table); let lit = 0;
  for (const k of kinds) {
    const one = play(table[k], { kind: k, x: 640, y: undefined }, 10, fail, k); if (one.lights) lit++;
    if (!one.frames.some((f) => f.length)) fail(`${k}: draws nothing in 10 s with only an x`);
    if (!LEAPS.test(k)) { const [n, far] = pops(one.frames); if (n) fail(`${k}: ${n} marks jump up to ${far.toFixed(0)} px and stand still again`); }
    for (const depth of [5, -2]) play(table[k], { kind: k, x: 640, depth }, 1, fail, `${k} at depth ${depth}`);
  }
  if (!kinds.length) fail('the table is empty');
  return `${kinds.length} kinds (${lit} with lights): ${kinds.join(' ')}`;
});

await check('physics', async (fail) => {
  const ph = await from('pixelcore/sets/physics.js'), rig = await from('pixelcore/sets/rig.js'), said = [];
  const bake = ph.bakeBodies2D ?? rig.bakeBodies2D;
  if (!bake) fail('no bakeBodies2D in physics.js or rig.js'); else {
    const list = [0, 1, 2, 3].map((i) => ({ x: 100 + i * 5, y: 40 - i * 26, w: 18, h: 14, a: 0.3 * i, vx: 12 * (i - 1), vy: 0, va: i - 1.5, t0: 0 })), B = bake(list, { floorY: 200, g: 373, secs: 8, e: 0.2, mu: 0.6 });
    const o = { x: 0, y: 0, a: 0 }, q = { x: 0, y: 0, a: 0 }; let tilt = 0, drift = 0, low = 0;
    for (let i = 0; i < 4; i++) { const u = B.at(i, 6.5, o) ?? o, v = B.at(i, 8, q) ?? q, d = (v.a * 180) / Math.PI / 90; tilt = Math.max(tilt, Math.abs(d - Math.round(d)) * 90); drift = Math.max(drift, Math.hypot(u.x - v.x, u.y - v.y)); low = Math.max(low, v.y + 7 - 200); }
    if (tilt > 4) fail(`a box rests at ${tilt.toFixed(1)} degrees off a side`); if (drift > 0.5) fail(`a box at rest drifts ${drift.toFixed(2)} px`); if (low > 1.5) fail(`a box sinks ${low.toFixed(1)} px into the floor`);
    said.push(`boxes rest within ${tilt.toFixed(2)} deg, drift ${drift.toFixed(2)} px`);
  }
  // rig.js: kept for old scenes
  for (const d of [1, -1]) { const k = rig.solveIK2(100, 180, 100 + d * 4, 206, 15, 15, -d); assert.ok(Math.abs(Math.hypot(k.mx - 100, k.my - 180) - 15) < 0.05 && Math.abs(Math.hypot(k.ex - k.mx, k.ey - k.my) - 15) < 0.05, 'solveIK2 changes the length of a bone'); assert.ok((k.mx - 100) * d > 0, 'solveIK2: the knee bends back'); }
  assert.deepEqual(rig.evalDrop2D(5.2, { dropT: 3.85, x0: 374, y0: 148, floorY: 211 }), rig.evalDrop2D(5.2, { dropT: 3.85, x0: 374, y0: 148, floorY: 211 }));
  if (rig.evalFootsteps) {
    let slip = 0, jump = 0;
    for (const D of [500, 137, 30]) { /** @type {any} */ let was = null; for (let x = 0; x <= D; x += 0.1) { const s = rig.evalFootsteps(x, D, {}); for (const k of ['A', 'B']) if (was) { const m = Math.abs(s[k].x - was[k].x); if (!(s[k].swing > 0) && !(was[k].swing > 0)) slip = Math.max(slip, m); else jump = Math.max(jump, m); } was = s; } }
    if (slip > 0.05) fail(`evalFootsteps: a planted foot slides ${slip.toFixed(3)} px`); if (jump > 1) fail(`evalFootsteps: a foot jumps ${jump.toFixed(2)} px`);
    said.push(`footsteps slip ${slip.toFixed(3)} px`);
  }
  return said.join(', ');
});

await check('film', (fail) => {
  const { compileShots, paragraphClock, createTrack, auditShots } = dir, { evalShot, frameOf } = film; let n = 0, longest = 0;
  for (let seed = 1; seed <= 400; seed++) {
    const D = 60 + seed * 1.7, clock = paragraphClock({ duration: D, first: 3, last: 5 + (seed % 12) }), hero = createTrack({ x: 200, path: [{ p: 5, x: 700 }] }, clock);
    const marks = { hero: { x: 200, y: 180, at: (/** @type {number} */ t) => hero.at(t) }, a: { x: 100, y: 150 }, b: { x: 600, y: 100 }, c: { x: 1200, y: 180, par: 0.5 }, slip: { x: 1680, y: 135, bay: { id: 'slip', x0: 1440, kind: 'paper' } } };
    const rows = seed % 3 ? [{ p: 3, type: 'hold', on: 'b', at: 'left3' }, { p: 3, f: 0.4, type: 'push', on: 'a' }, { p: 4, type: 'follow', who: 'hero' }, { p: 5, f: 0.5, type: 'insert', on: 'slip' }, { p: 5, f: 0.9, type: 'reveal', on: 'c', size: 'wide' }, ...(seed % 2 ? [{ p: clock.last, f: 0.5, type: 'whip', on: 'a' }] : [])] : [];
    const shots = compileShots(rows, { marks, clock, cover: ['a', 'b', 'hero', 'c', 'slip'], tracks: { hero }, playW: 1440, seed, signs: [{ who: 'b', t0: D * 0.7, t1: D * 0.7 + 1.2 }] }), r = auditShots(shots, D);
    for (const e of r.errors) fail(`made-up chapter ${seed}: ${e}`);
    n += shots.length; for (const s of shots) longest = Math.max(longest, s.t1 - s.t0);
    if (seed > 40) continue;
    let at = NaN, was = -1, dark = 0, worst = 0, hold = 0, prevX = NaN; const runs = new Set();
    for (let f = 0; f * 2.5 < D * 60; f++) {                                                // (the ticks a capture shows)
      const t = Math.round(f * 2.5) * TICK; if (t >= D) break; const s = evalShot(shots, t, D, W, H, 1920, H, seed);
      if (!Number.isInteger(s.camX) || !Number.isInteger(s.camY)) fail(`chapter ${seed}: the camera stands at ${s.camX}, ${s.camY}`);
      if (s.zoom * 4 % 1) fail(`chapter ${seed}: zoom ${s.zoom}`);
      dark = s.cutFade > 0.5 ? dark + 1 : 0; worst = Math.max(worst, dark);
      if (s.index !== was) { at = NaN; hold = 0; runs.clear(); prevX = NaN; was = s.index; }
      if (s.type === 'follow') {
        if (hero.at(t).x !== s.actorX) fail(`chapter ${seed} at ${t.toFixed(2)} s: the walker is at ${hero.at(t).x}, the camera thinks ${s.actorX}`);
        if (s.camX > 0 && s.camX < 1440 - W) { const px = s.actorX - s.camX; if (Number.isFinite(at) && px !== at) fail(`chapter ${seed}: the followed walker shivers from px ${at} to ${px}`); at = px; }
      } else if (s.shot.move && s.type !== 'reveal') { if (s.camX === prevX) hold++; else { if (Number.isFinite(prevX) && hold) runs.add(hold); hold = 1; } prevX = s.camX; if (runs.size > 3) fail(`chapter ${seed}: uneven holds ${[...runs]} in a ${s.type}`); }
      if (s.type === 'whip' && t - s.shot.t0 > 0.45 && s.whip) fail(`chapter ${seed}: a whip that does not end`);
    }
    if (worst / 24 > 0.25) fail(`chapter ${seed}: ${(worst / 24).toFixed(2)} s near black`);
  }
  assert.equal(frameOf(1), 24);
  { // whoever walks stands still while a sign is over them, and nothing jumps
    const clock = paragraphClock({ duration: 60, first: 1, last: 4 }), w = createTrack({ x: 100, path: [{ p: 1, x: 900 }] }, clock); w.pause(5, 6.5); let was = w.at(0).x;
    for (let t = 1 / 60; t < 60; t += 1 / 60) { const x = w.at(t).x; if (t > 5.05 && t < 6.45 && x !== was) { fail(`a walker moves under a sign, at ${t.toFixed(2)} s`); break; } if (Math.abs(x - was) > 2) { fail(`a walker jumps ${(x - was).toFixed(1)} px after a sign`); break; } was = x; }
  }
  // the two episodes made before rows: one walk a follow, no zoom while walking, zoom in quarters
  const old = [{ u0: 0, u1: 0.5, type: 'follow', x0: 0, y0: 0, actorX0: 100, actorX1: 600, speed: 20 }, { u0: 0.5, u1: 0.75, type: 'horror', x0: 500, y0: 0, zoom: 1 }, { u0: 0.75, u1: 1, type: 'horror', x0: 500, y0: 0, zoom: 1.85 }];
  let starts = 0, w = false; for (let t = 0; t < 50; t += 0.25) { const s = evalShot(old, t, 100, W, H, 1440, H); if (s.walking && !w) starts++; w = s.walking; if (s.walking && s.zoom !== 1) fail('an old follow zooms'); }
  if (starts !== 1) fail(`an old follow walks ${starts} times`);
  if (evalShot(old, 80, 100, W, H, 1440, H).zoom !== 1.75) fail('zoom 1.85 of an old scene is not snapped to 1.75'); if (evalShot(old, 75.01, 100, W, H, 1440, H).cutFade) fail('a closer framing of the same picture dips to black');
  return `${n} shots of 400 made-up chapters, longest ${longest.toFixed(1)} s`;
});

await check('seams', async (fail) => {
  const run = (/** @type {number} */ i) => new Promise((done) => execFile(process.execPath, [path.join(HERE, 'seam_check.mjs'), '--part', `${i}/3`], { cwd: ROOT, maxBuffer: 1 << 24 }, (e, out, err) => done({ e, out, err })));
  let n = 0;
  for (const q of /** @type {any[]} */ (await Promise.all([1, 2, 3].map(run)))) {
    const lines = q.out.split(/\r?\n/).filter(Boolean), found = lines.filter((/** @type {string} */ l) => l.startsWith('SEAM')); for (const l of found) fail(l); n += Number(/(\d+) pictures/.exec(q.out)?.[1] ?? 0);
    if (q.e && !found.length) fail(`seam_check stopped: ${(q.err || q.e.message).trim().split('\n').slice(-3).join(' ')}`);
  }
  return `${n} pictures of the outdoor places`;
});

await check('beats', async (fail) => {
  const { compileShots, paragraphClock, createTrack, auditShots, BEATS, expandBeat } = dir, { evalShot, shakeAt } = film, FR = 1 / 24; let n = 0, blows = 0;
  for (const o of [2, 3, 4].map((i) => ({ amp: BEATS.startle.shake[i - 2], frames: BEATS.startle.shakeF[i - 2] }))) for (let seed = 1; seed < 40; seed++) {
    const a = Array.from({ length: o.frames + 2 }, (_, f) => shakeAt(f, o, seed)), far = a.map((q) => Math.hypot(...q));
    if (a.flat().some((v) => !Number.isInteger(v))) fail('a shake is not in whole px'); if (far[o.frames] || far[o.frames + 1]) fail('a shake does not end'); if (far[0] < 1 || Math.max(...far) > o.amp * 1.5 || Math.max(...far.slice(o.frames >> 1)) > far[0]) fail(`a shake of ${o.amp} px goes ${far.map((v) => v.toFixed(1)).join(' ')}`);
  }
  for (let seed = 1; seed <= 300; seed++) {
    const D = 50 + (seed * 7) % 140, clock = paragraphClock({ duration: D, first: 2, last: 9 }), hero = createTrack({ x: 300, path: [{ p: 4, x: 700 }] }, clock), thing = { x: 660 + (seed % 5) * 90, y: 170 };
    const marks = { hero: { x: 300, y: 170, person: true, closeup: 'hero:closeup', at: (/** @type {number} */ t) => hero.at(t) }, thing, far: { x: 1100, y: 120 }, slip: { x: 1680, y: 135, bay: { id: 'slip', x0: 1440, kind: 'paper' } }, 'hero:closeup': { x: 2160, y: 120, bay: { id: 'hero:closeup', x0: 1920, kind: 'closeup' } } };
    const strength = 1 + (seed % 3), on = ['thing', undefined, 'slip'][seed % 3], rows = [{ p: 2, type: 'follow', who: 'hero' }, { p: 3, f: (seed % 10) / 10, beat: 'startle', who: 'hero', threat: on, strength, ...(seed % 2 ? { appear: Boolean(on) } : {}), gone: true, ...(seed % 5 === 0 ? { physical: true } : {}), ...(seed % 7 === 0 && on ? { shape: 'tear' } : seed % 11 === 0 && on === 'thing' ? { shape: 'lunge' } : {}), ...(seed % 13 === 0 ? { react: 'slip' } : {}) }, ...(seed % 4 ? [{ p: 4, f: (seed % 7) / 10, type: 'hold', on: 'far', size: 'medium' }] : []),
      { p: 5, beat: 'dread', who: 'hero', threat: 'thing', strength }, { p: 7, f: 0.5, beat: 'reveal', who: 'hero', threat: 'thing', strength }, { p: 8, f: 0.6, beat: 'relief', who: 'hero' }, ...(seed % 5 ? [] : [{ p: 2, f: 0, type: 'hold', on: 'far' }].slice(1))];
    /** @type {any} */ let S; try { S = compileShots(rows, { marks, clock, cover: ['hero', 'thing', 'far'], tracks: { hero }, playW: 1440, seed }); } catch (e) { fail(`beats ${seed} (${D} s): ${/** @type {Error} */ (e).message}`); continue; }
    for (const e of auditShots(S, D).errors) fail(`beats ${seed}: ${e}`); n += S.length;
    const T = clock.at(3, (seed % 10) / 10), blow = S.find((/** @type {any} */ q) => q.beat === 'startle' && q.part === (on ? 'hit' : 'react')), before = S[S.indexOf(blow) - 1];
    if (!blow || Math.abs(blow.t0 - T) > 1e-6) { fail(`beats ${seed}: the blow falls at ${blow?.t0}, not at ${T}`); continue; }
    blows++; if (before?.beat !== 'startle' && T > 3.5) fail(`beats ${seed}: nothing quiet before the blow`);
    if (before) for (let t = before.t0 + FR; t < T - 0.002; t += FR) { const a = evalShot(S, t, D, W, H, 2400, H, seed), b = evalShot(S, before.t0, D, W, H, 2400, H, seed); if (before.part === 'quiet' && (a.camX !== b.camX || a.focusX !== b.focusX)) { fail(`beats ${seed}: the camera moves in the quiet`); break; } }
    for (let f = 0; f < 14; f++) { const q = evalShot(S, T + f * FR + 0.001, D, W, H, 2400, H, seed), cw = 1 / q.zoom; if (q.focusX - cw / 2 < -1e-6 || q.focusX + cw / 2 > 1 + 1e-6 || q.focusY - cw / 2 < -1e-6 || q.focusY + cw / 2 > 1 + 1e-6) fail(`beats ${seed}: the shake leaves the picture`); }
    for (const c of S.cues) if (!Number.isFinite(c.t) || c.t < 0 || c.t > D || (c.dur !== undefined && !(c.dur >= 0))) fail(`beats ${seed}: a cue at ${c.t} for ${c.dur}`);
    for (const q of S.filter((/** @type {any} */ v) => v.black)) for (const t of [q.t0 + 0.001, (q.t0 + q.t1) / 2, q.t1 - 0.01]) if (evalShot(S, t, D, W, H, 2400, H, seed).cutFade < 1) fail(`beats ${seed}: the black is not black`);
    if (!(seed % 5 === 0) && S.some((/** @type {any} */ q) => q.shake)) fail(`beats ${seed}: a shake, and nothing struck`);
    for (const e of S.emotes) { const q = S.find((/** @type {any} */ v) => e.t0 >= v.t0 && e.t0 < v.t1); if (q?.size === 'closeup' || q?.bay || q?.black) fail(`beats ${seed}: a balloon in a ${q.size ?? q.bay}`); }
    for (const e of S.emotes) if (!e.moves && S.some((/** @type {any} */ v) => v.part === 'react' && e.t0 >= v.t0 && e.t0 < v.t1)) fail(`beats ${seed}: who reacts stands stiff under a sign`);
    if (S.cues.filter((/** @type {any} */ c) => c.kind === 'hit').length !== 1 || S.emotes.some((/** @type {any} */ e) => e.t1 < e.t0)) fail(`beats ${seed}: cues or emotes are wrong`);
  }
  // what arrives: each its own, none twice in a film of six blows, the same every time, in its own tones, no larger light than it says
  { const { HITS, STAGINGS, createHit, fitHit, hitColors, lightOf, planHits } = await from('pixelcore/sets/blows.js'), rows = Array.from({ length: 6 }, (_, i) => ({ p: i + 1, beat: 'startle', who: 'hero', threat: 'far', strength: (i % 3) + 1 })), C = { 1: { biome: { kind: 'corridor' }, marks: { window: [1, 1] }, rows } };
    for (const seed of [0, 1, 2, 77]) { const got = [...planHits(C, seed).values()].map((/** @type {any} */ q) => q.hit); if (new Set(got).size !== 6) fail(`six blows, ${new Set(got).size} kinds: ${got}`); }
    // the words at a beat say what is hit: then that is the blow; and no sound of steps where nobody speaks of steps
    for (const [words, id] of [['The whole door came in an inch', 'door'], ['Something hit the truck', 'truck'], ['The window burst', 'window'], ['I heard the door', '']]) { const row = { p: 1, f: 0.5, beat: 'startle', who: 'hero', threat: 'door', strength: 2 }, got = planHits({ 1: { biome: { kind: 'home_kitchen' }, objects: [{ kind: 'door' }, { kind: 'truck' }, { kind: 'window' }], says: [{ p: 1, f: 0.5, words }], rows: [row] } }, 3).get(row); if (id ? got?.hit !== 'struck' || got.through !== id : HITS[got?.hit ?? '']?.is === 'sound') fail(`"${words}": ${JSON.stringify(got)}`); }
    for (const [old, list] of Object.entries(STAGINGS)) if (!list.length || list.some((/** @type {string} */ n) => !HITS[n])) fail(`hit "${old}" leads nowhere: ${list}`);
    const beastAt = (/** @type {string} */ id, /** @type {number} */ x) => ({ id, kind: 'goat', threat: id === 'it', x, y: 200, dir: -1, k: 1, z: 0.4, h: 40, B: { x: -20, y: -30, w: 40, h: 30, C: Int32Array.from({ length: 1200 }, (_, i) => (i % 40 > 3 && i % 40 < 36 ? 0x302820 + (i % 3) * 0x181818 : -1)) } });
    for (const kind of Object.keys(HITS)) for (const side of [-1, 1]) for (const mood of ['navy', 'ember']) {
      const light = lightOf(mood, [1, 0.8, 0.5]), beasts = [beastAt('it', 300), beastAt('b', 200), beastAt('c', 90)], boat = { ...beastAt('boat', 240), hull: [220, 260], line: 196, seat: 185 }, hole = (/** @type {number} */ x) => ({ id: `m${x}`, x, y: 150, w: 70, h: 96, k: 1, z: 0.5, floor: 200 }), marks = [hole(300), hole(150), hole(420)];
      const make = () => createHit({ kind, side, lit: side, view: [480, 270], who: { role: 'guard', x: side > 0 ? 160 : 320, y: 216, size: 62, dir: side, z: 0.38 }, through: marks[0], marks, beasts, boat, mate: 'guard', light }), h = make(), dots = (/** @type {any} */ q) => q.steps.map((/** @type {any[]} */ L) => JSON.stringify(L.map((l) => [l.z, q.rectsOf(l)])));
      const own = new Set(hitColors(kind, light, 'goat')), odd = h.colors().filter((/** @type {number} */ v) => !own.has(v)); if (odd.length) fail(`hit ${kind}: ${odd.length} colours the palette is not told of: ${odd.slice(0, 4).map((/** @type {number} */ v) => v.toString(16))}`);
      const D = dots(h); if (!D.some((/** @type {string} */ v) => v.length > 40) && kind !== 'steps_overhead') fail(`hit ${kind}: nothing arrives`); if (JSON.stringify(D) !== JSON.stringify(dots(make()))) fail(`hit ${kind}: not the same twice`);
      if (HITS[kind].at[0] !== 0 || HITS[kind].at.some((/** @type {number} */ v, /** @type {number} */ i) => i && v <= HITS[kind].at[i - 1])) fail(`hit ${kind}: its pictures come in no order`); if (h.stepAt(0) !== 0 || h.stepAt(999) !== Math.min(HITS[kind].at.length, h.steps.length) - 1) fail(`hit ${kind}: it does not come to rest`);
    }
    const bare = { kinds: ['forest'], actors: [], asked: true, near: () => [] }; for (const hit of ['beds', 'windows', 'beast', 'stern_down', 'chair_taken']) assert.throws(() => fitHit({ p: 2, who: 'hero', hit }, bare), /Possible here/, `hit "${hit}" is taken where nothing for it is`);
    if (!HITS[fitHit({ p: 2, who: 'hero', hit: 'beds', others: [] }, { ...bare, asked: false }).hit]) fail('no scare for a place without anything'); }
  for (const wrong of [{ p: 2, beat: 'startle', who: 'hero', hit: 'boo' }, { p: 2, beat: 'startle', who: 'hero', hit: 'glass' }, { p: 2, beat: 'dread', who: 'hero', wrong: 'boo' }, { p: 2, beat: 'narrator', who: 'hero' }, { p: 2, beat: 'boo', who: 'hero' }, { p: 2, beat: 'startle' }, { p: 2, beat: 'startle', who: 'nobody' }, { p: 2, beat: 'startle', who: 'hero', strength: 9 }, { p: 2, beat: 'startle', who: 'hero', treat: 'x' }]) assert.throws(() => expandBeat(wrong, paragraphClock({ duration: 20, first: 2, last: 3 }), { hero: { x: 1, y: 1 } }), `a wrong beat is taken: ${JSON.stringify(wrong)}`);
  return `${n} shots, ${blows} blows on their word`;
});

// what is asked for is seen, people do things between the beats, two places stay apart, blows wait for the voice
if (ep) await check('staging', async (fail) => {
  const { clip } = await from('pixelcore/sets/motion.js').catch(() => ({ clip: null })), { ACTIONS } = await from('pixelcore/sets/staging.js'), people = await from('pixelcore/sets/people.js'), lib = { ...film, ...dir }, { judge } = await import('./film_check.mjs');
  for (const [k, A] of Object.entries(ACTIONS)) { const g = A.set.gesture?.name ?? A.set.gesture; if (g && !people.GESTURES.includes(g)) fail(`act ${k}: no gesture "${g}"`); if (A.set.pose && !people.POSES.includes(A.set.pose)) fail(`act ${k}: no pose "${A.set.pose}"`); }
  const hero = { id: 'hero', role: 'archivist', x: 420, path: [{ p: 4, x: 1380, cut: true }] }, far = { id: 'still', role: 'patient', x: 1840, depth: 2.4, dir: -1, p: [4, 8] };
  const make = (/** @type {any} */ C, q = '') => { const notes = /** @type {string[]} */ ([]), EP = { slug: 't', seed: 7114, lead: 'archivist', chapters: { 1: { paras: [1, 8], duration: 96, ...C } } }, plan = ep.planChapter(EP, 1, { query: new URLSearchParams(q), warn: (/** @type {string} */ m) => notes.push(m) }); return { plan, notes, f: { shots: plan.shots, duration: plan.duration, W: 480, H: 270, worldW: plan.worldW, worldH: plan.worldH, seed: plan.seed, cfg: { plan } } }; };
  const two = { biomes: [{ kind: 'corridor' }, { kind: 'ward' }], worldW: 2160, people: [hero, far], objects: [{ kind: 'filing_cabinet', id: 'files', x: 300 }, { kind: 'telephone', id: 'phone', x: 640 }, { kind: 'hospital_bed', id: 'bed', x: 1560, depth: 0.6 }, { kind: 'wheelchair', id: 'chair', x: 1700 }], rows: [{ p: 1, type: 'hold', on: 'hero' }, { p: 6, f: 0.5, beat: 'startle', who: 'hero', threat: 'still', strength: 2, gone: true }] };
  const a = make(two), b = make(two); let kinds = new Set(a.plan.moments.map((/** @type {any} */ q) => q.kind));
  for (const m of judge(a.f, lib).errors) fail(`two places: ${m}`);
  const same = (/** @type {any} */ p) => JSON.stringify(p.shots.map((/** @type {any} */ s) => [s.t0, s.type, s.on, s.size, s.x0, s.zoom, s.focusX])) + JSON.stringify(p.moments); if (same(a.plan) !== same(b.plan)) fail('the same chapter is staged in two ways');
  for (const k of ['enter', 'leave']) if (!kinds.has(k)) fail(`the hero does not ${k} (does: ${[...kinds].join(' ')})`); if (kinds.size < 5) fail(`the hero does only ${[...kinds].join(' ')}`);
  for (const q of a.plan.moments) if (a.plan.shots.some((/** @type {any} */ s) => s.beat === 'startle' && ['quiet', 'hit', 'react'].includes(s.part) && q.t0 < s.t1 && q.t1 > s.t0 + 0.05)) fail(`${q.kind} at ${q.t0.toFixed(1)} s falls into the beat`);
  for (const s of a.plan.shots) if (!s.bay) { const p = a.plan.places[s.place], end = s.x0 + (s.move ? s.move.dir * s.move.total : 0); for (const x of [s.x0, end]) if (x < p.opts.x0 || x + 480 > p.opts.x1) fail(`the camera at x ${x} looks out of the place ${p.opts.kind}`); }
  const loops = a.plan.cues.filter((/** @type {any} */ c) => c.kind === 'loop').map((/** @type {any} */ c) => c.name); if (loops.join() !== 'ward,corridor,ward') fail(`beds: ${loops}`);
  // the first picture: what the film promises, for four seconds, though it comes into the story later; not when the chapter says no
  const [d0, d1, d2] = a.plan.shots; if (d0.part !== 'dark' || d1.part !== 'cold' || d1.on !== 'still' || d1.t1 > 5 || d2.beat) fail('no cold open'); if (a.plan.present(a.plan.people[1], 0.5) || !a.plan.present(a.plan.people[1], 3)) fail('the cold open shows nobody, or does not begin empty');
  if (make({ ...two, cold: false }).plan.cues.filter((/** @type {any} */ c) => c.kind === 'loop').map((/** @type {any} */ c) => c.name).join() !== 'corridor,ward') fail('cold: false, and it opens cold');
  if (make({ ...two, people: [{ ...hero, enter: false, exit: false, stage: false }, far] }).plan.moments.length) fail('stage: false still adds acts');
  const hit = make(two, 'hits=6:61.25').plan.shots.find((/** @type {any} */ s) => s.part === 'hit'); if (Math.abs(hit.t0 - 61.25) > 1e-6) fail(`a blow asked for at 61.25 s falls at ${hit.t0}`);
  // whose story it is is said by the film: no default figure, none at all, the one who is only a shadow, a picture through somebody's eyes
  if (a.plan.lead !== 'hero') fail(`the lead is ${a.plan.lead}`);
  const plain = { slug: 't', seed: 7114, chapters: { 1: { paras: [1, 8], duration: 96, ...two } } }, free = ep.planChapter(plain, 1, { query: new URLSearchParams(''), warn() {} });
  if (free.lead !== null || free.moments.some((/** @type {any} */ q) => q.kind === 'enter')) fail('somebody is taken for the lead though none is named');
  if (!judge({ ...a.f, shots: free.shots, cfg: { plan: free } }, lib).errors.some((/** @type {string} */ m) => /no lead is named/.test(m))) fail('a chapter with people and no lead passes');
  try { ep.planChapter({ ...plain, chapters: { 1: { ...plain.chapters[1], people: [{ x: 400 }], rows: [] } } }, 1, { query: new URLSearchParams(''), warn() {} }); fail('a person without a role is drawn as somebody'); } catch (e) { if (!/no lead is named/.test(String(e))) throw e; }
  const told = make({ ...two, lead: null, people: [{ id: 'dim', role: 'shadow', x: 700, depth: 2.4, p: [1, 2] }, { ...far }], rows: [{ p: 1, type: 'hold', on: 'dim', size: 'wide' }, { p: 3, pov: 'still', on: 'bed', size: 'medium' }, { p: 5, f: 0.5, beat: 'startle', threat: 'still', strength: 2, gone: true }, { p: 7, f: 0.5, beat: 'reveal', threat: 'chair' }] });
  for (const m of judge(told.f, lib).errors) fail(`nobody carries it: ${m}`); if (told.plan.lead !== null || told.plan.moments.length) fail('lead: null, and somebody is staged');
  if (told.plan.shots.some((/** @type {any} */ s) => s.auto && s.on === 'dim')) fail('the cover shows the shadow'); if (!told.plan.shots.gates.some((/** @type {any} */ g) => g.id === 'still' && g.t0 >= 24 && g.t0 < 25)) fail('a picture through his eyes shows himself');
  // who tells it: in a beat of his own, once, short, at a joint of the chapter, and then in no other picture
  const teller = (/** @type {any[]} */ rows, more = {}) => make({ ...two, lead: null, people: [{ id: 'voice', role: 'shadow', pose: 'narrate', x: 300 }], rows, ...more }), tells = teller([{ p: 1, f: 0, beat: 'narrator', who: 'voice' }, { p: 2, type: 'hold', on: 'files' }]);
  for (const m of judge(tells.f, lib).errors) fail(`who tells it: ${m}`); if (tells.plan.shots.some((/** @type {any} */ s) => s.beat !== 'narrator' && tells.plan.present(tells.plan.people[0], (s.t0 + s.t1) / 2))) fail('who tells it is in the other pictures too');
  for (const [w, rows] of /** @type {[RegExp, any[]][]} */ ([[/shown near/, [{ p: 1, type: 'hold', on: 'voice', size: 'close' }]], [/2 times/, [{ p: 1, f: 0, beat: 'narrator', who: 'voice' }, { p: 8, f: 0.3, beat: 'narrator', who: 'voice' }]], [/beginning or the end/, [{ p: 4, beat: 'narrator', who: 'voice' }]]])) if (!judge(teller(rows).f, lib).errors.some((/** @type {string} */ m) => w.test(m))) fail(`who tells it: ${w} passes`);
  // what is said is seen: the person is there and at it before the words, all that is named is in one picture, and the rows of the chapter give way
  { const { spanOf, concreteOf } = await from('pixelcore/sets/says.js'), { toldIs } = await import('./film_check.mjs'), text = 'The lamp went out. Ed put his ear to the wood, and waited. Nothing.', at = spanOf(text, 'put his ear to the wood');
    if (!at || at[0] < 0.2 || at[1] > 0.85 || at[0] >= at[1] || spanOf(text, 'his ear to the door')) fail(`spanOf: ${at}`); const c = concreteOf(text, new Set(['lamp', 'door']), []); if (c.things.join() !== 'lamp,door' || c.acts[0]?.act !== 'listen') fail(`concreteOf: ${JSON.stringify(c)}`);
    const says = [{ p: 2, f: 0.3, f1: 0.55, who: 'hero', act: 'reach', on: 'files' }, { p: 3, f: 0.2, f1: 0.5, thing: 'phone' }, { p: 5, f: 0.5, f1: 0.8, who: 'hero', act: 'sitFloor', on: 'chair' }, { p: 6, f: 0.5, f1: 0.9, thing: 'still' }], rows = [...two.rows, { p: 2, f: 0.4, type: 'hold', on: 'phone' }], q = make({ ...two, rows, says }), { plan } = q, told = toldIs(q.f, lib, ACTIONS);
    for (const m of [...judge(q.f, lib).errors, ...told.errors]) fail(`says: ${m}`);
    for (const s of plan.says.slice(0, 3)) { const v = plan.shots.find((/** @type {any} */ k) => k.row?.says === s.n); if (!v || v.t0 > s.t0 - 0.29 || v.t1 < s.t1 - 1e-3) fail(`says p${s.p}: its picture is ${v?.t0} to ${v?.t1}, the words ${s.t0} to ${s.t1}`); }
    if (!toldIs({ ...q.f, shots: make({ ...two, rows }).plan.shots, cfg: { plan } }, lib, ACTIONS).errors.length) fail('says: the pictures of a chapter without it pass');
    for (const wrong of [{ p: 2, who: 'nobody' }, { p: 2, thing: 'cow' }, { p: 2, act: 'reach', on: 'files' }, { p: 2, who: 'hero', act: 'fly' }, { p: 2 }]) assert.throws(() => make({ ...two, says: [wrong] }), `a wrong fact is taken: ${JSON.stringify(wrong)}`);
    const url = make({ ...two, says: says.slice(1, 2) }, 'says=0:30:33').plan.says[0]; if (url.t0 !== 30 || url.t1 !== 33) fail('the times of the page are not taken'); }
  // a long beat late in a paragraph holds up the rows after it: the last of them stays, nothing falls on the same second
  for (const f of [0.9, 0.94, 0.972, 0.99]) for (const more of [[{ p: 4, type: 'hold', on: 'files' }], [{ p: 4, type: 'hold', on: 'files' }, { p: 4, f: 0.08, type: 'hold', on: 'phone' }, { p: 4, f: 0.16, type: 'hold', on: 'hero', size: 'wide' }]]) {
    const q = make({ ...two, rows: [{ p: 1, type: 'hold', on: 'hero' }, { p: 3, f, beat: 'dread', who: 'hero', threat: 'bed', strength: 3 }, ...more] }); for (const m of judge(q.f, lib).errors) fail(`rows held up by a beat (f ${f}): ${m}`);
    for (let i = 1; i < q.plan.shots.length; i++) if (q.plan.shots[i].t0 - q.plan.shots[i - 1].t0 < 0.2) fail(`rows held up by a beat (f ${f}): two shots at ${q.plan.shots[i].t0}`); }
  // somebody who is not there yet is not shown: something else of the place is, and a note says so
  { const q = make({ ...two, rows: [{ p: 1, type: 'hold', on: 'hero' }, { p: 2, type: 'hold', on: 'still' }, { p: 5, type: 'hold', on: 'still' }] }); for (const m of judge(q.f, lib).errors) fail(`not there yet: ${m}`); if (!q.notes.some((m) => /not there then/.test(m))) fail('a row about somebody who is not there says nothing'); }
  // what is said right after the blow is seen after the face, while it is said
  { const q = make({ ...two, rows: [{ p: 1, type: 'hold', on: 'hero' }, { p: 2, f: 0.5, beat: 'startle', who: 'hero', threat: 'files', strength: 2 }], says: [{ p: 2, f: 0.58, f1: 0.75, thing: 'files' }] }), v = q.plan.shots.find((/** @type {any} */ s) => s.part === 'after'); if (v?.on !== 'files') fail(`after the blow: ${v?.on ?? 'nothing'} is shown, "files" is said`); }
  // an animal does what is said of it
  { const q = make({ ...two, actors: [{ id: 'dog', kind: 'dog', x: 700, depth: 0.5 }], says: [{ p: 2, f: 0.2, f1: 0.5, thing: 'dog', words: 'The dog lay with its ears flat' }, { p: 4, f: 0.2, f1: 0.5, thing: 'dog', words: 'The dog barked at the phone' }] }), dog = q.plan.actors.find((/** @type {any} */ v) => v.id === 'dog')?.opts ?? {}; if (!dog.pose || dog.acts?.[0]?.[1] !== 'barkAt') fail(`the dog does ${dog.pose} ${JSON.stringify(dog.acts)}`); }
  // an act that needs something finds it, goes to it and faces it; the words alone say which; with nothing in reach it is an error
  { const { toldIs } = await import('./film_check.mjs'), { readFact, partsOf } = await from('pixelcore/sets/says.js'), { ACTIONS: ACTS } = await from('pixelcore/sets/staging.js');
    const room = [{ kind: 'door', id: 'door', x: 700, depth: 0.5 }, { kind: 'stove', id: 'stove', x: 480, depth: 0.4 }, { kind: 'table', id: 'table', x: 900, depth: 0.2 }], lying = { id: 'joe', role: 'man:4', x: 640, pose: 'lie', bed: false };
    const scene = (/** @type {any} */ fact, objects = room, people = /** @type {any[]} */ ([]), kind = 'home_kitchen') => make({ biome: { kind }, worldW: 1200, cold: false, people: [{ id: 'ed', role: 'man', x: 600 }, { id: 'ruth', role: 'woman', x: 660 }, ...people], objects, says: [{ p: 1, f: 0.5, f1: 0.95, ...fact }], rows: [{ p: 1, type: 'hold', on: 'ruth', size: 'wide' }, { p: 2, type: 'hold', on: 'ruth' }] });
    for (const [words, act, on, fact = {}, folk = []] of /** @type {any[]} */ ([['Ed put his ear to the wood', 'earDoor', 'door'], ['his hand on the latch', 'latch', 'door', { who: 'ed' }], ['Ed held the door shut', 'holdDoor', 'door'], ['Ed had his back against the door', 'backDoor', 'door'], ['We sat on the floor with our backs to the stove', 'sitWall', 'stove', { who: ['ruth', 'ed'] }],
      ['Ed looked under the table', 'lookUnder', 'table'], ['Ed pulled Ruth back', 'pullBack', 'ruth'], ['Ed and Ruth carried the stretcher', 'carryEnd', undefined], ['Ruth knelt beside him', 'tend', 'joe', { who: 'ruth', on: 'joe' }, [lying]], ['Ed dragged him', 'drag', 'joe', { who: 'ed', on: 'joe' }, [lying]]])) {
      const q = scene({ words, ...fact }, room, folk), P = q.plan, f = P.says[0]; if (f.act !== act || (f.on ?? (on ? f.whos[1] : undefined)) !== on) fail(`"${words}" reads ${f.act} on ${f.on}`);
      const a = P.acts.find((/** @type {any} */ v) => v.said === act); if (!a?.at?.to) { fail(`"${words}": nobody does it`); continue; } const t = (a.t0 + a.t1) / 2, c = P.people.find((/** @type {any} */ v) => v.id === a.who), m = P.marks[a.at.to], gap = (m.at ? m.at(t).x : m.x) - c.track.at(t).x;
      if (Math.abs(gap) > (m.w ?? 24) / 2 + 76 * (c.lane.size / 62)) fail(`"${words}": ${Math.round(gap)} px from it`); if (['edge', 'body', 'leaf', 'latch'].includes(ACTS[act].at) && act !== 'latch' && Math.sign(gap) !== a.set.dir) fail(`"${words}": turned away`);
      for (const e of toldIs(q.f, lib, ACTIONS).errors) fail(`"${words}": ${e}`); }
    for (const [words, needs] of [['Ed held the door shut', 'door'], ['Ed sat on the floor with his back to the wall', 'wall'], ['Ed looked under the table', 'table']]) if (!toldIs(scene({ words, who: 'ed' }, [], [], 'desert').f, lib, ACTIONS).errors.some((e) => e.includes(`needs a ${needs}`))) fail(`"${words}" passes in an empty room`);
    // backwards: the face stays on the thing while he goes away from it, the floor behind him is free and in the picture, and he is found where he came to
    for (const [words, act, fact = {}, folk = []] of /** @type {any[]} */ ([['Ed backed away from the door', 'backAway'], ['Ed fell back', 'fallBack', { on: 'door' }], ['Ed stumbled', 'fallBack'], ['Ed scrambled back', 'pushAway', { on: 'door' }], ['Ed backed away from Ruth', 'backAway'], ['Ed dragged him', 'drag', { who: 'ed', on: 'joe' }, [lying]]])) {
      const q = scene({ words, ...fact }, room, folk), P = q.plan, c = P.people.find((/** @type {any} */ v) => v.id === 'ed'), a = P.acts.find((/** @type {any} */ v) => v.who === 'ed' && v.said === act); if (!a) { fail(`"${words}": reads ${P.says[0].act}, nobody does it`); continue; }
      const x0 = c.track.at(a.t0 + 0.05).x, x1 = c.track.at(a.t1 + 0.02).x, far = (x0 - x1) * a.set.dir, s = c.lane.size / 62; if (far < 9 * s) fail(`"${words}": ${far} px backwards`);
      for (let t = a.t0 + 0.1; t < a.t1; t += 0.25) { const w = c.track.at(t); if ((w.walking || w.total) && w.dir !== a.set.dir) { fail(`"${words}": he turns round at ${t.toFixed(1)} s`); break; } }
      const [lo, hi] = [P.placeAt(x0).opts.x0, P.placeAt(x0).opts.x1]; if (x1 < lo + 14 || x1 > hi - 14) fail(`"${words}": out of the room at x ${x1}`);
      if (act === 'fallBack' && Math.abs(far - c.lane.size * (0.14 + 0.17 * a.set.gesture.push)) > 1.5) fail(`"${words}": he falls ${far} px`); for (const e of toldIs(q.f, lib, ACTIONS).errors) fail(`"${words}": ${e}`); }
    { const tight = make({ biome: { kind: 'corridor' }, people: [{ id: 'h', role: 'man', x: 60, path: [{ p: 1, gesture: 'fallBack' }, { p: 2, gesture: 'hug' }] }], marks: { bell: [300, 60] }, rows: [{ p: 1, type: 'hold', on: 'h' }], stage: false }).plan, a = tight.acts.find((/** @type {any} */ v) => v.set.act === 'fallBack'), h = tight.people[0].track; if (!a || tight.faults.length || h.at(a.t1 + 0.1).x < 14) fail(`a fall by the wall: ${tight.faults} ${h.at(a?.t1 + 0.1).x}`);
      const own = make({ biome: { kind: 'corridor' }, people: [{ id: 'h', role: 'man', x: 400, dir: 1, path: [{ p: 1, f: 0.2, gesture: 'backAway', x: 340, speed: 12 }, { p: 3, gesture: 'hug', x: 300 }] }], rows: [{ p: 1, type: 'hold', on: 'h' }], stage: false }).plan, w = own.people[0].track; if (w.at(own.clock.at(1, 0.2) + 1).dir !== 1 || w.at(own.clock.at(3) + 1).dir !== -1) fail('a step with backAway turns him round'); }
    const idle = make({ biome: { kind: 'desert' }, people: [{ id: 'h', role: 'man', x: 300, gesture: 'holdDoor' }], rows: [{ p: 1, type: 'hold', on: 'h' }] }); if (!idle.plan.faults.length) fail('a gesture holds a door shut where there is none');
    const held = make({ biome: { kind: 'corridor' }, objects: [{ id: 'gate', kind: 'door', x: 420, depth: 0.3 }], people: [{ id: 'h', role: 'man', x: 300, gesture: 'holdDoor' }], rows: [{ p: 1, type: 'hold', on: 'h' }] }).plan; if (held.faults.length || Math.abs(held.people[0].track.at(3).x - 420) > 24) fail(`the gesture does not go to its door: ${held.faults} ${held.people[0].track.at(3).x}`); }
  // one line sets the mood: of the film, by its number, of a chapter; a place may have its own
  { const { moodsOf } = await from('pixelcore/sets/episode.js'), { MOODS, filmMoods } = await from('pixelcore/sets/places/moods.js'), { moodNotes } = await import('./film_check.mjs'), six = (/** @type {any} */ mood, more = {}) => moodsOf({ mood, chapters: { 1: {}, 2: {}, 3: {}, 4: {}, 5: {}, 6: {}, ...more } });
    for (let n = 0; n < 18; n++) { const q = Object.values(six(n)), v = q.filter((m) => m === 'violet').length; if (v > 1 || new Set(q).size > 4 || moodNotes(/** @type {string[]} */ (q)).length || (filmMoods(n).main !== 'violet' && q[0] !== filmMoods(n).main)) fail(`moods of film ${n}: ${q}`); }
    for (let n = 0; n < 9; n++) { const q = /** @type {string[]} */ (Object.values(moodsOf({ mood: n, chapters: Object.fromEntries(Array.from({ length: 20 }, (_, i) => [i + 1, { rows: i % 5 ? [{ beat: 'dread' }] : [] }])) }))); if (moodNotes(q).length) fail(`moods of 20 chapters, film ${n}: ${moodNotes(q)}`); }
    const p = make({ ...two, mood: 'rust', biomes: two.biomes.map((/** @type {any} */ b, /** @type {number} */ i) => (i ? { ...b, mood: 'clinic' } : b)) }).plan; if (p.grade !== MOODS.rust.grade || p.places.map((/** @type {any} */ b) => b.opts.mood).join() !== 'rust,clinic' || p.moodName !== 'rust') fail(`mood of a chapter: ${p.grade} ${p.places.map((/** @type {any} */ b) => b.opts.mood)}`);
    if (six('ember', { 3: { mood: 'rain' }, 4: { grade: 'night' } })[3] !== 'rain' || six('ember', { 4: { grade: 'night' } })[4] !== undefined || six('ember')[6] !== 'ember') fail('mood: a chapter does not win over the film');
    assert.throws(() => six('pink')); assert.throws(() => six('rust', { 2: { mood: 'relief' } })); if (moodNotes(Array(5).fill('rust')).length !== 1 || moodNotes(['rust', 'navy', 'rain', 'ember', 'violet']).length !== 1) fail('moodNotes'); }
  // the side of the camera changes: some pictures from low, high, or through a door, never two alike in a row, none in a beat; a row may say which, 'level' or false switches it off
  { const { ANGLES } = await from('pixelcore/sets/angles.js'), S = a.plan.shots, used = S.filter((/** @type {any} */ s) => s.angle);
    if (!used.length) fail('angles: every picture is level'); if (make({ ...two, angles: false }).plan.shots.some((/** @type {any} */ s) => s.angle)) fail('angles: false is not kept');
    S.forEach((/** @type {any} */ s, /** @type {number} */ i) => { if (s.angle && (!ANGLES.includes(s.angle) || s.angle === S[i - 1]?.angle || (s.beat && !['release', 'relief'].includes(s.part)))) fail(`angles: ${s.angle} at ${s.t0.toFixed(1)} s`); });
    const i = two.rows.findIndex((/** @type {any} */ v) => !v.beat && v.type !== 'insert'), rowsOf = (/** @type {string} */ angle) => two.rows.map((/** @type {any} */ v, /** @type {number} */ k) => (k === i ? { ...v, angle } : v));
    if (make({ ...two, rows: rowsOf('level') }).plan.shots.some((/** @type {any} */ s) => s.row?.angle === 'level' && s.angle)) fail("angles: 'level' is not kept");
    assert.throws(() => make({ ...two, rows: rowsOf('sideways') }), 'an unknown angle is taken'); }
  // nobody walks for no reason, or at all while something frightening is told
  for (const m of a.plan.moments) if (m.kind === 'walk' && !m.to) fail(`${m.who} walks at ${m.t0.toFixed(1)} s and nothing is there`);
  const nigh = make({ ...two, lead: null, people: [{ id: 'dim', role: 'shadow', x: 700, depth: 2.4 }], rows: [{ p: 1, type: 'hold', on: 'dim', size: 'close' }] }); if (!judge(nigh.f, lib).errors.some((/** @type {string} */ m) => /shadow is shown near/.test(m))) fail('the shadow near the lens passes');
  // nothing there, out of the picture, behind a pillar
  const bare = make({ biome: { kind: 'corridor' }, people: [hero], marks: { bell: [700, 20] }, rows: [{ p: 1, type: 'hold', on: 'bell', size: 'insert', keep: false }], paras: [1, 1], duration: 5, minShots: 1, stage: false, cover: ['bell'] }); bare.f.shots[0].zoom = 2.5; if (!judge(bare.f, lib).errors.some((/** @type {string} */ m) => /target not seen/.test(m))) fail('a close picture of a bare wall passes');
  const away = make({ ...two, stage: false }), s = away.f.shots.find((/** @type {any} */ q) => q.on === 'hero' && !q.beat && !q.move); if (s) { s.zoom = 2.5; s.focusX = 0.2; s.focusY = 0.2; s.ladder = undefined; if (!judge(away.f, lib).errors.some((/** @type {string} */ m) => /target not seen/.test(m))) fail('a thing out of the picture passes'); }
  const missing = clip ? Object.values(ACTIONS).filter((/** @type {any} */ A) => { try { clip(A.clip); return false; } catch { return true; } }).length : 0;
  return `${kinds.size} kinds of acts, ${a.plan.shots.length} shots in two places${missing ? `, ${missing} clips not in motion.js yet` : ''}`;
});

await check('emotes', async (fail) => {
  const { EMOTES, EMOTE_RAMPS, PICTURES } = await from('pixelcore/sets/emotes.js'), own = new Set(EMOTE_RAMPS.flat()), view = [100, 0, 420, 180]; let n = 0;
  for (const [kind, def] of Object.entries(EMOTES)) for (const s of [1, 2]) for (const dir of [-1, 1]) for (const x of [104, 260, 418]) {
    if (!(def.dur > 0.2)) fail(`${kind}: no length`);
    const o = { x, y: s === 2 ? 60 : 90, dur: def.dur, s, dir, size: 62 * s, head: { x: x + dir, y: (s === 2 ? 60 : 90) + 9 * s }, view, z: 1, seed: 3, ...(kind === 'picture' ? { items: Object.keys(PICTURES).slice(x % 9, x % 9 + 3) } : {}) };
    let first = 0, most = 0;
    for (let f = 0; f < def.dur * 24; f++) {
      const draw = () => { const r = mock(); def.draw(tolerant(r), { ...o, t: f / 24 + 0.001 }); return r; }, r = draw(), q = r.prims.filter((/** @type {any[]} */ p) => p[0] === 'rect'); n++;
      if (r.print() !== draw().print()) fail(`${kind}: frame ${f} is not the same twice`); for (const b of r.bad) fail(`${kind}: ${b}`);
      for (const p of q) { if (p.slice(1, 5).some((/** @type {number} */ v) => !Number.isInteger(v))) { fail(`${kind} (${s}): ${p.slice(1, 5)} is not in whole px`); break; } if (!own.has(p[5])) { fail(`${kind}: colour ${p[5]?.toString(16)} is not in EMOTE_RAMPS`); break; } }
      if (def.balloon) for (const p of q) if (p[1] < view[0] - 2 * s || p[1] + p[3] > view[2] + 2 * s || p[2] < -2 * s) { fail(`${kind} (${s}) at ${x}: leaves the picture at ${p.slice(1, 5)}`); break; }
      const area = q.reduce((/** @type {number} */ a, /** @type {any[]} */ p) => a + p[3] * p[4], 0); if (!f) first = area; most = Math.max(most, area);
    }
    if (def.balloon && first < most * 0.6) fail(`${kind}: grows in (${first} of ${most} px in its first frame)`); if (!first) fail(`${kind}: nothing in its first frame`);
  }
  assert.throws(() => EMOTES.picture.draw(tolerant(mock()), { x: 1, y: 1, t: 0, s: 1, dir: 1, size: 62, head: { x: 1, y: 1 }, z: 1, items: ['nothing'] }));
  return `${Object.keys(EMOTES).length} kinds, ${n} frames`;
});

const labFile = path.join(HERE, 'foundation_lab', 'film.json');
if (ep) await check('lab', async (fail) => {
  const { EPISODE, FILM, LAB } = await from('tools/check/foundation_lab/lab.js'), { judge } = await from('tools/check/film_check.mjs'), { bakeScene } = await from('pixelcore/engine/pixelcore.js');
  const json = `${JSON.stringify(FILM, null, 1).replace(/\n {3}/g, ' ').replace(/\n {2}\}/g, ' }').replace(/\[\s+(\d+),\s+(\d+)\s+\]/g, '[$1, $2]')}\n`;
  let stale = '';
  if (argv.includes('--write-lab')) fs.writeFileSync(labFile, json); else if (JSON.stringify(JSON.parse(fs.readFileSync(labFile, 'utf8'))) !== JSON.stringify(FILM)) stale = ', film.json is older than the tables (--write-lab)';
  const g = /** @type {any} */ (globalThis), lib = { ...film, ...dir }, warn = console.warn; let shots = 0;
  const part = argv.includes('--lab') ? argv[argv.indexOf('--lab') + 1].split('-').map(Number) : [1, LAB.length], to = Math.min(LAB.length, part[1] ?? part[0]);
  if (!(part[0] >= 1 && part[0] <= to)) { fail(`--lab ${part.join('-')}: there are chapters 1 to ${LAB.length}`); return ''; }
  for (let i = part[0] - 1; i < to; i++) {
    const began = performance.now();
    const name = `${i + 1} ${LAB[i].id}`, D = FILM.chapters[i].seconds; /** @type {any} */ let F = null; const heard = /** @type {string[]} */ ([]);
    g.location = { search: `?ch=${i + 1}&duration=${D}` }; g.__filmSink = (/** @type {any} */ q) => { F = q; }; console.warn = (/** @type {any[]} */ ...a) => heard.push(a.join(' '));
    try {
      await ep.runEpisode(EPISODE); for (const e of judge(F, lib).errors) if (!(/^biome_/.test(name.split(' ')[1]) && /target not seen/.test(e))) fail(`${name}: ${e}`);      // (the lab puts the same two people into every place, whatever stands there)
      const C = F.cfg, env = pal.makeMysteryEnv(C.stack, C.envOverrides), cam = { x: 0, y: 0, interp() {} };
      const baked = bakeScene({ seed: F.seed, view: [W, H], size: [F.worldW, F.worldH], layers: C.stack.layers, stages: [{ name: 'world', paint: (/** @type {any} */ c) => C.paintWorld(c, { stack: C.stack, env, seed: F.seed, W, H, worldW: F.worldW, worldH: F.worldH }) }] });
      const hooks = C.setupScene({ app: null, stack: C.stack, env, camera: cam, seed: F.seed, duration: D, W, H, worldW: F.worldW, worldH: F.worldH });
      hooks.onBaked?.({ renderer: tolerant(mock()), baked, layer: (/** @type {string} */ n) => baked.layers.find((/** @type {any} */ l) => l.name === n) }); hooks.reset();
      for (const s of F.shots) for (let k = 0; k < 12; k++) {
        const t = s.t0 + 0.2 + k * TICK, st = lib.evalShot(F.shots, t, D, W, H, F.worldW, F.worldH, F.seed); cam.x = st.camX; cam.y = st.camY; hooks.update(TICK, t, st);
        if (k !== 11) continue;
        const r = mock({ x: st.camX, y: st.camY }); r.time = t; hooks.render(tolerant(r), t, st); shots++;
        for (const b of r.bad) fail(`${name} at ${t.toFixed(1)} s: ${b}`);
        if (r.lights.length > 24) fail(`${name} at ${t.toFixed(1)} s: ${r.lights.length} lights at once`);
      }
      const until = (/** @type {number} */ secs) => { hooks.reset(); let st = /** @type {any} */ (null), t = 0; for (let k = 0; k <= secs * 60; k++) { t = k * TICK; st = lib.evalShot(F.shots, t, D, W, H, F.worldW, F.worldH, F.seed); cam.x = st.camX; cam.y = st.camY; hooks.update(k ? TICK : 0, t, st); } const r = mock({ x: st.camX, y: st.camY }); r.time = t; hooks.render(tolerant(r), t, st); return r.print(); };
      const one = until(2.5); until(4); if (until(2.5) !== one) fail(`${name}: going back to 2.5 s shows another picture`);
      if (!C.buildPalette({ baked, env, stack: C.stack, name: 'x' })?.length) fail(`${name}: no palette`);
    } catch (e) { fail(`${name}: ${process.env.DEBUG ? /** @type {Error} */ (e).stack : /** @type {Error} */ (e).message}`); } finally { console.warn = warn; delete g.__filmSink; }
    if (argv.includes('--lab')) console.log(`     ${name}: ${Math.round(performance.now() - began)} ms`);
  }
  // the closeup path stays whole while its one switch is off
  { const at = LAB.findIndex((/** @type {any} */ q) => q.id === 'beats_1') + 1, run = async (/** @type {boolean} */ portraits) => { let F = /** @type {any} */ (null); g.location = { search: `?ch=${at}&duration=${FILM.chapters[at - 1].seconds}` }; g.__filmSink = (/** @type {any} */ q) => { F = q; }; const w = console.warn; console.warn = () => {}; try { await ep.runEpisode({ ...EPISODE, portraits }); } finally { console.warn = w; delete g.__filmSink; } return F.shots.filter((/** @type {any} */ s) => s.closeup).length; };
    const off = await run(false), on = await run(true); if (off || !on) fail(`portraits: ${off} closeups with the switch off, ${on} with it on`); }
  return `chapters ${part[0]} to ${to} of ${LAB.length}, ${shots} shots drawn${stale}`;
});

const bad = results.reduce((n, r) => n + r.errors.length, 0);
console.log(bad ? `verify_foundation: ${bad} FAILED` : 'verify_foundation: ALL CHECKS PASSED');
process.exit(bad ? 1 : 0);
