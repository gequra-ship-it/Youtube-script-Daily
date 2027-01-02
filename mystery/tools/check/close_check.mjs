#!/usr/bin/env node
// @ts-check
// close_check: what a close picture (x2) and an insert (x2.5) show of an outdoor place. They are cut out of the same 480 x 270 dots, so a fault that is
// small in the wide picture fills them. Every layout is drawn as film (movers, air, lamps) at two places, and its middle looked at in both sizes.
//
//   node tools/check/close_check.mjs [kind | kind/layout ...] [--part 1/3] [--grade moonlit] [--weather fog] [--all] [--cones] [--out folder]
//
// Two things that make mush of it (exit 1 when one is found):
//   dots    share of the picture that is a checker of two tones close to each other: fog, haze or a cone of light mixed out of dots. Most .1 %
//           (a net or a grating is a checker of two tones far apart, and does not count)
//   faint   share of all borders that are only one small step of tone: shapes nobody can read. Most 35 %
// Without names: nature and water; --all: settlement and works too. Cones of lamps are left sharp (lights.scatter.seam 0) unless --cones asks for them as episode.js sets them.
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)), argv = process.argv.slice(2), opt = (/** @type {string} */ n, /** @type {any} */ d) => { const i = argv.indexOf(`--${n}`); return i < 0 ? d : argv.splice(i, 2)[1]; }, flag = (/** @type {string} */ n) => { const i = argv.indexOf(`--${n}`); return i >= 0 && Boolean(argv.splice(i, 1)); };
const [part, parts] = String(opt('part', '1/1')).split('/').map(Number), grade = opt('grade', 'moonlit'), weather = opt('weather', ''), out = opt('out', ''), one = opt('one', ''), all = flag('all'), cones = flag('cones'), DOTS = 0.1, FAINT = 0.35;
const { installDomShim } = await import('../../pixelcore/scripts/node-run.mjs'); installDomShim('?');

/** the two numbers of a piece of a picture @param {{ width: number, data: Uint8Array | Uint8ClampedArray }} im @returns {[number, number]} */
function look(im, /** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ w, /** @type {number} */ h) {
  const D = im.data, at = (/** @type {number} */ x, /** @type {number} */ y) => (y * im.width + x) * 4, gap = (/** @type {number} */ a, /** @type {number} */ b) => Math.abs(D[a] - D[b]) + Math.abs(D[a + 1] - D[b + 1]) + Math.abs(D[a + 2] - D[b + 2]);
  const on = new Uint8Array(w * h); let dots = 0, weak = 0, edges = 0;
  for (let y = y0; y < y0 + h - 1; y++) for (let x = x0; x < x0 + w - 1; x++) {
    const a = at(x, y), b = at(x + 1, y), c = at(x, y + 1), d = at(x + 1, y + 1), e = gap(a, b), f = gap(a, c);
    if (e > 0 && e < 46 && !gap(a, d) && !gap(b, c)) on[(y - y0) * w + x - x0] = 1; for (const k of [e, f]) if (k > 0) { edges++; if (k < 14) weak++; }
  }
  for (let i = w; i < on.length - w; i++) if (on[i] && on[i - 1] + on[i + 1] + on[i - w] + on[i + w] > 1) dots++; // (one alone is where two lines cross)
  return [(100 * dots) / (w * h), weak / Math.max(1, edges)];
}

if (one) {
  const { drawPage } = await import('../../pixelcore/scripts/preview.mjs'), [kind, layout] = one.split('/'), say = console.log; console.log = () => {};
  const pg = await drawPage(path.join(here, 'close_scene.js'), { params: `kind=${kind}&layout=${layout}&grade=${grade}${weather ? `&weather=${weather}` : ''}&cones=${cones ? 1 : 0}&duration=12&p0=1&pt=0,6`, timeout: 900 }), R = [];
  for (const [i, t] of [3, 9].entries()) {
    await pg.frame({ to: t * 60 }); const im = pg.view('final'); R.push(look(im, 120, 112, 240, 135), look(im, 144, 122, 192, 108));
    if (out) { fs.mkdirSync(out, { recursive: true }); fs.writeFileSync(path.join(out, `${kind}_${layout}_${i}.png`), (await import('../../pixelcore/scripts/lib/png.mjs')).encodePNG({ width: im.width, height: im.height, data: im.data })); }
  }
  say('=' + JSON.stringify([0, 1].map((k) => R.reduce((p, r) => p + r[k], 0) / R.length))); await pg.stop(); process.exit(0);
}

const jobs = /** @type {string[]} */ ([]); for (const f of all || argv.length ? ['settlement', 'works', 'nature', 'water'] : ['nature', 'water']) {
  const m = await import(`../../pixelcore/sets/places/${f}.js`); for (const [kind, d] of Object.entries(/** @type {Record<string, any>} */ (m.PLACES))) for (const l of d.layouts ?? Object.keys(m.LAYOUTS?.[kind] ?? { '': 1 })) { if (argv.length ? !argv.some((a) => a === kind || a === `${kind}/${l}`) : !d.outdoor || d.indoor?.includes(l)) continue; jobs.push(`${kind}/${l}`); }
}
let bad = 0, n = 0; for (const [i, j] of jobs.entries()) {
  if (i % parts !== part - 1) continue; n++;
  const r = spawnSync(process.execPath, [fileURLToPath(import.meta.url), '--one', j, '--grade', grade, ...(weather ? ['--weather', weather] : []), ...(out ? ['--out', out] : []), ...(cones ? ['--cones'] : [])], { encoding: 'utf8' }), m = /^=(.*)$/m.exec(r.stdout);
  if (!m) { bad++; console.log(`FAIL  ${j}: ${(r.stderr.match(/.*Error.*/) ?? ['did not draw'])[0].slice(0, 200)}`); continue; }
  const [dots, faint] = JSON.parse(m[1]), why = [dots > DOTS ? 'dots' : '', faint > FAINT ? 'faint' : ''].filter(Boolean); if (why.length) bad++;
  console.log(`${why.length ? 'BAD ' : 'ok  '}  ${j.padEnd(26)} dots ${dots.toFixed(2)} %  faint ${(faint * 100).toFixed(0)} %${why.length ? `  (${why.join(', ')})` : ''}`);
}
console.log(`close_check: ${n} layouts at two places, ${bad ? `${bad} that fall apart from near` : 'all read from near'}`); process.exit(bad ? 1 : 0);
