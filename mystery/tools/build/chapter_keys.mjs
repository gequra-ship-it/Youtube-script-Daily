// @ts-check
// What each chapter of an episode is made from, so that render.py draws only the chapters that changed.
// usage: node tools/build/chapter_keys.mjs videos/<slug>/scene.js     prints {"1": "<sha1>", "2": ...}, or {} for a page that is not a plain runEpisode(...)
// A chapter depends on its own data, on slug, seed and whatever else is outside `chapters`. Code cannot be compared through what it closes over:
// a chapter that holds a function, or names a kind the episode brings itself (objects, effects, actors, biomes), depends on the whole file.

import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { registerHooks } from 'node:module';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const file = path.resolve(process.argv[2] ?? ''), g = /** @type {any} */ (globalThis), LIBS = ['biomes', 'objects', 'effects', 'actors'];
/** @type {any} */ let EP = null;
g.__keep = (/** @type {any} */ e) => { EP = e; };
g.location ??= { search: '' };
registerHooks({
  resolve: (name, from, next) => (/\/sets\/episode\.js$/.test(name) ? { url: 'data:text/javascript,export const runEpisode = async (e) => globalThis.__keep(e);', shortCircuit: true } : next(name, from)),
  load: (url, from, next) => next(url, url.endsWith('.js') ? { ...from, format: 'module' } : from),
});

/** the data as text, and whether code is in it @param {any} x @param {Set<string>} own */
function textOf(x, own) {
  let code = false;
  const text = JSON.stringify(x, (_, v) => {
    if (typeof v === 'function' || typeof v === 'string' && own.has(v)) code = true;
    if (typeof v === 'function') return String(v);
    if (v instanceof Map || v instanceof Set) return [...v];
    return typeof v === 'number' && !Number.isFinite(v) || typeof v === 'bigint' || v === undefined ? `<${String(v)}>` : v;
  });
  return { text, code };
}

/** @type {Record<string, string>} */ const out = {};
try { await import(pathToFileURL(file).href); } catch (e) { console.error(`chapter_keys: ${/** @type {Error} */ (e).message}`); }
if (EP?.chapters) {
  const { chapters, ...rest } = EP, own = new Set(LIBS.flatMap((k) => Object.keys(rest[k] ?? {}))), whole = fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
  const shared = textOf(Object.fromEntries(Object.entries(rest).filter(([k]) => !LIBS.includes(k))), own);
  for (const [n, c] of Object.entries(chapters)) {
    const mine = textOf(c, own);
    out[n] = createHash('sha1').update(JSON.stringify([n, shared.text, mine.text, shared.code || mine.code ? whole : ''])).digest('hex');
  }
}
console.log(JSON.stringify(out));
