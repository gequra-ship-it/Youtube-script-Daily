// @ts-check
// runEpisode(EPISODE): a whole episode from data. videos/<slug>/scene.js says what is where and what the camera looks at; everything
// else is looked up: places in BIOMES, things in OBJECTS and INSERTS, people in ROLES, whatever moves in the *_ACTORS and *_EFFECTS.
//
//   await runEpisode({ slug, seed, chapters: { 1: { air, grade, worldW, ground, biome: { kind }, objects, inserts, people, actors, effects, lights, marks, rows, cover } } });
//
// p        on anybody and anything: the paragraphs it is there for, n or [from, to]. People and actors come and go with a cut, never inside a shot.
// depth    metres away from the lane the hero walks in (0): behind him > 0, between him and the lens < 0. Size, pace, floor row and haze follow.
// lead     who it happened to: a role of ROLES, of the episode or of a chapter; null: nobody, the chapter is places, things, files, tapes. Needed as soon as
//          people are in it. The lead is the person with that role (or `lead: true`, or id 'lead'): he comes in, does things and goes (staging.js), the cover keeps
//          to the place he is in. The one who tells (Miya) is not the lead: rows with `pov: true`, or far off and seldom a person with role 'shadow'
// people   { id, role, x, dir, pose, gesture, lookAt (mark, person or [x, y]), hold, torch, on (an object with a seat), depth, p, path }
//          path: [{ p, f?, x?, speed?, cut?, pose?, dir?, gesture?, lookAt?, hold?, torch? }]   from then on; with x: walks there
// lights   records of addSetLight() (palette.js) with p, depth, on (a mark they hang at), group. { group, k, p }: sets the lamps of that group to k
// objects, effects of the episode: EPISODE.objects { name: paint(ctx, o) | { size, paint, draw, lights } }, EPISODE.effects { name: { make(ctx, opts) } },
//          EPISODE.biomes { name: a place like those of BIOMES }
//
// rows     director.js; { p, f, beat: 'startle' | 'dread' | 'reveal' | 'relief', who, threat, strength } is a small scene by itself
// emotes   [{ who, kind, p, f?, dur?, items?, mood? }] and `emote` in a path: a sign over somebody's head, EMOTES of emotes.js (the beats bring their own). The
//          body stands frozen under it, also in the middle of a walk. Only in pictures of small full figures (wide, full, medium)
// motif    EPISODE.motif: a mark that comes back three times, at the beginning, near the middle and at the end (film_check counts)
// portraits  EPISODE.portraits: true turns on size 'closeup' of people and faces in beats and cover (PORTRAITS below is the default)
// cues     [{ p, f?, kind, k?, dur?, ... }]: what is heard, beside what the plan finds by itself: planChapter().cues, all of it with times (see cuesOf)
//
// planChapter() works without a page: tools/check/film_check.mjs reads the same plan.

import { PixelBuf, Z, bakeOcclusion, createLife, createWind, createOffsetBatch, createOffsetFx } from '../engine/pixelcore.js';
import * as P from './palette.js';
import { makeSurfacePainter } from './props.js';
import { createSight, recordHoles } from './sight.js';
import { stagePerson } from './staging.js';
import { createMysteryFilm, evalShot, frameOf } from './film.js';
import { clockFromUrl, compileShots, createTrack, expandBeat, OPENING, windowOf } from './director.js';
import { EMOTES, EMOTE_RAMPS, REST } from './emotes.js';
import { createPerson, PEOPLE_RAMPS, ROLES } from './people.js';
import { drawShotCutFade } from './horror.js';
import * as peopleLib from './people.js';
import * as biomesLib from './biomes.js';
import * as objectsLib from './objects.js';
import * as insertsLib from './inserts.js';
import * as creaturesLib from './creatures.js';
import * as vehiclesLib from './vehicles.js';
import * as weatherLib from './weather.js';
import * as anomaliesLib from './anomalies.js';
import * as physicsLib from './physics.js';
import * as horrorLib from './horror.js';
import * as spaceLib from './scene3d.js';
/**
 * THE ONE SWITCH of large portraits (size 'closeup'). Off: a beat reacts with the small full figure and its sign, or with an insert (react: id); a row that
 * asks for a closeup of somebody gets the figure at size `close`. On again: here, or EPISODE.portraits, or ?portraits=1. What a portrait gets is
 * createPerson({ role, size: BIG, seed, row, held }) and update(dt, { expr, face, light, lookAt, gesture, pose, dir, ... }); a new one drops in there.
 */
export const PORTRAITS = false;

const W = 480, H = 270;
/** colours of the palette that closeups may hold exactly */
const HELD = 110;
/** the line of light on the edge of who is seen in a closeup: one tone, whatever they wear */
const EDGE = [0x9fb4cc, 0x9fb4cc, 0xb8cadb, 0xd4e0ea];
/** how tall a person of a closeup is drawn, the row their eyes are near, and the row of the floor they stand on. Shown at zoom 4, a dot is 16 px of a
 *  1080p picture: large clear clusters before a place out of focus (DEPTH.md 8) */
const BIG = 172, CLOSE_Y = 126, BIG_Y = CLOSE_Y - 6 + Math.round(BIG * 0.88);

// ---- the dispatch tables ------------------------------------------------------------------------------------------------
/** every export of these libraries whose name ends so, as one table @param {string} tail @param {any[]} libs */
function gather(tail, libs) {
  /** @type {Record<string, any>} */
  const out = {};
  for (const lib of libs) {
    for (const [name, table] of Object.entries(lib)) {
      if (!name.endsWith(tail) || !table || typeof table !== 'object') continue;
      for (const [kind, def] of Object.entries(table)) {
        if (out[kind] && out[kind] !== def) throw new Error(`two kinds are called "${kind}" (${name} has the second)`);
        out[kind] = def;
      }
    }
  }
  return out;
}
const MOVING = [peopleLib, creaturesLib, vehiclesLib, weatherLib, anomaliesLib, physicsLib, horrorLib];
export const ACTORS = gather('_ACTORS', MOVING), EFFECTS = gather('_EFFECTS', MOVING);
export const BIOMES = /** @type {any} */ (biomesLib).BIOMES ?? {}, OBJECTS = /** @type {any} */ (objectsLib).OBJECTS ?? {}, INSERTS = /** @type {any} */ (insertsLib).INSERTS ?? {};
export { EMOTES, ROLES };

/** @param {Record<string, any>} table @param {string} kind @param {string} what */
function look(table, kind, what) {
  const def = Object.hasOwn(table, kind) ? table[kind] : null;
  if (!def) throw new Error(`no ${what} "${kind}" (have: ${Object.keys(table).sort().join(' ') || 'none'})`);
  return typeof def === 'function' ? { paint: def } : def;
}
const num = (/** @type {any} */ v, /** @type {string} */ what) => { if (!Number.isFinite(v)) throw new Error(`${what}: a number, got ${v}`); return v; };
const keysOf = (/** @type {any} */ o, /** @type {string} */ what, /** @type {string} */ names) => {
  const ok = new Set(names.split(' '));
  for (const k of Object.keys(o)) if (!ok.has(k)) throw new Error(`${what}: no option "${k}" (have: ${names})`);
};

// ---- lanes ---------------------------------------------------------------------------------------------------------------
/**
 * @typedef {{ depth: number, p: number, scale: number, size: number, y: number, z: number, shift: (camX: number, camY: number) => [number, number] }} Lane
 *   p: how fast it scrolls against the hero's lane, and px of it per px of his · size: px a grown-up is tall there · y: its floor row ·
 *   shift: whole px its picture stands off its own px (chapter x * p) for a camera
 */
/** What a place without a space gets: a floor that runs to a horizon 62 px over the hero's. @param {number} ground @param {number} hero */
function plainLanes(ground, hero) {
  return (/** @type {number} */ depth) => {
    const p = 6 / Math.max(1.5, 6 + depth);
    return { scale: p, size: hero * p, y: ground - 62 + 62 * p, z: depth <= 0 ? Math.max(0.16, Z.ACTOR + depth * 0.05) : Math.min(0.56, Z.ACTOR + depth * 0.02) };
  };
}

/** What can be seen in the places of a chapter: one answer for all @param {any} q */
function surveys(q) {
  const all = q.places.map((/** @type {any} */ b) => survey(q, b)); if (all.some((/** @type {any} */ s) => !s)) return null; if (all.length === 1) return all[0];
  const at = (/** @type {number} */ x) => all[q.places.findIndex((/** @type {any} */ b) => x < b.opts.x1)] ?? all[all.length - 1];
  return { look: (/** @type {any} */ m, /** @type {any} */ c, /** @type {number} */ t) => at(c.camX + W / 2).look(m, c, t), shot: (/** @type {any} */ s, /** @type {any} */ marks) => at(s.x0 + W / 2).shot(s, marks),
    settle: (/** @type {any} */ marks, /** @type {any} */ say) => { for (const s of all) s.settle(marks, say); return marks; } };
}
/** A place once more, to look at only: no lamp falls on it, nothing of it is shown. @param {any} q @param {any} b */
function survey(q, b) {
  const { objects, opts, laneOf, marks, clock, air, folk, warn } = q, S3 = /** @type {any} */ (spaceLib), space = S3.createSpace(b.made ?? opts), holes = recordHoles(space), L = /** @type {any} */ ({}), { worldH, ground, grade } = opts, seed = space.seed, x1 = b.w, worldW = b.w;
  for (const n of ['sky', 'bg3', 'bg2', 'bg1', 'fore', 'space']) L[n] = new PixelBuf(16, 16);
  L.surface = new PixelBuf(x1, worldH);
  const ctx = { L, W, H, worldW: x1, worldH, ground, seed, grade, air, space, laneOf, clock, marks, stack: null, env: null, put: makeSurfacePainter(L.surface, seed), life: null, wind: null, renderer: null, layer: () => null, bake: { layers: L, keep() {} } };
  try {
    b.def.paint({ ...ctx, x0: b.own.x0, x1: b.own.x1 }, b.own);
    for (const o of objects) if (o.lane.depth && o.home === b) o.def.paint({ ...ctx, lane: o.lane }, { ...o.local });
  } catch (e) { warn(`no look at the place beforehand, its pictures are not checked: ${/** @type {any} */ (e).message}`); return null; }
  return createSight({ space, surface: L.surface, holes, W, H, x0: b.x0, playW: b.w, folk });
}

// ---- the plan: no pixels ---------------------------------------------------------------------------------------------------
const FACE = { stand: 0.88, walk: 0.88, run: 0.86, sit: 0.66, drive: 0.66, row: 0.6, kneel: 0.62, crouch: 0.58, work: 0.8, write: 0.8, sleep: 0.14, lie: 0.14, climb: 0.9 };
const CHAPTER = 'title lead air grade env wind hero paras duration worldW worldH ground biome biomes objects inserts people actors effects lights marks rows stage sight cover emotes cues wet occlusion ramps minShots';
const STATE = ['pose', 'dir', 'gesture', 'lookAt', 'hold', 'torch', 'aimAt', 'seatY', 'rungY', 'bed', 'torchOff', 'dark', 'expr', 'face', 'light', 'act'];

/** the paragraphs a chapter speaks of, when nobody says which it has @param {any} C */
function paragraphsIn(C) {
  const all = /** @type {number[]} */ ([]), add = (/** @type {any} */ p) => { for (const v of Array.isArray(p) ? p : [p]) if (Number.isFinite(v)) all.push(Math.floor(v)); };
  for (const r of C.rows ?? []) { add(r.p); add(r.to); }
  for (const k of ['people', 'actors', 'effects', 'lights', 'objects']) for (const q of C[k] ?? []) { add(q.p); for (const s of q.path ?? []) add(s.p); }
  return all.length ? [Math.min(...all), Math.max(...all)] : [1, 1];
}

/**
 * The blows fall where the voice has left a hole for them: &hits=<p>:<second of the chapter>,… (beat_times in tools/soundscape.py), in the order of the startle and
 * reveal rows of that paragraph. @param {any[]} rows @param {string} text @param {any} clock @param {(m: string) => void} warn
 */
export function atHits(rows, text, clock, warn) {
  const hits = text.split(',').filter(Boolean).map((v) => { const [p, t] = v.split(':').map(Number); if (!Number.isFinite(p) || !Number.isFinite(t)) throw new Error(`hits: "${v}" is no <paragraph>:<second>`); return { p, t }; });
  const out = [...rows], order = rows.map((r, i) => ({ r, i })).filter(({ r }) => r.beat === 'startle' || r.beat === 'reveal').sort((a, b) => a.r.p + (a.r.f ?? 0) - b.r.p - (b.r.f ?? 0));
  for (const h of hits) {
    const at = order.findIndex(({ r }) => Math.floor(r.p) === h.p); if (at < 0) { warn(`hits: paragraph ${h.p} has no startle or reveal here: ${h.t} s`); continue; }
    const { r, i } = order.splice(at, 1)[0], t = Math.max(0, Math.min(clock.duration, h.t)), p = clock.of(t), a = clock.at(p), b = clock.at(p + 1); out[i] = { ...r, p, f: b > a ? (t - a) / (b - a) : 0 };
  }
  return out;
}
/**
 * Everything about a chapter that is known before a pixel is drawn.
 * @param {any} EP @param {number} ch @param {{ query?: URLSearchParams, duration?: number, warn?: (m: string) => void }} [o]
 */
export function planChapter(EP, ch, o = {}) {
  let C = EP.chapters[ch];
  if (!C) throw new Error(`episode "${EP.slug}": no chapter ${ch} (have: ${Object.keys(EP.chapters).join(' ')})`);
  keysOf(C, `chapter ${ch}`, CHAPTER);
  const warn = o.warn ?? ((m) => console.warn(`[episode] ${m}`)), query = o.query ?? new URLSearchParams(), duration = o.duration ?? C.duration ?? 24;
  const [first, last] = C.paras ?? paragraphsIn(C), clock = clockFromUrl(query, duration, first, last);
  if (query.get('hits')) C = { ...C, rows: atHits(C.rows ?? [], /** @type {string} */ (query.get('hits')), clock, warn) };
  const playW = num(C.worldW ?? 1440, 'worldW'), worldH = num(C.worldH ?? H, 'worldH'), ground = num(C.ground ?? 216, 'ground'), seed = ((EP.seed ?? 7114) + ch * 101) >>> 0;
  if (playW < W || worldH < H) throw new Error(`chapter ${ch}: a world is at least ${W} x ${H}, got ${playW} x ${worldH}`);
  const biomesOf = { ...BIOMES, ...(EP.biomes ?? {}) }, objectsOf = { ...OBJECTS, ...(EP.objects ?? {}) }, effectsOf = { ...EFFECTS, ...(EP.effects ?? {}) }, actorsOf = { ...ACTORS, ...(EP.actors ?? {}) };

  // places
  const places = (C.biomes ?? [C.biome ?? { kind: Object.keys(biomesOf)[0] }]).map((/** @type {any} */ b, /** @type {number} */ i, /** @type {any[]} */ all) => {
    const def = look(biomesOf, b.kind, 'biome');
    return { def, opts: { x0: Math.round((i * playW) / all.length), x1: Math.round(((i + 1) * playW) / all.length), ground, seed: seed + i * 17, ...b } };
  });
  const grade = C.grade ?? places[0].def.grade ?? (places[0].def.outdoor ? 'night' : 'archive'), mood = P.gradeOf(grade), air = C.air ?? places[0].def.air ?? mood.air;
  const S3 = /** @type {any} */ (spaceLib), inserts = (C.inserts ?? []).map((/** @type {any} */ q, /** @type {number} */ i) => ({ ...q, id: q.id ?? `insert${i + 1}`, def: look(INSERTS, q.kind, 'insert'), x0: playW + W * i, seed: q.seed ?? seed + 311 * (i + 1) }));
  const portraits = query.has('portraits') ? query.get('portraits') !== '0' : EP.portraits ?? PORTRAITS, stageX = playW + W * inserts.length, closeups = Boolean(portraits && (C.people ?? []).length && stageX + W <= 8192), worldW = stageX + (closeups ? W : 0);
  if (worldW > 8192) throw new Error(`chapter ${ch}: ${worldW} px with its ${inserts.length} inserts; a layer holds 8192: fewer inserts or a smaller world`);
  const rig = places[0].opts.rig ?? places[0].def.rig ?? (places[0].def.outdoor ? 'openLand' : 'room');
  const eye = { ...(places[0].def.camera ?? {}), ...(places[0].opts.camera ?? {}) }, hero = C.hero ?? eye.hero ?? S3.VIEWS?.[rig]?.hero ?? 62;
  const space = S3.createSpace ? S3.createSpace({ rig, worldW: playW, worldH, ground, grade, seed, ...eye, hero }) : null;

  // Several places in one chapter: each fills a space of its own, as wide as its part of the chapter, seen through the lens of the first; what it knows of itself
  // (opts, marks, movers, things behind the lane) is in px from its own left end. `space` is then only the lens, and holds the lamps of all
  places.forEach((/** @type {any} */ b, /** @type {number} */ i) => {
    b.i = i; b.x0 = b.opts.x0; b.w = b.opts.x1 - b.opts.x0;
    if (places.length === 1 || !space) { b.space = space; b.x0 = 0; b.w = playW; b.own = b.opts; return; }
    if (b.w < W) throw new Error(`chapter ${ch}: the place ${b.opts.kind} is ${b.w} px wide, a picture ${W}`);
    const { f, horizon, hero: _h, ...cam } = { ...(b.def.camera ?? {}), ...(b.opts.camera ?? {}) };
    b.own = { ...b.opts, x0: 0, x1: b.w }; b.made = { rig: b.opts.rig ?? b.def.rig ?? (b.def.outdoor ? 'openLand' : 'room'), worldW: b.w, worldH, ground, grade, seed: seed + i * 17, ...cam, f: space.f, horizon: space.horizon / H, hero }; b.space = S3.createSpace(b.made);
  });
  const placeAt = (/** @type {number} */ x) => places.find((/** @type {any} */ b) => x >= b.opts.x0 && x < b.opts.x1) ?? (x < places[0].opts.x0 ? places[0] : places[places.length - 1]);
  if (places.length > 1 && space) space.level = (/** @type {string} */ g, /** @type {number} */ k) => { for (const b of places) b.space.level(g, k); };

  // lanes
  const plain = plainLanes(ground, hero);
  /** @type {Map<number, Lane>} */
  const lanes = new Map();
  const laneOf = (/** @type {number} */ depth = 0) => {
    num(depth, 'depth');
    let l = lanes.get(depth);
    if (l) return l;
    if (!depth) l = { depth: 0, p: 1, scale: 1, size: hero, y: ground, z: Z.ACTOR, shift: () => [0, 0] };
    else if (space) {
      const far = space.lane + depth, q = space.laneAt(far), x0 = space.X(0), p = q.parallax;
      l = { depth, p, scale: q.scale, size: q.size, y: Math.round(q.y), z: q.z, shift: (cx, cy) => { const s = space.project(x0, 0, far, cx, cy); return [Math.round(s.x), Math.round(s.y) - Math.round(q.y)]; } };
    } else {
      const q = plain(depth), p = q.scale;
      l = { depth, p, ...q, y: Math.round(q.y), shift: (cx) => [Math.round((cx + W / 2) * (1 - p)), 0] };
    }
    lanes.set(depth, l);
    return l;
  };

  // who and what, each a mark
  /** @type {Record<string, any>} */
  const marks = {};
  const mark = (/** @type {string} */ id, /** @type {any} */ m) => { if (marks[id] && marks[id].place0 === undefined) throw new Error(`chapter ${ch}: two things are called "${id}"`); marks[id] = m; };
  for (const [id, m] of Object.entries(C.marks ?? {})) {
    const q = Array.isArray(m) ? { x: m[0], y: m[1], depth: m[2] ?? 0 } : m, l = laneOf(q.depth ?? 0);
    mark(id, { x: num(q.x, `mark ${id}`), y: num(q.y ?? l.y - l.size / 2, `mark ${id}`), par: l.p, depth: q.depth ?? 0, closeup: null });
  }
  // what a place knows of itself: marks(opts) -> { door: [x, y, depth?] }, px of the chapter. A way in or out is a picture with nobody in it (VISUAL.md C6)
  for (const b of places) for (const [id0, m] of Object.entries(b.def.marks?.({ ...b.own, space: b.space, ground, worldW: b.w, laneOf }) ?? {})) { let id = id0; for (let i = 2; marks[id] && marks[id].place0 !== undefined; i++) id = `${id0.replace(/\d+$/, '')}${i}`; if (marks[id]) continue; const l = laneOf(m[2] ?? 0); marks[id] = { place0: b.i, found: true, x: b.x0 + num(m[0], `mark ${id}`), y: num(m[1], `mark ${id}`), par: l.p, depth: m[2] ?? 0, closeup: null, empty: true }; }
  const named = /** @type {Record<string, number>} */ ({}), idOf = (/** @type {any} */ q, /** @type {string} */ name) => { if (q.id) return q.id; named[name] = (named[name] ?? 0) + 1; const id = named[name] === 1 ? name : `${name}${named[name]}`; return marks[id] && marks[id].place0 === undefined ? `${id}_` : id; };      // (what the chapter names comes before what the place names)
  const objects = (C.objects ?? []).map((/** @type {any} */ q, /** @type {number} */ i) => {
    const def = look(objectsOf, q.kind, 'object'), l = laneOf(q.depth ?? 0), id = idOf(q, q.kind), size = def.size ?? [40, 40];
    const at = { seed: seed + 29 * (i + 1), ...q, id, x: num(q.x, `object ${id}: x`), y: num(q.y ?? l.y, `object ${id}: y`), lane: l }, m = def.mark?.(at, l) ?? [at.x, at.y - (size[1] * l.scale) / 2];
    mark(id, { x: m[0], y: m[1], w: (q.w ?? size[0]) * l.scale, h: (q.h ?? size[1]) * l.scale, par: l.p, depth: l.depth, window: q.p === undefined ? null : windowOf(q.p, clock), closeup: null });
    // (local: the same thing in px of its own place; off: how far its lane px are to the right of them)
    const home = placeAt(at.x), local = home.x0 ? { ...at, x: at.x - home.x0 } : at;
    return { def, o: at, local, home, off: Math.round(home.x0 * l.p), lane: l, id };
  });
  for (const q of inserts) {
    const m = q.def.mark?.({ ...q, x: q.x0 }) ?? [q.x0 + W / 2, H / 2];
    mark(q.id, { x: m[0], y: m[1], bay: { id: q.id, x0: q.x0, kind: q.kind === 'closeup' ? 'insert' : q.kind } });
  }
  /** @type {Record<string, ReturnType<typeof createTrack>>} */
  const tracks = {};
  const wayOf = (/** @type {any} */ q, /** @type {Lane} */ l, /** @type {string} */ id) => createTrack({ x: num(q.x, `${id}: x`) * l.p, dir: q.dir ?? 1, speed: (q.speed ?? 24) * l.p,
    path: (q.path ?? []).filter((/** @type {any} */ s) => s.x !== undefined).map((/** @type {any} */ s) => ({ ...s, x: s.x * l.p, speed: s.speed === undefined ? undefined : s.speed * l.p })) }, clock);
  // Who carries the chapter: the film names a role (lead: 'fisherman'); a chapter may name another, or nobody (null). There is no default figure, and the "I" of
  // the one who tells puts nobody on the screen (CONTRACT.md, addendum 2)
  const leadRole = C.lead !== undefined ? C.lead || null : EP.lead !== undefined ? EP.lead || null : undefined, cast = C.people ?? [];
  if (leadRole) look(/** @type {any} */ (ROLES), leadRole, 'role');
  const leadAt = leadRole === null ? -1 : [(/** @type {any} */ q) => q.lead === true, (/** @type {any} */ q) => q.id === 'lead', (/** @type {any} */ q) => Boolean(leadRole) && (q.role ?? leadRole) === leadRole].map((f) => cast.findIndex((/** @type {any} */ q) => q.role !== 'shadow' && f(q))).find((n) => n >= 0) ?? -1;
  const people = cast.map((/** @type {any} */ q, /** @type {number} */ i) => {
    if (!q.role && !leadRole) throw new Error(`chapter ${ch}: ${q.id ?? `person ${i + 1}`} has no role, and no lead is named (lead: '<role>' of the episode or the chapter, or role: of the person)`);
    // ('shadow': somebody one is never sure to have seen. Black, without a face; stands where he is put)
    if (q.role === 'shadow') q = { silhouette: true, stage: false, ...q, role: /** @type {any} */ (ROLES).shadow ? 'shadow' : 'figure', shadow: true };
    const id = q.id ?? (i === leadAt ? 'lead' : `person${i + 1}`), seat = q.on ? objects.find((/** @type {any} */ b) => b.id === q.on) : null, l = laneOf(q.depth ?? seat?.o.depth ?? 0), role = q.role ?? leadRole, rec = { ...q };
    look(/** @type {any} */ (ROLES), role, 'role');
    if (q.on) {                                                                            // on a chair, at a desk, in a bed
      const o = seat;
      if (!o) throw new Error(`${id}: on "${q.on}", and there is no such object`);
      // (seat and lie are px of somebody of 62; seatCm is in cm, where the place says how many px a metre is)
      const grown = o.lane.size / 62, cm = o.def.seatCm && space ? (space.ppm * o.lane.scale) / 100 : 0, s = cm ? [o.def.seatCm[0] * cm, -Math.abs(o.def.seatCm[1]) * cm] : (o.def.seat ?? [0, null]).map((/** @type {any} */ v) => (v === null || v === undefined ? null : v * grown));
      rec.x ??= Math.round(o.o.x + (s[0] * (o.o.dir ?? 1)) / o.lane.p);
      if (['lie', 'sleep'].includes(q.pose) && o.def.lie) rec.dy ??= -Math.round(o.def.lie * grown); else if (s[1] !== null) rec.seatY ??= Math.round(o.o.y + s[1]);
    }
    const track = wayOf(rec, l, id), window = q.p === undefined ? null : windowOf(q.p, clock);
    const cues = (q.path ?? []).map((/** @type {any} */ s) => ({ t: clock.at(s.p, s.f ?? 0), set: Object.fromEntries(STATE.filter((k) => s[k] !== undefined).map((k) => [k, s[k]])) })).filter((/** @type {any} */ s) => Object.keys(s.set).length).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t - b.t);
    if (!l.depth) tracks[id] = track;
    mark(id, { x: track.at(0).x / l.p, y: l.y - l.size * 0.9 * (FACE[/** @type {'stand'} */ (q.pose ?? 'stand')] ?? 0.88), par: l.p, depth: l.depth, person: true, shadow: Boolean(q.shadow), window, closeup: closeups ? `${id}:closeup` : null, face: closeups && i < 2 && !['sleep', 'lie'].includes(q.pose), at: (/** @type {number} */ t) => ({ x: track.at(t).x / l.p }) });
    if (closeups) marks[`${id}:closeup`] = { x: stageX + W / 2, y: BIG_Y - Math.round(BIG * 0.86), faces: (/** @type {number} */ t) => track.at(t).dir, bay: { id: `${id}:closeup`, x0: stageX, kind: 'closeup', who: id } };
    return { id, role, rec, lane: l, track, cues, window, seed: q.seed ?? seed + 7 * (i + 1) };
  });
  const moving = (/** @type {any[]} */ list, /** @type {any} */ table, /** @type {string} */ what) => list.map((/** @type {any} */ q, /** @type {number} */ i) => {
    const def = look(table, q.kind, what), id = idOf(q, q.kind), on = q.on ? marks[q.on] : null;
    if (q.on && !on) throw new Error(`${what} ${id}: on "${q.on}", and there is no such mark`);
    const depth = q.depth ?? on?.depth ?? 0, l = laneOf(depth), [t0, t1] = windowOf(q.p, clock), x = q.x ?? on?.x ?? playW / 2;
    const track = q.path ? wayOf({ ...q, x }, laneOf(0), id) : null, y = q.y ?? (q.on ? on.y : ground), high = def.high ?? q.h ?? 24;
    // (chapter px and metres: each kind stands itself in its lane, physics.js laneOf)
    const opts = { seed: seed + 53 * (i + 1) + (what === 'effect' ? 977 : 0), ...q, id, x, y, ground, t0, t1: Math.min(t1, duration), track: track ? track.at : null };
    for (const k of ['p', 'path', 'on']) delete opts[k];
    if (q.x === undefined && !q.on) delete opts.x; if (q.y === undefined && !q.on) delete opts.y; if (depth) opts.depth = depth; if (q.p === undefined) { delete opts.t0; delete opts.t1; }
    const m = { x, y: depth ? l.y - (ground - y + (high * (q.scale ?? 1)) / 2) * l.scale : y - (high * (q.scale ?? 1)) / 2, par: l.p, depth, window: q.p === undefined ? null : [t0, t1], closeup: null, at: track };
    if (m.at) m.at = (/** @type {number} */ t) => ({ x: track.at(t).x }); else delete m.at;
    Object.assign(m, { w: (def.wide ?? q.w ?? high * 0.7) * (q.scale ?? 1) * l.scale, h: high * (q.scale ?? 1) * l.scale });
    if (q.id || what === 'actor') mark(id, m);
    return { id, def, opts, lane: l, window: q.p === undefined ? null : [t0, t1], mark: m, whole: q.x === undefined && !q.on && !q.path };
  });
  // (who stands where: a box for the eye of the camera)
  const sizeOf = (/** @type {any} */ c) => { const p = c.rec.pose ?? 'stand', low = ['sit', 'drive', 'row', 'kneel', 'crouch'].includes(p), flat = ['sleep', 'lie'].includes(p); return { w: c.lane.size * (flat ? 0.9 : 0.34), h: c.lane.size * (flat ? 0.25 : low ? 0.75 : 1) }; };
  for (const c of people) { const m = marks[c.id], b = sizeOf(c); Object.assign(m, b, { id: c.id, met: !c.lane.depth && !c.rec.silhouette && (c.rec.size ?? 1) >= 0.5, up: Math.max(0.5, 1 - (c.lane.y + (c.rec.dy ?? 0) - m.y) / b.h) }); }
  const actors = moving(C.actors ?? [], actorsOf, 'actor'), effects = moving(C.effects ?? [], effectsOf, 'effect');

  const who = (/** @type {string} */ id, /** @type {string} */ what) => { if (!people.some((/** @type {any} */ c) => c.id === id)) throw new Error(`chapter ${ch}: ${what} over "${id}", and there is no such person`); return id; };
  /** signs the chapter asks for itself. Whoever walks stands still for them */
  const own = [...(C.emotes ?? []).map((/** @type {any} */ q) => ({ ...q, t0: clock.at(q.p, q.f ?? 0) })), ...(C.people ?? []).flatMap((/** @type {any} */ q, /** @type {number} */ i) => (q.path ?? []).filter((/** @type {any} */ s) => s.emote).map((/** @type {any} */ s) => ({ who: people[i].id, kind: s.emote, t0: clock.at(s.p, s.f ?? 0) })))]
    .map((q) => { const def = look(EMOTES, q.kind, 'emote'); return { who: who(q.who, 'an emote'), kind: q.kind, t0: q.t0, t1: Math.min(duration, q.t0 + (q.dur ?? def.dur)), ...(q.items ? { items: q.items } : {}), ...(q.mood ? { mood: q.mood } : {}) }; }).sort((a, b) => a.t0 - b.t0);
  const stop = (/** @type {any} */ q) => { if (!EMOTES[q.kind].free) people.find((/** @type {any} */ c) => c.id === q.who)?.track.pause(q.t0, q.t1 + REST / 24); };
  // what can be seen from where: the place is built once more, without light, to look at; it finds the doors and windows of the place as well
  const folk = (/** @type {number} */ t) => people.filter((/** @type {any} */ c) => !c.window || (t >= c.window[0] && t < c.window[1])).map((/** @type {any} */ c) => ({ id: c.id, x: c.track.at(t).x / c.lane.p, y: c.lane.y + (c.rec.dy ?? 0), ...sizeOf(c), depth: c.lane.depth, par: c.lane.p }));
  const sight = space && C.sight !== false ? surveys({ places, objects, opts: { rig, worldW: playW, worldH, ground, grade, seed, ...eye, hero }, laneOf, marks, clock, air, folk, warn }) : null;
  sight?.settle(marks, (/** @type {string} */ m) => warn(`chapter ${ch}: ${m}`));
  // somebody far off who stands behind a bed or a pillar takes a step aside, as far as he may
  if (sight) for (const c of people) {
    if (c.lane.depth <= 0.3 || (c.rec.path ?? []).some((/** @type {any} */ s) => s.x !== undefined) || c.rec.on || c.rec.hide) continue;
    const m = marks[c.id], x0 = c.track.at(0).x / c.lane.p, b = placeAt(x0), open = (/** @type {number} */ x) => { const camX = Math.max(b.opts.x0, Math.min(b.opts.x1 - W, Math.round(x - W / 2))); return Math.min(...[0, -90, 90].map((d) => sight.look({ ...m, at: null, x }, { camX: Math.max(b.opts.x0, Math.min(b.opts.x1 - W, camX + d)), camY: 0, zoom: 1, focusX: 0.5, focusY: 0.5 }, 0).seen)); };
    let best = { x: x0, q: open(x0) }; if (best.q >= 0.8) continue;
    for (let d = 12; d <= 120 && best.q < 0.85; d += 12) for (const s of [-1, 1]) { const x = x0 + s * d, q = x > b.opts.x0 + 40 && x < b.opts.x1 - 40 ? open(x) : 0; if (q > best.q + 0.08) best = { x, q }; }
    if (best.x !== x0) { c.track.go(-0.5, best.x * c.lane.p, 0); m.x = best.x; warn(`${c.id}: hidden at x ${Math.round(x0)}, stands at ${Math.round(best.x)} (hide: true leaves him there)`); } else if (best.q < 0.5) warn(`${c.id}: hidden at x ${Math.round(x0)}: nothing within 120 px is free`);
  }
  // what people do between the moments the script names
  const beatTimes = /** @type {any[]} */ ([]);
  for (const r of C.rows ?? []) {
    if (r.beat) { const b = expandBeat(r, clock, marks), all = b.parts; if (all.length) beatTimes.push({ t0: all[0].t0 - 0.6, t1: all[all.length - 1].t1 + 1.6, beat: r.beat }); else if (b.tail) beatTimes.push({ t0: b.tail.t0 - 0.4, t1: b.tail.t0 + 4.5, beat: r.beat }); } else if (r.type === 'follow') beatTimes.push({ t0: clock.at(r.p, r.f ?? 0) - 0.4, t1: clock.at(Math.floor(r.p) + 1), who: r.who ?? r.on });
  }
  const staged = C.stage === false ? [] : people.map((/** @type {any} */ c, /** @type {number} */ i) => {
    if (c.lane.depth && !(c.rec.path ?? []).some((/** @type {any} */ s) => s.act)) return { acts: [], moments: [] };
    const ref = wayOf(c.rec, c.lane, c.id), busy = [...beatTimes.filter((q) => !q.who || q.who === c.id).map((q) => [q.t0, q.t1]), ...own.filter((q) => q.who === c.id).map((q) => [q.t0 - 0.5, q.t1 + 0.6]), ...(c.window ? [[-1, c.window[0]], [c.window[1], duration + 1]] : [])];
    return stagePerson({ id: c.id, rec: { ...c.rec, ...(c.lane.depth ? { stage: false } : {}) }, track: c.track, home: ref.at, main: i === leadAt, size: hero }, { marks, clock, duration, playW, bounds: (x) => { const b = placeAt(x); return [b.opts.x0, b.opts.x1]; }, ground, seed: seed + 41 * i, busy, tense: (t) => beatTimes.some((q) => ['startle', 'dread'].includes(q.beat) && t > q.t0 - 22 && t < q.t0), warn });
  });
  const moments = staged.flatMap((/** @type {any} */ q) => q.moments).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t0 - b.t0);
  own.forEach(stop);
  const shots = compileShots(C.rows ?? [], { main: leadAt >= 0 && !people[leadAt].lane.depth ? people[leadAt].id : undefined, sight, moments, marks, clock, cover: C.cover, tracks, W, H, playW, worldH, seed, warn, signs: own, opening: ch === Math.min(...Object.keys(EP.chapters).map(Number)) ? OPENING.seconds : 0, places: places.map((/** @type {any} */ b) => ({ x0: b.opts.x0, x1: b.opts.x1 })) });
  /** two places never see each other */
  const inPlace = (/** @type {any} */ q, /** @type {number} */ mid) => { const m = marks[q.id] ?? q.mark, s = shots.find((/** @type {any} */ v) => mid < v.t1) ?? shots[shots.length - 1]; return !m || m.bay || q.whole || s.bay || s.place === placeAt(m.at ? m.at(mid).x : m.x).i; };
  /** hidden for a while: a threat that only the blow shows @type {any[]} */
  const gates = shots.gates;
  /** is somebody or something there in this shot? One answer for the whole of it: nobody comes or goes before our eyes @param {{ id: string, window: number[] | null }} q @param {number} mid the middle of the shot */
  const present = (q, mid) => (places.length < 2 || inPlace(q, mid)) && (!q.window || (mid >= q.window[0] && mid < q.window[1])) && !gates.some((g) => g.id === q.id && mid >= g.t0 && mid < g.t1);
  for (const q of shots.emotes) { look(EMOTES, q.kind, 'emote'); who(q.who, 'an emote'); if (!shots.some((/** @type {any} */ s) => s.type === 'follow' && s.who === q.who && s.t0 < q.t1 && s.t1 > q.t0)) stop(q); }
  const emotes = [...shots.emotes, ...own].sort((a, b) => a.t0 - b.t0);
  for (const a of shots.acts) if (a.set.dir === 'toward') {
    const far = marks[a.set.lookAt], c = people.find((/** @type {any} */ q) => q.id === a.who);
    a.set.dir = far && c ? Math.sign((far.at ? far.at(a.t0).x : far.x) - c.track.at(a.t0).x / c.lane.p) || 1 : 1;
  }
  // somebody who comes nearer by px, with stops, while the camera stands: where to, and how far before they touch
  for (const a of shots.acts) if (a.creep) { const m = marks[a.who], far = marks[a.creep.toward], gap = (far.at ? far.at(a.t0).x : far.x) - (m.at ? m.at(a.t0).x : m.x); a.creep = { ...a.creep, dir: Math.sign(gap) || 1, most: Math.max(0, Math.round(Math.abs(gap) - hero * 0.5)) }; }
  for (const s of shots) if (s.bay && !inserts.some((/** @type {any} */ q) => q.id === s.bay)) s.closeup = marks[s.bay].bay.who;
  shots.acts.unshift(...staged.flatMap((/** @type {any} */ q) => q.acts));
  const plan = { lead: leadAt >= 0 ? people[leadAt].id : null, leadNamed: leadRole !== undefined || leadAt >= 0, placeAt, sight, moments, EP, C, ch, clock, duration, seed, W, H, playW, worldW, worldH, ground, hero, grade, mood, air, places, rig, space, laneOf, marks, objects, inserts, stageX, closeups, people, actors, effects, tracks, shots, emotes, own, signOf: (/** @type {string} */ k) => EMOTES[k], portraits: closeups, acts: shots.acts, present, cues: /** @type {any[]} */ ([]), warn };
  const heard = cuesOf(plan), kits = /** @type {any[]} */ ([]);
  /** what things with a course of their own sound like ({ cues: [{ t, sound }] }) is known once they are made @param {any} q */
  plan.addKit = (q) => { if (Array.isArray(q.kit?.cues)) kits.push(q); };
  Object.defineProperty(plan, 'cues', { enumerable: true, get: () => [...heard, ...kits.flatMap((q) => q.kit.cues.filter((/** @type {any} */ c) => c.sound && c.t >= 0 && c.t <= duration).map((/** @type {any} */ c) => ({ t: Math.round(c.t * 1000) / 1000, kind: c.sound, k: c.k ?? 0.67, who: q.id })))].sort((a, b) => a.t - b.t || (a.kind < b.kind ? -1 : 1)) });
  return plan;
}

/** does an effect take the colour out? Then the grey ramp is in the palette @param {any} plan */
const greyIn = (plan) => plan.effects.some((/** @type {any} */ q) => q.opts.ramp === 'ASH' || q.opts.kind === 'drained');

/**
 * All that is heard in a chapter, for the mixer: [{ t, kind, dur?, k, pan?, who?, ... }] in the order of time, t and dur in chapter seconds.
 *   quiet hole hit react gasp drone stalk heartbeat swell reveal breath ambience emote     from the beats (director.js); k 0..1 how strong, name: an effect of sfx.py.
 *                 quiet: music and bed thin out · hole: nothing at all, it ends on the hit · heartbeat: pairs, period [from, to] s, pair: s between the two
 *   steps         somebody walks in the picture: dur, rate (steps a second), floor (what the place says it stands on)
 *   loop          a place, an actor or an effect with `sound: 'name'`: name, dur
 *   and whatever EPISODE gives: chapter.cues, a row's `cue: 'door_slam'` (at the cut to that row's shot), an effect's def.cues(opts) -> [{ t, kind }],
 *   and once the scene is made the kits' own { cues: [{ t, sound }] } (a shelf that falls), kind = sound
 * @param {any} plan
 */
function cuesOf(plan) {
  const { C, clock, duration, shots, people, places, actors, effects, seed, worldW, worldH } = plan, out = /** @type {any[]} */ ([...shots.cues]);
  const { placeAt } = plan;
  const shotAt = (/** @type {number} */ t) => evalShot(shots, t, duration, W, H, worldW, worldH, seed);
  for (const q of C.cues ?? []) { const { p, f = 0, ...more } = q; if (!q.kind) throw new Error(`chapter ${plan.ch}: a cue needs a kind`); out.push({ k: 0.67, ...more, p, t: clock.at(p, f) }); }
  plan.own.forEach((/** @type {any} */ q, /** @type {number} */ i) => { if (EMOTES[q.kind].sound && i % 2 === 0) out.push({ t: q.t0, kind: 'emote', name: q.kind, who: q.who, k: 0.5 }); });      // (every second one is silent: B14)
  shots.forEach((/** @type {any} */ s) => { const c = s.row?.cue; if (c && !s.auto) out.push({ k: 0.67, ...(typeof c === 'string' ? { kind: c } : c), p: s.p, t: s.t0 }); });
  // (every place has a bed, for as long as the camera is in it: 62 kinds in tools/sfx_places.py. An insert between two pictures of a place does not stop it)
  { let from = 0, on = -1; const end = (/** @type {number} */ t) => { if (on >= 0 && t - from > 0.05) out.push({ t: from, kind: 'loop', name: places[on].def.sound ?? places[on].opts.kind, dur: t - from, k: 0.5 }); };
    for (const s of shots) { const i = s.bay ? on : s.place ?? 0; if (i === on || i < 0) continue; end(s.t0); from = on < 0 ? 0 : s.t0; on = i; } end(duration); }
  for (const q of [...actors, ...effects]) {
    const [t0, t1] = [Math.max(0, q.window?.[0] ?? 0), Math.min(duration, q.window?.[1] ?? duration)];
    if (q.def.sound) out.push({ t: t0, kind: 'loop', name: q.def.sound, dur: t1 - t0, k: 0.5, who: q.id });
    for (const c of q.def.cues?.(q.opts) ?? []) if (c.t >= t0 && c.t < t1) out.push({ k: 0.67, who: q.id, ...c });
  }
  for (const q of plan.inserts) for (const c of q.def.cues?.(q, clock) ?? []) if (c.t >= 0 && c.t < duration) out.push({ k: 0.67, who: q.id, ...c });
  for (const c of people) {
    let from = -1, far = 0;
    for (let t = 0; t <= duration + 0.25; t += 0.25) {
      const st = t <= duration ? shotAt(t) : null, w = st && c.track.at(t), x = w ? w.x + c.lane.shift(st.camX, st.camY)[0] - st.camX : -999, on = Boolean(w?.walking && !st.bay && x > -20 && x < W + 20 && plan.present(c, (st.shot.t0 + st.shot.t1) / 2));
      if (on && from < 0) { from = t; far = c.track.at(t).x; } else if (!on && from >= 0) { const dur = t - from, px = Math.abs(c.track.at(t).x - far); if (dur > 0.5) out.push({ t: from, kind: 'steps', dur, rate: Math.round((px / dur / (c.lane.size * 0.36)) * 10) / 10, k: Math.min(1, 0.5 * c.lane.scale), who: c.id, ...(placeAt(far / c.lane.p).def.floor ? { floor: placeAt(far / c.lane.p).def.floor } : {}) }); from = -1; }
    }
  }
  for (const q of out) if (q.kind === 'gasp') { const c = people.find((/** @type {any} */ v) => v.id === q.who); q.voice ??= c?.rec.voice ?? (/child|girl|boy|kid/.test(c?.role ?? '') ? 1.3 : /nurse|woman|maid|girl|lady|nun|mother|widow/.test(c?.role ?? '') ? 1.12 : 1); }
  for (const q of out) {
    q.t = Math.round(q.t * 1000) / 1000; if (q.dur !== undefined) q.dur = Math.round(q.dur * 1000) / 1000;
    const m = q.who ? plan.marks[q.who] : null;
    if (m && !m.bay) { const st = shotAt(Math.min(duration, q.t + 0.05)); if (!st.bay) q.pan = Math.round(Math.max(-1, Math.min(1, (((m.at ? m.at(q.t).x : m.x) - st.camX) / W - 0.5) * 1.6)) * 100) / 100; }
  }
  return out.sort((a, b) => a.t - b.t || (a.kind < b.kind ? -1 : 1));
}


// ---- the scene --------------------------------------------------------------------------------------------------------------
const WINDS = /** @type {Record<string, { x: number, gust: number }>} */ ({ rain: { x: -18, gust: 22 }, snow: { x: -14, gust: 18 }, spray: { x: -16, gust: 16 }, mist: { x: 4, gust: 5 }, water: { x: 5, gust: 4 } });

/** a renderer whose px are those of a lane: everything drawn or lit through it is moved by whole px */
function createLaneRenderer() {
  const batch = createOffsetBatch(), fx = createOffsetFx(), cam = { x: 0, y: 0 };
  let R = /** @type {any} */ (null), dx = 0, dy = 0;
  const own = /** @type {any} */ ({ addLight: (/** @type {any} */ l) => R.addLight({ ...l, x: l.x + dx, y: l.y + dy }), lens: (/** @type {any} */ k, /** @type {number} */ x, /** @type {number} */ y, /** @type {any[]} */ ...a) => R.lens(k, x + dx, y + dy, ...a) });
  const out = new Proxy({}, { get(_, k) {
    if (k === 'batch') return batch; if (k === 'fx') return fx; if (k === 'camera') return cam;
    if (k in own) return own[k];
    const v = R[k]; return typeof v === 'function' ? v.bind(R) : v;
  } });
  return (/** @type {any} */ r, /** @type {number} */ ox, /** @type {number} */ oy) => {
    if (!ox && !oy) return r;
    R = r; dx = ox; dy = oy; batch.bind(r.batch, ox, oy); if (r.fx) fx.bind?.(r.fx, ox, oy); cam.x = r.camera.x - ox; cam.y = r.camera.y - oy;
    return out;
  };
}

/** a buffer seen from x0 on: the part of a place in a layer that holds several @param {any} b @param {number} x0 */
function sideOf(b, x0) {
  if (!b || !x0) return b;
  const v = b instanceof PixelBuf ? /** @type {any} */ (new PixelBuf(1, 1)) : {}, w = b.w ?? b.width, h = b.h ?? b.height, mat = b.needMat ? b.needMat() : b.mat;
  return Object.assign(v, { name: b.name, w, h, width: w, height: h, view: b.view ?? null, albedo: b.albedo.subarray(x0 * 4), aux: b.aux.subarray(x0 * 4), mat: mat ? mat.subarray(x0 * 2) : null });
}
/** what moves in a place that is not the first: its px are those of the place @param {any} kit @param {any} b */
function sideKit(kit, b) {
  const laneR = createLaneRenderer(), at = (/** @type {any} */ shot) => (shot ? Object.assign(Object.create(shot), { camX: shot.camX - b.x0 }) : shot);
  return { ...kit, biome: undefined, draw: (/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) => kit.draw(laneR(r, b.x0, 0), t, at(shot)), update: kit.update && ((/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot, /** @type {any} */ wind) => kit.update(dt, t, at(shot), wind)), lights: kit.lights && ((/** @type {any} */ r, /** @type {number} */ t) => kit.lights(laneR(r, b.x0, 0), t)), onBaked: kit.onBaked && ((/** @type {any} */ q) => kit.onBaked(q)), reset: kit.reset && (() => kit.reset()) };
}

/** the largest zoom that shows balloons: `medium` */
const SIGNS_TO = 1.5;
/** r.lens 'heat' as plain shifts of rows: a wave so long that a strip moves as one; and one of a few rows for the smear of a whip */
const STRIP = { up: 0, edge: 0, cell: 90000, seed: 0 }, SMEAR = { up: 0, edge: 0, cell: 14, seed: 3 };
/** what the lens makes of amp 1 at phase 0.25 for a seed (engine/gfx/shaders/lut.glsl.js, heat) */
const stripGain = (/** @type {number} */ q) => { const T = Math.PI * 2, g = q * 0.618 + 0.35 * Math.sin(q), v = 0.7 * Math.sin(T * (0.25 + g)) + 0.3 * Math.sin(T * (0.5 + 1.7 * g)); return Math.abs(v) < 0.15 ? 0.15 * (Math.sign(v) || 1) : v; };
/** how many of the set's own lamps may burn at once; the engine shows 16 with what people carry */
const LAMPS = 11;
/** The records near the view; the last ones fade with their distance, so that none of them pops. @param {any[]} list @param {number} camX @param {number} max */
export function nearLights(list, camX, max = LAMPS) {
  const mid = camX + W / 2, near = [];
  for (const l of list) { const reach = l.radius ?? (l.kind === 'glow' ? 70 : 230), d = Math.max(0, Math.abs(l.x - mid) - W / 2); if (d < reach) near.push({ l, d: d - (l.important ? 400 : 0) }); }
  if (near.length <= max) return near.map((q) => ({ l: q.l, k: 1 }));
  near.sort((a, b) => a.d - b.d || a.l.x - b.l.x);
  const out = near[max].d;
  return near.slice(0, max).map((q) => ({ l: q.l, k: Math.min(1, (out - q.d) / 48) })).filter((q) => q.k > 0.02);
}

/** Draw a chapter by its plan. @param {ReturnType<typeof planChapter>} plan */
function sceneOf(plan) {
  const { C, clock, seed, playW, worldW, worldH, ground, grade, air, places, space, laneOf, marks, objects, inserts, stageX, people, actors, effects, mood, shots, emotes, acts, present } = plan;
  /** @type {any} */
  const ctx = { L: null, W, H, worldW: playW, worldH, ground, seed, grade, air, space, laneOf, clock, marks, stack: null, env: null, put: null, life: null, wind: null, renderer: null, layer: () => null };
  const ramps = /** @type {any[]} */ ([]), held = /** @type {Set<number>} */ (new Set());
  /** the key of a closeup: the lamp of the mood, paler, so that the white of an eye stays white */
  const key = P.lightColor(mood.lamp).map((/** @type {number} */ v, /** @type {number} */ i) => v * 0.4 + [0.62, 0.58, 0.52][i]);

  /** what a place is told of the world: its own part of it */
  const ctxOf = (/** @type {any} */ b) => ({ ...ctx, ...(b.made ? { space: b.space, worldW: b.w, seed: b.space.seed } : {}) });
  /** the space of a place draws into the layer, at where the place is @param {any} b @param {any} r @param {any} layer */
  const hook = (b, r, layer) => { if (!b.space?.attach || !layer) return; if (b.made) b.space.attach({ updateLayerRect: (/** @type {string} */ n, /** @type {number} */ x, /** @type {any[]} */ ...a) => r.updateLayerRect(n, x + b.x0, ...a) }, sideOf(layer, b.x0)); else b.space.attach(r, layer); };
  function paintWorld(/** @type {any} */ bake, /** @type {any} */ { stack, env }) {
    const L = bake.layers, put = makeSurfacePainter(L.surface, seed);
    Object.assign(ctx, { L, stack, env, put, bake });
    for (const b of places) {
      const at = ctxOf(b);
      if (b.made) { const own = /** @type {any} */ ({}); for (const n in L) own[n] = sideOf(L[n], b.x0); Object.assign(at, { L: own, put: makeSurfacePainter(own.surface, b.space.seed), bake: { ...bake, layers: own, keep: bake.keep && ((/** @type {number} */ x, /** @type {number} */ y) => bake.keep(x + b.x0, y)) } }); }
      b.def.paint({ ...at, x0: b.own.x0, x1: b.own.x1 }, b.own);
      for (const q of objects) if (q.home === b) q.def.paint({ ...at, lane: q.lane }, q.local);
    }
    for (const q of inserts) q.def.paint({ ...ctx, x0: q.x0, x1: q.x0 + W }, { ...q, x: q.x0 });
    if (C.occlusion !== false) bakeOcclusion(L.surface, { reach: 4, contact: 0.42, crevice: 0.32 });
    if (space && L.space) for (const b of places) { b.space.bake(b.made ? sideOf(L.space, b.x0) : L.space); if (b.made) for (const l of b.space.lampsList) space.lampsList.push({ ...l, x: l.x + b.x0 / space.ppm }); }
    ctx.L = null; ctx.bake = null;
  }

  function setupScene(/** @type {any} */ app) {
    const wind = createWind({ x: 2, gust: 2, ...(WINDS[air] ?? {}), ...(C.wind ?? {}), seed }), life = createLife({ wind, view: [W, H], seed, layers: app.stack }), laneR = createLaneRenderer();
    Object.assign(ctx, { life, wind, env: app.env, stack: app.stack });
    app.env.grade = { ...app.env.grade }; const bright = app.env.grade.exposure ?? 1;
    /** the air of the place in full light: two colours */
    const haze = space && Array.isArray(app.env.fog?.near) && Array.isArray(app.env.fog?.far) ? { near: [...app.env.fog.near], far: [...app.env.fog.far] } : null;
    const wets = places.map((/** @type {any} */ b) => b.space?.reflect?.(life, b.made ? { x: b.x0 } : {}) ?? null);

    // what lives by itself in the places
    const own = places.flatMap((b) => (b.def.movers?.({ ...ctxOf(b), x0: b.own.x0, x1: b.own.x1 }, b.own) ?? []).map((/** @type {any} */ q) => ({ ...q, biome: b })));
    const extra = own.map((q, i) => {
      if (typeof q.draw === 'function') return { id: `mover${i}`, kit: q.biome.made ? sideKit(q, q.biome) : q, lane: laneOf(0), window: null, opts: {}, home: q.biome.made ? q.biome.i : undefined };
      const def = look({ ...ACTORS, ...EFFECTS }, q.kind, 'mover'), l = laneOf(q.depth ?? 0), x = q.x === undefined ? (q.biome.opts.x0 + q.biome.opts.x1) / 2 : q.x + q.biome.x0;
      const opts = { ground, seed: seed + 401 * (i + 1), ...q, x, track: null };
      delete opts.biome;
      return { id: `mover${i}`, kit: def.make(ctx, opts), lane: l, window: null, opts, home: q.biome.made ? q.biome.i : undefined };
    });
    const made = [...actors.map((q) => ({ ...q, kit: q.def.make(ctx, q.opts), actor: true })), ...effects.map((q) => ({ ...q, kit: q.def.make(ctx, q.opts) })), ...extra];
    made.forEach(plan.addKit);
    for (const q of made) if (!q.kit?.draw) throw new Error(`"${q.opts?.kind ?? q.id}": make() gave nothing to draw`);

    // people
    const cast = people.map((q) => {
      const near = q.lane.depth <= -1, o = { role: q.role, size: q.lane.size, seed: q.seed, row: q.rec.row, hold: q.rec.hold, silhouette: q.rec.silhouette ?? near };
      if (o.hold === undefined) delete o.hold;
      const body = createPerson(/** @type {any} */ (o)); ramps.push(...(body.ramps ?? []));
      const base = Object.fromEntries(STATE.filter((k) => q.rec[k] !== undefined).map((k) => [k, q.rec[k]]));
      return { ...q, body, base, on: false, big: /** @type {any} */ (null), edge: /** @type {any} */ (null), state: /** @type {any} */ ({}) };
    });
    const castOf = Object.fromEntries(cast.map((c) => [c.id, c]));
    /** the colours of the large people are in the palette to the step, as long as there is room: who has room keeps to their own ramps under any lamp */
    for (const s of shots) if (s.closeup && !castOf[s.closeup].big) {
      const c = castOf[s.closeup], o = { role: c.role, size: BIG, seed: c.seed, row: c.rec.row };
      c.big = createPerson(/** @type {any} */ (o));
      const more = new Set([...held, ...c.big.ramps.flatMap((/** @type {any} */ r) => Array.from(r))]);
      // (a held one makes its materials at once, and each of their steps has to be in the palette: only who stays is made so)
      if (more.size <= HELD) { for (const h of more) held.add(h); c.big = createPerson(/** @type {any} */ ({ ...o, held: true })); } else ramps.push(...c.big.ramps);
      c.edge = createPerson(/** @type {any} */ ({ ...o, silhouette: EDGE }));
    }

    // lamps
    const place = (/** @type {any} */ l, /** @type {any} */ from = {}) => {
      if (l.group !== undefined && !l.kind) return { level: l, window: windowOf(l.p, clock) };
      const m = l.on && typeof l.on === 'string' ? marks[l.on] : null;
      if (l.on && typeof l.on === 'string' && !m) throw new Error(`light on "${l.on}": no such mark (have: ${Object.keys(marks).join(' ')})`);
      const lane = laneOf(l.depth ?? m?.depth ?? from.depth ?? 0), rec = { color: mood.lamp, ...l, x: num((l.dx ?? 0) + (l.x ?? m?.x), 'light x'), y: num((l.dy ?? 0) + (l.y ?? m?.y), 'light y') };
      if (m) delete rec.on;
      return { rec, lane, window: l.p === undefined ? from.window ?? null : windowOf(l.p, clock) };
    };
    const lamps = [...(C.lights ?? []).map((/** @type {any} */ l) => place(l)), ...places.flatMap((b) => (b.def.lights?.({ ...ctxOf(b), x0: b.own.x0, x1: b.own.x1 }, b.own) ?? []).map((/** @type {any} */ l) => place(b.x0 && Number.isFinite(l.x) ? { ...l, x: l.x + b.x0 } : l))),
      ...objects.flatMap((q) => (q.def.lights?.(q.local, q.lane) ?? []).map((/** @type {any} */ l) => place(q.home.x0 && Number.isFinite(l.x) ? { ...l, x: l.x + q.home.x0 } : l, { depth: q.lane.depth, window: q.o.p === undefined ? null : windowOf(q.o.p, clock) })))];
    const levels = lamps.filter((l) => l.level), fixed = lamps.filter((l) => l.rec), groups = [...new Set(levels.map((l) => l.level.group))];
    for (const l of fixed) { const c = l.rec.color; l.rec.color = P.lightColor(c); }

    const inside = (/** @type {number[] | null} */ w, /** @type {number} */ t) => !w || (t + 1e-4 >= w[0] && t < w[1]);
    const there = (/** @type {any} */ q, /** @type {any} */ shot) => present(q, (shot.shot.t0 + shot.shot.t1) / 2);
    /** up off the floor for some frames, px: the small jump of somebody startled */
    const hopOf = (/** @type {string} */ id, /** @type {number} */ t) => { for (const a of acts) if (a.hop && a.who === id && t >= a.at && t < a.t1) return Math.round(a.hop * ([0.6, 1, 1, 0.5][frameOf(t - a.at)] ?? 0)); return 0; };
    /** px somebody has crept since a rise began: one every few frames, with stops; they stay where they got to */
    const creepOf = (/** @type {string} */ id, /** @type {number} */ t) => {
      let px = 0;
      for (const a of acts) if (a.creep && a.who === id && t >= a.t0) {
        const all = a.t1 - a.t0; let go = Math.min(t, a.t1) - a.t0; for (const [at, len] of [...a.creep.stops].reverse()) go -= Math.max(0, Math.min(len, go - at * all));
        px += a.creep.dir * Math.min(a.creep.most, Math.floor(frameOf(go) / a.creep.every));
      }
      return px;
    };
    /** a sign over the head: nothing of the body moves, from its first frame to three after it (VISUAL.md B5) */
    const stunned = (/** @type {string} */ id, /** @type {number} */ t) => emotes.some((q) => q.who === id && !EMOTES[q.kind].free && t >= q.t0 && t < q.t1 + REST / 24);
    // lamps that things of a place turn up and down (space.level while they draw) go back to where they began: coming again to a moment shows the same picture
    const turned = /** @type {Map<any, Set<string>>} */ (new Map());
    for (const b of places) if (b.space?.level && !turned.has(b.space)) { const groups = new Set(), level = b.space.level; turned.set(b.space, groups); b.space.level = (/** @type {string} */ g, /** @type {number} */ k) => { groups.add(g); level(g, k); }; }
    const steady = () => { for (const [s, groups] of turned) for (const g of groups) s.level(g, 1); };
    /** world px of a mark, a person or a point, as this camera shows it */
    const spot = (/** @type {any} */ a, /** @type {any} */ shot, /** @type {number} */ t) => {
      if (Array.isArray(a)) return a;
      const c = castOf[a], m = marks[a]; if (!m) throw new Error(`lookAt "${a}": no such mark (have: ${Object.keys(marks).join(' ')})`);
      const l = laneOf(m.depth ?? 0), [sx, sy] = l.shift(shot.camX, shot.camY), x = m.at ? m.at(t).x : m.x;
      return [x * l.p + sx, (c ? l.y - l.size * (FACE[/** @type {'stand'} */ (c.state.pose ?? 'stand')] ?? 0.88) : m.y) + sy];
    };
    /** what somebody does now */
    const stateOf = (/** @type {any} */ c, /** @type {number} */ t, /** @type {any} */ shot) => {
      const w = c.track.at(t), st = { ...c.base }; let held = null;
      // (a gesture knows when it began: the same picture for who comes in the middle of it)
      const since = (/** @type {any} */ set, /** @type {number} */ t0) => { Object.assign(st, set); const g = set.gesture; if (g) { const named = typeof g === 'string' ? { name: g } : g; st.gesture = { t0, ...named }; } };
      for (const q of c.cues) if (q.t <= t + 1e-4) { since(q.set, q.t); if (q.set.dir) held = q.t; }
      for (const a of acts) if (a.who === c.id && t >= a.t0 && t < a.t1) { since(a.set, a.t0); if (a.set.dir) held = t; }
      const walkBegan = w.walking || w.d > 0;
      if (!(st.dir && !w.walking && (held !== null || !walkBegan))) st.dir = w.dir;
      if (w.walking && (!st.pose || !['carry', 'row', 'drive', 'climb'].includes(st.pose))) st.pose = 'walk';
      const [sx, sy] = c.lane.shift(shot.camX, shot.camY);
      for (const k of ['lookAt', 'aimAt']) if (st[k]) { const q = spot(st[k], shot, t); st[k] = [q[0] - sx, q[1] - sy]; if (k === 'lookAt' && !w.walking && !st.dir) st.dir = Math.sign(st[k][0] - w.x) || 1; }
      if (st.gesture && typeof st.gesture === 'object' && typeof st.gesture.aim === 'string') { const q = spot(st.gesture.aim, shot, t); st.gesture = { ...st.gesture, aim: [q[0] - sx, q[1] - sy] }; }
      return { ...st, x: w.x, groundY: c.lane.y + (c.rec.dy ?? 0), walking: w.walking, t, z: c.lane.z };
    };
    const inView = (/** @type {Lane} */ l, /** @type {number} */ x, /** @type {any} */ shot, /** @type {number} */ room = 90) => { const sx = x + l.shift(shot.camX, shot.camY)[0] - shot.camX; return sx > -room && sx < W + room; };
    const stage = { x: stageX + W / 2, y: BIG_Y };
    /** what the bay shows behind its thing: see backdrop() */
    let lastBack = '';

    return {
      registerRamps: { MIST: P.MIST, BRINE: P.BRINE, ...(greyIn(plan) ? { ASH: P.ASH } : {}) },
      reset() { life.reset(); steady(); for (const c of cast) { c.on = false; c.body.reset(c.track.at(0).x, c.lane.y); c.big?.reset(stage.x, stage.y); c.edge?.reset(stage.x, stage.y); } for (const q of made) q.kit.reset?.(); },
      update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot) {
        life.update(dt, app.camera);
        for (const c of cast) {
          const st = stateOf(c, t, shot), on = there(c, shot) && inView(c.lane, st.x, shot);
          if (on && c.on && !st.walking && stunned(c.id, t)) continue;
          if (on && !c.on) c.body.reset(st.x, st.groundY);
          c.on = on; c.state = st;
          if (on) { c.body.update(dt, st); if (st.walking && !c.lane.depth) life.actor({ x: st.x - 7, y: st.groundY - c.lane.size, w: 14, h: c.lane.size }, 24 * st.dir, 0); }
          if (c.big && shot.shot.closeup === c.id) {
            const pose = ['sleep', 'lie', 'climb'].includes(st.pose) || st.walking ? 'stand' : st.pose, look2 = c.rec.lookAt || st.lookAt ? [stage.x + (st.dir || 1) * 300, stage.y - BIG * 0.8] : undefined;
            for (const b of [c.big, c.edge]) b.update(dt, { ...st, pose, walking: false, x: stage.x, groundY: stage.y + (pose === 'sit' || pose === 'drive' || pose === 'row' ? -Math.round(BIG * 0.2) : 0), seatY: undefined, rungY: undefined, lookAt: look2, aimAt: undefined, torch: false, z: Z.ACTOR });
          }
        }
        for (const q of made) if (inside(q.window, t) || q.actor) q.kit.update?.(dt, t, shot, wind);
      },
      onBaked(/** @type {any} */ b) {
        Object.assign(ctx, { renderer: b.renderer, layer: b.layer });
        if (space) for (const q of places) hook(q, b.renderer, b.layer('space'));
        for (const q of made) q.kit.onBaked?.(b);
        for (const b2 of places) b2.def.onBaked?.({ ...ctxOf(b2), ...b }, b2.own);
      },
      render(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
        r.setScreenShake?.(0, 0);
        // (a beat dims the whole picture, in steps of an eighth: the place by its own k, the air with it, what stands in it by the light on it)
        const live = space && !shot.bay && !shot.shot.closeup, k = live ? Math.round(shot.lamp * 8) / 8 : 1; app.env.grade.exposure = bright * (live ? 1 : shot.lamp);
        if (haze) { const q = app.env.fog; for (const e of /** @type {const} */ (['near', 'far'])) q[e] = haze[e].map((/** @type {number} */ v) => v * k); }
        const camX = shot.camX, camY = shot.camY;
        for (const g of groups) { let v = 1; for (const l of levels) if (l.level.group === g && inside(l.window, t)) v = l.level.k ?? 0; space?.level?.(g, v); }
        if (shot.shot.closeup) closeup(r, t, shot);
        else if (shot.bay) bay(r, t, shot);
        else {
          const at = places[shot.shot.place ?? 0] ?? places[0], cam = { camX: camX - at.x0, camY, t }, wet = wets[at.i];
          if (at.space) { at.space.render(r, { ...cam, defocus: shot.rack === 'fore' ? 1 : 0, k }); at.space.lights?.(k < 1 || at.x0 ? { addLight: (/** @type {any} */ l) => r.addLight({ ...l, x: l.x + at.x0, intensity: (l.intensity ?? 1) * k }) } : r, cam); }
          life.draw(r.batch, 0, r.camera);
          for (const q of objects) if (q.def.draw && q.home === at && inside(q.o.p === undefined ? null : windowOf(q.o.p, clock), t)) { const [sx, sy] = q.lane.shift(camX, camY); q.def.draw(laneR(r, sx + q.off, sy), t, q.local); }
          /** far to near */
          const all = [...made.filter((q) => (q.home === undefined || q.home === at.i) && (q.actor ? there(q, shot) : inside(q.window, t) && there({ id: q.id, window: null }, shot))).map((q) => ({ d: q.lane.depth, go: () => { const r2 = laneR(r, creepOf(q.id, t), 0); q.kit.draw(r2, t, shot); q.kit.lights?.(r2, t); } })),
            ...cast.filter((c) => c.on).map((c) => ({ d: c.lane.depth, go: () => { const [lx, oy] = c.lane.shift(camX, camY), ox = lx + creepOf(c.id, t), up = oy - hopOf(c.id, t); c.body.draw(r, { ox, oy: up, z: c.lane.z, name: c.id }); signs(r, t, c, ox, up, shot); if (wet) wet.stand(Math.round(c.state.x) + ox, c.lane.y + oy, Math.round(c.lane.size * 0.4), Math.round(c.lane.size), c.lane.z); } }))].sort((a, b) => b.d - a.d);
          for (const q of all) q.go();
          life.draw(r.batch, 1); if (r.fx) life.drawFx(r.fx); life.lights(r); life.areas?.(app.env);
          const now = fixed.filter((l) => inside(l.window, t) && (places.length < 2 || plan.placeAt(l.rec.x) === at)).map((l) => { const [sx, sy] = l.lane.shift(camX, camY), q = l.rec; return { ...q, x: q.x * l.lane.p + sx, y: q.y + sy, radius: q.radius && q.radius * l.lane.scale, z: q.z ?? (l.lane.depth ? l.lane.z : undefined) }; });
          for (const { l, k: near } of nearLights(now, camX, space ? 7 : LAMPS)) P.addSetLight(r, { ...l, k: (l.k ?? 1) * near * (space ? k : 1) * (shot.iris < 1 ? 0.55 + 0.45 * shot.iris : 1), ...(shot.iris < 1 ? { radius: Math.round((l.radius ?? 230) * shot.iris) } : {}) }, t);
          if (shot.type === 'reveal') jamb(r, shot);
        }
        // a whip-pan draws its rows out; a blow that breaks the picture shifts it in seven strips, 4 to 24 px, another way every second frame. Nothing but the picture's own px
        if (shot.whip) r.lens('heat', camX + W / 2, camY + H / 2, W, H, 9, (shot.camX % 97) / 97, SMEAR);
        else if (shot.tear >= 0) for (let i = 0, y = 0; i < 7; i++) {
          const h = [44, 26, 52, 30, 46, 24, 48][(i + seed) % 7], k = Math.imul((shot.tear >> 1) * 16 + i + 1 + seed, 0x9E3779B1) >>> 0, px = (4 + (k >>> 8) % 21) * (i % 2 ? -1 : 1);
          STRIP.seed = i; r.lens('heat', camX + W / 2, camY + y + (h >> 1), W, h / 2, px / stripGain(i), 0.25, STRIP); y += h;
        }
        drawShotCutFade(r, camX - 4, camY - 4, W + 8, H + 8, shot.cutFade);                          // (wider than the picture: its edge would catch the rim light)
      },
      inspect: () => ({ grade, air, rig: plan.rig, shots: shots.length, people: cast.map((c) => ({ id: c.id, x: c.state.x, on: c.on })) }),
      boxes: () => cast.filter((c) => c.on).map((c, i) => { const b = c.body.box(); return { name: c.id, x: b[0], y: b[1], w: b[2], h: b[3], hero: c.id === plan.lead }; }),
    };

    /** the signs over somebody's head, in px of this picture: only over small full figures (VISUAL.md B8); drawn before everything else, in no light and no haze */
    function signs(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ c, /** @type {number} */ ox, /** @type {number} */ oy, /** @type {any} */ shot) {
      if (shot.zoom > SIGNS_TO) return;
      for (const q of emotes) {
        if (q.who !== c.id || t < q.t0 || t >= q.t1) continue;
        const h = c.body.joint('emote'), m = c.body.joint('head'), cw = W / shot.zoom, ch = H / shot.zoom, x0 = shot.camX + shot.focusX * W - cw / 2, y0 = shot.camY + shot.focusY * H - ch / 2;
        EMOTES[q.kind].draw(r, { x: Math.round(h.x) + ox, y: Math.round(h.y) + oy, head: { x: m.x + ox, y: m.y + oy }, t: t - q.t0, dur: q.t1 - q.t0, s: Math.max(1, Math.round(c.lane.size / 62)), dir: c.state.dir || 1, size: c.lane.size, view: [x0, y0, x0 + cw, y0 + ch], z: 0.03, seed: c.seed, items: q.items, mood: q.mood });
      }
    }
    /**
     * Something near the lens that the camera comes out from behind: indoors the frame of a door (casing, stop, a strike plate, chipped paint), in a street
     * the corner of a wall, elsewhere outdoors the trunk of a tree; a place says otherwise with jamb: 'door' | 'wall' | 'trunk'. A dark mass in four tones, its worn edge the only thing that catches light.
     */
    function jamb(/** @type {any} */ r, /** @type {any} */ shot) {
      const m = shot.shot.move; if (!m) return;
      const w = 212, d = m.dir, gone = Math.abs(shot.camX - shot.shot.x0) * Math.max(2, Math.ceil(w / Math.max(1, m.total))), at = d > 0 ? -12 - gone : W - w + 12 + gone;
      if (at + w < 0 || at > W) return;
      const x = shot.camX + at, y = shot.camY, e = d > 0 ? x + w : x, b = r.batch.style({ z: 0.05, occ: 0, emis: 26 }), T = [0x141a26, 0x1f2838, 0x2e3a50, 0x465873, 0x8299b8];
      /** from the worn edge inward: u px from it, n wide */
      const bar = (/** @type {number} */ u, /** @type {number} */ n, /** @type {number} */ c, v = 0, h = H) => b.rect(d > 0 ? e - u - n : e + u, y + v, n, h, T[c]), R = (/** @type {number} */ a, /** @type {number} */ q) => { let k = Math.imul(a + 1, 0x9E3779B1) ^ Math.imul(q + seed, 0x85EBCA6B); k = Math.imul(k ^ (k >>> 15), 0xC2B2AE35); return ((k ^ (k >>> 13)) >>> 0) / 4294967296; };
      const kind = places[0].opts.jamb ?? places[0].def.jamb ?? (!places[0].def.outdoor ? 'door' : plan.rig === 'street' ? 'wall' : 'trunk');
      if (kind === 'trunk') {                                                               // a tree: an edge that swells and leans, plates of bark in crooked rows
        const edge = (/** @type {number} */ v) => Math.round(9 + 4 * Math.sin(v / 41 + seed) + 2.4 * Math.sin(v / 15 + seed * 2) - 14 * Math.max(0, (v - 196) / 74) ** 2 * (v > 196 ? 1 : 0));
        for (let v = 0; v < H; v += 2) { const q = Math.max(0, edge(v)); bar(q, w - q, 0, v, 2); if (R(v >> 2, 31) > 0.3) bar(q, R(v, 32) > 0.7 ? 2 : 1, R(v >> 4, 33) > 0.7 ? 4 : R(v >> 3, 36) > 0.4 ? 3 : 2, v, 2); bar(q + 2, 5 + Math.floor(R(v >> 2, 34) * 5), R(v >> 2, 35) > 0.5 ? 2 : 1, v, 2); }
        for (let c = 0, u = 17; u < w - 8; c++) {
          const wide = 7 + Math.floor(R(c, 41) * 9);
          for (let v = -Math.floor(R(c, 42) * 30), k = 0; v < H; k++) { const h = 12 + Math.floor(R(c * 64 + k, 43) * 34), lean = Math.round(3 * Math.sin(v / 29 + c * 0.6)), t = R(c * 64 + k, 44); if (t > 0.16) { bar(u + lean, wide - 2, 1, v, h - 3); if (t > 0.6) bar(u + lean, 1 + (t > 0.85 ? 1 : 0), 2, v + 2, Math.max(2, h - 9)); } v += h; }
          u += wide;
        }
        return;
      }
      bar(0, w, 0);
      if (kind === 'wall') {                                                          // courses of a wall, every second header on the corner
        for (let v = -3, k = 0; v < H; v += 17, k++) {
          for (let u = k % 2 ? 21 : 39, q = 0; u < w; u += 42, q++) { const t = R(k, q); bar(u + 2, 40, t < 0.3 ? 0 : t < 0.86 ? 1 : 2, v + 2, 15); if (t > 0.72) bar(u + 6, 7 + Math.floor(t * 9), 2, v + 2, 1); }
          bar(3, (k % 2 ? 21 : 39) - 2, R(k, 90) < 0.5 ? 2 : 1, v + 2, 15); bar(1, 2, 2, v + 2, 14); if (R(k, 91) > 0.24) bar(0, 1, R(k, 92) > 0.6 ? 4 : 3, v + 3 + Math.floor(R(k, 93) * 3), 12 - Math.floor(R(k, 94) * 5));
        }
        bar(64, 7, 1); bar(66, 2, 2); for (let v = 31; v < H; v += 96) bar(61, 13, 2, v, 5);       // (a downpipe and its straps)
      } else {
        bar(0, 30, 1); bar(5, 2, 2); bar(12, 1, 0); bar(13, 9, 2); bar(22, 1, 0); bar(23, 6, 1); bar(30, 3, 0); bar(33, 1, 2);   // (stop, casing, its moulding, the gap to the plaster)
        for (let k = 0; k < 34; k++) { const t = R(k, 1); bar(38 + Math.floor(R(k, 2) * (w - 60)), 3 + Math.floor(t * 9), t > 0.7 ? 0 : 1, Math.floor(R(k, 3) * H), 2 + Math.floor(R(k, 4) * 3)); }
        for (let v = 0, k = 0; v < H; k++) { const h = 9 + Math.floor(R(k, 5) * 38); bar(0, 1, R(k, 6) > 0.55 ? 4 : 3, v, h); v += h + (R(k, 7) > 0.6 ? 3 : 0); }
        for (let k = 0; k < 9; k++) bar(13 + Math.floor(R(k, 8) * 6), 2 + Math.floor(R(k, 9) * 3), 0, Math.floor(R(k, 10) * H), 2 + Math.floor(R(k, 11) * 7));
        bar(2, 3, 3, 148, 22); bar(3, 1, 0, 152, 5); bar(3, 1, 0, 161, 5);                          // (the strike plate)
      }
    }

    /** a bay shows its own place of the world, out of focus: painted where it stands, then copied to where the camera is. Once a shot, as it is when the shot begins */
    function backdrop(/** @type {any} */ shot) {
      const l = space ? ctx.layer('space') : null; if (!l) return;
      // (a closeup sees 120 x 68 px of it: the place is brought down three to one, its discs and its grain with it)
      const from = subjectCam(shot), to = shot.camX, n = l.width ?? l.w, hh = Math.min(H, l.height ?? l.h), down = shot.shot.closeup ? 3 : 1, t0 = shot.shot.t0 ?? 0, key = `${from},${to},${down},${t0}`, quiet = { updateLayerRect() {} };
      if (key === lastBack) return;
      lastBack = key;
      const b = plan.placeAt(from + W / 2); hook(b, quiet, l); b.space.render(quiet, { camX: from - b.x0, camY: 0, t: t0, defocus: 1 }); hook(b, ctx.renderer, l);
      if (down === 1) for (let y = 0; y < hh; y++) {
        const a = y * n + from, b = y * n + to;
        l.albedo.copyWithin(b * 4, a * 4, (a + W) * 4); l.aux.copyWithin(b * 4, a * 4, (a + W) * 4); l.mat?.copyWithin(b * 2, a * 2, (a + W) * 2);
      } else {
        const w = W / down, h = Math.floor(hh / down), x1 = to + Math.round((W - w) / 2), y1 = CLOSE_Y - (h >> 1), A = new Uint32Array(l.albedo.buffer, l.albedo.byteOffset, l.albedo.length >> 2), B = new Uint32Array(l.aux.buffer, l.aux.byteOffset, l.aux.length >> 2), M = l.mat ? new Uint16Array(l.mat.buffer, l.mat.byteOffset, l.mat.length >> 1) : null;
        for (let y = 0; y < h; y++) for (let x = 0, a = (y * down + 1) * n + from + 1, b = (y1 + y) * n + x1; x < w; x++, a += down, b++) { A[b] = A[a]; B[b] = B[a]; if (M) M[b] = M[a]; }
      }
      ctx.renderer.updateLayerRect(l.name ?? 'space', to, 0, W, H, false);
    }
    /** an insert: a thing large and near, with a lamp of its own */
    function bay(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const q = inserts.find((/** @type {any} */ b) => b.id === shot.bay), o = { ...q, x: q.x0 };
      backdrop(shot);
      q.def.draw?.(r, t, o, shot);
      const own = q.def.lights?.(o) ?? [{ kind: 'fill', x: q.x0 + 130, y: 40, radius: 330, k: 1.5, color: mood.lamp, aspect: 0.8 }, { kind: 'fill', x: q.x0 + 420, y: 220, radius: 240, k: 0.5, color: 'cold' }];
      for (const l of own) P.addSetLight(r, { color: mood.lamp, ...l, k: l.k ?? 1 }, t);
    }
    /** where in the play world the thing stands that a bay shows: what lies behind it is that place, out of focus */
    function subjectCam(/** @type {any} */ shot) {
      const c = shot.shot.closeup ? castOf[shot.shot.closeup] : null;
      if (c) { const x = c.track.at(shot.shot.t0 ?? 0).x / c.lane.p, b = plan.placeAt(x); return Math.max(b.opts.x0, Math.min(b.opts.x1 - W, Math.round(x - W / 2))); }
      const i = shot.index, near = shots[i - 1]?.bay ? shots[i + 1] : shots[i - 1] ?? shots[i + 1];
      return near && !near.bay ? Math.max(0, Math.min(playW - W, near.x0)) : Math.round(places[0].opts.x0 + (places[0].opts.x1 - places[0].opts.x0 - W) / 2);
    }
    function closeup(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const c = castOf[shot.shot.closeup], d = c.state.dir || 1;
      backdrop(shot);
      const up = -hopOf(c.id, t); c.edge.draw(r, { z: Z.ACTOR + 0.012, ox: -d, oy: up - 1 }); c.big.draw(r, { z: Z.ACTOR, name: c.id, oy: up });
      // the key from where they look, a cold edge from behind: both on the body alone, the place behind has light of its own
      const on = [Z.ACTOR - 0.03, Z.ACTOR + 0.03];
      P.addSetLight(r, { kind: 'fill', x: stage.x + d * 120, y: 50, radius: 260, k: 4.2, color: key, aspect: 1, on }, t);
      P.addSetLight(r, { kind: 'fill', x: stage.x - d * 110, y: 70, radius: 200, k: 1.2, color: 'cold', aspect: 1, on }, t);
      for (const q of effects) if (q.whole && inside(q.window, t)) { const k = made.find((m) => m.id === q.id); k?.kit.draw(r, t, shot); }
    }
  }

  /** the colours of the chapter: what was painted, what is drawn live, under its own lamps */
  function buildPalette(/** @type {any} */ { baked, env }) {
    const lights = /** @type {any[]} */ ([...new Set(['cold', mood.lamp, ...(C.lights ?? []).map((/** @type {any} */ l) => l.color).filter((/** @type {any} */ c) => typeof c === 'string')])].filter(Boolean));
    if (shots.some((/** @type {any} */ q) => q.closeup)) lights.push(key);
    // (the lamps of the place fall on people too: the commonest two that are of another colour than those above)
    const own = new Map(); for (const l of space?.lampsList ?? []) { const q = l.rgb.map((/** @type {number} */ v) => Math.round(v * 20) / 20).join(); own.set(q, (own.get(q) ?? 0) + (l.k ?? 1)); }
    for (const [q] of [...own].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).slice(0, 2)) { const c = q.split(',').map(Number); if (!lights.some((l) => { const a = P.lightColor(l); return Math.hypot(a[0] - c[0], a[1] - c[1], a[2] - c[2]) < 0.15; })) lights.push(c); }
    const dimsOf = (/** @type {any[]} */ list) => [...new Set(list.flatMap((/** @type {any} */ q) => [...(q.dim ?? []), ...(q.light ? [0.35, 0.55, 0.8] : [])]))].filter((v) => v < 0.95), dims = dimsOf(space ? shots.filter((/** @type {any} */ q) => q.bay || q.closeup) : shots), low = [...new Set(dimsOf(shots.filter((/** @type {any} */ q) => !q.bay)).map((v) => Math.round(v * 8) / 8))].sort((a, b) => a - b);
    const dark = low.length > 3 ? [low[0], low[low.length >> 1], low[low.length - 1]] : low;
    const live = [...ramps, ...(C.ramps ?? []), ...(actors.length || effects.length ? PEOPLE_RAMPS.slice(0, 2) : []), ...[...actors, ...effects, ...objects].flatMap((q) => q.def.ramps ?? []), ...inserts.flatMap((/** @type {any} */ q) => (typeof q.def.ramps === 'function' ? q.def.ramps(q) : q.def.ramps ?? [])), ...places.flatMap((/** @type {any} */ b) => b.space?.ramps?.() ?? [])];
    const sl = space?.colors ? baked.layers.find((/** @type {any} */ l) => l.name === 'space') : null;
    if (sl) for (const b of places) hook(b, { updateLayerRect() {} }, sl);
    return P.fitMysteryPalette(env, { layers: baked.layers, ramps: live, lights, dims, exact: [P.BRINE, [...held], ...(emotes.length ? EMOTE_RAMPS : []), ...(greyIn(plan) ? [P.ASH] : []), ...(sl ? places.map((/** @type {any} */ b) => b.space.colors(env, { dims: dark, max: Math.round(Math.min(places.length > 1 ? 150 : 120, 190 - held.size) / places.length), defocus: shots.some((/** @type {any} */ q) => q.bay || q.type === 'rack') })) : [])] });
  }
  return { paintWorld, setupScene, buildPalette };
}

/** Run one chapter of an episode in this page: ?ch= which, ?p0= &pt= the clock of its paragraphs. @param {any} EP */
export async function runEpisode(EP) {
  const q = new URLSearchParams(globalThis.location?.search ?? ''), ids = Object.keys(EP.chapters).map(Number).sort((a, b) => a - b);
  const ch = Number(q.get('ch')) || ids[0], C = EP.chapters[ch];
  if (!C) throw new Error(`episode "${EP.slug}": no chapter ${ch} (have: ${ids.join(' ')})`);
  const plan = planChapter(EP, ch, { query: q, duration: Number(q.get('duration')) || C.duration || 24 }), S3 = /** @type {any} */ (spaceLib), scene = sceneOf(plan);
  return createMysteryFilm({
    width: W, height: H, worldW: plan.worldW, worldH: plan.worldH, duration: plan.duration, seed: plan.seed, shots: plan.shots, plan,
    stack: plan.space && S3.spaceStack ? S3.spaceStack({ grade: plan.grade }) : P.makeDeepStack({ grade: plan.grade }),
    // (no dither anywhere: a step of light has a clean edge, not a cloud of dots)
    envOverrides: { ...P.gradeEnv(plan.grade), grade: { ...P.gradeEnv(plan.grade).grade, dither: 0 }, air: plan.air, lights: { dither: 0, wobble: 0.5, wobbleScale: 11, penumbra: 0.18, shadowMin: 0.25, budget: 16 }, ...(C.env ?? {}) },
    ...scene,
  });
}
