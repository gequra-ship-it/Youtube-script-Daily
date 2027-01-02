// @ts-check
// The director: one line per shot, tied to the narration, compiled to the shots film.js plays.
//
//   rows: [{ p: 1, type: 'truck', on: 'console', at: 'right3' }, { p: 1, f: 0.5, type: 'hold', on: 'slip' }, { p: 2, type: 'follow', who: 'hero' }]
//
//   p, f       paragraph of the whole script, and how far into it (0..1) the shot starts. It lasts until the next row, at most to the
//              end of paragraph `to` (default: its own). What no row covers is filled from `cover`.
//   type       hold drift truck reveal hand push insert rack follow pan vertical (film.js says what each does)
//   on         a mark: a name from `marks`, or the id of an object, a person, an insert
//   size       wide full medium close insert, or closeup (somebody redrawn large before a defocused place)
//   at         where the mark stands in the picture: center left3 right3 low high edgeL edgeR, or [x, y] as shares
//   dx, dy, speed   px a move goes, px a second (whole divisors or multiples of 24 stay even; anything else is rounded to one)
//   cut        'hard' (default inside a place), 'dip' (default between two biomes)   · tag: a name for shot.since(name)
//   toward     a mark: leaves the picture open to the side where that stands, instead of `at`   · steps: the sizes of a push, in turn
//   keep       true: leave this framing alone though it repeats the one before (the same picture in a new state)
//
//   beat       instead of a type: a small scene made of several shots (BEATS below). { p, f, beat: 'startle', who, threat, strength: 1..3 }
//              p, f is then the moment of the blow itself (the word it falls on); the quiet before it is taken from the row before.
//
// THE RULES IT KEEPS BY ITSELF: 8 to 20 s a shot where the text allows it, never more than MAX_SHOT; no two neighbours with the same mark
// and size, nor with nearly the same picture (a jump of some px reads as a fault); no zoom while the camera travels; no follow beside a
// follow; a walk fills its shot or the shot ends with it.

import { FPS, evenMove, moveAt, frameOf, snapZoom } from './film.js';

export const MAX_SHOT = 30;
/** a row longer than this is split, s */
export const LONG_SHOT = 24;
/** what a split aims at, and the shortest piece it makes, s */
export const AIM = 13, SHORT = 4;

export const SIZES = Object.freeze({ wide: 1, full: 1.25, medium: 1.5, close: 2, insert: 2.5, closeup: 4 });
const LADDER = ['wide', 'full', 'medium', 'close', 'insert'];
export const AT = Object.freeze({
  center: [0.5, 0.5], left3: [0.333, 0.52], right3: [0.667, 0.52], low: [0.5, 0.667], high: [0.5, 0.333], edgeL: [0.18, 0.58], edgeR: [0.82, 0.58],
});
export const SHOT_TYPES = Object.freeze(['hold', 'drift', 'truck', 'reveal', 'hand', 'push', 'insert', 'rack', 'follow', 'pan', 'vertical']);

// ---- beats -------------------------------------------------------------------------------------------------------------------
/**
 * The four moments a mystery is made of, in numbers; [light, middle, strong] by `strength`. Seconds, or film frames (24 a second) where it says f.
 *   startle   quiet: the camera stands dead and all sound stops · hit: a hard cut to the thing, close, a shake that dies away · react: the
 *             face, large, recoil and "!" · release: back out, somebody breathes
 * Where the numbers come from (qa/study/SOUND.md R1 to R13, VISUAL.md; measured on popular films): the hole in the sound before a hit 0.32 to 0.6 s, before
 * a main scare 0.8 to 2.5; a dark locked picture of 3 s before it; the thing 0.8 to 1.3 s, then the face that saw it, for 3 s; the "!" within 0.1 s
 * of it; a slow approach one size closer every 2.8 s, a hit on each; a heart in pairs 0.5 s apart every 1.8 s. Not measured, mine: px and frames of the shake, hop, dim.
 *   dread     closer and closer by cuts while the lamps go down · reveal: somebody sees, then the thing out of the dark · relief: wide, light comes back
 */
export const BEATS = Object.freeze({
  startle: { quiet: [1.6, 2.2, 3], hole: [0.35, 0.6, 1.2], hit: [0.5, 0.8, 1.1], react: [1.5, 2.2, 3], gesture: ['start', 'recoil', 'stagger'], sound: ['jolt', 'sting_hit', 'sting_hit'], shake: [2, 4, 6], shakeF: [6, 8, 10], emoteF: 2, emote: 1.25, hop: [1, 2, 3], size: ['medium', 'close', 'insert'] },
  dread: { every: 2.8, steps: [['wide', 'medium', 'close'], ['wide', 'medium', 'close', 'insert'], ['full', 'medium', 'close', 'insert']], dim: [[1, 0.85, 0.7], [1, 0.8, 0.6, 0.5], [1, 0.75, 0.5, 0.35]], period: [1.8, 1.3], pair: 0.5 },
  reveal: { look: [1.2, 1.5, 2], swell: 1.2 },
  relief: { wait: 0.6, emote: 1.6, gesture: 2.4 },
});
const BEAT_KEYS = new Set('p f to beat who threat strength size at dir emote gesture appear gone sound tag dur'.split(' '));

/**
 * One beat as shots with fixed times, what the people do in it, and what is heard.
 * @param {any} r the row @param {ReturnType<typeof paragraphClock>} clock @param {Record<string, Mark>} marks
 * @returns {{ parts: { t0: number, t1: number, r: any }[], tail: { t0: number, r: any } | null, acts: any[], emotes: any[], cues: any[], gates: any[] }}
 */
export function expandBeat(r, clock, marks) {
  const B = /** @type {any} */ (BEATS)[r.beat], T = clock.at(r.p, r.f ?? 0), D = clock.duration, k = Math.round(r.strength ?? 2) - 1, fr = 1 / FPS;
  if (!B) throw new Error(`beat p${r.p}: no beat "${r.beat}" (have: ${list(Object.keys(BEATS))})`);
  for (const q of Object.keys(r)) if (!BEAT_KEYS.has(q)) throw new Error(`beat p${r.p}: no option "${q}" (have: ${list(BEAT_KEYS)})`);
  if (!(k >= 0 && k <= 2)) throw new Error(`beat p${r.p}: strength 1, 2 or 3, got ${r.strength}`);
  const who = r.who, it = r.threat ?? null, face = Boolean(who && marks[who]?.closeup), base = { p: r.p, beat: r.beat, keep: true, auto: false };
  for (const id of [who, it]) if (id && !marks[id]) throw new Error(`beat p${r.p}: no mark "${id}" (have: ${list(Object.keys(marks))})`);
  if (!who && !(r.beat === 'dread' && it)) throw new Error(`beat p${r.p}: who does it happen to? (who: an id of people)`);
  /** who is where is known when the shots before are laid out: `toward` leaves the side of the picture empty where it will come from, and dir: 'toward' turns them to it */
  const side = r.dir ?? 1, toward = it && who ? { toward: it } : { at: side > 0 ? 'left3' : 'right3' };
  const acts = /** @type {any[]} */ ([]), emotes = /** @type {any[]} */ ([]), cues = /** @type {any[]} */ ([]), gates = /** @type {any[]} */ ([]), parts = /** @type {any[]} */ ([]);
  const cue = (/** @type {number} */ t, /** @type {string} */ kind, more = {}) => cues.push({ t: clamp(t, 0, D), kind, k: (k + 1) / 3, beat: r.beat, p: r.p, ...more });
  const say = (/** @type {number} */ t, /** @type {string} */ kind, /** @type {number} */ dur, mute = false) => { emotes.push({ who, kind, t0: t, t1: Math.min(D, t + dur) }); if (!mute) cue(t, 'emote', { name: kind, who }); };

  if (r.beat === 'startle') {
    const a = Math.max(0, T - B.quiet[k]), b = Math.min(D, T + (it ? B.hit[k] : 0)), c = Math.min(D, b + B.react[k]), size = r.size ?? (marks[it ?? who]?.bay ? undefined : B.size[k]);
    if (T - a > 0.3) parts.push({ t0: a, t1: T, r: { ...base, part: 'quiet', type: 'hold', on: who, size: 'full', ...toward } });
    if (it) parts.push({ t0: T, t1: b, r: { ...base, part: 'hit', type: 'hold', on: it, size, at: r.at ?? 'center', cut: 'hard', shake: { amp: B.shake[k], frames: B.shakeF[k] }, crash: k === 2, tag: r.tag ?? '' } });
    parts.push({ t0: b, t1: c, r: { ...base, part: 'react', type: 'hold', on: who, size: face ? 'closeup' : 'close', ...toward, cut: 'hard', shake: { amp: it ? 1 : B.shake[k], frames: it ? 4 : B.shakeF[k] }, ...(it ? {} : { tag: r.tag ?? '' }) } });
    cue(a, 'quiet', { dur: T - a }); cue(T - B.hole[k], 'hole', { dur: Math.min(T, B.hole[k]) }); cue(T, 'hit', { name: r.sound ?? B.sound[k], who: it ?? who });
    if (k && it) cue(b, 'react', { name: 'react_low', who }); else cue(T + 0.15, 'gasp', { who });
    say(b + B.emoteF * fr, r.emote ?? '!', B.emote, k === 2);
    acts.push({ who, t0: T, t1: c, set: { gesture: r.gesture ?? B.gesture[k], expr: 'wide', ...(it ? { lookAt: it, dir: 'toward' } : {}) }, hop: B.hop[k], at: b });
    if (it && r.appear) gates.push({ id: it, t0: 0, t1: T });
    if (it && r.gone) gates.push({ id: it, t0: c, t1: D + 1 });
    return { parts, tail: { t0: c, r: { ...base, keep: false, part: 'release', type: 'hand', on: who, size: 'wide', ...toward } }, acts, emotes, cues, gates };
  }
  if (r.beat === 'dread') {
    const on = it ?? who, n = B.steps[k].length, end = Math.min(D, T + (r.dur ?? n * B.every)), step = (end - T) / n;
    cue(T, 'drone', { dur: end - T }); cue(T + step, 'heartbeat', { dur: end - T - step, period: B.period, pair: B.pair }); for (let i = 1; i < n; i++) cue(T + i * step, 'stalk', { name: 'stalk_hit', k: (i + 1) / n * (k + 1) / 3 }); if (who && r.emote) say(T + (end - T) * 0.7, r.emote, 1.6);
    return { parts: [{ t0: T, t1: end, r: { ...base, part: 'dread', type: 'push', on, size: 'wide', steps: B.steps[k], at: r.at, dim: B.dim[k], tag: r.tag ?? '' } }], tail: null, acts, emotes, cues, gates };
  }
  if (r.beat === 'reveal') {
    if (!it) throw new Error(`beat p${r.p}: a reveal needs threat, what is seen`);
    const a = Math.max(0, T - B.look[k]);
    if (T - a > 0.3) parts.push({ t0: a, t1: T, r: { ...base, part: 'look', type: 'hold', on: who, size: face ? 'closeup' : 'close', ...toward } });
    cue(Math.max(0, T - B.swell), 'swell', { name: 'rev_swell', dur: Math.min(T, B.swell) }); cue(T, 'reveal', { name: r.sound ?? (k === 2 ? 'braam' : 'slow_boom'), who: it });
    acts.push({ who, t0: a, t1: T + 1.5, set: { lookAt: it, dir: 'toward' } }); if (r.emote) say(a + 0.4, r.emote, 1);
    if (r.appear) gates.push({ id: it, t0: 0, t1: T });
    return { parts, tail: { t0: T, r: { ...base, part: 'reveal', type: marks[it].bay ? 'insert' : 'reveal', on: it, size: r.size, at: r.at ?? 'right3', light: true, dx: side * 72, tag: r.tag ?? '' } }, acts, emotes, cues, gates };
  }
  cue(T, 'breath', { who }); cue(T, 'ambience', { dur: 3 });                                    // relief
  acts.push({ who, t0: T + B.wait, t1: T + B.wait + B.gesture, set: { gesture: r.gesture ?? 'sigh' } }); say(T + B.wait, r.emote ?? 'sweat', B.emote);
  return { parts, tail: { t0: T, r: { ...base, keep: false, part: 'relief', type: 'drift', on: who, size: r.size ?? 'wide', at: r.at ?? 'left3', dim: [0.7, 0.85, 1, 1, 1, 1], tag: r.tag ?? '' } }, acts, emotes, cues, gates };
}

const clamp = (/** @type {number} */ v, /** @type {number} */ lo, /** @type {number} */ hi) => Math.max(lo, Math.min(hi, v));
const list = (/** @type {Iterable<any>} */ a) => Array.from(a).join(' ');

/**
 * When each paragraph starts. From the page's p0 and pt (seconds inside the chapter), else evenly, else by words.
 * @param {{ p0?: number, pt?: number[], first: number, last: number, duration: number, words?: number[] }} o
 * @returns {{ first: number, last: number, t: number[], duration: number, at: (p: number, f?: number) => number, of: (t: number) => number }}
 */
export function paragraphClock(o) {
  const D = o.duration;
  let first = o.first, t = /** @type {number[]} */ ([]);
  if (o.pt?.length) { first = o.p0 ?? first; t = o.pt.map((v) => clamp(v, 0, D)); } else {
    const n = Math.max(1, o.last - o.first + 1), w = o.words?.length === n ? o.words : Array(n).fill(1), sum = w.reduce((a, b) => a + b, 0) || 1;
    let gone = 0;
    for (let i = 0; i < n; i++) { t.push((gone / sum) * D); gone += w[i]; }
  }
  t[0] = 0;
  for (let i = 1; i < t.length; i++) if (!(t[i] >= t[i - 1])) throw new Error(`paragraph times must rise: pt[${i}] = ${t[i]} after ${t[i - 1]}`);
  const last = first + t.length - 1;
  return {
    first, last, t, duration: D,
    at(p, f = 0) {
      if (p < first) return 0;
      if (p > last) return D;
      const i = Math.floor(p) - first, a = t[i], b = i + 1 < t.length ? t[i + 1] : D;
      return a + (b - a) * clamp(f + (p - Math.floor(p)), 0, 1);
    },
    of(s) { let i = t.length - 1; while (i > 0 && t[i] > s + 1e-4) i--; return first + i; },
  };
}

/** The clock of a page from its URL. @param {URLSearchParams} q @param {number} duration @param {number} first @param {number} last */
export function clockFromUrl(q, duration, first, last) {
  const nums = (/** @type {string} */ k) => (q.get(k) ?? '').split(',').filter((s) => s !== '').map(Number), pt = nums('pt'), pw = nums('pw');
  if ([...pt, ...pw].some((v) => !Number.isFinite(v))) throw new Error(`pt / pw: numbers separated by commas, got "${q.get('pt') ?? q.get('pw')}"`);
  return paragraphClock({ duration, first: Number(q.get('p0')) || first, last, pt, p0: Number(q.get('p0')) || first, words: pw });
}

/** seconds [from, to) of `p: n | [from, to]`; nothing given: the whole chapter. @param {any} p @param {ReturnType<typeof paragraphClock>} clock */
export function windowOf(p, clock) {
  if (p === undefined || p === null) return [0, clock.duration + 1];
  const [a, b] = Array.isArray(p) ? p : [p, p], end = b ?? clock.last;
  return [clock.at(a), end >= clock.last ? clock.duration + 1 : clock.at(Math.floor(end) + 1)];
}

/**
 * Where somebody is at any time: still, or walking in whole px, 24 a second unless told otherwise.
 * @param {{ x: number, dir?: number, speed?: number, path?: { p: number, f?: number, x: number, speed?: number, cut?: boolean }[] }} who
 * @param {ReturnType<typeof paragraphClock>} clock
 */
export function createTrack(who, clock) {
  /** @type {{ t0: number, x0: number, move: any, dir: number }[]} */
  const legs = [{ t0: -1, x0: Math.round(who.x), move: null, dir: who.dir ?? 1 }];
  const legAt = (/** @type {number} */ t) => { let k = 0; for (let i = 1; i < legs.length; i++) if (legs[i].t0 <= t + 1e-4) k = i; return legs[k]; };
  const at = (/** @type {number} */ t) => {
    const g = legAt(t), f = frameOf(Math.max(0, t - g.t0)), d = g.move ? moveAt(g.move, f) : 0, total = g.move?.total ?? 0;
    return { x: g.x0 + d, dir: g.dir, walking: Math.abs(d) < total, d: Math.abs(d), total };
  };
  const add = (/** @type {number} */ t0, /** @type {number} */ x1, /** @type {number} */ speed = who.speed ?? FPS, jump = false) => {
    const from = at(t0), dist = Math.round(x1) - from.x, dir = dist ? Math.sign(dist) : from.dir;
    legs.push(jump ? { t0, x0: Math.round(x1), move: null, dir } : { t0, x0: from.x, dir, move: dist ? { dir, hold: speed >= FPS ? 1 : Math.max(1, Math.round(FPS / speed)), k: Math.max(1, Math.round(speed / FPS)), total: Math.abs(dist) } : null });
    legs.sort((a, b) => a.t0 - b.t0);
  };
  const path = [...(who.path ?? [])].map((q) => ({ ...q, t: clock.at(q.p, q.f ?? 0) })).sort((a, b) => a.t - b.t);
  for (const q of path) add(q.t, q.x, q.speed, q.cut);
  return {
    at,
    /** a follow shot takes over: nothing else moves them before t1 @param {number} t0 @param {number} t1 @param {any} move */
    follow(t0, t1, move) {
      const x0 = at(t0).x;
      for (let i = legs.length - 1; i > 0; i--) if (legs[i].t0 >= t0 - 1e-4 && legs[i].t0 < t1 - 1e-4) legs.splice(i, 1);
      const late = legs.filter((g) => g.t0 >= t1 - 1e-4), want = late.map((g) => ({ t: g.t0, x: g.x0 + (g.move ? g.dir * g.move.total : 0), jump: !g.move, speed: g.move ? (FPS * g.move.k) / g.move.hold : FPS }));
      for (const g of late) legs.splice(legs.indexOf(g), 1);
      legs.push({ t0, x0, move, dir: move.dir });
      legs.sort((a, b) => a.t0 - b.t0);
      for (const w of want) add(w.t, w.x, w.speed, w.jump);
    },
  };
}

/**
 * @typedef {{ x: number, y: number, par?: number, bay?: { id: string, x0: number, kind: string } | null, at?: ((t: number) => { x: number }) | null,
 *   window?: number[] | null, place?: number, person?: boolean, closeup?: string | null }} Mark   par: how fast its depth lane scrolls
 */

/**
 * Rows to shots.
 * @param {any[]} rows
 * @param {{ marks: Record<string, Mark>, clock: ReturnType<typeof paragraphClock>, cover?: any[], tracks?: Record<string, ReturnType<typeof createTrack>>,
 *   W?: number, H?: number, playW: number, worldH?: number, seed?: number, warn?: (m: string) => void, places?: { x0: number, x1: number }[] }} o
 * @returns {any[] & { acts: any[], emotes: any[], cues: any[], gates: any[] }} shots for evalShot (v: 2), tiling 0 .. duration; with what the beats among the rows ask of people and sound
 */
export function compileShots(rows, o) {
  const { marks, clock, tracks = {} } = o, W = o.W ?? 480, H = o.H ?? 270, worldH = o.worldH ?? H, D = clock.duration, warn = o.warn ?? (() => {}), seed = o.seed ?? 1;
  const need = (/** @type {any} */ r) => {
    const name = typeof r === 'string' ? r : `${r.on ?? r.who}`;
    if (!marks[name]) throw new Error(`shot p${r.p ?? '?'}: no mark "${name}" (have: ${list(Object.keys(marks))})`);
    return marks[name];
  };
  for (const r of rows) {
    if (!(r.p >= 0)) throw new Error(`a row needs p, its paragraph: ${JSON.stringify(r)}`);
    if (r.p < clock.first || r.p >= clock.last + 1) throw new Error(`shot p${r.p}: this chapter holds paragraphs ${clock.first} to ${clock.last}`);
    if (r.beat) continue;
    if (!SHOT_TYPES.includes(r.type ?? 'hold')) throw new Error(`shot p${r.p}: no type "${r.type}" (have: ${list(SHOT_TYPES)})`);
    if (r.size !== undefined && !(r.size in SIZES)) throw new Error(`shot p${r.p}: no size "${r.size}" (have: ${list(Object.keys(SIZES))})`);
    if (typeof r.at === 'string' && !(r.at in AT)) throw new Error(`shot p${r.p}: no place "${r.at}" (have: ${list(Object.keys(AT))})`);
    if (r.on) need(r);
  }
  const placeOf = (/** @type {number} */ x) => { const q = (o.places ?? []).findIndex((a) => x >= a.x0 && x < a.x1); return q < 0 ? 0 : q; };

  // ---- 1. spans: what each row holds, what is left for cover
  /** @type {{ r: any, i: number, t0: number, t1?: number }[]} */
  const L = [];
  const more = { acts: /** @type {any[]} */ ([]), emotes: /** @type {any[]} */ ([]), cues: /** @type {any[]} */ ([]), gates: /** @type {any[]} */ ([]) };
  rows.forEach((r, i) => {
    if (!r.beat) { L.push({ r: { type: 'hold', ...r }, i, t0: clock.at(r.p, r.f ?? 0) }); return; }
    const b = expandBeat(r, clock, marks);
    for (const q of b.parts) if (q.t1 - q.t0 > 0.05) L.push({ r: q.r, i, t0: q.t0, t1: q.t1 });
    if (b.tail && D - b.tail.t0 > 0.5) L.push({ r: b.tail.r, i, t0: b.tail.t0 });
    for (const k of /** @type {const} */ (['acts', 'emotes', 'cues', 'gates'])) more[k].push(...b[k]);
  });
  L.sort((a, b) => a.t0 - b.t0 || a.i - b.i);
  // a beat is not cut into: a row that starts inside one waits for its end, or takes the place of its release
  for (let i = 0; i < L.length; i++) {
    const q = L[i], end = Math.max(0, ...L.filter((b) => b.t1 !== undefined && b.i !== q.i && b.t0 <= q.t0 + 1e-3).map((b) => /** @type {number} */ (b.t1)));
    if (q.t1 === undefined && q.t0 < end - 1e-3) { const tail = L.findIndex((b) => b.r.beat && b.t1 === undefined && Math.abs(b.t0 - end) < 1e-3); q.t0 = end; if (tail >= 0 && tail !== i) { L.splice(tail, 1); i = -1; L.sort((a, b) => a.t0 - b.t0 || a.i - b.i); } } else if (q.t1 !== undefined && q.t0 < end - 1e-3) throw new Error(`beat p${q.r.p}: it starts inside the beat before it: give one of them another f`);
  }
  for (let i = 0; i + 1 < L.length; i++) if (L[i].r.beat && L[i].t1 === undefined && L[i].i !== L[i + 1].i && L[i + 1].t0 - L[i].t0 < 2) L.splice(i--, 1);      // (no room for the release: the next row is it)
  for (let i = 1; i < L.length; i++) if (L[i].t0 - L[i - 1].t0 < 1e-3) throw new Error(`two rows start at the same moment (p${L[i].r.p}): give one an f, how far into the paragraph`);
  /** @type {{ t0: number, t1: number, r: any, lock?: boolean }[]} */
  const spans = [];
  let now = 0;
  const gap = (/** @type {number} */ a, /** @type {number} */ b) => { if (b - a > 1e-3) spans.push({ t0: a, t1: b, r: null }); };
  L.forEach((q, i) => {
    let t0 = q.t0;
    if (t0 - now < SHORT && !spans.length) t0 = 0;                                          // (the film starts on its first row)
    gap(now, t0);
    const next = L[i + 1]?.t0 ?? D, own = clock.at(Math.floor(q.r.to ?? q.r.p) + 1);
    let t1 = q.t1 !== undefined ? Math.min(next, q.t1) : Math.min(next, Math.max(own, t0 + SHORT));
    if (next - t1 < SHORT) t1 = next;
    const last = spans[spans.length - 1];
    if (last && last.r && !last.lock && t1 - t0 < 2 && q.r.beat === undefined) warn(`shot p${q.r.p}: only ${(t1 - t0).toFixed(1)} s`);
    if (last && !last.lock && q.r.beat && last.t1 - last.t0 < 1.2 && last.t1 === t0 && spans.length > 1 && !last.r?.beat) { spans.pop(); t0 = last.t0; }     // (a sliver before a beat: part of its quiet)
    spans.push({ t0, t1, r: q.r, lock: q.t1 !== undefined });
    now = t1;
  });
  gap(now, D);

  // ---- 2. cover: marks in turn, sizes in turn
  const pool = (o.cover?.length ? o.cover : Object.keys(marks).filter((k) => !marks[k].bay)).map((c) => (typeof c === 'string' ? { on: c } : c));
  for (const c of pool) need(c);
  const seen = /** @type {Record<string, number>} */ ({}), styles = ['wide', 'medium', 'full', 'close'];
  const visible = (/** @type {Mark} */ m, /** @type {number} */ a, /** @type {number} */ b) => !m.window || ((a + b) / 2 >= m.window[0] && (a + b) / 2 < m.window[1]);
  let turn = seed % 7;
  const auto = (/** @type {number} */ t0, /** @type {number} */ t1, /** @type {any} */ prev, /** @type {any} */ near, /** @type {any} */ next = null) => {
    const fit = pool.filter((c) => visible(marks[c.on], t0, t1)), use = fit.length ? fit : pool;
    if (!use.length) return { type: 'truck', x: (o.playW - W) / 2, size: 'wide', auto: true };
    // the least seen first; not the one just seen; near the last one while that is open
    const cost = (/** @type {any} */ c) => (seen[c.on] ?? 0) * 3 + (prev?.on === c.on ? 100 : 0) + (next && (next.on ?? next.who) === c.on ? 50 : 0) + (near && Math.abs(marks[c.on].x - near) > W ? 1 : 0);
    const c = [...use].sort((a, b) => cost(a) - cost(b) || use.indexOf(a) - use.indexOf(b))[0], m = marks[c.on];
    turn++;
    if (m.bay) return { type: 'insert', ...c, auto: true };
    let size = c.size ?? styles[turn % styles.length];
    if (!c.size && prev?.size === size) size = styles[(turn + 1) % styles.length];
    const wide = SIZES[/** @type {'wide'} */ (size)] === 1;
    return { type: wide ? (turn % 3 === 0 ? 'push' : 'truck') : turn % 2 ? 'drift' : 'hand', at: ['right3', 'left3', 'center', 'edgeR', 'left3', 'edgeL', 'right3'][turn % 7], ...c, size, auto: true };
  };

  // ---- 3. shots, in order: each knows the one before
  /** @type {any[]} */
  const S = [];
  const put = (/** @type {number} */ t0, /** @type {number} */ t1, /** @type {any} */ r) => {
    let s = frame(r, t0, t1);
    const prev = S[S.length - 1];
    if (prev && !r.keep) for (let k = 0; k < 5 && alike(prev, s); k++) {
      const q = { ...r }, was = r.size ?? 'wide';
      if (s.bay || s.type === 'follow') break;
      const ring = LADDER.slice(0, 4), to = ring[(Math.max(0, ring.indexOf(was)) + 1 + k) % ring.length];
      if (k === 0 && !r.auto) warn(`shot p${r.p}: same picture as the one before, size ${was} → ${to}`);
      q.size = to;
      if (SIZES[/** @type {'wide'} */ (to)] > 1 && (q.type === 'truck' || q.type === 'push')) q.type = 'drift';
      s = frame(q, t0, t1);
    }
    if (prev) s.cut = r.cut ?? (!prev.bay && !s.bay && prev.place !== s.place ? 'dip' : 'hard');
    if (s.on) seen[s.on] = (seen[s.on] ?? 0) + 1;
    S.push(s);
    return s;
  };
  /** nearly the same picture: a jolt, not a cut */
  const alike = (/** @type {any} */ a, /** @type {any} */ b) => {
    if (a.bay || b.bay) return Boolean(a.bay && a.bay === b.bay);
    if (a.type === 'follow' || b.type === 'follow') return false;
    const za = a.ladder ? a.ladder[a.ladder.length - 1] : a, zb = b.ladder ? b.ladder[0] : b;
    if (za.zoom !== zb.zoom) return false;
    const end = a.x0 + (a.move && a.type !== 'vertical' ? a.move.dir * a.move.total : 0), cw = W / za.zoom;
    const d = Math.hypot(end + za.focusX * W - b.x0 - zb.focusX * W, a.y0 + za.focusY * H - b.y0 - zb.focusY * H);
    return (a.on && a.on === b.on) || d < cw * 0.25;
  };

  /** One row as a shot: where the camera stands so that the mark falls on its place. */
  function frame(/** @type {any} */ r, /** @type {number} */ t0, /** @type {number} */ t1) {
    const dur = t1 - t0, name = r.on ?? r.who ?? null, m = name ? need(r.on ? r : { ...r, on: r.who }) : null;
    /** @type {any} */
    const s = { v: 2, t0, t1, u0: t0 / D, u1: t1 / D, type: r.type, p: r.p ?? clock.of(t0), tag: r.tag ?? '', on: name, who: r.who ?? null, size: r.size ?? 'wide', auto: Boolean(r.auto), cut: r.cut ?? 'hard', bay: null, row: r, x0: 0, y0: 0, zoom: 1, focusX: 0.5, focusY: 0.5 };
    if (r.type === 'follow') return follow(s, r, dur);
    let bay = m?.bay ?? null, mx = 0, my = H * 0.5, par = 1;
    if (r.size === 'closeup') {
      const cb = m?.closeup ? marks[m.closeup]?.bay : bay?.kind === 'closeup' ? bay : null;
      if (!cb) throw new Error(`shot p${r.p}: nothing to show as a closeup of "${name}" (a person, or an object with an id)`);
      bay = cb; s.on = name;
    }
    if (m) { mx = m.at ? m.at((t0 + t1) / 2).x : m.x; my = m.y; par = m.par ?? 1; } else mx = (r.x ?? (o.playW - W) / 2) + W / 2;
    let size = r.size ?? 'wide', lo = 0, hi = Math.max(0, o.playW - W), at = Array.isArray(r.at) ? r.at : AT[/** @type {'center'} */ (r.at ?? 'center')];
    let zoom = SIZES[/** @type {'wide'} */ (size)];
    if (bay) {
      lo = hi = bay.x0; par = 1; s.bay = bay.id; s.type = ['hold', 'hand', 'push', 'drift', 'insert'].includes(r.type) ? r.type : 'insert';
      if (bay.kind === 'closeup') { const c = marks[bay.id]; mx = c.x; my = c.y; zoom = SIZES.closeup; size = 'closeup'; if (!r.at) at = [(c.faces?.(t0) ?? 1) > 0 ? 0.4 : 0.6, 0.44]; } else if (!r.size) { mx = bay.x0 + W / 2; my = H / 2; at = AT.center; }
      if (s.type === 'drift') s.type = 'hand';
    }
    if (r.toward) {
      const far = marks[r.toward], x = far.at ? far.at(t0).x : far.x, to = Math.sign(x - (bay?.kind === 'closeup' && m ? (m.at ? m.at(t0).x : m.x) : mx)) || 1, edge = bay?.kind === 'closeup' ? [0.4, 0.44] : AT.left3;
      at = [to > 0 ? edge[0] : 1 - edge[0], edge[1]];
    }
    const travels = s.type === 'truck' || s.type === 'pan' || s.type === 'reveal';
    if (travels && zoom > 1) { zoom = 1; size = 'wide'; }
    s.size = size; s.minX = lo; s.maxX = hi;
    const aim = (/** @type {number} */ z) => {
      const cw = W / z, ch = H / z, camX = clamp(Math.round(mx - W / 2 - ((at[0] - 0.5) * cw) / par), lo, hi);
      const sx = (mx - camX - W / 2) * par + W / 2, camY = clamp(Math.round(my - at[1] * ch + ch / 2 - H / 2), 0, Math.max(0, worldH - H));
      const fx = clamp(Math.round(sx - at[0] * cw), 0, W - cw) + cw / 2, fy = clamp(Math.round(my - camY - at[1] * ch), 0, H - ch) + ch / 2;
      return { camX, camY, zoom: z, focusX: fx / W, focusY: fy / H };
    };
    const a = aim(snapZoom(zoom));
    s.x0 = r.x0 ?? a.camX; s.y0 = r.y0 ?? a.camY; s.zoom = a.zoom; s.focusX = a.focusX; s.focusY = a.focusY;
    if (r.zoom) s.zoom = snapZoom(r.zoom);
    if (s.type === 'push') {                                                               // closer along the axis, by cuts
      const from = Math.max(0, LADDER.indexOf(size)), n = clamp(Math.floor(dur / 4), 2, Math.min(3, LADDER.length - from));
      s.ladder = r.steps ? r.steps.map((/** @type {'wide'} */ k) => aim(SIZES[k])) : bay ? [1, 1.25, 1.5].slice(0, n).map((k) => aim(snapZoom(a.zoom * k))) : LADDER.slice(from, from + 5).filter((_, i) => i % 2 === 0 || n === 2).slice(0, n).map((k) => aim(SIZES[/** @type {'wide'} */ (k)]));
      for (const q of s.ladder) { delete q.camX; delete q.camY; }
      if (s.ladder.length < 2) { delete s.ladder; s.type = 'hand'; }
    }
    s.beat = r.beat ?? null; s.part = r.part ?? null;
    if (r.shake) { s.shake = r.shake; if (s.zoom < 1.25) Object.assign(s, (({ camX, camY, ...q }) => ({ ...q, x0: camX, y0: camY }))(aim(1.25))); }              // (the shake moves the crop: it needs a margin)
    if (r.crash) s.crash = [0.6, 0.8, 1].map((q) => { const { camX, camY, ...z } = aim(snapZoom(Math.max(1.25, s.zoom * q))); return z; });
    if (r.dim) s.dim = r.dim;
    // moves, in whole px at an even pace, the mark on its place in the middle of the shot
    const go = (/** @type {number} */ want, /** @type {number} */ centre) => {
      const room = hi - lo, n = Math.min(Math.abs(Math.round(want)), room);
      if (!n) return null;
      let dir = Math.sign(want) || 1;
      let x = s.x0 - Math.round(dir * n * centre);
      x = clamp(x, lo + (dir < 0 ? n : 0), hi - (dir > 0 ? n : 0));
      s.x0 = Math.round(x);
      return evenMove(dir * n, dur);
    };
    const side = r.dir ?? ((Math.round(t0 * 7) + seed) % 2 ? 1 : -1);
    if (s.type === 'drift') s.move = go(r.dx ?? side * Math.max(8, Math.min(28, Math.round(dur * 1.5))), 0.5);
    else if (travels && s.type !== 'reveal') {
      const speed = r.speed ?? 8, px = r.x1 !== undefined ? r.x1 - s.x0 : r.dx ?? side * speed * dur;
      if (r.x0 !== undefined) { s.x0 = clamp(Math.round(r.x0), lo, hi); s.move = evenMove(clamp(s.x0 + px, lo, hi) - s.x0, dur); } else s.move = go(px, 0.5);
    } else if (s.type === 'reveal') {
      // out from behind something dark at 24 px/s, then it stands: the mark is on its place when it stops
      const px = clamp(Math.round(r.dx ?? 96), -hi, hi), end = s.x0, x = clamp(end - px, lo, hi), n = Math.min(Math.abs(end - x), Math.floor(dur * 0.6 * FPS));
      s.x0 = end - Math.sign(px) * n; s.move = n ? { dir: Math.sign(px), hold: 1, k: 1, total: n } : null; s.light = r.light ?? false;
    } else if (s.type === 'vertical') {
      const y1 = clamp(Math.round(r.y1 ?? s.y0 + (r.dy ?? 0)), 0, Math.max(0, worldH - H)); s.move = evenMove(y1 - s.y0, dur);
    } else if (s.type === 'rack') { s.from = r.from ?? 'fore'; s.to = r.to ?? 'play'; }
    if (r.light) s.light = true;
    if (s.move && !s.move.total) s.move = null;
    s.place = placeOf(s.x0 + W / 2);
    s.mark = m ? { x: mx, y: my, par } : null;
    return s;
  }

  function follow(/** @type {any} */ s, /** @type {any} */ r, /** @type {number} */ dur) {
    const id = r.who ?? r.on, track = tracks[id];
    if (!track) throw new Error(`shot p${r.p}: "${id}" cannot be followed: no person of that name (have: ${list(Object.keys(tracks))})`);
    const here = track.at(s.t0), x0 = r.x0 ?? here.x, edge = r.edge ?? 36, rightRoom = o.playW - edge - x0, leftRoom = x0 - edge;
    const dir = r.dir ?? (r.x1 !== undefined ? Math.sign(r.x1 - x0) || 1 : here.dir > 0 === rightRoom > 160 ? here.dir : rightRoom >= leftRoom ? 1 : -1);
    const room = Math.max(0, r.x1 !== undefined ? Math.abs(r.x1 - x0) : dir > 0 ? rightRoom : leftRoom), want = Math.min(room, Math.floor(dur * (r.speed ?? FPS)));
    const walk = evenMove(dir * want, dur);
    s.who = id; s.on = id; s.type = 'follow'; s.size = 'wide'; s.dir = dir; s.actorX0 = x0; s.walk = walk; s.room = room;
    s.lead = Math.round(W * (dir > 0 ? 0.36 : 0.64)); s.minX = 0; s.maxX = Math.max(0, o.playW - W); s.x0 = clamp(x0 - s.lead, s.minX, s.maxX); s.focusY = 0.55;
    s.place = placeOf(x0);
    return s;
  }

  spans.forEach((q, qi) => {
    let { t0 } = q, r = q.r;
    const after = spans[qi + 1]?.r ?? null;
    if (r?.type === 'follow') {
      const prev = S[S.length - 1], id = r.who ?? r.on;
      if (prev?.type === 'follow') {                                                       // two walks run into each other: something between them
        const cutaway = Math.min(6, (q.t1 - t0) / 2); put(t0, t0 + cutaway, auto(t0, t0 + cutaway, prev, null)); t0 += cutaway;
      }
      const room = follow({ t0 }, r, q.t1 - t0).room;
      let t1 = Math.min(q.t1, t0 + Math.min(LONG_SHOT, room / 12));                         // never slower than 12 px/s: it ends where the way ends
      if (q.t1 - t1 < SHORT && q.t1 - t0 <= MAX_SHOT && room / (q.t1 - t0) >= 12) t1 = q.t1;
      if (q.t1 - t1 > 0 && q.t1 - t1 < SHORT) t1 = q.t1 - SHORT;
      if (t1 - t0 < SHORT) { warn(`shot p${r.p}: no way left for "${id}" to walk (${Math.round(room)} px): shown standing`); r = { ...r, type: 'drift', on: id, who: undefined, size: r.size ?? 'full' }; } else {
        const s = put(t0, t1, r); tracks[id].follow(t0, t1, s.walk); t0 = t1; r = null;
        if (q.t1 - t0 < 1e-3) return;
      }
    }
    if (q.lock && r) { put(t0, q.t1, r); return; }
    const dur = q.t1 - t0, limit = r ? (r.long ? MAX_SHOT : LONG_SHOT) : 18, n = dur <= limit + 1e-6 ? 1 : Math.max(2, Math.round(dur / AIM));
    for (let i = 0; i < n; i++) {
      const a = t0 + (dur * i) / n, b = i + 1 === n ? q.t1 : t0 + (dur * (i + 1)) / n, prev = S[S.length - 1];
      if (r && i === 0) { put(a, b, r); continue; }
      // a long row: what it shows, closer, in turn with what stands round it
      const same = r && i % 2 === 1 && r.on && !marks[r.on].bay && r.size !== 'closeup';
      put(a, b, same ? { type: 'drift', p: r.p, on: r.on, at: r.at, size: (r.size ?? 'wide') === 'wide' ? 'medium' : 'wide', auto: true } : auto(a, b, prev, prev && !prev.bay ? prev.x0 + W / 2 : null, i === n - 1 ? after : null));
    }
  });
  S[0].t0 = 0; S[0].u0 = 0; S[S.length - 1].t1 = D; S[S.length - 1].u1 = 1;
  return Object.assign(S, more);
}

/**
 * What is wrong with a list of compiled shots, in words. Empty: nothing. @param {any[]} shots @param {number} duration
 * @param {{ W?: number, H?: number, minShots?: number }} [o] @returns {{ errors: string[], notes: string[] }}
 */
export function auditShots(shots, duration, o = {}) {
  const W = o.W ?? 480, errors = /** @type {string[]} */ ([]), notes = /** @type {string[]} */ ([]);
  const t0 = (/** @type {any} */ s) => s.t0 ?? s.u0 * duration, t1 = (/** @type {any} */ s) => s.t1 ?? s.u1 * duration;
  const say = (/** @type {any} */ s, /** @type {number} */ i, /** @type {string} */ m) => `shot ${i + 1} (p${s.p ?? '?'} ${t0(s).toFixed(1)}-${t1(s).toFixed(1)} s ${s.type} ${s.on ?? ''} ${s.size ?? ''}): ${m}`;
  if (!shots.length) return { errors: ['no shots'], notes };
  if (Math.abs(t0(shots[0])) > 1e-3) errors.push(`the first shot starts at ${t0(shots[0])} s, not at 0`);
  if (Math.abs(t1(shots[shots.length - 1]) - duration) > 1e-3) errors.push(`the last shot ends at ${t1(shots[shots.length - 1])} s, the chapter at ${duration}`);
  shots.forEach((s, i) => {
    const len = t1(s) - t0(s), prev = shots[i - 1];
    if (!(len > 0)) errors.push(say(s, i, `lasts ${len} s`));
    if (len > MAX_SHOT + 1e-3) errors.push(say(s, i, `${len.toFixed(1)} s, the longest allowed is ${MAX_SHOT}`));
    else if (len < SHORT - 0.5 && duration > SHORT && !s.beat && !shots[i + 1]?.beat) notes.push(say(s, i, `only ${len.toFixed(1)} s`));
    if (prev && Math.abs(t0(s) - t1(prev)) > 1e-3) errors.push(say(s, i, `a hole or an overlap of ${(t0(s) - t1(prev)).toFixed(3)} s before it`));
    if (s.v === 2) for (const q of s.ladder ?? [s]) if (Math.abs((q.zoom ?? 1) * 4 - Math.round((q.zoom ?? 1) * 4)) > 1e-6) errors.push(say(s, i, `zoom ${q.zoom} is no quarter`));
    if ((s.type === 'follow' || s.type === 'truck') && (s.zoom ?? 1) > 1) errors.push(say(s, i, 'a zoom while the camera travels'));
    const move = s.walk ?? s.move;
    if (move && s.type !== 'reveal') {
      const ends = (Math.ceil(move.total / move.k) * move.hold) / FPS;
      if (len - ends > 4) errors.push(say(s, i, `the move is over ${(len - ends).toFixed(1)} s before the shot`));
    }
    if (!prev || s.v !== 2) return;
    if (prev.type === 'follow' && s.type === 'follow') errors.push(say(s, i, 'a follow beside a follow'));
    if (s.on && prev.on === s.on && (prev.ladder?.at(-1) ?? prev).zoom === (s.ladder?.[0] ?? s).zoom && !s.row?.keep && s.type !== 'follow' && prev.type !== 'follow') errors.push(say(s, i, 'the same mark at the same size as the shot before'));
    const end = prev.x0 + (prev.move && prev.type !== 'vertical' ? prev.move.dir * prev.move.total : 0), jump = Math.abs(end - s.x0);
    const za = prev.ladder?.at(-1) ?? prev, zb = s.ladder?.[0] ?? s;
    if (prev.type !== 'follow' && s.type !== 'follow' && !s.row?.keep && za.zoom === zb.zoom && jump > 0 && Math.abs(end + za.focusX * W - s.x0 - zb.focusX * W) < 40 && Math.abs(za.focusY - zb.focusY) < 0.1) errors.push(say(s, i, 'the picture jumps by less than 40 px: a jolt, not a cut'));
  });
  if (o.minShots && shots.length < o.minShots) errors.push(`${shots.length} shots, a chapter of ${Math.round(duration)} s wants ${o.minShots} or more`);
  return { errors, notes };
}
