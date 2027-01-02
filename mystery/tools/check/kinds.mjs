#!/usr/bin/env node
// @ts-check
// Every name that may be written in a scene.js, as the sets have them now.
// usage: node tools/check/kinds.mjs                 how many of each
//        node tools/check/kinds.mjs <table> ...     places things closeups actors effects roles poses gestures acts held signs moods rows beats hits
//        node tools/check/kinds.mjs --find <word>   in all tables (door, water, phone ...)
import { installDomShim } from '../../pixelcore/scripts/node-run.mjs';

installDomShim('?');
const from = (/** @type {string} */ f) => import(`../../pixelcore/sets/${f}.js`);
const [E, B, O, I, P, S, M, D, N, H] = await Promise.all(['episode', 'biomes', 'objects', 'inserts', 'people', 'staging', 'emotes', 'director', 'places/moods', 'blows'].map(from));
const LAYOUTS = Object.assign({}, ...(await Promise.all(['settlement', 'works', 'nature', 'water', 'institution'].map((f) => from(`places/${f}`)))).map((q) => q.LAYOUTS ?? {}));
/** @type {Record<string, string[]>} */
const TABLES = {
  places: Object.keys(B.BIOMES).map((k) => { const l = LAYOUTS[k], n = Array.isArray(l) ? l : Object.keys(l ?? {}); return n.length ? `${k} (${n.join(' ')})` : k; }),
  things: Object.keys(O.OBJECTS), closeups: Object.keys(I.INSERTS), actors: Object.keys(E.ACTORS), effects: Object.keys(E.EFFECTS),
  roles: Object.keys(P.ROLES).map((k) => { const n = Object.keys(P.VARIANTS[k] ?? {}).length; return n ? `${k} (and :1${n > 1 ? ` to :${n}` : ""})` : k; }), poses: [...P.POSES], gestures: [...P.GESTURES], acts: Object.keys(S.ACTIONS), held: [...P.HELD], signs: Object.keys(M.EMOTES),
  moods: [...N.MOOD_NAMES], rows: [...D.SHOT_TYPES], beats: Object.keys(D.BEATS), hits: Object.keys(H.HITS),
};
const args = process.argv.slice(2), at = args.indexOf('--find');
if (at >= 0) {
  const word = (args[at + 1] ?? '').toLowerCase();
  for (const [name, all] of Object.entries(TABLES)) { const hit = all.filter((k) => k.toLowerCase().includes(word)); if (word && hit.length) console.log(`${name}: ${hit.join(', ')}`); }
} else if (!args.length) for (const [name, all] of Object.entries(TABLES)) console.log(`${name.padEnd(9)} ${all.length}`);
else for (const name of args) {
  if (!TABLES[name]) { console.error(`no table ${name}: ${Object.keys(TABLES).join(' ')}`); process.exit(1); }
  console.log(`${name} (${TABLES[name].length}): ${TABLES[name].join(', ')}`);
}
