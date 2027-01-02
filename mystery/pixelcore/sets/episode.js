// @ts-check
// runEpisode(EPISODE): a whole episode from data. videos/<slug>/scene.js says what is where and what the camera looks at; everything
// else is looked up: places in BIOMES, things in OBJECTS and INSERTS, people in ROLES, whatever moves in the *_ACTORS and *_EFFECTS.
//
//   await runEpisode({ slug, seed, chapters: { 1: { air, grade, worldW, ground, biome: { kind }, objects, inserts, people, actors, effects, lights, marks, rows, cover } } });
//
// p        on anybody and anything: the paragraphs it is there for, n or [from, to]. People and actors come and go with a cut, never inside a shot.
// depth    metres away from the lane the hero walks in (0): behind him > 0, between him and the lens < 0. Size, pace, floor row and haze follow.
// people   { id, role, x, dir, pose, gesture, lookAt (mark, person or [x, y]), hold, torch, on (an object with a seat), depth, p, path }
//          path: [{ p, f?, x?, speed?, cut?, pose?, dir?, gesture?, lookAt?, hold?, torch? }]   from then on; with x: walks there
// lights   records of addSetLight() (palette.js) with p, depth, on (a mark they hang at), group. { group, k, p }: sets the lamps of that group to k
// objects, effects of the episode: EPISODE.objects { name: paint(ctx, o) | { size, paint, draw, lights } }, EPISODE.effects { name: { make(ctx, opts) } },
//          EPISODE.biomes { name: a place like those of BIOMES }
//
// rows     director.js; { p, f, beat: 'startle' | 'dread' | 'reveal' | 'relief', who, threat, strength } is a small scene by itself
// emotes   [{ who, kind, p, f?, dur? }] and `emote` in a path: a sign over somebody's head, EMOTES of emotes.js (the beats bring their own)
// cues     [{ p, f?, kind, k?, dur?, ... }]: what is heard, beside what the plan finds by itself: planChapter().cues, all of it with times (see cuesOf)
//
// planChapter() works without a page: tools/check/film_check.mjs reads the same plan.

import { Z, bakeOcclusion, createLife, createWind, createOffsetBatch, createOffsetFx } from '../engine/pixelcore.js';
import * as P from './palette.js';
import { makeSurfacePainter } from './props.js';
import { createMysteryFilm, evalShot, frameOf } from './film.js';
import { clockFromUrl, compileShots, createTrack, windowOf } from './director.js';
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
/** signs over heads: EMOTES = { kind: { dur?, draw(r, o) } }; a checkout without them plays without signs */
const emotesLib = /** @type {any} */ (await import('./emotes.js').catch((e) => { if (e.code !== 'ERR_MODULE_NOT_FOUND' && !/Failed to fetch/.test(e.message)) throw e; return {}; }));

const W = 480, H = 270;
/** the line of light on the edge of who is seen in a closeup: one tone, whatever they wear */
/** colours of the palette that closeups may hold exactly */
const HELD = 110;
/** ramps of glasses, straps and dark hair that a role's own list leaves out */
const ALSO = PEOPLE_RAMPS.filter((/** @type {any} */ r) => [0x08090d, 0x1a120e, 0x0d0c10, 0x4e463a].includes(r[0]));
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
export const EMOTES = emotesLib.EMOTES ?? {};
export { ROLES };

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

// ---- the plan: no pixels ---------------------------------------------------------------------------------------------------
const FACE = { stand: 0.88, walk: 0.88, run: 0.86, sit: 0.66, drive: 0.66, row: 0.6, kneel: 0.62, crouch: 0.58, work: 0.8, write: 0.8, sleep: 0.14, lie: 0.14, climb: 0.9 };
const CHAPTER = 'title air grade env wind hero paras duration worldW worldH ground biome biomes objects inserts people actors effects lights marks rows cover emotes cues wet occlusion ramps minShots';
const STATE = ['pose', 'dir', 'gesture', 'lookAt', 'hold', 'torch', 'aimAt', 'seatY', 'rungY', 'bed', 'torchOff', 'dark', 'expr', 'face', 'light'];

/** the paragraphs a chapter speaks of, when nobody says which it has @param {any} C */
function paragraphsIn(C) {
  const all = /** @type {number[]} */ ([]), add = (/** @type {any} */ p) => { for (const v of Array.isArray(p) ? p : [p]) if (Number.isFinite(v)) all.push(Math.floor(v)); };
  for (const r of C.rows ?? []) { add(r.p); add(r.to); }
  for (const k of ['people', 'actors', 'effects', 'lights', 'objects']) for (const q of C[k] ?? []) { add(q.p); for (const s of q.path ?? []) add(s.p); }
  return all.length ? [Math.min(...all), Math.max(...all)] : [1, 1];
}

/**
 * Everything about a chapter that is known before a pixel is drawn.
 * @param {any} EP @param {number} ch @param {{ query?: URLSearchParams, duration?: number, warn?: (m: string) => void }} [o]
 */
export function planChapter(EP, ch, o = {}) {
  const C = EP.chapters[ch];
  if (!C) throw new Error(`episode "${EP.slug}": no chapter ${ch} (have: ${Object.keys(EP.chapters).join(' ')})`);
  keysOf(C, `chapter ${ch}`, CHAPTER);
  const warn = o.warn ?? ((m) => console.warn(`[episode] ${m}`)), query = o.query ?? new URLSearchParams(), duration = o.duration ?? C.duration ?? 24;
  const [first, last] = C.paras ?? paragraphsIn(C), clock = clockFromUrl(query, duration, first, last);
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
  const stageX = playW + W * inserts.length, wants = (/** @type {any[]} */ rows) => rows.some((r) => r.size === 'closeup' || r.beat === 'startle' || r.beat === 'reveal' || typeof r === 'object' && r.type === 'closeup');
  const closeups = wants(C.rows ?? []) || wants(C.cover ?? []), worldW = stageX + (closeups ? W : 0);
  if (worldW > 8192) throw new Error(`chapter ${ch}: ${worldW} px with its ${inserts.length} inserts; a layer holds 8192: fewer inserts or a smaller world`);
  const rig = places[0].opts.rig ?? places[0].def.rig ?? (places[0].def.outdoor ? 'openLand' : 'room');
  const eye = { ...(places[0].def.camera ?? {}), ...(places[0].opts.camera ?? {}) }, hero = C.hero ?? eye.hero ?? S3.VIEWS?.[rig]?.hero ?? 62;
  const space = S3.createSpace ? S3.createSpace({ rig, worldW: playW, worldH, ground, grade, seed, ...eye, hero }) : null;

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
  const mark = (/** @type {string} */ id, /** @type {any} */ m) => { if (marks[id]) throw new Error(`chapter ${ch}: two things are called "${id}"`); marks[id] = m; };
  for (const [id, m] of Object.entries(C.marks ?? {})) {
    const q = Array.isArray(m) ? { x: m[0], y: m[1], depth: m[2] ?? 0 } : m, l = laneOf(q.depth ?? 0);
    mark(id, { x: num(q.x, `mark ${id}`), y: num(q.y ?? l.y - l.size / 2, `mark ${id}`), par: l.p, depth: q.depth ?? 0, closeup: null });
  }
  const named = /** @type {Record<string, number>} */ ({}), idOf = (/** @type {any} */ q, /** @type {string} */ name) => { if (q.id) return q.id; named[name] = (named[name] ?? 0) + 1; const id = named[name] === 1 ? name : `${name}${named[name]}`; return marks[id] ? `${id}_` : id; };
  const objects = (C.objects ?? []).map((/** @type {any} */ q, /** @type {number} */ i) => {
    const def = look(objectsOf, q.kind, 'object'), l = laneOf(q.depth ?? 0), id = idOf(q, q.kind), size = def.size ?? [40, 40];
    const at = { seed: seed + 29 * (i + 1), ...q, id, x: num(q.x, `object ${id}: x`), y: num(q.y ?? l.y, `object ${id}: y`), lane: l }, m = def.mark?.(at, l) ?? [at.x, at.y - (size[1] * l.scale) / 2];
    mark(id, { x: m[0], y: m[1], par: l.p, depth: l.depth, window: q.p === undefined ? null : windowOf(q.p, clock), closeup: null });
    return { def, o: at, lane: l, id };
  });
  for (const q of inserts) {
    const m = q.def.mark?.({ ...q, x: q.x0 }) ?? [q.x0 + W / 2, H / 2];
    mark(q.id, { x: m[0], y: m[1], bay: { id: q.id, x0: q.x0, kind: q.kind === 'closeup' ? 'insert' : q.kind } });
  }
  /** @type {Record<string, ReturnType<typeof createTrack>>} */
  const tracks = {};
  const wayOf = (/** @type {any} */ q, /** @type {Lane} */ l, /** @type {string} */ id) => createTrack({ x: num(q.x, `${id}: x`) * l.p, dir: q.dir ?? 1, speed: (q.speed ?? 24) * l.p,
    path: (q.path ?? []).filter((/** @type {any} */ s) => s.x !== undefined).map((/** @type {any} */ s) => ({ ...s, x: s.x * l.p, speed: s.speed === undefined ? undefined : s.speed * l.p })) }, clock);
  const people = (C.people ?? []).map((/** @type {any} */ q, /** @type {number} */ i) => {
    const id = q.id ?? (i ? `person${i + 1}` : 'hero'), seat = q.on ? objects.find((/** @type {any} */ b) => b.id === q.on) : null, l = laneOf(q.depth ?? seat?.o.depth ?? 0), role = q.role ?? 'researcher', rec = { ...q };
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
    mark(id, { x: track.at(0).x / l.p, y: l.y - l.size * 0.9 * (FACE[/** @type {'stand'} */ (q.pose ?? 'stand')] ?? 0.88), par: l.p, depth: l.depth, person: true, window, closeup: closeups ? `${id}:closeup` : null, at: (/** @type {number} */ t) => ({ x: track.at(t).x / l.p }) });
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
    if (q.id || what === 'actor') mark(id, m);
    return { id, def, opts, lane: l, window: q.p === undefined ? null : [t0, t1], mark: m, whole: q.x === undefined && !q.on && !q.path };
  });
  const actors = moving(C.actors ?? [], actorsOf, 'actor'), effects = moving(C.effects ?? [], effectsOf, 'effect');

  const shots = compileShots(C.rows ?? [], { marks, clock, cover: C.cover, tracks, W, H, playW, worldH, seed, warn, places: places.map((/** @type {any} */ b) => ({ x0: b.opts.x0, x1: b.opts.x1 })) });
  /** hidden for a while: a threat that only the blow shows @type {any[]} */
  const gates = shots.gates;
  /** is somebody or something there in this shot? One answer for the whole of it: nobody comes or goes before our eyes @param {{ id: string, window: number[] | null }} q @param {number} mid the middle of the shot */
  const present = (q, mid) => (!q.window || (mid >= q.window[0] && mid < q.window[1])) && !gates.some((g) => g.id === q.id && mid >= g.t0 && mid < g.t1);
  const who = (/** @type {string} */ id, /** @type {string} */ what) => { if (!people.some((/** @type {any} */ c) => c.id === id)) throw new Error(`chapter ${ch}: ${what} over "${id}", and there is no such person`); return id; };
  const emotes = [...shots.emotes, ...(C.emotes ?? []).map((/** @type {any} */ q) => { const t0 = clock.at(q.p, q.f ?? 0); return { who: who(q.who, 'an emote'), kind: q.kind, t0, t1: t0 + (q.dur ?? EMOTES[q.kind]?.dur ?? 1.3) }; }),
    ...(C.people ?? []).flatMap((/** @type {any} */ q, /** @type {number} */ i) => (q.path ?? []).filter((/** @type {any} */ s) => s.emote).map((/** @type {any} */ s) => { const t0 = clock.at(s.p, s.f ?? 0); return { who: people[i].id, kind: s.emote, t0, t1: t0 + (EMOTES[s.emote]?.dur ?? 1.3) }; }))].filter((q) => who(q.who, 'an emote'));
  for (const q of emotes) if (Object.keys(EMOTES).length) look(EMOTES, q.kind, 'emote');
  for (const a of shots.acts) if (a.set.dir === 'toward') {
    const far = marks[a.set.lookAt], c = people.find((/** @type {any} */ q) => q.id === a.who);
    a.set.dir = far && c ? Math.sign((far.at ? far.at(a.t0).x : far.x) - c.track.at(a.t0).x / c.lane.p) || 1 : 1;
  }
  for (const s of shots) if (s.bay && !inserts.some((/** @type {any} */ q) => q.id === s.bay)) s.closeup = marks[s.bay].bay.who;
  const plan = { EP, C, ch, clock, duration, seed, W, H, playW, worldW, worldH, ground, hero, grade, mood, air, places, rig, space, laneOf, marks, objects, inserts, stageX, closeups, people, actors, effects, tracks, shots, emotes, acts: shots.acts, present, cues: /** @type {any[]} */ ([]), warn };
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
  const shotAt = (/** @type {number} */ t) => evalShot(shots, t, duration, W, H, worldW, worldH, seed);
  for (const q of C.cues ?? []) { const { p, f = 0, ...more } = q; if (!q.kind) throw new Error(`chapter ${plan.ch}: a cue needs a kind`); out.push({ k: 0.67, ...more, p, t: clock.at(p, f) }); }
  shots.forEach((/** @type {any} */ s) => { const c = s.row?.cue; if (c && !s.auto) out.push({ k: 0.67, ...(typeof c === 'string' ? { kind: c } : c), p: s.p, t: s.t0 }); });
  for (const b of places) if (b.def.sound) out.push({ t: 0, kind: 'loop', name: b.def.sound, dur: duration, k: 0.5 });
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
      if (on && from < 0) { from = t; far = c.track.at(t).x; } else if (!on && from >= 0) { const dur = t - from, px = Math.abs(c.track.at(t).x - far); if (dur > 0.5) out.push({ t: from, kind: 'steps', dur, rate: Math.round((px / dur / (c.lane.size * 0.36)) * 10) / 10, k: Math.min(1, 0.5 * c.lane.scale), who: c.id, floor: places[0].def.floor ?? null }); from = -1; }
    }
  }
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

  function paintWorld(/** @type {any} */ bake, /** @type {any} */ { stack, env }) {
    const L = bake.layers, put = makeSurfacePainter(L.surface, seed);
    Object.assign(ctx, { L, stack, env, put, bake });
    for (const b of places) b.def.paint({ ...ctx, x0: b.opts.x0, x1: b.opts.x1 }, b.opts);
    for (const q of objects) q.def.paint({ ...ctx, lane: q.lane }, q.o);
    for (const q of inserts) q.def.paint({ ...ctx, x0: q.x0, x1: q.x0 + W }, { ...q, x: q.x0 });
    if (C.occlusion !== false) bakeOcclusion(L.surface, { reach: 4, contact: 0.42, crevice: 0.32 });
    if (space && L.space) space.bake(L.space);
    ctx.L = null; ctx.bake = null;
  }

  function setupScene(/** @type {any} */ app) {
    const wind = createWind({ x: 2, gust: 2, ...(WINDS[air] ?? {}), ...(C.wind ?? {}), seed }), life = createLife({ wind, view: [W, H], seed, layers: app.stack }), laneR = createLaneRenderer();
    Object.assign(ctx, { life, wind, env: app.env, stack: app.stack });
    app.env.grade = { ...app.env.grade }; const bright = app.env.grade.exposure ?? 1;
    const wet = space?.reflect?.(life) ?? null;

    // what lives by itself in the places
    const own = places.flatMap((b) => (b.def.movers?.({ ...ctx, x0: b.opts.x0, x1: b.opts.x1 }, b.opts) ?? []).map((/** @type {any} */ q) => ({ ...q, biome: b })));
    const extra = own.map((q, i) => {
      if (typeof q.draw === 'function') return { id: `mover${i}`, kit: q, lane: laneOf(0), window: null, opts: {} };
      const def = look({ ...ACTORS, ...EFFECTS }, q.kind, 'mover'), l = laneOf(q.depth ?? 0), x = q.x ?? (q.biome.opts.x0 + q.biome.opts.x1) / 2;
      const opts = { ground, seed: seed + 401 * (i + 1), ...q, x, track: null };
      delete opts.biome;
      return { id: `mover${i}`, kit: def.make(ctx, opts), lane: l, window: null, opts };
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
      const more = new Set([...held, ...ALSO.flatMap((/** @type {any} */ r) => Array.from(r)), ...c.big.ramps.flatMap((/** @type {any} */ r) => Array.from(r))]);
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
    const lamps = [...(C.lights ?? []).map((/** @type {any} */ l) => place(l)), ...places.flatMap((b) => (b.def.lights?.({ ...ctx, x0: b.opts.x0, x1: b.opts.x1 }, b.opts) ?? []).map((/** @type {any} */ l) => place(l))),
      ...objects.flatMap((q) => (q.def.lights?.(q.o, q.lane) ?? []).map((/** @type {any} */ l) => place(l, { depth: q.lane.depth, window: q.o.p === undefined ? null : windowOf(q.o.p, clock) })))];
    const levels = lamps.filter((l) => l.level), fixed = lamps.filter((l) => l.rec), groups = [...new Set(levels.map((l) => l.level.group))];
    for (const l of fixed) { const c = l.rec.color; l.rec.color = P.lightColor(c); }

    const inside = (/** @type {number[] | null} */ w, /** @type {number} */ t) => !w || (t + 1e-4 >= w[0] && t < w[1]);
    const there = (/** @type {any} */ q, /** @type {any} */ shot) => present(q, (shot.shot.t0 + shot.shot.t1) / 2);
    /** up off the floor for some frames, px: the small jump of somebody startled */
    const hopOf = (/** @type {string} */ id, /** @type {number} */ t) => { for (const a of acts) if (a.hop && a.who === id && t >= a.at && t < a.t1) return Math.round(a.hop * ([0.6, 1, 1, 0.5][frameOf(t - a.at)] ?? 0)); return 0; };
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
      for (const q of c.cues) if (q.t <= t + 1e-4) { Object.assign(st, q.set); if (q.set.dir) held = q.t; }
      for (const a of acts) if (a.who === c.id && t >= a.t0 && t < a.t1) { Object.assign(st, a.set); if (a.set.dir) held = t; }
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
      reset() { life.reset(); for (const c of cast) { c.on = false; c.body.reset(c.track.at(0).x, c.lane.y); c.big?.reset(stage.x, stage.y); c.edge?.reset(stage.x, stage.y); } for (const q of made) q.kit.reset?.(); },
      update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot) {
        life.update(dt, app.camera);
        for (const c of cast) {
          const st = stateOf(c, t, shot), on = there(c, shot) && inView(c.lane, st.x, shot);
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
        if (space) space.attach?.(b.renderer, b.layer('space'));
        for (const q of made) q.kit.onBaked?.(b);
        for (const b2 of places) b2.def.onBaked?.({ ...ctx, ...b }, b2.opts);
      },
      render(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
        r.setScreenShake?.(0, 0);
        app.env.grade.exposure = bright * shot.lamp;                                                 // (a beat dims the whole picture, in steps)
        const camX = shot.camX, camY = shot.camY;
        for (const g of groups) { let k = 1; for (const l of levels) if (l.level.group === g && inside(l.window, t)) k = l.level.k ?? 0; space?.level?.(g, k); }
        if (shot.shot.closeup) closeup(r, t, shot);
        else if (shot.bay) bay(r, t, shot);
        else {
          if (space) { space.render(r, { camX, camY, t, defocus: shot.rack === 'fore' ? 1 : 0 }); space.lights?.(r, { camX, camY, t, k: shot.iris }); }
          life.draw(r.batch, 0, r.camera);
          for (const q of objects) if (q.def.draw && inside(q.o.p === undefined ? null : windowOf(q.o.p, clock), t)) { const [sx, sy] = q.lane.shift(camX, camY); q.def.draw(laneR(r, sx, sy), t, q.o); }
          /** far to near */
          const all = [...made.filter((q) => (q.actor ? there(q, shot) : inside(q.window, t) && there({ id: q.id, window: null }, shot))).map((q) => ({ d: q.lane.depth, go: () => { q.kit.draw(r, t, shot); q.kit.lights?.(r, t); } })),
            ...cast.filter((c) => c.on).map((c) => ({ d: c.lane.depth, go: () => { const [ox, oy] = c.lane.shift(camX, camY); c.body.draw(r, { ox, oy: oy - hopOf(c.id, t), z: c.lane.z, name: c.id }); signs(r, t, c, c.body, c.lane.size, c.lane.z); if (wet) wet.stand(Math.round(c.state.x) + ox, c.lane.y + oy, Math.round(c.lane.size * 0.4), Math.round(c.lane.size), c.lane.z); } }))].sort((a, b) => b.d - a.d);
          for (const q of all) q.go();
          life.draw(r.batch, 1); if (r.fx) life.drawFx(r.fx); life.lights(r); life.areas?.(app.env);
          const now = fixed.filter((l) => inside(l.window, t)).map((l) => { const [sx, sy] = l.lane.shift(camX, camY), q = l.rec; return { ...q, x: q.x * l.lane.p + sx, y: q.y + sy, radius: q.radius && q.radius * l.lane.scale, z: q.z ?? (l.lane.depth ? l.lane.z : undefined) }; });
          for (const { l, k } of nearLights(now, camX, space ? 7 : LAMPS)) P.addSetLight(r, { ...l, k: (l.k ?? 1) * k * (shot.iris < 1 ? 0.55 + 0.45 * shot.iris : 1), ...(shot.iris < 1 ? { radius: Math.round((l.radius ?? 230) * shot.iris) } : {}) }, t);
          if (shot.type === 'reveal') jamb(r, shot);
        }
        drawShotCutFade(r, camX, camY, W, H, shot.cutFade);
      },
      inspect: () => ({ grade, air, rig: plan.rig, shots: shots.length, people: cast.map((c) => ({ id: c.id, x: c.state.x, on: c.on })) }),
      boxes: () => cast.filter((c) => c.on).map((c, i) => { const b = c.body.box(); return { name: c.id, x: b[0], y: b[1], w: b[2], h: b[3], hero: i === 0 }; }),
    };

    /** the signs over somebody's head: in a closeup beside it, where there is room. x, y: the middle of the lower edge of the sign, px: how tall it may be */
    function signs(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ c, /** @type {any} */ body, /** @type {number} */ size, /** @type {number} */ z, /** @type {any} */ shot = null) {
      for (const q of emotes) {
        const def = q.who === c.id && t >= q.t0 && t < q.t1 ? EMOTES[q.kind] : null; if (!def) continue;
        const h = body.joint(size === BIG ? 'head' : 'emote'), close = size === BIG, d = c.state.dir || 1;
        const px = close ? 18 : Math.max(9, Math.min(20, Math.round(size * 0.24)));
        let x = Math.round(h.x), y = Math.round(h.y) - 1;
        if (close) { const cw = W / shot.zoom / 2, ch = H / shot.zoom / 2, cx = shot.camX + shot.focusX * W, cy = shot.camY + shot.focusY * H; x = Math.round(Math.max(cx - cw + 9, Math.min(cx + cw - 9, x + d * 25))); y = Math.round(Math.max(cy - ch + px + 3, Math.min(cy + ch - 8, h.y - 6))); }
        def.draw(r, { x, y, t: t - q.t0, dur: q.t1 - q.t0, px, dir: d, close, z: z - 0.03, seed: c.seed });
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
      space.attach(quiet, l); space.render(quiet, { camX: from, camY: 0, t: t0, defocus: 1 }); space.attach(ctx.renderer, l);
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
      if (c) return Math.max(0, Math.min(playW - W, Math.round(c.track.at(shot.shot.t0 ?? 0).x / c.lane.p - W / 2)));
      const i = shot.index, near = shots[i - 1]?.bay ? shots[i + 1] : shots[i - 1] ?? shots[i + 1];
      return near && !near.bay ? Math.max(0, Math.min(playW - W, near.x0)) : Math.round((playW - W) / 2);
    }
    function closeup(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) {
      const c = castOf[shot.shot.closeup], d = c.state.dir || 1;
      backdrop(shot);
      const up = -hopOf(c.id, t); c.edge.draw(r, { z: Z.ACTOR + 0.012, ox: -d, oy: up - 1 }); c.big.draw(r, { z: Z.ACTOR, name: c.id, oy: up }); signs(r, t, c, c.big, BIG, Z.ACTOR, shot);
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
    const dims = [...new Set(shots.flatMap((/** @type {any} */ q) => [...(q.dim ?? []), ...(q.light ? [0.35, 0.55, 0.8] : [])]))].filter((v) => v < 0.95);
    const live = [...ramps, ...(C.ramps ?? []), ...(actors.length || effects.length ? PEOPLE_RAMPS.slice(0, 2) : []), ...[...actors, ...effects, ...objects].flatMap((q) => q.def.ramps ?? []), ...inserts.flatMap((/** @type {any} */ q) => (typeof q.def.ramps === 'function' ? q.def.ramps(q) : q.def.ramps ?? [])), ...(space?.ramps?.() ?? [])];
    const sl = space?.colors ? baked.layers.find((/** @type {any} */ l) => l.name === 'space') : null;
    if (sl) space.attach({ updateLayerRect() {} }, sl);
    return P.fitMysteryPalette(env, { layers: baked.layers, ramps: live, lights, dims, exact: [P.BRINE, [...held], ...(greyIn(plan) ? [P.ASH] : []), ...(sl ? [space.colors(env, { max: Math.min(120, 190 - held.size), defocus: shots.some((/** @type {any} */ q) => q.bay || q.type === 'rack') })] : [])] });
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
    envOverrides: { ...P.gradeEnv(plan.grade), air: plan.air, lights: { dither: 0.02, wobble: 0.5, wobbleScale: 11, penumbra: 0.18, shadowMin: 0.25, budget: 16 }, ...(C.env ?? {}) },
    ...scene,
  });
}
