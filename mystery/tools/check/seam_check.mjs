#!/usr/bin/env node
// @ts-check
// seam_check: hard vertical seams in the outdoor places. Nothing of the page is run: each place is painted into a space and looked at on the CPU.
//
//   node tools/check/seam_check.mjs [kind | kind/layout ...] [--seeds 2] [--cams 5] [--part 1/3] [--list] [--out folder]
//
// Three things that make one, each with its own test (exit 1 when one is found):
//   cut     something painted ends at the edge of its own canvas: a crown, a hill (the painter went past W)
//           (something that really ends in a wall there, a caravan: its painter says pb.whole = true)
//   edge    a straight vertical line in the picture over more than a third of its height that no wall, box, post or board stands for
//   stale   the camera changed its stand (low, high) and came back: the layer must hold the same picture as the first time
// --probe: every place gets a far wall that ends in the middle of the picture: the check has to find it (the check of the check).
// --list: also the lines that are explained. --out: a png of each finding, the line marked above and below. --part: one share of the work, for several at once.
import fs from 'node:fs';
import path from 'node:path';
import { installDomShim } from '../../pixelcore/scripts/node-run.mjs';
installDomShim('?');
const { createSpace } = await import('../../pixelcore/sets/scene3d.js'), { horizonOf } = await import('../../pixelcore/sets/angles.js'), { LAYOUTS } = await import('../../pixelcore/sets/places/nature.js');
const PLACES = /** @type {Record<string, any>} */ ({}); for (const f of ['settlement', 'works', 'nature', 'water']) Object.assign(PLACES, (await import(`../../pixelcore/sets/places/${f}.js`)).PLACES);

const W = 480, H = 270, WORLD = 1440, GROUND = 216, LONG = Math.round(H / 3);
const argv = process.argv.slice(2), opt = (/** @type {string} */ n, /** @type {any} */ d) => { const i = argv.indexOf(`--${n}`); return i < 0 ? d : argv.splice(i, 2)[1]; };
const seeds = +opt('seeds', 2), cams = +opt('cams', 5), out = opt('out', ''), [part, parts] = String(opt('part', '1/1')).split('/').map(Number), li = argv.indexOf('--list'), list = li >= 0 && Boolean(argv.splice(li, 1)), pi = argv.indexOf('--probe'), probe = pi >= 0 && Boolean(argv.splice(pi, 1));

/** a space of a place at a stand of the camera, painted and baked, with what stands in it: solids (corners [X, Z], from y0 to y1) and painted pictures */
function make(/** @type {string} */ kind, /** @type {string} */ layout, /** @type {number} */ seed, /** @type {string} */ stand, /** @type {any} */ buf) {
  const def = PLACES[kind], lens = /** @type {any} */ ({ rig: def.rig ?? 'openLand', worldW: WORLD, worldH: H, ground: GROUND, grade: def.grade ?? 'night', seed, ...(def.camera ?? {}) });
  let sp = /** @type {any} */ (createSpace(lens)); if (stand !== 'eye') sp = createSpace({ ...lens, f: sp.f, horizon: horizonOf(/** @type {any} */ (stand), { ground: GROUND, ppm: sp.ppm, H }) });
  const solids = /** @type {{ P: number[][], y0: number, y1: number }[]} */ ([]), pics = /** @type {any[]} */ ([]);
  const spy = (/** @type {string} */ name, /** @type {(...a: any[]) => void} */ fn) => { const had = sp[name]; if (had) sp[name] = (/** @type {any[]} */ ...a) => { fn(...a); return had.apply(sp, a); }; };
  const foot = (/** @type {any} */ q, /** @type {number} */ w, /** @type {number} */ d) => { const c = Math.cos(q.yaw ?? 0), s = Math.sin(q.yaw ?? 0), y = q.y ?? 0, P = []; for (const a of [-1, 1]) for (const b of [-1, 1]) P.push([q.x + (a * w * c - b * d * s) / 2, q.z + (a * w * s + b * d * c) / 2]); solids.push({ P, y0: y, y1: y + (q.h ?? 1) }); };
  spy('box', (q) => foot(q, q.w ?? 1, q.d ?? 1)); spy('post', (q) => foot(q, 2 * (q.r ?? 0.1), 2 * (q.r ?? 0.1)));
  spy('wall', (q) => solids.push({ P: [q.from, q.to], y0: q.y ?? 0, y1: (q.y ?? 0) + (q.h ?? 3) })); spy('fence', (q) => solids.push({ P: [q.from, q.to], y0: q.y ?? 0, y1: (q.y ?? 0) + (q.h ?? 1) }));
  const piece = (/** @type {number[][]} */ C) => { const X = C.map((p) => p[0]), Y = C.map((p) => p[1]), Z = C.map((p) => p[2]), wide = Math.max(...X) - Math.min(...X), high = Math.max(...Y) - Math.min(...Y); if (high < 0.3 || (Math.min(...Z) > sp.lane * 1.8 && wide > 14)) return; solids.push({ P: C.map((p) => [p[0], p[2]]), y0: Math.min(...Y), y1: Math.max(...Y) }); };   // (ground explains nothing, and the end of a far wide piece is just what is looked for)
  spy('face', (p, eu, ev, U, V) => piece([[0, 0], [U, 0], [0, V], [U, V]].map(([a, b]) => [0, 1, 2].map((k) => p[k] + eu[k] * a + ev[k] * b)))); spy('slope', (q) => piece([q.a, q.b, q.c, q.d].filter(Boolean)));
  spy('sprite', (q) => { const paint = q.paint; q.paint = (/** @type {any} */ pb, /** @type {any[]} */ ...a) => { paint.call(q, pb, ...a); pics.push({ pb, x: q.x, z: q.z, w: q.w, h: q.h, y: q.y ?? 0 }); }; });
  def.paint({ space: sp, grade: lens.grade, seed, W, H, worldW: WORLD, worldH: H, ground: GROUND, x0: 0, x1: WORLD }, { kind, layout, seed, x0: 0, x1: WORLD });
  if (probe) sp.face([WORLD / sp.ppm / 2, 0, sp.lane * 3], [1, 0, 0], [0, 1, 0], 60, 40, { mat: 'concrete', n: [0, 0, -1], both: true });
  sp.bake(buf); sp.attach({ updateLayerRect() {} }, buf); return { sp, solids, pics };
}
const layer = () => ({ albedo: new Uint8Array(WORLD * H * 4), aux: new Uint8Array(WORLD * H * 4), mat: new Uint8Array(WORLD * H * 2), width: WORLD, height: H, name: 'space' });
const view = (/** @type {any} */ b, /** @type {number} */ cx) => { const p = new Uint8Array(W * H * 4); for (let y = 0; y < H; y++) p.set(b.albedo.subarray((y * WORLD + cx) * 4, (y * WORLD + cx + W) * 4), y * W * 4); return p; };

/** lines of a picture: between x - 1 and x the colour changes on every row, to the same side, for LONG rows. @returns {[number, number, number][]} x, first row, last row */
function lines(/** @type {Uint8Array} */ p) {
  const L = new Float32Array(W * H), found = /** @type {[number, number, number][]} */ ([]); for (let i = 0; i < W * H; i++) L[i] = 0.3 * p[i * 4] + 0.59 * p[i * 4 + 1] + 0.11 * p[i * 4 + 2];
  for (let x = 2; x < W - 2; x++) for (let y = 0, a = 0, miss = 0, side = 0; y <= H; y++) {
    const d = y < H ? L[y * W + x] - L[y * W + x - 1] : 0, on = Math.abs(d) > 1.5;
    if (on && side === 0) { side = 1; a = y; miss = 0; } else if (on) miss = Math.max(0, miss - 0.25); else if (side) { miss++; if (miss > 4 || y === H) { if (y - miss - a >= LONG) found.push([x, a, Math.round(y - miss)]); side = 0; } }
  }
  return found;
}
/** the longest piece of a column of a canvas that is painted */
const run = (/** @type {any} */ pb, /** @type {number} */ x) => { let best = 0, n = 0, first = -1, last = -1; for (let y = 0; y < pb.h; y++) { if (pb.aux[(y * pb.w + x) * 4]) { n++; if (first < 0) first = y; last = y; } else n = 0; if (n > best) best = n; } return { n: best, high: last - first + 1 }; };

const jobs = Object.keys(PLACES).filter((k) => PLACES[k].outdoor).flatMap((k) => { const l = PLACES[k].layouts ?? Object.keys(LAYOUTS[k] ?? {}); return (l.length ? l : [undefined]).filter((/** @type {any} */ q) => !PLACES[k].indoor?.includes(q)).map((/** @type {any} */ q) => [k, q]); })
  .filter(([k, l]) => !argv.length || argv.some((a) => a === k || a === `${k}/${l}`)).filter((_, i) => i % parts === part - 1);
const pending = /** @type {Promise<void>[]} */ ([]); let bad = 0, seen = 0; const told = new Set();
const say = (/** @type {string} */ key, /** @type {string} */ text, /** @type {() => void} */ draw = () => {}) => { if (told.has(key)) return; told.add(key); bad++; console.log(`SEAM ${text}`); draw(); };
for (const [kind, layout] of jobs) for (let s = 0; s < seeds; s++) {
  const seed = 5 + s * 101, name = `${kind}/${layout} seed ${seed}`, buf = layer(), stands = s === 0 ? ['eye', 'low', 'high'] : ['eye'], made = stands.map((q) => make(kind, layout, seed, q, buf));
  const show = (/** @type {number} */ i, /** @type {number} */ cx) => { made[i].sp.render({ updateLayerRect() {} }, { camX: cx, camY: 0, t: 1 }); return view(buf, cx); };
  // stale: eye at 60, each other stand somewhere else over it, eye at 60 again
  if (made.length > 1) { const a = show(0, 60); show(1, 267); const b = show(0, 60); let n = 0; for (let i = 0; i < a.length; i += 4) if (a[i] !== b[i] || a[i + 1] !== b[i + 1] || a[i + 2] !== b[i + 2]) n++; if (n) say(`stale${kind}${layout}`, `stale ${name}: ${Math.round((100 * n) / (W * H))} % of the picture is left from another stand of the camera`); }
  made.forEach(({ sp, solids, pics }, i) => {
    for (const q of pics) {
      const { pb } = q, px = sp.f / q.z; if (pb.h < 24 || pb.w < 16 || pb.whole) continue;
      const half = pb.w / px / 2, [v0, v1] = sp.span(q.z, 0);
      for (const side of [0, 1]) {
        const e = q.x + (side ? half : -half); if (e < v0 || e > v1) continue;                       // (never in a picture)
        const at = (/** @type {number} */ k) => run(pb, side ? pb.w - 1 - k : k), r = at(0), o = run(pb, side ? 0 : pb.w - 1); if (r.n < 24 || r.n < pb.h * 0.1) continue;
        // (a board, a log, a door ends there by itself: no higher further in, or both sides alike and long)
        const board = at(5).n - r.n < 2 || at(3).n < r.n || (Math.abs(r.high - o.high) <= pb.h * 0.2 && r.high > pb.h * 0.5);
        if (board) { if (list) console.log(`  ok  ${name} ${stands[i]}: a board at x ${q.x.toFixed(1)} z ${q.z.toFixed(1)}`); continue; }
        say(`cut${kind}${layout}${Math.round(q.z)}${side}`, `cut   ${name}: a painting ${pb.w} x ${pb.h} px at x ${q.x.toFixed(1)} z ${q.z.toFixed(1)} ends at the ${side ? 'right' : 'left'} edge of its canvas over ${r.n} px`, () => { if (out) snap(name + `_cut${side}`, pb.albedo, pb.w, pb.h, side ? pb.w - 1 : 0); });
      }
    }
    for (let c = 0; c < cams; c++) {
      const cx = Math.round(((WORLD - W) * (c + 0.5)) / cams), p = show(i, cx); seen++;
      for (const [x, y0, y1] of lines(p)) {
        // (row by row: what of the line lies on a solid or on a small painting; a seam is what is left)
        const row = (/** @type {number} */ X, /** @type {number} */ Y, /** @type {number} */ Z) => { const q = sp.project(X, Y, Math.max(Z, 0.35), cx, 0); return [q.x - cx, q.y]; }, known = new Uint8Array(H), mark = (/** @type {number} */ a, /** @type {number} */ b) => { for (let y = Math.max(0, Math.floor(a) - 2); y <= Math.min(H - 1, b + 2); y++) known[y] = 1; };
        for (const { P, y0: a, y1: b } of solids) { const X = P.map(([u, z]) => row(u, 0, z)[0]); if (x >= Math.min(...X) - 2 && x <= Math.max(...X) + 2) mark(Math.min(...P.map(([u, z]) => row(u, b, z)[1])), Math.max(...P.map(([u, z]) => row(u, a, z)[1]))); }
        for (const q of pics) if (q.pb.w <= W && x > row(q.x - q.w / 2, 0, q.z)[0] - 1 && x < row(q.x + q.w / 2, 0, q.z)[0] + 2) mark(row(q.x, q.y + q.h, q.z)[1], row(q.x, q.y, q.z)[1]);
        let left = 0, free = 0; for (let y = y0; y <= y1; y++) { free = known[y] ? 0 : free + 1; left = Math.max(left, free); } const why = left < LONG * 0.8;
        if (why) { if (list) console.log(`  ok  ${name} ${stands[i]} cam ${cx}: line at ${x}, rows ${y0} to ${y1}`); continue; }
        say(`edge${kind}${layout}${seed}${stands[i]}${Math.round((x + cx) / 6)}`, `edge  ${name} ${stands[i]} cam ${cx}: straight line at x ${x}, rows ${y0} to ${y1}`, () => { if (out) snap(`${name}_${stands[i]}_${cx}_${x}`, p, W, H, x); });
      }
    }
  });
}
async function png() { return (await import('../../pixelcore/scripts/lib/png.mjs')).encodePNG; }
/** a finding as a picture, its column marked at the top and the bottom @param {string} n */
function snap(n, /** @type {any} */ p, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ x) { const d = new Uint8Array(p); for (let i = 3; i < d.length; i += 4) d[i] = 255; for (const y of [0, 1, 2, h - 3, h - 2, h - 1]) d.set([255, 60, 60, 255], (y * w + x) * 4); pending.push(png().then((enc) => { fs.mkdirSync(out, { recursive: true }); fs.writeFileSync(path.join(out, `${n.replace(/[^\w]+/g, '_')}.png`), enc({ width: w, height: h, data: d })); })); }
await Promise.all(pending);
console.log(`seam_check: ${jobs.length} layouts, ${seen} pictures, ${bad ? `${bad} seams` : 'no seam'}`); process.exit(bad ? 1 : 0);
