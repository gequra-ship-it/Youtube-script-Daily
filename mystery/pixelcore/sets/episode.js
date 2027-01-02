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
// mood     of the film or of a chapter: one name of MOODS (places/moods.js) sets the grade and every place; `mood` in a biome wins for that place, a chapter with a
//          `grade` of its own and no mood keeps its look. EPISODE.mood may also be the number of the film (filmMoods) or { main, second, relief }: then main
//          carries the film, second the chapters in the middle, relief the first calm one; a chapter may ask for 'main', 'second' or 'relief' itself
// portraits  EPISODE.portraits: true turns on size 'closeup' of people and faces in beats and cover (PORTRAITS below is the default)
// cues     [{ p, f?, kind, k?, dur?, ... }]: what is heard, beside what the plan finds by itself: planChapter().cues, all of it with times (see cuesOf)
//
// planChapter() works without a page: tools/check/film_check.mjs reads the same plan.

import { PixelBuf, Z, bakeOcclusion, createLife, createWind, createOffsetBatch, createOffsetFx } from '../engine/pixelcore.js';
import * as P from './palette.js';
import { makeSurfacePainter } from './props.js';
import { createSight, recordHoles } from './sight.js';
import { ACTIONS, FREE, latchOf, stagePerson } from './staging.js';
import { createMysteryFilm, evalShot, frameOf } from './film.js';
import { filmMoods, moodOfGrade, MOODS } from './places/moods.js';
import { openAir, takeTurns } from './places/light.js';
import { camOf, clockFromUrl, compileShots, createTrack, expandBeat, hitView, OPENING, windowOf } from './director.js';
import { EMOTES, EMOTE_RAMPS, REST } from './emotes.js';
import { bindSays, partsOf, shotsOf, termsOf } from './says.js';
import { actSaid, CREATURE_ACTS } from './creatures.js';
import { doorTones, drawDoor, horizonOf, pickAngles } from './angles.js';
import { BEAST, BLOW_RAMP, BOAT, EYES, HITS, bringHits, createHit, fitHit, hairAt, hitColors, lightOf, planHits } from './blows.js';
import { BACKWARDS, createPerson, PEOPLE_RAMPS, ROLES } from './people.js';
import { dotsOf, drawShotCutFade } from './horror.js';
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
    ways: all.flatMap((/** @type {any} */ s) => s.ways), beds: all.flatMap((/** @type {any} */ s) => s.beds), cells: all.flatMap((/** @type {any} */ s) => s.cells), settle: (/** @type {any} */ marks, /** @type {any} */ say) => { for (const s of all) s.settle(marks, say); return marks; } };
}
/** a place paints itself; one in the open under the sky of its mood (places/light.js) */
const skyMood = (/** @type {any} */ b, /** @type {string} */ grade) => { if (!b.def.outdoor) return undefined; const n = b.opts.mood ?? (['night', 'moonlit'].includes(grade) ? 'navy' : undefined), M = /** @type {any} */ (MOODS)[n ?? '']; return M?.open && (b.opts.time === undefined || b.opts.time === M.time) ? n : undefined; };
const paintPlace = (/** @type {any} */ b, /** @type {any} */ sp, /** @type {any} */ at, /** @type {any} */ own) => { const n = skyMood(b, at.grade); if (n) openAir(sp, b.opts.kind, n, () => b.def.paint(at, own)); else { b.def.paint(at, own); if (!b.def.outdoor) takeTurns(sp, b.opts.kind, b.opts.time && b.opts.time !== 'night' ? '' : b.opts.mood ?? moodOfGrade(at.grade)); } };
/** A place once more, to look at only: no lamp falls on it, nothing of it is shown. @param {any} q @param {any} b */
function survey(q, b) {
  const { objects, opts, laneOf, marks, clock, air, folk, warn } = q, S3 = /** @type {any} */ (spaceLib), space = S3.createSpace(b.made ?? opts), holes = recordHoles(space), L = /** @type {any} */ ({}), { worldH, ground, grade } = opts, seed = space.seed, x1 = b.w, worldW = b.w;
  for (const n of ['sky', 'bg3', 'bg2', 'bg1', 'fore', 'space']) L[n] = new PixelBuf(16, 16);
  L.surface = new PixelBuf(x1, worldH);
  const ctx = { L, W, H, worldW: x1, worldH, ground, seed, grade, air, space, laneOf, clock, marks, stack: null, env: null, put: makeSurfacePainter(L.surface, seed), life: null, wind: null, renderer: null, layer: () => null, bake: { layers: L, keep() {} } };
  try {
    paintPlace(b, space, { ...ctx, x0: b.own.x0, x1: b.own.x1 }, b.own);
    for (const o of objects) if (o.lane.depth && o.home === b) o.def.paint({ ...ctx, lane: o.lane }, { ...o.local });
  } catch (e) { warn(`no look at the place beforehand, its pictures are not checked: ${/** @type {any} */ (e).message}`); return null; }
  return createSight({ space, surface: L.surface, holes, W, H, x0: b.x0, playW: b.w, folk });
}

// ---- the plan: no pixels ---------------------------------------------------------------------------------------------------
const FACE = { stand: 0.88, walk: 0.88, run: 0.86, sit: 0.66, drive: 0.66, row: 0.6, kneel: 0.62, crouch: 0.58, work: 0.8, write: 0.8, sleep: 0.14, lie: 0.14, climb: 0.9 };
const CHAPTER = 'title mood cold angles says lead air grade env wind hero paras duration worldW worldH ground biome biomes objects inserts people actors effects lights marks rows stage sight cover emotes cues wet occlusion ramps minShots';
/** how fast a step of a path is gone, px a second for a body of 62 px. Over 55 he runs; crawl goes on hands and knees and stays there until a step says otherwise */
const PACES = Object.freeze({ crawl: 14, slow: 24, walk: 48, fast: 50, run: 72 });
const STATE = ['pose', 'dir', 'gesture', 'lookAt', 'hold', 'torch', 'aimAt', 'seatY', 'rungY', 'bed', 'torchOff', 'dark', 'expr', 'face', 'light', 'act', 'clip', 'facing', 'idle', 'hands', 'talking', 'walk', 'table', 'load', 'span', 'sign', 'balloon', 'bundle'];

/** The name of the mood of every chapter; undefined: its grade decides, as it always did. Violet is for one chapter of a film. @param {any} EP @returns {Record<string, string | undefined>} */
export function moodsOf(EP) {
  const M = EP.mood, set = typeof M === 'number' ? filmMoods(M) : M && typeof M === 'object' ? { ...M } : null, keys = Object.keys(EP.chapters), n = keys.length, out = /** @type {Record<string, string | undefined>} */ ({});
  if (set) { if (!set.main) throw new Error('the mood of a film: a name, its number, or { main, second, relief }'); if (set.main === 'violet' && n > 1) { set.main = set.second ?? 'navy'; set.second = 'violet'; } set.second ??= set.main; set.relief ??= set.main; }
  const loud = (/** @type {any} */ c) => (c.rows ?? []).some((/** @type {any} */ r) => ['startle', 'dread', 'reveal'].includes(r.beat)), calm = keys.findIndex((k, i) => i > 0 && i < n - 1 && !EP.chapters[k].mood && !EP.chapters[k].grade && !loud(EP.chapters[k]));
  let violet = keys.some((k) => EP.chapters[k].mood === 'violet');
  keys.forEach((k, i) => {
    const c = EP.chapters[k], role = /** @type {'main' | 'second' | 'relief' | undefined} */ (['main', 'second', 'relief'].includes(c.mood) ? c.mood : undefined);
    if (role && !set) throw new Error(`chapter ${k}: mood '${role}' needs the moods of the film (EPISODE.mood: its number or { main, second, relief })`);
    let name = role ? /** @type {any} */ (set)[role] : c.mood ?? (c.grade ? undefined : set ? (n > 3 && i === calm ? set.relief : n > 2 && i >= Math.ceil(n / 3) && i < Math.ceil((n * 2) / 3) ? set.second : set.main) : M);
    if (name === 'violet' && set && c.mood !== 'violet') { if (violet) name = set.main; violet = true; }
    if (set && !c.mood && !c.grade && i > 3 && [1, 2, 3, 4].every((d) => out[keys[i - d]] === name)) name = [set.main, set.second, set.relief].find((m) => m !== name && !(m === 'violet' && violet)) ?? name, violet ||= name === 'violet'; // (four running at most)
    if (name !== undefined && !MOODS[/** @type {keyof typeof MOODS} */ (name)]) throw new Error(`chapter ${k}: no mood "${name}" (have: ${Object.keys(MOODS).join(' ')})`);
    out[k] = name;
  });
  return out;
}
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
  { const blows = planHits(EP.chapters, (EP.seed ?? 7114) + [...String(EP.slug ?? '')].reduce((a, c) => a + c.charCodeAt(0), 0)), kept = (C.rows ?? []).map((/** @type {any} */ r, /** @type {number} */ i) => { const q = blows.get(EP.chapters[ch].rows[i]), asked = Boolean(HITS[r.hit]); return q ? { ...r, ...q } : asked ? { ...r, asked } : r; }); if (C.rows) C = bringHits({ ...C, rows: kept }, warn); }
  const playW = num(C.worldW ?? 1440, 'worldW'), worldH = num(C.worldH ?? H, 'worldH'), ground = num(C.ground ?? 216, 'ground'), seed = ((EP.seed ?? 7114) + ch * 101) >>> 0;
  if (playW < W || worldH < H) throw new Error(`chapter ${ch}: a world is at least ${W} x ${H}, got ${playW} x ${worldH}`);
  const biomesOf = { ...BIOMES, ...(EP.biomes ?? {}) }, objectsOf = { ...OBJECTS, ...(EP.objects ?? {}) }, effectsOf = { ...EFFECTS, ...(EP.effects ?? {}) }, actorsOf = { ...ACTORS, ...(EP.actors ?? {}) };

  // places
  // (one kind of place, one person: one look through the whole film)
  const nameSeed = (/** @type {string} */ name) => ((EP.seed ?? 7114) + [...name].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 9973, 7)) >>> 0, kindsSeen = /** @type {Record<string, number>} */ ({});
  const moodName = moodsOf(EP)[ch];
  const places = (C.biomes ?? [C.biome ?? { kind: Object.keys(biomesOf)[0] }]).map((/** @type {any} */ b, /** @type {number} */ i, /** @type {any[]} */ all) => {
    const def = look(biomesOf, b.kind, 'biome');
    return { def, opts: { x0: Math.round((i * playW) / all.length), x1: Math.round(((i + 1) * playW) / all.length), ground, seed: nameSeed(b.kind) + 17 * (kindsSeen[b.kind] = (kindsSeen[b.kind] ?? -1) + 1), ...(moodName ? { mood: moodName } : {}), ...b } };
  });
  const grade = C.grade ?? MOODS[/** @type {keyof typeof MOODS} */ (moodName)]?.grade ?? places[0].def.grade ?? (places[0].def.outdoor ? 'night' : 'archive'), mood = P.gradeOf(grade), air = C.air ?? places[0].def.air ?? mood.air;
  const S3 = /** @type {any} */ (spaceLib), inserts = (C.inserts ?? []).map((/** @type {any} */ q, /** @type {number} */ i) => ({ ...q, id: q.id ?? `insert${i + 1}`, def: look(INSERTS, q.kind, 'insert'), x0: playW + W * i, seed: q.seed ?? seed + 311 * (i + 1) }));
  const portraits = query.has('portraits') ? query.get('portraits') !== '0' : EP.portraits ?? PORTRAITS, stageX = playW + W * inserts.length, closeups = Boolean(portraits && (C.people ?? []).length && stageX + W <= 8192), worldW = stageX + (closeups ? W : 0);
  if (worldW > 8192) throw new Error(`chapter ${ch}: ${worldW} px with its ${inserts.length} inserts; a layer holds 8192: fewer inserts or a smaller world`);
  const rig = places[0].opts.rig ?? places[0].def.rig ?? (places[0].def.outdoor ? 'openLand' : 'room');
  const eye = { ...(places[0].def.camera ?? {}), ...(places[0].opts.camera ?? {}) }, hero = C.hero ?? eye.hero ?? S3.VIEWS?.[rig]?.hero ?? 62;
  // (the light from everywhere in a house is that of its mood: the dark leans to the cool one of its two lights)
  const shadeOf = (/** @type {any} */ b) => { const M = /** @type {any} */ (MOODS)[b.opts.mood ?? moodName ?? moodOfGrade(grade)], s = b.def.outdoor ? (skyMood(b, grade) ? /** @type {any} */ (MOODS)[/** @type {string} */ (skyMood(b, grade))].open : null) : ['mine_cave', 'ship_cabin'].includes(b.opts.kind) ? M?.shade?.map((/** @type {number} */ v) => v * 1.7) : M?.shade; return s ? { ambient: s } : {}; };
  const lens = { rig, worldW: playW, worldH, ground, grade, seed: places[0].opts.seed, ...eye, hero, ...shadeOf(places[0]) }, space = S3.createSpace ? S3.createSpace(lens) : null;

  // Several places in one chapter: each fills a space of its own, as wide as its part of the chapter, seen through the lens of the first; what it knows of itself
  // (opts, marks, movers, things behind the lane) is in px from its own left end. `space` is then only the lens, and holds the lamps of all
  places.forEach((/** @type {any} */ b, /** @type {number} */ i) => {
    b.i = i; b.x0 = b.opts.x0; b.w = b.opts.x1 - b.opts.x0;
    if (places.length === 1 || !space) { b.space = space; b.x0 = 0; b.w = playW; b.own = b.opts; return; }
    if (b.w < W) throw new Error(`chapter ${ch}: the place ${b.opts.kind} is ${b.w} px wide, a picture ${W}`);
    const { f, horizon, hero: _h, ...cam } = { ...(b.def.camera ?? {}), ...(b.opts.camera ?? {}) };
    b.own = { ...b.opts, x0: 0, x1: b.w }; b.made = { rig: b.opts.rig ?? b.def.rig ?? (b.def.outdoor ? 'openLand' : 'room'), worldW: b.w, worldH, ground, grade, seed: b.opts.seed, ...cam, f: space.f, horizon: space.horizon / H, hero, ...shadeOf(b) }; b.space = S3.createSpace(b.made);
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
    // (a door that a blow comes through does not fall shut behind it: it stays in by an inch)
    if (!q.steps && !q.state && /door/.test(q.kind) && look(objectsOf, q.kind, 'object').states?.includes('ajar')) { const r = (C.rows ?? []).find((/** @type {any} */ v) => v.beat === 'startle' && (v.through ?? v.threat) === (q.id ?? q.kind)); if (r) q = { ...q, steps: r.hit === 'struck' ? blownOpen(r, clock) : [{ p: r.p, f: r.f ?? 0, state: 'ajar', open: 0.42 }] }; }
    // (what else is hit is drawn alive, so that it can jump; a pane that bursts is broken from then on)
    if (!q.steps && !/door/.test(q.kind)) { const r = (C.rows ?? []).find((/** @type {any} */ v) => v.hit === 'struck' && (v.through ?? v.threat) === (q.id ?? q.kind)); if (r) { const had = look(objectsOf, q.kind, 'object').states ?? [], burst = had.includes('broken') && (C.says ?? []).some((/** @type {any} */ v) => Math.floor(v.p) === Math.floor(r.p) && /burst|broke|shatter|smash/i.test(v.words ?? '')); q = { ...q, steps: [{ p: r.p, f: r.f ?? 0, ...(burst ? { state: 'broken' } : q.state ? { state: q.state } : {}) }] }; } }
    const def = look(objectsOf, q.kind, 'object'), l = laneOf(q.depth ?? 0), id = idOf(q, q.kind), size = def.size ?? [40, 40];
    const at = { seed: nameSeed(`${q.kind}:${id}`), ...q, id, x: num(q.x, `object ${id}: x`), y: num(q.y ?? l.y, `object ${id}: y`), lane: l }, m = def.mark?.(at, l) ?? [at.x, at.y - (size[1] * l.scale) / 2], big = (l.size / 62) * (q.scale ?? 1);      // (big: px it is really drawn with for each of its own, where people are larger than 62)
    mark(id, { kind: q.kind, turn: q.dir ?? 1, x: m[0], y: m[1], w: (q.w ?? size[0]) * l.scale, h: (q.h ?? size[1]) * l.scale, real: [(q.w ?? size[0]) * big, (q.h ?? size[1]) * big, big], par: l.p, depth: l.depth, window: q.p === undefined ? null : windowOf(q.p, clock), closeup: null });
    // (local: the same thing in px of its own place; off: how far its lane px are to the right of them)
    const home = placeAt(at.x), local = home.x0 ? { ...at, x: at.x - home.x0 } : at;
    return { def, o: at, local, home, off: Math.round(home.x0 * l.p), lane: l, id };
  });
  for (const q of inserts) {
    const m = q.def.mark?.({ ...q, x: q.x0 }) ?? [q.x0 + W / 2, H / 2];
    mark(q.id, { x: m[0], y: m[1], bay: { id: q.id, x0: q.x0, kind: q.kind === 'closeup' ? 'insert' : q.kind, nearest: q.def.nearest } });
  }
  /** @type {Record<string, ReturnType<typeof createTrack>>} */
  const tracks = {};
  // (who goes somewhere while his gesture is one of BACKWARDS goes there backwards: the track keeps his face)
  const backs = (/** @type {any} */ q, /** @type {any} */ s) => { const t = clock.at(s.p, s.f ?? 0), g = [...(q.path ?? [])].filter((v) => v.gesture !== undefined && clock.at(v.p, v.f ?? 0) <= t).sort((a, b) => clock.at(a.p, a.f ?? 0) - clock.at(b.p, b.f ?? 0)).pop()?.gesture; return BACKWARDS.has(String((g === undefined ? q.gesture : g)?.name ?? (g === undefined ? q.gesture : g))); };
  /** px a second of a step that says how he goes: slow, walk, fast, run, or crawl (on hands and knees: under a beam, through a duct) */
  const paceOf = (/** @type {any} */ s, /** @type {string} */ id) => { if (s.pace === undefined || s.pace === null) return undefined; if (!Object.hasOwn(PACES, s.pace)) throw new Error(`${id} p${s.p}: no pace "${s.pace}" (have: ${Object.keys(PACES).join(' ')})`); return PACES[/** @type {'slow'} */ (s.pace)]; };
  const wayOf = (/** @type {any} */ q, /** @type {Lane} */ l, /** @type {string} */ id) => createTrack({ x: num(q.x, `${id}: x`) * l.p, dir: q.dir ?? 1, speed: (q.speed ?? 24) * l.p,
    path: (q.path ?? []).filter((/** @type {any} */ s) => s.x !== undefined).map((/** @type {any} */ s) => { const v = s.speed ?? paceOf(s, id); return { ...s, x: s.x * l.p, back: backs(q, s), speed: v === undefined ? undefined : v * l.p }; }) }, clock);
  // Who carries the chapter: the film names a role (lead: 'fisherman'); a chapter may name another, or nobody (null). There is no default figure, and the "I" of
  // the one who tells puts nobody on the screen (CONTRACT.md, addendum 2)
  const leadRole = C.lead !== undefined ? C.lead || null : EP.lead !== undefined ? EP.lead || null : undefined, cast = C.people ?? [];
  if (leadRole) look(/** @type {any} */ (ROLES), leadRole, 'role');
  const leadAt = leadRole === null ? -1 : [(/** @type {any} */ q) => q.lead === true, (/** @type {any} */ q) => q.id === 'lead', (/** @type {any} */ q) => Boolean(leadRole) && (q.role ?? leadRole) === leadRole].map((f) => cast.findIndex((/** @type {any} */ q) => q.role !== 'shadow' && f(q))).find((n) => n >= 0) ?? -1;
  /** who is there for some paragraphs, and a beat close by names him outside of them: he is there for that beat too */
  const called2 = (/** @type {string} */ id, /** @type {number[]} */ w, /** @type {any} */ p) => {
    let [a, b] = w; for (const r of C.rows ?? []) if (r.beat && (r.who === id || r.threat === id)) { const T = clock.at(r.p, r.f ?? 0), far = Math.min(...[p].flat().map((v) => Math.abs(Math.floor(r.p) - v))); if ((T < a + 1 || T > b - 1) && far <= 3) { a = Math.min(a, T - 9); b = Math.max(b, T + 7); warn(`${id}: there in p${JSON.stringify(p)}, and the ${r.beat} of p${r.p} is about him: he is there for it too`); } }
    return [Math.max(0, a), b];
  };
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
    const track = wayOf(rec, l, id), window = q.p === undefined ? null : called2(id, windowOf(q.p, clock), q.p);
    // (on hands and knees from that step until one that walks, stands or does something else)
    const steps2 = [...(q.path ?? [])].sort((/** @type {any} */ a, /** @type {any} */ b) => clock.at(a.p, a.f ?? 0) - clock.at(b.p, b.f ?? 0)); { let down = false; steps2.forEach((/** @type {any} */ s, /** @type {number} */ i) => { if (s.pace === 'crawl') { down = true; steps2[i] = { ...s, clip: s.clip ?? 'crawlKnees' }; } else if (down && ['x', 'pose', 'gesture', 'clip', 'act'].some((k) => s[k] !== undefined)) { down = false; steps2[i] = { clip: null, ...s }; } }); }
    // (what his torch or rifle points at holds until he walks on or turns round: then the light goes ahead again)
    { let aim = /** @type {any} */ (null); steps2.forEach((/** @type {any} */ s, /** @type {number} */ i) => { if (s.aimAt !== undefined) aim = s.aimAt ? { dir: s.dir } : null; else if (aim && (s.x !== undefined || (s.dir && aim.dir && s.dir !== aim.dir))) { aim = null; steps2[i] = { ...s, aimAt: null }; } else if (aim && s.dir) aim.dir ??= s.dir; }); }
    const cues = steps2.map((/** @type {any} */ s) => ({ t: clock.at(s.p, s.f ?? 0), set: Object.fromEntries(STATE.filter((k) => s[k] !== undefined).map((k) => [k, s[k]])) })).filter((/** @type {any} */ s) => Object.keys(s.set).length).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t - b.t);
    if (!l.depth) tracks[id] = track;
    mark(id, { x: track.at(0).x / l.p, y: l.y - l.size * 0.9 * (FACE[/** @type {'stand'} */ (q.pose ?? 'stand')] ?? 0.88), par: l.p, depth: l.depth, person: true, pose: q.pose, goes: (q.path ?? []).some((/** @type {any} */ s) => s.x !== undefined), shadow: Boolean(q.shadow), narrates: Boolean(q.shadow && q.pose === 'narrate'), window, closeup: closeups ? `${id}:closeup` : null, face: closeups && i < 2 && !['sleep', 'lie'].includes(q.pose), at: (/** @type {number} */ t) => ({ x: track.at(t).x / l.p }) });
    if (closeups) marks[`${id}:closeup`] = { x: stageX + W / 2, y: BIG_Y - Math.round(BIG * 0.86), faces: (/** @type {number} */ t) => track.at(t).dir, bay: { id: `${id}:closeup`, x0: stageX, kind: 'closeup', who: id } };
    return { id, role, rec, lane: l, track, cues, window, seed: q.seed ?? nameSeed(`${role}:${id}`) };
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
  for (const c of people) { const m = marks[c.id], b = sizeOf(c); Object.assign(m, b, { free: FREE.has(c.rec.pose) && !c.rec.on && c.rec.seatY === undefined && c.rec.rungY === undefined, id: c.id, met: !c.lane.depth && !c.rec.silhouette && (c.rec.size ?? 1) >= 0.5, up: Math.max(0.5, 1 - (c.lane.y + (c.rec.dy ?? 0) - m.y) / b.h) }); }
  const actors = moving(C.actors ?? [], actorsOf, 'actor'), effects = moving(C.effects ?? [], effectsOf, 'effect');

  const who = (/** @type {string} */ id, /** @type {string} */ what) => { if (!people.some((/** @type {any} */ c) => c.id === id)) throw new Error(`chapter ${ch}: ${what} over "${id}", and there is no such person`); return id; };
  /** signs the chapter asks for itself. Whoever walks stands still for them */
  const own = [...(C.emotes ?? []).map((/** @type {any} */ q) => ({ ...q, t0: clock.at(q.p, q.f ?? 0) })), ...(C.people ?? []).flatMap((/** @type {any} */ q, /** @type {number} */ i) => (q.path ?? []).filter((/** @type {any} */ s) => s.emote).map((/** @type {any} */ s) => ({ who: people[i].id, kind: s.emote, t0: clock.at(s.p, s.f ?? 0) })))]
    .map((q) => { const def = look(EMOTES, q.kind, 'emote'); return { who: who(q.who, 'an emote'), kind: q.kind, t0: q.t0, t1: Math.min(duration, q.t0 + (q.dur ?? def.dur)), ...(q.items ? { items: q.items } : {}), ...(q.mood ? { mood: q.mood } : {}) }; }).sort((a, b) => a.t0 - b.t0);
  const stop = (/** @type {any} */ q) => { if (!q.moves && !EMOTES[q.kind].free) people.find((/** @type {any} */ c) => c.id === q.who)?.track.pause(q.t0, q.t1 + REST / 24); };
  // what can be seen from where: the place is built once more, without light, to look at; it finds the doors and windows of the place as well
  const folk = (/** @type {number} */ t) => people.filter((/** @type {any} */ c) => !marks[c.id].narrates && (!c.window || (t >= c.window[0] && t < c.window[1]))).map((/** @type {any} */ c) => ({ id: c.id, x: c.track.at(t).x / c.lane.p, y: c.lane.y + (c.rec.dy ?? 0), ...sizeOf(c), depth: c.lane.depth, par: c.lane.p }));
  const sight = space && C.sight !== false ? surveys({ places, objects, opts: { rig, worldW: playW, worldH, ground, grade, seed: places[0].opts.seed, ...eye, hero }, laneOf, marks, clock, air, folk, warn }) : null;
  sight?.settle(marks, (/** @type {string} */ m) => warn(`chapter ${ch}: ${m}`));
  // a scare needs something of the place (beds, a window, a door): it takes the one nearest to who it comes for. Where there is none another comes, or, if the film named it, an error
  C = { ...C, rows: (C.rows ?? []).map((/** @type {any} */ r) => {
    if (r.beat !== 'startle' || !HITS[r.hit]) return r;
    // (the doors and windows of the walls as they are built: a mark may know no more of them than the sill)
    if (HITS[r.hit].needs && sight?.ways) for (const w of sight.ways) { const had = Object.entries(marks).find(([id, m]) => !m.bay && (w.kind === 'gap' ? /^window/.test(id) : id.startsWith(w.kind)) && Math.abs(m.x - w.x) < 24 && Math.abs((m.depth ?? 0) - w.depth) < 1); if (had) { if (!had[1].kind && had[1].h < w.h) Object.assign(had[1], { y: w.y, w: w.w, h: w.h, x: w.x, depth: w.depth, par: w.par }); } else if (w.kind !== 'gap') { let i = 1, id = w.kind; while (marks[id]) id = `${w.kind}${++i}`; marks[id] = { id, x: w.x, y: w.y, w: w.w, h: w.h, depth: w.depth, par: w.par, closeup: null, empty: true, found: true }; } }
    // (every bed of the place, not only the one that has a name)
    if (r.hit === 'all_doors') (sight?.cells ?? []).forEach((/** @type {any} */ w, /** @type {number} */ i) => { marks[`door_cell${i + 1}`] ??= { id: `door_cell${i + 1}`, x: w.x, y: w.y, w: w.w, h: w.h, depth: w.depth, par: w.par, closeup: null, found: true }; });
    if (r.hit === 'beds') for (const w of sight?.beds ?? []) if (!Object.entries(marks).some(([id, m]) => /^bed|gurney/i.test(id) && Math.abs(m.x - w.x) < 14 && Math.abs((m.depth ?? 0) - w.depth) < 0.9)) { let i = 1; while (marks[`bed${i}`]) i++; marks[`bed${i}`] = { id: `bed${i}`, x: w.x, y: w.y, w: w.w, h: w.h, depth: w.depth, par: w.par, closeup: null, found: true }; }
    const T = clock.at(r.p, r.f ?? 0), hitOn = r.hit === 'struck' ? r.through ?? r.threat : null, me = marks[marks[hitOn] ? hitOn : r.who ?? r.threat ?? r.through], x = me?.at ? me.at(T).x : me?.x ?? 0, b = placeAt(x), { asked, ...row } = r;
    // (within one picture: px of the lane it stands in)
    const near = (/** @type {RegExp} */ re, /** @type {number} */ px) => Object.entries(marks).filter(([id, m]) => !m.bay && !m.person && id !== r.who && (re.test(id) || re.test(m.kind ?? '')) && (m.w ?? 40) >= px && placeAt(m.x).i === b.i && Math.abs(m.x - x) * m.par < 330).map(([id, m]) => ({ id, d: Math.abs(m.x - x) * m.par })).sort((p, q) => p.d - q.d);
    // (and really in it: the camera is set up as the blow will set it, and looked through. So many of its marks whole, open to the eye and large enough)
    const sees = (/** @type {string} */ n, /** @type {string} */ id, /** @type {boolean} */ plain) => {
      const H2 = HITS[n], who = (n === 'struck' ? atIt(id) : r.who) ?? null, it = r.threat && marks[r.threat] && !marks[r.threat].bay ? r.threat : null, xOf = (/** @type {string} */ v) => (marks[v].at ? marks[v].at(T).x : marks[v].x), { before } = hitView(H2, { who, it, way: id, xOf, side: r.dir ?? 1 });
      const cam = camOf(before, { m: marks[before.on], far: before.toward ? marks[before.toward] : null, t: T, lo: b.opts.x0, hi: Math.max(b.opts.x0, b.opts.x1 - W), W, H, worldH }), [mw, mh] = H2.min ?? [14, 14];
      const good = (/** @type {any} */ m0) => { const m = m0.real ? { ...m0, w: m0.real[0], h: m0.real[1] } : m0; const g = (m.w ?? 40) * cam.zoom >= mw && (m.h ?? 40) * cam.zoom >= mh, q = g ? (sight ? sight.look({ ...m, person: false }, cam, T) : { inside: 1, seen: 1 }) : null; return Boolean(q && q.inside >= 0.8 && (plain || q.seen >= q.inside * 0.7)); };
      return good(marks[id]) && near(/** @type {RegExp} */ (H2.needs), H2.near ?? 0).filter((q) => good(marks[q.id])).length >= (H2.least ?? 1);
    };
    /** whoever stands at the thing that is hit: he gets it, not who stands in the next room */
    const at3 = (/** @type {string} */ v) => (marks[v].at ? marks[v].at(T).x : marks[v].x), atIt = (/** @type {string} */ id) => { const all = people.filter((/** @type {any} */ c) => !marks[c.id].narrates && !c.rec.shadow && (c.lane.depth ?? 0) < 1 && (!c.window || (T >= c.window[0] && T < c.window[1]))).map((/** @type {any} */ c) => ({ id: c.id, d: Math.abs(at3(c.id) - marks[id].x) })).sort((/** @type {any} */ a, /** @type {any} */ b) => a.d - b.d), own = all.find((/** @type {any} */ v) => v.id === r.who); return own && own.d < 150 ? own.id : all[0]?.d < 210 ? all[0].id : r.who; };
    const got = fitHit(row, { kinds: [b.opts.kind], actors: (C.actors ?? []).map((/** @type {any} */ q) => ({ ...q, id: q.id ?? q.kind })), asked, near, sees, ...(HITS[r.hit].boat || (r.others ?? []).some((/** @type {string} */ n) => HITS[n].boat) ? { seated: people.some((/** @type {any} */ q) => q.id === r.who && ['row', 'sit'].includes(q.rec.pose) && (C.actors ?? []).some((/** @type {any} */ v) => BOAT.test(v.kind) && Math.abs((marks[v.id ?? v.kind]?.at?.(T).x ?? v.x) - x) < 70)) } : {}) }); if (got.hit !== r.hit) warn(`startle p${r.p}: "${r.hit}" has not what it needs near ${r.who ?? r.threat}: ${got.hit} instead`);
    if (got.hit === 'struck') { const by = atIt(got.through); if (by && by !== got.who) got.by = by; }
    // (nothing says from where: from the side whose wall the lamps reach, so that it stands before something light)
    if (got.dir === undefined && !got.through && !(r.threat && marks[r.threat] && !marks[r.threat].bay) && r.who && space?.lampsList) { const glow = (/** @type {number} */ d) => space.lampsList.reduce((/** @type {number} */ n, /** @type {any} */ l) => { const q = l.x * space.ppm - x - d * 110; return n + (l.kind === 'sun' ? 0 : (l.k ?? 1) * Math.exp(-(q * q) / 7000)); }, 0), e = glow(1) - glow(-1); if (Math.abs(e) > 0.15) got.dir = Math.sign(e); }
    // (several of a kind: the picture goes to the side where more of them are)
    const G = HITS[got.hit], many = got.dir !== undefined ? [] : G.beast === 'herd' ? (C.actors ?? []).filter((/** @type {any} */ q) => BEAST.test(q.kind)).map((/** @type {any} */ q) => marks[q.id ?? q.kind]).filter(Boolean).map((/** @type {any} */ m) => (m.at ? m.at(T).x : m.x)) : (G.least ?? 1) > 1 && G.needs ? near(G.needs, G.near ?? 0).map((q) => marks[q.id].x) : [];
    const lean = many.filter((/** @type {number} */ q) => Math.abs(q - x) > 24 && Math.abs(q - x) < 340).reduce((/** @type {number} */ n, /** @type {number} */ q) => n + Math.sign(q - x), 0); return lean ? { ...got, dir: Math.sign(lean) } : got;
  }) };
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
  // what is being said, and what has to be seen of it
  const says = bindSays(C.says ?? [], clock, query, warn, marks), faults = /** @type {string[]} */ ([]), parts = /** @type {number[][]} */ ([]);
  for (const q of says) for (const k of ['on', 'thing']) if (q[k] && !marks[q[k]]) throw new Error(`chapter ${ch}: says p${q.p} "${q.words}": ${k} "${q[k]}", and there is no such thing here (have: ${Object.keys(marks).join(' ')})`);
  for (const q of says) for (const w of q.whos) who(w, `says p${q.p} "${q.words}"`);
  // (what is said of an animal it does: a state ("was under the table with its ears flat") from the start, an act when its words come; its own acts stay)
  for (const q of says) {
    const a = actors.find((/** @type {any} */ v) => v.id === q.thing) ?? (q.whos.length ? null : actors.find((/** @type {any} */ v) => v.id === q.on)); if (!a || q.act || (q.whos.length && a.id !== q.thing) || !CREATURE_ACTS[a.opts.kind]) continue;
    const act = actSaid(a.opts.kind, q.words); if (!act) continue; const own = a.opts.acts ?? [], x = a.mark.at ? a.mark.at(q.t0).x : a.opts.x ?? a.mark.x, stays = ['stand', 'sit', 'lie', 'rest', 'sleep', 'cower'].includes(act); if (own.some((/** @type {any[]} */ v) => Math.abs(v[0] - q.t0) < 2)) continue;
    const low = q.words.toLowerCase(), near = (/** @type {(k: string) => boolean} */ is) => objects.map((/** @type {any} */ v) => ({ x: v.o.x, kind: v.o.kind })).filter((/** @type {any} */ v) => is(v.kind) && placeAt(v.x) === placeAt(x)).sort((/** @type {any} */ v, /** @type {any} */ w) => Math.abs(v.x - x) - Math.abs(w.x - x))[0]?.x, by = [q.on, q.thing].filter((id) => id && id !== a.id && marks[id] && !marks[id].bay).map((id) => (marks[id].at ? marks[id].at(q.t0).x : marks[id].x))[0] ?? near((k) => k.split('_').some((w) => low.includes(w))) ?? near((k) => /door|gate|hatch|window/.test(k));
    if (stays && !own.length && !a.opts.pose && /\b(?:was|were|had|lay|slept|kept|stayed|would)\b/i.test(q.words)) { a.opts.pose = act; continue; }
    if (a.opts.track && ['bolt', 'lunge', 'backAway'].includes(act)) { warn(`says p${q.p} "${q.words}": ${a.id} has a path of its own, so it does not ${act}`); continue; }
    const side = by === undefined ? a.opts.dir ?? 1 : Math.sign(by - x) || 1, room = placeAt(x).opts, to = (/** @type {number} */ v) => Math.round(Math.max(room.x0 + 30, Math.min(room.x1 - 30, v)));
    const arg = act === 'barkAt' || act === 'scratch' ? Math.round(by ?? x + side * 60) : act === 'bolt' ? to(x - side * 260) : act === 'lunge' ? to(by ?? x + side * 70) : act === 'backAway' ? 34 : { hold: Math.max(1.6, Math.round((q.t1 - q.t0 + 0.8) * 10) / 10) };
    const T = Math.max(0, q.t0 - 0.15), ran = (/** @type {number} */ T0, /** @type {number} */ from, /** @type {number} */ x1, /** @type {number} */ v) => { const m = marks[a.id], was = m.at, x0 = from; m.at = (/** @type {number} */ t) => (t < T0 ? was?.(t) ?? { x: x0 } : { x: x0 + Math.sign(x1 - x0) * Math.min(Math.abs(x1 - x0), (t - T0) * v) }); a.mark.at = m.at; };
    // (at a door it has to be there first: it runs to it)
    const there = act === 'scratch' && !a.opts.track && Math.abs(arg - x) > 46 && T > 1.6 ? to(arg - side * 24) : null; if (there !== null) { a.opts.acts = [...own, [T - 1.6, 'bolt', there]]; ran(T - 1.6, x, there, 190); }
    a.opts.acts = [...(a.opts.acts ?? []), [T, act, arg]].sort((v, w) => v[0] - w[0]);
    if (act === 'bolt' || act === 'lunge') ran(T, x, arg, 190); else if (act === 'backAway') ran(T, x, to(x - side * 34), 20);
  }
  // (what is said of a thing just after a blow: the beat shows it behind the face of who saw it)
  for (const r of C.rows ?? []) if (r.beat === 'startle') {
    delete r.tells; const T = clock.at(r.p, r.f ?? 0), q = says.find((/** @type {any} */ v) => v.t0 > T - 0.5 && v.t0 < T + 4.5 && v.t1 > T + 1 && [v.thing, v.on].some((id) => id && marks[id] && !marks[id].person && !marks[id].bay)); if (q) r.tells = { on: [q.thing, q.on].find((id) => id && marks[id] && !marks[id].person && !marks[id].bay), t0: q.t0, t1: q.t1 };
  }
  for (const r of C.rows ?? []) if (r.beat) { const b = expandBeat(r, clock, marks).parts; const hit = b.find((v) => v.r.part === 'hit'); if (b.length) parts.push([hit ? Math.max(b[0].t0, hit.t0 - 1) : b[0].t0, b[b.length - 1].t1]); }
  for (const c of people) c.rec.says = partsOf(says, c.id, marks).filter((/** @type {any} */ q) => !parts.some(([a, b]) => q.t0 >= a && q.t0 < b));
  const needy = (/** @type {any} */ c) => [c.rec, ...(c.rec.path ?? [])].some((s) => [ACTIONS[typeof s.gesture === 'string' ? s.gesture : s.gesture?.name]].some((A) => A?.needs || A?.back)), mates = (/** @type {any} */ c) => (c.rec.says.some((/** @type {any} */ q) => q.mate || q.still) ? 0 : 1);
  const staged = C.stage === false && !says.length && !people.some(needy) ? [] : people.map((/** @type {any} */ c, /** @type {number} */ i) => ({ c, i })).sort((/** @type {any} */ a, /** @type {any} */ b) => mates(a.c) - mates(b.c) || a.i - b.i).map((/** @type {any} */ { c, i }) => {
    if (c.lane.depth && !needy(c) && !c.rec.says.length && !(c.rec.path ?? []).some((/** @type {any} */ s) => s.act)) return { acts: [], moments: [] };
    const ref = wayOf(c.rec, c.lane, c.id), busy = [...beatTimes.filter((q) => !q.who || q.who === c.id).map((q) => [q.t0, q.t1]), ...own.filter((q) => q.who === c.id).map((q) => [q.t0 - 0.5, q.t1 + 0.6]), ...(c.window ? [[-1, c.window[0]], [c.window[1], duration + 1]] : [])];
    return stagePerson({ id: c.id, rec: { ...c.rec, ...(c.lane.depth || C.stage === false ? { stage: false } : {}) }, track: c.track, home: ref.at, main: i === leadAt, size: c.lane.size, par: c.lane.p }, { fault: (m) => faults.push(m), marks, clock, duration, playW, bounds: (x) => { const b = placeAt(x); return [b.opts.x0, b.opts.x1]; }, ground, seed: seed + 41 * i, busy, tense: (t) => beatTimes.some((q) => ['startle', 'dread', 'reveal'].includes(q.beat) && t > q.t0 - 24 && t < q.t1 + 8), warn });
  });
  const moments = staged.flatMap((/** @type {any} */ q) => q.moments).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t0 - b.t0);
  own.forEach(stop);
  // the first picture of a film is what it promises: the thing of its first dread or blow, in the place it will be met (cold: a mark, or false)
  const firstCh = ch === Math.min(...Object.keys(EP.chapters).map(Number)), omen = [...(C.rows ?? [])].filter((/** @type {any} */ r) => ['startle', 'dread', 'reveal'].includes(r.beat) && r.threat && marks[r.threat] && !marks[r.threat].bay).sort((/** @type {any} */ a, /** @type {any} */ b) => a.p + (a.f ?? 0) - b.p - (b.f ?? 0))[0];
  const cold = C.cold === undefined || C.cold === true ? ((firstCh && !says.some((/** @type {any} */ q) => q.t0 < 4.2)) || C.cold ? omen?.threat ?? null : null) : C.cold || null;
  if (typeof cold === 'string' && !marks[cold]) throw new Error(`chapter ${ch}: cold "${cold}" is no mark (have: ${Object.keys(marks).join(' ')})`);
  /** what is named when, as marks: &names=<second>:<word>,... (word_clock.mjs, film_check) */
  const namedOf = () => {
    const by = new Map(); for (const [k, list] of /** @type {[string, any[]][]} */ ([['people', people], ['objects', objects], ['actors', actors], ['inserts', inserts]])) (C[k] ?? []).forEach((/** @type {any} */ q, /** @type {number} */ i) => { const id = list[i]?.id; if (id && marks[id]) for (const w of termsOf(q)) by.set(w, [...(by.get(w) ?? []), id]); });
    return (query.get('names') ?? '').split(',').filter(Boolean).map((v) => { const [t, w] = v.split(':'); if (!Number.isFinite(Number(t)) || !w) throw new Error(`names: "${v}": <second>:<word>`); return { t: Number(t), word: w, ids: by.get(w) ?? [] }; }).filter((q) => q.ids.length);
  };
  const shots = compileShots(C.rows ?? [], { cold, says: shotsOf(says, parts, marks, { W, H, duration, warn }), main: leadAt >= 0 && !people[leadAt].lane.depth ? people[leadAt].id : undefined, sight, moments, marks, clock, cover: C.cover, tracks, W, H, playW, worldH, seed, warn, signs: own, named: namedOf(), opening: ch === Math.min(...Object.keys(EP.chapters).map(Number)) ? OPENING.seconds : 0, places: places.map((/** @type {any} */ b) => ({ x0: b.opts.x0, x1: b.opts.x1, joins: b.opts.joins })) });
  /** two places never see each other */
  const inPlace = (/** @type {any} */ q, /** @type {number} */ mid) => { const m = marks[q.id] ?? q.mark, s = shots.find((/** @type {any} */ v) => mid < v.t1) ?? shots[shots.length - 1]; return !m || m.bay || q.whole || s.bay || s.place === placeAt(m.at ? m.at(mid).x : m.x).i; };
  /** hidden for a while: a threat that only the blow shows @type {any[]} */
  const gates = shots.gates;
  // (a scare that draws them itself: the herd with its heads turned, the boat that tips and who is in it)
  for (const s of shots) if (s.blow && !s.blow.quiet) { const H = HITS[s.blow.kind], ids = H.beast === 'herd' ? actors.filter((/** @type {any} */ q) => BEAST.test(q.opts.kind)) : H.boat ? [...actors.filter((/** @type {any} */ q) => BOAT.test(q.opts.kind)).slice(0, 1), { id: s.blow.who }] : []; for (const q of ids) gates.push({ id: q.id, t0: s.t0, t1: s.t1 }); }
  /** is somebody or something there in this shot? One answer for the whole of it: nobody comes or goes before our eyes @param {{ id: string, window: number[] | null }} q @param {number} mid the middle of the shot */
  const present = (q, mid) => (places.length < 2 || inPlace(q, mid)) && (shots.cold && mid < shots.cold.t1 && mid > shots[0].t1 && q.id === shots.cold.on ? true : (!q.window || (mid >= q.window[0] && mid < q.window[1])) && !gates.some((g) => g.id === q.id && mid >= g.t0 && mid < g.t1));
  for (const q of shots.emotes) { look(EMOTES, q.kind, 'emote'); who(q.who, 'an emote'); if (!shots.some((/** @type {any} */ s) => s.type === 'follow' && s.who === q.who && s.t0 < q.t1 && s.t1 > q.t0)) stop(q); }
  const emotes = [...shots.emotes, ...own].sort((a, b) => a.t0 - b.t0);
  for (const a of shots.acts) if (a.set.dir === 'toward' || a.set.dir === 'away') {
    const far = marks[a.set.lookAt ?? a.set.threat], c = people.find((/** @type {any} */ q) => q.id === a.who), way = a.set.dir === 'away' ? -1 : 1; delete a.set.threat; if (way < 0) delete a.set.lookAt;
    a.set.dir = way * (far && c ? Math.sign((far.at ? far.at(a.t0).x : far.x) - c.track.at(a.t0).x / c.lane.p) || 1 : 1);
  }
  // somebody who comes nearer by px, with stops, while the camera stands: where to, and how far before they touch
  for (const a of shots.acts) if (a.creep) { const m = marks[a.who], far = marks[a.creep.toward], gap = (far.at ? far.at(a.t0).x : far.x) - (m.at ? m.at(a.t0).x : m.x); a.creep = { ...a.creep, dir: Math.sign(gap) || 1, most: Math.max(0, Math.round(Math.abs(gap) - hero * 0.5)) }; }
  for (const s of shots) if (s.bay && !inserts.some((/** @type {any} */ q) => q.id === s.bay)) s.closeup = marks[s.bay].bay.who;
  // whoever stands close to where it strikes starts as well, not only the one it is for
  for (const r of C.rows ?? []) if (r.beat === 'startle' && r.hit) {
    const T = clock.at(r.p, r.f ?? 0), at = marks[r.through] ?? marks[r.who] ?? marks[r.threat], x = at?.at ? at.at(T).x : at?.x;
    for (const c of people) if (at && !marks[c.id].bay && c.id !== r.who && c.id !== r.threat && !c.lane.depth && FREE.has(c.rec.pose) && !c.rec.on && !c.rec.silhouette && present(c, T + 0.1) && Math.abs(c.track.at(T).x - x) < 170) shots.acts.push({ who: c.id, t0: T + 0.12, t1: T + 3.4, set: { gesture: { name: 'recoil', t0: T + 0.12 } } });
  }
  shots.acts.unshift(...staged.flatMap((/** @type {any} */ q) => q.acts));
  // the camera changes its stand: low, high, through a door (angles.js)
  if (sight && C.angles !== false) {
    const made = /** @type {Record<string, any>} */ ({}), sightOf = (/** @type {string} */ kind, /** @type {number} */ i) => made[kind + i] ??= (() => { const b = places[i], o = { ...(b.made ?? lens), horizon: horizonOf(/** @type {'low'} */ (kind), { ground, ppm: space.ppm, H }) }; return { o, see: survey({ objects, opts: o, laneOf, marks, clock, air, folk, warn() {} }, { ...b, made: b.made ? o : undefined }) }; })();
    pickAngles(shots, { W, H, marks, seed, duration, outdoor: (i) => Boolean(places[i].def.outdoor && !(places[i].def.indoor ?? []).includes(places[i].opts.layout)), sightOf: (k, i) => sightOf(k, i).see,
      folk: (t, i) => folk(t).filter((q) => placeAt(q.x).i === i && present(people.find((/** @type {any} */ c) => c.id === q.id), t)), warn, evalAt: (t) => evalShot(shots, t, duration, W, H, worldW, worldH, seed) });
    for (const s of shots) if (s.angle === 'low' || s.angle === 'high') (places[s.place].stands ??= {})[s.angle] = sightOf(s.angle, s.place).o;
  }
  const plan = { faults, moodName: moodName ?? places[0].opts.mood ?? moodOfGrade(grade), says, kinds: { things: Object.keys(objectsOf), animals: Object.keys(actorsOf) }, lead: leadAt >= 0 ? people[leadAt].id : null, leadNamed: leadRole !== undefined || leadAt >= 0, placeAt, sight, moments, EP, C, ch, clock, duration, seed, W, H, playW, worldW, worldH, ground, hero, grade, mood, air, places, rig, space, laneOf, marks, objects, inserts, stageX, closeups, people, actors, effects, tracks, shots, emotes, own, signOf: (/** @type {string} */ k) => EMOTES[k], portraits: closeups, acts: shots.acts, present, cues: /** @type {any[]} */ ([]), warn };
  plan.beams = beamsOf(plan);
  const heard = cuesOf(plan), kits = /** @type {any[]} */ ([]);
  /** what things with a course of their own sound like ({ cues: [{ t, sound }] }) is known once they are made @param {any} q */
  plan.addKit = (q) => { if (Array.isArray(q.kit?.cues)) kits.push(q); };
  Object.defineProperty(plan, 'cues', { enumerable: true, get: () => [...heard, ...kits.flatMap((q) => q.kit.cues.filter((/** @type {any} */ c) => c.sound && c.t >= 0 && c.t <= duration).map((/** @type {any} */ c) => ({ t: Math.round(c.t * 1000) / 1000, kind: c.sound, k: c.k ?? 0.67, who: q.id })))].sort((a, b) => a.t - b.t || (a.kind < b.kind ? -1 : 1)) });
  return plan;
}

/** gestures of somebody who turns from what frightens him, or has no eyes for it */
const TURNED = new Set(['backAway', 'cower', 'cover', 'shield', 'fallBack', 'pushAway', 'hug', 'sitHug', 'sitWall', 'start', 'coverMouth', 'turnLook', 'talk', 'call', 'wave']);
/**
 * Where a torch shines: on what the picture is about, and who holds it stands turned to it. In a picture of himself: on what the picture before it was about, in the same paragraph.
 * Keyed '<person>:<shot>': { to, dir: the side it lies on, against: the chapter has him look the other way }. film_check reports `against`.
 * @param {any} plan @returns {Record<string, { to: string, dir: number, against: boolean }>}
 */
function beamsOf(plan) {
  const { people, shots, marks, placeAt, clock } = plan, out = /** @type {Record<string, any>} */ ({});
  for (const c of people) {
    if (c.lane.depth || ![c.rec, ...(c.rec.path ?? [])].some((s) => s.torch || s.hold === 'torch')) continue;
    shots.forEach((/** @type {any} */ s, /** @type {number} */ i) => {
      if (s.bay || s.black || s.closeup) return; const t = (s.t0 + s.t1) / 2, st = { ...c.rec }; for (const q of c.cues) if (q.t <= t + 1e-4) Object.assign(st, q.set);
      const g = typeof st.gesture === 'string' ? st.gesture : st.gesture?.name; if (!(st.torch || st.hold === 'torch') || st.torchOff || st.aimAt || TURNED.has(g)) return;
      const here = c.track.at(t), good = (/** @type {any} */ v) => { const m = v && !v.bay && v.on && v.on !== c.id ? marks[v.on] : null; if (!m || m.bare || (m.person && !(m.depth > 0.5)) || !plan.present({ id: v.on, window: m.window, mark: m }, t)) return null; const x = m.at ? m.at(t).x : m.x, d = x - here.x; return placeAt(x) === placeAt(here.x) && Math.abs(d) > 16 && Math.abs(d) < 320 ? { to: v.on, dir: Math.sign(d) } : null; };
      const p = clock.of(t); let got = good(s); if (!got && s.on === c.id) { for (let k = i - 1; k >= 0 && k >= i - 3 && !got && clock.of(shots[k].t1 - 0.1) === p && Math.abs(c.track.at(shots[k].t0 + 0.1).x - here.x) < 24; k--) got = good(shots[k]); if (got && got.dir !== (st.dir ?? here.dir)) got = null; }
      if (got) out[`${c.id}:${i}`] = { ...got, against: !here.walking && got.dir !== (st.dir ?? here.dir) };
    });
  }
  return out;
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
  { let from = 0, on = -1; const end = (/** @type {number} */ t) => { if (on >= 0 && t - from > 0.05) out.push({ t: from, kind: 'loop', name: places[on].def.sound ?? places[on].opts.kind, dur: t - from, k: 0.5, ...(typeof places[on].opts.high === 'number' ? { high: places[on].opts.high } : {}) }); };
    for (const s of shots) { const i = s.bay ? on : s.place ?? 0; if (i === on || i < 0) continue; end(s.t0); from = on < 0 ? 0 : s.t0; on = i; } end(duration); }
  for (const q of [...actors, ...effects]) {
    const [t0, t1] = [Math.max(0, q.window?.[0] ?? 0), Math.min(duration, q.window?.[1] ?? duration)];
    if (q.def.sound) out.push({ t: t0, kind: 'loop', name: q.def.sound, dur: t1 - t0, k: 0.5, who: q.id });
    for (const c of q.def.cues?.(q.opts) ?? []) if (c.t >= t0 && c.t < t1) out.push({ k: 0.67, who: q.id, ...c });
  }
  for (const q of plan.inserts) for (const c of q.def.cues?.(q, clock) ?? []) if (c.t >= 0 && c.t < duration) out.push({ k: 0.67, who: q.id, ...c });
  for (const c of people) {
    let from = -1, far = 0, was = 0; const heard = (/** @type {number} */ end, /** @type {number} */ x) => { const dur = end - from, px = Math.abs(x - far); if (dur > 0.5) out.push({ t: from, kind: 'steps', dur, rate: Math.round((px / dur / (c.lane.size * 0.36)) * 10) / 10, k: Math.min(1, 0.5 * c.lane.scale), who: c.id, ...(placeAt(far / c.lane.p).def.floor ? { floor: placeAt(far / c.lane.p).def.floor } : {}) }); };
    for (let t = 0; t <= duration + 0.25; t += 0.25) {
      const st = t <= duration ? shotAt(t) : null, w = st && c.track.at(t), x = w ? w.x + c.lane.shift(st.camX, st.camY)[0] - st.camX : -999, on = Boolean(w?.walking && !st.bay && x > -20 && x < W + 20 && plan.present(c, (st.shot.t0 + st.shot.t1) / 2));
      const here = c.track.at(t).x, jump = Math.abs(here - was) > c.lane.size * 1.2; if (on && from < 0) { from = t; far = here; } else if (from >= 0 && (!on || jump)) { heard(jump ? t - 0.25 : t, jump ? was : here); from = on ? t : -1; far = here; } was = here;      // (set down elsewhere by a cut: not walked)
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
/** the light that parts somebody named from the warm room behind him */
const COOL = [0.72, 0.84, 1];
/** two sets of dots as one, the second before the first @param {any} a @param {any} b */
function over(a, b) {
  const x = Math.min(a.x, b.x), y = Math.min(a.y, b.y), w = Math.max(a.x + a.w, b.x + b.w) - x, h = Math.max(a.y + a.h, b.y + b.h) - y, C = new Int32Array(w * h).fill(-1);
  for (const q of [a, b]) for (let v = 0; v < q.h; v++) for (let u = 0; u < q.w; u++) { const c = q.C[v * q.w + u]; if (c >= 0) C[(q.y - y + v) * w + q.x - x + u] = c; }
  return { x, y, w, h, C, mat: a.mat };
}
/** A door that is hit: it is in by a hand on the very frame, springs back and stays in by less. No way from shut to there: small steps at one moment. @param {any} r @param {any} clock */
function blownOpen(r, clock) {
  const f = r.f ?? 0, T = clock.at(r.p, f), end = clock.at(Math.min(r.p + 1, clock.last + 1)), g = (1 - f) * Math.min(0.9, 1 / 6 / Math.max(0.3, end - T));
  return [...[0.09, 0.18, 0.27, 0.36, 0.45, 0.54].map((open) => ({ p: r.p, f, state: 'ajar', open })), { p: r.p, f: f + g, state: 'ajar', open: 0.46 }, { p: r.p, f: f + g * 2, state: 'ajar', open: 0.4 }];
}
/** the light that falls on what arrives: the hue of the mood, and the lamp nearest to where it stands; lit: its side @param {any} plan @param {any} s the shot @param {any} B its blow */
function hitLight(plan, s, B, cw = Math.round(W / s.zoom)) {
  const x0 = Math.round(s.x0 + s.focusX * W - cw / 2), m = B.through ? plan.marks[B.through] : null, l = m ? plan.laneOf(m.depth ?? 0) : null, he = B.kind === 'hair' && B.who ? plan.marks[B.who] : null, hl = he ? plan.laneOf(he.depth ?? 0) : null, at = x0 + (m && l ? m.x * l.p + l.shift(s.x0, s.y0)[0] - x0 : B.kind === 'hair' ? hairAt(B.side, cw, he && hl ? (he.at ? he.at(B.T).x : he.x) * hl.p + hl.shift(s.x0, s.y0)[0] - x0 : undefined) : cw * (B.side > 0 ? 0.72 : 0.28)), L = plan.space?.lampsList ?? [];
  let best = null, d = 1e9; for (const q of L) { if (q.kind === 'sun' || (q.k ?? 1) < 0.01) continue; const p = plan.space.project(q.x, q.y, q.z, s.x0, s.y0), e = Math.abs(p.x - at) + Math.abs(p.y - s.y0 - 90) * 0.3 - (q.k ?? 1) * 20; if (p.x > s.x0 - 160 && p.x < s.x0 + W + 160 && e < d) { d = e; best = { x: p.x, rgb: q.rgb }; } }
  const own = m ? best && Math.abs(best.x - at) > 6 : true; return { light: lightOf(plan.moodName, best?.rgb ?? null), lit: best && own ? Math.sign(best.x - at) || -B.side : -B.side };
}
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
  const { C, clock, seed, playW, worldW, worldH, ground, hero, grade, air, places, space, laneOf, marks, objects, inserts, stageX, people, actors, effects, mood, shots, emotes, acts, present } = plan;
  /** @type {any} */
  const ctx = { L: null, W, H, worldW: playW, worldH, ground, seed, grade, air, space, laneOf, clock, marks, stack: null, env: null, put: null, life: null, wind: null, renderer: null, layer: () => null };
  const ramps = /** @type {any[]} */ ([]), held = /** @type {Set<number>} */ (new Set());
  /** the key of a closeup: the lamp of the mood, paler, so that the white of an eye stays white */
  const key = P.lightColor(mood.lamp).map((/** @type {number} */ v, /** @type {number} */ i) => v * 0.4 + [0.62, 0.58, 0.52][i]);

  /** what a place is told of the world: its own part of it */
  const ctxOf = (/** @type {any} */ b) => ({ ...ctx, ...(b.made ? { space: b.space, worldW: b.w, seed: b.space.seed } : {}) });
  /** what the shots and the sentences name in a place, in metres: it gets light (places/light.js). Shadows, and what is met in the dark on purpose, do not @param {any} b */
  const wantsOf = (b) => {
    const out = /** @type {any[]} */ ([]), S = b.space; if (!S?.X) return out;
    const want = (/** @type {string} */ id, /** @type {number} */ t) => { const m = marks[id]; if (!m || m.bay || m.shadow || m.narrates || m.bare || (m.person && people.find((/** @type {any} */ c) => c.id === id)?.rec.silhouette)) return; const x = m.at ? m.at(t).x : m.x, l = laneOf(m.depth ?? 0); if (plan.placeAt(x) !== b || (m.depth ?? 0) > 5) return; const q = { x: S.X(x - b.x0), z: S.lane + (m.depth ?? 0), y: Math.min(1.7, Math.max(0.2, (l.y - m.y) / (S.ppm * l.scale))), live: Boolean(m.person || actors.some((/** @type {any} */ a) => a.id === id)), kind: objects.find((/** @type {any} */ o) => o.id === id)?.o.kind }; if (!out.some((v) => Math.abs(v.x - q.x) < 0.5 && Math.abs(v.z - q.z) < 0.5)) out.push(q); };
    for (const q of plan.says) for (const id of [...q.whos, q.on, q.thing]) if (id) want(id, (q.t0 + q.t1) / 2);
    // (a fire that burns is the light of its corner, whether it is named or not)
    for (const o of objects) if (o.home === b && /^(stove|fireplace|hearth|campfire|brazier|forge|furnace)$/.test(o.o.kind) && !/cold|out|off/.test(o.o.state ?? '') && S.X) { const m = marks[o.id]; if (m && !m.bay) out.push({ x: S.X(m.x - b.x0), z: S.lane + (m.depth ?? 0), y: 0.5, fire: true }); }
    for (const s of shots) if (s.on && !s.bay && !s.black && !(s.beat === 'dread')) want(s.on, (s.t0 + s.t1) / 2);
    return out;
  };
  /** the space of a place draws into the layer, at where the place is @param {any} b @param {any} r @param {any} layer */
  const hook = (b, r, layer) => { if (b.other) for (const k in b.other) hook({ made: b.made, x0: b.x0, space: b.other[k] }, r, layer); if (!b.space?.attach || !layer) return; if (b.made) b.space.attach({ updateLayerRect: (/** @type {string} */ n, /** @type {number} */ x, /** @type {any[]} */ ...a) => r.updateLayerRect(n, x + b.x0, ...a) }, sideOf(layer, b.x0)); else b.space.attach(r, layer); };
  // (the lamps burn a little lower from chapter to chapter: places/light.js)
  const nth = Object.keys(plan.EP.chapters).map(Number).sort((a, b) => a - b), worn = nth.length > 2 ? Math.max(0, nth.indexOf(plan.ch)) / (nth.length - 1) : 0;
  const gloom = shots.some((/** @type {any} */ q) => q.blow?.kind === 'windows');
  function paintWorld(/** @type {any} */ bake, /** @type {any} */ { stack, env }) {
    const L = bake.layers, put = makeSurfacePainter(L.surface, seed);
    Object.assign(ctx, { L, stack, env, put, bake });
    for (const b of places) {
      if (gloom && b.space?.lamp) b.space.lamp({ x: -60, y: 1, z: 60, kind: 'bulb', fixture: false, color: 'moon', k: 0.001, r: 0.1, shadow: false, people: false, group: 'sky' });      // (so that the light of the sky has a name here and can go out)
      if (b.space) { b.space.wants = wantsOf(b); b.space.worn = worn; } const at = ctxOf(b);
      if (b.made) { const own = /** @type {any} */ ({}); for (const n in L) own[n] = sideOf(L[n], b.x0); Object.assign(at, { L: own, put: makeSurfacePainter(own.surface, b.space.seed), bake: { ...bake, layers: own, keep: bake.keep && ((/** @type {number} */ x, /** @type {number} */ y) => bake.keep(x + b.x0, y)) } }); }
      paintPlace(b, b.space, { ...at, x0: b.own.x0, x1: b.own.x1 }, b.own);
      for (const q of objects) if (q.home === b) q.def.paint({ ...at, lane: q.lane }, q.local);
    }
    for (const q of inserts) q.def.paint({ ...ctx, x0: q.x0, x1: q.x0 + W }, { ...q, x: q.x0 });
    // (the same places once more, for the other stands of the camera: nothing but what is solid, and its light)
    if (space && L.space) for (const b of places) for (const k in b.stands ?? {}) {
      const sp = /** @type {any} */ (spaceLib).createSpace(b.stands[k]), own = /** @type {any} */ ({}); sp.wants = b.space.wants; sp.worn = worn; for (const n in L) own[n] = n === 'surface' ? new PixelBuf(b.w, worldH) : new PixelBuf(16, 16);
      const at = { ...ctxOf(b), space: sp, worldW: b.w, seed: b.space.seed, L: own, put: makeSurfacePainter(own.surface, b.space.seed), bake: { ...bake, layers: own, keep() {} } };
      paintPlace(b, sp, { ...at, x0: b.own.x0, x1: b.own.x1 }, { ...b.own }); for (const q of objects) if (q.home === b) q.def.paint({ ...at, lane: q.lane }, { ...q.local });
      sp.bake(b.made ? sideOf(L.space, b.x0) : L.space); (b.other ??= {})[k] = sp;
    }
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
    /** the lamps of the room, as they shine on this frame, and who is named in it @type {any[] | null} */
    let shine = null, called = new Set();
    if (space) app.env.lights = { ...app.env.lights, budget: 16 };                            // (the lamps of the set, and one for who is named)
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
    const slideOf = (/** @type {string} */ id, /** @type {number} */ t) => { for (const a of acts) if (a.slide && a.who === id && t >= a.t0 && t < a.t1) return -a.slide.side * Math.round(a.slide.px * hero * Math.min(1, frameOf(t - a.t0) / a.slide.f)); return 0; };
    const creepOf = (/** @type {string} */ id, /** @type {number} */ t) => {
      let px = 0;
      for (const a of acts) if (a.creep && a.who === id && t >= a.t0) {
        const all = a.t1 - a.t0; let go = Math.min(t, a.t1) - a.t0; for (const [at, len] of [...a.creep.stops].reverse()) go -= Math.max(0, Math.min(len, go - at * all));
        px += a.creep.dir * Math.min(a.creep.most, Math.floor(frameOf(go) / a.creep.every));
      }
      return px;
    };
    /** what is hit jumps in and comes back; what stands near it hops once: [px, px] @param {string} id @param {number} t */
    const joltOf = (id, t) => {
      for (const s of shots) { const B = s.blow; if (!B || B.quiet || B.kind !== 'struck' || t < B.T - 1e-4 || t > B.T + 0.6) continue; const n = frameOf(t - B.T), m = marks[id], w = marks[B.through]; if (!m || !w || m.person) continue;
        const d = Math.sign(w.x - (marks[B.who]?.at?.(B.T).x ?? marks[B.who]?.x ?? w.x - 1)) || 1; if (id === B.through) return /door|gate|hatch/.test(m.kind ?? id) ? [0, 0] : [[-3, -3, 2, 2, -1, -1][n] * d || 0, n < 2 ? -1 : 0];
        if ((m.h ?? 99) < 56 && Math.abs(m.x - w.x) < 130) return [0, -([1, 2, 2, 1, 0, 1][n] ?? 0)]; }
      return [0, 0];
    };
    /** a sign over the head: nothing of the body moves, from its first frame to three after it (VISUAL.md B5) */
    const stunned = (/** @type {string} */ id, /** @type {number} */ t) => emotes.some((q) => q.who === id && !q.moves && !EMOTES[q.kind].free && t >= q.t0 && t < q.t1 + REST / 24);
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
      const w = c.track.at(t), st = { ...c.base }; let held = null, acted = false;
      // (a gesture knows when it began: the same picture for who comes in the middle of it)
      const since = (/** @type {any} */ set, /** @type {number} */ t0) => { Object.assign(st, set); const g = set.gesture; if (g) { const named = typeof g === 'string' ? { name: g } : g; st.gesture = { t0, ...named }; } };
      for (const q of c.cues) if (q.t <= t + 1e-4) { since(q.set, q.t); if (q.set.dir) held = q.t; }
      for (const a of acts) if (a.who === c.id && t >= a.t0 && t < a.t1) { since(a.set, a.t0); if (a.set.dir) { held = t; acted = true; } }
      const walkBegan = w.walking || w.d > 0;
      if (!(st.dir && !w.walking && (held !== null || !walkBegan))) st.dir = w.dir;
      if (w.walking && (!st.pose || !['carry', 'row', 'drive', 'climb', 'lie', 'sleep'].includes(st.pose))) st.pose = 'walk';
      // (the light goes to what the picture is about, and he with it, unless he walks: then only while it lies ahead)
      const beam = (st.torch || st.hold === 'torch') && !st.aimAt ? plan.beams[`${c.id}:${shot.index}`] : null; if (beam) { if (!w.walking && !acted) st.dir = beam.dir; if (st.dir === beam.dir) st.aimAt = beam.to; }
      const [sx, sy] = c.lane.shift(shot.camX, shot.camY);
      for (const k of ['lookAt', 'aimAt']) if (st[k]) { const q = spot(st[k], shot, t); st[k] = [q[0] - sx, q[1] - sy]; if (k === 'lookAt' && !w.walking && !st.dir) st.dir = Math.sign(st[k][0] - w.x) || 1; }
      if (beam && st.aimAt) { const y0 = c.lane.y - c.lane.size * 0.55, far = Math.max(60, Math.abs(st.aimAt[0] - w.x)); st.aimAt = [w.x + st.dir * far, Math.max(y0 - far * 0.3, Math.min(y0 + far * 0.3, st.aimAt[1]))]; }      // (never steep: what stands close by is lit by a beam that goes past him at the height of a chest)
      if (st.gesture && typeof st.gesture === 'object' && typeof st.gesture.aim === 'string') { const q = spot(st.gesture.aim, shot, t), m = marks[st.gesture.aim], on = st.gesture.name === 'latch' ? latchOf(m) : [0, 0]; st.gesture = { ...st.gesture, aim: [q[0] - sx + Math.round(on[0]), q[1] - sy + Math.round(on[1])] }; }
      return { ...st, x: w.x, groundY: c.lane.y + (c.rec.dy ?? 0), walking: w.walking, t, z: c.lane.z, ...(['lie', 'sleep'].includes(st.pose) ? { walking: false, dir: c.base.dir ?? st.dir } : {}) };
    };
    const inView = (/** @type {Lane} */ l, /** @type {number} */ x, /** @type {any} */ shot, /** @type {number} */ room = 90) => { const sx = x + l.shift(shot.camX, shot.camY)[0] - shot.camX; return sx > -room && sx < W + room; };
    const stage = { x: stageX + W / 2, y: BIG_Y };
    /** what the bay shows behind its thing: see backdrop() */
    let lastBack = '';
    /** how much lower or higher the floor of a lane lies in the picture from this stand @type {(l: any) => number} */
    let lift = () => 0;

    return {
      registerRamps: { MIST: P.MIST, BRINE: P.BRINE, ...(greyIn(plan) ? { ASH: P.ASH } : {}) },
      reset() { life.reset(); steady(); for (const c of cast) { c.on = false; c.body.reset(c.track.at(0).x, c.lane.y); c.big?.reset(stage.x, stage.y); c.edge?.reset(stage.x, stage.y); } for (const q of made) q.kit.reset?.(); },
      update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot) {
        life.update(dt, app.camera);
        for (const c of cast) {
          const st = stateOf(c, t, shot), on = there(c, shot) && inView(c.lane, st.x, shot);
          if (on && c.on && !st.walking && stunned(c.id, t)) continue;
          if (on && (!c.on || (c.shotNow !== shot.index && c.state && c.state.dir !== st.dir && !st.walking))) { c.body.reset(st.x, st.groundY); if (!st.walking && !['stand', 'walk'].includes(st.pose ?? 'stand')) for (let i = 0; i < 14; i++) c.body.update(1 / 24, { ...st, gesture: undefined }); } c.shotNow = shot.index;      // (nobody turns round on a cut: he stands so)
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
          const other = at.other?.[shot.shot.angle] ?? null, stand = other ?? at.space; lift = other ? (/** @type {any} */ l) => (l.depth ? Math.round(other.laneAt(other.lane + l.depth).y - l.y) : 0) : () => 0;
          // (skin stands before the window: no moon comes through it. Otherwise the sky burns as it did)
          if (gloom) at.space?.level?.('sky', shot.shot.blow?.kind === 'windows' && !shot.shot.blow.quiet ? 0 : 1);
          // (dread: the lamps of the house go down, the night in the windows stays)
          stand?.level?.('house', shot.shot.beat === 'dread' ? 0.5 : 1);
          if (at.space) { stand.render(r, { ...cam, defocus: shot.rack === 'fore' ? 1 : 0, k }); const lit = /** @type {any[]} */ ([]); stand.lights?.({ addLight: (/** @type {any} */ l) => { const q = k < 1 || at.x0 ? { ...l, x: l.x + at.x0, intensity: (l.intensity ?? 1) * k } : l; if (q.kind === 'point') lit.push(q); return r.addLight(q); } }, cam);
            shine = other ? null : lit; }
          calls(shot.shot, t); life.draw(r.batch, 0, r.camera);
          for (const q of objects) if (q.def.draw && q.home === at && inside(q.o.p === undefined ? null : windowOf(q.o.p, clock), t)) { const [sx, sy] = q.lane.shift(camX, camY), n0 = r.batch.count; q.def.draw(laneR(r, sx + q.off, sy), t, q.local); const m = marks[q.id]; if (m) shone(r, n0, q.lane, q.id, m.x * q.lane.p + sx, m.y + sy); }
          /** far to near */
          const all = [...made.filter((q) => !(shot.shot.beat === 'narrator' && (q.actor || /^mover/.test(q.id))) && !(other && (/^mover/.test(q.id) || q.lane.depth)) && (q.home === undefined || q.home === at.i) && (q.actor ? there(q, shot) : inside(q.window, t) && there({ id: q.id, window: null }, shot))).map((q) => ({ d: q.lane.depth, go: () => { const jolt = joltOf(q.id, t), r2 = laneR(r, creepOf(q.id, t) + jolt[0], jolt[1]), n0 = r.batch.count; q.kit.draw(r2, t, shot); if (q.actor && marks[q.id]) { const m = marks[q.id], [sx, sy] = q.lane.shift(camX, camY); shone(r, n0, q.lane, q.id, (m.at ? m.at(t).x : m.x) * q.lane.p + sx, m.y + sy); } q.kit.lights?.(r2, t); } })),
            ...cast.filter((c) => c.on).map((c) => ({ d: c.lane.depth, go: () => { const [lx, oy1] = c.lane.shift(camX, camY), oy = oy1 + lift(c.lane), ox = lx + creepOf(c.id, t) + slideOf(c.id, t), up = oy - hopOf(c.id, t); const n0 = r.batch.count; c.body.draw(r, { ox, oy: up, z: c.lane.z, name: c.id }); shone(r, n0, c.lane, c.id, c.state.x + ox, c.lane.y + oy - c.lane.size / 2); hushed(r, n0, c.id, t, shot); signs(r, t, c, ox, up, shot); if (wet) wet.stand(Math.round(c.state.x) + ox, c.lane.y + oy, Math.round(c.lane.size * 0.4), Math.round(c.lane.size), c.lane.z); } }))].sort((a, b) => b.d - a.d);
          for (const q of all) q.go();
          life.draw(r.batch, 1); if (r.fx) life.drawFx(r.fx); life.lights(r); life.areas?.(app.env);
          const now = fixed.filter((l) => inside(l.window, t) && (places.length < 2 || plan.placeAt(l.rec.x) === at)).map((l) => { const [sx, sy] = l.lane.shift(camX, camY), q = l.rec; return { ...q, x: q.x * l.lane.p + sx, y: q.y + sy, radius: q.radius && q.radius * l.lane.scale, z: q.z ?? (l.lane.depth ? l.lane.z : undefined) }; });
          for (const { l, k: near } of nearLights(now, camX, space ? 7 : LAMPS)) P.addSetLight(r, { ...l, k: (l.k ?? 1) * near * (space ? k : 1) * (shot.iris < 1 ? 0.55 + 0.45 * shot.iris : 1), ...(shot.iris < 1 ? { radius: Math.round((l.radius ?? 230) * shot.iris) } : {}) }, t);
          named(r, t, shot, k);
          if (shot.type === 'reveal') jamb(r, shot);
          if (shot.shot.angle === 'door') {
            const s = shot.shot, cw = Math.round(W / shot.zoom), ch = Math.round(H / shot.zoom), x0 = Math.round(camX + shot.focusX * W - cw / 2), y0 = Math.round(camY + shot.focusY * H - ch / 2);
            drawDoor(r, x0, y0, cw, ch, (s.p + seed) % 2 ? 1 : -1, doorTones(lightOf(plan.moodName, null).shade));
          }
          if (shot.shot.blow) blow(r, t, shot);
          if (shot.shot.out) darker(r, shot);
          if (shot.shot.eyes) eyes(r, t, shot);
          if (shot.shot.beat === 'narrator') { const c = castOf[shot.shot.on]; if (c?.on) { const [lx, oy] = c.lane.shift(camX, camY), q = c.body.joint('hand'), d = c.state.dir || 1; r.addLight({ x: Math.round(q.x) + lx + Math.round(d * c.lane.size * 0.34), y: Math.round(q.y) + oy - Math.round(c.lane.size * 0.12), z: 0.36, radius: Math.round(c.lane.size * 1.1), color: P.lightColor('lamp'), intensity: 0.9 }); } }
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
    /** two eyes in a black figure, from a moment of the chapter on */
    function eyes(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const c = castOf[shot.shot.on]; if (!c?.on || t < shot.shot.eyes) return;
      const q = c.body.joint('head'), [lx, oy] = c.lane.shift(shot.camX, shot.camY), x = Math.round(q.x) + lx + creepOf(c.id, t), y = Math.round(q.y) + oy, d = c.lane.size > 90 ? 2 : 1, g = Math.max(1, Math.round(c.lane.size * 0.024)), b = r.batch.style({ z: 0.045, occ: 0, emis: 110 });
      for (const k of [-1, 1]) b.rect(x + k * g - (d >> 1), y, d, d, EYES);
    }
    /** the lamps of a place go out one after the other, from the side of the picture towards who stands in it: what was lit is black, and the edge is the cone of the next lamp */
    function darker(/** @type {any} */ r, /** @type {any} */ shot) {
      const s = shot.shot, { side, n } = s.out, done = Math.min(n, Math.floor(shot.localU * (n + 1))); if (!done) return;
      const c = s.on && castOf[s.on], at = c ? spot(s.on, shot, shot.t)[0] - shot.camX : W / 2, room = (side > 0 ? W - at : at) - 34, w = Math.round((room * [0, 0.34, 0.62, 0.84, 1][done]) / 4) * 4, b = r.batch.style({ z: 0.045, occ: 0, emis: 12 });
      // (the edge of the last pool of light that still burns: it widens to the floor and closes again towards us; two dim tones before the black)
      for (let y = 0; y < H; y += 2) { const low = Math.max(0, (y - ground + 16) / (H - ground + 16)), lean = Math.round((46 * (1 - Math.min(y, ground - 16) / H) + 58 * low * low) / 2) * 2, q = Math.max(0, w - 54 + lean); for (const [more, c2] of [[10, 0x080d15], [4, 0x05080d], [0, 0x020306]]) { const k = q ? q + more : 0; b.rect(side > 0 ? shot.camX + W - k : shot.camX, shot.camY + y, k, 2, c2); } }
    }
    /** what arrives at a startle, over the place as it stands: blows.js. Everything about it follows from the shot, so any moment of it can be drawn first */
    function blow(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const s = shot.shot, B = s.blow, cw = Math.round(W / s.zoom), ch = Math.round(H / s.zoom), x0 = Math.round(s.x0 + s.focusX * W - cw / 2), y0 = Math.round(s.y0 + s.focusY * H - ch / 2);
      if (!B.made) {
        const c = B.who ? castOf[B.who] : null, need = HITS[B.kind], shift = (/** @type {any} */ l) => l.shift(s.x0, s.y0), here = s.place ?? 0;
        /** a mark in px of this picture */
        const seen = (/** @type {string} */ id, /** @type {any} */ m) => { const l = laneOf(m.depth ?? 0), [sx, sy] = shift(l); return { id, x: m.x * l.p + sx - x0, y: m.y + sy - y0, w: m.real?.[0] ?? m.w ?? 40, h: m.real?.[1] ?? m.h ?? 60, k: m.real?.[2] ?? l.size / 62, z: l.z, floor: l.y + sy - y0 }; }, inIt = (/** @type {any} */ q) => q.x + q.w / 2 > 2 && q.x - q.w / 2 < cw - 2;
        const list = need.needs ? Object.entries(marks).filter(([id, m]) => !m.bay && !m.person && (need.needs.test(id) || need.needs.test(m.kind ?? '')) && (m.w ?? 40) >= (need.near ?? 0) && plan.placeAt(m.x).i === here).map(([id, m]) => seen(id, m)).filter(inIt) : [];
        const gx = (/** @type {any} */ q) => (q.mark.at ? q.mark.at(B.T).x : q.mark.x), dots = (/** @type {any} */ q, /** @type {number} */ x, /** @type {number} */ y) => { const D = dotsOf((/** @type {any} */ pen) => q.kit.draw(pen, B.T, shot), true, r.camera); return { ...D, x: D.x - x0 - x, y: D.y - y0 - y }; };
        const body = (/** @type {any} */ q) => { const [sx, sy] = shift(q.lane), m = q.mark, x = Math.round(gx(q) * q.lane.p + sx - x0), y = Math.round(m.y + (m.h ?? 40) / 2 + sy - y0); return { id: q.id, kind: q.opts.kind, threat: q.id === B.it, x, y, dir: q.opts.track?.(B.T).dir ?? q.opts.dir ?? 1, k: q.lane.scale, z: q.lane.z, h: m.h ?? 40, B: dots(q, x, y) }; };
        const beasts = need.beast ? made.filter((/** @type {any} */ q) => q.actor && BEAST.test(q.opts.kind) && plan.placeAt(gx(q)).i === here && (need.beast === 'herd' || q.id === B.it)).map(body).filter((/** @type {any} */ q) => need.beast !== 'herd' || (q.x > -30 && q.x < cw + 30)) : [];
        const me = c ? { x: c.track.at(B.T).x + shift(c.lane)[0] - x0, y: c.lane.y + (c.rec.dy ?? 0) + shift(c.lane)[1] - y0, size: c.lane.size, dir: c.state.dir || -B.side, role: c.role, z: c.lane.z } : null, { light, lit } = hitLight(plan, s, B, cw);
        // (the boat, and who sits in it, as one piece that tips)
        let boat = null; if (need.boat) { const q = made.find((/** @type {any} */ v) => v.actor && BOAT.test(v.opts.kind)); if (q) { const b = /** @type {any} */ (body(q)), hull = [b.x + b.B.x, b.x + b.B.x + b.B.w]; if (c) { if (!c.on) { const st = stateOf(c, B.T, shot); c.body.reset(st.x, st.groundY); c.body.update(1 / 24, st); } const [sx, sy] = shift(c.lane), P2 = dotsOf((/** @type {any} */ pen) => c.body.draw(pen, { ox: 0, oy: 0, z: c.lane.z, name: c.id }), true); b.rider = { ...P2, x: P2.x + sx - x0 - b.x, y: P2.y + sy - y0 - b.y }; } boat = { ...b, hull, line: b.y + b.B.y + b.B.h - 3, seat: b.y - Math.round(b.h * 0.45) }; } }
        const mate = people.find((/** @type {any} */ q) => q.id !== B.who && !q.rec.shadow)?.role ?? null;
        const skin = c ? dotsOf((/** @type {any} */ pen) => c.body.draw(pen, { ox: 0, oy: 0, z: c.lane.z, name: c.id }), true).mat : 0;
        B.made = createHit({ kind: B.kind, skin, side: B.side, view: [cw, ch], who: me, through: B.through ? { ...seen(B.through, marks[B.through]), kind: marks[B.through].kind ?? B.through, side: marks[B.through].turn ?? 1 } : null, marks: list, beasts, boat, mate, light, lit, ground: ground - y0 - s.y0, place: places[here].opts.kind, outdoor: Boolean(places[here].def.outdoor && !(places[here].def.indoor ?? []).includes(places[here].opts.layout)) });
      }
      // (somebody of the film in it stands in the light of the lamps, like everybody)
      B.made.draw(r, x0, y0, Math.floor((t - B.T + 1e-4) * 24), (/** @type {number} */ n0, /** @type {any} */ l) => shone(r, n0, { z: l.z }, '', x0 + l.at[0], y0 + l.at[1]));
    }
    /**
     * Something near the lens that the camera comes out from behind: indoors the frame of a door (casing, stop, a strike plate, chipped paint), in a street
     * the corner of a wall, elsewhere outdoors the trunk of a tree. Nothing in a place that has no doorway (rig 'hall'). A place says otherwise with jamb: 'door' | 'wall' | 'trunk' | 'column' | false.
     * A dark mass in three tones without an edge of light, narrow and soon gone: it is not what one looks at.
     */
    function jamb(/** @type {any} */ r, /** @type {any} */ shot) {
      const m = shot.shot.move, b0 = plan.placeAt(shot.camX + W / 2); if (!m || shot.localT >= 0.42) return;
      const way = (b0.opts.rig ?? b0.def.rig) !== 'hall' && Object.entries(marks).some(([id, q]) => q.empty && /door|gate|hatch/i.test(id) && plan.placeAt(q.x) === b0), kind = b0.opts.jamb ?? b0.def.jamb ?? (b0.def.outdoor ? (plan.rig === 'street' ? 'wall' : 'trunk') : way ? 'door' : ''); if (!kind) return;
      // (15 % of the picture at most, and out of it within 0.4 s)
      const w = 72, d = m.dir, gone = Math.round(((w + 12) * shot.localT) / 0.4), at = d > 0 ? -12 - gone : W - w + 12 + gone;
      if (at + w < 0 || at > W) return;
      const x = shot.camX + at, y = shot.camY, e = d > 0 ? x + w : x, b = r.batch.style({ z: 0.05, occ: 0, emis: 26 }), T = [0x141a26, 0x1f2838, 0x2e3a50, 0x465873, 0x8299b8];
      /** from the worn edge inward: u px from it, n wide */
      const bar = (/** @type {number} */ u, /** @type {number} */ n, /** @type {number} */ c, v = 0, h = H) => b.rect(d > 0 ? e - u - n : e + u, y + v, n, h, T[c]), R = (/** @type {number} */ a, /** @type {number} */ q) => { let k = Math.imul(a + 1, 0x9E3779B1) ^ Math.imul(q + seed, 0x85EBCA6B); k = Math.imul(k ^ (k >>> 15), 0xC2B2AE35); return ((k ^ (k >>> 13)) >>> 0) / 4294967296; };
      if (kind === 'trunk') {                                                               // a tree: an edge that swells and leans, plates of bark in crooked rows
        const edge = (/** @type {number} */ v) => Math.round(9 + 4 * Math.sin(v / 41 + seed) + 2.4 * Math.sin(v / 15 + seed * 2) - 14 * Math.max(0, (v - 196) / 74) ** 2 * (v > 196 ? 1 : 0));
        for (let v = 0; v < H; v += 2) { const q = Math.max(0, edge(v)); bar(q, w - q, 0, v, 2); if (R(v >> 2, 31) > 0.3) bar(q, R(v, 32) > 0.7 ? 2 : 1, 2, v, 2); bar(q + 2, 5 + Math.floor(R(v >> 2, 34) * 5), R(v >> 2, 35) > 0.5 ? 2 : 1, v, 2); }
        for (let c = 0, u = 17; u < w - 8; c++) {
          const wide = 7 + Math.floor(R(c, 41) * 9);
          for (let v = -Math.floor(R(c, 42) * 30), k = 0; v < H; k++) { const h = 12 + Math.floor(R(c * 64 + k, 43) * 34), lean = Math.round(3 * Math.sin(v / 29 + c * 0.6)), t = R(c * 64 + k, 44); if (t > 0.16) { bar(u + lean, wide - 2, 1, v, h - 3); if (t > 0.6) bar(u + lean, 1 + (t > 0.85 ? 1 : 0), 2, v + 2, Math.max(2, h - 9)); } v += h; }
          u += wide;
        }
        return;
      }
      bar(0, w, 0);
      if (kind === 'column') {                                                         // a pillar, a pipe, a tank: round, plain, with two rings
        bar(0, 3, 0); bar(3, 9, 1); bar(12, 16, 2); bar(28, 14, 1); for (const v of [38, 196]) { bar(0, w, 1, v, 7); bar(3, 30, 2, v, 2); }
      } else if (kind === 'wall') {                                                          // courses of a wall, every second header on the corner
        for (let v = -3, k = 0; v < H; v += 17, k++) {
          for (let u = k % 2 ? 21 : 39, q = 0; u < w; u += 42, q++) { const t = R(k, q); bar(u + 2, 40, t < 0.3 ? 0 : t < 0.86 ? 1 : 2, v + 2, 15); if (t > 0.72) bar(u + 6, 7 + Math.floor(t * 9), 2, v + 2, 1); }
          bar(3, (k % 2 ? 21 : 39) - 2, R(k, 90) < 0.5 ? 2 : 1, v + 2, 15); bar(1, 2, 2, v + 2, 14); if (R(k, 91) > 0.24) bar(0, 1, 2, v + 3 + Math.floor(R(k, 93) * 3), 12 - Math.floor(R(k, 94) * 5));
        }
        bar(64, 7, 1); bar(66, 2, 2); for (let v = 31; v < H; v += 96) bar(61, 13, 2, v, 5);       // (a downpipe and its straps)
      } else {
        bar(0, 30, 1); bar(5, 2, 2); bar(12, 1, 0); bar(13, 9, 2); bar(22, 1, 0); bar(23, 6, 1); bar(30, 3, 0); bar(33, 1, 2);   // (stop, casing, its moulding, the gap to the plaster)
        for (let k = 0; k < 34; k++) { const t = R(k, 1); bar(38 + Math.floor(R(k, 2) * (w - 60)), 3 + Math.floor(t * 9), t > 0.7 ? 0 : 1, Math.floor(R(k, 3) * H), 2 + Math.floor(R(k, 4) * 3)); }
        for (let v = 0, k = 0; v < H; k++) { const h = 9 + Math.floor(R(k, 5) * 38); bar(0, 1, R(k, 6) > 0.55 ? 2 : 1, v, h); v += h + (R(k, 7) > 0.6 ? 3 : 0); }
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
    /** who the picture is of, or the sentence; nobody in a beat of fear */
    function calls(/** @type {any} */ s, /** @type {number} */ t) {
      called = new Set(); if (s.bay || s.black || /dread|startle|reveal|narrator/.test(s.beat ?? '')) return;
      if (s.on) called.add(s.on); for (const q of plan.says) if (t >= q.t0 - 0.4 && t <= q.t1 + 0.4) for (const id of [...q.whos, q.on, q.thing]) if (id) called.add(id);
    }
    /**
     * What lives or changes behind the lane of the heroes, in the light of the room: the engine lights the play plane alone, and the set has its light painted in. So its own dots,
     * as they lie in the batch from n0 on, take the nearest lamp's colour, those that face it most, in three steps; who is named also has a cold edge.
     */
    function shone(/** @type {any} */ r, /** @type {number} */ n0, /** @type {any} */ lane, /** @type {string} */ id, /** @type {number} */ x, /** @type {number} */ y) {
      if (!shine || lane.z <= 0.398 || !(r.batch._u && r.batch._f)) return; const u = r.batch._u, f = r.batch._f, n1 = r.batch.count;
      let l = null, a = 0; for (const q of shine) { if (/fill$/.test(q.name)) continue; const d = Math.hypot(q.x - x, (q.y - y) * 0.6) / q.radius, v = q.intensity * Math.max(0, 1 - d * d); if (v > a) { a = v; l = q; } }
      const k = (Math.round(Math.min(1.5, a) * 6) / 6) * (n1 > n0 && (u[n0 * 12 + 9] & 255) <= 107 ? 0.65 : 1), edge = called.has(id); if (!k && !edge) return;
      const dx = l ? l.x - x : 0, dy = l ? l.y - y : -1, L = Math.hypot(dx, dy) || 1;
      for (let j = n0, i = n0 * 12; j < n1; j++, i += 12) {
        const c = u[i + 8]; if (((u[i + 9] >>> 8) & 255) > 40) continue; const type = (u[i + 9] >>> 16) & 15, nx = type ? 0 : f[i + 4], ny = type ? 0 : f[i + 5], to = (nx * dx + ny * dy) / L, g = k * (to > 0.3 ? 1.15 : to < -0.3 ? 0.35 : 0.75), e = edge && (ny < -0.45 || nx < -0.6) ? 0.55 : 0;
        const q = (/** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ m) => Math.min(255, Math.round(v * (0.9 - 0.3 * Math.min(1, k) * (1 - w) + g * w * 0.95) + e * (v * 0.6 + 34) * m));
        u[i + 8] = ((c & 0xff000000) | q(c & 255, l?.color[0] ?? 0, COOL[0]) | (q((c >>> 8) & 255, l?.color[1] ?? 0, COOL[1]) << 8) | (q((c >>> 16) & 255, l?.color[2] ?? 0, COOL[2]) << 16)) >>> 0;
      }
    }
    /** while a scare stands, who it comes for is one tone darker: the eye shall find the other thing first */
    function hushed(/** @type {any} */ r, /** @type {number} */ n0, /** @type {string} */ id, /** @type {number} */ t, /** @type {any} */ shot) {
      const B = shot.shot.blow; if (!B || B.quiet || id !== B.who || t < B.T || !r.batch._u || /alarm|sound/.test(HITS[B.kind].is)) return; const u = r.batch._u, n1 = r.batch.count;
      for (let i = n0 * 12; i < n1 * 12; i += 12) { const c = u[i + 8], q = (/** @type {number} */ v) => Math.round((v & 255) * 0.68); u[i + 8] = ((c & 0xff000000) | q(c) | (q(c >>> 8) << 8) | (q(c >>> 16) << 16)) >>> 0; }
    }
    /** Who the picture is of, or the sentence, has a little light of his own, in the other colour than the lamps: he comes off what is behind him. Not in a beat of fear, not for shadows */
    function named(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot, /** @type {number} */ k) {
      for (const id of called) {
        const m = marks[id], who = castOf[id], pet = who ? null : made.find((/** @type {any} */ q) => q.actor && q.id === id); if (!m || (m.depth ?? 0) > 0.05 || m.shadow || m.bare || !(who || pet) || (who && who.rec.silhouette)) continue;
        const l = laneOf(m.depth ?? 0), [sx, sy] = l.shift(shot.camX, shot.camY), at = pet?.kit.at?.(t, shot), x = (at?.x ?? (m.at ? m.at(t).x : m.x)) * (at ? 1 : l.p) + sx, h = m.h ?? 40, y = m.y + sy;
        r.addLight({ name: `named_${id}`, important: true, x: Math.round(x - 14), y: Math.round(y - h * 0.5), color: COOL, intensity: (pet ? 1.5 : 0.42) * k, radius: Math.round(Math.max(44, (m.w ?? 30) * 0.9, h * 1.1)), kind: 'point', on: [0.34, 0.398], gi: 0, scatter: 0 });
      }
    }
    /** an insert: a thing large and near, with a lamp of its own */
    function bay(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const q = inserts.find((/** @type {any} */ b) => b.id === shot.bay), o = { ...q, x: q.x0 };
      backdrop(shot);
      // (a thing shown over several shots goes on: what is written on it is not written again)
      const first = shots.find((/** @type {any} */ s) => s.bay === shot.bay); q.def.draw?.(r, t, o, { ...shot, onT: shot.localT + Math.max(0, (shot.shot?.t0 ?? 0) - (first?.t0 ?? shot.shot?.t0 ?? 0)) });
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
    const dimsOf = (/** @type {any[]} */ list) => [...new Set(list.flatMap((/** @type {any} */ q) => [...(q.dim ?? []), ...(q.light ? [0.35, 0.55, 0.8] : [])]))].filter((v) => v < 0.95), dims = dimsOf(space ? shots.filter((/** @type {any} */ q) => q.bay || q.closeup) : shots), blown = shots.filter((/** @type {any} */ q) => q.blow && !q.black), low = [...new Set(dimsOf(shots.filter((/** @type {any} */ q) => !q.bay)).map((v) => Math.round(v * 8) / 8))].sort((a, b) => a - b);
    const dark = low.length > 3 ? [...new Set([low[0], low[low.length >> 1], low[low.length - 1]])].slice(0, 4) : low;
    const live = [...ramps, ...(C.ramps ?? []), ...(actors.length || effects.length ? PEOPLE_RAMPS.slice(0, 2) : []), ...[...actors, ...effects, ...objects].flatMap((q) => q.def.ramps ?? []), ...inserts.flatMap((/** @type {any} */ q) => (typeof q.def.ramps === 'function' ? q.def.ramps(q) : q.def.ramps ?? [])), ...places.flatMap((/** @type {any} */ b) => b.space?.ramps?.() ?? [])];
    const sl = space?.colors ? baked.layers.find((/** @type {any} */ l) => l.name === 'space') : null;
    if (sl) for (const b of places) hook(b, { updateLayerRect() {} }, sl);
    return P.fitMysteryPalette(env, { layers: baked.layers, ramps: live, lights, dims, exact: [P.BRINE, [...held], ...(blown.length || shots.some((/** @type {any} */ q) => q.eyes) ? [BLOW_RAMP] : []), ...(shots.some((/** @type {any} */ q) => q.angle === 'door') ? [doorTones(lightOf(plan.moodName, null).shade)] : []), ...blown.map((/** @type {any} */ q) => hitColors(q.blow.kind, hitLight(plan, q, q.blow).light, actors.find((/** @type {any} */ v) => v.id === q.blow.it)?.opts.kind)), ...(emotes.length ? EMOTE_RAMPS : []), ...(greyIn(plan) ? [P.ASH] : []), ...(sl ? places.flatMap((/** @type {any} */ b) => Object.values(b.other ?? {}).map((/** @type {any} */ q) => q.colors(env, { dims: dark, max: Math.round(28 / places.length) }))) : []), ...(sl ? places.map((/** @type {any} */ b) => b.space.colors(env, { dims: dark, max: Math.round(Math.min((places.length > 1 ? 150 : 120) - 14 * places.filter((/** @type {any} */ b) => b.other).length, 190 - held.size) / places.length), defocus: shots.some((/** @type {any} */ q) => q.bay || q.type === 'rack') })) : [])] });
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
    envOverrides: { ...P.gradeEnv(plan.grade), grade: { ...P.gradeEnv(plan.grade).grade, dither: 0 }, air: plan.air, lights: { dither: 0, scatter: { seam: 2 }, wobble: 0.5, wobbleScale: 11, penumbra: 0.18, shadowMin: 0.25, budget: 16 }, ...(C.env ?? {}) },
    ...scene,
  });
}
