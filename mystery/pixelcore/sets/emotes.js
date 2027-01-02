// @ts-check
// Signs over heads, drawn dot by dot. Our own glyphs. Rules and numbers: qa/study/VISUAL.md B1 to B12.
//
//   EMOTES[kind] = { dur, balloon, free?, sound?, draw(r, o) }
//     dur      seconds it stays when nobody says otherwise (B4)
//     balloon  paper with a tail over the head: only in small full-figure views (B8), one on screen at a time (B7)
//     free     the body goes on moving under it. All others: the body stands frozen for the whole sign and for REST frames after it (B5)
//   o = { x, y     the middle of the lower edge of the sign: body.joint('emote'), 2 to 3 px over hair, hat and raised hands
//         t, dur   seconds since it came, seconds it stays · s: whole px a dot (1 for somebody of 62 px, 2 from 93 on)
//         dir, size   where the person looks, and how tall they are · head: { x, y }, the middle of the head · view: [x0, y0, x1, y1] what the picture shows, world px
//         z, seed · items, mood: of `picture` }
//
// It is there in one frame, whole, and gone in one frame: no spring, no slide, no fade (B3). What lives is inside: a thin glyph for three frames, then the
// bold one; an outline that changes between two drawings every four frames. Paper, ink and one outline (B2): no lamp and no haze touches it.

import { materialId } from '../engine/pixelcore.js';
import { FPS, frameOf } from './film.js';
import { PAPER, RAIN, RED } from './palette.js';

export const INK = 0x05070b, SHEET = PAPER[4], WORN = PAPER[3];
/** colours that the palette of a chapter with signs has to hold to the step */
export const EMOTE_RAMPS = Object.freeze([[INK, PAPER[2], WORN, SHEET], [RAIN[1], RAIN[2], RAIN[3]], [RED[0], RED[1], RED[2]]]);
/** frames between the end of a sign and the one act that follows it (B5: 2 to 6) */
export const REST = 3;

/** a drawing made of rows: each letter a colour of `ink`, anything else is empty. Runs of a colour are one rect @param {any} b @param {readonly string[]} rows @param {number} x @param {number} y @param {number} s @param {Record<string, number>} ink @param {boolean} [flip] */
function stamp(b, rows, x, y, s, ink, flip = false) {
  for (let v = 0; v < rows.length; v++) {
    const q = rows[v], n = q.length;
    for (let u = 0; u < n;) {
      const c = q[u]; let e = u + 1; while (e < n && q[e] === c) e++;
      if (ink[c] !== undefined) b.rect(x + (flip ? n - e : u) * s, y + v * s, (e - u) * s, s, ink[c]);
      u = e;
    }
  }
}
/** the tone as it is painted: no lamp, no haze, no glow round it, and no rim on its edge; a picture that is turned down leaves it alone */
const flat = (/** @type {any} */ r, /** @type {number} */ z) => r.batch.style({ z, occ: 0, emis: 0, shade: 'flat', outline: null, mat: materialId({ unlit: true }) });

/**
 * A balloon of w x h dots with a tail of 3 under its middle, the outline drawn twice (`boil` 0 or 1). The tail points at the head, bent to where it looks.
 * @returns {[number, number]} the first dot of the field inside
 */
function balloon(/** @type {any} */ b, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ s, /** @type {number} */ boil, /** @type {number} */ dir, spiky = false, paper = SHEET, low = WORN) {
  const X = x - (w >> 1) * s, Y = y - (h + 3) * s, R = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ n, /** @type {number} */ m, /** @type {number} */ c) => b.rect(X + u * s, Y + v * s, n * s, m * s, c), c = w >> 1;
  R(1, 0, w - 2, h, INK); R(0, 1, w, h - 2, INK);
  if (boil) { R(0, 2, 1, h - 4, INK); R(2, -1, 3, 1, INK); R(w - 1, h - 3, 1, 2, INK); } else R(w - 5, -1, 3, 1, INK);        // (a hand that drew it twice)
  R(2, 1, w - 4, h - 2, paper); R(1, 2, w - 2, h - 4, paper); R(2, h - 2, w - 4, 1, low);
  if (spiky) for (const [u, v, n, m] of [[-1, 2, 1, 2], [-2, 3, 1, 1], [w, 2, 1, 2], [w + 1, 3, 1, 1], [-1, h - 4, 1, 2], [w, h - 4, 1, 2], [2, -2, 2, 2], [w - 4, -2, 2, 2], [c, -1, 2, 1]]) R(u, v, n, m, INK);
  const d = dir < 0 ? -1 : 1;
  R(c - 2, h - 1, 5, 1, INK); R(c - 1, h - 1, 3, 1, paper);
  R(c - 2, h, 4, 1, INK); R(c - 1, h, 2, 1, paper);
  R(c - (d > 0 ? 1 : 2), h + 1, 3, 1, INK); R(c - (d > 0 ? 0 : 1), h + 1, 1, 1, paper);
  R(c - (d > 0 ? 0 : 1), h + 2, 1, 1, INK);
  return [X + s, Y + s];
}

const G = Object.freeze({
  bangThin: ['.#.', '.#.', '.#.', '.#.', '.#.', '...', '.#.'],
  bang: ['###', '###', '###', '.##', '.#.', '...', '###', '.##'],
  two: ['##', '##', '##', '##', '##', '..', '##', '##'],
  askThin: ['.##..', '#..#.', '...#.', '..#..', '..#..', '.....', '..#..'],
  ask: ['.###.', '##.##', '...##', '..##.', '..##.', '.....', '..##.', '..##.'],
  brows: ['##.....##', '.###.###.', '...#.#...', '.........', '.#######.', '.#.#.#.#.', '.#######.'],
  z: ['####', '..#.', '.#..', '####'],
  drop: ['..i..', '.ili.', '.ili.', 'ilwmi', 'iwmmi', '.iii.'],
  wave: ['.w', 'w.', 'w.', '.w', '.w', 'w.', 'w.'],
});
/** puffs of breath, near the mouth and then further off */
const PUFF = Object.freeze([['.ww', 'wwm', '.m.'], ['.www.', 'wwwwm', 'wwwmm', '.mm..'], ['..www...', '.wwwwwm.', 'wwwwwwmm', '.wwmmmm.', '..mm....'], ['.ww...m.', 'wwm..mm.', '.m..wwm.', '.....m..']]);
/** three lines off a thing that is struck, two drawings */
const LINES = Object.freeze([['p....p....p', 'pp...p...pp', '.pp..p..pp.', '..p..p..p..'], ['..p..p..p..', '.pp..p..pp.', 'pp...p...pp', '...........']]);

/** Small pictures for a plan or a rule, 12 x 12, shown twice as large. Shapes only. */
export const PICTURES = Object.freeze({
  eye: ['............', '............', '...######...', '.##......##.', '##...##...##', '#...####...#', '#...####...#', '##...##...##', '.##......##.', '...######...', '............', '............'],
  noeye: ['..........##', '.........##.', '...#######..', '.##....####.', '##...###..##', '#...####...#', '#..####....#', '##.###....##', '.###.....##.', '.#########..', '##..........', '#...........'],
  door: ['.##########.', '.#........#.', '.#.##..##.#.', '.#.##..##.#.', '.#.##..##.#.', '.#........#.', '.#......#.#.', '.#.##..##.#.', '.#.##..##.#.', '.#.##..##.#.', '.#........#.', '############'],
  hand: ['.....#......', '...#.#.#....', '...#.#.#.#..', '...#.#.#.#..', '...#######..', '.#.#######..', '.#########..', '..########..', '...#######..', '....#####...', '....#####...', '....#####...'],
  hush: ['............', '.....##.....', '.....##.....', '.....##.....', '.##..##..##.', '##########.#', '#...#..#...#', '.##########.', '.....##.....', '.....##.....', '.....##.....', '............'],
  lamp: ['.....##.....', '....#..#....', '...######...', '..########..', '..#......#..', '..#..##..#..', '..#.####.#..', '..#.####.#..', '..#..##..#..', '..########..', '...######...', '............'],
  stairs: ['.........###', '.........###', '.........###', '......######', '......######', '......######', '...#########', '...#########', '...#########', '############', '############', '############'],
  person: ['....####....', '....####....', '....####....', '.....##.....', '..########..', '..########..', '..#.####.#..', '..#.####.#..', '....####....', '....#..#....', '....#..#....', '...##..##...'],
  clock: ['...######...', '..#......#..', '.#...##...#.', '#....##....#', '#....##....#', '#....##....#', '#....####..#', '#.....###..#', '#..........#', '.#........#.', '..#......#..', '...######...'],
  nine: ['...######...', '..########..', '..##....##..', '..##....##..', '..##....##..', '..########..', '...#######..', '........##..', '........##..', '..##....##..', '..########..', '...######...'],
  no: ['##........##', '###......###', '.###....###.', '..###..###..', '...######...', '....####....', '....####....', '...######...', '..###..###..', '.###....###.', '###......###', '##........##'],
});

const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => Math.max(a, Math.min(Math.max(a, b), v));
/** keeps a balloon of w x h dots inside the picture @param {any} o @param {number} w @param {number} h @returns {[number, number]} */
const inside = (o, w, h) => (o.view ? [Math.round(clamp(o.x, o.view[0] + (w / 2 + 2) * o.s, o.view[2] - (w / 2 + 2) * o.s)), Math.round(clamp(o.y, o.view[1] + (h + 5) * o.s, o.view[3] - 2))] : [Math.round(o.x), Math.round(o.y)]);
const boil = (/** @type {number} */ f) => (f >> 2) & 1;

/** a balloon with one glyph: thin for three frames, then bold @param {readonly string[]} thin @param {readonly string[]} bold @param {number} dur @param {any} [q] */
const sign = (thin, bold, dur, q = {}) => ({ dur, balloon: true, ...q, draw(/** @type {any} */ r, /** @type {any} */ o) {
  const f = frameOf(o.t), w = q.w ?? 11, h = 11, [x, y] = inside(o, w, h), b = flat(r, o.z), at = balloon(b, x, y, w, h, o.s, boil(f), o.dir, q.spiky), g = f < 3 ? thin : bold;
  stamp(b, g, at[0] + Math.ceil((w - 2 - g[0].length) / 2) * o.s, at[1] + Math.floor((h - 2 - g.length + 1) / 2) * o.s, o.s, { '#': INK });
} });
const pair = (/** @type {readonly string[]} */ a, /** @type {readonly string[]} */ b) => Array.from({ length: Math.max(a.length, b.length) }, (_, i) => `${a[i] ?? '.'.repeat(a[0].length)}.${b[i] ?? '.'.repeat(b[0].length)}`);

/** @type {Record<string, any>} */
export const EMOTES = {
  '!': sign(G.bangThin, G.bang, 30 / FPS, { sound: 'notice' }),
  '?': sign(G.askThin, G.ask, 30 / FPS, { sound: 'ask' }),
  '!?': sign(pair(G.bangThin, G.askThin), pair(G.two, G.ask), 30 / FPS, { w: 15, sound: 'notice' }),
  '!!': sign(pair(G.bangThin, G.bangThin), pair(G.two, G.two), 24 / FPS, { w: 13, sound: 'notice' }),
  anger: sign(G.brows, G.brows, 24 / FPS, { w: 13, spiky: true }),
  /** dots one by one, one every six frames: then it stands, heavy */
  '...': { dur: 40 / FPS, balloon: true, draw(/** @type {any} */ r, /** @type {any} */ o) {
    const f = frameOf(o.t), w = 14, h = 9, [x, y] = inside(o, w, h), b = flat(r, o.z), at = balloon(b, x, y, w, h, o.s, boil(f), o.dir);
    for (let i = 0; i < 3 && f >= i * 6; i++) b.rect(at[0] + (1 + i * 4) * o.s, at[1] + 3 * o.s, 2 * o.s, 2 * o.s, INK);
  } },
  /** two drops run down beside the brow, on the side away from what is looked at; light relief only (B9) */
  sweat: { dur: 32 / FPS, balloon: false, draw(/** @type {any} */ r, /** @type {any} */ o) {
    const f = frameOf(o.t), b = flat(r, o.z), d = o.dir < 0 ? 1 : -1, ink = { i: INK, l: RAIN[3], w: RAIN[3], m: RAIN[2] }, x = Math.round(o.head.x + d * (0.1 * o.size + 1)) - 2 * o.s, y = Math.round(o.head.y - 0.08 * o.size) - 2 * o.s;
    stamp(b, G.drop, x, y + Math.min(3, (f % 16) >> 2) * o.s, o.s, ink); if (f >= 8) stamp(b, G.drop.slice(1), x + d * 5 * o.s, y + (-4 + Math.min(3, ((f - 8) % 16) >> 2)) * o.s, o.s, ink);
  } },
  /** marks at both shoulders, one px aside every second frame: bursts of 12 frames, 20 of rest (B12) */
  shiver: { dur: 44 / FPS, balloon: false, free: true, draw(/** @type {any} */ r, /** @type {any} */ o) {
    const f = frameOf(o.t) % 32; if (f >= 12) return;
    const b = flat(r, o.z), on = (f >> 1) & 1, y = Math.round(o.head.y + 0.1 * o.size), a = Math.round(0.19 * o.size);
    for (const d of [-1, 1]) for (const [far, len] of [[a, 7], [a + 4 * o.s, 5]]) { const x = Math.round(o.head.x) + d * far + (on ? o.s : 0) - o.s, rows = G.wave.slice(0, len); stamp(b, rows, x + o.s, y + (7 - len) * o.s, o.s, { w: INK }); stamp(b, rows, x, y + (7 - len) * o.s, o.s, { w: RAIN[3] }); }
  } },
  /** a breath in cold air: three puffs that leave the mouth and thin out */
  breath: { dur: 30 / FPS, balloon: false, free: true, draw(/** @type {any} */ r, /** @type {any} */ o) {
    const f = frameOf(o.t) % 30, k = f < 5 ? 0 : f < 12 ? 1 : f < 21 ? 2 : 3, g = PUFF[k], d = o.dir < 0 ? -1 : 1, x = Math.round(o.head.x + d * (0.1 * o.size + 1 + k * 2 * o.s)), w = g[0].length * o.s;
    stamp(flat(r, o.z), g, d > 0 ? x : x - w, Math.round(o.head.y + 0.04 * o.size) - k * o.s, o.s, { w: RAIN[2], m: RAIN[1] }, d < 0);
  } },
  /** asleep: letters come one by one, each further off */
  zzz: { dur: 72 / FPS, balloon: false, free: true, draw(/** @type {any} */ r, /** @type {any} */ o) {
    const f = frameOf(o.t) % 48, b = flat(r, o.z), d = o.dir < 0 ? -1 : 1;
    for (let i = 0; i < 3 && f >= i * 12; i++) { const x = Math.round(o.x + d * (2 + i * 6) * o.s), y = Math.round(o.y - (4 + i * 6) * o.s); b.rect(x - o.s, y - o.s, 6 * o.s, 6 * o.s, INK); stamp(b, G.z, x, y, o.s, { '#': i === 2 ? SHEET : WORN }); }
  } },
  /** somebody or something is struck: three lines, two drawings, gone */
  struck: { dur: 8 / FPS, balloon: false, draw(/** @type {any} */ r, /** @type {any} */ o) {
    const f = frameOf(o.t), g = LINES[(f >> 2) & 1], b = flat(r, o.z), x = Math.round(o.x) - 5 * o.s, y = Math.round(o.y) - 3 * o.s;
    stamp(b, g, x + o.s, y + o.s, o.s, { p: INK }); stamp(b, g, x, y, o.s, { p: SHEET });
  } },
  /** A rule or a plan without words: a box of 150 x 56 px with two or three small pictures, one every 1.6 s (B11). { kind: 'picture', items: ['eye', 'no', 'door'], mood: 'plan' | 'danger' } */
  picture: { dur: 5, balloon: true, free: true, draw(/** @type {any} */ r, /** @type {any} */ o) {
    const items = (o.items ?? ['eye', 'door']).slice(0, 3), W = 150, H = 56, v = o.view ?? [o.x - 240, 0, o.x + 240, 270], f = frameOf(o.t), red = o.mood === 'danger', paper = red ? RED[0] : SHEET, ink = red ? SHEET : INK;
    const x = Math.round(clamp(o.x + (o.dir < 0 ? 24 : -24), v[0] + W / 2 + 4, v[2] - W / 2 - 4)), y = Math.round(clamp(o.y - 8, v[1] + H + 5, v[3])), X = x - W / 2, Y = y - H, b = flat(r, o.z);
    b.rect(X + 2, Y, W - 4, H, INK); b.rect(X, Y + 2, W, H - 4, INK); b.rect(X + 1, Y + 1, W - 2, H - 2, INK);
    b.rect(X + 3, Y + 2, W - 6, H - 4, paper); b.rect(X + 2, Y + 3, W - 4, H - 6, paper); b.rect(X + 3, Y + H - 4, W - 6, 2, red ? RED[1] : WORN);
    // two steps of smaller boxes down to the head: it is thought, not said
    for (const [k, n] of [[3, 5], [9, 3]]) { const px = Math.round(clamp(o.x, X + 8, X + W - 8)) - (n >> 1); b.rect(px - 1, y + k - 2, n + 2, n + 2, INK); b.rect(px, y + k - 1, n, n, paper); }
    const room = W / items.length;
    items.forEach((/** @type {string} */ name, /** @type {number} */ i) => {
      const g = /** @type {any} */ (PICTURES)[name]; if (!g) throw new Error(`emote picture: no item "${name}" (have: ${Object.keys(PICTURES).join(' ')})`);
      if (f >= 3 + Math.round(i * 1.6 * FPS)) stamp(b, g, Math.round(X + room * (i + 0.5)) - 12, Y + 15, 2, { '#': name === 'no' ? (red ? RED[2] : RED[1]) : ink });
    });
  } },
};
