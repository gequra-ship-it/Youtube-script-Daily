// @ts-check
// The director: one line per shot, tied to the narration, compiled to the shots film.js plays.
//
//   rows: [{ p: 1, type: 'truck', on: 'console', at: 'right3' }, { p: 1, f: 0.5, type: 'hold', on: 'slip' }, { p: 2, type: 'follow', who: 'hero' }]
//
//   p, f       paragraph of the whole script, and how far into it (0..1) the shot starts. It lasts until the next row, at most to the
//              end of paragraph `to` (default: its own). What no row covers is filled from `cover`.
//   type       hold drift truck reveal hand push insert rack follow pan vertical whip (film.js says what each does)
//   on         a mark: a name from `marks`, or the id of an object, a person, an insert
//   size       wide full medium close insert, or closeup (a portrait before a defocused place; while portraits are off it is shown as `close`)
//   at         where the mark stands in the picture: center left3 right3 low high edgeL edgeR, or [x, y] as shares
//   dx, dy, speed   px a move goes, px a second (whole divisors or multiples of 24 stay even; anything else is rounded to one)
//   cut        'hard' (default inside a place), 'dip' (default between two biomes), 'act' (1.5 s through black: another time)   · tag: a name for shot.since(name)
//   toward     a mark: leaves the picture open to the side where that stands, instead of `at`   · steps: the sizes of a push, in turn
//   keep       true: leave this framing alone though it repeats the one before (the same picture in a new state)
//   long       true: one picture up to MAX_SHOT; only with something in it that is about to happen
//
//   pov        true: seen with the eyes of somebody who is never shown (who tells the story); the id of a person: he is not in his own picture
//   beat       instead of a type: a small scene made of several shots (BEATS below). { p, f, beat: 'startle', who, threat, strength: 1..3 }
//              p, f is then the moment of the blow itself (the word it falls on); the quiet before it is taken from the row before.
//
// THE RULES IT KEEPS BY ITSELF, measured on popular narrated films (qa/study/VISUAL.md C1 to C9): pictures of 7 s on average and of uneven length,
// 3.5 s in the first 90 s of an episode, 14 at most (20 with `long`), nothing that stands still over 6 s; cover goes round wide / figure / face / detail /
// empty threshold by their share of the time; neighbours on one mark differ by 1.5 times in size, and no two are nearly the same picture (a jump of some px
// reads as a fault); no zoom while the camera travels; no follow beside a follow; a walk fills its shot or the shot ends with it.

import { FPS, evenMove, moveAt, frameOf, snapZoom } from './film.js';
import { HITS, HIT_NAMES } from './blows.js';

/** VISUAL.md C2: the longest picture, the longest without `long`, what a split aims at, the shortest piece; s */
export const MAX_SHOT = 20, LONG_SHOT = 14, AIM = 7, SHORT = 2.5;
/** C3: a picture in which neither the camera moves nor anything threatens, s */
export const STILL_MAX = 6;
/** C2: the beginning of an episode goes faster: so many seconds, this aim */
/** the picture before the first word: how long, how near it goes and when, the light, when the head turns */
const COLD = Object.freeze({ seconds: 4.2, on: 1.1, steps: ['medium', 'insert'], at: [0.56], eyes: 2.95, turn: 1.6 });
export const OPENING = Object.freeze({ seconds: 90, aim: 3.5 });
/** lengths are never even: the pieces of a split, as shares of the aim, in turn */
const UNEVEN = [0.8, 1.35, 0.6, 1.1, 0.75, 1.6, 0.65, 1.2, 0.9, 1.45];
/** C4: how much of the time each kind of picture wants */
export const SHARES = Object.freeze({ wide: 0.3, figure: 0.3, face: 0.2, detail: 0.15, empty: 0.05 });
/** C4: nobody's face for so long, and the next picture is one, s */
const FACE_EVERY = 60;
/** marks that are a way in or out: pictures of them, empty, are the cheapest suspense there is (C6) */
const THRESHOLD = /^(door|window|corridor|gate|hatch|threshold|doorway)/i;

export const SIZES = Object.freeze({ wide: 1, full: 1.25, medium: 1.5, close: 2, insert: 2.5, closeup: 4 });
/** frames a whip-pan lasts (C10: 0.35 to 0.4 s) */
export const WHIP = 9;
/** of two neighbours on one mark the larger shows it at least so much larger (C5) */
const STEP_UP = 1.5;
/** the same framing does not come back before so many seconds */
export const SAME_AFTER = 60;
/** Is it the same picture, whatever happens in it: the same part of the place at the same size? @param {any} a @param {any} b @param {number} [W] @param {number} [H] */
export function sameFraming(a, b, W = 480, H = 270) {
  if (a.black || b.black || a.type === 'follow' || b.type === 'follow' || (a.bay ?? null) !== (b.bay ?? null)) return false;
  const last = (/** @type {any} */ s) => s.ladder?.[0] ?? s.crash?.[0] ?? s, p = last(a), q = last(b); if (Math.max(p.zoom, q.zoom) / Math.min(p.zoom, q.zoom) > 1.2) return false;
  const mid = (/** @type {any} */ s) => s.x0 + (s.move && s.type !== 'vertical' ? (s.move.dir * s.move.total) / 2 : 0), w = W / Math.max(p.zoom, q.zoom);
  return Math.abs(mid(a) + p.focusX * W - mid(b) - q.focusX * W) < w * 0.09 && Math.abs(a.y0 + p.focusY * H - b.y0 - q.focusY * H) < w * 0.07;
}
const LADDER = ['wide', 'full', 'medium', 'close', 'insert'];
export const AT = Object.freeze({
  center: [0.5, 0.5], left3: [0.333, 0.52], right3: [0.667, 0.52], low: [0.5, 0.667], high: [0.5, 0.333], edgeL: [0.18, 0.58], edgeR: [0.82, 0.58],
});
export const SHOT_TYPES = Object.freeze(['hold', 'drift', 'truck', 'reveal', 'hand', 'push', 'insert', 'rack', 'follow', 'pan', 'vertical', 'whip']);

/**
 * The picture that a blow strikes, and the quiet before it: who it comes for and, away from him, what it is about; what is small stands itself in the middle, near (H.mid).
 * @param {any} H the scare (blows.js) @param {{ who: string | null, it: string | null, way: string | null, xOf: (id: string) => number, side: number, bay?: boolean }} q @returns {{ gap: number, before: any }}
 */
export function hitView(H, q) {
  const { who, it, way, xOf, side } = q, gap = way && who ? Math.abs(xOf(way) - xOf(who)) : 0, away = !who || !it || q.bay ? Infinity : Math.abs(xOf(it) - xOf(who)), toward = it && who ? { toward: it } : { at: side > 0 ? 'left3' : 'right3' };
  if (!who) return { gap, before: { on: way ?? it, size: H?.mid && way ? H.view : 'wide', type: 'hold', at: way ? 'center' : side > 0 ? 'right3' : 'left3' } };
  if (H?.mid && way) { // (he keeps a place at the edge of it, his whole back in the picture)
    const view = gap <= 170 ? H.view : gap <= 220 ? 'full' : 'wide', cw = 480 / SIZES[/** @type {'wide'} */ (view)], d = Math.sign(xOf(way) - xOf(who)) || side, u = Math.max(0.5, Math.min(0.78, 0.13 + gap / cw));
    return { gap, before: { on: way, size: view, type: 'hold', at: [d > 0 ? u : 1 - u, H.high ?? 0.52], tries: [] } };
  }
  if (H?.center) return { gap, before: { on: who, size: H.view ?? 'wide', type: 'hold', at: 'center', tries: [] } };
  // (what it is about has been looked for in this very picture: no other one is taken)
  return { gap, before: { on: who, size: H?.view ?? 'wide', type: 'hold', ...(H && way ? { tries: [] } : {}), ...(way ? (gap < 24 ? { at: side > 0 ? 'left3' : 'right3' } : { toward: way, edge: gap > 290 ? 0.1 : gap > 200 ? 0.2 : 0.333 }) : it && !q.bay && away <= FAR ? { ...toward, edge: away > 300 ? 0.1 : 0.333 } : toward) } };
}
/** Where the camera stands for such a picture: the sums of compileShots, to ask beforehand what will be in it. @param {any} v before @param {{ m: any, far?: any, t: number, lo: number, hi: number, W: number, H: number, worldH: number }} q m: the mark it is on, far: the one it looks toward */
export function camOf(v, q) {
  const { m, far, t, lo, hi, W, H, worldH } = q, z = snapZoom(SIZES[/** @type {'wide'} */ (v.size)] ?? 1), x = m.at ? m.at(t).x : m.x, par = m.par ?? 1; let at = Array.isArray(v.at) ? v.at : AT[/** @type {'center'} */ (v.at ?? 'center')];
  if (v.toward && far) { const to = Math.sign((far.at ? far.at(t).x : far.x) - x) || 1, e = v.edge ?? AT.left3[0]; at = [to > 0 ? e : 1 - e, AT.left3[1]]; }
  const cw = W / z, ch = H / z, camX = clamp(Math.round(x - W / 2 - ((at[0] - 0.5) * cw) / par), lo, hi), sx = (x - camX - W / 2) * par + W / 2, camY = clamp(Math.round(m.y - at[1] * ch + ch / 2 - H / 2), 0, Math.max(0, worldH - H));
  return { camX, camY, zoom: z, focusX: (clamp(Math.round(sx - at[0] * cw), 0, W - cw) + cw / 2) / W, focusY: (clamp(Math.round(m.y - camY - at[1] * ch), 0, H - ch) + ch / 2) / H };
}

// ---- beats -------------------------------------------------------------------------------------------------------------------
/**
 * The four moments a mystery is made of, in numbers; [light, middle, strong] by `strength`. Seconds, or film frames (24 a second) where it says F.
 * Where they come from: qa/study/VISUAL.md A1 to A13 (measured with time codes), SOUND.md R1 to R13.
 *   startle   seen: the audience sees the threat, whoever it comes for does not (A1) · quiet: the camera stands dead, lamps go down in steps, the sound has
 *             a hole at its end (A2, A3, A10) · hit: in one frame, no dissolve (A3) · black: nothing, no sound (A5) · react: who saw it, frozen, then
 *             one act (A6, B6) · empty: the same picture as before the blow, and nothing stands there (A7) · release: back out, somebody breathes
 *             shape of the hit (A4): 'cut' to the thing · 'lunge' three sizes, nine frames each · 'tear' the picture breaks into strips and is gone · 'black'
 *             the blow is not shown. Shake only with physical: true, a door, a fall, a crash (A9): a thing that only appears moves no camera.
 *   dread     closer by cuts every 2.8 s while the lamps go down; mode 'rise': the camera stands, the thing comes, px by px, with two stops (A8)
 *   narrator  who tells it, hidden: the black shape at its desk and microphone (people: { id, role: 'shadow', pose: 'narrate' }), wide and then medium, in the dark with one small
 *             light; 7 s, 12 at most, once in 8 minutes or more, at the beginning or the end of a chapter. It is in no other picture
 *   reveal    somebody sees, then the thing out of the dark · relief: wide, light comes back
 */
export const BEATS = Object.freeze({
  startle: {
    quiet: [2, 3, 6], seen: [1.2, 1.5, 2.4], hole: [0.35, 0.6, 1.2], dim: [[1], [1, 0.7, 0.55], [1, 1, 1, 1, 0.7, 0.7, 0.55, 0.55, 0.4, 0.4, 0.4, 0.4]],
    hit: [0.5, 0.8, 1.125], arrive: [0.75, 0.9, 1.15], shape: ['cut', 'cut', 'lunge'], lunge: ['medium', 'insert', 'closeup'], lungeF: 9, tearF: 5, size: ['medium', 'close', 'insert'],
    black: [0, 0.8, 2], blind: 2, react: [2, 2.9, 3.4], empty: [0, 0, 1.7], stunF: 8, gesture: ['start', 'recoil', 'stagger'], coilF: 3, dropF: 7, back: [0, 0.14, 0.5], backF: [1, 9, 34], hop: [1, 2, 3],
    shake: [2, 3, 4], shakeF: [6, 7, 8], sound: ['jolt', 'sting_hit', 'sting_hit'], emoteF: 4, emote: 0.9, noticeF: 14, notice: 0.5,
  },
  dread: { every: 2.8, steps: [['wide', 'medium', 'close'], ['wide', 'medium', 'close', 'insert'], ['full', 'medium', 'close', 'insert']], dim: [[1, 0.85, 0.7], [1, 0.8, 0.6, 0.5], [1, 0.75, 0.5, 0.35]], period: [1.8, 1.3], pair: 0.5, rise: 14, creepF: 5, stops: [[0.3, 1.5], [0.65, 1.5]] },
  reveal: { look: [1.2, 1.5, 2], swell: 1.2 },
  narrator: { dur: 7, most: 12, dim: 0.13 },
  relief: { wait: 0.6, emote: 1.35, gesture: 2.4 },
});
const BEAT_KEYS = new Set('p f to beat who threat strength size at dir emote gesture appear gone sound tag dur shape physical react empty mode hit through by words wrong tells'.split(' '));
/** the same beat takes the same place in the picture before the blow and after it: where `who` stands so that the threat is in the other third */
const FAR = 400;

/**
 * One beat as shots with fixed times, what the people do in it, and what is heard.
 *   more options of startle: shape, physical, react: 'figure' | 'face' | the id of an insert (a hand, an eye) | 'none', empty: false | true, appear (light jolts only), gone: false (it stays)
 *   hit: the scare (HITS of blows.js, all of them in qa/scares/ALL.png), or only where it comes from: near behind there edge dark glass. Left out, one is taken that suits the place and was not used yet;
 *   through: the thing it needs (the window, the door, the bed, the chair). Its `before` is in the quiet already
 *   A hit takes the place of shape; shape, or a threat that is an insert, keeps the older blows
 *   wrong (dread): what the viewer finds first: 'figure' (default: it stands where nobody stood a picture ago) | 'lights' (the lamps go out towards who) | false
 *   emote: over the small figure where it reacts; where a face reacts, half a second before the blow: whoever it comes for has noticed (B6, B8)
 * @param {any} r the row @param {ReturnType<typeof paragraphClock>} clock @param {Record<string, Mark>} marks
 * @returns {{ parts: { t0: number, t1: number, r: any }[], tail: { t0: number, r: any } | null, acts: any[], emotes: any[], cues: any[], gates: any[] }}
 */
export function expandBeat(r, clock, marks) {
  const B = /** @type {any} */ (BEATS)[r.beat], T = clock.at(r.p, r.f ?? 0), D = clock.duration, k = Math.round(r.strength ?? 2) - 1, fr = 1 / FPS;
  if (!B) throw new Error(`beat p${r.p}: no beat "${r.beat}" (have: ${list(Object.keys(BEATS))})`);
  for (const q of Object.keys(r)) if (!BEAT_KEYS.has(q)) throw new Error(`beat p${r.p}: no option "${q}" (have: ${list(BEAT_KEYS)})`);
  if (!(k >= 0 && k <= 2)) throw new Error(`beat p${r.p}: strength 1, 2 or 3, got ${r.strength}`);
  const who = r.who, it = r.threat ?? null, portrait = Boolean(who && marks[who]?.closeup), base = { p: r.p, beat: r.beat, keep: true, auto: false };
  for (const id of [who, it]) if (id && !marks[id]) throw new Error(`beat p${r.p}: no mark "${id}" (have: ${list(Object.keys(marks))})`);
  if (!who && !(['startle', 'dread', 'reveal'].includes(r.beat) && it && r.mode !== 'rise')) throw new Error(`beat p${r.p}: who does it happen to? (who: an id of people)`);
  /** who is where is known when the shots before are laid out: `toward` leaves the side of the picture empty where it will come from, and dir: 'toward' turns them to it */
  const side = r.dir ?? 1, toward = it && who ? { toward: it } : { at: side > 0 ? 'left3' : 'right3' };
  const acts = /** @type {any[]} */ ([]), emotes = /** @type {any[]} */ ([]), cues = /** @type {any[]} */ ([]), gates = /** @type {any[]} */ ([]), parts = /** @type {any[]} */ ([]);
  const cue = (/** @type {number} */ t, /** @type {string} */ kind, more = {}) => cues.push({ t: clamp(t, 0, D), kind, k: (k + 1) / 3, beat: r.beat, p: r.p, ...more });
  const say = (/** @type {number} */ t, /** @type {string} */ kind, /** @type {number} */ dur, mute = false, moves = false) => { emotes.push({ who, kind, t0: t, t1: Math.min(D, t + dur), ...(moves ? { moves } : {}) }); if (!mute) cue(t, 'emote', { name: kind, who }); };
  const part = (/** @type {number} */ t0, /** @type {number} */ t1, /** @type {any} */ q) => { if (t1 - t0 > 0.05) parts.push({ t0, t1: Math.min(D, t1), r: { ...base, ...q } }); return Math.min(D, t1); };

  const hit = r.beat === 'startle' && r.hit && !(it && marks[it].bay) ? r.hit : null; if (hit && !HITS[hit]) throw new Error(`beat p${r.p}: no hit "${hit}" (have: ${list(HIT_NAMES)})`);
  if (!who && !hit && r.beat === 'startle') {                                                       // seen by nobody in the picture: the place, it, the place without it
    const shape = r.shape ?? B.shape[k]; if (!['cut', 'lunge', 'tear', 'black'].includes(shape)) throw new Error(`beat p${r.p}: no shape "${shape}" (have: cut lunge tear black)`);
    const a = Math.max(0, T - B.quiet[k]), bay = Boolean(marks[it].bay), gone = !bay && (r.gone ?? k === 2), view = { on: it, size: bay ? undefined : 'wide', type: 'hold', at: side > 0 ? 'right3' : 'left3' };
    if (!bay && T - a > 0.3) part(a, T, { part: 'quiet', ...view, ...(B.dim[k].length > 1 ? { dim: B.dim[k] } : {}) });
    cue(a, 'quiet', { dur: T - a }); cue(T - B.hole[k], 'hole', { dur: Math.min(T, B.hole[k]) }); cue(T, 'hit', { name: r.sound ?? (r.physical ? 'slam' : B.sound[k]), who: it, shape });
    let t = T; const len = shape === 'lunge' ? 3 * B.lungeF * fr : shape === 'tear' ? 0.3 + B.tearF * fr : B.hit[k];
    if (shape !== 'black') t = part(T, T + len, { part: 'hit', type: 'hold', on: it, size: r.size ?? (bay ? undefined : B.size[k]), at: r.at ?? 'center', cut: 'hard', ...(r.physical ? { shake: { amp: B.shake[k], frames: B.shakeF[k] } } : {}), ...(shape === 'lunge' ? { crash: B.lunge, crashF: B.lungeF } : shape === 'tear' ? { tear: B.tearF } : {}), tag: r.tag ?? '' });
    const ends = t; t = part(t, t + Math.max(0.5, shape === 'black' ? B.blind : 0, B.black[k]), { part: 'black', type: 'hold', on: it, size: bay ? undefined : 'wide', black: true, cut: 'hard', ...(shape === 'black' ? { tag: r.tag ?? '' } : {}) }); cue(ends, 'hole', { dur: t - ends, after: true });
    if (r.appear) gates.push({ id: it, t0: 0, t1: T }); if (gone) gates.push({ id: it, t0: ends, t1: D + 1 });
    if (gone && r.empty !== false) { const from = t; t = part(t, t + (B.empty[k] || 2), { part: 'empty', ...view, cut: 'hard' }); cue(from, 'ambience', { dur: t - from, name: 'room' }); }
    return { parts, tail: null, acts, emotes, cues, gates };
  }
  if (r.beat === 'startle') {
    const xOf = (/** @type {string} */ id) => (marks[id].at ? /** @type {any} */ (marks[id]).at(T).x : marks[id].x), away = !who ? 0 : it && !marks[it].bay ? Math.abs(xOf(it) - xOf(who)) : Infinity;
    const shape = r.shape ?? (it ? B.shape[k] : 'cut'); if (!['cut', 'lunge', 'tear', 'black'].includes(shape)) throw new Error(`beat p${r.p}: no shape "${shape}" (have: cut lunge tear black)`);
    const react = !who ? 'none' : r.react ?? (portrait ? 'face' : 'figure'); if (!['face', 'figure', 'none'].includes(react) && !marks[react]?.bay) throw new Error(`beat p${r.p}: react "${react}" is no insert (or: face figure none)`);
    const face = react === 'face' && portrait, figure = react === 'figure' || (react === 'face' && !portrait), gone = Boolean(it) && (r.gone ?? (k === 2 && !marks[it].bay && !(hit && HITS[hit].stays))), H = hit ? HITS[hit] : null, struck = Boolean(H?.stays);
    const shake = H?.shake ? { shake: { amp: H.shake[k], frames: 5 } } : r.physical && !H ? { shake: { amp: B.shake[k], frames: B.shakeF[k] } } : {}, tag = r.tag ?? '';
    // both in one picture, the threat in the third away from who does not know; too far apart: the threat first, by itself
    const from = it && who && !marks[it].bay ? Math.sign(xOf(it) - xOf(who)) || side : side, way = H && r.through ? r.through : null; if (way && !marks[way]) throw new Error(`beat p${r.p}: through "${way}", and there is no such thing (have: ${list(Object.keys(marks))})`);
    const by = struck ? r.by ?? who : who, { gap, before } = hitView(H, { who: by, it, way, xOf, side, bay: Boolean(it && marks[it].bay) });
    const a = Math.max(0, T - B.quiet[k]), shown = it && !r.appear && !marks[it].bay, first = shown && away > FAR && T - a > B.seen[k] + 0.6 ? a + B.seen[k] : a;
    if (first > a) part(a, first, { part: 'seen', type: 'hold', on: it, size: 'wide', at: side > 0 ? 'right3' : 'left3' });
    // (a scare keeps the light of the room: it is what falls on it. What of it can be seen before stands in the quiet already)
    const low = B.dim[k].map((/** @type {number} */ v) => (H ? Math.max(0.75, v) : v)), blow = { kind: hit, side: way && gap >= 24 ? Math.sign(xOf(way) - xOf(/** @type {string} */ (who))) || from : from, who: by ?? null, it, through: way, T };
    if (T - first > 0.3) { part(first, T, { part: 'quiet', ...before, ...(low.length > 1 ? { dim: low } : {}), ...(H ? { blow: { ...blow, quiet: true } } : {}) }); if (H?.hides && who) gates.push({ id: who, t0: first, t1: T }); }
    if (H) for (const [dt, name, q] of H.cues ?? []) if (T + dt > first && T + dt < D) cue(T + dt, name, { k: q ?? 0.5 });
    cue(a, 'quiet', { dur: T - a }); cue(T - B.hole[k], 'hole', { dur: Math.min(T, B.hole[k]) }); cue(T, 'hit', { name: r.sound ?? H?.sound ?? (r.physical ? 'slam' : B.sound[k]), who: it ?? who, shape: hit ?? shape, ...(H?.loud === false ? { soft: true } : {}) });
    // the blow
    let t = T;
    const on = it ?? who, size = r.size ?? (marks[on]?.bay ? undefined : B.size[k]);
    if (H) {                                                                                // what arrives, over a picture that stands: blows.js
      const last = low[low.length - 1], dark = H.dim && H.dim(0) === 0 ? H.at.find((/** @type {number} */ f) => f > 0) ?? 0 : 0, from2 = T + dark * fr, about = way ?? (H.boat ? who : null), near = H.then && about ? T + H.then : 0, end = Math.min(D, T + (H.hold ?? B.arrive[k])), n = Math.max(1, Math.round((end - from2) * FPS));
      const steady = struck && way && /car|van|truck|jeep|pickup|bus|boat|canoe|ferry/.test(marks[way].kind ?? way), lit = (/** @type {number} */ q) => Math.round(Math.min(1, (H.dim && !steady ? H.dim(q) : 1) * (k ? last : 1)) * 8) / 8, dims = H.dim ? Array.from({ length: n }, (_, i) => lit(dark + i)) : [lit(0)];
      if (dark) t = part(T, from2, { part: 'hit', ...before, cut: 'hard', black: true, blow });
      if (near) { t = part(t, near, { part: 'hit', ...before, cut: 'hard', dim: dims, blow, tag }); t = part(t, end, { part: 'hit', on: about, size: 'close', type: 'hold', at: 'center', tries: [], cut: 'hard', dim: [1], blow: { ...blow }, tag }); }
      else t = part(t, end, { part: 'hit', ...before, cut: struck ? undefined : 'hard', dim: dims, blow, tag, ...(struck ? shake : {}) });
      if (it && H.is !== 'alarm' && !struck) gates.push({ id: it, t0: T, t1: t + B.black[k] + B.react[k] + 4 }); if (H.hides && who) gates.push({ id: who, t0: T, t1: t });
    } else if (shape !== 'black' && (it || shape !== 'cut')) {
      const len = shape === 'lunge' ? 3 * B.lungeF * fr : shape === 'tear' ? 0.3 + B.tearF * fr : B.hit[k];
      t = part(T, T + len, { part: 'hit', type: 'hold', on, size, at: r.at ?? 'center', cut: 'hard', ...shake, ...(shape === 'lunge' ? { crash: B.lunge, crashF: B.lungeF } : shape === 'tear' ? { tear: B.tearF } : {}), tag });
    }
    const hitEnds = t, dark = H ? (H.loud === false || struck ? 0 : B.black[k]) : shape === 'black' ? Math.max(B.blind, B.black[k]) : shape === 'tear' ? Math.max(0.8, B.black[k]) : it ? B.black[k] : 0;
    if (dark) { t = part(t, t + dark, { part: 'black', type: 'hold', on: who, size: 'wide', black: true, cut: 'hard', ...(shape === 'black' ? { tag } : {}) }); cue(hitEnds, 'hole', { dur: t - hitEnds, after: true }); }
    // who saw it: frozen for some frames, then one act
    const seenAt = t, stun = seenAt + B.stunF * fr;
    if (react !== 'none') {
      // (what is being said right after the blow is of a thing: first who saw it, then the thing, until the words are over. `tells`: made by episode.js of its says)
      const say1 = r.tells && !gone && marks[r.tells.on] && !marks[r.tells.on].bay ? r.tells : null, turn1 = say1 ? Math.max(t + 0.8, Math.min(Math.max(t + 1.1, say1.t0 + 0.35), t + B.react[k], D - 1.6)) : 0;
      t = part(t, say1 ? turn1 : t + B.react[k], { part: 'react', type: 'hold', on: face || figure ? who : react, size: face ? 'closeup' : figure ? 'medium' : undefined, ...(face || figure ? toward : {}), cut: 'hard', ...(it ? {} : { ...shake, tag }) });
      if (say1) { const m = marks[say1.on]; t = part(t, Math.max(t + 1.8, Math.min(say1.t1 + 0.5, t + 5)), { part: 'after', type: 'hold', on: say1.on, size: nearestSize(Math.max((m.h ?? 60) * 1.25, (m.w ?? 40) * 0.9)), at: 'center', cut: 'hard' }); }
      if (k && it) cue(seenAt, 'react', { name: 'react_low', who }); else cue(seenAt + 0.15, 'gasp', { who });
    }
    const named = r.emote || null, over = figure ? seenAt + B.emoteF * fr : T - B.noticeF * fr, long = figure ? Math.min(B.emote, B.react[k] - 0.6) : B.notice;
    if (named && (figure || T - a > 1)) say(over, named, long, k === 2 || !figure, figure); // (after a blow the body moves under its sign: nobody stands stiff below a "!")
    // stiff while it is there; then the whole body: a start that opens the hand, away from it, and a breath that is held
    const free = who && marks[who].free !== false, look = it ? { lookAt: it, ...(free ? { dir: 'toward' } : {}) } : {}, go = seenAt + B.coilF * fr, next = k && free && !r.gesture ? go + B.dropF * fr : go;
    // (who stands at the thing that is hit: thrown one step back by it, and there he stays)
    if (struck && by && way && marks[by].free !== false) { const d = Math.sign(xOf(way) - xOf(by)) || side; acts.push({ who: by, t0: T + fr, t1: t, set: { gesture: { name: 'start', kind: 1 }, expr: 'wide', lookAt: way, dir: d }, hop: 1, at: T + 2 * fr, slide: { from: way, side: d, px: 0.18 + 0.04 * k, f: 4 } }); }
    if (who && !(struck && by === who)) {
      if (!struck && H && free && it && T - first > 0.3) acts.push({ who, t0: first, t1: T, set: { dir: 'away', threat: it } });                 // (he does not see what we see)
      acts.push({ who, t0: T, t1: go, set: H && T - first > 0.3 ? { ...(free && it ? { dir: 'away', threat: it } : {}) } : { gesture: 'freeze', expr: 'wide', ...(H ? {} : look) }, hop: B.hop[k], at: T + 2 * fr });
      if (next > go) acts.push({ who, t0: go, t1: next, set: { gesture: 'drop', expr: 'wide', ...look } });
      acts.push({ who, t0: next, t1: t, set: { gesture: r.gesture ?? B.gesture[k], expr: 'wide', ...look }, ...(free && !r.gesture && B.back[k] ? { slide: { from: it, side: from, px: B.back[k], f: B.backF[k] } } : {}) });
    }
    // the same place, and nothing there
    const bare = !who || r.empty === false || !gone ? 0 : B.empty[k] || (r.empty ? 1.7 : 0);
    if (bare) { const from = t; t = part(t, t + bare, { part: 'empty', ...before, cut: 'hard' }); acts.push({ who, t0: from, t1: t, set: { expr: 'afraid', gesture: { name: 'shiver' }, ...look } }); cue(from, 'ambience', { dur: t - from, name: 'room' }); }
    if (it && r.appear) gates.push({ id: it, t0: 0, t1: T });
    if (gone) gates.push({ id: it, t0: hitEnds, t1: D + 1 });
    if (!who) return { parts, tail: null, acts, emotes, cues, gates };
    return { parts, tail: { t0: t, r: { ...base, keep: false, part: 'release', type: 'hand', on: who, size: bare ? 'medium' : figure ? 'wide' : 'full', ...toward } }, acts, emotes, cues, gates };
  }
  if (r.beat === 'narrator') {
    if (!marks[who].narrates) throw new Error(`beat p${r.p}: a narrator beat needs who: somebody of role 'shadow' in the pose 'narrate'`);
    const end = Math.min(D, T + clamp(r.dur ?? B.dur, 3, B.most)), view = { on: who, type: 'hold', at: side > 0 ? 'left3' : 'right3', dim: [B.dim], tag: r.tag ?? '' }, mid = end - T > 5 ? T + (end - T) * 0.55 : end;
    part(T, mid, { part: 'tells', ...view, size: 'wide' }); part(mid, end, { part: 'tells', ...view, size: 'medium', cut: 'hard' }); cue(T, 'ambience', { dur: end - T, name: 'room' });
    return { parts, tail: null, acts, emotes, cues, gates };
  }
  if (r.beat === 'dread') {
    const on = it ?? who;
    if (r.mode !== undefined && r.mode !== 'rise') throw new Error(`beat p${r.p}: no mode "${r.mode}" (have: rise)`);
    if (r.mode === 'rise') {                                                                // the camera stands; the thing comes
      if (!it || !who) throw new Error(`beat p${r.p}: a rise needs who and threat`);
      const end = Math.min(D, T + clamp(r.dur ?? B.rise, 6, MAX_SHOT));
      acts.push({ who: it, t0: T, t1: end, set: {}, creep: { toward: who, every: B.creepF, stops: B.stops } }); cue(T, 'drone', { dur: end - T, k: (k + 1) / 5 });
      if (r.emote) say(T + 0.6, r.emote, 0.9);
      return { parts: [{ t0: T, t1: end, r: { ...base, part: 'rise', type: 'hold', on: who, size: r.size ?? 'wide', toward: it, tag: r.tag ?? '' } }], tail: null, acts, emotes, cues, gates };
    }
    // something is wrong before he knows it: the same picture twice, and the second time somebody stands in it; or the lamps go out towards him, one by one (C of VISUAL.md)
    const near = it && who && !marks[it].bay && !marks[who].bay && Math.abs((marks[it].at ? /** @type {any} */ (marks[it]).at(T).x : marks[it].x) - (marks[who].at ? /** @type {any} */ (marks[who]).at(T).x : marks[who].x)) <= FAR;
    const wrong = r.wrong === undefined ? (near ? 'figure' : null) : r.wrong || null; if (wrong && !['figure', 'lights'].includes(wrong)) throw new Error(`beat p${r.p}: nothing wrong called "${wrong}" (have: figure lights, or false)`);
    if (wrong && !who) throw new Error(`beat p${r.p}: wrong needs who, whoever does not see it`);
    let from = T;
    if (wrong) {
      const all = clamp(r.dur ?? (B.steps[k].length + 0.6) * B.every, 8, MAX_SHOT), same = { on: who, size: 'wide', type: 'hold', when: T + all * 0.35, ...(near ? { ...toward, edge: 0.3 } : toward) }, free = marks[who].free !== false;
      if (wrong === 'figure') {
        if (!it) throw new Error(`beat p${r.p}: wrong 'figure' needs threat`);
        const a = part(T, T + all * 0.2, { part: 'before', ...same }), b = part(a, a + all * 0.15, { part: 'aside', on: who, size: 'medium', type: 'hold', ...toward, edge: 0.42 }), c = part(b, b + all * 0.25, { part: 'wrong', ...same });
        gates.push({ id: it, t0: T - 3, t1: b }); if (free) acts.push({ who, t0: T, t1: c, set: { dir: 'away', threat: it } }); cue(b + 0.5, 'drone', { dur: T + all - b - 0.5 }); from = c;
        if (D - c < 1.2) return { parts, tail: null, acts, emotes, cues, gates };
      } else {
        const c = part(T, T + Math.min(all * 0.7, 9), { part: 'wrong', ...same, out: { side: it ? 0 : side, n: 4 } }); cue(T, 'drone', { dur: T + all - T }); for (let i = 1; i <= 4; i++) cue(T + ((c - T) * i) / 5, 'lights_out', { k: 0.3 + 0.12 * i });
        if (free) acts.push({ who, t0: T, t1: T + (c - T) * 0.62, set: { dir: 'away', ...(it ? { threat: it } : {}) } }, { who, t0: T + (c - T) * 0.62, t1: c, set: { gesture: 'freeze', expr: 'afraid', ...(it ? { lookAt: it, dir: 'toward' } : {}) } });
        return { parts, tail: null, acts, emotes, cues, gates };
      }
      const S = B.steps[k].slice(1), end = Math.min(D, T + all), step = (end - from) / S.length;
      cue(from, 'heartbeat', { dur: end - from, period: B.period, pair: B.pair }); S.forEach((_, i) => cue(from + i * step, 'stalk', { name: 'stalk_hit', k: ((i + 2) / (S.length + 1)) * ((k + 1) / 3) }));
      part(from, end, { part: 'dread', type: 'push', on, size: S[0], steps: S, at: r.at, dim: B.dim[k].slice(1), tag: r.tag ?? '' });
      return { parts, tail: null, acts, emotes, cues, gates };
    }
    const n = B.steps[k].length, end = Math.min(D, T + (r.dur ?? n * B.every)), step = (end - T) / n;
    cue(T, 'drone', { dur: end - T }); cue(T + step, 'heartbeat', { dur: end - T - step, period: B.period, pair: B.pair }); for (let i = 1; i < n; i++) cue(T + i * step, 'stalk', { name: 'stalk_hit', k: (i + 1) / n * (k + 1) / 3 });
    if (who && r.emote) say(T + 0.6, r.emote, Math.min(1.3, step - 0.8));                   // (in the first, widest picture: a balloon is for small figures)
    return { parts: [{ t0: T, t1: end, r: { ...base, part: 'dread', type: 'push', on, size: 'wide', steps: B.steps[k], at: r.at, dim: B.dim[k], tag: r.tag ?? '' } }], tail: null, acts, emotes, cues, gates };
  }
  if (r.beat === 'reveal') {
    if (!it) throw new Error(`beat p${r.p}: a reveal needs threat, what is seen`);
    const a = Math.max(0, T - Math.max(B.look[k], r.emote ? 2 : 0)), face = portrait && !r.emote;
    if (who && T - a > 0.3) part(a, T, { part: 'look', type: 'hold', on: who, size: face ? 'closeup' : 'medium', ...toward });
    cue(Math.max(0, T - B.swell), 'swell', { name: 'rev_swell', dur: Math.min(T, B.swell) }); cue(T, 'reveal', { name: r.sound ?? (k === 2 ? 'braam' : 'slow_boom'), who: it });
    if (who) acts.push({ who, t0: a, t1: T + 1.5, set: { lookAt: it, dir: 'toward' } }); if (who && r.emote && T - a > 1.2) say(a + 0.5, r.emote, 1);
    if (r.appear) gates.push({ id: it, t0: 0, t1: T });
    return { parts, tail: { t0: T, r: { ...base, part: 'reveal', type: marks[it].bay ? 'insert' : 'reveal', on: it, size: r.size, at: r.at ?? 'right3', light: true, dx: side * 72, tag: r.tag ?? '' } }, acts, emotes, cues, gates };
  }
  cue(T, 'breath', { who }); cue(T, 'ambience', { dur: 3 });                                    // relief
  const wait = T + B.wait + (r.emote ? B.emote + 3 * fr : 0); if (r.emote) say(T + B.wait, r.emote, B.emote);
  acts.push({ who, t0: wait, t1: wait + B.gesture, set: { gesture: r.gesture ?? 'sigh' } });
  return { parts, tail: { t0: T, r: { ...base, keep: false, part: 'relief', type: 'drift', on: who, size: r.size ?? 'wide', at: r.at ?? 'left3', dim: [0.7, 0.85, 1, 1, 1, 1], tag: r.tag ?? '' } }, acts, emotes, cues, gates };
}

/** the picture that something so high fills two thirds of */
const nearestSize = (/** @type {number} */ h) => ['full', 'medium', 'close', 'insert'].sort((a, b) => Math.abs(h * SIZES[/** @type {'wide'} */ (a)] - 167) - Math.abs(h * SIZES[/** @type {'wide'} */ (b)] - 167))[0];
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
 * @param {{ x: number, dir?: number, speed?: number, path?: { p: number, f?: number, x: number, speed?: number, cut?: boolean, back?: boolean }[] }} who   back: backwards, the face stays where it was
 * @param {ReturnType<typeof paragraphClock>} clock
 */
export function createTrack(who, clock) {
  /** @type {{ t0: number, x0: number, move: any, dir: number, back?: boolean }[]} */
  const legs = [{ t0: -1, x0: Math.round(who.x), move: null, dir: who.dir ?? 1 }];
  const legAt = (/** @type {number} */ t) => { let k = 0; for (let i = 1; i < legs.length; i++) if (legs[i].t0 <= t + 1e-4) k = i; return legs[k]; };
  const at = (/** @type {number} */ t) => {
    const g = legAt(t), f = frameOf(Math.max(0, t - g.t0)), d = g.move ? moveAt(g.move, f) : 0, total = g.move?.total ?? 0;
    return { x: g.x0 + d, dir: g.back ? -g.dir : g.dir, walking: Math.abs(d) < total, d: Math.abs(d), total };
  };
  const add = (/** @type {number} */ t0, /** @type {number} */ x1, /** @type {number} */ speed = who.speed ?? FPS, jump = false, back = false) => {
    const from = at(t0), dist = Math.round(x1) - from.x, dir = dist ? Math.sign(dist) : from.dir; back &&= dist !== 0;
    legs.push(jump ? { t0, x0: Math.round(x1), move: null, dir, back } : { t0, x0: from.x, dir, back, move: dist ? { dir, hold: speed >= FPS ? 1 : Math.max(1, Math.round(FPS / speed)), k: Math.max(1, Math.round(speed / FPS)), total: Math.abs(dist) } : null });
    legs.sort((a, b) => a.t0 - b.t0);
  };
  const path = [...(who.path ?? [])].map((q) => ({ ...q, t: clock.at(q.p, q.f ?? 0) })).sort((a, b) => a.t - b.t);
  for (const q of path) add(q.t, q.x, q.speed, q.cut, q.back);
  /** everything that begins at t1 or later is laid again onto where they are by then */
  const again = (/** @type {number} */ t1, /** @type {() => void} */ change) => {
    const late = legs.filter((g) => g.t0 >= t1 - 1e-4), want = late.map((g) => ({ t: g.t0, x: g.x0 + (g.move ? g.dir * g.move.total : 0), jump: !g.move, back: g.back, speed: g.move ? (FPS * g.move.k) / g.move.hold : FPS }));
    for (const g of late) legs.splice(legs.indexOf(g), 1);
    change(); legs.sort((a, b) => a.t0 - b.t0);
    for (const w of want) add(w.t, w.x, w.speed, w.jump, w.back);
  };
  return {
    at,
    /** from t0 on to x, at so many px a second; 0: he is there at once. What begins later starts from where he is then @param {number} t0 @param {number} x @param {number} speed @param {boolean} [back] backwards: his face stays where it was */
    go(t0, x, speed, back = false) { again(t0, () => add(t0, x, speed || FPS, !speed, back)); },
    /** whoever walks stands from t0 to t1 and then goes the rest of the way (a sign over the head: the body is frozen) @param {number} t0 @param {number} t1 */
    pause(t0, t1) {
      const g = legAt(t0), w = at(t0); if (!w.walking || !g.move) return;
      for (const q of legs) if (q.t0 > t0 && q.t0 < t1) q.t0 = t1;
      again(t1, () => legs.push({ t0, x0: w.x, move: null, dir: g.dir, back: g.back }, { t0: t1 - 1e-3, x0: w.x, dir: g.dir, back: g.back, move: { ...g.move, total: w.total - w.d } }));
    },
    /** a follow shot takes over: nothing else moves them before t1 @param {number} t0 @param {number} t1 @param {any} move */
    follow(t0, t1, move) {
      const x0 = at(t0).x;
      for (let i = legs.length - 1; i > 0; i--) if (legs[i].t0 >= t0 - 1e-4 && legs[i].t0 < t1 - 1e-4) legs.splice(i, 1);
      again(t1, () => legs.push({ t0, x0, move, dir: move.dir }));
    },
  };
}

/**
 * @typedef {{ x: number, y: number, par?: number, bay?: { id: string, x0: number, kind: string } | null, at?: ((t: number) => { x: number }) | null,
 *   window?: number[] | null, place?: number, person?: boolean, closeup?: string | null, face?: boolean, empty?: boolean }} Mark   par: how fast its depth lane
 *   scrolls · face: the cover may show this person's portrait · empty: a door, a window: a picture with nobody in it
 */

/**
 * Rows to shots.
 * @param {any[]} rows
 * @param {{ marks: Record<string, Mark>, clock: ReturnType<typeof paragraphClock>, cover?: any[], tracks?: Record<string, ReturnType<typeof createTrack>>,
 *   W?: number, H?: number, playW: number, worldH?: number, seed?: number, opening?: number, signs?: { who: string, t0: number, t1: number }[], main?: string, sight?: any, moments?: any[], warn?: (m: string) => void , cold?: string | null, places?: { x0: number, x1: number }[] }} o
 * @returns {any[] & { acts: any[], emotes: any[], cues: any[], gates: any[] }} shots for evalShot (v: 2), tiling 0 .. duration; with what the beats among the rows ask of people and sound
 */
export function compileShots(rows, o) {
  const { marks, clock, tracks = {} } = o, W = o.W ?? 480, H = o.H ?? 270, worldH = o.worldH ?? H, D = clock.duration, warn = o.warn ?? (() => {}), seed = o.seed ?? 1, sight = o.sight ?? null, moments = o.moments ?? [];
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
  /** how far the camera may go: the place the thing is in, two never share a picture @param {number} x */
  const boundsOf = (x) => { const q = o.places?.length ? o.places.find((a) => x < a.x1) ?? o.places[o.places.length - 1] : null; return q && q.x1 - q.x0 >= W ? [q.x0, q.x1 - W] : [0, Math.max(0, o.playW - W)]; };
  const placeOf = (/** @type {number} */ x) => { const q = (o.places ?? []).findIndex((a) => x >= a.x0 && x < a.x1); return q < 0 ? 0 : q; };

  // ---- 1. spans: what each row holds, what is left for cover
  /** @type {{ r: any, i: number, t0: number, t1?: number }[]} */
  const L = [];
  const more = { acts: /** @type {any[]} */ ([]), emotes: /** @type {any[]} */ ([]), cues: /** @type {any[]} */ ([]), gates: /** @type {any[]} */ ([]) };
  let lastShape = '';
  /** a picture before the story begins: dark, then a lamp comes on and somebody stands there; he turns his head, and one is nearer */
  const first = rows.length ? Math.min(...rows.filter((r) => r.beat).map((r) => clock.at(r.p, r.f ?? 0) - 6), D) : D, cold = o.cold && first > COLD.seconds && D >= 20 ? { on: o.cold, t1: COLD.seconds } : null;
  if (cold) {
    const m = marks[cold.on], far = m.bare || m.shadow; const view = { p: clock.first, beat: 'cold', keep: true, auto: false, on: cold.on, at: 'center', cut: 'hard' };
    L.push({ r: { ...view, part: 'dark', type: 'hold', size: far ? 'wide' : 'medium', dim: [0.25] }, i: -1, t0: 0, t1: COLD.on }, { r: { ...view, part: 'cold', type: far ? 'hold' : 'push', size: far ? 'wide' : 'medium', dim: [0.75], ...(far ? {} : { steps: COLD.steps, stepsAt: COLD.at, eyes: COLD.eyes }) }, i: -1, t0: COLD.on, t1: cold.t1 });
    more.gates.push({ id: cold.on, t0: 0, t1: COLD.on });
    if (m.person) more.acts.push({ who: cold.on, t0: 0, t1: cold.t1, set: { gesture: { name: 'slowTurn', t0: COLD.turn } } });
    more.cues.push({ t: 0, kind: 'drone', dur: cold.t1, k: 0.5, beat: 'cold', p: clock.first }, { t: COLD.on, kind: 'flicker', k: 0.6, beat: 'cold', p: clock.first }, { t: COLD.on + (cold.t1 - COLD.on) * COLD.at[0], kind: 'stalk', name: 'stalk_hit', k: 0.5, beat: 'cold', p: clock.first });
  }
  rows.forEach((r, i) => {
    if (r.pov && r.pov !== true && !marks[r.pov]?.person) throw new Error(`shot p${r.p}: pov "${r.pov}" is no person (or true: the eyes of somebody who is never seen)`);
    if (!r.beat) { L.push({ r: { type: r.pov ? 'hand' : 'hold', ...r }, i, t0: clock.at(r.p, r.f ?? 0) }); return; }
    // (the main blow is seen coming)
    if (r.beat === 'startle' && (r.strength ?? 2) === 3 && r.appear) { warn(`startle p${r.p}: appear would hide the threat until the blow; for the main one it stands there, dim, before`); r = { ...r, appear: false }; }
    // (never the same blow twice running: A4)
    if (r.beat === 'startle' && !r.shape && r.threat && !r.hit) { const own = BEATS.startle.shape[Math.round(r.strength ?? 2) - 1]; r = { ...r, shape: own === lastShape ? (own === 'cut' ? 'tear' : 'cut') : own }; }
    if (r.beat === 'startle') lastShape = r.hit ?? r.shape ?? 'cut';
    const b = expandBeat(r, clock, marks);
    for (const q of b.parts) if (q.t1 - q.t0 > 0.05) L.push({ r: q.r, i, t0: q.t0, t1: q.t1 });
    if (b.tail && D - b.tail.t0 > 0.5) L.push({ r: b.tail.r, i, t0: b.tail.t0 });
    for (const k of /** @type {const} */ (['acts', 'emotes', 'cues', 'gates'])) more[k].push(...b[k]);
  });
  // (a beat close behind another has a shorter quiet, down to none; its blow stays on its word)
  for (const q of [...L]) if (q.t1 !== undefined && ['quiet', 'seen', 'look'].includes(q.r.part)) {
    const end = Math.max(0, ...L.filter((b) => b.t1 !== undefined && b.i !== q.i && b.t0 <= q.t1 && b.t1 <= q.t1 + 1e-3 && !['quiet', 'seen', 'look'].includes(b.r.part)).map((b) => b.t1));
    if (end > q.t0) { if (q.t1 - end < 0.3) L.splice(L.indexOf(q), 1); else q.t0 = end; }
  }
  // (the quiet before a blow gives way to what is being said, down to its last second)
  for (const q of o.says ?? []) for (const b of [...L]) if (b.t1 !== undefined && b.r.part === 'quiet' && b.t0 < q.t1 && b.t1 > q.t0) {
    if (q.t0 - b.t0 > 1.6) L.push({ ...b, t1: q.t0 }); else if (q.t0 > b.t0) q.t0 = b.t0;
    if (b.t1 - q.t1 < 0.3) L.splice(L.indexOf(b), 1); else b.t0 = q.t1;
  }
  // what is being said is seen while it is said (says.js). A row of the chapter that starts in such a picture begins after it, if enough of it is left
  for (const q of o.says ?? []) {
    const inside = L.filter((b) => b.t1 === undefined && b.t0 > q.t0 - 2.2 && b.t0 < q.t1 + 1e-3).sort((a, b) => a.t0 - b.t0), last = inside.pop(); for (const b of inside) L.splice(L.indexOf(b), 1);
    if (last) { const next = Math.min(D, ...L.filter((b) => b !== last && b.t0 > q.t1 - 1e-3).map((b) => b.t0), .../** @type {any[]} */ (o.says).filter((b) => b.t0 > q.t1 - 1e-3).map((b) => b.t0)); if (next - q.t1 < 2 || (last.r.on ?? last.r.who) === q.r.on) L.splice(L.indexOf(last), 1); else last.t0 = q.t1; }
  }
  for (const q of o.says ?? []) L.push({ r: q.r, i: 1e4 + q.r.says, t0: q.t0, t1: q.t1 });
  L.sort((a, b) => a.t0 - b.t0 || a.i - b.i);
  // a beat is not cut into: a row that starts inside one waits for its end, or takes the place of its release
  for (let i = 0; i < L.length; i++) {
    const q = L[i], before = new Set(L.filter((b) => b.t1 !== undefined && b.i !== q.i && b.t0 <= q.t0 + 1e-3).map((b) => b.i));
    const end = Math.max(0, ...L.filter((b) => b.t1 !== undefined && before.has(b.i) && (q.t1 === undefined || b.t0 <= q.t0 + 1e-3)).map((b) => /** @type {number} */ (b.t1)));
    if (q.t1 === undefined && q.t0 < end - 1e-3) { const tail = L.findIndex((b) => b.r.beat && b.t1 === undefined && Math.abs(b.t0 - end) < 1e-3); q.t0 = end; q.late = true; if (tail >= 0 && tail !== i) L.splice(tail, 1); L.sort((a, b) => a.t0 - b.t0 || a.i - b.i); i = -1; } else if (q.t1 !== undefined && q.t0 < end - 1e-3) throw new Error(`beat p${q.r.p}: it starts inside the beat before it: give one of them another f`);
  }
  for (let i = 0; i + 1 < L.length; i++) if (L[i].r.beat && L[i].t1 === undefined && L[i].i !== L[i + 1].i && L[i + 1].t0 - L[i].t0 < 2) L.splice(i--, 1);      // (no room for the release: the next row is it)
  // (rows that a long beat has held up: of all that waited for its end the last one is right by then, and it gives way to what comes within a moment)
  for (let i = 0; i + 1 < L.length; i++) if (L[i].late && L[i].t1 === undefined && L[i + 1].t0 - L[i].t0 < 1.2) L.splice(i--, 1); else if (L[i + 1].late && L[i + 1].t1 === undefined && L[i + 1].t0 - L[i].t0 < 1e-3) { L.splice(i + 1, 1); i--; }
  for (let i = 1; i < L.length; i++) if (L[i].t0 - L[i - 1].t0 < 1e-3) throw new Error(`two rows start at the same moment (p${L[i].r.p}): give one an f, how far into the paragraph`);
  // (who or what a blow took away is there again when the script shows it again: a row, a beat or what is said)
  for (const g of more.gates) if (g.t0 > 0 && g.t1 > g.t0 + 2.5) { const back = Math.min(...L.filter((q) => q.t0 > g.t0 + 2.5 && !['empty', 'black', 'react', 'after', 'release'].includes(q.r.part) && [q.r.on, q.r.who, q.r.threat].includes(g.id)).map((q) => q.t0), .../** @type {any[]} */ (o.says ?? []).filter((q) => q.t0 > g.t0 + 2.5 && q.r.on === g.id).map((q) => q.t0)); if (back < g.t1) g.t1 = back - 1e-3; }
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
    if (typeof q.r.pov === 'string') more.gates.push({ id: q.r.pov, t0, t1 });                // (one does not see oneself)
    spans.push({ t0, t1, r: q.r, lock: q.t1 !== undefined });
    now = t1;
  });
  gap(now, D);

  // ---- 2. cover: five kinds of pictures in turn, by their share of the time (C4)
  const pool = (o.cover?.length ? o.cover : Object.keys(marks).filter((k) => !marks[k].bay && !marks[k].found && !marks[k].shadow)).map((c) => (typeof c === 'string' ? { on: c } : c));
  for (const c of pool) need(c);
  const ways = Object.keys(marks).filter((k) => !marks[k].bay && !marks[k].person && (marks[k].empty || THRESHOLD.test(k))).map((on) => ({ on }));
  // (no portraits here: their share goes to what is near and to the figure)
  const shares = pool.some((c) => marks[c.on].face && marks[c.on].closeup) ? SHARES : { ...SHARES, face: 0, detail: 0.36, figure: 0.29 };
  const seen = /** @type {Record<string, number>} */ ({}), spent = /** @type {Record<string, number>} */ ({ wide: 0, figure: 0, face: 0, detail: 0, empty: 0 });
  let sinceFace = 0, turn = seed % 7, clockNow = 0;
  /** when this mark was last shown at this size: the same picture of the same thing does not come back at once */
  const shownAt = /** @type {Record<string, number>} */ ({}), stale = (/** @type {string} */ on, /** @type {string} */ z) => clockNow - (shownAt[`${on}:${z}`] ?? -1e9) < 30;
  const visible = (/** @type {Mark} */ m, /** @type {number} */ a, /** @type {number} */ b) => { const mid = (a + b) / 2; return (!m.window || (mid >= m.window[0] && mid < m.window[1])) && !more.gates.some((g) => marks[g.id] === m && mid >= g.t0 && mid < g.t1); };
  const kindOf = (/** @type {any} */ s) => (s.part === 'empty' || s.way ? 'empty' : s.size === 'closeup' ? 'face' : s.bay || SIZES[/** @type {'wide'} */ (s.size)] >= 2 ? 'detail' : s.size === 'full' || s.size === 'medium' ? 'figure' : 'wide');
  /** what may show a mark as this kind @param {string} kind @param {any} c */
  const sizesFor = (kind, c) => {
    const m = marks[c.on];
    if (m.bay) return kind === 'detail' ? ['bay'] : [];
    if ((m.bare || m.shadow) && kind !== 'wide') return [];
    if (c.size) return kindOf({ size: c.size }) === kind ? [c.size] : [];
    return kind === 'wide' ? ['wide'] : kind === 'figure' ? ['medium', 'full'] : kind === 'face' ? (m.face && m.closeup ? ['closeup'] : []) : kind === 'detail' ? (m.person ? ['close'] : ['insert', 'close']) : [];
  };
  const apart = (/** @type {string} */ a, /** @type {string} */ b) => { const p = SIZES[/** @type {'wide'} */ (a)] ?? 1, q = SIZES[/** @type {'wide'} */ (b)] ?? 1; return Math.max(p, q) / Math.min(p, q) >= STEP_UP - 1e-6; };
  /** what was tried for this picture and cannot be seen from anywhere @type {Set<string>} */
  const blind = new Set();
  /** what somebody does in this time, and what was touched just before it */
  const doing = (/** @type {string} */ on, /** @type {number} */ a, /** @type {number} */ b) => moments.some((q) => q.who === on && q.t0 > a - 0.6 && q.t0 < b - 1.2), touched = (/** @type {string} */ on, /** @type {number} */ a) => moments.some((q) => q.to === on && q.kind !== 'walk' && a >= q.t0 + 0.8 && a < q.t1 + 3.5);
  /** how near a door is shown: it fills about two thirds of the height */
  const wayZ = (/** @type {any} */ m) => (m.h ? ['full', 'medium', 'close', 'insert'].sort((a, b) => Math.abs(m.h * SIZES[/** @type {'wide'} */ (a)] - H * 0.62) - Math.abs(m.h * SIZES[/** @type {'wide'} */ (b)] - H * 0.62))[0] : 'full');
  const auto = (/** @type {number} */ t0, /** @type {number} */ t1, /** @type {any} */ prev, /** @type {any} */ near, /** @type {any} */ next = null, /** @type {string | null} */ own = null, /** @type {number} */ far = 1) => {
    // (the story is where its lead is, or whoever has his part now under another id, or without one where the last picture was: nothing is shown of another place meanwhile)
    const last = [...S].reverse().find((s) => !s.bay && marks[s.on]), seenNow = (/** @type {string} */ id) => Boolean(marks[id]?.at) && visible(marks[id], t0, t1), me = o.main && seenNow(o.main) ? o.main : Object.keys(marks).find((id) => marks[id].person && !marks[id].bay && !marks[id].depth && !marks[id].narrates && !marks[id].shadow && seenNow(id)), lead = me ? placeOf(/** @type {any} */ (marks[me]).at((t0 + t1) / 2).x) : last ? placeOf(marks[last.on].x) : -1, here = (/** @type {any} */ c) => lead < 0 || Boolean(marks[c.on].bay) || placeOf(marks[c.on].at ? /** @type {any} */ (marks[c.on]).at((t0 + t1) / 2).x : marks[c.on].x) === lead;
    const open = pool.filter((c) => !blind.has(c.on) && here(c)), fit = open.filter((c) => visible(marks[c.on], t0, t1)), there2 = pool.filter((c) => here(c) && visible(marks[c.on], t0, t1)), rest = fit.length || there2.length ? [] : Object.keys(marks).filter((k) => !marks[k].bay && !marks[k].found && !marks[k].shadow && !marks[k].narrates && !blind.has(k) && visible(marks[k], t0, t1)).map((on) => ({ on })).filter(here), ways2 = ways.filter((c) => here(c) && visible(marks[c.on], t0, t1)), dur = t1 - t0;
    // (what the chapter lets be shown, then anything that stands there now. Never a thing whose paragraphs are over)
    const use = fit.length ? fit : there2.length ? there2 : rest;
    if (!use.length && !ways2.length) return { type: 'truck', x: last ? last.x0 : (o.playW - W) / 2, size: 'wide', auto: true };
    const sum = Object.values(spent).reduce((a, b) => a + b, 0) + dur, was = prev ? kindOf(prev) : null, want = Object.keys(shares).map((k) => ({ k, d: (t0 < 8 ? { wide: 0.2, figure: 0.6, detail: -0.6, empty: -0.6 }[k] ?? 0 : 0) + /** @type {any} */ (shares)[k] - spent[k] / sum - (k === was ? (S.length > 1 && !S[S.length - 2].black && kindOf(S[S.length - 2]) === was ? 1 : 0.5) : 0) + (k === 'face' && sinceFace > FACE_EVERY - dur ? 1 : 0) })).sort((a, b) => b.d - a.d);
    // the least seen first; not the one just seen; near the last one while that is open; what the row is about before the rest
    const cost = (/** @type {any} */ c) => (seen[c.on] ?? 0) * 3 + (prev?.on === c.on ? 100 : 0) + (next && (next.on ?? next.who) === c.on ? 50 : 0) + (own === c.on ? -8 : 0) - (doing(c.on, t0, t1) ? 9 : 0) - (touched(c.on, t0) ? 9 : 0) + (near && Math.abs((marks[c.on].at ? /** @type {any} */ (marks[c.on]).at((t0 + t1) / 2).x : marks[c.on].x) - near) > W ? far : 0);
    turn++; clockNow = t0;
    for (const { k } of want) {
      if (k === 'empty') {
        const w = ways.filter((c) => !blind.has(c.on) && here(c) && visible(marks[c.on], t0, t1) && prev?.on !== c.on).sort((a, b) => (seen[a.on] ?? 0) - (seen[b.on] ?? 0))[0];
        if (w && dur <= 4) return { type: 'hold', ...w, size: wayZ(marks[w.on]), at: 'center', way: true, auto: true };
        continue;
      }
      // (a door and a window have their turn as empty places already: seldom a detail as well)
      const dear = (/** @type {any} */ q) => cost(q) + (k === 'detail' && ways.some((w) => w.on === q.on) ? 6 : 0) + (sizesFor(k, q).every((z) => stale(q.on, z)) ? 20 : 0);
      const c = use.filter((q) => sizesFor(k, q).some((z) => z === 'bay' ? prev?.on !== q.on : prev?.on !== q.on || apart(z, prev.size))).sort((a, b) => dear(a) - dear(b) || use.indexOf(a) - use.indexOf(b))[0];
      if (c && k !== want[want.length - 1].k && k !== 'figure' && sizesFor(k, c).every((z) => stale(c.on, z))) continue;
      if (!c || (prev?.on === c.on && use.length > 2 && k !== want[want.length - 1].k && use.some((q) => q.on !== c.on && want.some((w) => sizesFor(w.k, q).length)) && turn % 3)) continue;
      const sizes = sizesFor(k, c), ok = sizes.filter((z) => prev?.on !== c.on || apart(z, prev.size)).sort((a, b) => (shownAt[`${c.on}:${a}`] ?? -1) - (shownAt[`${c.on}:${b}`] ?? -1)), size = ok[0] === undefined ? sizes[sizes.length - 1] : ok.length > 1 && shownAt[`${c.on}:${ok[0]}`] === undefined && shownAt[`${c.on}:${ok[1]}`] === undefined ? ok[turn % ok.length] : ok[0], at = ['right3', 'left3', 'center', 'right3', 'left3', 'edgeL', 'edgeR'][turn % 7];
      if (size === 'bay') return { type: 'insert', ...c, auto: true };
      return { type: k === 'wide' ? (dur > 6 && turn % 3 === 0 ? 'push' : 'truck') : k === 'figure' ? (dur <= STILL_MAX && turn % 3 === 0 ? 'hand' : 'drift') : dur <= STILL_MAX ? 'hand' : 'drift', at: k === 'detail' && !marks[c.on].person ? ['center', 'left3', 'right3'][(seen[c.on] ?? 0) % 3] : at, ...c, size, auto: true };
    }
    const c = [...(use.length ? use : ways2)].sort((a, b) => cost(a) - cost(b))[0];
    return marks[c.on].bay ? { type: 'insert', ...c, auto: true } : { type: 'drift', at: 'left3', ...c, size: c.size ?? (prev?.size === 'wide' ? 'medium' : 'wide'), auto: true };
  };

  // ---- 3. shots, in order: each knows the one before
  /** @type {any[]} */
  const S = [];
  /** has this very framing been on the screen within the last minute? */
  const again = (/** @type {any} */ s) => {
    if (s.type === 'follow' || s.black) return false;
    for (let i = S.length - 1; i >= 0 && S[i].t1 > s.t0 - SAME_AFTER; i--) if (sameFraming(S[i], s, W, H)) return true;
    return false;
  };
  /** the framing a beat took before its blow is the one after it @type {Map<string, any>} */
  const beatCam = new Map();
  /**
   * A row as the picture that shows its thing: the row as it stands, or else the thing on another side, nearer or farther, until it is seen, differs from the
   * picture before and was not on the screen in the last minute. ok: all three
   * @param {number} t0 @param {number} t1 @param {any} r @returns {{ s: any, ok: boolean, q: number, why: string }}
   */
  /** what else has to be in the picture @param {any} s @param {any} r @param {number} t @param {any} g */
  const also = (s, r, t, g) => {
    if (!r.also?.length || s.bay) return g; let low = 1, miss = '';
    for (const id of r.also) {
      const m = marks[id], cw = W / s.zoom, x = ((m.at ? m.at(t).x : m.x) - s.x0 - W / 2) * (m.par ?? 1) + W / 2 - (s.focusX * W - cw / 2), w = (m.w ?? 24) / 2, part = clamp((Math.min(cw, x + w) - Math.max(0, x - w)) / (2 * w), 0, 1), seen = part && sight ? Math.min(part, sight.look(m, { camX: s.x0, camY: s.y0, zoom: s.zoom, focusX: s.focusX, focusY: s.focusY }, t).seen) : part;
      if (seen < low) { low = seen; if (part < 0.6 || seen < (id === r.behind ? 0.1 : 0.35)) miss = `${id} is not in it`; }
    }
    return miss ? { ...g, ok: false, q: Math.min(g.q, low) - 0.5, why: miss } : g;
  };
  const choose = (t0, t1, r) => {
    const prev = S[S.length - 1], first = frame(r, t0, t1), was = first.bay ? 'bay' : first.size, memo = r.beat ? `${r.p}:${r.beat}:${r.on}:${r.size}:${r.toward ?? ''}` : '';
    const rate = (/** @type {any} */ s) => {
      const g = also(s, r, (t0 + t1) / 2, sight && !s.bay ? sight.shot(s, marks) : { ok: true, q: 1, lost: false, why: '' }), twin = Boolean(prev && !r.keep && !(s.bay && s.bay !== prev.bay) && s.type !== 'follow' && alike(prev, s)), old = !r.keep && !twin && again(s);
      return { s, ok: g.ok && !twin && !old, q: g.q - (twin ? 3 : 0) - (old ? 0.5 : 0), why: twin ? 'same picture as the one before' : old ? 'the same framing within a minute' : g.why, lost: g.lost };
    };
    if (memo && beatCam.has(memo)) return rate(frame({ ...r, ...beatCam.get(memo) }, t0, t1));
    let best = rate(first); if (best.ok || r.type === 'follow' || r.black || (r.keep && !r.beat)) return best;
    const list = /** @type {any[]} */ (r.tries ? [...r.tries] : []), travels = ['truck', 'push', 'pan'].includes(r.type);
    if (r.tries) { /* (all of it in one picture: only these) */ } else if (first.bay) { if (first.size !== 'closeup') for (const zoom of [1, 1.5, 2, 1.75, 1.25, 2.5]) for (const at of ['center', 'left3', 'right3', 'low', 'high']) list.push({ zoom, at }); } else {
      const sides = ['left3', 'right3', 'center', 'edgeL', 'edgeR'].filter((v) => v !== r.at), fixed = r.toward || first.coming || first.going, all = fixed ? [[0.42, 0.52], [0.58, 0.52], [0.25, 0.55], [0.75, 0.55]] : sides;
      // (a balloon belongs to small figures, whatever else has to change)
      const small = r.small || [...(o.signs ?? []), ...more.emotes].some((q) => q.who === first.on && q.t0 < t1 && q.t1 > t0);
      if (first.coming || first.going) { for (const size of ['medium', 'close']) list.push({ size, exact: true }); }
      const sizes = [...new Set(['medium', 'wide', 'close', 'full', 'insert'])].filter((z) => z !== was && !(small && SIZES[/** @type {'wide'} */ (z)] > 1.5) && !(marks[first.on]?.bare && z !== 'wide') && !(r.way && SIZES[/** @type {'wide'} */ (z)] < 1.25)).sort((a, b) => Math.abs(Math.log(SIZES[/** @type {'wide'} */ (a)] / first.zoom)) - Math.abs(Math.log(SIZES[/** @type {'wide'} */ (b)] / first.zoom)));
      for (const at of all) list.push({ at, toward: undefined });
      if (!r.keep) for (const size of sizes) for (const at of [r.at, ...all]) list.push({ size, at, ...(travels && size !== 'wide' ? { type: 'drift' } : {}) });
    }
    for (const q of list) {
      const n = rate(frame({ ...r, ...q }, t0, t1)); if (n.q > best.q + 1e-6 || (n.ok && !best.ok)) { best = n; best.s.tried = q; } if (n.ok) break;
    }
    if (memo && best.s.tried) beatCam.set(memo, best.s.tried);
    return best;
  };
  const put = (/** @type {number} */ t0, /** @type {number} */ t1, /** @type {any} */ r, /** @type {any} */ had = null) => {
    const prev = S[S.length - 1], got = had ?? choose(t0, t1, r), s = got.s;
    if (!got.ok && !r.auto && !r.beat) warn(`shot p${r.p} on "${r.on ?? r.who}": ${got.why}${got.lost ? '' : ' (shown all the same)'}`);
    if (r.type === 'whip' && prev) whip(s, prev);
    if (prev) s.cut = r.cut ?? (!prev.bay && !s.bay && prev.place !== s.place && !together(prev, s) ? 'dip' : 'hard');
    if (s.on) { seen[s.on] = (seen[s.on] ?? 0) + 1; shownAt[`${s.on}:${s.bay ? 'bay' : s.size}`] = t1; }
    s.way = Boolean(r.way); if (!s.black) { const k = kindOf(s); spent[k] += t1 - t0; sinceFace = k === 'face' ? 0 : sinceFace + t1 - t0; }
    S.push(s);
    return s;
  };
  /** two places of one running scene: black between them only where the story goes somewhere else. Not inside a paragraph, not to and fro within 20 s, not between places that are one (biomes: joins) @param {any} a @param {any} b */
  function together(a, b) {
    const J = (/** @type {number} */ i) => o.places?.[i]?.joins; if (J(a.place) !== undefined && J(a.place) === J(b.place)) return true;
    const par = (/** @type {number} */ t) => { let p = clock.first; for (let q = clock.first; q <= clock.last; q++) if (clock.at(q) <= t + 1e-3) p = q; return p; };
    return par(a.t0) === par(b.t0 + 0.3) && par(a.t1 - 0.3) === par(b.t0 + 0.3) || S.some((q) => !q.bay && !q.black && q.place === b.place && q.t1 > b.t0 - 20);
  }
  /** nearly the same picture: a jolt, not a cut */
  const alike = (/** @type {any} */ a, /** @type {any} */ b) => {
    const za = a.ladder?.at(-1) ?? a, zb = b.ladder?.[0] ?? b;
    if (a.bay || b.bay) return Boolean(a.bay && a.bay === b.bay && Math.max(za.zoom, zb.zoom) / Math.min(za.zoom, zb.zoom) < STEP_UP);
    if (a.black || b.black || a.type === 'follow' || b.type === 'follow') return false;
    if (a.on && a.on === b.on) return Math.max(za.zoom, zb.zoom) / Math.min(za.zoom, zb.zoom) < STEP_UP - 1e-6;
    if (za.zoom !== zb.zoom) return false;
    const end = a.x0 + (a.move && a.type !== 'vertical' ? a.move.dir * a.move.total : 0), cw = W / za.zoom;
    return Math.hypot(end + za.focusX * W - b.x0 - zb.focusX * W, a.y0 + za.focusY * H - b.y0 - zb.focusY * H) < cw * 0.25;
  };
  /** C10: nine frames from where the last picture stood to this one, then it stands */
  const whip = (/** @type {any} */ s, /** @type {any} */ prev) => {
    if (s.bay || prev.bay || prev.black) { s.type = 'hold'; return; }
    const from = prev.x0 + (prev.move && prev.type !== 'vertical' ? prev.move.dir * prev.move.total : 0), d = clamp(s.x0 - from, -W, W) || W, n = Math.abs(d), x = clamp(s.x0 - d, s.minX, s.maxX), px = Math.abs(s.x0 - x);
    if (px < 90) { s.type = 'hold'; warn(`shot p${s.p}: a whip of ${n} px is none: shown standing`); return; }
    const k = Math.ceil(px / WHIP); s.move = { dir: Math.sign(s.x0 - x), hold: 1, k, total: px }; s.x0 = x;
  };

  /** One row as a shot: where the camera stands so that the mark falls on its place. */
  function frame(/** @type {any} */ r, /** @type {number} */ t0, /** @type {number} */ t1) {
    // (portraits are off, or this one has none: the figure, as near as it goes)
    if (r.size === 'closeup' && r.on !== undefined && !marks[r.on]?.closeup && marks[r.on]?.bay?.kind !== 'closeup' && marks[r.on]?.person) r = { ...r, size: 'close' };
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
    if (m) { mx = m.at ? m.at(r.when ?? (t0 + t1) / 2).x : m.x; my = m.y; par = m.par ?? 1; } else mx = (r.x ?? (o.playW - W) / 2) + W / 2;
    // (who walks in is framed by where he will stand, who leaves by where he stood; the picture waits for him, or keeps the place he left)
    if (m?.at && !bay && !r.beat) { const q = moments.find((v) => v.who === name && ((v.kind === 'enter' && v.t0 <= t0 + 0.05 && v.t1 > t0 + 1) || (v.kind === 'leave' && v.t0 < Math.min(t1 - 1, t0 + 4) && v.t0 > t0 - 2.5))); if (q) { const e = q.kind === 'enter'; mx = m.at(e ? q.t1 : Math.min(q.t0, t0 + 0.1)).x; r = { ...r, type: 'hold', size: r.exact ? r.size : 'wide', at: q.side < 0 ? 'left3' : 'right3' }; s.type = 'hold'; s.row = { ...r, long: true }; s[e ? 'coming' : 'going'] = true; } }
    let size = r.size ?? 'wide', [lo, hi] = boundsOf(mx), at = Array.isArray(r.at) ? r.at : AT[/** @type {'center'} */ (r.at ?? 'center')];
    let zoom = SIZES[/** @type {'wide'} */ (size)];
    if (bay) {
      lo = hi = bay.x0; par = 1; s.bay = bay.id; s.type = ['hold', 'hand', 'push', 'drift', 'insert'].includes(r.type) ? r.type : 'insert';
      if (bay.kind === 'closeup') { const c = marks[bay.id]; mx = c.x; my = c.y; zoom = SIZES.closeup; size = 'closeup'; if (!r.at) at = [(c.faces?.(t0) ?? 1) > 0 ? 0.4 : 0.6, 0.44]; } else if (!r.size && !r.zoom) { mx = bay.x0 + W / 2; my = H / 2; at = AT.center; }
      if (s.type === 'drift') s.type = 'hand';
    }
    if (r.toward) {
      const far = marks[r.toward], x = far.at ? far.at(t0).x : far.x, to = Math.sign(x - (bay?.kind === 'closeup' && m ? (m.at ? m.at(t0).x : m.x) : mx)) || 1, edge = bay?.kind === 'closeup' ? [0.4, 0.44] : [r.edge ?? AT.left3[0], AT.left3[1]];
      at = [to > 0 ? edge[0] : 1 - edge[0], edge[1]];
    }
    const travels = ['truck', 'pan', 'reveal', 'whip'].includes(s.type);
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
    if (r.zoom) { const z = bay ? aim(snapZoom(r.zoom)) : null; s.zoom = snapZoom(r.zoom); if (z) { s.focusX = z.focusX; s.focusY = z.focusY; } }
    if (s.type === 'push') {                                                               // closer along the axis, by cuts of 1.5 and more
      const from = Math.max(0, LADDER.indexOf(size)), n = clamp(Math.floor(dur / 4), 2, Math.min(3, LADDER.length - from));
      s.ladder = r.steps ? r.steps.map((/** @type {'wide'} */ k) => aim(SIZES[k])) : bay ? [1, 1.5].map((k) => aim(snapZoom(a.zoom * k))) : LADDER.slice(from, from + 5).filter((_, i) => i % 2 === 0).slice(0, n).map((k) => aim(SIZES[/** @type {'wide'} */ (k)]));
      if (r.stepsAt) s.ladderAt = r.stepsAt;
      for (const q of s.ladder) { delete q.camX; delete q.camY; }
      if (s.ladder.length < 2) { delete s.ladder; s.type = dur > STILL_MAX ? 'drift' : 'hand'; }
    }
    s.beat = r.beat ?? null; s.part = r.part ?? null;
    if (r.shake) { s.shake = r.shake; if (s.zoom < 1.25) Object.assign(s, (({ camX, camY, ...q }) => ({ ...q, x0: camX, y0: camY }))(aim(1.25))); }              // (the shake moves the crop: it needs a margin)
    if (r.crash) { s.crash = r.crash.map((/** @type {'wide'} */ q) => { const { camX, camY, ...z } = aim(SIZES[q]); return z; }); s.crashF = r.crashF; }
    if (r.black) s.black = true; if (r.tear) s.tear = r.tear;
    // C7: a paper, and from its middle on the one thing on it that counts
    if (s.type === 'insert' && bay && bay.kind !== 'closeup' && !r.size && !r.zoom && !r.keep && dur >= 4 && m && (bay.nearest ?? 1.5) > 1) { mx = m.x; my = m.y; const { camX, camY, ...z } = aim(snapZoom(bay.nearest ?? 1.5)); s.ladder = [{ zoom: 1, focusX: 0.5, focusY: 0.5 }, z]; s.ladderAt = [0.6]; }
    if (r.dim) s.dim = r.dim;
    if (r.blow) s.blow = r.blow; if (r.eyes) s.eyes = r.eyes;
    if (r.out) { const far = r.toward && marks[r.toward]; s.out = { ...r.out, side: r.out.side || Math.sign((far ? (far.at ? /** @type {any} */ (far).at(t0).x : far.x) : mx + 1) - mx) || 1 }; }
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
    else if (travels && s.type !== 'reveal' && s.type !== 'whip') {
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
    const here = track.at(s.t0), x0 = r.x0 ?? here.x, edge = r.edge ?? 36, [lo, hi] = boundsOf(x0), rightRoom = hi + W - edge - x0, leftRoom = x0 - lo - edge;
    const dir = r.dir ?? (r.x1 !== undefined ? Math.sign(r.x1 - x0) || 1 : here.dir > 0 === rightRoom > 160 ? here.dir : rightRoom >= leftRoom ? 1 : -1);
    const room = Math.max(0, r.x1 !== undefined ? Math.abs(r.x1 - x0) : dir > 0 ? rightRoom : leftRoom), want = Math.min(room, Math.floor(dur * (r.speed ?? FPS)));
    const walk = evenMove(dir * want, dur);
    s.who = id; s.on = id; s.type = 'follow'; s.size = 'wide'; s.dir = dir; s.actorX0 = x0; s.walk = walk; s.room = room;
    s.lead = Math.round(W * (dir > 0 ? 0.36 : 0.64)); s.minX = lo; s.maxX = hi; s.x0 = clamp(x0 - s.lead, s.minX, s.maxX); s.focusY = 0.55;
    s.place = placeOf(x0);
    return s;
  }

  /** how a span is cut: lengths that are never even, quicker while the episode opens @param {number} a @param {number} b @param {any} r @returns {[number, number][]} */
  function pieces(a, b, r) {
    const dur = b - a, quick = a < (o.opening ?? 0), aim = quick ? OPENING.aim : AIM, still = r && ['hold', 'hand', 'insert', 'rack'].includes(r.type);
    const limit = r?.long ? MAX_SHOT : r ? (still ? STILL_MAX + 0.5 : quick ? 2 * OPENING.aim : LONG_SHOT) : aim * 1.45, n = dur <= limit + 1e-6 ? 1 : Math.max(2, Math.min(Math.round(dur / aim), Math.floor(dur / SHORT)));
    if (n === 1) return [[a, b]];
    const w = Array.from({ length: n }, (_, i) => UNEVEN[(i + cutNo + seed) % UNEVEN.length]); cutNo += n;
    // (no piece under SHORT, none that stands over what a still may: what is too much or too little goes to the others)
    const top = (/** @type {number} */ i) => (still && i === 0 ? STILL_MAX : quick ? 2 * OPENING.aim : LONG_SHOT), sum = w.reduce((x, y) => x + y, 0), len = w.map((v) => (v / sum) * dur);
    for (let k = 0; k < 8; k++) {
      let rest = 0; const free = /** @type {number[]} */ ([]);
      len.forEach((v, i) => { const c = clamp(v, SHORT, top(i)); rest += v - c; len[i] = c; }); if (Math.abs(rest) < 1e-6) break;
      len.forEach((v, i) => { if (rest > 0 ? v < top(i) - 1e-6 : v > SHORT + 1e-6) free.push(i); }); if (!free.length) break;
      for (const i of free) len[i] += rest / free.length;
    }
    const all = len.reduce((x, y) => x + y, 0); let t = a;
    return len.map((v, i) => { const from = t; t = i === n - 1 ? b : t + (v / all) * dur; return [from, t]; });
  }
  let cutNo = 0;
  /** a sign over a head is seen whole: no cut falls into it, as far as the lengths allow @param {[number, number][]} cuts */
  const aside = (cuts) => {
    for (let i = 1; i < cuts.length; i++) for (const q of o.signs ?? []) {
      const c = cuts[i][0], a = q.t0 - 0.6, b = q.t1 + 0.4; if (c <= a || c >= b) continue;
      const to = [a, b].filter((v) => v - cuts[i - 1][0] >= 1.6 && cuts[i][1] - v >= 1.6 && v - cuts[i - 1][0] <= LONG_SHOT && cuts[i][1] - v <= LONG_SHOT).sort((x, y) => Math.abs(x - c) - Math.abs(y - c))[0];
      if (to !== undefined) { cuts[i - 1][1] = to; cuts[i][0] = to; }
    }
    return cuts;
  };
  /** a cut near the moment somebody begins to do something falls on it @param {[number, number][]} cuts */
  const onAct = (cuts) => {
    for (let i = 1; i < cuts.length; i++) {
      const c = cuts[i][0], to = moments.filter((q) => q.kind !== 'enter' && Math.abs(q.t0 - 0.3 - c) < 1.8).map((q) => q.t0 - 0.3).sort((x, y) => Math.abs(x - c) - Math.abs(y - c)).find((v) => v - cuts[i - 1][0] >= SHORT && cuts[i][1] - v >= SHORT && v - cuts[i - 1][0] <= (i === 1 ? STILL_MAX : LONG_SHOT));
      if (to !== undefined) { cuts[i - 1][1] = to; cuts[i][0] = to; }
    }
    return cuts;
  };
  /** who goes out has a picture of his own for it @param {[number, number][]} cuts */
  const wayOut = (cuts) => {
    for (const q of moments) if (q.kind === 'leave') { const c = q.t0 - 1, i = cuts.findIndex(([a, b]) => c >= a + SHORT && q.t0 < b - 1.5); if (i >= 0) cuts.splice(i, 1, [cuts[i][0], c], [c, cuts[i][1]]); }
    return cuts;
  };
  const signIn = (/** @type {number} */ a, /** @type {number} */ b) => (o.signs ?? []).find((q) => q.t0 > a - 0.05 && Math.min(b, q.t1) - q.t0 > 0.6 * (q.t1 - q.t0) && visible(marks[q.who], a, b));
  /** a picture the chapter did not ask for: of what can be seen @param {number} a @param {number} b @param {any} prev @param {any} near @param {any} next @param {string | null} own @param {any} [p] */
  const cover = (a, b, prev, near, next, own, p, not = /** @type {string | null} */ (null), far = 1) => {
    /** @type {any} */ let best = null; blind.clear(); if (not) blind.add(not);
    // (whoever goes out in the next picture is not in this one: two of one figure of the same size are a jolt)
    for (const q of moments) if (q.kind === 'leave' && q.t0 >= b - 2.5 && q.t0 < b + 3 && a < q.t0 - 1) blind.add(q.who);
    for (let k = 0; k < 14; k++) {
      const r = auto(a, b, prev, near, next, own, far); if (p !== undefined) r.p = p;
      const g = choose(a, b, r), on = r.on; if (next && !g.s.bay && on && (next.on ?? next.who) === on && !apart(g.s.size, next.size ?? 'wide')) {
        const z = ['medium', 'close', 'full', 'wide'].find((v) => apart(v, next.size ?? 'wide') && (prev?.on !== on || apart(v, prev.size)) && !(marks[on].bare || marks[on].shadow)), g2 = z ? choose(a, b, { ...r, size: z, type: r.type === 'truck' ? 'drift' : r.type }) : null;
        if (g2?.ok && apart(g2.s.size, next.size ?? 'wide')) { best = { g: g2, r }; break; }
        g.ok = false; g.q -= 1;
      }      // (the picture after this one shows him as large)
      if (!best || g.q > best.g.q || g.ok) best = { g, r }; if (g.ok || !on || blind.has(on)) break; blind.add(on);
    }
    blind.clear(); return put(a, b, best.r, best.g);
  };
  /**
   * The later part of a long row, and a time no row speaks of: what the sentence of that moment names (o.named, from the words of the script), else what the row is about, at another size
   * or side. Nothing of the kind to be seen: false @param {number} a @param {number} b @param {any} r @param {any} prev @param {any} next
   */
  const stays = (a, b, r, prev, next) => {
    const at = (/** @type {any} */ m, t = (a + b) / 2) => placeOf(m.at ? m.at(t).x : m.x), last = [...S].reverse().find((s) => !s.bay), id = r ? r.on ?? r.who : null, home = id && marks[id] && !marks[id].bay ? at(marks[id]) : last ? last.place : null, nextOn = next ? next.on ?? next.who : null;
    const now = (o.named ?? []).filter((/** @type {any} */ q) => q.t > a - 1.2 && q.t < b - 0.8).sort((/** @type {any} */ x, /** @type {any} */ y) => Math.abs(x.t - a - 0.6) - Math.abs(y.t - a - 0.6)).flatMap((/** @type {any} */ q) => q.ids.filter((/** @type {string} */ k) => marks[k] && !marks[k].narrates && !marks[k].shadow && visible(marks[k], a, b) && (marks[k].bay || home === null || at(marks[k]) === home)).map((/** @type {string} */ k) => ({ k, d: marks[k].bay ? 0 : Math.abs((marks[k].at ? marks[k].at(a).x : marks[k].x) - (last ? last.x0 + W / 2 : 0)) })).sort((/** @type {any} */ x, /** @type {any} */ y) => x.d - y.d).slice(0, 1).map((/** @type {any} */ x) => x.k));
    const subjects = [...new Set([...now, ...(id && marks[id] && !r.beat && !marks[id].narrates && !marks[id].shadow && visible(marks[id], a, b) ? [id] : [])])];
    for (const on of subjects) {
      const m = marks[on], same = prev?.on === on; if (m.bay) { if (prev?.bay === m.bay.id) continue; const g = choose(a, b, { type: 'insert', on, p: r?.p, auto: true }); if (g.ok) { put(a, b, g.s.row, g); return true; } continue; }
      const sizes = (m.bare ? ['wide'] : m.person ? ['medium', 'full', 'close', 'wide'] : ['close', 'medium', 'full', 'insert', 'wide']).filter((z) => (!same || apart(z, prev.size)) && !(nextOn === on && !apart(z, next.size ?? 'wide'))).sort((x, y) => (shownAt[`${on}:${x}`] ?? -1) - (shownAt[`${on}:${y}`] ?? -1)); let best = null;
      for (const size of sizes) { const g = choose(a, b, { type: b - a > STILL_MAX ? 'drift' : ['close', 'insert'].includes(size) ? 'hand' : 'hold', on, size, at: ['left3', 'right3', 'center'][(seen[on] ?? 0) % 3], p: r?.p, auto: true }); if (g.s.on !== on || g.lost || (same && !apart(g.s.size, prev.size))) continue; if (g.ok) { best = g; break; } if (!/same/.test(g.why) && g.q > (best?.q ?? 0.3)) best = g; }
      if (best) { put(a, b, best.s.row, best); return true; }
    }
    return false;
  };
  spans.forEach((q, qi) => {
    let { t0 } = q, r = q.r;
    const after = spans[qi + 1]?.r ?? null;
    if (r?.type === 'follow') {
      const prev = S[S.length - 1], id = r.who ?? r.on;
      if (prev?.type === 'follow') {                                                       // two walks run into each other: something between them
        const cutaway = Math.min(6, (q.t1 - t0) / 2); cover(t0, t0 + cutaway, prev, null, null, null); t0 += cutaway;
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
    const cuts = aside(wayOut(onAct(pieces(t0, q.t1, r))));
    cuts.forEach(([a, b], i) => {
      const prev = S[S.length - 1];
      if (r && i === 0) {
        // (who is not there then, what cannot be seen from anywhere, a picture that was on the screen just now: something else of the same place instead)
        const id = r.on ?? r.who, m = id ? marks[id] : null; if (r.part === 'relief' && m && prev?.on === id) { // (not as large as in the picture before)
          const far = (/** @type {any} */ g) => { const p = (prev.ladder?.at(-1) ?? prev).zoom, q = (g.s.ladder?.[0] ?? g.s).zoom; return Math.max(p, q) / Math.min(p, q) >= STEP_UP - 1e-6; }, got = [r.size ?? 'wide', 'wide', 'medium', 'full', 'close'].map((size) => choose(a, b, { ...r, size })).filter(far), g = got.find((v) => v.ok) ?? got.find((v) => !v.lost);
          if (g) { put(a, b, g.s.row ?? r, g); return; }
        }
        if (!m || r.beat || r.keep || r.pov || r.type === 'follow') { put(a, b, r); return; }
        // (what is said next shows the same one, nearly as large, and cannot give way: this picture does)
        if (cuts.length === 1 && spans[qi + 1]?.lock && !m.bay && (after?.on ?? after?.who) === id && !apart(r.size ?? 'wide', after.size ?? 'wide')) {
          for (const size of ['medium', 'close', 'wide']) if (apart(size, after.size ?? 'wide') && !(prev?.on === id && !apart(size, prev.size))) { const g = choose(a, b, { ...r, size }); if (g.ok) { put(a, b, g.s.row ?? r, g); return; } }
          if (Object.keys(marks).some((k) => k !== id && !marks[k].bay && !marks[k].shadow)) { warn(`shot p${r.p} on "${id}": what is said next shows the same: something else is shown`); cover(a, b, prev, prev && !prev.bay ? prev.x0 + W / 2 : null, after, null, r.p, id); return; }
        }
        const got = visible(m, a, b) || m.bay ? choose(a, b, r) : null; if (got && (got.ok || (!got.lost && !/same/.test(got.why)))) { put(a, b, r, got); return; }
        warn(`shot p${r.p} on "${id}": ${got ? got.why : `${id} is not there then`}: something else is shown`); cover(a, b, prev, prev && !prev.bay ? prev.x0 + W / 2 : null, cuts.length === 1 ? after : null, null, r.p, id); return;
      }
      // a long row: what it shows, another way, in turn with what stands round it
      const last = i === cuts.length - 1, own = r && i % 2 === 1 && (r.on ?? r.who) && !marks[r.on ?? r.who].bay ? r.on ?? r.who : null;
      const sign = signIn(a, b), out = moments.find((v) => v.kind === 'leave' && v.t0 < Math.min(b - 1.2, a + 4) && v.t0 > a - 2.5) ?? moments.find((v) => v.kind === 'enter' && v.t0 <= a + 0.05 && v.t1 > a + 1), strays = (/** @type {string} */ who) => { const x = marks[who].at ? [0, 1, 2, 3, 4].map((k) => /** @type {any} */ (marks[who]).at(a + ((b - a) * k) / 4).x) : [0]; return Math.max(...x) - Math.min(...x); }, fixed = sign ? { type: 'hold', on: sign.who, size: strays(sign.who) > 60 && !(prev?.on === sign.who && !apart(prev.size, 'full')) ? 'full' : 'medium', small: true, at: marks[sign.who].x < o.playW / 2 ? 'left3' : 'right3', auto: true } : out && !S.some((v) => v.going && v.on === out.who) ? { type: 'hold', on: out.who, size: 'wide', auto: true } : null;
      const warnOf = (/** @type {string} */ m) => { if (r) warn(`shot p${r.p} on "${r.on ?? r.who}", its later part at ${a.toFixed(1)} s: ${m}`); };
      const held = fixed ? choose(a, b, r ? { ...fixed, p: r.p } : fixed) : null; if (held && (held.ok || sign || !(held.lost || /same framing/.test(held.why)))) put(a, b, held.s.row, held);
      else if (stays(a, b, r, prev, last ? after : null)) return;
      else { if (r && (r.on ?? r.who) && !marks[r.on ?? r.who].bay) warnOf('neither what the row shows nor what is said then can be seen another way: a filler'); const mid = r ? marks[r.on ?? r.who] : null, by = mid && !mid.bay ? (mid.at ? /** @type {any} */ (mid).at((a + b) / 2).x : mid.x) : null;      // (then whoever stands beside it, before anything at the other end of the place)
        cover(a, b, prev, by ?? (prev && !prev.bay ? prev.x0 + W / 2 : null), last ? after : signIn(...cuts[i + 1]) ? { who: signIn(...cuts[i + 1])?.who } : null, own, r?.p, null, by === null ? 1 : 12); }
    });
  });
  // a sign over a head that no picture shows small and whole: later, when one does, or not at all
  const signSeen = (/** @type {any} */ q, /** @type {number} */ t) => {
    const s = S.find((v) => t < v.t1) ?? S[S.length - 1], m = marks[q.who]; if (s.bay || s.black || !m || !visible(m, s.t0, s.t1)) return 0; const z = s.ladder ? s.ladder[Math.min(s.ladder.length - 1, Math.floor(((t - s.t0) / (s.t1 - s.t0)) * s.ladder.length))] : s;
    const cam = s.x0 + (s.move && s.type !== 'vertical' ? s.move.dir * s.move.total * clamp((t - s.t0) / (s.t1 - s.t0), 0, 1) : 0), cw = W / z.zoom, x = ((m.at ? m.at(t).x : m.x) - cam - W / 2) * (m.par ?? 1) + W / 2 - (z.focusX * W - cw / 2); return z.zoom > 1.5 ? -1 : x > 6 && x < cw - 6 ? 1 : 0;
  };
  for (const q of [...more.emotes]) {
    const len = q.t1 - q.t0, good = (/** @type {number} */ t0) => { let n = 0; for (let k = 0; k < 12; k++) { const v = signSeen(q, t0 + ((k + 0.5) / 12) * len); if (v < 0) return false; n += v; } return n >= 9; }; if (good(q.t0)) continue;
    const to = Array.from({ length: 20 }, (_, k) => q.t0 + (k + 1) * 0.25).find((t) => t + len < D && good(t)), cue = more.cues.find((c) => c.kind === 'emote' && c.who === q.who && c.name === q.kind && Math.abs(c.t - q.t0) < 0.05);
    if (to !== undefined) { q.t0 = to; q.t1 = to + len; if (cue) cue.t = to; } else { more.emotes.splice(more.emotes.indexOf(q), 1); if (cue) more.cues.splice(more.cues.indexOf(cue), 1); warn(`"${q.kind}" over ${q.who} at ${q.t0.toFixed(1)} s: no picture shows it: left out`); }
  }
  S[0].t0 = 0; S[0].u0 = 0; S[S.length - 1].t1 = D; S[S.length - 1].u1 = 1;
  // (who tells it is in his own pictures and in no other, and nobody is with him)
  for (const id in marks) if (marks[id].person) for (const s of S) if (marks[id].narrates ? s.beat !== 'narrator' || s.on !== id : s.beat === 'narrator') more.gates.push({ id, t0: s.t0, t1: s.t1 });
  // (the shadow is there in wide pictures only: nearer, and the camera had met him)
  for (const id in marks) if (marks[id].shadow) for (const s of S) if (!s.bay && s.on !== id && Math.max(s.zoom ?? 1, ...(s.ladder ?? []).map((/** @type {any} */ q) => q.zoom)) >= SIZES.medium) more.gates.push({ id, t0: s.t0, t1: s.t1 });
  return Object.assign(S, more, { cold });
}

/**
 * What is wrong with a list of compiled shots, in words. Empty: nothing. @param {any[]} shots @param {number} duration
 * @param {{ W?: number, H?: number, minShots?: number }} [o] @returns {{ errors: string[], notes: string[] }}
 */
export function auditShots(shots, duration, o = {}) {
  const W = o.W ?? 480, H = o.H ?? 270, errors = /** @type {string[]} */ ([]), notes = /** @type {string[]} */ ([]);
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
    if (move && s.type !== 'reveal' && s.type !== 'whip') {
      const ends = (Math.ceil(move.total / move.k) * move.hold) / FPS;
      if (len - ends > 4) errors.push(say(s, i, `the move is over ${(len - ends).toFixed(1)} s before the shot`));
    }
    if (s.v === 2 && !s.beat && !s.row?.keep) { const k = shots.findIndex((q, j) => j < i && !q.beat && !q.row?.keep && t1(q) > t0(s) - SAME_AFTER && t1(q) <= t0(s) + 1e-3 && sameFraming(q, s, W, H)); if (k >= 0) (o.minShots && duration >= SAME_AFTER ? errors : notes).push(say(s, i, `the framing of shot ${k + 1} again after ${(t0(s) - t1(shots[k])).toFixed(0)} s: another side or size`)); }
    if (!prev || s.v !== 2) return;
    if (prev.type === 'follow' && s.type === 'follow') errors.push(say(s, i, 'a follow beside a follow'));
    if (s.black || prev.black) return;
    { const a = (prev.ladder?.at(-1) ?? prev).zoom, b = (s.ladder?.[0] ?? s).zoom; if (s.on && prev.on === s.on && Math.max(a, b) / Math.min(a, b) < STEP_UP - 1e-6 && !s.row?.keep && s.type !== 'follow' && s.type !== 'whip' && prev.type !== 'follow') errors.push(say(s, i, `the same mark at nearly the same size as the shot before (${a}, ${b})`)); }
    const end = prev.x0 + (prev.move && prev.type !== 'vertical' ? prev.move.dir * prev.move.total : 0), jump = Math.abs(end - s.x0);
    const za = prev.ladder?.at(-1) ?? prev, zb = s.ladder?.[0] ?? s;
    if (prev.type !== 'follow' && s.type !== 'follow' && s.type !== 'whip' && !s.row?.keep && za.zoom === zb.zoom && jump > 0 && Math.abs(end + za.focusX * W - s.x0 - zb.focusX * W) < 40 && Math.abs(za.focusY - zb.focusY) < 0.1) errors.push(say(s, i, 'the picture jumps by less than 40 px: a jolt, not a cut'));
  });
  if (o.minShots && shots.length < o.minShots) errors.push(`${shots.length} shots, a chapter of ${Math.round(duration)} s wants ${o.minShots} or more`);
  return { errors, notes };
}
