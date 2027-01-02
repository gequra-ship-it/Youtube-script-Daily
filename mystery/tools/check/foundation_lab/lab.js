// @ts-check
// The foundation lab: every kind of every library, seen through runEpisode as an episode sees it. Chapters are made from the dispatch
// tables, so a new kind is in the next lab by itself. film.json lists them: node tools/check/verify_foundation.mjs --write-lab
//
//   node tools/check/film_check.mjs tools/check/foundation_lab [--chapter N] --sheet ../../lab.png      on the CPU, every shot
//   node tools/check/contact_sheet.mjs tools/check/foundation_lab --out lab.jpg                          in Chrome, one frame a chapter

import { ACTORS, BIOMES, EFFECTS, EMOTES, INSERTS, OBJECTS, ROLES } from '../../../pixelcore/sets/episode.js';
import * as creatures from '../../../pixelcore/sets/creatures.js';
import * as vehicles from '../../../pixelcore/sets/vehicles.js';
import * as weather from '../../../pixelcore/sets/weather.js';
import * as people from '../../../pixelcore/sets/people.js';
import { KIT, RIGS } from '../../../pixelcore/sets/scene3d.js';

/** seconds a paragraph of the lab lasts */
export const BEAT = 9;
const WORLD = 1440;
const kindsOf = (/** @type {any} */ lib, /** @type {string} */ tail) => Object.entries(lib).filter(([n]) => n.endsWith(tail)).flatMap(([, t]) => Object.keys(/** @type {any} */ (t)));
/** parts of n @template T @param {T[]} a @param {number} n @returns {T[][]} */
const parts = (a, n) => Array.from({ length: Math.ceil(a.length / n) }, (_, i) => a.slice(i * n, i * n + n));
const wide = Object.keys(BIOMES), out = wide.filter((k) => BIOMES[k].outdoor), inn = wide.filter((k) => !BIOMES[k].outdoor);
/** two bare rigs: the stage of whatever is looked at, as long as the tables hold no place */
const STAGES = {
  lab_room: { rig: 'room', grade: 'clinical', paint: (/** @type {any} */ c) => RIGS.room(c.space, { doors: [2.2], windows: [6.6], add(/** @type {any} */ sp, /** @type {number} */ x, /** @type {number} */ i, /** @type {any} */ r) { KIT.bed(sp, { x: x + 4.9, z: r.zb - 1.3 }); KIT.desk(sp, { x: x + 3.4, z: r.zb - 0.6, w: 0.8 }); } }) },
  lab_street: { rig: 'street', grade: 'night', outdoor: true, paint: (/** @type {any} */ c) => { RIGS.street(c.space, { wet: 0.6 }); KIT.car(c.space, { x: 9, z: c.space.lane + 4, yaw: Math.PI, mat: 'red', on: true }); } },
};
const yard = out[0] ?? 'lab_street', room = inn[0] ?? 'lab_room';
/** x of thing i of n along the world, unevenly */
const along = (/** @type {number} */ i, /** @type {number} */ n) => Math.round(((i + 0.5) / n) * (WORLD - 240) + 120 + ((i * 37) % 23) - 11);

/** @type {{ id: string, paras: number, chapter: any }[]} */
export const LAB = [];
const add = (/** @type {string} */ id, /** @type {number} */ paras, /** @type {any} */ chapter) => LAB.push({ id, paras, chapter: { worldW: WORLD, minShots: 1, paras: [1, paras], ...chapter } });

const casts = Object.keys(ROLES);
wide.forEach((kind, i) => add(`biome_${kind}`, 5, {
  biome: { kind },
  people: [
    { id: 'hero', role: 'researcher', x: 330, path: [{ p: 2, x: 620 }] },
    { id: 'other', role: casts[(i * 5 + 1) % casts.length], x: 720, dir: -1, lookAt: 'hero' },
    { id: 'behind', role: casts[(i * 5 + 2) % casts.length], x: 560, depth: 4, path: [{ p: 1, x: 900 }] },
    { id: 'passer', role: casts[(i * 5 + 3) % casts.length], x: 180, depth: -2, path: [{ p: 1, x: 760 }] },
  ],
  rows: [
    { p: 1, type: 'truck', on: 'hero', at: 'left3' }, { p: 2, type: 'follow', who: 'hero' }, { p: 3, type: 'hand', on: 'hero', size: 'closeup', at: 'left3' },
    { p: 4, type: 'push', on: 'other' }, { p: 5, type: 'reveal', on: 'other', size: 'wide', at: 'right3' },
  ],
}));

// the four beats, with somebody and with a thing: the blow as a lunge and as a cut, then a tear, a whip and a thing that comes nearer by itself
[yard, room].forEach((kind, i) => add(`beats_${i + 1}`, 6, {
  biome: { kind },
  people: [{ id: 'hero', role: 'researcher', x: 380 }, { id: 'stalker', role: casts[(i * 7 + 4) % casts.length], x: 840, dir: -1 }, { id: 'behind', role: casts[3], x: 560, depth: 3 }],
  rows: [{ p: 1, type: 'follow', who: 'hero' }, { p: 2, f: 0.6, beat: 'startle', who: 'hero', threat: 'stalker', strength: 3 - i, appear: Boolean(i), gone: !i, physical: Boolean(i) }, { p: 4, beat: 'dread', who: 'hero', dur: 9, strength: 2 + (i ? 0 : 1) }, { p: 5, f: 0.3, beat: 'reveal', who: 'hero', threat: 'behind' }, { p: 6, beat: 'relief', who: 'hero' }], cover: ['hero', 'behind'],
}));
add('beats_3', 6, {
  biome: { kind: yard }, people: [{ id: 'hero', role: 'nurse', x: 300 }, { id: 'stalker', role: 'monk', x: 560, dir: -1 }, { id: 'far', role: 'farmer', x: 1100, dir: -1, depth: 3 }],
  rows: [{ p: 1, type: 'hold', on: 'hero', at: 'left3' }, { p: 1, f: 0.5, type: 'whip', on: 'far' }, { p: 2, f: 0.5, beat: 'startle', who: 'hero', threat: 'stalker', strength: 1, shape: 'tear' }, { p: 3, f: 0.6, beat: 'startle', who: 'hero', strength: 2, shape: 'black' }, { p: 4, f: 0.6, beat: 'dread', mode: 'rise', who: 'hero', threat: 'stalker', dur: 12 }, { p: 6, f: 0.3, beat: 'relief', who: 'hero', emote: 'breath' }], cover: ['hero', 'far'],
});
const signs = Object.keys(EMOTES);
parts(signs, 6).forEach((some, i) => add(`emotes_${i + 1}`, 2, {
  biome: { kind: room }, people: some.map((id, k) => ({ id: `who${k}`, role: casts[(k * 5 + i) % casts.length], x: 300 + k * 58, dir: k % 2 ? -1 : 1 })), emotes: some.flatMap((kind, k) => [{ who: `who${k}`, kind, p: 1, f: 0.25, dur: 6, ...(kind === 'picture' ? { items: ['eye', 'no', 'door'] } : {}) }, { who: `who${k}`, kind, p: 2, f: 0.02, dur: 8, ...(kind === 'picture' ? { items: ['lamp', 'stairs'], mood: 'danger' } : {}) }]),
  rows: [{ p: 1, type: 'hold', on: `who${some.length >> 1}`, keep: true, long: true }, { p: 2, type: 'hold', on: `who${some.length >> 1}`, at: 'center', size: 'medium', keep: true, long: true }],
}));

parts(casts, 8).forEach((cast, i) => add(`people_${i + 1}`, 3, {
  biome: { kind: room },
  people: cast.map((role, k) => ({ id: role, role, x: 200 + k * 52, dir: k % 2 ? -1 : 1, seed: 20 + k })),
  rows: [{ p: 1, type: 'hold', on: cast[Math.floor(cast.length / 2)] }, { p: 2, type: 'drift', on: cast[1], size: 'medium' }, { p: 3, type: 'hand', on: cast[0], size: 'closeup' }],
}));
const poses = /** @type {any} */ (people).POSES ?? ['stand'], still = poses.filter((/** @type {string} */ p) => p !== 'walk' && p !== 'climb');
parts(still, 7).forEach((some, i) => add(`poses_${i + 1}`, 2, {
  biome: { kind: room }, people: /** @type {string[]} */ (some).map((pose, k) => ({ id: pose, role: casts[(k * 3 + i) % casts.length], x: 210 + k * 76, pose, seed: 40 + k })),
  rows: [{ p: 1, type: 'hold', on: some[Math.floor(some.length / 2)] }, { p: 2, type: 'drift', on: some[1] ?? some[0], size: 'medium' }],
}));

const movers = (/** @type {string} */ name, /** @type {string[]} */ kinds, /** @type {number} */ n, /** @type {string} */ place) => parts(kinds.filter((k) => ACTORS[k]), n).forEach((some, i) => add(`${name}_${i + 1}`, some.length, {
  biome: { kind: place }, people: [{ id: 'hero', x: 80, depth: 0 }],
  actors: some.map((kind, k) => ({ id: kind, kind, x: along(k, some.length) })),
  rows: some.map((kind, k) => ({ p: k + 1, type: k % 2 ? 'hold' : 'drift', on: kind, at: k % 2 ? 'left3' : 'center', size: k % 2 ? 'full' : 'wide' })), cover: some,
}));
const beasts = kindsOf(creatures, '_ACTORS'), cars = kindsOf(vehicles, '_ACTORS');
movers('creatures', beasts, 4, yard); movers('vehicles', cars, 3, out[1] ?? yard); movers('actors', Object.keys(ACTORS).filter((k) => !beasts.includes(k) && !cars.includes(k)), 3, yard);

const sky = kindsOf(weather, '_EFFECTS'), things = Object.keys(EFFECTS);
parts(things, 6).forEach((some, i) => add(`effects_${i + 1}`, some.length, {
  biome: { kind: some.some((k) => sky.includes(k)) ? yard : room }, people: [{ id: 'hero', x: 420, lookAt: [560, 120] }],
  effects: some.map((kind, k) => ({ id: kind, kind, p: k + 1, ...(sky.includes(kind) ? {} : { x: 560 }) })),
  rows: some.map((kind, k) => ({ p: k + 1, type: k % 2 ? 'hold' : 'drift', x: 260, size: 'wide', dx: 12, keep: true })), cover: ['hero'],
}));
parts(Object.keys(INSERTS), 6).forEach((some, i) => add(`inserts_${i + 1}`, some.length, {
  biome: { kind: room }, people: [{ id: 'hero', x: 420 }], inserts: some.map((kind) => ({ id: kind, kind })), rows: some.map((kind, k) => ({ p: k + 1, type: 'insert', on: kind })),
}));
parts(Object.keys(OBJECTS), 9).forEach((some, i) => add(`objects_${i + 1}`, 3, {
  biome: { kind: i % 2 ? yard : room }, people: [{ id: 'hero', x: 420 }], objects: some.map((kind, k) => ({ id: kind, kind, x: along(k, some.length) })),
  rows: [0, 1, 2].map((k) => ({ p: k + 1, type: 'drift', x: k * 480, dx: 14 })), cover: some,
}));

export const EPISODE = { slug: 'foundation_lab', seed: 7114, lead: 'researcher', biomes: STAGES, chapters: Object.fromEntries(LAB.map((q, i) => [i + 1, q.chapter])) };
/** what film.json has to hold */
export const FILM = { engine: 'pixelcore', resolution: [480, 270], chapters: LAB.map((q, i) => ({ id: q.id, page: 'index.html', extra: `ch=${i + 1}`, paras: [1, q.paras], seconds: q.paras * BEAT })) };
