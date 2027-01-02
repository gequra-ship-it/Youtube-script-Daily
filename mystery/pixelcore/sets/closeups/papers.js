// @ts-check
// MACRO CLOSE-UPS: PAPERS. What a film cuts to when somebody reads, writes, stamps, strikes out or holds up a piece of paper.
//
//   inserts: [{ id: 'will', kind: 'letter', lines: ['Do not open', 'the third drawer.'], at: 12.5, role: 'archivist' }]
//
// EVERY KIND TAKES
//   at      when its change begins: a paragraph, 12 or 12.4. Left out: a second after the cut, and again in every shot of it
//   done    true: shown changed from the start · dur: seconds the change takes · delay: seconds after the cut (without `at`)
//   role    whose hand it is (people.js ROLES: skin, sleeve, shirt) · seed
//   Every text is an option. TYPE and HAND have A-Z a-z 0-9 and . , ' " ! ? - : ; / ( ) & # $ % + = *
//
// KINDS (left: what it shows · its own options beside those above; every one has defaults)
//   letter_written    lines kept ink tool size lead stains      a pen writes the last lines under those that are `kept`
//   report_stamped    org sub title lines('#' = blacked out) more stamp ink     a rubber stamp comes down
//   ledger_struck     title rows[[date, entry, sum]] strike ink        an entry is struck out twice
//   map_marked        places[[name, u, v]] sheet mark[u, v] ring cross note    a ring, a cross, a few words
//   typewriter_line   kept line speed maker     letter by letter, type bars and all
//   photo_held        scene people caption thumb[x, y]      the thumb slides off a face
//   photo_changes     scene people date | gone: n           'corridor': somebody comes nearer · 'house': a face in a window · gone: one of them is missing
//   newspaper_ringed  paper head[] date caption scene ring[u, v, ru, rv]    halftone picture, a red pencil round one of them
//   badge_turns       org name job no level face{} back[]   on its cord; turns and shows what is written behind
//   telegram_pasted   org time from cls lines[]             strips laid down and smoothed one by one
//   calendar_torn     month day week next{} note shop trade     a leaf comes off and falls
//   notebook_pencil   lines kept draws('door' | 'eye' | 'stairs')
//   child_drawing     title family tall tallAt              the crayon fills in the one who is too tall
//   door_sign         front[] back[] hours[]                turned by a finger, rain behind the glass
//   chalkboard_line   lines kept rubbed[]                   what was wiped away is still there
//   ticket_clipped    line from to no cls price date over holder     the clip bites it, station lights go by
//   book_underlined   head lines[] mark no exclaim          a line underlined, the page's corner lifts
//   envelope_opened   to[] inside[] post worth stock        the letter is drawn out
//   punch_card        text speed form maker                 read a column at a time (the real code of holes)
//   xray_box          part('chest' | 'skull' | 'hand') odd('key' | 'hand' | 'none') name date ring passes     the tube catches
//   wanted_poster     head sub name reward lines[] face{} over     rain, a loose corner, a word in red paint
//   evidence_tag      head no item place back[]             turns on its string before the sealed bag
//   darkroom_print    scene people extra face{}             the picture comes up in the bath
//   checklist_ticked  title sub items[] open query          all ticked but one
//   plan_room         name sub rooms[[label, u, v, w, h]] room[] note     a room that is not on the plan
//   face: { hair: 'short' | 'long' | 'bun' | 'bald', hat, glasses, beard, old, tie, blank, eyes: 'none' } · scene: 'house' | 'class' | 'pier' | 'corridor' | 'portrait'
//
// HOW ONE IS MADE (film inserts: the thing off the middle, one lamp, the far half of the table out of focus)
//   Cel        a 480x270 picture of its own: soft ones (what is out of focus: blurred, then broken into coarse clusters), one sharp one
//   plane()    where a sheet lies: px of the sheet to px of the picture, turned and leaning, and back
//   sheet()    the paper: fibre, darker edges, folds that catch the lamp, tide lines, foxing, torn or curled corners, its shadow
//   type(), hand(), big()    letters: a typewriter with faults of its own, handwriting as strokes in writing order, engine letters for print
//   sculpt()   hands, pens and other round things out of capsules, in the ramps people wear; drawn live, in whole px, 12 poses a second

import { createLetters, font as FONTS, hash2, materialId, rampFrom, valueNoise } from '../../engine/pixelcore.js';
import { zToByte } from '../../engine/gfx/depth.js';
import { PAPER, SLATE } from '../palette.js';
import { roleOf } from '../people.js';

const W = 480, H = 270;
const { FONT_UI, FONT_TINY, FONT_BOLD } = /** @type {any} */ (FONTS);
const clamp = (/** @type {number} */ v, a = 0, b = 1) => (v < a ? a : v > b ? b : v);
const lerp = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ k) => a + (b - a) * k;
const ease = (/** @type {number} */ k) => { const c = clamp(k); return c * c * (3 - 2 * c); };
const mixHex = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ k) => {
  const f = (/** @type {number} */ s) => Math.round(lerp((a >> s) & 255, (b >> s) & 255, k)); return (f(16) << 16) | (f(8) << 8) | f(0);
};
const dark = (/** @type {number} */ c, /** @type {number} */ k) => mixHex(c, 0x07090d, k);
/** the clock of hands: 12 poses a second */
const held = (/** @type {number} */ t, n = 12) => Math.floor(t * n + 1e-4) / n;

// ---- stuffs ---------------------------------------------------------------------------------------------------------------
/** colour → the ramp it is a step of: light moves a px along its own stuff @type {Map<number, number[]>} */
const STUFF = new Map();
const stuff = (/** @type {number[]} */ r) => { for (const c of r) if (!STUFF.has(c)) STUFF.set(c, r); return r; };
const P9 = (/** @type {number[]} */ r) => stuff(rampFrom(r, 9)), P6 = (/** @type {number[]} */ r) => stuff(rampFrom(r, 6));
/** papers, dark to light; 6 is a clean sheet */
const STOCK = {
  cream: P9(PAPER),
  white: P9([0x3c3a36, 0x6e6a60, 0xa8a294, 0xd2ccba, 0xe8e2d0]),
  yellow: P9([0x3c301a, 0x705a30, 0xa88a4c, 0xcfb272, 0xe8d29a]),
  manila: P9([0x34281a, 0x644c30, 0x997850, 0xc2a070, 0xdcc096]),
  grey: P9([0x302f2d, 0x5a5853, 0x8b877d, 0xb3ada0, 0xcec8b8]),
  pink: P9([0x3c2a28, 0x6e504c, 0xa47c74, 0xcaa498, 0xe2c6b8]),
  blue: P9([0x0c1a30, 0x16304e, 0x24486e, 0x3a648c, 0x5c86a8]),
  buff: P9([0x38301f, 0x6a5d40, 0xa2916a, 0xc8b78e, 0xe0d2ae]),
};
const INK = { black: 0x1c1b20, blue: 0x22325c, red: 0x8e2a24, pencil: 0x4e4d50, sepia: 0x4a2f20, green: 0x24483a, purple: 0x46305c, white: 0xd8d6cc };
const inkOf = (/** @type {any} */ c, /** @type {any} */ d = 'black') => (typeof (c ?? d) === 'number' ? c ?? d : /** @type {any} */ (INK)[c ?? d] ?? INK.black);

// ---- a picture of its own ----------------------------------------------------------------------------------------------------
class Cel {
  constructor(w = W, h = H) {
    this.w = w; this.h = h; const n = w * h; this.c = new Int32Array(n).fill(-1);
    this.nx = new Int8Array(n); this.ny = new Int8Array(n); this.z = new Uint8Array(n).fill(zToByte(0.46)); this.e = new Uint8Array(n);
    this.zb = zToByte(0.46); this.em = 0;
    /** px that are drawing, not grain: the bake's clean-up leaves them alone */ this.hold = new Uint8Array(n);
  }
  mark(/** @type {number} */ x, /** @type {number} */ y) { x = Math.round(x); y = Math.round(y); if (x < 1 || y < 1 || x >= this.w - 1 || y >= this.h - 1) return; const i = y * this.w + x; this.hold[i] = this.hold[i - 1] = this.hold[i + 1] = this.hold[i - this.w] = this.hold[i + this.w] = 1; }
  depth(/** @type {number} */ z) { this.zb = zToByte(z); return this; }
  glow(/** @type {number} */ e) { this.em = e; return this; }
  put(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c, nx = 0, ny = 0) {
    x = Math.round(x); y = Math.round(y); if (x < 0 || y < 0 || x >= this.w || y >= this.h) return;
    const i = y * this.w + x; this.c[i] = c; this.nx[i] = Math.round(clamp(nx, -1, 1) * 127); this.ny[i] = Math.round(clamp(ny, -1, 1) * 127); this.z[i] = this.zb; this.e[i] = this.em;
  }
  /** recolour what is there @param {number} x @param {number} y @param {number} c */
  tint(x, y, c) { x = Math.round(x); y = Math.round(y); if (x < 0 || y < 0 || x >= this.w || y >= this.h) return; const i = y * this.w + x; if (this.c[i] >= 0) this.c[i] = c; }
  at(/** @type {number} */ x, /** @type {number} */ y) { x = Math.round(x); y = Math.round(y); return x < 0 || y < 0 || x >= this.w || y >= this.h ? -1 : this.c[y * this.w + x]; }
  shade(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ k) { const c = this.at(x, y); if (c >= 0) this.tint(x, y, dark(c, k)); }
  rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c, nx = 0, ny = 0) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.put(x + i, y + j, c, nx, ny); return this; }
  /** every px of a box: fn(x, y) → colour or -1 @param {number} x0 @param {number} y0 @param {number} w @param {number} h @param {(x: number, y: number) => number | [number, number, number]} fn */
  each(x0, y0, w, h, fn) { for (let y = Math.max(0, Math.round(y0)); y < Math.min(this.h, y0 + h); y++) for (let x = Math.max(0, Math.round(x0)); x < Math.min(this.w, x0 + w); x++) { const q = fn(x, y); if (typeof q === 'number') { if (q >= 0) this.put(x, y, q); } else this.put(x, y, q[0], q[1], q[2]); } return this; }
  ellipse(/** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ rx, /** @type {number} */ ry, /** @type {number | ((u: number, v: number) => number)} */ c) {
    return this.each(Math.floor(cx - rx), Math.floor(cy - ry), Math.ceil(rx * 2) + 2, Math.ceil(ry * 2) + 2, (x, y) => { const u = (x + 0.5 - cx) / rx, v = (y + 0.5 - cy) / ry; return u * u + v * v <= 1 ? (typeof c === 'number' ? c : c(u, v)) : -1; });
  }
  poly(/** @type {number[][]} */ p, /** @type {number | ((x: number, y: number) => number)} */ c, nx = 0, ny = 0) {
    const ys = p.map((q) => q[1]), y0 = Math.floor(Math.min(...ys)), y1 = Math.ceil(Math.max(...ys));
    for (let y = y0; y <= y1; y++) {
      const xs = []; for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length], m = y + 0.5; if ((a[1] <= m) !== (b[1] <= m)) xs.push(a[0] + ((m - a[1]) / (b[1] - a[1])) * (b[0] - a[0])); }
      xs.sort((a, b) => a - b);
      for (let i = 0; i + 1 < xs.length; i += 2) for (let x = Math.round(xs[i]); x < Math.round(xs[i + 1]); x++) { const q = typeof c === 'number' ? c : c(x, y); if (q >= 0) this.put(x, y, q, nx, ny); }
    }
    return this;
  }
  line(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ c, w = 1) {
    const n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))), steep = Math.abs(y1 - y0) > Math.abs(x1 - x0);
    for (let i = 0; i <= n; i++) { const x = Math.round(lerp(x0, x1, i / n)), y = Math.round(lerp(y0, y1, i / n)); for (let k = 0; k < w; k++) this.put(steep ? x + k : x, steep ? y : y + k, c); }
    return this;
  }
  /**
   * Out of focus: blurred by r px (a number, or by the row), then broken into clusters of 2 or 3 px with few tones: never a smooth ramp.
   * @param {number | ((y: number) => number)} r
   */
  soften(r) {
    const W = this.w, H = this.h, n = W * H, R = typeof r === 'number' ? () => r : r;
    let src = new Float32Array(n * 4);
    for (let i = 0; i < n; i++) if (this.c[i] >= 0) { const c = this.c[i]; src[i * 4] = ((c >> 16) & 255) ** 2; src[i * 4 + 1] = ((c >> 8) & 255) ** 2; src[i * 4 + 2] = (c & 255) ** 2; src[i * 4 + 3] = 1; }
    for (let pass = 0; pass < 2; pass++) for (const across of [true, false]) {
      const out = new Float32Array(n * 4), N = across ? W : H, M = across ? H : W;
      const sum = new Float64Array((N + 1) * 4);
      for (let m = 0; m < M; m++) {
        for (let k = 0; k < N; k++) { const i = (across ? m * W + k : k * W + m) * 4; for (let q = 0; q < 4; q++) sum[(k + 1) * 4 + q] = sum[k * 4 + q] + src[i + q]; }
        for (let k = 0; k < N; k++) {
          const q = Math.round(R(across ? m : k)), a = Math.max(0, k - q), b = Math.min(N, k + q + 1), i = (across ? m * W + k : k * W + m) * 4;
          for (let h = 0; h < 4; h++) out[i + h] = (sum[b * 4 + h] - sum[a * 4 + h]) / (b - a);
        }
      }
      src = out;
    }
    const c2 = new Int32Array(n).fill(-1), e2 = this.e.slice();
    for (let y = 0; y < H; y++) {
      const rr = R(y), b = rr >= 6 ? 3 : rr >= 2 ? 2 : 1;
      if (rr < 0.5) { for (let x = 0; x < W; x++) c2[y * W + x] = this.c[y * W + x]; continue; }
      for (let x = 0; x < W; x++) {
        const bx = x - (x % b), by = y - (y % b), i = (by * W + bx) * 4, a = src[i + 3], chk = ((bx / b + by / b) & 1) * 0.3 - 0.15;
        if (a < 0.5 + chk * (rr > 4 ? 0.3 : 1)) continue;
        const l = [Math.sqrt(src[i] / a), Math.sqrt(src[i + 1] / a), Math.sqrt(src[i + 2] / a)], lum = 0.3 * l[0] + 0.59 * l[1] + 0.11 * l[2] + 1, step = 9, to = Math.max(2, Math.round(lum / step + chk * 0.5) * step), k = to / lum;
        c2[y * W + x] = (Math.min(255, Math.round(l[0] * k)) << 16) | (Math.min(255, Math.round(l[1] * k)) << 8) | Math.min(255, Math.round(l[2] * k));
      }
    }
    this.c = c2; this.e = e2; for (let y = 0; y < H; y++) if (R(y) >= 0.5) { this.nx.fill(0, y * W, (y + 1) * W); this.ny.fill(0, y * W, (y + 1) * W); }
    return this;
  }
  /** into the play layer, at the bay, in the light of its lamp @param {any} pb @param {number} ox @param {((x: number, y: number) => void) | undefined} [keep] @param {Lamp | null} [lamp] */
  lay(pb, ox, keep, lamp = null) {
    const a = pb.albedo, u = pb.aux, m = lamp ? pb.needMat?.() ?? pb.mat : pb.mat, id = lamp && m ? ownMat() : 0;
    for (let y = 0; y < Math.min(H, pb.h); y++) for (let x = 0; x < W; x++) {
      const i = y * W + x, X = ox + x; let c = this.c[i]; if (c < 0 || X < 0 || X >= pb.w) continue;
      const j = (y * pb.w + X) * 4, e = this.e[i]; if (lamp && !e) c = lamp.tone(c, lamp.level(x, y, this.nx[i] / 127, this.ny[i] / 127));
      a[j] = (c >> 16) & 255; a[j + 1] = (c >> 8) & 255; a[j + 2] = c & 255; a[j + 3] = lamp && !e ? 1 : 0;
      u[j] = this.z[i]; u[j + 1] = lamp ? Math.max(e, EMI) : e; u[j + 2] = 128 + this.nx[i]; u[j + 3] = 128 + this.ny[i];
      if (m) { m[j >> 1] = id; m[(j >> 1) + 1] = lamp ? 255 : 0; }
      if (pb.relief) pb.relief[j >> 2] = 0;
      if (keep && this.hold[i]) keep(X, y);
    }
  }
}

// ---- the lamp of a bay ----------------------------------------------------------------------------------------------------------
// The light is painted, not added by the renderer: lamps of two hues over one pale sheet end in camouflage after the palette snap (pink, green and
// ochre patches). Here a px stays in its own ramp: the lamp takes it from a cool shade to a warm tone in few flat levels, in one soft pool from one side.
// The px then shows as painted (emission EMI, a material no other lamp reaches), so the exposure of a shot still dims it like the rest of the picture.
const EMI = 102;
let OWN = -1; const ownMat = () => (OWN < 0 ? (OWN = materialId({ rim: false, cast: false, shafts: false, lamps: 0, key: 0, receive: 0 })) : OWN);
/** what full light and shade do to a colour @type {Record<string, number[][]>} */
const HUES = { lamp: [[1.02, 0.95, 0.8], [0.33, 0.32, 0.4]], brass: [[1.02, 0.93, 0.74], [0.34, 0.31, 0.37]], fire: [[1.04, 0.87, 0.66], [0.34, 0.28, 0.34]], head: [[0.98, 0.95, 0.86], [0.29, 0.33, 0.41]], fluor: [[0.9, 0.97, 0.93], [0.27, 0.34, 0.4]], day: [[0.92, 0.96, 0.97], [0.3, 0.36, 0.44]], cold: [[0.78, 0.9, 1.02], [0.24, 0.31, 0.42]], tab: [[0.72, 0.92, 1], [0.22, 0.31, 0.4]], red: [[1.06, 0.4, 0.34], [0.34, 0.1, 0.12]] };
const BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
/** @typedef {{ side: number, level: (x: number, y: number, nx?: number, ny?: number) => number, tone: (c: number, l: number) => number }} Lamp */
const lumaOf = (/** @type {number} */ c) => 0.3 * (c >> 16) + 0.59 * ((c >> 8) & 255) + 0.11 * (c & 255);
/** the ramp a mixed colour belongs to, if one is near: a stain or a fold keeps to its sheet @type {Map<number, number[] | null>} */
const NEAR = new Map();
function nearStuff(/** @type {number} */ c) {
  const own = STUFF.get(c); if (own) return own; let R = NEAR.get(c); if (R !== undefined) return R; R = null; let best = 300;
  for (const [h, r] of STUFF) { const a = (h >> 16) - (c >> 16), b = ((h >> 8) & 255) - ((c >> 8) & 255), d = (h & 255) - (c & 255), q = a * a + b * b + d * d; if (q < best) { best = q; R = r; } }
  NEAR.set(c, R); return R;
}
/** the colour a ramp has at a brightness @param {number[]} R @param {number} y */
function atLuma(R, y) { let i = 0; while (i < R.length - 2 && lumaOf(R[i + 1]) < y) i++; const a = lumaOf(R[i]), b = lumaOf(R[i + 1]); return mixHex(R[i], R[i + 1], clamp((y - a) / Math.max(1, b - a))); }
/** @param {any} o a bay's record: its kind says where the lamp is (lamp: x, y, radius, k, color, low) @returns {Lamp} */
function lampOf(o) {
  const q = CLOSEUPS[o.kind].lamp(o), [hi, lo] = HUES[q.color] ?? HUES.lamp, R = q.radius ?? 330, low = q.low ?? 0, s = seedOf(o), dx = q.x - 240 < 0 ? -1 : 1, memo = new Map(), yl = 0.3 * lo[0] + 0.59 * lo[1] + 0.11 * lo[2], yh = 0.3 * hi[0] + 0.59 * hi[1] + 0.11 * hi[2];
  return {
    side: dx,
    // 0..1 in tenths: a pool longer than wide, its border uneven, a px of dither where two levels meet; what faces the lamp is a level up
    level(x, y, nx = 0, ny = 0) {
      const u = (x - q.x) / R, v = (y - q.y) / (R * 0.86), d = Math.hypot(u, v) + 0.07 * (valueNoise(x / 70, y / 50, s + 77) - 0.5), k = clamp((d - 0.3) / 0.95), f = nx * dx - ny * 0.8;
      return clamp(Math.floor((1 - (1 - low) * 0.86 * k * k * (3 - 2 * k) + 0.55 * f) * 10 + 0.5 + (BAYER[(y & 3) * 4 + (x & 3)] / 15 - 0.5) * 0.3) / 10);
    },
    tone(c, l) {
      const key = c * 16 + Math.round(l * 10); let t = memo.get(key);
      if (t === undefined) {
        // how bright: in steps of 6 of 255. What hue: that which its own ramp has at this brightness, a little to the lamp's side in the light, to the shade's in the dark.
        // So a sheet has some twenty tones in all however it came by them, and the 250 colours of a chapter hold them
        const y0 = lumaOf(c), y1 = y0 * lerp(0.34, 0.9, l), st = y1 > 84 ? 9 : 6, Y = Math.max(4, Math.round(y1 / st) * st), R = nearStuff(c), b = R ? atLuma(R, Y) : c, yb = Math.max(1, lumaOf(b)), k = clamp(Y / 165);
        t = 0; for (let i = 0; i < 3; i++) t = (t << 8) | Math.round(clamp((((b >> (16 - i * 8)) & 255) / yb) * Y * lerp(lo[i] / yl, hi[i] / yh, k), 3, 232)); memo.set(key, t);
      }
      return t;
    },
  };
}
/** The batch of a frame in the bay's light. Style with `at`: each mark takes the light of the place it lies at (ink, what is stuck on); without: one light all over (what moves). `emis`: as it burns. */
class Lit {
  /** @param {any} b @param {number} ox @param {Lamp} lamp */
  constructor(b, ox, lamp) { this.b = b; this.ox = ox; this.lamp = lamp; this.s = /** @type {any} */ ({}); }
  style(/** @type {any} */ s) { this.s = s; this.b.style({ z: s.z, occ: s.occ ?? 0, emis: s.emis ? s.emis : EMI, noGI: !s.emis, mat: ownMat() }); return this; }
  rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c) { const s = this.s; this.b.rect(x, y, w, h, s.emis ? c : this.lamp.tone(c, s.at ? this.lamp.level(x - this.ox + (w >> 1), y) : s.l ?? 0.9)); return this; }
}
/** @type {Map<string, Lamp>} */
const LAMPS = new Map();
const lit = (/** @type {any} */ r, /** @type {any} */ o) => { const k = keyOf(o) + (o.light ?? ''); let l = LAMPS.get(k); if (!l) LAMPS.set(k, l = lampOf(o)); return new Lit(r.batch, o.x, l); };

// ---- a sheet in space ----------------------------------------------------------------------------------------------------------
/**
 * @typedef {{ x: number, y: number, w: number, h: number, slope: number, lean: number, sy: number, at: (u: number, v: number) => [number, number], uv: (x: number, y: number) => [number, number], box: number[] }} Plane
 * Where a sheet lies. x, y its upper left corner; slope: rows a line falls per px to the right; lean: px the sheet runs to the left per
 * row down (< 0 right); sy: how much the view squeezes its height.
 * @param {{ x: number, y: number, w: number, h: number, slope?: number, lean?: number, sy?: number }} o @returns {Plane}
 */
function plane({ x, y, w, h, slope = 0, lean = 0, sy = 1 }) {
  const at = (/** @type {number} */ u, /** @type {number} */ v) => /** @type {[number, number]} */ ([x + u - v * lean, y + u * slope + v * sy]);
  const d = sy + slope * lean;
  const uv = (/** @type {number} */ X, /** @type {number} */ Y) => { const a = X - x, b = Y - y, v = (b - a * slope) / d; return /** @type {[number, number]} */ ([a + v * lean, v]); };
  const c = [at(0, 0), at(w, 0), at(w, h), at(0, h)], xs = c.map((q) => q[0]), ys = c.map((q) => q[1]);
  return { x, y, w, h, slope, lean, sy, at, uv, box: [Math.floor(Math.min(...xs)) - 3, Math.floor(Math.min(...ys)) - 3, Math.ceil(Math.max(...xs)) + 4, Math.ceil(Math.max(...ys)) + 4] };
}

/** soft shadow on what is there already: `inside(x, y)` the thing, dx dy how far it is thrown @param {Cel} C @param {number[]} box @param {(x: number, y: number) => boolean} inside @param {number} dx @param {number} dy @param {number} [k] */
function shadow(C, box, inside, dx, dy, k = 0.5) {
  const m = Math.max(Math.abs(dx), Math.abs(dy)) + 3;
  for (let y = Math.max(0, box[1] - m); y < Math.min(H, box[3] + m); y++) for (let x = Math.max(0, box[0] - m); x < Math.min(W, box[2] + m); x++) {
    if (inside(x, y)) continue;
    let n = 0; for (let i = 1; i <= 4; i++) if (inside(x - Math.round((dx * i) / 4), y - Math.round((dy * i) / 4))) n = Math.max(n, 5 - i);
    if (n) C.shade(x, y, k * (n >= 3 ? 1 : n === 2 ? 0.75 : 0.45));
  }
}

/**
 * The paper itself.
 * @param {Cel} C @param {Plane} P
 * @param {{ ramp?: number[], base?: number, seed?: number, folds?: { u?: number[], v?: number[] }, stains?: number[][], fox?: number, tone?: number, torn?: string, rough?: number,
 *   cut?: number, round?: number, shadow?: number[] | null, shape?: (u: number, v: number) => boolean, wear?: number, bow?: number, lit?: (u: number, v: number) => number }} [o]
 *   base 0..8 · tone: how far the edges have gone brown · torn: sides 'tblr' · cut: px of a cut corner (upper left) · stains [u, v, r] · bow: the sheet swells
 */
function sheet(C, P, o = {}) {
  const ramp = o.ramp ?? STOCK.cream, base = o.base ?? 6, s = o.seed ?? 1, { w, h } = P, torn = o.torn ?? '', fu = o.folds?.u ?? [], fv = o.folds?.v ?? [];
  const bite = (/** @type {number} */ a, /** @type {number} */ k, /** @type {string} */ side) => (torn.includes(side) ? 2 + 5 * valueNoise(a / 9, k, s) + 3 * valueNoise(a / 2.6, k + 9, s) : (o.rough ?? 0.8) * valueNoise(a / 5, k, s) * (hash2(Math.floor(a / 7), k, s) > 0.86 ? 2.4 : 1));
  const inside = (/** @type {number} */ x, /** @type {number} */ y) => {
    const [u, v] = P.uv(x, y); if (u < bite(v, 1, 'l') || v < bite(u, 2, 't') || u > w - bite(v, 3, 'r') || v > h - bite(u, 4, 'b')) return false;
    if (o.cut && u + v < o.cut) return false;
    if (o.round) { const r = o.round, a = Math.max(r - u, u - w + r, 0), b = Math.max(r - v, v - h + r, 0); if (a * a + b * b > r * r) return false; }
    return !o.shape || o.shape(u, v);
  };
  if (o.shadow !== null) { const q = o.shadow ?? [5, 6, 0.55]; shadow(C, P.box, inside, -SIDE * q[0], q[1], q[2] ?? 0.55); }
  const spots = Array.from({ length: o.fox ?? 0 }, (_, i) => [hash2(i, 1, s) * w, Math.pow(hash2(i, 2, s), 1.6) * h, 0.8 + 2.4 * hash2(i, 3, s) ** 3]);
  for (let y = Math.max(0, P.box[1]); y < Math.min(H, P.box[3]); y++) for (let x = Math.max(0, P.box[0]); x < Math.min(W, P.box[2]); x++) {
    if (!inside(x, y)) continue;
    const [u, v] = P.uv(x, y), e = Math.min(u, v, w - u, h - v);
    let l = base + (o.lit?.(u, v) ?? 0), nx = 0, ny = 0;
    // (age comes from the edge, in tongues, not in a frame)
    const age = (o.tone ?? 1) * clamp(1 - (e - 10 * valueNoise(u / 31, v / 31, s + 3)) / 20); l -= age * 1.7;
    const fib = valueNoise(u / 7, v / 1.5, s + 7); if (fib > 0.93) l += 0.55; else if (fib < 0.05) l -= 0.55;
    for (const [su, sv, sr] of o.stains ?? []) {
      const d = Math.hypot(u - su, (v - sv) * 1.1) + 7 * (valueNoise(u / 15, v / 15, s + 11) - 0.5) + 3 * (valueNoise(u / 5, v / 5, s + 12) - 0.5);
      if (d < sr) l -= d > sr - 1.8 ? 1.5 : d > sr - 5 ? 0.8 : 0.45;
    }
    for (const [su, sv, sr] of spots) { const d = Math.hypot(u - su, v - sv); if (d < sr) l -= 1.6; else if (d < sr + 1.2) l -= 0.7; }
    // folds: each field of the sheet faces its own way; the ridge is rubbed bare
    let worn = 0;
    fv.forEach((f, i) => { const d = v - f - 1.6 * (valueNoise(u / 40, i, s) - 0.5); ny += (i % 2 ? -1 : 1) * (d < 0 ? 0.16 : -0.2) * clamp(1 - Math.abs(d) / 46); if (Math.abs(d) < 0.6) worn = hash2(Math.floor(u / 3), i, s) > 0.35 ? 1.3 : 0; else if (d > 0 && d < 1.7) l -= 1.2; });
    fu.forEach((f, i) => { const d = u - f - 1.6 * (valueNoise(v / 40, i + 7, s) - 0.5); nx += (i % 2 ? -1 : 1) * (d < 0 ? 0.16 : -0.2) * clamp(1 - Math.abs(d) / 46); if (Math.abs(d) < 0.6) worn = hash2(Math.floor(v / 3), i + 7, s) > 0.35 ? 1.3 : 0; else if (d > 0 && d < 1.7) l -= 1.2; });
    l += worn;
    if (o.bow) { ny += o.bow * (v / h - 0.45) * 0.7; nx += o.bow * (u / w - 0.5) * 0.5; }
    if ((o.wear ?? 0.5) > hash2(Math.floor(u / 9), Math.floor(v / 9), s + 21) * 9) { const q = valueNoise(u / 3, v / 3, s + 22); if (q > 0.72) l -= 0.9; }
    if (!inside(x, y + 1) || !inside(x - SIDE, y)) l -= 2; else if (!inside(x, y - 1) || !inside(x + SIDE, y)) l += 1.1;
    C.put(x, y, ramp[clamp(Math.round(l), 0, ramp.length - 1)], nx, ny);
  }
  return inside;
}

// ---- letters: a typewriter --------------------------------------------------------------------------------------------------------
/** 6 px wide, capitals 8 high, two rows below the line. Every row written by hand. */
const TYPE_ART = /** @type {Record<string, string>} */ ({
  A: '..##../..##../.#..#./.#..#./.####./#....#/#....#/##..##', B: '#####./.#...#/.#...#/.####./.#...#/.#...#/.#...#/#####.', C: '.###.#/#...##/#....#/#...../#...../#....#/#...##/.###..',
  D: '####../.#..#./.#...#/.#...#/.#...#/.#...#/.#..#./####..', E: '######/.#...#/.#.#../.###../.#.#../.#.../.#...#/######', F: '######/.#...#/.#.#../.###../.#.#../.#..../.#..../###...',
  G: '.###.#/#...##/#...../#...../#..###/#....#/#...##/.###.#', H: '##..##/#....#/#....#/######/#....#/#....#/#....#/##..##', I: '.####./..##../..##../..##../..##../..##../..##../.####.',
  J: '..####/....#./....#./....#./#...#./#...#./#...#./.###..', K: '##..##/.#..#./.#.#../.##.../.#.#../.#..#./.#..#./##..##', L: '###.../.#..../.#..../.#..../.#..../.#...#/.#...#/######',
  M: '#....#/##..##/##..##/#.##.#/#.##.#/#....#/#....#/##..##', N: '##..##/.#...#/.##..#/.#.#.#/.#.#.#/.#..##/.#...#/###..#', O: '.####./#....#/#....#/#....#/#....#/#....#/#....#/.####.',
  P: '#####./.#...#/.#...#/.#...#/.####./.#..../.#..../###...', Q: '.####./#....#/#....#/#....#/#....#/#.##.#/#...#./.###.#', R: '#####./.#...#/.#...#/.####./.#.#../.#..#./.#..#./###.##',
  S: '.###.#/#...##/#...../.###../....#./.....#/##...#/#.###.', T: '######/#.##.#/..##../..##../..##../..##../..##../.####.', U: '##..##/#....#/#....#/#....#/#....#/#....#/#....#/.####.',
  V: '##..##/#....#/#....#/.#..#./.#..#./.#..#./..##../..##..', W: '##..##/#....#/#....#/#.##.#/#.##.#/##..##/##..##/#....#', X: '##..##/#....#/.#..#./..##../..##../.#..#./#....#/##..##',
  Y: '##..##/#....#/.#..#./..##../..##../..##../..##../.####.', Z: '######/#...#./...#../..#.../..#.../.#..../#....#/######',
  a: '../../.###../....#./.####./#...#./#...#./.###.#', b: '##..../.#..../.####./.#...#/.#...#/.#...#/.#...#/#.###.', c: '../../.###.#/#...##/#...../#...../#....#/.####.',
  d: '...##./....#./.####./#...#./#...#./#...#./#...#./.###.#', e: '../../.####./#....#/######/#...../#....#/.####.', f: '..###./.#...#/.#..../####../.#..../.#..../.#..../####..',
  g: '../../.###.#/#...#./#...#./#...#./.####./....#./#...#./.###..', h: '##..../.#..../.#.##./.##..#/.#...#/.#...#/.#...#/##..##', i: '..#.../....../.##.../..#.../..#.../..#.../..#.../#####.',
  j: '....#./....../..###./....#./....#./....#./....#./....#./#...#./.###..', k: '##..../.#..../.#.##./.#.#../.##.../.#.#../.#..#./##..##', l: '.##.../..#.../..#.../..#.../..#.../..#.../..#.../#####.',
  m: '../../#####./#.#.##/#.#..#/#.#..#/#.#..#/#.#..#', n: '../../#.###./##...#/.#...#/.#...#/.#...#/##..##', o: '../../.####./#....#/#....#/#....#/#....#/.####.',
  p: '../../##.##./.##..#/.#...#/.#...#/.##..#/.#.##./.#..../.#..../###...', q: '../../.##.##/#..##./#...#./#...#./#..##./.##.#./....#./....#./...###', r: '../../##.##./.##..#/.#..../.#..../.#..../####..',
  s: '../../.###.#/#...##/.##.../...##./##...#/#.###.', t: '../.#..../####../.#..../.#..../.#..../.#..#./..##..', u: '../../##..##/.#...#/.#...#/.#...#/.#..##/..##.#',
  v: '../../##..##/#....#/.#..#./.#..#./..##../..##..', w: '../../##..##/#....#/#.##.#/#.##.#/##..##/.#..#.', x: '../../##..##/.#..#./..##../..##../.#..#./##..##',
  y: '../../##..##/#....#/.#..#./.#..#./..##../..#.../.#..../##....', z: '../../######/#...#./..##../.#..../#....#/######',
  0: '..##../.#..#./#....#/#....#/#....#/#....#/.#..#./..##..', 1: '..#.../.##.../#.#.../..#.../..#.../..#.../..#.../#####.', 2: '.####./#....#/#....#/....#./..##../.#..../#....#/######',
  3: '######/#...#./...#../..###./.....#/.....#/#....#/.####.', 4: '...##./..#.#./.#..#./#...#./######/....#./....#./...###', 5: '######/#...../#.###./##...#/.....#/.....#/#....#/.####.',
  6: '..###./.#..../#...../#.###./##...#/#....#/#....#/.####.', 7: '######/#....#/....#./....#./...#../...#../..#.../..#...', 8: '.####./#....#/#....#/.####./#....#/#....#/#....#/.####.',
  9: '.####./#....#/#....#/#...##/.###.#/.....#/....#./.###..', '.': '///////../..##../..##..', ',': '/////../..##../..##../...#../..#...', "'": '..##../..##../..#...', '"': '.#..#./.#..#./.#..#.',
  '!': '..##../..##../..##../..##../..#.../....../..##../..##..', '?': '.####./#....#/#....#/....#./...#../....../..##../..##..', '-': '////.####.', ':': '//..##../..##../....../....../..##../..##..',
  ';': '//..##../..##../....../....../..##../..##../...#../..#...', '/': '.....#/....#./....#./...#../..#.../.#..../.#..../#.....', '(': '...##./..#.../.#..../.#..../.#..../.#..../..#.../...##.', ')': '.##.../...#../....#./....#./....#./....#./...#../.##...',
  '&': '..##../.#..#./.#..#./..##../.#.#.#/#...#./#...#./.###.#', '#': '.#..#./.#..#./######/.#..#./.#..#./######/.#..#./.#..#.', $: '..##../.#####/#.##../.####./..##.#/#####./..##../......', '%': '##...#/##..#./...#../...#../..#.../..#.../.#..##/#...##',
  '+': '//..##../..##../######/..##../..##..', '=': '///######/....../######', '*': '.#..#./..##../######/..##../.#..#.', _: '////////######', X_: '######/######/######/######/######/######/######/######',
});
TYPE_ART['.'] = '....../....../....../....../....../....../..##../..##..'; TYPE_ART[','] = '....../....../....../....../....../....../..##../..##../...#../..#...';
/** @typedef {{ w: number, h: number, px: number[][], adv: number }} Glyph */
const TYPE = /** @type {Map<string, Glyph>} */ (new Map());
for (const [k, art] of Object.entries(TYPE_ART)) { const px = /** @type {number[][]} */ ([]); art.split('/').forEach((row, j) => { for (let i = 0; i < row.length; i++) if (row[i] === '#') px.push([i, j]); }); TYPE.set(k === 'X_' ? '\u2588' : k, { w: 6, h: 10, px, adv: 7 }); }
/** the same letters set as print: each as wide as it is */
const PRINT = /** @type {Map<string, Glyph>} */ (new Map());
for (const [k, g] of TYPE) { const xs = g.px.map((q) => q[0]), a = xs.length ? Math.min(...xs) : 0, b = xs.length ? Math.max(...xs) : 2; PRINT.set(k, { ...g, w: b - a + 1, px: g.px.map(([x, y]) => [x - a, y]), adv: b - a + 2 }); }

/** a font of the engine as glyphs @param {any} f @returns {(ch: string) => Glyph} */
const engineFace = (f) => { const memo = new Map(); return (ch) => { let g = memo.get(ch); if (!g) { const q = f.glyphs.get(ch.charCodeAt(0)) ?? f.missing, px = []; if (q.bits && ch !== ' ') for (let j = 0; j < q.h; j++) for (let i = 0; i < q.w; i++) if (q.bits[j * q.w + i]) px.push([i, j + (q.yo ?? 0)]); g = { w: q.w, h: q.h, px, adv: ch === ' ' ? f.space : q.adv + (f.gap ?? f.scale ?? 1) }; memo.set(ch, g); } return g; }; };
const FACES = { type: (/** @type {string} */ ch) => TYPE.get(ch) ?? (ch === ' ' ? { w: 6, h: 0, px: [], adv: 7 } : TYPE.get('?')), print: (/** @type {string} */ ch) => PRINT.get(ch) ?? (ch === ' ' ? { w: 3, h: 0, px: [], adv: 4 } : PRINT.get('?')), ui: engineFace(FONT_UI), tiny: engineFace(FONT_TINY), bold: engineFace(FONT_BOLD) };
/** @typedef {keyof typeof FACES} Face */
const widthOf = (/** @type {string} */ s, /** @type {Face} */ face = 'type', track = 0) => { let w = 0; for (const ch of s) w += /** @type {Glyph} */ (FACES[face](ch)).adv + track; return w; };

/**
 * One line of printed letters on a sheet: [x, y, strength 0..1, letter number] of every px. Letters stay whole; the line follows the sheet.
 * @param {Plane} P @param {string} text @param {number} u @param {number} v top of the capitals @param {{ face?: Face, track?: number, align?: 'left' | 'center' | 'right', worn?: number, seed?: number, machine?: boolean, double?: boolean }} [o]
 *   machine: a typewriter's faults: each sign has its own place beside the line and its own pressure
 */
function setLine(P, text, u, v, o = {}) {
  const face = o.face ?? 'type', s = o.seed ?? 5, tr = o.track ?? 0, out = /** @type {number[][]} */ ([]), total = widthOf(text, face, tr);
  let x = u - (o.align === 'center' ? total / 2 : o.align === 'right' ? total : 0), n = 0;
  for (const ch of text) {
    const g = /** @type {Glyph} */ (FACES[face](ch)), c = ch.charCodeAt(0), off = o.machine ? (hash2(c, 1, s) > 0.86 ? 1 : hash2(c, 1, s) < 0.1 ? -1 : 0) : 0, hit = o.machine ? 0.72 + 0.28 * hash2(c, 2, s) + 0.2 * (hash2(n, 3, s) - 0.5) : 1;
    const [bx, by] = P.at(x, v), X = Math.round(bx), Y = Math.round(by) + off;
    for (const [i, j] of g.px) {
      const wear = valueNoise((x + i) / 2.3, (v + j) / 2.3, s + 31);
      if (wear < (o.worn ?? 0) * 0.5) continue;
      out.push([X + i - Math.round(j * P.lean), Y + j, clamp(hit - (wear < (o.worn ?? 0) * 0.8 ? 0.35 : 0)), n]);
      if (o.double && i + 1 <= g.w) out.push([X + i + 1 - Math.round(j * P.lean), Y + j, 0.5, n]);
    }
    x += g.adv + tr; n++;
  }
  return out;
}
/** ink px onto a cel: the paper shows through a weak stroke @param {Cel} C @param {number[][]} px @param {number} ink */
function press(C, px, ink) { for (const [x, y, k] of px) { const c = C.at(x, y); if (c >= 0) { C.tint(x, y, mixHex(c, ink, k > 0.8 ? 1 : k > 0.55 ? 0.88 : k > 0.35 ? 0.62 : 0.34)); C.mark(x, y); } } }
/** set lines one under the other @param {Cel} C @param {Plane} P @param {string[]} lines @param {number} u @param {number} v @param {any} [o] */
function print(C, P, lines, u, v, o = {}) { lines.forEach((l, i) => press(C, setLine(P, l, u, v + i * (o.lead ?? 13), { ...o, seed: (o.seed ?? 5) + (o.machine ? 0 : i) }), inkOf(o.ink))); }
/** words that are only seen, never read: columns of print too small for the eye @param {Cel} C @param {Plane} P @param {number} u @param {number} v @param {number} w @param {number} n rows @param {any} [o] */
function greek(C, P, u, v, w, n, o = {}) {
  const s = o.seed ?? 3, lead = o.lead ?? 4, ink = inkOf(o.ink);
  for (let r = 0; r < n; r++) { let x = r % (o.para ?? 7) === 0 ? 5 : 0; const end = (r + 1) % (o.para ?? 7) === 0 ? w * (0.3 + 0.5 * hash2(r, 9, s)) : w - 1; while (x < end) { const len = 2 + Math.floor(hash2(x, r, s) * 7); for (let i = 0; i < len && x + i < end; i++) { const [X, Y] = P.at(u + x + i, v + r * lead), c = C.at(X, Y), up = hash2(x + i, r, s + 1); if (c >= 0) { C.tint(X, Y, mixHex(c, ink, o.k ?? 0.6)); if (up > 0.45) { const d = C.at(X, Y - 1); C.tint(X, Y - 1, mixHex(d, ink, (o.k ?? 0.6) * (up > 0.75 ? 0.8 : 0.45))); } } } x += len + 2; } }
}
const DOLLAR = { $: { w: 0.72, s: 2, d: ['M .97 .26 -100 .5 h .5 .1 v 0 .32 a .5 .5 24 * 1 v 1 .68 h .5 .9 a .03 .74 -80 .5', 't M .5 0 L .5 1'] } };
/** large print from the engine's letters, on the sheet @param {Plane} P @param {string} text @param {number} u @param {number} v @param {number} h @param {any} [o] style, align, worn, seed, track, fit @returns {number[][]} */
function big(P, text, u, v, h, o = {}) {
  const make = (/** @type {number} */ q, /** @type {any} */ more) => createLetters(text, { h: q, style: o.style ?? 'block', track: o.track ?? 0, ...(text.includes('$') ? { forms: DOLLAR } : {}), ...more }).shape;
  let S = make(h, {}); if (o.fit && o.grow && S.w < o.fit) S = make(Math.min(o.grow, Math.floor((h * o.fit) / S.w)), {}); if (o.fit && S.w > o.fit) S = make(Math.max(7, Math.floor((h * o.fit) / S.w)), {}); if (o.fit && S.w > o.fit) S = make(h, { fit: o.fit });
  const out = /** @type {number[][]} */ ([]), s = o.seed ?? 7, u0 = u - (o.align === 'center' ? S.w / 2 : o.align === 'right' ? S.w : 0);
  for (let j = 0; j < S.h; j++) for (let i = 0; i < S.w; i++) {
    if (!S.m[j * S.w + i]) continue;
    const wear = valueNoise(i / 4.5, j / 4.5, s) * 0.65 + valueNoise(i / 1.6, j / 1.6, s + 1) * 0.35; if (wear < (o.worn ?? 0)) continue;
    const [X, Y] = P.at(u0 + i, v); out.push([Math.round(X - j * P.lean), Math.round(Y) + j, wear < (o.worn ?? 0) + 0.1 ? 0.5 : 1, 0]);
  }
  return out;
}

// ---- letters: a hand ----------------------------------------------------------------------------------------------------------------
/** Strokes in writing order on a grid: y 0 the top of a capital, 4 the small letters' top, 8 the line, 12 the lowest. '~' a curve through its points. */
const PEN = /** @type {Record<string, string>} */ ({
  a: '~4 4.6 2 4 .4 5.6 .6 7.4 2 8 3.6 7 4 4.6 4 7.2 5.2 8', b: '.6 0 .6 7.6;~.6 5.4 2.4 4 4 5.4 3.6 7.4 2 8 .6 7', c: '~3.8 4.8 2.2 4 .5 5.6 .8 7.4 2.3 8 4 7.2', d: '~4 4.8 2 4 .4 5.8 .8 7.6 2.2 8 4 6.6;~4.4 0 4.1 4.8 4 7.2 5 8',
  e: '~.6 6.2 3.8 5.6 3 4.1 1.6 4.2 .5 6 1 7.7 2.5 8 4.2 7.1', f: '~4.2 .8 3 0 2 1.4 1.8 5 1.6 9 1 11;.2 4.4 3.6 4.2', g: '~4 4.8 2 4 .5 5.6 1 7.4 2.4 7.6 4 6;~4.2 4.4 4 8 3.4 11 1.8 12 .4 11', h: '.8 0 .6 8;~.6 6 2.4 4.2 3.8 5 3.8 7.4 4.8 8',
  i: '~1 4.2 .9 7.2 2 8;1.3 1.8 1.4 2.3', j: '~2 4.2 2 9.6 1 11.8 -.4 11;2.2 1.8 2.3 2.3', k: '.8 0 .6 8;3.8 4.2 .8 6.2;1.6 5.8 3.8 8', l: '~1.2 0 .9 7 2 8', m: '.6 4.2 .5 8;~.6 5.6 2 4.1 2.9 5 2.8 8;~2.9 5.6 4.4 4.1 5.3 5 5.3 7.4 6.3 8',
  n: '.6 4.2 .5 8;~.6 5.8 2.4 4.1 3.7 5 3.7 7.4 4.7 8', o: '~2.4 4 .6 5.4 .8 7.5 2.2 8 3.9 6.6 3.5 4.6 2.2 4', p: '.8 4.2 .4 12;~.7 5.6 2.4 4 4 5.4 3.6 7.3 2 8 .7 7', q: '~4 4.8 2 4 .5 5.8 1.2 7.8 2.6 7.6 4 6;4.2 4.2 3.9 12', r: '.7 4.2 .6 8;~.7 5.8 2 4.3 3.4 4.4',
  s: '~3.6 4.8 2.2 4 .8 4.8 1.6 5.8 3.2 6.6 3.2 7.6 1.8 8.1 .4 7.4', t: '~1.8 1.4 1.5 7 2.6 8 3.6 7.6;.3 4 3.5 3.8', u: '~.7 4.2 .6 7 1.8 8 3.8 6.6;~4 4.2 3.9 7.2 4.9 8', v: '.4 4.2 2 8 4 4', w: '.4 4.2 1.4 8 2.9 5 4 8 5.8 4', x: '.5 4.2 3.8 8;3.8 4.2 .4 8',
  y: '~.6 4.2 1.2 7 2.6 7.4 4 5.6;~4.2 4.2 3.4 9.6 1.8 12 .2 11.4', z: '.6 4.4 3.8 4.2 .5 7.9 4 7.7',
  A: '0 8 2.8 0 5.2 8;1.2 5.4 4.4 5.2', B: '.6 .2 .6 8;~.4 .4 3.2 .2 3.6 2.6 .8 3.8;~.8 3.8 4.2 4.6 4 7.4 .4 8', C: '~4.8 1.4 3 0 .6 2.6 .6 6 2.6 8 5 6.8', D: '.8 .2 .6 8;~.2 .3 3.6 .8 5 4 3.4 7.4 .4 8', E: '4.4 .3 .8 .3 .6 7.8 4.6 7.7;.7 3.8 3.6 3.7',
  F: '4.6 .3 .8 .3 .6 8;.7 3.9 3.6 3.8', G: '~4.8 1.4 3 0 .6 2.6 .7 6.4 3 8 4.8 6.4;4.8 7.6 4.8 4.6 3 4.6', H: '.7 .2 .5 8;4.6 0 4.4 8;.6 4.1 4.5 3.9', I: '1.6 .2 1.4 8;.2 .3 3 .2;.1 8 2.8 7.9', J: '~3.6 .2 3.5 6 2.2 8 .3 6.8;1.8 .3 5 .2', K: '.8 .2 .6 8;4.6 .2 .8 4.6;1.8 3.8 4.8 8', L: '.9 .2 .6 7.8 4.6 7.7',
  M: '.3 8 1 .2 3.1 5.4 5.4 .2 5.9 8', N: '.5 8 .8 .3 4.5 7.8 4.8 .1', O: '~2.9 0 .6 2 .7 6.4 2.8 8 5 6 4.9 1.8 2.6 0', P: '.9 .3 .6 8;~.3 .5 3.6 .3 4.4 2.4 3 4.2 .8 4.4', Q: '~2.9 0 .6 2 .7 6.4 2.8 8 5 6 4.9 1.8 2.6 0;3 5.8 5.6 8.8', R: '.9 .3 .6 8;~.3 .5 3.6 .3 4.4 2.4 3 4.2 .8 4.4;2.2 4.4 4.9 8',
  S: '~4.4 1.3 2.6 0 .8 1.4 1.8 3.4 4 4.8 3.9 7.2 2 8 .3 6.8', T: '2.7 .4 2.5 8;0 .5 5.4 .3', U: '~.6 .2 .6 6 2.4 8 4.6 6.2 4.8 .1', V: '.2 .2 2.5 8 5 .1', W: '.2 .2 1.6 8 3.4 2.4 5 8 7 .1', X: '.4 .2 4.8 8;4.8 .1 .2 8', Y: '.3 .2 2.5 4;5 .1 2.5 4.2 2.3 8', Z: '.5 .4 4.7 .3 .3 7.8 4.9 7.6',
  0: '~2.3 0 .6 2.4 .6 5.8 2.2 8 4 5.6 3.9 2 2.3 0', 1: '.4 1.8 2 0 1.8 8', 2: '~.5 1.8 2.2 0 4 1.6 3 4.2 .3 7.8;.3 7.8 4.4 7.7', 3: '~.6 .9 2.4 0 3.8 1.5 1.8 3.7;~1.8 3.7 4 5.6 2.6 7.9 .3 7.2', 4: '3.3 0 .2 5.6 4.6 5.4;3.2 2.4 3.1 8', 5: '4 .2 1 .3 .7 3.6;~.7 3.6 2.8 3.2 4.1 5.4 2.6 7.9 .4 7.3',
  6: '~3.6 .2 1.4 2.8 .6 6 2.2 8 4 6.2 2.6 4.2 .8 5.4', 7: '.4 .4 4.3 .2 1.6 8', 8: '~3.8 1.2 2 0 .9 1.6 3.7 5.2 3.4 7.6 1.6 7.9 .5 6 3.6 2.4 3.8 1.2', 9: '~3.9 1.8 2.2 .1 .6 2 2 4.2 3.8 2.4 4 1.4 3.7 5 2.6 8',
  '.': '.5 7.7 1 8', ',': '1 7.5 .3 9.3', "'": '1 0 .7 2', '"': '.6 0 .4 2;2 0 1.8 2', '!': '1.2 0 1 5.6;1 7.6 1 8', '?': '~.4 1.6 2 0 3.6 1.6 1.9 3.8 1.8 5.6;1.7 7.6 1.7 8', '-': '.3 5 3 4.8', ':': '.8 4.8 .9 5.1;.7 7.6 .8 7.9', ';': '.8 4.8 .9 5.1;1 7.5 .3 9.3', '/': '3.6 0 0 8.6', '(': '~2.2 -.2 .6 3 .6 6 2 9', ')': '~.4 -.2 2 3 2 6 .4 9',
  '&': '~4.8 8 1.4 3 1.8 .4 3.2 1.4 .8 5.4 1.8 8 4.6 5', '#': '1.8 0 1 8;4 0 3.2 8;.2 2.8 5 2.6;0 5.6 4.8 5.4', '+': '2.2 2.4 2.1 7;.2 4.8 4.2 4.6', '=': '.4 3.8 4 3.6;.3 5.8 4 5.6', '*': '.4 1 3 3.4;3 1 .4 3.4', $: '~4.2 1.6 2.4 .6 .8 2 2.2 3.8 4 5 3.4 7.2 .4 6.6;2.6 -.6 2 8.8', '%': '.6 .8 1 1.6;4.4 0 .4 8;3.8 6.6 4.2 7.4',
});
/** points of a stroke, a px or less apart @param {string} s */
function strokeOf(s) {
  const smooth = s[0] === '~', n = (smooth ? s.slice(1) : s).trim().split(/\s+/).map(Number), p = /** @type {number[][]} */ ([]);
  for (let i = 0; i + 1 < n.length; i += 2) p.push([n[i], n[i + 1]]);
  if (!smooth || p.length < 3) return p;
  const out = /** @type {number[][]} */ ([]), q = (/** @type {number} */ i) => p[clamp(i, 0, p.length - 1)];
  for (let i = 0; i + 1 < p.length; i++) { const a = q(i - 1), b = q(i), c = q(i + 1), d = q(i + 2); for (let k = 0; k < 6; k++) { const t = k / 6, t2 = t * t, t3 = t2 * t; out.push([0, 1].map((m) => 0.5 * (2 * b[m] + (c[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * t2 + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * t3))); } }
  out.push(p[p.length - 1]);
  return out;
}
const STROKES = /** @type {Map<string, { s: number[][][], w: number }>} */ (new Map());
for (const [k, v] of Object.entries(PEN)) { const s = v.split(';').map(strokeOf); STROKES.set(k, { s, w: Math.max(...s.flat().map((q) => q[0])) }); }
/** px wide a written line gets @param {string} text @param {number} size */
const handWidth = (text, size) => { let w = 0; for (const ch of text) w += ch === ' ' ? 3.2 : (STROKES.get(ch)?.w ?? 3) + 1.2; return w * size; };

/**
 * @typedef {{ px: number[][], way: number[][], n: number }} Script   px: [x, y, strength, when 0..1] in writing order · way: [x, y, when, down 0|1] of the pen
 * Written lines on a sheet, in writing order.
 * @param {Plane} P @param {string[]} lines @param {number} u @param {number} v the top of the first capitals @param {{ size?: number, lead?: number, slant?: number, seed?: number, tremble?: number, thick?: number, dry?: number, chunk?: number, from?: number }} [o]
 *   size px per grid unit (1.5: small letters 6 px) · tremble 0..3 · thick 1 | 2 | 3 | 4 · dry 0..1: chalk and crayon skip the grain
 */
function script(P, lines, u, v, o = {}) {
  const size = o.size ?? 1.5, lead = o.lead ?? size * 12, s = o.seed ?? 3, tr = o.tremble ?? 0.35, slant = o.slant ?? 0.16, th = o.thick ?? 1;
  const way = /** @type {number[][]} */ ([]), marks = /** @type {number[][]} */ ([]); let far = 0, lx = 0, ly = 0, n = 0;
  const go = (/** @type {number} */ x, /** @type {number} */ y, /** @type {boolean} */ down) => { const d = way.length ? Math.hypot(x - lx, y - ly) : 0; far += down ? d : Math.min(d * 0.45, 26); way.push([x, y, far, down ? 1 : 0]); lx = x; ly = y; };
  lines.forEach((line, li) => {
    let x = u + 2 * (hash2(li, 4, s) - 0.5); const drift = (hash2(li, 5, s) - 0.45) * 0.02;
    for (const ch of line) {
      if (ch === ' ') { x += 3.2 * size * (0.85 + 0.4 * hash2(n++, 6, s)); continue; }
      const g = STROKES.get(ch) ?? STROKES.get('?'); if (!g) continue;
      const k = size * (1 + 0.1 * (hash2(n, 1, s) - 0.5)), dy = (hash2(n, 2, s) - 0.5) * size * 0.7 * tr * 2, turn = (hash2(n, 3, s) - 0.5) * 0.08; n++;
      for (const st of g.s) {
        let px = 0, py = 0;
        st.forEach((q, i) => {
          const gx = q[0] * k + (8 - q[1]) * k * slant + q[1] * turn * k, gy = q[1] * k + dy + q[0] * turn * k, wob = tr * size * 0.35;
          const U = x + gx + wob * (valueNoise(far / 5, 1, s) - 0.5), V = v + li * lead + gy + (x - u) * drift + wob * (valueNoise(far / 5, 2, s) - 0.5), [X, Y] = P.at(U, V);
          const from = way.length ? [lx, ly, far] : [X, Y, 0]; go(X, Y, i > 0);
          if (i > 0) { const m = Math.max(1, Math.ceil(Math.max(Math.abs(X - px), Math.abs(Y - py)))), fall = Y - py > Math.abs(X - px) * 0.7; for (let a = 0; a <= m; a++) marks.push([lerp(px, X, a / m), lerp(py, Y, a / m), fall ? 1 : 0, lerp(from[2], far, a / m)]); }
          px = X; py = Y;
        });
      }
      x += (g.w + 1.2) * size;
    }
  });
  const px = /** @type {number[][]} */ ([]), seen = new Map(), total = Math.max(1, far);
  const dot = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ k, /** @type {number} */ w) => { const key = y * 2048 + x; if (seen.has(key)) return; if (o.dry && valueNoise(x / 1.7, y / 1.7, s + 41) < o.dry) return; seen.set(key, 1); px.push([x, y, k, w]); };
  for (const [x, y, fall, w] of marks) {
    const X = Math.round(x), Y = Math.round(y), pool = valueNoise(w / 23, 3, s), k = th >= 3 ? 1 : 0.7 + 0.35 * pool;
    dot(X, Y, k, w / total);
    if (th >= 2 || (th > 1 && fall)) { dot(X + 1, Y, k, w / total); if (th >= 2) dot(X, Y + 1, k, w / total); }
    if (th >= 3) { dot(X + 1, Y + 1, k, w / total); dot(X - 1, Y, k, w / total); dot(X, Y - 1, k, w / total); }
    if (th >= 4) { dot(X + 2, Y, k, w / total); dot(X + 2, Y + 1, k, w / total); dot(X, Y + 2, k, w / total); dot(X + 1, Y + 2, k, w / total); }
  }
  return { px, way: way.map((q) => [q[0], q[1], q[2] / total, q[3]]), n: total };
}
/** any line as writing: a mark, a circle, a route. pts in sheet px @param {Plane} P @param {number[][][]} strokes @param {any} [o] thick, dry, seed @returns {Script} */
function drawn(P, strokes, o = {}) {
  const th = o.thick ?? 2, s = o.seed ?? 9, way = /** @type {number[][]} */ ([]), px = /** @type {number[][]} */ ([]), seen = new Set(); let far = 0;
  for (const st of strokes) st.forEach((q, i) => {
    const [X, Y] = P.at(q[0], q[1]), b = way[way.length - 1], d = b ? Math.hypot(X - b[0], Y - b[1]) : 0, f0 = far; far += i ? d : Math.min(20, d * 0.4); way.push([X, Y, far, i ? 1 : 0]);
    if (!i) return; const m = Math.max(1, Math.ceil(d));
    for (let a = 0; a <= m; a++) { const x = Math.round(lerp(b[0], X, a / m)), y = Math.round(lerp(b[1], Y, a / m)); for (let j = -((th - 1) >> 1); j <= th >> 1; j++) for (let k = -((th - 1) >> 1); k <= th >> 1; k++) { if (th > 2 && Math.abs(j) + Math.abs(k) > th - 1) continue; const key = (y + j) * 2048 + x + k; if (seen.has(key) || (o.dry && valueNoise((x + k) / 1.7, (y + j) / 1.7, s) < o.dry)) continue; seen.add(key); px.push([x + k, y + j, 1, lerp(f0, far, a / m)]); } }
  });
  const T = Math.max(1, far); for (const q of px) q[3] /= T; for (const q of way) q[2] /= T;
  return { px, way, n: T };
}
/** where the pen is at k of its way: [x, y, down] @param {Script} S @param {number} k */
function penAt(S, k) {
  const w = S.way; if (!w.length) return [0, 0, 0]; if (k <= 0) return [w[0][0], w[0][1], 0]; if (k >= 1) { const q = w[w.length - 1]; return [q[0], q[1], 0]; }
  let a = 0, b = w.length - 1; while (b - a > 1) { const m = (a + b) >> 1; if (w[m][2] <= k) a = m; else b = m; }
  const u = (k - w[a][2]) / Math.max(1e-6, w[b][2] - w[a][2]); return [lerp(w[a][0], w[b][0], u), lerp(w[a][1], w[b][1], u), w[b][3]];
}
/** written px as rects [x, y, w, colour, when]: px side by side of one moment go together @param {Script} S @param {Cel} C the paper under them @param {number} ink */
function inked(S, C, ink) {
  const q = S.px.map(([x, y, k, t]) => { const c = C.at(x, y); return [x, y, 1, mixHex(c < 0 ? 0x807868 : c, ink, k > 0.85 ? 1 : k > 0.7 ? 0.9 : 0.76), Math.floor(t * 400) / 400]; }).filter((p) => p[0] >= 0 && p[0] < W);
  q.sort((a, b) => a[4] - b[4] || a[1] - b[1] || a[0] - b[0]);
  const out = /** @type {number[][]} */ ([]);
  for (const p of q) { const l = out[out.length - 1]; if (l && l[4] === p[4] && l[1] === p[1] && l[0] + l[2] === p[0] && l[3] === p[3]) l[2]++; else out.push(p); }
  return out;
}
/** draw what is written by now @param {any} b @param {number} ox @param {number[][]} ink @param {number} k */
function write(b, ox, ink, k) { for (const q of ink) { if (q[4] > k) break; b.rect(ox + q[0], q[1], q[2], 1, q[3]); } }

// ---- hands, and what they hold ------------------------------------------------------------------------------------------------------
/**
 * @typedef {{ p: number[][], c: number[], b?: number, k?: number, z?: number, f?: number, kind?: string, join?: boolean }} Part
 *   p: [x, y, radius, height] along it · c its ramp · b middle step of the ramp · k how much form (1) · f folds of cloth · join: no line against the part before it
 * @typedef {{ x: number, y: number, w: number, h: number, c: Int32Array, runs: number[][], rows: number[][] }} Sprite
 */
/** where the light on sculpted things comes from; SIDE: -1 the lamp stands on the left, 1 on the right. Set for a bay before it is painted */
let KEY = [-0.62, -0.78], SIDE = -1;
/** which side the lamp of a bay stands on @param {any} o */
const sideOf = (o) => (CLOSEUPS[o.kind].lamp(o).x < 240 ? -1 : 1);
/**
 * Round things out of chains of balls, lit in whole steps of their own ramp from the upper left, with a dark line where one lies over another.
 * @param {Part[]} parts @param {(s: { get: (x: number, y: number) => number, set: (x: number, y: number, c: number) => void, id: (x: number, y: number) => number }) => void} [detail] @returns {Sprite}
 */
function sculpt(parts, detail) {
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const q of parts) for (const [x, y, r] of q.p) { x0 = Math.min(x0, x - r); y0 = Math.min(y0, y - r); x1 = Math.max(x1, x + r); y1 = Math.max(y1, y + r); }
  x0 = Math.floor(x0) - 2; y0 = Math.floor(y0) - 2; const w = Math.ceil(x1) - x0 + 3, h = Math.ceil(y1) - y0 + 3, top = new Float32Array(w * h).fill(-1e9), id = new Int16Array(w * h).fill(-1), tone = new Float32Array(w * h), c = new Int32Array(w * h).fill(-1);
  parts.forEach((q, n) => {
    const flat = q.kind === 'flat';
    for (let i = 0; i < Math.max(1, q.p.length - 1); i++) {
      const a = q.p[i], b = q.p[Math.min(i + 1, q.p.length - 1)], dx = b[0] - a[0], dy = b[1] - a[1], L = dx * dx + dy * dy, m = Math.max(a[2], b[2]);
      for (let y = Math.floor(Math.min(a[1], b[1]) - m); y <= Math.max(a[1], b[1]) + m; y++) for (let x = Math.floor(Math.min(a[0], b[0]) - m); x <= Math.max(a[0], b[0]) + m; x++) {
        const t = L ? clamp(((x - a[0]) * dx + (y - a[1]) * dy) / L) : 0, r = lerp(a[2], b[2], t), ex = x - a[0] - dx * t, ey = y - a[1] - dy * t, d = Math.hypot(ex, ey);
        if (d > r) continue;
        const up = Math.sqrt(Math.max(0, 1 - (d / r) ** 2)), z = lerp(a[3] ?? 0, b[3] ?? 0, t) + (flat ? 0 : up * r), j = (y - y0) * w + x - x0;
        if (z <= top[j]) continue;
        top[j] = z; id[j] = n;
        const fold = q.f ? Math.sin((Math.sqrt(L) * (t + i) + ey * 0.5 + 9 * valueNoise(x / 30, y / 30, n + 3)) / q.f) : 0;
        tone[j] = (q.b ?? 2.5) + (q.k ?? 1) * ((ex / r) * KEY[0] + (ey / r) * KEY[1]) * (flat ? 0 : 1.55) + (flat ? 0 : (up - 0.72) * 1.1 * (q.k ?? 1)) + (q.f ? (fold > 0.82 ? 0.7 : fold < -0.86 ? -0.9 : 0) : 0);
      }
    }
  });
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const j = y * w + x, n = id[j]; if (n < 0) continue;
    let l = tone[j];
    for (const d of [-1, 1, -w, w]) { const o = id[j + d] ?? -1; if (o >= 0 && o !== n && top[j + d] > top[j] + 1.2 && !parts[Math.max(o, n)].join) { l = Math.min(l, 0.4); break; } }
    const o2 = id[j + w * 2 + 2] ?? -1, o3 = id[j - w * 2 - 2] ?? -1; if (o3 >= 0 && o3 !== n && top[j - w * 2 - 2] > top[j] + 3 && !parts[Math.max(o3, n)].join) l -= 0.9; if (o2 < 0) l -= 0.5;
    const ramp = parts[n].c; c[j] = ramp[clamp(Math.round(l), 0, ramp.length - 1)];
  }
  const inb = (/** @type {number} */ x, /** @type {number} */ y) => x >= x0 && y >= y0 && x < x0 + w && y < y0 + h;
  detail?.({ get: (x, y) => (inb(x, y) ? c[(y - y0) * w + x - x0] : -1), set: (x, y, q) => { x = Math.round(x); y = Math.round(y); if (inb(x, y) && c[(y - y0) * w + x - x0] >= 0) c[(y - y0) * w + x - x0] = q; }, id: (x, y) => (inb(x, y) ? id[(y - y0) * w + x - x0] : -1) });
  return bitmap(x0, y0, w, h, c);
}
/** px as runs for the batch, and the spans of its rows for its shadow @returns {Sprite} */
function bitmap(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ w, /** @type {number} */ h, /** @type {Int32Array} */ c) {
  const runs = /** @type {number[][]} */ ([]), rows = /** @type {number[][]} */ ([]), open = new Map();
  for (let y = 0; y < h; y++) {
    const next = new Map();
    for (let x = 0; x < w;) {
      const q = c[y * w + x]; if (q < 0) { x++; continue; }
      let e = x + 1; while (e < w && c[y * w + e] === q) e++;
      const key = `${x},${e},${q}`, above = open.get(key); if (above) { above[3]++; next.set(key, above); } else { const r = [x0 + x, y0 + y, e - x, 1, q]; runs.push(r); next.set(key, r); }
      x = e;
    }
    open.clear(); for (const [k, v] of next) open.set(k, v);
    for (let x = 0; x < w;) { if (c[y * w + x] < 0) { x++; continue; } let e = x + 1; while (e < w && c[y * w + e] >= 0) e++; rows.push([x0 + x, y0 + y, e - x]); x = e; }
  }
  return { x: x0, y: y0, w, h, c, runs, rows };
}
/** a cel's px in a box as a sprite, taken off it @param {Cel} C @param {number} x @param {number} y @param {number} w @param {number} h @param {number} [cx] @param {number} [cy] what becomes its 0, 0 */
function lift(C, x, y, w, h, cx = 0, cy = 0) { const c = new Int32Array(w * h).fill(-1); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const q = C.at(x + i, y + j); c[j * w + i] = q; if (q >= 0) C.c[(y + j) * C.w + x + i] = -1; } return bitmap(x - cx, y - cy, w, h, c); }
/** mirrored left to right @param {Sprite} s */
function flip(s) { const c = new Int32Array(s.w * s.h); for (let y = 0; y < s.h; y++) for (let x = 0; x < s.w; x++) c[y * s.w + x] = s.c[y * s.w + s.w - 1 - x]; return bitmap(-s.x - s.w + 1, s.y, s.w, s.h, c); }
/** draw a sprite at whole px, cut at the bay's sides @param {any} b a styled batch @param {Sprite} s @param {number} x @param {number} y @param {number} ox the bay */
function stamp(b, s, x, y, ox) {
  x = Math.round(x); y = Math.round(y);
  for (const q of s.runs) { let a = x + q[0], e = a + q[2]; if (a < 0) a = 0; if (e > W) e = W; if (e <= a || y + q[1] >= H || y + q[1] + q[3] <= 0) continue; b.rect(ox + a, y + q[1], e - a, q[3], q[4]); }
}
/** the shadow a sprite throws on what lies under it @param {any} r @param {Sprite} s @param {number} x @param {number} y @param {number} ox @param {number} [a] @param {number} [z] nothing nearer than this takes it */
function cast(r, s, x, y, ox, a = 0.42, z = 0.395) {
  if (!r.fx) return; x = Math.round(x); y = Math.round(y); r.fx.style({ blend: 'alpha', z, lit: false, gain: 1 });
  for (const q of s.rows) { let u = x + q[0], e = u + q[2]; if (u < 0) u = 0; if (e > W) e = W; if (e <= u || y + q[1] < 0 || y + q[1] >= H) continue; r.fx.rect(ox + u, y + q[1], e - u, 1, 0x05070b, a); }
}

/** skin, sleeve and shirt of a role @param {any} o */
function wear(o) { const c = /** @type {any} */ (roleOf(o.role ?? 'researcher')).row.colors, seven = P6; return { skin: seven(c.skin), sleeve: seven(c.over ?? c.coat ?? c.robe ?? c.shawl ?? c.top), cuff: seven(c.over || c.coat ? c.top : c.top), bare: false }; }
const nail = (/** @type {any} */ s, /** @type {number[]} */ sk, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ dx, /** @type {number} */ dy, L = 5, wide = 3) => {
  // (a nail: a plate a step lighter with a shine, its root a darker curve)
  for (let a = -L; a <= L; a += 0.5) for (let b = -wide; b <= wide; b += 0.5) { if ((a / L) ** 2 + (b / wide) ** 2 > 1) continue; const X = x + dx * a - dy * b, Y = y + dy * a + dx * b; s.set(X, Y, a < -L + 1.6 ? sk[2] : b <= -wide + 1.4 && a > 0 ? 0xe6cdb8 : sk[5]); }
};
const crease = (/** @type {any} */ s, /** @type {number} */ c, /** @type {number[][]} */ p) => { for (let i = 0; i + 1 < p.length; i++) { const n = Math.ceil(Math.max(Math.abs(p[i + 1][0] - p[i][0]), Math.abs(p[i + 1][1] - p[i][1]))); for (let k = 0; k <= n; k++) s.set(lerp(p[i][0], p[i + 1][0], k / n), lerp(p[i][1], p[i + 1][1], k / n), c); } };

const TOOL = {
  /** how a thing one writes with looks, tip at 0, 0, up to the right: [parts] */
  pen: () => [{ p: [[0, 0, 0.8, 30], [5, -7, 2, 31]], c: P9([0x3a2c18, 0x7a5c2e, 0xc09a52, 0xe8d09a]), b: 5, kind: 'round' }, { p: [[5, -7, 3.2, 31], [22, -30, 4.2, 33], [64, -88, 4.4, 38]], c: P6([0x0c0d12, 0x1a1c26, 0x343a4c, 0x7c889c]), b: 1.6, k: 1.5 }, { p: [[40, -55, 4.9, 36.5], [42, -58, 4.9, 36.7]], c: P6([0x4a341e, 0x8a6a3b, 0xe8d0a0]), b: 3.4 }],
  pencil: () => [{ p: [[0, 0, 0.7, 30], [3, -4, 1.2, 30.5]], c: [0x1a1a1e, 0x2c2c32, 0x44444c, 0x5a5a64], b: 1 }, { p: [[3, -4, 1.3, 30.5], [9, -12, 3, 31]], c: P6([0x6a4e30, 0xa8845a, 0xd8b88a]), b: 3.4, join: true }, { p: [[10, -14, 3.3, 31], [62, -85, 3.5, 38]], c: P6([0x4a300c, 0x8a5f1c, 0xc2923a, 0xe6c878]), b: 2.9, k: 1.3, join: true }, { p: [[63, -86, 3.6, 38.2], [66, -90, 3.6, 38.4]], c: P6([0x3a3c40, 0x8a8e94, 0xc8ccd0]), b: 3 }, { p: [[67, -92, 3.5, 38.4], [70, -96, 3.2, 38.4]], c: P6([0x5a2c2a, 0x9a5650, 0xca8a7e]), b: 3 }],
  red: () => [{ p: [[0, 0, 1, 30], [5, -7, 2.4, 30.5]], c: P6([0x4c1414, 0x8a2420, 0xc83a30]), b: 3 }, { p: [[6, -8, 3, 31], [60, -82, 3.8, 38]], c: P6([0x3c1012, 0x7a2420, 0xb0443a, 0xdc8470]), b: 2.6, k: 1.3 }, { p: [[50, -69, 4, 37], [52, -71, 4, 37]], c: P6([0x4a341e, 0xc9a46a, 0xe8d0a0]), b: 4 }],
  chalk: () => [{ p: [[0, 0, 2.6, 30], [13, -17, 3.6, 31], [22, -30, 3.6, 32]], c: P6([0x6c7076, 0xa2a5a6, 0xd0d0ca, 0xecebe2]), b: 3.6 }],
  crayon: () => [{ p: [[0, 0, 1.6, 30], [5, -7, 3.8, 30.6]], c: P6([0x101216, 0x24262e, 0x464a56]), b: 3 }, { p: [[6, -8, 4.8, 31], [34, -46, 5, 34]], c: P6([0x0e1016, 0x20242e, 0x3a4050, 0x6c7488]), b: 2.4, k: 1.2, join: true }, { p: [[16, -22, 5.2, 32], [18, -25, 5.2, 32]], c: P6([0x6c6a62, 0xa2a096, 0xccc9bc]), b: 3 }],
};
/**
 * A hand. 0, 0 is what it works with: the tip of its pen, the end of its finger, the edge it holds.
 * @param {'write' | 'point' | 'hold' | 'grip' | 'flat'} pose @param {any} o role, tool, k (size), turn (radians: how the one who writes sits to the sheet)
 */
function handOf(pose, o = {}) {
  const { skin: s, sleeve, cuff } = wear(o), K = o.k ?? 1, parts = /** @type {Part[]} */ ([]), tc = Math.cos(o.turn ?? 0), ts = Math.sin(o.turn ?? 0);
  const add = (/** @type {number[][]} */ p, /** @type {number[]} */ c, /** @type {any} */ more = {}) => parts.push({ p: p.map((q) => [q[0] * K, q[1] * K, q[2] * K, (q[3] ?? 0) * K]), c, ...more });
  const arm = (/** @type {number[][]} */ p) => { const [a, b] = p, dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), m = (/** @type {number} */ k, /** @type {number} */ r, /** @type {number} */ z) => [a[0] + (dx / L) * k, a[1] + (dy / L) * k, r, z]; add([m(0, a[2] + 2, a[3]), m(8, a[2] + 3, a[3] + 1)], cuff, { b: 3.1, k: 0.7 }); add([m(12, a[2] + 7, a[3] + 2), m(18, a[2] + 8, a[3] + 3), [b[0], b[1], b[2], b[3]]], sleeve, { b: 2.5, k: 1.1, f: 7 }); };
  if (pose === 'write') {
    // the heel of the hand on the paper, three fingers curled under, the pen between thumb, first and second finger
    add([[112, 92, 26, 0], [84, 66, 20, 0], [70, 54, 15, 0]], s, { b: 2.3 });                       // heel
    add([[80, 66, 12, 2], [56, 58, 10.5, 3], [43, 49, 9, 3]], s, { b: 2.1 });                        // little finger
    add([[84, 48, 13, 6], [56, 42, 11, 7], [37, 33, 9.4, 6]], s, { b: 2.3 });                        // ring finger
    add([[92, 30, 14, 10], [58, 22, 11.5, 12], [28, 11, 8.6, 12], [18, 5, 7, 11]], s, { b: 2.5 });  // middle finger, under the pen
    add([[126, 84, 28, 8], [106, 40, 25, 12], [88, 12, 19, 15]], s, { b: 2.8, k: 0.9, join: true });  // back of the hand
    add([[98, 10, 15.5, 24], [68, -13, 13, 28], [38, -13, 10.4, 29], [15, -6, 7.4, 27]], s, { b: 2.9 }); // first finger
    add([[112, 64, 20, 22], [78, 44, 14.5, 34], [46, 18, 11.5, 40], [24, -1, 8.6, 41]], s, { b: 3 });  // thumb
    arm([[138, 104, 24, 10], [236, 196, 44, 14]]);
    const tool = (/** @type {any} */ (TOOL)[o.tool ?? 'pen'] ?? TOOL.pen)(); const ca = Math.cos(0.3), sa = Math.sin(0.3); for (const q of tool) parts.push({ ...q, p: q.p.map((/** @type {number[]} */ a) => [a[0] * ca - a[1] * sa, a[0] * sa + a[1] * ca, a[2], a[3] * K]) });
  } else if (pose === 'point') {
    add([[104, 96, 25, 0], [78, 76, 18, 0]], s, { b: 2.3 });
    add([[86, 78, 13, 2], [62, 78, 11, 3], [54, 70, 9.5, 3]], s, { b: 2.1 });
    add([[86, 62, 14, 6], [58, 62, 11.5, 7], [50, 54, 10, 7]], s, { b: 2.3 });
    add([[88, 46, 14.5, 9], [56, 46, 12, 11], [47, 39, 10.4, 11]], s, { b: 2.4 });
    add([[124, 92, 29, 8], [104, 56, 25, 12], [90, 36, 19, 14]], s, { b: 2.8, k: 0.9, join: true });
    add([[90, 34, 15, 16], [56, 18, 12, 18], [26, 7, 10, 15], [8, 3, 8.2, 10]], s, { b: 2.9 });
    add([[108, 84, 19, 20], [80, 70, 14, 27], [60, 56, 11, 29], [50, 47, 9, 28]], s, { b: 3 });
    arm([[138, 112, 25, 10], [236, 204, 44, 14]]);
  } else if (pose === 'hold') {
    // the thumb lies over the edge, flat; the hand comes from below on the right
    add([[92, 92, 30, 0], [62, 62, 24, 4], [44, 40, 17, 8]], s, { b: 2.5, k: 0.9 });
    add([[52, 46, 15, 16], [30, 24, 12.5, 20], [8, 6, 11, 20], [-4, -3, 9, 19]], s, { b: 3 });
    arm([[108, 110, 27, 6], [190, 206, 44, 10]]);
  } else if (pose === 'grip') {
    // finger ends round an edge, seen from the front
    add([[0, 4, 9.5, 8], [18, 8, 11, 6], [44, 16, 13, 4]], s, { b: 2.8 }); add([[2, 24, 10, 8], [22, 28, 11.5, 6], [50, 34, 14, 4]], s, { b: 2.7 }); add([[4, 45, 9.8, 8], [22, 48, 11.2, 6], [48, 50, 14, 4]], s, { b: 2.5 }); add([[8, 64, 8.6, 8], [24, 66, 10, 6], [48, 64, 13, 4]], s, { b: 2.3 });
  } else {
    // finger ends laid flat on the sheet, the hand from above right
    add([[120, -8, 34, 0], [84, 4, 24, 2]], s, { b: 2.6, k: 0.9 });
    add([[86, -14, 13, 6], [44, -14, 11.5, 9], [10, -8, 9, 7]], s, { b: 2.9 }); add([[88, 6, 13.5, 6], [40, 10, 12, 10], [2, 10, 9.4, 7]], s, { b: 2.9 }); add([[88, 26, 13, 5], [46, 33, 11.4, 8], [12, 30, 9, 6]], s, { b: 2.7 }); add([[90, 42, 12, 3], [60, 53, 10, 5], [34, 52, 8, 4]], s, { b: 2.5 });
    arm([[150, -18, 30, 6], [250, -70, 46, 10]]);
  }
  if (o.turn) for (const q of parts) q.p = q.p.map((a) => [a[0] * tc - a[1] * ts, a[0] * ts + a[1] * tc, a[2], a[3]]);
  return sculpt(parts, (q0) => {
    const q = { ...q0, set: (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => q0.set(x * tc - y * ts, x * ts + y * tc, c) };
    const at = (/** @type {number} */ v) => v * K;
    if (pose === 'write') { nail(q, s, at(27), at(-3), -0.72, -0.69, 6 * K, 4 * K); nail(q, s, at(18), at(-10), -0.95, 0.3, 4.5 * K, 2.6 * K); crease(q, s[1], [[at(52), at(12)], [at(57), at(17)], [at(59), at(24)]]); crease(q, s[2], [[at(56), at(11)], [at(61), at(17)]]); crease(q, s[2], [[at(66), at(-25)], [at(70), at(-20)], [at(70), at(-13)]]); crease(q, s[2], [[at(63), at(-25)], [at(66), at(-19)]]); crease(q, s[2], [[at(40), at(-22)], [at(42), at(-16)]]); crease(q, s[2], [[at(106), at(10)], [at(112), at(28)], [at(122), at(46)]]); crease(q, s[4], [[at(103), at(11)], [at(109), at(29)]]); }
    if (pose === 'point') { nail(q, s, at(11), at(2), -0.93, -0.36, 6 * K, 4 * K); crease(q, s[2], [[at(54), at(8)], [at(58), at(14)], [at(57), at(22)]]); crease(q, s[2], [[at(28), at(-1)], [at(31), at(5)]]); crease(q, s[1], [[at(66), at(54)], [at(70), at(62)]]); }
    if (pose === 'hold') { nail(q, s, at(-1), at(-2), -0.76, -0.64, 8 * K, 6 * K); crease(q, s[2], [[at(22), at(24)], [at(28), at(20)], [at(32), at(13)]]); crease(q, s[2], [[at(25), at(28)], [at(32), at(23)]]); }
    if (pose === 'grip') for (const [x, y] of [[3, 3], [5, 23], [7, 44], [11, 63]]) nail(q, s, at(x), at(y), -1, 0.05, 5.5 * K, 4 * K);
    if (pose === 'flat') { for (const [x, y, a, b] of [[10, -8, -0.97, 0.2], [2, 10, -1, 0], [12, 30, -0.98, -0.1], [34, 52, -1, -0.02]]) nail(q, s, at(x), at(y), a, b, 5.5 * K, 4 * K); for (const [x, y] of [[44, -14], [42, 10], [48, 33]]) { crease(q, s[2], [[at(x), at(y - 7)], [at(x + 2), at(y)], [at(x), at(y + 6)]]); crease(q, s[2], [[at(x + 4), at(y - 6)], [at(x + 6), at(y)]]); } }
  });
}

// ---- what lies under and round it ---------------------------------------------------------------------------------------------------
const TOP = {
  walnut: P9([0x120d0c, 0x281a15, 0x46301f, 0x6a4a30, 0x8c6844]), oak: P9([0x1c140e, 0x3a2a1c, 0x604630, 0x866848, 0xa88a62]), green: P9([0x0c1613, 0x162822, 0x24413a, 0x385a50, 0x547a6c]), steel: P9([0x14181d, 0x272d35, 0x434c56, 0x66707a, 0x8c969e]),
  slate: P9(SLATE), cloth: P9([0x1a1a22, 0x30303c, 0x4c4c5a, 0x6c6c78, 0x8c8c94]), board: P9([0x0e1714, 0x182621, 0x263a33, 0x3a5248, 0x54705f]), plaster: P9([0x1d2024, 0x373b41, 0x5c6066, 0x84877f, 0xa6a69c]), brick: P9([0x161216, 0x2c2022, 0x4b3330, 0x704d42, 0x946d5a]), black: P9([0x08090c, 0x101218, 0x1a1d26, 0x282c38, 0x3c4250]), cork: P9([0x2a1c12, 0x4c3420, 0x765436, 0x9c764e, 0xbc986c]),
};
/**
 * A table top that runs back: boards or a plain skin, px of the grain get closer with distance.
 * @param {Cel} C @param {{ mat?: keyof typeof TOP, kind?: 'boards' | 'plain' | 'grain', y?: number, base?: number, turn?: number, far?: number, seed?: number, board?: number }} [o] y: the far edge's row · far: how far over the picture the eye's line lies
 */
function table(C, o = {}) {
  const ramp = TOP[o.mat ?? 'walnut'], y0 = o.y ?? 0, s = o.seed ?? 4, hz = y0 - (o.far ?? 260), turn = o.turn ?? 0.25, wide = o.board ?? 64, base = o.base ?? 3, kind = o.kind ?? 'boards';
  return C.each(0, y0, W, H - y0, (x, y) => {
    const k = (H - hz) / (y - hz), X = (x - 240) * k, Y = (y - hz) * 1.0 + (H - y) * (k - 1) * 0.4 + y * 0.0, u = X * Math.cos(turn) + Y * Math.sin(turn) * 1.4, v = Y * Math.cos(turn) * 1.4 - X * Math.sin(turn);
    let l = base;
    if (kind === 'plain') { if (valueNoise(u / 2.2, v / 2.2, s + 1) > 0.9) l += 0.6; if (valueNoise(u / 90, v / 1.3, s + 2) > 0.955) l += 1; if (valueNoise((u + v) / 60, (u - v) / 1.3, s + 3) > 0.965) l -= 1; return ramp[clamp(Math.round(l), 0, 8)]; }
    const n = Math.floor(v / wide), f = v - n * wide, sh = hash2(n, 1, s); l += (sh - 0.5) * 1.5;
    const g = valueNoise(u / 46 + sh * 90, f / 2.4, s + n), g2 = valueNoise(u / 90 + sh * 50, f / 7, s + n + 9), knot = Math.hypot((u - hash2(n, 2, s) * 500 + 250) / 2.6, f - wide * (0.3 + 0.4 * hash2(n, 3, s)));
    l += g > 0.74 ? 0.9 : g < 0.24 ? -1 : 0; l += g2 > 0.6 ? 0.5 : g2 < 0.35 ? -0.5 : 0; if (knot < 8) l -= knot < 3 ? 2 : knot % 3 < 1.2 ? 1.2 : 0.3;
    if (kind === 'boards' && (f < 1.3)) l = 0.6; else if (kind === 'boards' && f < 2.6) l += 1;
    if (valueNoise(u / 24, v / 1.1, s + 30) > 0.92) l += 1.3;                                  // scratches
    return ramp[clamp(Math.round(l), 0, 8)];
  });
}
/** things on the far half of a desk, painted whole and softened after. x, y: where they stand */
const FAR = {
  /** a lamp's shade and its light */
  lamp(/** @type {Cel} */ C, /** @type {number} */ x, /** @type {number} */ y, k = 1) { C.rect(x - 3 * k, y - 60 * k, 6 * k, 60 * k, 0x6a4f2c); C.ellipse(x, y, 26 * k, 7 * k, 0x4a3820); C.poly([[x - 22 * k, y - 104 * k], [x + 22 * k, y - 104 * k], [x + 42 * k, y - 56 * k], [x - 42 * k, y - 56 * k]], 0x2c5044); C.glow(120); C.poly([[x - 38 * k, y - 60 * k], [x + 38 * k, y - 60 * k], [x + 42 * k, y - 54 * k], [x - 42 * k, y - 54 * k]], 0xf6e2b4); C.glow(0); },
  mug(/** @type {Cel} */ C, /** @type {number} */ x, /** @type {number} */ y, k = 1, c = 0x7c8a94) { C.ellipse(x + 8 * k, y + 2, 34 * k, 9 * k, 0x0c0a0a); C.ellipse(x + 23 * k, y - 22 * k, 13 * k, 14 * k, dark(c, 0.3)); C.ellipse(x + 23 * k, y - 22 * k, 7 * k, 8 * k, 0x1c1410); C.each(x - 20 * k, y - 42 * k, 40 * k, 42 * k, (a) => mixHex(c, 0x1c2026, clamp((a - x + 20 * k) / (46 * k)))); C.ellipse(x, y, 20 * k, 6 * k, dark(c, 0.5)); C.ellipse(x, y - 42 * k, 20 * k, 6 * k, mixHex(c, 0xffffff, 0.25)); C.ellipse(x, y - 41 * k, 16 * k, 4 * k, 0x20130e); },
  books(/** @type {Cel} */ C, /** @type {number} */ x, /** @type {number} */ y, k = 1, seed = 1) { const col = [0x5c2a26, 0x2c4450, 0x6a5430, 0x34403a, 0x4a3c50]; let Y = y; for (let i = 0; i < 4; i++) { const h = (9 + 7 * hash2(i, 1, seed)) * k, w = (80 + 36 * hash2(i, 2, seed)) * k, a = x + 14 * (hash2(i, 3, seed) - 0.5) * k, c = col[Math.floor(hash2(i, 4, seed) * 5)]; C.rect(a - w / 2, Y - h, w, h, c); C.rect(a - w / 2, Y - h + 2, w * 0.9, 2, mixHex(c, 0xd8c8a0, 0.35)); C.rect(a + w / 2 - 5, Y - h + 2, 5, h - 4, 0xa89b82); Y -= h; } },
  glass(/** @type {Cel} */ C, /** @type {number} */ x, /** @type {number} */ y, k = 1) { C.each(x - 14 * k, y - 46 * k, 28 * k, 46 * k, (a, b) => (b > y - 20 * k ? 0x8a5c28 : 0x3c4650)); C.rect(x - 12 * k, y - 44 * k, 3 * k, 38 * k, 0xc8d4d8); C.ellipse(x, y - 46 * k, 14 * k, 4 * k, 0x98a6ae); },
  ink(/** @type {Cel} */ C, /** @type {number} */ x, /** @type {number} */ y, k = 1) { C.ellipse(x + 6, y + 2, 26 * k, 7 * k, 0x0c0a0a); C.rect(x - 20 * k, y - 26 * k, 40 * k, 26 * k, 0x18222e); C.rect(x - 17 * k, y - 24 * k, 6 * k, 20 * k, 0x6a8494); C.rect(x - 9 * k, y - 36 * k, 18 * k, 11 * k, 0x2a2420); },
  papers(/** @type {Cel} */ C, /** @type {number} */ x, /** @type {number} */ y, k = 1, seed = 2) { for (let i = 0; i < 4; i++) { const a = 40 * (hash2(i, 1, seed) - 0.5) * k, b = -i * 3; C.poly([[x - 60 * k + a, y - 26 * k + b], [x + 40 * k + a, y - 32 * k + b], [x + 66 * k + a, y + b], [x - 52 * k + a, y + 6 + b]], mixHex(0xa89b82, 0x6c6456, hash2(i, 2, seed) * 0.7)); } },
  lights(/** @type {Cel} */ C, /** @type {number[][]} */ list) { for (const [x, y, r, c] of list) { C.glow(70); C.ellipse(x, y, r, r, (u, v) => (u * u + v * v > 0.72 ? mixHex(c, 0xffffff, 0.16) : c)); C.glow(0); } },
};
/** round px lights out of focus: a flat disc with a brighter rim, laid on after the blur @param {Cel} C @param {number[][]} list [x, y, r, colour, strength] */
function bokeh(C, list) {
  list.forEach(([cx, cy, r, c, k = 0.5], i) => {
    // (toward the frame's edge the lens cuts a light to an almond; no two have the same rim)
    const ax = (240 - cx) / 240, ay = (135 - cy) / 135, cut = 0.5 * r * Math.min(1, Math.hypot(ax, ay) * 0.8), a = Math.atan2(ay, ax), rim = hash2(Math.round(cx), Math.round(cy), i) > 0.5;
    for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) {
      const dx = x + 0.5 - cx, dy = y + 0.5 - cy, d = Math.max(Math.hypot(dx, dy), Math.hypot(dx + Math.cos(a) * cut, dy + Math.sin(a) * cut)) / r; if (d > 1) continue;
      const b = C.at(x, y), s = k * (rim && d > 0.8 ? 0.94 : 0.7) * (valueNoise(x / 5, y / 5, i) > 0.66 ? 0.88 : 1); C.glow(Math.round(38 * k)); C.put(x, y, mixHex(b < 0 ? 0x10141c : b, c, clamp(s)));
    }
  }); C.glow(0);
}

// ---- a bay ------------------------------------------------------------------------------------------------------------------------------
/** what a bay keeps from its bake for its frames @type {Map<string, any>} */
const KEPT = new Map();
const keyOf = (/** @type {any} */ o) => `${o.kind}|${o.id ?? ''}|${o.x}|${o.seed ?? 0}`;
/** how far the change of a bay is, 0..1 @param {any} M what was kept @param {any} o @param {number} t @param {any} shot @param {number} dur @param {number} [delay] @param {any} [at] */
function stage(M, o, t, shot, dur, delay = 1, at = o.at) {
  if (o.done) return 1; const d = o.dur ?? dur;
  if (at !== undefined && M.clock) return clamp((t - M.clock.at(Math.floor(at), at - Math.floor(at))) / d);
  return clamp(((shot?.localT ?? t) - (o.delay ?? delay)) / d);
}
const seedOf = (/** @type {any} */ o) => ((o.seed ?? 1) * 7 + 3) >>> 0;
/** specks in the lamp's light: whole px, slow, few @param {any} r @param {number} t @param {number} ox @param {number} s @param {number[]} [box] @param {number} [n] */
function motes(r, t, ox, s, box = [20, 10, 300, 200], n = 9) {
  if (!r.fx) return; r.fx.style({ blend: 'add', z: 0.3, lit: false, gain: 1 });
  for (let i = 0; i < n; i++) { const T = held(t, 15), a = hash2(i, 1, s), b = hash2(i, 2, s), x = box[0] + ((a * box[2] + T * (2 + 3 * b) + 9 * Math.sin(T * 0.3 + i)) % box[2]), y = box[1] + ((((b * box[3] - T * (1.2 + 2 * a)) % box[3]) + box[3]) % box[3]), on = 0.5 + 0.5 * Math.sin(T * (0.5 + a) + i * 2); if (on > 0.35) r.fx.rect(ox + Math.round(x), Math.round(y), i % 3 ? 1 : 2, i % 3 ? 1 : 2, 0xffe2b0, 0.16 + 0.2 * on); }
}
/** someone or something goes by the lamp: a soft-edged band of shade that crosses @param {any} r @param {number} ox @param {number} x @param {number} w @param {number} a */
function passing(r, ox, x, w, a = 0.3) { if (!r.fx) return; r.fx.style({ blend: 'alpha', z: 0.25, lit: false, gain: 1 }); for (const [g, k] of [[0, 0.4], [7, 0.35], [15, 0.35]]) { const x0 = clamp(Math.round(x + g), 0, W), x1 = clamp(Math.round(x + w - g), 0, W); if (x1 > x0) r.fx.quad(ox + x0, 0, ox + x1, 0, ox + Math.max(0, x1 - 30), H, ox + Math.max(0, x0 - 30), H, 0x05070b, a * k); } }
/** a hand at work: lifts while the pen is off the paper, rests a little beside its work before and after @param {Script} S @param {number} k @param {number} t @param {number[]} [away] where it waits */
function working(S, k, t, away = [34, 26]) {
  const [x, y, down] = penAt(S, k), T = held(t);
  if (k <= 0 || k >= 1) { const b = Math.round(Math.sin(T * 1.7) * 1.2); return [x + away[0], y + away[1] + b, 0]; }
  return [x, y - (down ? 0 : 3), down];
}
/** soft first, sharp on top @param {any} ctx @param {any} o @param {Cel[]} cels */
const layAll = (ctx, o, ...cels) => { const l = lampOf(o); for (const c of cels) c.lay(ctx.L.surface, o.x, ctx.bake?.keep, l); };
/** something dark and close to the lens: one corner, out of focus @param {number[][]} poly @param {number} c @param {number} [r] */
function near(poly, c, r = 7) { const C = new Cel(); C.poly(poly, c); C.soften(r); C.z.fill(zToByte(0.22)); return C; }

/** @type {Record<string, any>} */
export const CLOSEUPS = {};

// ---- pictures inside pictures: what a photograph shows ------------------------------------------------------------------------------
/** tones of a print, dark to light */
const PRINT_BW = P9([0x14130f, 0x3c3830, 0x7a7263, 0xb8ad96, 0xe2d8c0]), PRINT_COLD = P9([0x0e1116, 0x2c333c, 0x64707a, 0xa4aeb0, 0xdadcd4]);
/**
 * A face for badges, mug shots, lockets: head and shoulders, lit from the upper left, in whole steps.
 * @param {Cel} Q @param {number} cx @param {number} cy middle of the head @param {number} s px from chin to crown @param {number[]} R ramp @param {any} [o] hair 'short' | 'long' | 'bun' | 'bald', hat, glasses, beard, old, tie, blank, turn -1..1, eyes: 'none'
 */
function portrait(Q, cx, cy, s, R, o = {}) {
  const T = (/** @type {number} */ l) => R[clamp(Math.round(l), 0, R.length - 1)], sd = o.seed ?? 1, tu = (o.turn ?? 0.12) * s * 0.3, hw = s * 0.36;
  const sh = cy + s * 0.62, wide = s * (o.hair === 'long' || o.hair === 'bun' ? 0.84 : 0.98);
  // shoulders: a coat with its lapels, a shirt, a tie
  Q.each(cx - wide, sh, wide * 2, s, (x, y) => { const u = (x - cx) / wide, top = sh + s * 0.3 * Math.pow(Math.abs(u), 2.2) + (Math.abs(u) > 0.9 ? 99 : 0); if (y < top) return -1; return T(1.9 - u * 1.1 + (valueNoise(x / 4, y / 14, sd) > 0.76 ? 0.8 : 0) - (y < top + 2 ? -0.9 : 0)); });
  Q.poly([[cx - s * 0.2, sh - s * 0.06], [cx + s * 0.22, sh - s * 0.06], [cx + s * 0.03, sh + s * 0.46]], (x) => T(x < cx ? 7.4 : 6.2));
  if (o.tie !== false && o.hair !== 'long') { Q.poly([[cx - s * 0.05, sh + s * 0.08], [cx + s * 0.07, sh + s * 0.08], [cx + s * 0.08, sh + s * 0.5], [cx - s * 0.06, sh + s * 0.5]], T(2.4)); }
  Q.line(cx - s * 0.22, sh - s * 0.05, cx - s * 0.02, sh + s * 0.48, T(0.6)); Q.line(cx + s * 0.24, sh - s * 0.05, cx + s * 0.06, sh + s * 0.48, T(0.4));
  // neck, in the shade of the jaw
  Q.each(cx - s * 0.16, cy + s * 0.3, s * 0.33, s * 0.38, (x, y) => T(4.2 - ((x - cx) / (s * 0.17)) * 1.1 - (y < cy + s * 0.5 ? 1.2 : 0)));
  if (o.hair === 'long') Q.ellipse(cx, cy + s * 0.12, hw * 1.34, s * 0.62, (u, v) => (v > 0.72 && Math.abs(u) < 0.5 ? -1 : T(1.1 + (valueNoise(u * 14, v * 2.2, sd) > 0.62 ? 1 : 0) - u * 0.5)));
  // ears, then the head: narrower toward the chin
  for (const e of [-1, 1]) Q.ellipse(cx + e * hw * 1.02, cy + s * 0.03, s * 0.055, s * 0.1, (u) => T(e < 0 ? 5 - u : 3));
  Q.each(cx - hw - 1, cy - s * 0.5, hw * 2 + 3, s + 2, (x, y) => {
    const v = (y + 0.5 - cy) / (s * 0.5), u = (x + 0.5 - cx) / (hw * (v > 0 ? 1 - 0.36 * v * v * v : 1)); if (u * u + Math.pow(Math.abs(v), 2.3) > 1) return -1;
    const cheek = v > 0.05 && v < 0.62 && u > 0.34 - v * 0.2 ? 0.9 : 0;
    return T(5.9 - u * 1.3 - v * 0.55 - cheek - (u > 0.72 ? 0.9 : 0) - (v > 0.84 ? 1 : 0) + (v < -0.3 && u < 0 ? 0.6 : 0));
  });
  const ey = cy - s * 0.02, ex = s * 0.155, f = Math.max(1, Math.round(s / 34));
  if (!o.blank) {
    for (const e of [-1, 1]) {
      const X = cx + e * ex + tu * 0.6; Q.ellipse(X, ey, s * 0.1, s * 0.062, (u, v) => T(e > 0 ? 3.2 : 3.9)); Q.each(X - s * 0.07, ey - s * 0.012, s * 0.14, f + 1, () => T(6.6));
      if (o.eyes !== 'none') { Q.rect(X - f + tu * 0.25, ey - f * 0.6, f + 1, f + 1, T(0.3)); } Q.line(X - s * 0.09, ey - s * 0.035, X + s * 0.08, ey - s * 0.035, T(1.2)); Q.line(X - s * 0.1, ey - s * 0.1 + (e < 0 ? 1 : 0), X + s * 0.09, ey - s * 0.1 + (e > 0 ? 1 : 0), T(1.7), f + 1);
      if (o.old) { Q.line(X - s * 0.06, ey + s * 0.085, X + s * 0.07, ey + s * 0.075, T(3.6)); }
    }
    const nx = cx + tu; Q.line(nx + s * 0.015, ey, nx + s * 0.05, ey + s * 0.19, T(4), f); Q.line(nx - s * 0.02, ey + s * 0.02, nx, ey + s * 0.17, T(7.4), f); Q.line(nx - s * 0.05, ey + s * 0.21, nx + s * 0.06, ey + s * 0.21, T(2.8), f);
    Q.line(nx - s * 0.1, cy + s * 0.305, nx + s * 0.11, cy + s * 0.3, T(1.8), f); Q.line(nx - s * 0.06, cy + s * 0.345, nx + s * 0.07, cy + s * 0.34, T(6.2), f); Q.line(nx - s * 0.05, cy + s * 0.385, nx + s * 0.05, cy + s * 0.385, T(3.8), f);
    if (o.old) { Q.line(cx - s * 0.17, cy + s * 0.2, cx - s * 0.13, cy + s * 0.32, T(3.7)); Q.line(cx + s * 0.2, cy + s * 0.18, cx + s * 0.18, cy + s * 0.32, T(3)); Q.line(cx - s * 0.14, cy - s * 0.25, cx + s * 0.16, cy - s * 0.26, T(4.4)); }
  }
  if (o.beard) Q.each(cx - hw, cy + s * 0.12, hw * 2, s * 0.44, (x, y) => { const v = (y - cy) / (s * 0.5), u = (x - cx) / (hw * (1 - 0.3 * v * v)); return u * u + v * v * 0.8 < 1 && (v > 0.52 || Math.abs(u) > 0.62 || (v > 0.42 && v < 0.55)) && !(Math.abs(u) < 0.3 && v > 0.56 && v < 0.72) ? T((o.old ? 5 : 1.6) + (valueNoise(x / 1.6, y / 5, sd + 4) > 0.6 ? 1.2 : 0) - u * 0.6) : -1; });
  if (o.hair !== 'bald') {
    const c0 = o.old ? 5.2 : 1.1;
    Q.each(cx - hw * 1.16, cy - s * 0.62, hw * 2.32, s * 0.66, (x, y) => { const u = (x + 0.5 - cx) / (hw * 1.1), v = (y + 0.5 - cy) / (s * 0.58); if (u * u + v * v > 1 + 0.06 * valueNoise(x / 3, y / 3, sd)) return -1; const line = -0.5 - 0.16 * Math.cos(u * 2.6 + 0.9) + 0.05 * (valueNoise(x / 2.4, 2, sd) - 0.5); if (v > line && !(Math.abs(u) > 0.86 && v < 0.12)) return -1; return T(c0 + (valueNoise(u * 9 + v * 3, v * 3, sd) > 0.62 ? 1.3 : 0) + (u < -0.1 && v < -0.66 ? 1 : 0)); });
    if (o.hair === 'bun') Q.ellipse(cx + s * 0.05, cy - s * 0.62, s * 0.17, s * 0.13, (u, v) => T(c0 + (u + v < -0.3 ? 1.2 : 0)));
  }
  if (o.hat) { Q.each(cx - s * 0.34, cy - s * 0.74, s * 0.68, s * 0.42, (x, y) => { const u = (x - cx) / (s * 0.34), v = (y - cy + s * 0.74) / (s * 0.42); return Math.abs(u) > 0.9 + 0.1 * v || (v < 0.14 && Math.abs(u) < 0.3 + v) ? -1 : T(v > 0.72 ? 0.6 : 2.4 - u * 1.1); }); Q.ellipse(cx, cy - s * 0.3, s * 0.58, s * 0.085, (u, v) => T(2.6 - u - (v > 0.2 ? 1.6 : 0))); Q.each(cx - hw, cy - s * 0.24, hw * 2, s * 0.14, (x, y) => { const c = Q.at(x, y); return c < 0 ? -1 : dark(c, 0.42); }); }
  if (o.glasses) for (const e of [-1, 1]) { const X = cx + e * ex + tu * 0.6, r = s * 0.115; for (let a = 0; a < 40; a++) Q.put(X + Math.cos(a / 6.37) * r, ey + Math.sin(a / 6.37) * r * 0.86, T(0.8)); Q.line(X - r * 0.5, ey - r * 0.5, X - r * 0.1, ey - r * 0.6, T(8)); if (e > 0) Q.line(cx + tu * 0.6 - ex + r, ey, X - r, ey, T(0.8)); }
}
/** somebody small, head to foot, in a print. h px tall @param {Cel} Q @param {number} x @param {number} y the feet @param {number} h @param {number[]} R @param {any} [o] skirt, hat, dark, child, arm, blank */
function small(Q, x, y, h, R, o = {}) {
  const T = (/** @type {number} */ l) => R[clamp(Math.round(l), 0, 8)], head = h * (o.child ? 0.19 : 0.14), b = o.dark ? 0.3 : o.tone ?? 2.2, w = h * (o.child ? 0.12 : 0.118), top = y - h, sh = top + head * 1.3, hip = y - h * 0.47, lean = (o.lean ?? 0) * h, form = (/** @type {number} */ a) => (o.dark ? 0 : ((a - x) / w) * 0.8);
  const leg = (/** @type {number} */ e, /** @type {number} */ l) => { Q.poly([[x + e * w * 0.1 - (e < 0 ? w * 0.62 : 0), hip - 2], [x + e * w * 0.1 + (e > 0 ? w * 0.62 : 0), hip - 2], [x + e * w * 0.56 + w * 0.2, y - 1], [x + e * w * 0.56 - w * 0.24, y - 1]], T(l)); Q.rect(x + e * w * 0.56 - w * 0.28 + (e > 0 ? 0 : -1), y - 2, w * 0.62, 2, T(b - 1.2)); };
  if (o.skirt) { Q.rect(x - w * 0.5, y - h * 0.15, Math.max(2, w * 0.28), h * 0.15, T(b + 2.8)); Q.rect(x + w * 0.26, y - h * 0.15, Math.max(2, w * 0.28), h * 0.15, T(b + 2)); Q.poly([[x - w * 0.62, hip - 3], [x + w * 0.62, hip - 3], [x + w * 1.16, y - h * 0.15], [x - w * 1.1, y - h * 0.13]], (a) => T(b + 2.2 - form(a) - (Math.round(a - x) % 5 === 0 ? 0.8 : 0))); }
  else { leg(1, b - 0.5); leg(-1, b + 0.1); }
  // arms first, then the coat: shoulders that fall, a waist, its hem below the hip
  const arm = (/** @type {number} */ e, /** @type {number} */ l, up = false) => { const k = Math.max(2, Math.round(w * 0.42)); if (up) { Q.line(x + e * w * 0.9 + lean, sh + h * 0.03, x + e * w * 1.9 + lean, sh - h * 0.1, T(l), k); return; } Q.line(x + e * w * 0.92 + lean, sh + h * 0.03, x + e * w * 1.26 + lean * 0.6, sh + h * 0.2, T(l), k); Q.line(x + e * w * 1.26 + lean * 0.6, sh + h * 0.2, x + e * w * 1.1, hip + h * 0.05, T(l), k); Q.rect(x + e * w * 1.1 - 1, hip + h * 0.05, k, k, T(o.dark ? 1.2 : 6)); };
  arm(-1, b + 0.6); arm(1, b - 0.5, o.arm === 'up');
  Q.poly([[x - w * 0.3 + lean, sh - head * 0.24], [x + w * 0.3 + lean, sh - head * 0.24], [x + w * 0.96 + lean, sh + h * 0.035], [x + w * 0.74 + lean * 0.5, sh + h * 0.2], [x + w * 0.9, hip + (o.skirt ? 0 : h * 0.06)], [x - w * 0.9, hip + (o.skirt ? 0 : h * 0.06)], [x - w * 0.74 + lean * 0.5, sh + h * 0.2], [x - w * 0.96 + lean, sh + h * 0.035]], (a) => T(b + (o.skirt ? 2.4 : 0.7) - form(a)));
  if (!o.dark) { if (!o.skirt) { Q.poly([[x - w * 0.26, sh - 2], [x + w * 0.26, sh - 2], [x, sh + h * 0.13]], T(7)); Q.line(x, sh + h * 0.13, x, hip + h * 0.04, T(b - 0.6)); } else Q.rect(x - w * 0.4, sh - 1, w * 0.8, 2, T(7)); }
  // neck and head; the hair, or the hat and its shade on the brow
  const hx = x + lean * 1.3, hy = top + head * 0.56; Q.rect(hx - head * 0.17, hy + head * 0.3, head * 0.36, head * 0.5, T(o.dark ? 0.6 : 5)); Q.ellipse(hx, hy, head * 0.38, head * 0.52, (u) => T(o.dark ? 0.6 : 6.2 - u * 1.4));
  if (!o.dark && !o.blank && head > 7) { Q.put(hx - head * 0.16, hy, T(1.5)); Q.put(hx + head * 0.18, hy, T(1.5)); Q.rect(hx - head * 0.1, hy + head * 0.26, head * 0.24, 1, T(3.4)); }
  if (o.hat) { Q.rect(hx - head * 0.36, top - head * 0.16, head * 0.76, head * 0.34, T(b - 0.5)); Q.rect(hx - head * 0.68, top + head * 0.16, head * 1.4, Math.max(1, head * 0.1), T(b - 1)); if (!o.dark) Q.rect(hx - head * 0.34, top + head * 0.27, head * 0.7, 1, T(3.6)); }
  else Q.each(hx - head * 0.46, top - head * 0.04, head * 0.94, head * (o.skirt ? 0.9 : 0.5), (a, c) => { const u = (a + 0.5 - hx) / (head * 0.46), v = (c + 0.5 - hy) / (head * 0.58); return u * u + v * v > 1 || (v > -0.42 && Math.abs(u) < 0.7) ? -1 : T(o.dark ? 0.3 : 1.2 - u * 0.4); });
}
/**
 * What a photograph shows, in the tones of its print.
 * @param {number} w @param {number} h @param {any} [o] scene: 'house' | 'class' | 'pier' | 'portrait' | 'corridor'; people n; extra: who should not be there; gone: index of who is missing; far 0..1 how near the one in the back has come
 */
function snapshot(w, h, o = {}) {
  const Q = new Cel(w, h), R = o.ramp ?? PRINT_BW, T = (/** @type {number} */ l) => R[clamp(Math.round(l), 0, 8)], s = o.seed ?? 1, kind = o.scene ?? 'house', g = Math.round(h * 0.74);
  const grain = (/** @type {number} */ x, /** @type {number} */ y) => (valueNoise(x / 2.2, y / 2.2, s + 50) - 0.5) * 0.9;
  if (kind === 'portrait') { Q.each(0, 0, w, h, (x, y) => T(5.2 - Math.hypot(x / w - 0.3, y / h - 0.25) * 3.4 + grain(x, y))); portrait(Q, w * 0.5, h * 0.44, h * 0.56, R, o.face ?? {}); return Q; }
  if (kind === 'corridor') {
    const vx = w * 0.56, vy = h * 0.42;
    Q.each(0, 0, w, h, (x, y) => { const a = (x - vx) / w, b = (y - vy) / h, d = Math.max(Math.abs(a) * 1.35, Math.abs(b)), up = Math.abs(b) > Math.abs(a) * 1.35, z = 0.1 / Math.max(0.05, d); let l = 1 + d * 7.5; if (d < 0.1) l = 0.6; else if (up) l += b > 0 ? (Math.floor(z * 9) + Math.floor((a / d) * 3 + 9)) % 2 ? 0.9 : -0.2 : Math.abs(a / d) < 0.3 && (z * 7) % 1 < 0.5 ? 3 : 0.4; else l += (z * 5) % 1 < 0.28 && b > -0.3 * d ? -2 : 0.3; return T(l + grain(x, y)); });
    if (o.extra) small(Q, vx - w * 0.01 + w * 0.05 * (o.far ?? 0), vy + h * (0.13 + 0.4 * (o.far ?? 0)), h * (0.24 + 0.52 * (o.far ?? 0)), R, { dark: true, lean: 0.018 }); return Q;
  }
  // sky, a far line of trees, then the place
  Q.each(0, 0, w, h, (x, y) => T(y > g ? 4.2 + (y - g) / h * 2 - (valueNoise(x / 7, y / 2.5, s) > 0.6 ? 1 : 0) : 7 - (y / h) * 1.2 + (valueNoise(x / 40, y / 9, s + 2) > 0.66 ? 0.7 : 0) + grain(x, y) * 0.15));
  if (kind === 'pier') {
    Q.each(0, h * 0.5, w, g - h * 0.5, (x, y) => T(4 + (valueNoise(x / 14, y / 1.3, s + 4) > 0.6 ? 1.7 : 0) - (valueNoise(x / 20, y / 1.6, s + 5) > 0.7 ? 1.4 : 0))); Q.each(0, h * 0.43, w, h * 0.07, (x, y) => (y > h * 0.5 - h * 0.07 * valueNoise(x / 15, 1, s) ? T(3.4) : -1));
    Q.each(0, g, w, h - g, (x, y) => T((x + (y - g) * 0.4) % 9 < 1 ? 1.4 : 4.6 + (hash2(Math.floor((x + (y - g) * 0.4) / 9), 1, s) - 0.5) * 1.6 + grain(x, y))); for (let i = 0; i < 7; i++) Q.rect(i * w * 0.17 + 3, g - h * 0.2, 2, h * 0.2, T(1.6)); Q.rect(0, g - h * 0.2, w, 2, T(1.8)); Q.rect(0, g - h * 0.1, w, 1, T(2.2));
  } else {
    Q.each(0, h * 0.3, w, g - h * 0.3, (x, y) => (y > g - h * (0.2 + 0.24 * valueNoise(x / 13, 3, s)) ? T(2.6 + (valueNoise(x / 3, y / 3, s + 6) > 0.62 ? 1 : 0)) : -1));
    const hx = w * (kind === 'class' ? 0.06 : 0.2), hw = w * (kind === 'class' ? 0.88 : 0.5), ht = h * (kind === 'class' ? 0.16 : 0.34);
    Q.each(hx, ht, hw, g - ht, (x, y) => T(5.4 - ((y - ht) % 5 < 1 ? 1.3 : 0) - (x > hx + hw * 0.8 ? 1.3 : 0) + grain(x, y)));
    Q.poly([[hx - 5, ht + 1], [hx + hw * 0.3, h * (kind === 'class' ? 0.02 : 0.12)], [hx + hw * 0.72, h * (kind === 'class' ? 0.02 : 0.12)], [hx + hw + 5, ht + 1]], (x, y) => T(2 + (y % 3 < 1 ? 0.9 : 0) - (x > hx + hw * 0.7 ? 0.7 : 0)));
    const n = kind === 'class' ? 5 : 3, ww = hw / (n * 2.1); for (let i = 0; i < n; i++) { const x = hx + hw * ((i + 0.5) / n) - ww / 2, y = ht + h * 0.07, wh = h * 0.16, odd = o.extra && i === n - 1; Q.rect(x - 1, y - 1, ww + 2, wh + 2, T(7.4)); Q.rect(x, y, ww, wh, T(1)); if (odd) { const e = o.far ?? 1; Q.ellipse(x + ww * 0.5, y + wh * 0.46, ww * 0.2, wh * 0.17, T(2 + 4.4 * e)); Q.rect(x + ww * 0.22, y + wh * 0.66, ww * 0.56, wh * 0.34, T(2 + 1.6 * e)); } Q.line(x + ww / 2, y, x + ww / 2, y + wh, T(6.6)); Q.line(x, y + wh / 2, x + ww, y + wh / 2, T(6.6)); }
    if (kind === 'house') { Q.rect(hx + hw * 0.42, g - h * 0.2, w * 0.07, h * 0.2, T(1.4)); Q.rect(hx - 4, g - h * 0.23, hw + 8, 3, T(6)); for (let i = 0; i < 4; i++) Q.rect(hx + (hw * i) / 3 - 1, g - h * 0.22, 2, h * 0.22, T(6.6)); }
  }
  // (news: everything behind the people as pale as a press leaves it)
  if (o.news) Q.each(0, 0, w, h, (x, y) => { const c = Q.at(x, y), l = R.indexOf(c); return T(y > g ? 5.2 + l * 0.14 : l < 2.5 ? 3.4 : Math.min(8, l * 0.3 + 5.4)); });
  const n = o.people ?? 4, tall = kind === 'class' ? 0.46 : kind === 'pier' ? 0.6 : 0.44;
  for (let i = 0; i < n; i++) { if (i === o.gone) continue; const a = hash2(i, 1, s), child = kind === 'class' ? true : i % 3 === 2, x = w * (0.5 + ((i - (n - 1) / 2) / n) * (kind === 'class' ? 0.86 : 0.66)) + (a - 0.5) * 4, H2 = h * tall * (child ? 0.72 : 1) * (0.94 + 0.1 * a); small(Q, x, h * 0.9 + (i % 2) * 3, H2, R, { child, skirt: i % 2 === 1, hat: !child && i === 0, tone: 1.6 + a * 1.4 }); }
  return Q;
}
/** a picture onto a sheet, by its own px @param {Cel} C @param {Plane} P @param {Cel} Q @param {number} u @param {number} v @param {{ halftone?: number[], tint?: (c: number, u: number, v: number) => number }} [o] halftone [ink, paper]: dots as newspapers print them */
function mount(C, P, Q, u, v, o = {}) {
  for (let y = P.box[1]; y < P.box[3]; y++) for (let x = P.box[0]; x < P.box[2]; x++) {
    const [a, b] = P.uv(x, y), i = Math.floor(a - u), j = Math.floor(b - v); if (i < 0 || j < 0 || i >= Q.w || j >= Q.h) continue;
    let c = Q.c[j * Q.w + i]; if (c < 0 || C.at(x, y) < 0) continue;
    if (o.halftone) {
      // four flat inks, and dots on the slant only where a tone lies between two of them
      const l = clamp((lumaOf(c) / 255 - 0.08) / 0.76) * 3, f = Math.floor(l), g = l - f, dot = ((x + y) & 3) === 0 && ((x - y) & 3) === 0 ? 0.25 : ((x + y) & 1) === 0 ? 0.5 : 0.8;
      c = mixHex(o.halftone[0], o.halftone[1], Math.min(3, f + (g > dot ? 1 : 0)) / 3);
    }
    C.tint(x, y, o.tint ? o.tint(c, a, b) : c);
  }
}
/** px that differ between two cels, as runs to draw over the first [x, y, w, colour] @param {Cel} A @param {Cel} B */
function change(A, B) { const out = /** @type {number[][]} */ ([]); for (let y = 0; y < A.h; y++) for (let x = 0; x < A.w;) { const c = B.c[y * A.w + x]; if (c < 0 || A.c[y * A.w + x] === c) { x++; continue; } let e = x + 1; while (e < A.w && B.c[y * A.w + e] === c && A.c[y * A.w + e] !== c) e++; out.push([x, y, e - x, c]); x = e; } return out; }
const S_INK = { z: 0.4, at: true }, S_HAND = { z: 0.33, occ: 0 }, S_TOOL = { z: 0.36, occ: 0 };
/** focus: sharp from row y on, softer above it */
const focus = (/** @type {number} */ y, k = 9) => (/** @type {number} */ q) => (q < y ? Math.min(9, (y - q) / k) : 0);

// ======================================================================================================================================
// 1. A LETTER BEING WRITTEN. lines: what it says; kept: how many of them stand there already; ink; tool 'pen' | 'pencil'
CLOSEUPS.letter_written = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 74, y: 50, w: 262, h: 300, slope: -0.05, lean: 0.1, sy: 1 });
    table(C, { mat: 'walnut', y: 0, base: 3, turn: 0.35, seed: s, far: 190 });
    FAR.books(C, 372, 92, 1.1, s); FAR.ink(C, 306, 74, 1.1);
    const under = plane({ x: 96, y: 40, w: 262, h: 300, slope: -0.13, lean: 0.17 }); sheet(C, under, { base: 4.6, seed: s + 9, tone: 1.4, shadow: [5, 7, 0.5] });
    sheet(C, P, { ramp: o.ramp ?? STOCK.cream, base: 6, seed: s, folds: { v: [104, 206] }, fox: 7, tone: 1, stains: o.stains ?? [[238, 150, 19]] });
    const lines = o.lines ?? ['Dear Edith,', 'I have counted them again.', 'There are still seven', 'of us at the table.'], size = o.size ?? 1.62, lead = o.lead ?? 25, kept = o.kept ?? Math.max(0, lines.length - 1), v0 = 54, ink = inkOf(o.ink, 'blue');
    const S0 = script(P, lines.slice(0, kept), 20, v0, { size, lead, seed: s }), S = script(P, lines.slice(kept), 20, v0 + kept * lead, { size, lead, seed: s + kept });
    press(C, S0.px, ink); C.soften(focus(88, 11));
    // what somebody took off to write
    for (let a = 0; a < 90; a++) { const q = a / 14.3, x = 46 + Math.cos(q) * 10, y = 196 + Math.sin(q) * 7; C.shade(x + 2, y + 3, 0.5); C.put(x, y, Math.cos(q + 2.3) > 0.3 ? 0xe8d0a0 : 0xa8823f); C.put(x, y + 1, Math.cos(q + 2.3) > 0.3 ? 0xc9a46a : 0x6a4a24); }
        layAll(ctx, o, C);
    KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, ink), hand: handOf('write', { role: 'sailor', turn: 0.0, ...o, tool: o.tool ?? 'pen', k: 0.94 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 70, y: 30, radius: 330, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const k = stage(M, o, held(t), shot, 9), [x, y] = working(M.S, k, t);
    write(lit(r, o).style(S_INK), o.x, M.ink, k); cast(r, M.hand, x - 9 * sideOf(o), y + 8, o.x, 0.34); stamp(lit(r, o).style(S_HAND), M.hand, x, y, o.x); motes(r, t, o.x, seedOf(o));
  },
};

/** '#' in a typed line: gone over with a broad pen, in one pull @param {Cel} C @param {Plane} P @param {string} text @param {number} u @param {number} v @param {number} s */
function blot(C, P, text, u, v, s) { for (const m of text.matchAll(/#+/g)) { const a = u + widthOf(text.slice(0, m.index)) - 1, b = a + widthOf(m[0]) + 1; for (let i = a; i < b; i++) for (let j = -1; j < 10; j++) { if ((j < 0 || j > 8) && valueNoise(i / 4, j, s) > 0.5) continue; const [x, y] = P.at(i, v + j); C.tint(x, y, 0x17161a); C.mark(x, y); } } }

// 2. A TYPED REPORT, AND THE STAMP THAT CLOSES IT. org, title, lines ('#' letters: blacked out), stamp, ink of the stamp
CLOSEUPS.report_stamped = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 118, y: 18, w: 268, h: 330, slope: 0.045, lean: -0.06 });
    table(C, { mat: 'green', kind: 'plain', y: 0, base: 3, seed: s, far: 240 });
    const F = plane({ x: 92, y: 6, w: 318, h: 330, slope: 0.02, lean: -0.03 }); sheet(C, F, { ramp: STOCK.manila, base: 4.6, seed: s + 4, wear: 1.2, tone: 1.4, shadow: [7, 9, 0.55] });
    sheet(C, plane({ x: 126, y: 10, w: 268, h: 330, slope: 0.075, lean: -0.09 }), { base: 5.2, seed: s + 2, shadow: [3, 4, 0.4] });
    sheet(C, P, { ramp: STOCK.white, base: 6.2, seed: s, folds: { v: [168] }, tone: 0.7, fox: 3, wear: 0.9 });
    press(C, big(P, o.org ?? 'FAIRMOUNT HOSPITAL', 134, 22, 13, { style: 'carved', align: 'center', worn: 0.05 }), INK.black);
    print(C, P, [o.sub ?? 'OFFICE OF RECORDS'], 134, 42, { face: 'ui', align: 'center' }); const ru = (/** @type {number} */ v) => { for (let u = 18; u < 250; u++) { const [x, y] = P.at(u, v); if (hash2(u >> 2, v, s) > 0.1) C.tint(x, y, 0x4a4844); } }; ru(54); ru(56);
    const lines = o.lines ?? ['REPORT No. 114   NOV 9, 1961', '', 'The patient in bed 6 was seen', 'by three nurses at 02:10.', 'Bed 6 has been empty since', '########, when #### died.'];
    lines.forEach((/** @type {string} */ l, /** @type {number} */ i) => { print(C, P, [l.replace(/#/g, ' ')], 24, 70 + i * 15, { machine: true, worn: 0.18, seed: s }); blot(C, P, l, 24, 70 + i * 15, s); });
    print(C, P, [o.more ?? 'No further action required.'], 24, 74 + lines.length * 15 + 8, { machine: true, worn: 0.3, seed: s });
    // a clip, and what it has left on the sheet
    const clip = (/** @type {number} */ dx, /** @type {number} */ dy, /** @type {number} */ c) => { for (const q of [[[150, 8], [150, 46], [160, 46], [160, 2], [146, 2], [146, 38]]]) for (let i = 0; i + 1 < q.length; i++) C.line(q[i][0] + dx, q[i][1] + dy, q[i + 1][0] + dx, q[i + 1][1] + dy, c, 2); }; clip(-15, 3, 0x4a4438); clip(-18, 0, 0xa4aeb6);
    tin(C, 432, 196, s); C.soften(focus(46, 10)); const mark = big(plane({ x: 232, y: 214, w: 150, h: 40, slope: -0.16, lean: -0.1 }), o.stamp ?? 'CLOSED', 62, 7, 24, { style: 'block', align: 'center', worn: 0.2, seed: s }), Bx = plane({ x: 232, y: 214, w: 124, h: 38, slope: -0.16, lean: -0.1 });
    for (let u = 0; u < 124; u++) for (let v = 0; v < 38; v++) if ((u < 3 || v < 3 || u > 120 || v > 34) && valueNoise(u / 3, v / 3, s + 6) > 0.36) { const [x, y] = Bx.at(u, v); mark.push([Math.round(x), Math.round(y), 1, 0]); }
    layAll(ctx, o, C);
    const ink = inkOf(o.ink, 'red'), seen = new Set(), px = mark.filter(([x, y]) => { const k = y * 480 + x; if (seen.has(k)) return false; seen.add(k); return C.at(x, y) >= 0; });
    KEPT.set(keyOf(o), { clock: ctx.clock, mark: inked({ px: px.map((q) => [q[0], q[1], q[2] * 0.9, 0]), way: [], n: 1 }, C, ink), hand: stampHand(o) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 90, y: 20, radius: 320, color: o.light ?? 'head' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const k = stage(M, o, held(t), shot, 1.6, 2), b = lit(r, o);
    if (k >= 0.42) { b.style(S_INK); for (const q of M.mark) b.rect(o.x + q[0], q[1], q[2], 1, q[3]); }
    // waits over the sheet, comes down in three poses, rests, is pulled off
    if (k < 1) { const up = k < 0.3 ? 46 - Math.round(ease(k / 0.3) * -8) : k < 0.42 ? Math.round(54 * (1 - (k - 0.3) / 0.12)) : k < 0.62 ? 0 : Math.round(150 * ease((k - 0.62) / 0.38)), sway = k <= 0 ? Math.round(Math.sin(held(t) * 1.6) * 1.4) : 0; if (up < 150) { cast(r, M.hand, 294 + up * 0.4, 232 + up * 0.25, o.x, 0.36); stamp(b.style(S_HAND), M.hand, 292 + sway, 228 - up + sway, o.x); } }
    motes(r, t, o.x, seedOf(o));
  },
};
/** the tin of a stamp pad, open, its felt inked and worn where the stamp lands @param {Cel} C @param {number} x @param {number} y @param {number} s */
function tin(C, x, y, s) {
  const P = plane({ x, y, w: 92, h: 62, slope: 0.16, lean: -0.1 }), m = TOP.steel, T = (/** @type {number} */ l) => m[clamp(Math.round(l), 0, 8)]; C.poly([[x - 6, y + 10], [x + 92, y + 22], [x + 88, y + 82], [x - 10, y + 74]], 0x0a0e10);
  C.each(x - 10, y - 4, 60, 90, (a, b) => { const [u, v] = P.uv(a, b); if (u < 0 || v < 0 || u > 92 || v > 62) return -1; if (u < 2 || v < 2) return T(7); if (u < 5 || v < 5 || v > 58) return T(v > 58 ? 2 : 4); if (u < 7 || v < 7) return 0x14080a; const d = Math.hypot((u - 34) / 24, (v - 34) / 15) + 0.2 * valueNoise(u / 6, v / 6, s); return d < 1 ? (d < 0.85 ? 0x5c1f1e : 0x7a2824) : valueNoise(u / 2, v / 2, s + 1) > 0.8 ? 0xa03c34 : 0x8a2e28; });
}
/** a fist round the handle of a stamp, 0, 0 the middle of its foot @param {any} o */
function stampHand(o) {
  const { skin: s, sleeve, cuff } = wear(o), wood = P6([0x2a1810, 0x5c3a22, 0x946440, 0xc89a68]), steel = P6([0x1a1c22, 0x3c4048, 0x707882, 0xb0b8c0]);
  return sculpt([
    { p: [[-44, -4, 7, 0], [46, -12, 7, 0]], c: wood, b: 2.2 }, { p: [[-46, 3, 3.4, 4], [48, -5, 3.4, 4]], c: [0x24100e, 0x4c1414, 0x702020, 0x8a2420], b: 1.6 }, { p: [[0, -12, 9, 2], [-2, -24, 6, 2]], c: steel, b: 3 }, { p: [[-3, -26, 9, 3], [-6, -66, 11, 3], [-7, -78, 14, 4]], c: wood, b: 3 },
    { p: [[46, -66, 26, 2], [26, -56, 22, 4]], c: s, b: 2.6, k: 0.9 },
    { p: [[28, -36, 10, 6], [4, -33, 9, 16], [-16, -33, 7.6, 12]], c: s, b: 2.3 }, { p: [[30, -50, 11, 7], [4, -48, 10, 18], [-19, -46, 8.4, 13]], c: s, b: 2.5 }, { p: [[30, -65, 11.4, 8], [4, -64, 10.4, 19], [-20, -61, 8.6, 14]], c: s, b: 2.7 }, { p: [[32, -80, 11, 8], [8, -82, 10, 20], [-14, -78, 8.4, 16]], c: s, b: 2.9 },
    { p: [[36, -94, 13, 12], [10, -98, 10.4, 22], [-8, -94, 8.6, 21]], c: s, b: 3 },
    { p: [[62, -76, 27, 6], [70, -80, 27, 7]], c: cuff, b: 3.1, k: 0.7 }, { p: [[74, -82, 31, 8], [84, -88, 33, 9], [190, -150, 48, 12]], c: sleeve, b: 2.5, k: 1.1, f: 7 },
  ], (q) => { nail(q, s, -11, -96, -0.98, 0.1, 5, 3.6); for (const [x, y] of [[4, -48], [4, -64], [8, -82], [4, -33]]) { crease(q, s[2], [[x, y - 6], [x + 2, y], [x, y + 5]]); } });
}

// 3. A LINE STRUCK OUT OF A LEDGER. title, rows [date, entry, sum], strike: which row; ink
CLOSEUPS.ledger_struck = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: -46, y: 34, w: 404, h: 300, slope: -0.035, lean: 0.05 }), w = 404;
    table(C, { mat: 'oak', y: 0, base: 3, turn: -0.2, seed: s, far: 230 });
    FAR.glass(C, 438, 92, 1.1);
    // the far page falls away into the gutter on the right
    const B = plane({ x: -58, y: 26, w: 560, h: 320, slope: -0.035, lean: 0.05 }); sheet(C, B, { ramp: P9([0x1a0c0e, 0x35161a, 0x5c2226, 0x863430, 0xb0584a]), base: 3, seed: s + 1, shadow: [6, 8, 0.6], fox: 0, tone: 0 });
    for (let i = 4; i > 0; i--) sheet(C, plane({ x: -46 + i * 2, y: 34 - i, w: 404 + i * 2, h: 300, slope: -0.035, lean: 0.05 }), { base: 4 + (i % 2), seed: s + i, shadow: null, tone: 0.4 });
    sheet(C, plane({ x: 358, y: 20, w: 190, h: 320, slope: -0.02, lean: 0.05 }), { base: 5.4, seed: s + 8, shadow: null, lit: (u) => (u < 46 ? -3.4 * (1 - u / 46) : 0) });
    const inside = sheet(C, P, { base: 6, seed: s, tone: 1, fox: 9, stains: [[330, 40, 26]], shadow: null, bow: 0.3, lit: (u) => (u > w - 54 ? -3.2 * ((u - w + 54) / 54) ** 1.5 : 0) });
    const rule = (/** @type {number} */ u0, /** @type {number} */ v0, /** @type {number} */ u1, /** @type {number} */ v1, /** @type {number} */ c, k = 0.5) => { const n = Math.max(u1 - u0, v1 - v0); for (let i = 0; i < n; i++) { const [x, y] = P.at(lerp(u0, u1, i / n), lerp(v0, v1, i / n)); if (inside(Math.round(x), Math.round(y))) C.tint(x, y, mixHex(C.at(x, y), c, k)); } };
    const rows = o.rows ?? [['3 Mar', 'Coal, two sacks', '1.40'], ['3 Mar', 'Lamp oil', '0.65'], ['4 Mar', 'Room 9, one night', '2.00'], ['5 Mar', 'Milk and bread', '0.38'], ['5 Mar', 'New lock, Room 9', '3.10']], top = 64, lead = o.lead ?? 29, size = o.size ?? 1.5;
    for (let i = 0; i <= 9; i++) rule(50, top + i * lead, 400, top + i * lead, 0x5a7a8c, 0.42); for (const u of [122, 124, 318, 320]) rule(u, 20, u, 300, 0x9a3a34, 0.45); rule(50, 36, 400, 36, 0x3a3a3a, 0.6); rule(50, 38, 400, 38, 0x3a3a3a, 0.4);
    press(C, script(P, [o.title ?? 'Expenses, March 1911'], 128, 12, { size: 1.5, seed: s + 3 }).px, INK.sepia);
    const at = o.strike ?? 2; let y = 0;
    rows.forEach((/** @type {string[]} */ q, /** @type {number} */ i) => { const v = top + i * lead + lead - 8 * size - 3; q.forEach((z, j) => press(C, script(P, [z], j === 0 ? 62 : j === 1 ? 130 : 326, v, { size: j === 0 ? size * 0.86 : size, seed: s + i * 5 + j }).px, i % 3 === 1 ? INK.black : INK.sepia)); if (i === at) y = v + 5.4 * size; });
    const len = 134 + handWidth(rows[at]?.[1] ?? '', size), S = drawn(P, [[[126, y + 1], [170, y - 1], [len - 30, y + 1], [len, y]], [[len - 2, y + 4], [200, y + 3], [130, y + 5]]], { thick: 2, seed: s });
    C.soften(focus(80, 12));     layAll(ctx, o, C);
    KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, inkOf(o.ink, 'red')), hand: handOf('write', { role: 'businessman', turn: -0.16, ...o, tool: o.tool ?? 'pen', k: 0.94 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 250, y: 40, radius: 320, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) { const M = KEPT.get(keyOf(o)); if (!M) return; const k = stage(M, o, held(t), shot, 3.4, 1.5), [x, y] = working(M.S, k, t, [44, 30]); write(lit(r, o).style(S_INK), o.x, M.ink, k); cast(r, M.hand, x - 10 * sideOf(o), y + 9, o.x, 0.34); stamp(lit(r, o).style(S_HAND), M.hand, x, y, o.x); motes(r, t, o.x, seedOf(o), [160, 10, 260, 200]); },
};

// 4. A MARK ON A MAP. places [[name, u, v]] in px of the sheet (380 x 250), mark [u, v], ring px, note: written beside it; cross: false
CLOSEUPS.map_marked = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 20, y: 24, w: 430, h: 290, slope: 0.04, lean: 0.07 }), [mu, mv] = o.mark ?? [226, 118], ramp = STOCK.buff;
    table(C, { mat: 'walnut', y: 0, base: 2.6, turn: 0.5, seed: s, far: 220 });
    const in0 = sheet(C, P, { ramp, base: 6, seed: s, folds: { u: [108, 215, 322], v: [96, 192] }, tone: 0.8, fox: 6, stains: [[350, 60, 30]], wear: 1.1 });
    const high = (/** @type {number} */ u, /** @type {number} */ v) => { const d = Math.hypot(u - 330, (v - 70) * 1.2) / 150, e = Math.hypot(u - 90, (v - 220) * 1.1) / 130; return 0.55 * Math.exp(-d * d) + 0.42 * Math.exp(-e * e) + 0.42 * valueNoise(u / 74, v / 62, s + 1) + 0.12 * valueNoise(u / 24, v / 24, s + 2); };
    const river = (/** @type {number} */ v) => 168 + 46 * Math.sin(v / 52 + 0.6) + 18 * Math.sin(v / 19) + v * 0.16;
    for (let y = P.box[1]; y < P.box[3]; y++) for (let x = P.box[0]; x < P.box[2]; x++) {
      if (!in0(x, y)) continue; const [u, v] = P.uv(x, y); if (u < 10 || v < 10 || u > 420) continue;
      const c0 = C.at(x, y), h = high(u, v), q = Math.floor(h * 16), q1 = Math.floor(high(u + 1, v) * 16), q2 = Math.floor(high(u, v + 1) * 16), rv = Math.abs(u - river(v)), wood = valueNoise(u / 42, v / 42, s + 7) + (h - 0.4) * 0.3;
      let c = c0; if (wood > 0.62) { c = mixHex(c, 0x6c8458, 0.34); if (valueNoise(u / 2.6, v / 2.6, s + 8) > 0.8) c = mixHex(c, 0x3c5a3c, 0.4); }
      if (rv < 4.5) c = mixHex(c0, 0x4a7084, 0.66); else if (rv < 6) c = mixHex(c0, 0x264458, 0.55); else if (q !== q1 || q !== q2) c = mixHex(c, 0x7a4a2c, Math.max(q, q1, q2) % 4 === 0 ? 0.72 : 0.36);
      if (Math.round(u) % 72 === 40 || Math.round(v) % 72 === 30) c = mixHex(c, 0x3a4a5c, 0.22);
      if (c !== c0) C.tint(x, y, c);
    }
    const road = drawn(P, [[[10, 150], [60, 142], [104, 150], [150, 138], [192, 132], [226, 146], [268, 140], [300, 168], [360, 176], [424, 190]], [[226, 146], [232, 188], [214, 232], [220, 290]]], { thick: 2 }); press(C, road.px, 0x8a3a30);
    const rail = drawn(P, [[[10, 60], [90, 76], [160, 66], [260, 40], [330, 12]]], { thick: 1 }); press(C, rail.px, 0x2a2a30); rail.px.forEach((q, i) => { if (i % 7 === 0) press(C, [[q[0], q[1] - 1, 0.9], [q[0], q[1] + 1, 0.9], [q[0], q[1] + 2, 0.9]], 0x2a2a30); });
    for (const [u, v] of [[222, 150], [230, 138], [236, 150], [216, 140], [300, 160], [306, 172], [64, 136], [58, 148], [238, 156]]) { const [x, y] = P.at(u, v); for (let j = 0; j < 4; j++) for (let i = 0; i < 5; i++) C.tint(x + i, y + j, 0x26242a); }
    for (const [n, u, v, f] of o.places ?? [['HOLLOW', 242, 160, 'print'], ['ASHBY', 314, 176, 'print'], ['Old Mine', 52, 196, 'print'], ['St. Agnes', 40, 122, 'print'], ['1140', 336, 74, 'ui'], ['Mill Creek', 130, 232, 'print']]) print(C, P, [n], u, v, { face: f ?? 'print', worn: 0.1, seed: s });
    print(C, P, [o.sheet ?? 'SHEET 19 - HOLLOW & ASHBY'], 16, 14, { face: 'ui' });
    C.soften(focus(70, 13));
    const rr = o.ring ?? 27, ring = Array.from({ length: 30 }, (_, i) => { const a = -2.4 + (i / 26) * Math.PI * 2, q = rr * (1 + 0.05 * Math.sin(a * 2 + 1) + i * 0.004); return [mu + Math.cos(a) * q * 1.14, mv + Math.sin(a) * q * 0.9]; });
    const X = o.cross === false ? [] : [[[mu - 8, mv - 8], [mu + 9, mv + 9]], [[mu + 9, mv - 9], [mu - 8, mv + 8]]], S = drawn(P, [ring, ...X], { thick: 3, dry: 0.16, seed: s });
    const N = o.note === '' ? null : script(P, [o.note ?? 'not on any map'], mu + rr + 12, mv - 10, { size: 1.7, seed: s, thick: 1.5, dry: 0.08 });
    if (N) { const a = S.n / (S.n + N.n + 30), w = S.way, e = w[w.length - 1]; for (const q of S.px) q[3] *= a; for (const q of w) q[2] *= a; for (const q of N.px) S.px.push([q[0], q[1], q[2], 1 - (1 - a) * 0.95 * (1 - q[3])]); w.push([e[0], e[1] - 6, a + 0.01, 0]); for (const q of N.way) w.push([q[0], q[1], 1 - (1 - a) * 0.95 * (1 - q[2]), q[3]]); }
    layAll(ctx, o, C);
    KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, inkOf(o.ink, 'red')), hand: handOf('write', { role: 'policeman', turn: 0.12, ...o, tool: o.tool ?? 'red', k: 0.94 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 330, y: 30, radius: 330, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) { const M = KEPT.get(keyOf(o)); if (!M) return; const k = stage(M, o, held(t), shot, 7, 1.2), [x, y] = working(M.S, k, t, [46, 30]); write(lit(r, o).style(S_INK), o.x, M.ink, k); cast(r, M.hand, x - 10 * sideOf(o), y + 9, o.x, 0.34); stamp(lit(r, o).style(S_HAND), M.hand, x, y, o.x); motes(r, t, o.x, seedOf(o), [170, 10, 290, 180]); },
};

// ---- things that hang, turn and slide, drawn live ------------------------------------------------------------------------------------
/**
 * A flat thing on a string or a pin: its rows pushed aside by whole px, its width squeezed when it turns.
 * @param {any} b a styled batch @param {Sprite} s 0, 0 where it hangs @param {number} x @param {number} y @param {number} ox @param {number} lean px to the side per row @param {number} [turn] 1 its face, 0 its edge, < 0 mirrored
 * @param {number} [dim] 0..1 darker
 */
function hang(b, s, x, y, ox, lean, turn = 1, dim = 0) {
  const k = Math.max(0.02, Math.abs(turn)), q = s.runs; x = Math.round(x); y = Math.round(y);
  for (const r of q) for (let j = 0; j < r[3]; j++) {
    const Y = y + r[1] + j; if (Y < 0 || Y >= H) continue; const o = x + Math.round((r[1] + j) * lean);
    let a = o + Math.round(r[0] * k), e = o + Math.round((r[0] + r[2]) * k); if (e <= a) continue; if (a < 0) a = 0; if (e > W) e = W; if (e <= a) continue;
    b.rect(ox + a, Y, e - a, 1, dim ? dark(r[4], dim) : r[4]);
  }
}
/** a hand that writes: most bays of this file @param {any} r @param {number} t @param {any} o @param {any} shot @param {any} M @param {number} dur @param {{ delay?: number, away?: number[], motes?: number[] }} [q] */
function writes(r, t, o, shot, M, dur, q = {}) {
  const k = stage(M, o, held(t), shot, dur, q.delay ?? 1), [x, y] = working(M.S, k, t, q.away); write(lit(r, o).style(S_INK), o.x, M.ink, k);
  if (M.hand) { cast(r, M.hand, x - 10 * sideOf(o), y + 9, o.x, 0.34); stamp(lit(r, o).style(S_HAND), M.hand, x, y, o.x); } motes(r, t, o.x, seedOf(o), q.motes); return k;
}
/** the gloss of a print: a band of light that slides over it as it is tipped @param {any} r @param {number} ox @param {number[]} box x y w h @param {number} at 0..1 @param {number} [a] */
function gloss(r, ox, [x, y, w, h], at, a = 0.1) { if (!r.fx) return; r.fx.style({ blend: 'add', z: 0.39, lit: false, gain: 1 }); for (let j = 0; j < h; j += 2) for (const [g, n] of [[0, 26], [34, 7]]) { const c = Math.round(x - 60 + at * (w + 90) + g - j * 0.45), p = Math.max(x, c), e = Math.min(x + w, c + n); if (e > p) r.fx.rect(ox + p, y + j, e - p, 2, 0xb8c4cc, a); } }

// 5. A LINE COMING OUT OF A TYPEWRITER. kept: lines that stand there; line: the one being typed; speed: letters a second
CLOSEUPS.typewriter_line = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), iron = P9([0x0b0c10, 0x1b1e25, 0x363c46, 0x66707c, 0xa4aeb6]), P = plane({ x: 92, y: -96, w: 300, h: 244, slope: 0 });
    const T = (/** @type {number} */ l) => iron[clamp(Math.round(l), 0, 8)];
    table(C, { mat: 'walnut', kind: 'plain', y: 0, base: 1, seed: s }); C.each(0, 0, 480, 120, (x, y) => mixHex(0x17120f, 0x3a2718, clamp(1 - Math.hypot(x - 90, (y - 40) * 1.6) / 260)));
    FAR.books(C, 410, 92, 1.3, s); FAR.lamp(C, 36, 112, 1); C.soften(8); bokeh(C, [[20, 26, 22, 0xe8be70, 0.5], [60, 66, 11, 0xd8a85c, 0.34], [452, 24, 13, 0x6d84a8, 0.2]]);
    sheet(C, P, { ramp: STOCK.white, base: 6.2, seed: s, tone: 0.5, fox: 2, shadow: [10, 3, 0.5], lit: (_, v) => (v > 196 ? -3.4 * ((v - 196) / 46) ** 1.4 : 0) });
    const kept = o.kept ?? ['Night log. Keeper: J. Marsh', 'The lamp was lit at 17:40.', 'The boat left. Nobody was', 'aboard when it came back.'], line = o.line ?? 'Somebody is on the stairs.', lead = 17, v1 = 214;
    kept.forEach((/** @type {string} */ l, /** @type {number} */ i) => print(C, P, [l], 30, v1 - (kept.length - i) * lead, { machine: true, worn: 0.16, seed: s }));
    // the roller, its knob, the bail with two small rollers, the scale, the guide
    for (let y = 136; y < 186; y++) { const v = (y - 161) / 25, l = 2.6 - v * 2.2 + (v < -0.55 ? 1.2 : 0); for (let x = 34; x < 452; x++) C.put(x, y, T(l + (valueNoise(x / 60, y / 1.5, s) > 0.8 ? 0.8 : 0) - (hash2(x >> 2, y >> 1, s) > 0.97 ? 1 : 0)), 0, v * 0.8); }
    for (let y = P.box[1]; y < 143; y++) for (let x = 92; x < 392; x++) if (y > 133) C.put(x, y, STOCK.white[clamp(Math.round(5.4 - (y - 133) * 0.5), 0, 8)]);
    for (const [x0, x1] of [[6, 30], [456, 480]]) for (let y = 130; y < 194; y++) for (let x = x0; x < x1; x++) { const v = (y - 162) / 32; C.put(x, y, T(3 - v * 2.4 + ((y * 1.3 + (x === x0 ? 1 : 0)) % 6 < 2 ? -1.4 : 0.5)), 0, v); }
    C.rect(30, 158, 4, 8, T(6)); C.rect(452, 158, 4, 8, T(5));
    C.rect(36, 127, 412, 3, T(6.4)); C.rect(36, 130, 412, 1, T(1)); for (const x of [108, 372]) { C.each(x - 11, 120, 22, 17, (a, b) => T(3.4 - ((b - 128) / 8) * 2.4)); C.rect(x - 11, 120, 22, 1, T(6)); }
    C.each(34, 186, 418, 11, (x, y) => (y < 188 ? T(7) : T((x - 92) % 6 === 0 && y < 188 + ((x - 92) % 60 === 0 ? 7 : 3) ? 7.5 : 2))); 
    for (let x = 0; x < 480; x++) for (let y = 197; y < 270; y++) C.put(x, y, T(1.6 + (y < 200 ? 2.4 : 0) - (y - 200) * 0.02 + (valueNoise(x / 9, y / 9, s + 3) > 0.78 ? 0.5 : 0)));
    // the basket of type bars: a fan, out of focus toward us
    for (let i = 0; i < 29; i++) { const a = (i - 14) / 14, x1 = 240 + a * 74, x0 = 240 + a * 210; C.line(x1, 224 + Math.abs(a) * 12, x0, 274, T(i % 3 ? 3 : 4.4), 2); C.rect(x1 - 2, 219 + Math.abs(a) * 12, 5, 6, T(6.4 - (i % 2))); }
    C.rect(28, 205, 90, 15, 0x1a1512); press(C, big(plane({ x: 32, y: 208, w: 90, h: 12 }), o.maker ?? 'ALDERNEY', 41, 0, 9, { style: 'slab', align: 'center' }), 0xc09a52);
    const g = setLine(plane({ x: 92, y: v1 - 96, w: 300, h: 20 }), line, 30, 0, { machine: true, worn: 0.14, seed: s }), total = line.length;
    const S = { px: g.map((q) => [q[0], q[1], q[2], (q[3] + 0.5) / total]), way: [[0, 0, 0, 1]], n: 1 };
    layAll(ctx, o, C);
    KEPT.set(keyOf(o), { clock: ctx.clock, ink: inked(S, C, inkOf(o.ink)), total, line, v: v1 - 96, steel: iron });
  },
  lamp: (/** @type {any} */ o) => ({ x: 96, y: 24, radius: 330, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const n = M.total, k = stage(M, o, t, shot, n / (o.speed ?? 6.5), 0.8), b = lit(r, o), at = k * n, i = Math.floor(at), f = at - i, T = M.steel;
    write(b.style(S_INK), o.x, M.ink, (i + (f > 0.42 ? 0.9 : 0)) / n);
    // the type guide stands where the next letter falls; the bar flies up, strikes, drops
    const x = 92 + 30 + Math.min(i, n) * 7 + 3, y = M.v; b.style(S_TOOL);
    for (const e of [-1, 1]) { b.rect(o.x + x + (e < 0 ? -9 : 7), y + 2, 3, 24, T[6]); b.rect(o.x + x + (e < 0 ? -6 : 6), y + 2, 1, 24, T[2]); b.rect(o.x + x + (e < 0 ? -12 : 7), y + 26, 6, 26, T[4]); }
    b.rect(o.x + x - 12, y + 12, 25, 2, T[7]); b.rect(o.x + x - 12, y + 14, 25, 5, 0x24181a); b.rect(o.x + x - 12, y + 18, 25, 2, 0x5c2220);
    if (k > 0 && k < 1 && M.line[i] !== ' ') { const up = f < 0.16 ? 0.4 : f < 0.5 ? 1 : f < 0.66 ? 0.45 : 0; if (up) { const bx = lerp(240 + (hash2(i, 1, 3) - 0.5) * 130, x, up), by = lerp(226, y + 9, up); for (let a = 0; a < 46; a++) { const q = a / 46, X = Math.round(lerp(bx, 240 + (bx - x) * 1.2 + (hash2(i, 1, 3) - 0.5) * 80, q)), Y = Math.round(lerp(by, 252, q)); b.rect(o.x + X - 1, Y, 3, 3, T[q < 0.12 ? 7 : 4]); } b.rect(o.x + Math.round(bx) - 3, Math.round(by) - 4, 7, 9, T[6]); b.rect(o.x + Math.round(bx) - 3, Math.round(by) - 4, 7, 1, T[8]); } }
    motes(r, t, o.x, seedOf(o), [20, 0, 300, 120], 7);
  },
};

/** the fingers behind what a hand holds: seen past its lower edge @param {any} o */
function fingersBehind(o) { const { skin: s } = wear(o); return sculpt([{ p: [[70, 74, 34, 0], [40, 44, 24, 0]], c: s, b: 1.4 }, ...[[-34, 24, 11], [-12, 32, 12], [10, 40, 12.6], [32, 48, 12]].map(([x, y, q], i) => ({ p: [[x - 8, y - 22, q * 0.9, 2], [x, y, q, 5], [x + 26, y + 22, q * 1.1, 2]], c: s, b: 1.5 + i * 0.12 }))], () => {}); }

// 6. A PHOTOGRAPH IN A HAND. The thumb lies on a face, and slides off it. scene, people, caption
CLOSEUPS.photo_held = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 96, y: 30, w: 246, h: 190, slope: -0.07, lean: 0.07 }), old = o.old !== false;
    C.each(0, 0, 480, 270, (x, y) => mixHex(0x0e1014, 0x33251a, clamp(1 - Math.hypot(x - 400, (y - 20) * 1.3) / 330) * 0.8)); FAR.books(C, 30, 262, 2, s); FAR.papers(C, 420, 240, 1.3, s); C.soften(13); bokeh(C, [[424, 40, 26, 0xe8be70, 0.5], [378, 78, 13, 0xd8a85c, 0.36], [462, 104, 12, 0xb07a40, 0.3], [34, 40, 15, 0x6d84a8, 0.2]]);
    sheet(C, P, { ramp: old ? STOCK.cream : STOCK.white, base: 6.6, seed: s, tone: 0.8, fox: 3, shadow: null, wear: 1.3, rough: 0.35 });
    const Q = snapshot(222, 148, { scene: o.scene ?? 'house', people: o.people ?? 5, seed: s, ramp: old ? undefined : PRINT_COLD }); mount(C, P, Q, 12, 12);
    // a crease across one corner, and the gloss broken along it
    for (let i = 0; i < 60; i++) { const [x, y] = P.at(190 + i * 0.9 + (valueNoise(i / 5, 1, s) - 0.5) * 3, 6 + i * 0.62); C.tint(x, y, 0xd8ccb0); C.mark(x, y); C.shade(x, y + 1, 0.3); }
    press(C, script(P, [o.caption ?? 'Hollow House, 1913'], 30, 165, { size: 1.5, seed: s + 2 }).px, INK.sepia);
    layAll(ctx, o, C);
    const w = wear(o); KEPT.set(keyOf(o), { clock: ctx.clock, hand: handOf('hold', { ...o, k: 1.12 }), back: fingersBehind(o), w, box: [P.box[0] + 20, 46, 212, 136] });
  },
  lamp: (/** @type {any} */ o) => ({ x: 330, y: 40, radius: 290, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const k = ease(stage(M, o, held(t), shot, 2.4, 2.2)), T = held(t, 8), [fx, fy] = o.thumb ?? [243, 158];
    gloss(r, o.x, M.box, 0.5 + 0.34 * Math.sin(T * 0.55 + 0.8), 0.07); const X = fx + 68 * k + Math.round(Math.sin(T * 0.9)), Y = fy + 40 * k;
    stamp(lit(r, o).style({ z: 0.47, occ: 0 }), M.back, 300 + Math.round(Math.sin(T * 0.9)), 176, o.x); cast(r, M.hand, X - 5 * sideOf(o), Y + 6, o.x, 0.4); stamp(lit(r, o).style(S_HAND), M.hand, X, Y, o.x); motes(r, t, o.x, seedOf(o), [220, 10, 240, 160], 6);
  },
};

// 7. A PHOTOGRAPH IN WHICH SOMETHING CHANGES. scene 'corridor': somebody at its end comes nearer, steps of them; 'house': a face in a window; gone: n: one of the people is not there any more
CLOSEUPS.photo_changes = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 92, y: 24, w: 270, h: 214, slope: 0.05, lean: -0.05 }), scene = o.scene ?? 'corridor';
    table(C, { mat: 'oak', y: 0, base: 2.6, turn: -0.3, seed: s, far: 210 }); FAR.papers(C, 60, 90, 1.3, s); FAR.mug(C, 424, 84, 1.3, 0x5c6a74);
    sheet(C, plane({ x: 130, y: 54, w: 250, h: 200, slope: -0.12, lean: 0.1 }), { base: 4.2, seed: s + 5, tone: 1.4 });
    sheet(C, P, { ramp: STOCK.white, base: 6.4, seed: s, tone: 0.9, fox: 4, wear: 1, rough: 0.3, shadow: [6, 8, 0.6] });
    const list = o.gone !== undefined ? [{ gone: undefined }, { gone: o.gone }] : scene === 'corridor' ? [{}, { extra: true, far: 0 }, { extra: true, far: 0.25 }, { extra: true, far: 0.6 }, { extra: true, far: 1 }] : [{}, { extra: true, far: 0.35 }, { extra: true, far: 1 }];
    mount(C, P, snapshot(244, 168, { scene, people: o.people ?? 4, seed: s, ramp: PRINT_COLD, ...list[0] }), 13, 13); print(C, P, [o.date ?? 'FILE 7-C   11 OCT 1958   02:14'], 16, 190, { face: 'type', machine: true, seed: s });
    const mk = (/** @type {any} */ q) => { const D = new Cel(); D.c.set(C.c); mount(D, P, snapshot(244, 168, { scene, people: o.people ?? 4, seed: s, ramp: PRINT_COLD, ...q }), 13, 13); return D; };
    const steps = list.slice(1).map((q) => change(C, mk(q)));
    // (the clip over its edge, and the far side of the table)
    C.soften(focus(44, 9));
    for (const q of [[[292, 30], [292, 76], [304, 76], [304, 24], [288, 24], [288, 68]]]) for (let i = 0; i + 1 < q.length; i++) { C.line(q[i][0] + 2, q[i][1] + 3, q[i + 1][0] + 2, q[i + 1][1] + 3, 0x3a3a3c, 2); } for (const q of [[[292, 30], [292, 76], [304, 76], [304, 24], [288, 24], [288, 68]]]) for (let i = 0; i + 1 < q.length; i++) C.line(q[i][0], q[i][1], q[i + 1][0], q[i + 1][1], 0x9aa4ac, 2);
    layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, steps, box: [110, 40, 236, 160] });
  },
  lamp: (/** @type {any} */ o) => ({ x: 110, y: 30, radius: 320, color: o.light ?? 'head' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const n = M.steps.length, k = stage(M, o, t, shot, n * 2.1, 2), i = k >= 1 ? n : Math.floor(k * n + (k > 0 ? 0.999 : 0)), b = lit(r, o);
    // (somebody goes past the lamp, and after it the picture is another one)
    if (i > 0) { b.style({ z: 0.44, occ: 0 }); for (const q of M.steps[i - 1]) b.rect(o.x + q[0], q[1], q[2], 1, q[3]); }
    const f = k > 0 && k < 1 ? (k * n) % 1 : 1; if (f < 0.3 || (k <= 0 && !o.done)) { const u = k > 0 ? f / 0.3 : 0; if (k > 0) passing(r, o.x, lerp(520, -220, u), 180, 0.34); }
    gloss(r, o.x, M.box, 0.5 + 0.4 * Math.sin(held(t, 8) * 0.4), 0.05); motes(r, t, o.x, seedOf(o));
  },
};

// 8. THE FRONT PAGE OF A NEWSPAPER, and a pencil round one thing on it. paper, head [lines], date, caption, ring [u, v, ru, rv] in px of the page
CLOSEUPS.newspaper_ringed = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 44, y: 14, w: 400, h: 340, slope: -0.03, lean: 0.04 }), ramp = P9([0x2f2b25, 0x5d564a, 0x938a78, 0xbab09a, 0xd4cbb4]), ink = 0x24221f;
    table(C, { mat: 'walnut', y: 0, base: 2.4, turn: 0.2, seed: s, far: 200 }); for (let i = 3; i > 0; i--) sheet(C, plane({ x: 44 + i * 2, y: 14 + i, w: 400, h: 340, slope: -0.03 - i * 0.004, lean: 0.04 }), { ramp, base: 4.4 + (i % 2), seed: s + i, shadow: i === 3 ? [6, 8, 0.55] : null });
    sheet(C, P, { ramp, base: 6.3, seed: s, folds: { u: [200], v: [212] }, tone: 1.3, fox: 5, rough: 1.5, shadow: null, stains: [[330, 260, 30]] });
    press(C, big(P, o.paper ?? 'The Ashby Courier', 200, 10, 22, { style: 'flared', align: 'center', worn: 0.04, seed: s }), ink);
    const rule = (/** @type {number} */ u0, /** @type {number} */ u1, /** @type {number} */ v) => { for (let u = u0; u < u1; u++) { const [x, y] = P.at(u, v); C.tint(x, y, 0x4c463c); C.mark(x, y); } }; rule(12, 388, 38); rule(12, 388, 50); print(C, P, [o.date ?? 'MONDAY, OCTOBER 13, 1947'], 200, 41, { face: 'ui', align: 'center' }); print(C, P, ['No. 8,114'], 16, 41, { face: 'ui' }); print(C, P, ['5 CENTS'], 384, 41, { face: 'ui', align: 'right' });
    const head = o.head ?? ['FERRY FOUND', 'WITH TABLES LAID'], hh = o.headH ?? 23; let hv = 57; head.forEach((/** @type {string} */ l, /** @type {number} */ i) => { const g = big(P, l, 200, hv,  hh, { style: 'slab', align: 'center', worn: 0.05, seed: s + i, fit: 372, grow: 34 }); press(C, g, ink); hv += (g.length ? Math.max(...g.map((q) => P.uv(q[0], q[1])[1])) - hv : hh) + 6; });
    const v0 = Math.round(hv) + 4, pw = 176, ph = 120; mount(C, P, snapshot(pw, ph, { scene: o.scene ?? 'pier', people: o.people ?? 6, seed: s, face: o.face, news: true }), 112, v0 + 2, { halftone: [0x2e2b27, 0xc8bea6] });
    print(C, P, [o.caption ?? 'The crew on Friday. Six were hired.'], 112, v0 + ph + 6, { face: 'tiny' }); greek(C, P, 14, v0 + 4, 88, 36, { seed: s, lead: 5, k: 0.5 }); greek(C, P, 298, v0 + 4, 88, 36, { seed: s + 1, lead: 5, k: 0.5 }); greek(C, P, 112, v0 + ph + 17, 176, 12, { seed: s + 2, lead: 5, k: 0.5 });
    C.soften(focus(30, 10));
    const [mu, mv, ru, rv] = o.ring ?? [254, v0 + 82, 17, 34], S = drawn(P, [Array.from({ length: 38 }, (_, i) => { const a = -2.2 + (i / 30) * Math.PI * 2, q = 1 + 0.05 * Math.sin(a * 2) + i * 0.003; return [mu + Math.cos(a) * ru * q, mv + Math.sin(a) * rv * q]; })], { thick: 2, dry: 0.12, seed: s });
    layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, inkOf(o.ink, 'red')), hand: handOf('write', { role: 'guard', turn: -0.1, ...o, tool: o.tool ?? 'red', k: 0.94 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 330, y: 24, radius: 340, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) { const M = KEPT.get(keyOf(o)); if (M) writes(r, t, o, shot, M, 2.2, { delay: 1.8, away: [54, 40], motes: [180, 6, 280, 170] }); },
};

// 9. A BADGE ON ITS CORD, turning. org, name, job, no; back [lines]: what stands behind, in a hand
CLOSEUPS.badge_turns = {
  paint(ctx, o) {
    const s = seedOf(o), B = new Cel(), ramp = STOCK.white, w = 130, h = 184, P = plane({ x: 40, y: 20, w, h }), band = o.band ?? 0x2c4a5c;
    const side = (/** @type {boolean} */ front) => {
      B.c.fill(-1); sheet(B, P, { ramp, base: 6.2, seed: s + (front ? 0 : 3), tone: 0.5, fox: 0, round: 7, shadow: null, wear: 0.9, rough: 0.1 });
      if (front) {
        for (let v = 14; v < 34; v++) for (let u = 1; u < w - 1; u++) { const [x, y] = P.at(u, v); B.tint(x, y, mixHex(band, 0x0c1016, v > 31 ? 0.4 : 0)); }
        press(B, big(P, o.org ?? 'MERIDIAN LAB', w / 2, 19, 10, { style: 'block', align: 'center', fit: 116 }), 0xe0dccc);
        mount(B, P, snapshot(70, 82, { scene: 'portrait', seed: s, face: { hair: 'short', glasses: true, seed: s, ...(o.face ?? {}) } }), 10, 42); for (let v = 42; v < 124; v++) for (const u of [9, 80]) { const [x, y] = P.at(u, v); B.tint(x, y, 0x5c5a54); }
        print(B, P, ['ACCESS'], 88, 44, { face: 'ui' }); press(B, big(P, o.level ?? '4', 103, 58, 34, { style: 'fat', align: 'center' }), 0x8a2a24); print(B, P, ['LEVEL'], 90, 98, { face: 'ui' });
        print(B, P, [o.name ?? 'E. Harrow'], 10, 130, { face: 'bold' }); print(B, P, [o.job ?? 'NIGHT SHIFT'], 10, 144, { face: 'ui' }); print(B, P, [o.no ?? 'No. 0417'], 10, 156, { face: 'ui' });
        for (let u = 66; u < 120; u++) if (hash2(u, 1, s) > 0.45) for (let v = 154; v < 172; v++) { const [x, y] = P.at(u, v); B.tint(x, y, 0x24242a); }
      } else {
        for (let v = 16; v < 36; v++) for (let u = 0; u < w; u++) { const [x, y] = P.at(u, v); B.tint(x, y, 0x2a2826); } press(B, script(P, o.back ?? ['If you', 'find this,', 'do not use', 'my name.'], 14, 54, { size: 2.1, lead: 27, seed: s, thick: 1.5, tremble: 0.8 }).px, INK.blue);
      }
      // the slot, the clip through it
      B.rect(P.x + w / 2 - 11, P.y + 5, 22, 5, 0x0c0e12); B.rect(P.x + w / 2 - 6, P.y - 14, 12, 23, 0x8a949c); B.rect(P.x + w / 2 - 6, P.y - 14, 3, 23, 0xc4ccd0); B.rect(P.x + w / 2 + 4, P.y - 14, 2, 23, 0x4c545c); B.rect(P.x + w / 2 - 4, P.y - 4, 8, 3, 0x2c3036);
      return lift(B, 0, 0, 220, 230, P.x + w / 2, P.y - 14);
    };
    const C = new Cel(); C.each(0, 0, 480, 270, (x, y) => mixHex(0x0c1116, 0x2c3d48, clamp(1 - Math.hypot(x - 380, (y - 70) * 1.1) / 300) * 0.9));
    // lockers and a lit door, far behind
    for (let i = 0; i < 6; i++) { C.rect(20 + i * 44, 30, 40, 240, i === 3 ? 0x3c525c : 0x22323a); C.rect(20 + i * 44 + 8, 60, 22, 3, 0x141c22); C.rect(20 + i * 44 + 8, 68, 22, 3, 0x141c22); } C.rect(372, 20, 76, 250, 0x6c8c94); C.rect(384, 34, 52, 90, 0x7c9ca4); C.soften(13); bokeh(C, [[408, 66, 18, 0x9cc0c8, 0.3], [320, 44, 11, 0xb8d4dc, 0.3], [70, 40, 13, 0x8a2a24, 0.5], [456, 150, 12, 0xe8be70, 0.3]]); C.z.fill(zToByte(0.49));
    layAll(ctx, o, C); const front = side(true), back = side(false); KEPT.set(keyOf(o), { clock: ctx.clock, front, back });
  },
  lamp: (/** @type {any} */ o) => ({ x: 120, y: 50, radius: 320, color: o.light ?? 'fluor' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const T = held(t), k = stage(M, o, T, shot, 2.6, 2.4), b = lit(r, o), sw = Math.sin(T * 1.35) * 0.085 * (k > 0 && k < 1 ? 1.5 : 1), a = o.back === false ? 0 : ease(k) * Math.PI, wob = Math.cos(a + 0.16 * Math.sin(T * 0.8)), X = 196, S = Math.abs(wob) < 0.06 ? null : wob > 0 ? M.front : M.back;
    // (the cord: two bands from above to the clip)
    b.style({ z: 0.4, occ: 0 }); for (let y = 0; y < 34; y++) { const q = Math.round((34 - y) * 0.42), d = Math.round(y * sw * 0.6); b.rect(o.x + X - q - 3 + d, y, 6, 1, y % 4 < 2 ? 0x24465c : 0x1c384c); b.rect(o.x + X + q - 3 + d, y, 6, 1, y % 4 < 2 ? 0x1c384c : 0x142a3a); }
    b.style({ z: 0.36, occ: 0 }); const dx = Math.round(34 * sw * 0.6); if (S) hang(b, S, X + dx, 34, o.x, sw, Math.abs(wob), Math.abs(wob) < 0.4 ? 0.35 : Math.abs(wob) < 0.75 ? 0.14 : 0); else b.rect(o.x + X + dx - 1, 34, 3, 200, 0x6a6a64);
    motes(r, t, o.x, seedOf(o), [250, 20, 220, 200], 6);
  },
};

// 10. A TELEGRAM, its strips pasted on one by one. lines (capitals), no, from
CLOSEUPS.telegram_pasted = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 62, y: 20, w: 344, h: 236, slope: 0.035, lean: -0.05 }), ink = 0x2c3c34;
    table(C, { mat: 'green', kind: 'plain', y: 0, base: 2.8, seed: s }); FAR.ink(C, 438, 62, 1.2); sheet(C, plane({ x: 20, y: 8, w: 300, h: 200, slope: -0.1, lean: 0.12 }), { ramp: STOCK.manila, base: 4, seed: s + 3, tone: 1.3 });
    sheet(C, P, { ramp: STOCK.yellow, base: 6, seed: s, folds: { u: [172] }, tone: 1.1, fox: 5, wear: 1, rough: 1.4 });
    press(C, big(P, o.org ?? 'COAST TELEGRAPH', 172, 12, 19, { style: 'flared', align: 'center', worn: 0.05, seed: s }), ink); const rule = (/** @type {number} */ u0, /** @type {number} */ v0, /** @type {number} */ u1, /** @type {number} */ v1) => { const n = Math.max(u1 - u0, v1 - v0); for (let i = 0; i < n; i++) { const [x, y] = P.at(lerp(u0, u1, i / n), lerp(v0, v1, i / n)); C.tint(x, y, 0x4a5444); C.mark(x, y); } }; rule(12, 36, 332, 36); rule(12, 60, 332, 60); rule(112, 36, 112, 60); rule(226, 36, 226, 60);
    print(C, P, ['RECEIVED', o.time ?? '3:07 AM'], 18, 39, { face: 'ui', lead: 10 }); print(C, P, ['FROM', o.from ?? 'PORT ASHBY'], 118, 39, { face: 'ui', lead: 10 }); print(C, P, ['CLASS', o.cls ?? 'URGENT'], 232, 39, { face: 'ui', lead: 10 });
    const lines = o.lines ?? ['ARRIVED SAFE STOP', 'ALL WELL HERE STOP', 'WHO IS THE FOURTH MAN', 'IN THE BOAT'], lead = 34, strips = lines.map((/** @type {string} */ l, /** @type {number} */ i) => { const B = new Cel(), a = 0.035 + (hash2(i, 1, s) - 0.5) * 0.035, w = widthOf(l, 'type', 1) + 16, [X, Y] = P.at(20 + hash2(i, 2, s) * 10, 74 + i * lead), q = plane({ x: X, y: Y, w, h: 21, slope: a, lean: -0.05 }); sheet(B, q, { ramp: STOCK.white, base: 6.6, seed: s + i * 3, tone: 0.5, shadow: null, rough: 1.4, wear: 0.4 }); print(B, q, [l], 8, 6, { track: 1, machine: true, worn: 0.14, double: false, seed: s }); return { s: lift(B, 0, 0, 480, 270), x: X + w * 0.72, y: Y + 8, w }; });
    print(C, P, ['The company is not liable for errors in this message.'], 20, 222, { face: 'tiny' }); C.soften(focus(34, 9));     layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, strips, hand: handOf('flat', { ...o, k: 0.96 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 320, y: 24, radius: 330, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const n = M.strips.length, k = stage(M, o, held(t), shot, n * 2.1, 0.8), at = k * n, i = Math.min(n - 1, Math.floor(at)), f = k >= 1 ? 1 : at - i, b = lit(r, o);
    // each strip is carried in under the fingers, pressed, smoothed along
    for (let j = 0; j < i + (f > 0.34 || k >= 1 ? 1 : 0); j++) { const q = M.strips[j]; cast(r, q.s, 1, 2, o.x, 0.3, 0.45); stamp(b.style(S_INK), q.s, 0, 0, o.x); }
    const q = M.strips[i], inn = ease(f / 0.34), dx = f < 0.34 ? Math.round((1 - inn) * 210) : 0, dy = f < 0.34 ? Math.round((1 - inn) * -70) : 0; if (k > 0 && k < 1 && f < 0.34) { cast(r, q.s, dx + 5, dy + 8, o.x, 0.25); stamp(b.style(S_TOOL), q.s, dx, dy, o.x); }
    const sl = f < 0.34 ? 0 : f < 0.7 ? -Math.round(q.w * 0.45 * (1 - ease((f - 0.34) / 0.36))) : 0, out = k >= 1 || k <= 0 ? 1 : f > 0.74 ? ease((f - 0.74) / 0.26) : 0, hx = q.x + dx + (f >= 0.34 && f < 0.7 ? sl : 0) + out * 210, hy = q.y + dy - out * 64; if (hx < 470) { cast(r, M.hand, hx - 6 * sideOf(o), hy + 9, o.x, 0.32); stamp(b.style(S_HAND), M.hand, hx, hy, o.x); }
    motes(r, t, o.x, seedOf(o), [170, 10, 280, 170]);
  },
};

// 11. A CALENDAR ON A WALL: a leaf is torn off and falls. month, day (what is shown first), week, next { month, day, week }, note: in pencil on the next leaf
CLOSEUPS.calendar_torn = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 142, y: 62, w: 172, h: 186, slope: 0.012, lean: -0.01 });
    // the wall: old paper with a stripe, a lighter patch where something larger hung, a nail, the edge of a door
    C.each(0, 0, 480, 270, (x, y) => { const a = TOP.plaster, st = ((x + 7) % 34) < 3 ? 1 : ((x + 24) % 34) < 1 ? 0.6 : 0, patch = x > 334 && x < 420 && y > 26 && y < 150 ? 1 : 0; return mixHex(a[clamp(Math.round(3.4 - st + patch + (patch && (x < 337 || x > 417 || y < 29 || y > 147) ? 0.5 : 0) - (y < 40 + 70 * valueNoise(x / 15, 1, s + 2) * clamp((x - 20) / 30) * clamp((140 - x) / 30) ? 1 : 0) + (valueNoise(x / 3, y / 3, s + 1) > 0.9 ? 0.6 : 0)), 0, 8)], 0x5a5238, 0.3); });
    C.poly([[430, 0], [480, 0], [480, 270], [444, 270]], (x, y) => (x < 437 + y * 0.052 ? 0x6a5a40 : x < 442 + y * 0.05 ? 0x1c1610 : 0x3a2c1e)); C.line(376, 16, 376, 24, 0x1a1a1c, 2); C.put(375, 15, 0xa4a8a8); C.put(376, 15, 0x6c7076); C.soften((y) => 0);
    const back = plane({ x: 134, y: 24, w: 188, h: 232, slope: 0.012, lean: -0.01 }); sheet(C, back, { ramp: P9([0x1e140e, 0x45301f, 0x6e5034, 0x947048, 0xb89468]), base: 4, seed: s + 5, shadow: [8, 9, 0.55], tone: 0.6, fox: 0, wear: 1.4 }); press(C, big(back, o.shop ?? 'HARROW & SONS', 94, 10, 15, { style: 'flared', align: 'center', fit: 168 }), 0xc9a46a); print(C, back, [o.trade ?? 'LAMP OIL - ROPE - COFFINS'], 94, 29, { face: 'ui', align: 'center', ink: 0xb08c58 });
    const leaf = (/** @type {Cel} */ D, /** @type {any} */ q, /** @type {any} */ more) => { sheet(D, P, { ramp: STOCK.cream, base: 6.5, seed: s + 2, tone: 0.6, fox: 2, ...more }); press(D, big(P, String(q.month).toUpperCase(), 86, 12, 15, { style: 'slab', align: 'center' }), 0x7a2420); press(D, big(P, String(q.day), 86, 42, 92, { style: 'fat', align: 'center', worn: 0.02, fit: 150 }), q.red ? 0x8a2a24 : 0x221f20); press(D, big(P, String(q.week).toUpperCase(), 86, 148, 14, { style: 'block', align: 'center' }), 0x221f20); };
    const now = { month: o.month ?? 'October', day: o.day ?? 12, week: o.week ?? 'Sunday', red: o.red ?? true }, next = { month: now.month, day: typeof now.day === 'number' ? now.day + 1 : '13', week: 'Monday', ...(o.next ?? {}) };
    for (let i = 3; i > 0; i--) sheet(C, plane({ x: 142 + i, y: 62 + i * 2, w: 172, h: 186, slope: 0.012, lean: -0.01 }), { base: 3.6 + i % 2, seed: s + 20 + i, shadow: null });
    leaf(C, next, { shadow: null }); if (o.note !== '') press(C, script(P, [o.note ?? 'not again'], 82, 164, { size: 1.7, slant: 0.2, seed: s, thick: 1.5, dry: 0.1 }).px, INK.pencil);
    const D = new Cel(); leaf(D, now, { shadow: null }); const cut = (/** @type {number} */ x) => 64 + 5 * valueNoise(x / 7, 1, s + 7) + 2 * valueNoise(x / 2, 2, s + 8);
    for (let x = 130; x < 330; x++) for (let y = 56; y < 80; y++) { const c = D.at(x, y); if (c >= 0 && y < cut(x)) { C.put(x, y, c); D.c[y * 480 + x] = -1; } else if (c >= 0 && y < cut(x) + 1.5) D.tint(x, y, STOCK.cream[8]); }
    C.each(140, 55, 178, 8, (x, y) => [0x6c6a62, 0x8c8a80, 0x54524c, 0x3a3834][Math.min(3, (y - 55) >> 1)]); for (const x of [156, 228, 300]) { C.ellipse(x, 59, 3, 3, 0xb4b2a4); C.put(x, 59, 0x2a2a28); }
    layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, leaf: lift(D, 120, 50, 220, 210, 228, 64) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 250, y: 10, radius: 290, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const T = held(t), k = stage(M, o, T, shot, 2.4, 2.2), b = lit(r, o); if (k >= 1) { motes(r, t, o.x, seedOf(o)); return; }
    // its lower edge lifts in the draught; then it comes off along the wire, tips, and goes down past us
    const f = clamp((k - 0.28) / 0.72), g = clamp(k / 0.28), breathe = k <= 0 ? Math.max(0, Math.sin(T * 1.1)) * 0.05 : 0, x = 228 + Math.round(34 * ease(f) + 10 * Math.sin(f * 7)), y = 64 + Math.round(330 * f * f + g * 3), lean = breathe * 0.4 + g * 0.06 + f * 0.24 * Math.cos(f * 5), turn = 1 - 0.55 * Math.sin(f * 3.1);
    if (f <= 0) { const sh = Math.round(3 + 40 * breathe + g * 6); cast(r, M.leaf, x + sh, y + sh, o.x, 0.3, 0.45); }
    hang(b.style(f > 0 ? S_TOOL : S_INK), M.leaf, x, y, o.x, lean, turn, f * 0.25); motes(r, t, o.x, seedOf(o));
  },
};

// 12. A NOTEBOOK: tallies, a small drawing, and the pencil that goes on. lines, draws: 'door' | 'eye' | 'stairs'
CLOSEUPS.notebook_pencil = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 52, y: 24, w: 300, h: 300, slope: 0.07, lean: -0.1 }), pencil = 0x46464c;
    table(C, { mat: 'cloth', kind: 'plain', y: 0, base: 2.2, seed: s }); FAR.mug(C, 440, 74, 1.5, 0x6c5a48); sheet(C, plane({ x: 46, y: 18, w: 316, h: 320, slope: 0.07, lean: -0.1 }), { ramp: TOP.black, base: 3, seed: s, tone: 0.4, fox: 0, round: 9, shadow: [7, 9, 0.6] });
    for (let i = 2; i > 0; i--) sheet(C, plane({ x: 54 + i * 2, y: 26 + i, w: 300, h: 300, slope: 0.07, lean: -0.1 }), { base: 4.6, seed: s + i, shadow: null, round: 7 });
    sheet(C, P, { ramp: STOCK.cream, base: 6.1, seed: s, tone: 0.9, fox: 5, round: 8, shadow: null, stains: [[258, 64, 17]], wear: 0.8 });
    for (let v = 44; v < 290; v += 20) for (let u = 4; u < 296; u++) { const [x, y] = P.at(u, v); C.tint(x, y, mixHex(C.at(x, y), 0x6c8490, 0.36)); } for (let v = 2; v < 298; v++) { const [x, y] = P.at(42, v); C.tint(x, y, mixHex(C.at(x, y), 0x9a4a40, 0.42)); }
    for (let i = 0; i < 15; i++) { const [x, y] = P.at(12 + i * 19.5, 8); C.ellipse(x, y, 4, 4, 0x15151a); C.line(x - 1, y - 14, x + 2, y + 1, 0xa4aab0, 2); C.line(x + 1, y - 13, x + 4, y, 0x50565c); }
    const lines = o.lines ?? ['Steps down: 41', 'Steps up: 43', 'The door was open', 'I had the only key'], size = o.size ?? 1.7, kept = o.kept ?? lines.length - 1, v0 = 46; press(C, script(P, lines.slice(0, kept), 50, v0, { size, lead: 20, seed: s, slant: 0.1, dry: 0.08 }).px, pencil);
    const S = script(P, lines.slice(kept), 50, v0 + kept * 20, { size, lead: 20, seed: s + kept, slant: 0.1, dry: 0.08 });
    // tallies, five by five, in the margin of another day; the drawing
    const tally = []; for (let g = 0; g < 4; g++) for (let i = 0; i < 5; i++) { const a = 204 + g * 21, b = 180 + (g % 2); tally.push(i < 4 ? [[a + i * 4, b], [a + i * 4 - 1 + (hash2(g, i, s) > 0.5 ? 1 : 0), b + 13]] : [[a - 4, b + 11], [a + 15, b + 2]]); } press(C, drawn(P, tally, { thick: 1, seed: s }).px, pencil);
    const art = { door: [[[62, 218], [62, 148], [102, 146], [103, 219], [62, 219]], [[62, 148], [84, 156], [84, 230], [62, 219]], [[79, 192], [80, 196]], [[50, 220], [62, 219]], [[103, 219], [176, 218]], [[67, 158], [81, 162]], [[66, 222], [90, 236], [120, 240]]], eye: [Array.from({ length: 27 }, (_, i) => { const a = (i / 26) * 6.283; return [92 - 38 * Math.cos(a), 184 - 19 * Math.sin(a) * (1 - 0.35 * Math.abs(Math.cos(a)))]; }), ...[13, 12.4, 5, 3.4, 2].map((q, j) => Array.from({ length: 20 }, (_, i) => [92 + Math.cos(i * 0.36 + j) * q, 183 + Math.sin(i * 0.36 + j) * q])), ...[-3, -2, -1, 0, 1, 2, 3].map((i) => [[92 + i * 11, 164 + i * i * 1.5], [92 + i * 14, 154 + i * i * 2]])], stairs: [[[56, 228], [56, 216], [74, 216], [74, 203], [92, 203], [92, 190], [110, 190], [110, 177], [128, 177], [128, 164], [156, 164]], [[56, 178], [150, 118]]] }[/** @type {'door'} */ (o.draws ?? 'door')]; const A = drawn(P, art, { thick: 2, seed: s, dry: 0.16 }); press(C, A.px, pencil);
    const dark1 = []; for (let i = 0; i < 26; i++) { const u = 86 + (i % 13) * 1.3; dark1.push([[u, 156 + (i % 5)], [u - 1 + (i % 3), 214 - (i % 7)]]); } if ((o.draws ?? 'door') === 'door') press(C, drawn(P, dark1, { thick: 1, dry: 0.3, seed: s + 1 }).px, pencil);
    C.soften(focus(56, 9)); layAll(ctx, o, C);
    KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, pencil), hand: handOf('write', { role: 'miner', turn: 0.2, ...o, tool: o.tool ?? 'pencil', k: 0.9 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 340, y: 20, radius: 340, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) { const M = KEPT.get(keyOf(o)); if (M) writes(r, t, o, shot, M, 6, { motes: [180, 10, 280, 170] }); },
};

// 13. A CHILD'S DRAWING, being finished. family: how many stand by the house; title; tall: the last one (crayon black, taller than the house door)
CLOSEUPS.child_drawing = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 62, y: 16, w: 342, h: 262, slope: -0.05, lean: 0.06 });
    table(C, { mat: 'oak', y: 0, base: 3.4, turn: 0.1, seed: s, far: 230 }); FAR.papers(C, 440, 70, 1.1, s);
    sheet(C, P, { ramp: STOCK.white, base: 6.5, seed: s, tone: 0.7, fox: 2, folds: { u: [172] }, wear: 1, stains: [[300, 226, 15]] });
    const cr = (/** @type {number[][][]} */ st, /** @type {number} */ c, thick = 3, dry = 0.3) => press(C, drawn(P, st, { thick, dry, seed: s + c % 97 }).px, c), fillIn = (/** @type {number} */ u0, /** @type {number} */ v0, /** @type {number} */ u1, /** @type {number} */ v1, /** @type {number} */ c, step = 5) => { const p = []; for (let u = u0; u < u1; u += step) { p.push([u + 3 * hash2(u, 1, s), v0 + 4 * hash2(u, 2, s)], [u + step * 0.6 + 2 * hash2(u, 3, s), v1 - 5 * hash2(u, 4, s)]); } cr([p], c, 3, 0.42); };
    cr([[[10, 24], [50, 18], [110, 26], [180, 17], [250, 25], [330, 18]], [[330, 28], [240, 34], [150, 27], [70, 34], [12, 31]]], 0x4a78a4, 4, 0.4); cr([[[8, 232], [60, 228], [130, 234], [210, 229], [334, 233]], [[334, 240], [200, 238], [90, 242], [10, 238]]], 0x4c7c4c, 4, 0.34);
    const sun = []; for (let i = 0; i < 9; i++) { const a = i * 0.7 + 0.2; sun.push([[40 + Math.cos(a) * 20, 62 + Math.sin(a) * 19], [40 + Math.cos(a) * (30 + 5 * hash2(i, 1, s)), 62 + Math.sin(a) * (28 + 5 * hash2(i, 2, s))]]); } cr([Array.from({ length: 20 }, (_, i) => [40 + Math.cos(i * 0.37) * 14, 62 + Math.sin(i * 0.37) * 13]), ...sun], 0xd09a2c, 3, 0.2);
    fillIn(88, 114, 176, 226, 0xb8604c, 6); cr([[[84, 228], [85, 110], [180, 108], [181, 229]], [[76, 112], [130, 62], [188, 110], [76, 112]], [[152, 86], [152, 66], [163, 66], [163, 96]]], 0x7a2c28, 3, 0.16); cr([[[120, 228], [121, 178], [146, 178], [146, 228]]], 0x4a3424, 3, 0.1); cr([[[96, 128], [96, 148], [114, 148], [114, 128], [96, 128]], [[152, 128], [152, 148], [170, 148], [170, 128], [152, 128]], [[105, 128], [105, 148]], [[161, 128], [161, 148]]], 0x2c5474, 2, 0.1);
    const cols = [0x3a5a9c, 0xb03c50, 0x3c8058, 0xa0682c], man = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ h, /** @type {number} */ c, skirt = false) => { const q = h * 0.17; cr([Array.from({ length: 16 }, (_, i) => [u + Math.cos(i * 0.45 - 1) * q, v - h + q + Math.sin(i * 0.45 - 1) * q]), [[u, v - h + q * 2], [u, v - h * 0.36]], [[u - h * 0.24, v - h * 0.5], [u, v - h * 0.58], [u + h * 0.24, v - h * 0.52]], ...(skirt ? [[[u, v - h * 0.55], [u - h * 0.2, v - h * 0.26], [u + h * 0.2, v - h * 0.26], [u, v - h * 0.55]]] : []), [[u - h * 0.12, v], [u, v - h * 0.36], [u + h * 0.13, v]]], c, 3, 0.14); cr([[[u - q * 0.4, v - h + q * 0.8], [u - q * 0.35, v - h + q * 0.9]], [[u + q * 0.4, v - h + q * 0.8], [u + q * 0.42, v - h + q * 0.9]], [[u - q * 0.5, v - h + q * 1.3], [u, v - h + q * 1.6], [u + q * 0.5, v - h + q * 1.25]]], 0x2c2c30, 1, 0); };
    const fam = o.family ?? 3; for (let i = 0; i < fam; i++) man(200 + i * 27, 230 + (i % 2) * 2, [56, 50, 34, 30][i % 4], cols[i % 4], i % 2 === 1); press(C, script(P, [o.title ?? 'my famly'], 196, 42, { size: 2.9, slant: 0, seed: s, thick: 3, tremble: 1.3, dry: 0.2 }).px, 0x7a3c84);
    // the last one: no face, arms too long, gone over and over
    const u = o.tallAt ?? 304, h = o.tall ?? 150, v = 234, scr = Array.from({ length: 46 }, (_, i) => [u - 8 + 16 * ((i % 2) * 0.9 + 0.1 * hash2(i, 1, s)), v - h + 30 + (i / 45) * (h * 0.52)]), head = Array.from({ length: 34 }, (_, i) => [u + Math.cos(i * 0.9) * 12 * (i / 33), v - h + 14 + Math.sin(i * 0.9) * 14 * (i / 33)]);
    const S = drawn(P, [head, scr, [[u - 7, v - h + 36], [u - 21, v - h + 78], [u - 24, v - h + 116], [u - 30, v - h + 124]], [[u + 8, v - h + 36], [u + 22, v - h + 80], [u + 23, v - h + 118], [u + 30, v - h + 126]], [[u - 5, v - h * 0.3], [u - 8, v], [u - 14, v + 1]], [[u + 5, v - h * 0.3], [u + 7, v], [u + 14, v + 1]]], { thick: 4, dry: 0.2, seed: s });
    for (const [x, y, a, c] of [[28, 208, 0.7, 0xb03c50], [40, 236, -0.3, 0x3a5a9c]]) for (let i = -20; i < 20; i++) for (let j = -4; j < 4; j++) { const X = x + i * Math.cos(a) - j * Math.sin(a), Y = y + i * Math.sin(a) + j * Math.cos(a); C.put(X, Y, i > 14 && Math.abs(j) > 20 - i ? C.at(X, Y) : j < -1 ? mixHex(c, 0xffffff, 0.24) : j > 2 ? dark(c, 0.4) : i % 30 > -3 && Math.abs(i) < 9 ? 0xc8bea6 : c); }
    C.soften(focus(34, 9)); layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, inkOf(o.ink, 'black')), hand: handOf('write', { role: 'child', turn: -0.2, ...o, tool: o.tool ?? 'crayon', k: 0.78 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 120, y: 24, radius: 350, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) { const M = KEPT.get(keyOf(o)); if (M) writes(r, t, o, shot, M, 8, { delay: 1.2, away: [30, 34] }); },
};

// 14. THE SIGN ON THE GLASS OF A DOOR, turned round. front, back (two words each side), hours [lines]
CLOSEUPS.door_sign = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), wood = TOP.green;
    // through the glass: the street at night, soft; on it: old letters, a hand print, the wooden frame
    C.each(0, 0, 480, 270, (x, y) => mixHex(0x0c131c, 0x24384a, clamp(1 - Math.abs(y - 150) / 190) * 0.8)); for (let i = 0; i < 7; i++) { const x = i * 74 - 20; C.rect(x, 60 + 30 * hash2(i, 1, s), 60, 130, 0x0e141c); for (let j = 0; j < 3; j++) if (hash2(i, j, s + 4) > 0.5) C.rect(x + 10 + j * 17, 92 + 20 * hash2(j, i, s), 9, 13, 0xb08040); } C.rect(0, 190, 480, 80, 0x131a22); C.rect(60, 196, 90, 4, 0x6a5030); C.soften(9);
    bokeh(C, [[92, 92, 21, 0xe8be70, 0.44], [136, 120, 12, 0xd8a85c, 0.36], [372, 88, 17, 0x8a2a24, 0.5], [404, 126, 10, 0x8a2a24, 0.36], [300, 62, 9, 0x9ab4c8, 0.25]]);
    for (let i = 0; i < 46; i++) { const x = hash2(i, 1, s) * 400, y = hash2(i, 2, s) * 230; C.put(x, y, mixHex(C.at(x, y), 0xaabccc, 0.4)); if (hash2(i, 3, s) > 0.6) for (let j = 1; j < 7 + 14 * hash2(i, 4, s); j++) C.tint(x, y + j, mixHex(C.at(x, y + j), 0x8aa0b4, 0.2)); }
    C.z.fill(zToByte(0.49)); C.depth(0.48);
    const T = (/** @type {number} */ l) => wood[clamp(Math.round(l), 0, 8)]; C.each(404, 0, 76, 270, (x, y) => T(x < 407 ? 6 : x < 414 ? 3 : x < 417 ? 0.6 : 4 + (valueNoise(x / 2, y / 30, s) > 0.66 ? 0.8 : 0) - (valueNoise(x / 9, y / 12, s + 5) > 0.86 ? 1.6 : 0))); C.each(0, 232, 417, 38, (x, y) => T(y < 235 ? 6 : y < 242 ? 3 : y < 245 ? 0.6 : 3.6 + (valueNoise(x / 30, y / 2, s) > 0.66 ? 0.8 : 0) - (valueNoise(x / 12, y / 9, s + 5) > 0.86 ? 1.5 : 0)));
    C.ellipse(446, 168, 17, 17, (u, v) => (u * u + v * v > 0.8 ? 0x4a341e : [0x8a6a3b, 0xc9a46a, 0xe8d0a0][u + v < -0.5 ? 2 : u + v < 0.3 ? 1 : 0])); C.rect(442, 196, 8, 15, 0x0c0c0e); C.rect(428, 120, 36, 3, 0x8a6a3b); 
    print(C, plane({ x: 326, y: 181, w: 90, h: 60 }), o.hours ?? ['OPEN DAILY', 'EXCEPT FOR', 'THE WEEK OF', 'THE FAIR'], 0, 4, { face: 'ui', lead: 11, ink: 0xa8b0b0 });
    C.ellipse(214, 42, 12, 8, 0x3c4650); C.ellipse(213, 41, 9, 6, 0x6c7a86); C.ellipse(211, 39, 4, 2, 0xa8b8c4); C.ellipse(214, 48, 2.5, 3, 0xc4ccd0);
    const B = new Cel(), P = plane({ x: 60, y: 60, w: 210, h: 92 }), side = (/** @type {any} */ txt, /** @type {number} */ c, /** @type {number} */ k) => { B.c.fill(-1); sheet(B, P, { ramp: STOCK.buff, base: 6, seed: s + k, tone: 1, fox: 8, round: 8, shadow: null, wear: 1.6, rough: 0.3 }); for (let u = 5; u < 205; u++) for (let v = 5; v < 87; v++) if (u < 7 || u > 202 || v < 7 || v > 84) { if (valueNoise(u / 4, v / 4, s) > 0.24) { const [x, y] = P.at(u, v); B.tint(x, y, c); } } if (txt[1]) { press(B, big(P, txt[0], 105, 15, 15, { style: 'slab', align: 'center', worn: 0.1, seed: s + k, fit: 176 }), c); press(B, big(P, txt[1], 105, 38, 40, { style: 'slab', align: 'center', worn: 0.14, seed: s + k, fit: 180 }), c); } else press(B, big(P, txt[0], 105, 22, 50, { style: 'slab', align: 'center', worn: 0.14, seed: s + k, fit: 180 }), c); return lift(B, 0, 0, 300, 170, 165, 60); };
    layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, a: side(o.front ?? ['YES, WE ARE', 'OPEN'], 0x24483a, 0), b: side(o.back ?? ['SORRY, WE ARE', 'CLOSED'], 0x8a2a24, 1), hand: handOf('point', { ...o, k: 0.95 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 300, y: 20, radius: 300, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const T = held(t), k = stage(M, o, T, shot, 2.2, 2), q = clamp((k - 0.24) / 0.42), a = ease(q) * Math.PI, settle = k > 0.66 || k <= 0 ? 1 : 0, age = k >= 1 ? 1 : clamp((k - 0.66) / 0.34), sw = settle ? Math.sin(T * 5.2) * 0.07 * (k > 0 ? 1 - age * 0.8 : 0.14) : 0.03 * Math.sin(q * 9), c = Math.cos(a), b = lit(r, o), X = 214, Y = 92;
    b.style({ z: 0.46, occ: 0 }); for (const e of [-1, 1]) for (let y = 0; y < 48; y++) b.rect(o.x + X + Math.round(e * (y / 48) * 76 * Math.abs(c) + (y - 48) * sw * 0.3), 46 + y, 1, 1, y % 3 ? 0x8a7a5c : 0xb8a47c);
    const S = c > 0 ? M.a : M.b; if (Math.abs(c) > 0.07) { cast(r, S, X + 7, Y + 7, o.x, Math.abs(c) > 0.7 ? 0.3 : 0.1, 0.47); hang(b.style({ z: 0.42, occ: 0 }), S, X, Y, o.x, sw, Math.abs(c), Math.abs(c) < 0.5 ? 0.35 : Math.abs(c) < 0.85 ? 0.14 : 0); } else b.style({ z: 0.42, occ: 0 }).rect(o.x + X - 1, Y, 3, 92, 0x6a5d40);
    if (k > 0 && k < 1) { const u = k < 0.24 ? ease(k / 0.24) : k < 0.6 ? 1 : 1 - ease((k - 0.6) / 0.4), hx = lerp(470, 300 - 150 * ease(q), u), hy = lerp(330, 160, u); stamp(b.style(S_HAND), M.hand, hx, hy, o.x); }
    // rain on the other side of the glass
    for (let i = 0; i < 12; i++) { const x = Math.floor(hash2(i, 1, 5) * 396), y = Math.floor((hash2(i, 2, 5) * 260 + T * (34 + 50 * hash2(i, 3, 5)) * (Math.sin(T * 0.8 + i * 2) > -0.3 ? 1 : 0.98)) % 232); b.style({ z: 0.485, occ: 0 }); b.rect(o.x + x, y, 1, 2, 0x8aa4b8); b.rect(o.x + x, y - 5, 1, 5, 0x34485a); }
  },
};

// 15. A LINE ON A CHALKBOARD. lines; kept: how many stand there; rubbed: what was wiped away under them
CLOSEUPS.chalkboard_line = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 0, y: 0, w: 480, h: 270, slope: -0.035, lean: 0.01 }), ramp = TOP.board, chalk = 0xd2d2c6;
    C.each(0, 0, 480, 236, (x, y) => ramp[clamp(Math.round(3.2 + (valueNoise(x / 90, y / 26 + x / 200, s) > 0.56 ? 0.8 : 0) + (valueNoise(x / 130 + y / 90, y / 7, s + 1) > 0.66 ? 0.8 : 0) + (valueNoise(x / 2, y / 2, s + 3) > 0.88 ? 0.6 : 0)), 0, 8)]);
    // wiped words, still readable if one tries; older columns of sums at the left
    const ghost = script(P, o.rubbed ?? ['Do not say its name'], 54, 166, { size: 3.1, seed: s + 5, thick: 3, dry: 0.3 }); for (const [x, y] of ghost.px) { const c = C.at(x, y); if (c >= 0) { C.tint(x, y, mixHex(c, chalk, 0.17)); C.mark(x, y); } }
    for (let i = 0; i < 4; i++) { const x0 = 40 + i * 104, y0 = 158 + 10 * hash2(i, 1, s); for (let x = 0; x < 130; x++) for (let y = 0; y < 40; y++) { const a = valueNoise(x / 60, (y + x * 0.1) / 2.2, s + i); if (a > 0.6 && Math.abs(y - 20) < 20 * Math.sqrt(1 - ((x - 65) / 65) ** 2)) { const c = C.at(x0 + x, y0 + y); if (c >= 0) C.tint(x0 + x, y0 + y, mixHex(c, chalk, 0.07)); } } }
    const size = o.size ?? 2.9, lead = size * 13, lines = o.lines ?? ['Monday: 24 pupils', 'Today: 25 pupils', 'Who is new?'], kept = o.kept ?? lines.length - 1, opt = { size, lead, seed: s, slant: 0.1, thick: 3, dry: 0.26, tremble: 0.5 };
    press(C, script(P, lines.slice(0, kept), 66, 34, opt).px, chalk); const S = script(P, lines.slice(kept), 66, 34 + kept * lead, { ...opt, seed: s + kept });
    // the ledge, in front: wood, dust, ends of chalk, the felt
    C.each(0, 236, 480, 34, (x, y) => TOP.oak[clamp(Math.round(y < 239 ? 6.4 : y < 246 ? 4.6 - (valueNoise(x / 30, y / 2, s) > 0.7 ? 1 : 0) : 2.4 + (valueNoise(x / 40, y / 2, s) > 0.66 ? 0.7 : 0)), 0, 8)]); for (let i = 0; i < 240; i++) { const x = hash2(i, 1, s) ** 1.2 * 480; C.put(x, 239 + hash2(i, 2, s) * 6, 0xa8a89c); } for (const [x, w, c] of [[60, 22, 0xdcdcd0], [90, 9, 0xd0d0c6], [118, 15, 0xc08a84]]) { C.rect(x, 233, w, 6, c); C.rect(x, 237, w, 2, dark(c, 0.3)); C.rect(x, 233, w, 1, mixHex(c, 0xffffff, 0.3)); }
    C.rect(14, 214, 34, 8, 0x8a6a42); C.rect(14, 222, 34, 17, 0x3a3c40); for (let x = 14; x < 48; x += 3) C.rect(x, 222, 1, 17, 0x5c5e60); C.soften((y) => (y > 236 ? 2 : 0)); layAll(ctx, o, C);
    KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, chalk), hand: handOf('write', { role: 'priest', turn: -0.3, ...o, tool: 'chalk', k: 1.06 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 120, y: 40, radius: 340, color: o.light ?? 'day' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const k = writes(r, t, o, shot, M, 4.5, { delay: 1.2, away: [176, 64], motes: [30, 10, 320, 180] });
    // dust falls from the chalk while it touches
    if (k > 0 && k < 1) { const [x, y, d] = penAt(M.S, k), T = held(t, 15); if (d && r.fx) { r.fx.style({ blend: 'alpha', z: 0.37, lit: true, gain: 1 }); for (let i = 0; i < 6; i++) { const q = (T * 1.4 + i / 6) % 1; r.fx.rect(o.x + Math.round(x - 4 + 9 * hash2(i, Math.floor(T * 1.4 + i / 6), 3)), Math.round(y + 4 + q * 34), 1, 1, 0xc8c8bc, 0.6 * (1 - q)); } } }
  },
};

// 16. A RAILWAY TICKET, and the clip that bites it. from, to, no, cls, price; over: the letter printed across it
CLOSEUPS.ticket_clipped = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 84, y: 66, w: 262, h: 138, slope: -0.06, lean: 0.04 }), ramp = STOCK.buff, ink = 0x26221e;
    C.each(0, 0, 480, 270, (x, y) => mixHex(0x0b0e13, 0x2c2a2a, clamp(1 - Math.hypot(x - 120, (y - 40) * 1.4) / 360))); // a coach at night: the window, seats
    C.rect(250, -8, 200, 130, 0x1c2c3c); C.rect(250, 70, 200, 12, 0x131c26); C.rect(244, 118, 212, 8, 0x4a3422); C.poly([[20, 270], [34, 110], [150, 100], [170, 270]], 0x3c1c1e); C.poly([[300, 270], [310, 176], [450, 170], [470, 270]], 0x34181a); C.soften(12); bokeh(C, [[40, 36, 24, 0xe8be70, 0.5], [300, 40, 12, 0xb8ccd8, 0.34], [356, 56, 9, 0xe8be70, 0.3], [418, 34, 14, 0x8a2a24, 0.5]]); C.z.fill(zToByte(0.49)); const night = C.c.slice();
    const on = sheet(C, P, { ramp, base: 6, seed: s, tone: 0.9, fox: 6, wear: 1.4, rough: 0.35, shadow: null, round: 3, cut: o.used ? 14 : 0 });
    // half of it another colour, the guard's letter over all, then the print
    for (let v = 1; v < 137; v++) for (let u = 1; u < 261; u++) { const [x, y] = P.at(u, v); if (u > 176 && u < 196) C.tint(x, y, mixHex(C.at(x, y), 0xa03a30, 0.5)); }
    press(C, big(P, o.over ?? 'R', 131, 26, 84, { style: 'fat', align: 'center', worn: 0.12, seed: s }).map((q) => [q[0], q[1], 0.3]), 0xa03a30);
    press(C, big(P, o.line ?? 'NORTH COAST RAILWAY', 131, 10, 12, { style: 'block', align: 'center', fit: 226, track: 1 }), ink); print(C, P, [o.cls ?? 'THIRD CLASS', 'SINGLE'], 14, 25, { face: 'ui', lead: 10 }); print(C, P, [o.price ?? '4s 2d'], 246, 31, { face: 'type', align: 'right' });
    press(C, big(P, o.from ?? 'PORT ASHBY', 131, 52, 15, { style: 'slab', align: 'center', worn: 0.03, seed: s, fit: 200 }), ink); print(C, P, ['TO'], 131, 70, { face: 'type', align: 'center' }); press(C, big(P, o.to ?? 'HOLLOW', 131, 83, 21, { style: 'slab', align: 'center', worn: 0.03, seed: s + 1, fit: 228 }), ink);
    print(C, P, [o.no ?? '00013'], 16, 118, { face: 'type', track: 1, machine: true, seed: s }); print(C, P, [o.no ?? '00013'], 246, 118, { face: 'type', track: 1, align: 'right', machine: true, seed: s }); print(C, P, [o.date ?? '31 NOV 1926'], 131, 119, { face: 'ui', align: 'center' });
    const hole = new Cel(), [hx, hy] = P.at(o.bite ?? 246, 96); for (let j = -9; j <= 9; j++) for (let i = -8; i <= 30; i++) if ((i > 0 && Math.abs(j) < 7) || i * i + j * j < 50) { const X = Math.round(hx + i), Y = Math.round(hy + j); if (on(X, Y)) hole.put(X, Y, i * i + j * j > 40 && i < 1 ? STOCK.buff[3] : night[Y * 480 + X]); }
    const q = lift(hole, 0, 0, 480, 270); layAll(ctx, o, C); const steel = P9([0x12141a, 0x2a2f37, 0x59626c, 0x98a2aa, 0xdce2e4]);
    const jaw = (/** @type {number} */ e) => sculpt([{ p: [[0, e * 7, 7, 4], [40, e * 12, 9, 6], [78, e * 15, 12, 8]], c: steel, b: 3.2 }, { p: [[78, e * 15, 10, 8], [150, e * 46 + 10, 10, 6], [240, e * 74 + 40, 11, 4]], c: steel, b: 3 }, ...(e > 0 ? [{ p: [[76, 0, 13, 16], [78, 0, 13, 16]], c: steel, b: 4 }] : [])], (g) => { if (e > 0) for (let a = 0; a < 20; a++) g.set(76 + Math.cos(a / 3.2) * 5, Math.sin(a / 3.2) * 5, steel[1]); });
    KEPT.set(keyOf(o), { clock: ctx.clock, hole: q, up: jaw(-1), low: jaw(1), at: [hx, hy], hand: handOf('hold', { role: o.holder ?? o.role ?? 'researcher', k: 1.05 }), behind: fingersBehind({ role: o.holder ?? o.role }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 90, y: 30, radius: 330, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const T = held(t), k = stage(M, o, T, shot, 2.3, 2), b = lit(r, o), [hx, hy] = M.at, rock = Math.round(Math.sin(T * 7.3) * 0.7);
    if (k > 0.5) stamp(b.style({ z: 0.42, occ: 0 }), M.hole, 0, 0, o.x); { const q = flip(M.hand); M.flip ??= q; M.flipB ??= flip(M.behind); }
    stamp(b.style({ z: 0.475, occ: 0 }), M.flipB, 110, 176, o.x); cast(r, M.flip, 112, 178 + rock, o.x, 0.3); stamp(b.style(S_HAND), M.flip, 106, 172 + rock, o.x);
    const inn = k < 0.4 ? ease(k / 0.4) : k < 0.66 ? 1 : 1 - ease((k - 0.66) / 0.34), dx = Math.round((1 - inn) * 250), bite = k < 0.42 ? 9 : k < 0.5 ? 4 : k < 0.58 ? 0 : 8, X = hx + 6 + dx, Y = hy + Math.round((1 - inn) * 30);
    if (dx < 246) { stamp(b.style({ z: 0.475, occ: 0 }), M.low, X, Y + bite * 0.6, o.x); cast(r, M.up, X + 4, Y - bite + 6, o.x, 0.35); stamp(b.style(S_TOOL), M.up, X, Y - bite, o.x); }
    // (lights of a station go by behind the window; the piece falls)
    if (r.fx) { r.fx.style({ blend: 'add', z: 0.48, lit: false, gain: 1 }); const u = (T * 90) % 900; for (const q of [0, 60, 74]) { const x = Math.round(460 - u + q * 2); if (x > 252 && x < 436) for (const [d, a] of [[0, 0.12], [5, 0.1]]) r.fx.rect(o.x + x + d, 20 + d, 26 - d * 2, 44 - d * 2, 0xe8be70, a); } }
    if (k > 0.5 && k < 0.8) { const f = (k - 0.5) / 0.3; b.style(S_TOOL).rect(o.x + Math.round(hx + 8 - f * 12), Math.round(hy + 6 + f * f * 200), 7 - Math.round(3 * Math.abs(Math.sin(f * 12))), 6, STOCK.buff[6]); }
  },
};

// 17. A PAGE OF A BOOK: a line is underlined, and a draught lifts the corner. head, lines [], mark: which line; no: the page
CLOSEUPS.book_underlined = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 96, y: 18, w: 268, h: 330, slope: -0.02, lean: 0.03 }), ramp = STOCK.cream, ink = 0x2a2521;
    table(C, { mat: 'cloth', kind: 'plain', y: 0, base: 1.6, seed: s }); C.each(0, 0, 480, 270, (x, y) => (valueNoise((x + y * 0.3) / 26, (y - x * 0.2) / 20, s + 9) > 0.55 && (x + y) % 3 < 2 ? 0x3c2028 : -1));
    const back = plane({ x: -190, y: 8, w: 288, h: 330, slope: 0.02, lean: 0.03 }); sheet(C, plane({ x: 90, y: 10, w: 290, h: 330, slope: -0.02, lean: 0.03 }), { ramp: P9([0x120e14, 0x241a24, 0x3e2c38, 0x5c4450, 0x7c606a]), base: 3, seed: s, shadow: [7, 9, 0.6], tone: 0.2, fox: 0 });
    for (let i = 5; i > 0; i--) sheet(C, plane({ x: 96 + i * 2, y: 18 - i * 0.5, w: 268, h: 330, slope: -0.02, lean: 0.03 }), { base: 3.6 + (i % 2) * 1.4, seed: s + i, shadow: null, rough: 0.3, tone: 0 });
    sheet(C, back, { base: 5.2, seed: s + 7, shadow: null, lit: (u) => (u > 230 ? -3.6 * ((u - 230) / 58) ** 1.4 : 0) }); greek(C, back, 120, 30, 130, 34, { seed: s + 2, lead: 7, k: 0.45 });
    sheet(C, P, { ramp, base: 6.1, seed: s, tone: 0.8, fox: 7, rough: 0.5, shadow: null, stains: o.stains ?? [[214, 196, 22]], lit: (u) => (u < 50 ? -3.8 * (1 - u / 50) ** 1.5 : u > 60 && u < 120 ? 0.5 : 0) });
    press(C, big(P, o.head ?? 'CHAPTER NINE', 142, 22, 13, { style: 'flared', align: 'center', fit: 200 }), ink); for (let u = 118; u < 168; u++) { const [x, y] = P.at(u, 41); C.tint(x, y, 0x5c4a3c); C.mark(x, y); }
    const lines = o.lines ?? ['When the ninth guest sat', 'down, the clock in the hall', 'struck thirteen. Nobody', 'looked up. They had been', 'told not to count aloud,', 'and so they did not ask', 'who had set the table', 'for him.'], v0 = 56, lead = o.lead ?? 20, at = o.mark ?? 4;
    lines.forEach((/** @type {string} */ l, /** @type {number} */ i) => print(C, P, [l], i ? 40 : 50, v0 + i * lead, { face: 'print', worn: 0.08, seed: s + i, track: 1 })); print(C, P, [String(o.no ?? 131)], 250, 24, { face: 'print', align: 'right' });
    const w = widthOf(lines[at], 'print', 1), y = v0 + at * lead + 12, S = drawn(P, [[[38, y], [90, y + 1], [140, y - 1], [40 + w, y + 1]], [[40 + w, y + 4], [120, y + 3], [40, y + 4]], ...(o.exclaim === false ? [] : [[[26, y - 14], [25, y - 4]], [[25, y + 1], [25, y + 2]]])], { thick: 2, seed: s, dry: 0.12 });
    C.soften(focus(40, 10));
    // a ribbon, and a pressed leaf that somebody kept there
    for (let y2 = 120; y2 < 270; y2++) { const x = 104 + 5 * Math.sin(y2 / 24) + (y2 - 120) * 0.12; for (let i = 0; i < 6; i++) C.put(x + i, y2, i < 1 ? 0xb0443a : i > 4 ? 0x4c1414 : 0x8a2420); }
    layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, INK.pencil), hand: handOf('write', { role: 'oldWoman', turn: 0.1, ...o, tool: o.tool ?? 'pencil', k: 0.92 }), P });
  },
  lamp: (/** @type {any} */ o) => ({ x: 340, y: 26, radius: 340, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; writes(r, t, o, shot, M, 2.8, { delay: 1.6, away: [130, 96], motes: [180, 10, 280, 170] });
    // the corner of the page: three poses of a lift
    const T = held(t, 8), q = Math.max(0, Math.sin(T * 0.9) + 0.35 * Math.sin(T * 2.3) - 0.2), n = Math.round(14 + 16 * q), b = lit(r, o).style({ z: 0.41, occ: 0 }), [x0, y0] = M.P.at(268, 0); for (let i = 0; i < n; i++) { b.rect(o.x + Math.round(x0 - n + i * 0.3), Math.round(y0 + i), Math.max(1, Math.round((n - i) * 0.9)), 1, STOCK.cream[i < 2 ? 3 : 5 + (i % 5 === 0 ? 1 : 0)]); }
    if (r.fx) { r.fx.style({ blend: 'alpha', z: 0.45, lit: false, gain: 1 }); for (let i = 0; i < n; i++) r.fx.rect(o.x + Math.round(x0 - n - 3), Math.round(y0 + i + 2), Math.max(1, n - i), 1, 0x05070b, 0.18); }
  },
};

// 18. AN ENVELOPE, slit along the top; what is in it comes out. to [lines], post: the mark; inside [lines]: large, on the sheet
CLOSEUPS.envelope_opened = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 70, y: 122, w: 320, h: 190, slope: 0.05, lean: -0.03 }), ramp = STOCK[/** @type {'cream'} */ (o.stock ?? 'manila')];
    table(C, { mat: 'walnut', y: 0, base: 2.8, turn: -0.3, seed: s, far: 220 }); FAR.books(C, 60, 78, 1.2, s); FAR.ink(C, 420, 78, 1.2); C.soften(focus(150, 15));
    // a knife that was used
    for (let i = 0; i < 128; i++) { const x = 398 + i * 0.28, y = 262 - i * 1.02, w = i < 46 ? 6 : 5 * (1 - (i - 46) / 84) ** 0.5; for (let j = -w; j < w; j++) { C.shade(x + j + 5, y + 5, 0.4); } for (let j = -w; j < w; j++) C.put(x + j, y, i < 46 ? [0x5c3a22, 0x946440, 0x2a1810][j < -2 ? 0 : j < 2 ? 1 : 2] : i < 49 ? 0xc9a46a : j < 0 ? 0xb0b8c0 : 0x59626c); }
    shadow(C, P.box, (x, y) => { const [u, v] = P.uv(x, y); return u > 0 && v > 0 && u < P.w && v < P.h; }, 6, 8, 0.55);
    sheet(C, plane({ x: 70, y: 114, w: 318, h: 30, slope: 0.05, lean: -0.03 }), { ramp, base: 2.4, seed: s + 1, shadow: null, rough: 1 });                              // its back, inside
    const front = new Cel(); sheet(front, P, { ramp, base: 5.6, seed: s, tone: 0.9, fox: 4, shadow: null, torn: 't', wear: 1.1, folds: { v: [] } });
    for (const [a, b2] of [[[0, 190], [150, 84]], [[320, 190], [170, 84]]]) for (let i = 0; i < 170; i++) { const [x, y] = P.at(lerp(a[0], b2[0], i / 170), lerp(a[1], b2[1], i / 170)); front.tint(x, y, ramp[6]); front.tint(x, y + 1, ramp[4]); }
    press(front, script(P, o.to ?? ['Mr. T. Vale', 'Keeper\u0027s House', 'Skerry Point'], 96, 50, { size: 2, lead: 27, seed: s, thick: 1.4 }).px, INK.black);
    // the stamp: teeth, a lighthouse on it; the post mark over it
    const Q = plane({ x: P.at(258, 20)[0], y: P.at(258, 20)[1], w: 42, h: 52, slope: 0.07, lean: -0.05 }); sheet(front, Q, { ramp: STOCK.white, base: 6, seed: s, tone: 0, fox: 0, rough: 0, shadow: [1, 2, 0.3], shape: (u, v) => !((u < 2 || u > 40 || v < 2 || v > 50) && (Math.floor(u + 1) % 5 < 2 && Math.floor(v + 1) % 5 < 2 || (Math.floor(u / 2.5) % 2 === 0 && (v < 2 || v > 50)) || (Math.floor(v / 2.5) % 2 === 0 && (u < 2 || u > 40)))) });
    for (let u = 5; u < 37; u++) for (let v = 5; v < 47; v++) { const [x, y] = Q.at(u, v), w = 3 + (v - 12) * 0.12; front.tint(x, y, v > 38 ? 0x24465c : Math.abs(u - 20) < w && v > 14 ? (v % 10 < 5 ? 0xc8beac : 0x8a2a24) : v > 9 && v < 15 && Math.abs(u - 20) < 4 ? 0xe8be70 : mixHex(0x3a648c, 0x8a9aa4, v / 60)); } print(front, Q, [o.worth ?? '3'], 7, 7, { face: 'bold', ink: 'white' });
    for (let a = 0; a < 200; a++) for (const q of [19, 20, 12]) { const g = a / 31.8, u = 246 + Math.cos(g) * q, v = 52 + Math.sin(g) * q; if (valueNoise(a / 9, q, s) < 0.25) continue; const [x, y] = P.at(u, v); const c = front.at(x, y); if (c >= 0) { front.tint(x, y, mixHex(c, 0x1c1b20, 0.72)); front.mark(x, y); } } for (let i = 0; i < 3; i++) for (let u = 190; u < 226; u++) { const [x, y] = P.at(u, 44 + i * 7 + 1.8 * Math.sin(u / 4)); const c = front.at(x, y); if (c >= 0) { front.tint(x, y, mixHex(c, 0x1c1b20, 0.7)); front.mark(x, y); } } print(front, P, [o.post ?? '9 DEC'], 246, 48, { face: 'tiny', align: 'center' });
    front.z.fill(zToByte(0.42)); const D = new Cel(), L = plane({ x: 112, y: 40, w: 236, h: 150, slope: 0.03, lean: -0.03 }); sheet(D, L, { ramp: STOCK.white, base: 6.3, seed: s + 4, tone: 0.5, fox: 2, folds: { v: [70] }, shadow: null, rough: 0.4 }); press(D, script(L, o.inside ?? ['You were never', 'born here.'], 24, 20, { size: 2.5, lead: 31, seed: s + 3, thick: 2 }).px, INK.blue);
    layAll(ctx, o, C, front); KEPT.set(keyOf(o), { clock: ctx.clock, sheet: lift(D, 0, 0, 480, 270), hand: handOf('hold', { ...o, k: 1 }), behind: fingersBehind(o) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 350, y: 30, radius: 330, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const T = held(t), k = stage(M, o, T, shot, 3.4, 1.4), grab = clamp(k / 0.22), up = ease((k - 0.24) / 0.6), y = Math.round(118 * (1 - up)) + (k > 0.3 && k < 0.8 ? Math.round(Math.sin(T * 9) * 0.6) : 0), rest = k >= 1 ? Math.round(Math.sin(T * 1.2)) : 0, b = lit(r, o);
    const hx = 334 + (1 - ease(grab)) * 190, hy = 62 + y + rest + (1 - ease(grab)) * 110; if (up > 0.5) stamp(b.style({ z: 0.45, occ: 0 }), M.behind, hx - 2, hy + 4, o.x); stamp(b.style({ z: 0.44, occ: 0 }), M.sheet, 0, y + rest, o.x); cast(r, M.hand, hx - 5 * sideOf(o), hy + 7, o.x, 0.3, 0.43); stamp(b.style(S_HAND), M.hand, hx, hy, o.x); motes(r, t, o.x, seedOf(o), [180, 10, 280, 130]);
  },
};

// 19. A PUNCHED CARD, read column by column. text: what it says (A-Z 0-9), printed along its top as the holes pass
CLOSEUPS.punch_card = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), steel = TOP.steel, T = (/** @type {number} */ l) => steel[clamp(Math.round(l), 0, 8)], text = String(o.text ?? 'SUBJECT 31 DID NOT WAKE').toUpperCase(), cw = 12, n = Math.max(30, text.length + 6), D = new Cel(n * cw + 50, 196);
    // what a letter is in holes: a zone row and a digit row (12, 11, 0 and 1-9)
    const holes = (/** @type {string} */ ch) => { const c = ch.charCodeAt(0); if (ch >= '0' && ch <= '9') return [Number(ch) + 2]; if (c >= 65 && c <= 73) return [0, c - 64 + 2]; if (c >= 74 && c <= 82) return [1, c - 73 + 2]; if (c >= 83 && c <= 90) return [2, c - 81 + 2]; return []; };
    D.each(0, 0, D.w, 196, (x, y) => { if (x + y < 26) return -1; const e = Math.min(x + y - 26, y, 195 - y, D.w - 1 - x), m = valueNoise(x / 46, y / 26, s); return STOCK.buff[clamp(Math.round(6.2 + (y > 92 && y < 100 && m > 0.4 ? -0.5 : 0) - (e < 2 ? 1.4 : 0) - (valueNoise(x / 4, y / 1.6, s + 1) > 0.9 ? 0.6 : 0)), 0, 8)]; });
    const F = plane({ x: 0, y: 0, w: D.w, h: 196 }), out = /** @type {number[][]} */ ([]); for (let c = 0; c < n; c++) { const ch = text[c - 2] ?? ' ', h = holes(ch); print(D, F, [ch], 26 + c * cw, 9, { face: 'type' }); for (let q = 0; q < 12; q++) { const x = 27 + c * cw, y = 26 + q * 13.4; if (h.includes(q)) { out.push([x - 1, Math.round(y) - 1, c]); } else if (q > 1) print(D, F, [String(q - 2)], x + 1, y, { face: 'tiny', ink: 0x8a7a60 }); } }
    print(D, F, [o.form ?? 'RECORDS DIV.  FORM 80-C'], 40, 187, { face: 'tiny', ink: 0x8a2a24 });
    for (const [x, y] of out) { for (let j = 0; j < 10; j++) for (let i = 0; i < 6; i++) D.c[(y + j) * D.w + x + i] = -1; for (let i = 0; i < 6; i++) D.put(x + i, y + 10, STOCK.buff[8]); }
    // the reader: a dark bed with a slot of light under the card, a roller above, dials behind
    C.each(0, 0, 480, 270, (x, y) => T(2 + (y < 40 ? 0.4 : 0) + (valueNoise(x / 60, y / 2, s) > 0.72 ? 0.5 : 0) - (x > 400 ? 0.6 : 0))); for (let i = 0; i < 5; i++) { C.rect(24 + i * 92, 4, 74, 22, T(1)); } C.rect(300, 6, 44, 16, 0x5c2220); C.soften((y) => (y < 44 ? 7 : 0)); bokeh(C, [[60, 14, 12, 0xe8a04a, 0.5], [170, 16, 9, 0xe8a04a, 0.34], [330, 14, 10, 0xb03c34, 0.56], [430, 12, 8, 0x88a8b0, 0.3]]);
    C.each(0, 42, 480, 10, (x, y) => T(5 - (y - 42) * 0.4)); C.each(0, 240, 480, 30, (x, y) => T(y < 243 ? 6 : 3 - (y - 243) * 0.06 + (valueNoise(x / 40, y / 2, s + 2) > 0.7 ? 0.7 : 0))); for (const x of [34, 300, 448]) { C.ellipse(x, 257, 6, 6, (u, v) => T(u + v < -0.3 ? 6.4 : u + v > 0.6 ? 1.6 : 4)); C.line(x - 4, 259, x + 4, 255, T(1)); }
    press(C, big(plane({ x: 60, y: 250, w: 200, h: 14 }), o.maker ?? 'READER B', 0, 0, 11, { style: 'block', worn: 0.1, seed: s }), 0xa8a89c); C.each(0, 52, 480, 188, (x, y) => T(0.6 + (y > 230 ? 0.5 : 0)));
    layAll(ctx, o, C); const card = bitmap(0, 0, D.w, D.h, D.c.slice()); KEPT.set(keyOf(o), { clock: ctx.clock, card, out, cw, n, len: text.length, steel });
  },
  lamp: (/** @type {any} */ o) => ({ x: 90, y: 30, radius: 300, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const k = stage(M, o, t, shot, (M.len + 3) / (o.speed ?? 2.4), 1), q = k * (M.len + 3), c = Math.floor(q), f = Math.min(1, (q - c) / 0.3), pos = c - 1 + (k < 1 ? ease(f) : 1), head = 248, X = Math.round(head - 27 - 2 - (pos + 1) * M.cw), Y = 48, b = lit(r, o), T = M.steel;
    // the lamp under the slot shows in the holes that stand over it
    b.style({ z: 0.45, occ: 0, emis: 230 }); b.rect(o.x + head - 3, 56, 9, 182, 0xc8d8cc); b.rect(o.x + head - 1, 56, 5, 182, 0xe8f0e0);
    stamp(b.style({ z: 0.42, occ: 0 }), M.card, X, Y, o.x);
    b.style({ z: 0.36, occ: 0 }); for (const e of [-1, 1]) { const x = head + 1 + e * 15; b.rect(o.x + x - 4, 44, 9, 200, T[3]); b.rect(o.x + x - 4, 44, 2, 200, T[6]); b.rect(o.x + x + 4, 44, 1, 200, T[1]); }
    for (let i = 0; i < 12; i++) { const y = 82 + Math.round(i * 13.4) - 8, on = k > 0 && k < 1 && f >= 1 && M.out.some((/** @type {number[]} */ h) => h[2] === c && Math.abs(h[1] + Y - y) < 7); b.rect(o.x + head - 11, y + 2 + (on ? 2 : 0), 24, 2, on ? 0xe8c080 : T[5]); }
    b.rect(o.x + head - 26, 40, 54, 12, T[4]); b.rect(o.x + head - 26, 40, 54, 2, T[7]); b.rect(o.x + head - 26, 234, 54, 10, T[3]);
    if (r.fx) { const sh = r.fx; sh.style({ blend: 'alpha', z: 0.41, lit: false, gain: 1 }); for (const q2 of [[head + 21, 8, 0.4], [head - 26, 7, 0.24]]) sh.rect(o.x + q2[0], 52, q2[1], 184, 0x05070b, q2[2]); } motes(r, t, o.x, seedOf(o), [20, 40, 260, 180], 6);
  },
};

// 20. AN X-RAY ON ITS BOX. The tube stutters, then burns. part: 'chest' | 'hand' | 'skull'; odd: what should not be in there 'key' | 'hand' | 'none'; name, date
CLOSEUPS.xray_box = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), part0 = o.part ?? 'chest', odd0 = o.odd ?? 'key', FILM = P9([0x04080d, 0x0c1a26, 0x1f3c50, 0x5c8698, 0xc4dcdc]), B = new Cel(), P = plane({ x: 92, y: 26, w: 224, h: 220, slope: 0, lean: 0 });
    C.each(0, 0, 480, 270, (x, y) => TOP.steel[clamp(Math.round(1.4 + (valueNoise(x / 90, y / 60, s) > 0.6 ? 0.4 : 0)), 0, 8)]); C.each(54, 8, 380, 254, (x, y) => TOP.steel[clamp(Math.round(x < 58 || y < 12 ? 6 : x > 428 || y > 256 ? 1.2 : 4 + (valueNoise(x / 50, y / 3, s + 1) > 0.74 ? 0.6 : 0)), 0, 8)]); C.each(66, 20, 356, 230, () => 0x1c262c);
    for (const [x, y] of [[60, 14], [428, 14], [60, 256], [428, 256]]) { C.rect(x - 1, y - 1, 4, 4, TOP.steel[6]); C.rect(x, y, 2, 2, TOP.steel[1]); } C.rect(440, 90, 26, 44, 0x23282e); C.rect(448, 98, 10, 16, 0x0c0e12); C.rect(449, 104, 8, 8, 0xb0a890);
    // the picture, as light that gets through: d = how much stays in the body
    const g = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ rx, /** @type {number} */ ry) => ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2, band = (/** @type {number} */ d, /** @type {number} */ w) => clamp(1 - Math.abs(d) / w);
    const see = (/** @type {number} */ u, /** @type {number} */ v, main = true) => { const part = main ? part0 : part0 === 'hand' ? 'skull' : 'hand', odd = main ? odd0 : 'none';
      let l = 0.4; const X = (u - 112) / 112, Y = (v - 110) / 110, e = Math.abs(X);
      if (part === 'chest') {
        const body = e < 0.86 - 0.12 * Math.sin(Y * 2) ? 1 : 0; l += body * (2.5 - e * 0.9); for (const q of [-1, 1]) { const lung = g(X, Y, q * 0.4, -0.02, 0.3, 0.68) < 1 - (q > 0 && Y > 0.1 ? 0.24 : 0); if (lung) l -= 1.5; }
        for (let i = 0; i < 9; i++) { const c = -0.74 + i * 0.165, w = 0.66 + 0.1 * Math.sin(i * 0.5), yy = c + 0.26 * (e / w) ** 2 - 0.1 * (1 - e / w); if (e < w && e > 0.07) l += 1.25 * band(Y - yy, 0.042); const y2 = c + 0.34 - 0.5 * (e / w) * 0.7; if (e < w && e > 0.3) l += 0.45 * band(Y - y2, 0.03); }
        if (e < 0.085) l += 2.1 + ((Y * 9 + 20) % 1 < 0.18 ? -1 : 0); for (const q of [-1, 1]) l += 1.5 * band(Y + 0.76 + q * X * 0.16 - 0.1 * Math.sin(X * q * 5), 0.045) * (X * q > 0.08 && X * q < 0.74 ? 1 : 0); if (g(X, Y, 0.16, 0.34, 0.34, 0.36) < 1) l += 1.3; if (Y > 0.66 + 0.2 * (e - 0.4) ** 2 && body) l += 1.6;
      } else if (part === 'skull') {
        // the vault of the head, cheek bones, the upper jaw, the lower one hanging from its two hinges
        const vault = g(X, Y, 0, -0.24, 0.6, 0.62), side = 0.5 - Math.max(0, Y - 0.16) * 0.34, face = Y > 0.02 && Y < 0.46 && e < 0.46 - Math.max(0, Y - 0.14) * 0.62, lower = Y > 0.2 && Y < 0.9 && e < side - Math.max(0, Y - 0.62) * 0.7, rim = lower && (e > side - Math.max(0, Y - 0.62) * 0.7 - 0.1 || Y > 0.72);
        if (vault < 1 && Y < 0.24) l += 1.9 + (vault > 0.86 ? 2.6 : vault > 0.78 ? 0.8 : 0); if (face) l += 2.2 + (e > 0.3 && Y > 0.1 && Y < 0.24 ? 1.5 : 0); if (lower) l += 0.8; if (rim) l += 2.2;
        if (g(e, Y, 0.245, 0, 0.165, 0.15) < 1) l -= 3.2; else if (g(e, Y, 0.245, 0, 0.2, 0.185) < 1) l += 1.1; if (Y > 0.08 && Y < 0.28 && e < 0.03 + (Y - 0.08) * 0.42 && e > 0.012) l -= 2.8; if (e < 0.24 && Y > 0.4 && Y < 0.62 && Math.abs(Y - 0.505) > 0.014) l = ((X * 11.5 + 50) % 1 < 0.17 ? 2.4 : 6.2) - e * 3; if (Y > 0.86 && e < 0.13 && (Y * 9) % 1 > 0.2) l += 2.2;
      } else {
        const fing = [[-0.62, -0.2, -0.3, 0.3, 4], [-0.34, -0.86, -0.17, 0.12, 4], [-0.05, -0.96, -0.02, 0.1, 4], [0.24, -0.84, 0.12, 0.12, 4], [0.5, -0.56, 0.26, 0.2, 4]]; let bone = 0, flesh = 0; for (const [x0, y0, x1, y1] of fing) { const dx = x1 - x0, dy = y1 - y0, k = clamp(((X - x0) * dx + (Y - y0) * dy) / (dx * dx + dy * dy)), d = Math.hypot(X - x0 - dx * k, Y - y0 - dy * k); if (d < 0.1) flesh = 1; const j = (k * 2.9) % 1, w = 0.036 + 0.026 * Math.abs(j - 0.5) * 2; if (d < w && !(j < 0.05)) bone = Math.max(bone, 2.6 - (d < w * 0.45 ? 0.8 : 0)); const xb = x1 * 1.0, yb = y1, xe = x1 * 0.5, ye = 0.5, a2 = clamp(((X - xb) * (xe - xb) + (Y - yb) * (ye - yb)) / ((xe - xb) ** 2 + (ye - yb) ** 2)), d2 = Math.hypot(X - xb - (xe - xb) * a2, Y - yb - (ye - yb) * a2); if (d2 < 0.12) flesh = 1; if (d2 < 0.05 && a2 > 0.06 && a2 < 0.9) bone = Math.max(bone, 2.4); } if (Y > 0.46 && Y < 0.68 && e < 0.25) { flesh = 1; if (valueNoise(X * 9 + 20, Y * 9 + 20, s) > 0.36) bone = Math.max(bone, 2.3); } if (Y > 0.66 && e < 0.24) { flesh = 1; if (Math.abs(e - 0.11) < 0.08) bone = Math.max(bone, 2.5); } l += flesh * 1.6 + bone;
      }
      if (odd === 'key') { const kx = X + 0.2, ky = Y - 0.4, r0 = Math.hypot(kx, ky); if ((r0 < 0.09 && r0 > 0.045) || (kx > 0.07 && kx < 0.4 && Math.abs(ky) < 0.022) || (kx > 0.28 && kx < 0.33 && ky > 0 && ky < 0.1) || (kx > 0.36 && kx < 0.4 && ky > 0 && ky < 0.085)) l = 8; }
      if (odd === 'hand') { let d = 9; for (const [a, b2, c, e2] of [[0.2, 0.62, 0.02, 0.26], [0.27, 0.58, 0.16, 0.14], [0.35, 0.56, 0.3, 0.1], [0.43, 0.58, 0.44, 0.16], [0.47, 0.66, 0.6, 0.38]]) { const k = clamp(((X - a) * (c - a) + (Y - b2) * (e2 - b2)) / ((c - a) ** 2 + (e2 - b2) ** 2)), q = Math.hypot(X - a - (c - a) * k, Y - b2 - (e2 - b2) * k); if ((k * 3) % 1 > 0.1) d = Math.min(d, q); } if (d < 0.026) l = 6.6; }
      return l + (valueNoise(u / 3, v / 3, s + 3) - 0.5) * 0.7;
    };
    const film = (/** @type {Cel} */ D, /** @type {boolean} */ on) => { for (let y = 20; y < 250; y++) for (let x = 66; x < 422; x++) { const [u, v] = P.uv(x, y), inF = u >= 0 && v >= 0 && u < P.w && v < P.h && !(u + v < 9); if (!inF) { const k = 1 - Math.abs(x - 244) / 300 - Math.abs(y - 135) / 500; D.glow(on ? 140 : 0); D.put(x, y, on ? mixHex(0x8ca8ac, 0xd4e4de, clamp(k * 1.1) * (((x + y) % 2) * 0.12 + 0.88)) : mixHex(0x1c262c, 0x3a484e, k * 0.6)); continue; } const l = see(u, v); D.glow(on ? Math.round(20 + l * 17) : 0); D.put(x, y, on ? FILM[clamp(Math.round(l), 0, 8)] : mixHex(FILM[clamp(Math.round(l * 0.35), 0, 8)], 0x1a2228, 0.35)); } D.glow(on ? 64 : 0); };
    film(C, false); film(B, true); for (const D of [C, B]) { const c = D === B ? 0xc4dcdc : 0x4a5a62; print(D, P, [o.name ?? 'VALE, T.   WARD 3'], 12, 200, { face: 'ui', ink: c }); print(D, P, [o.date ?? '4 MAR 1962'], 212, 200, { face: 'ui', ink: c, align: 'right' }); press(D, big(P, 'R', 14, 12, 13, { style: 'block' }), c); }
    // the clips that hold it, a second film half out of the picture, somebody's note in grease pencil
    for (const D of [C, B]) { for (const x of [140, 268]) { D.glow(0); D.rect(x, 14, 26, 15, TOP.steel[5]); D.rect(x, 14, 26, 2, TOP.steel[7]); D.rect(x, 27, 26, 2, TOP.steel[1]); } D.glow(D === B ? 24 : 0); for (let y = 52; y < 250; y++) for (let x = 346; x < 422; x++) { const l = y < 55 || x < 348 ? 0 : see((x - 346) * 0.94 + (y - 52) * 0.07 + 4, (y - 52) * 0.94 - (x - 346) * 0.07 + 6, false); D.glow(D === B ? Math.round(16 + l * 10) : 0); D.put(x, y, D === B ? FILM[clamp(Math.round(l * 0.8), 0, 8)] : mixHex(FILM[clamp(Math.round(l * 0.3), 0, 8)], 0x1a2228, 0.35)); } D.glow(D === B ? 60 : 0); print(D, plane({ x: 352, y: 232, w: 70, h: 12 }), ['WARD 3'], 2, 2, { face: 'ui', ink: D === B ? 0x9cc0c8 : 0x3c4a52 }); D.glow(D === B ? 70 : 0); }
    const ring = drawn(plane({ x: 0, y: 0, w: 480, h: 270 }), [Array.from({ length: 30 }, (_, i) => { const a = -1 + i * 0.235; return odd0 === 'hand' ? [246 + Math.cos(a) * 42, 180 + Math.sin(a) * 38] : [204 + Math.cos(a) * 37, 180 + Math.sin(a) * 22]; })], { thick: 2, dry: 0.16, seed: s }); if (odd0 !== 'none' && o.ring !== false) for (const D of [C, B]) press(D, ring.px, D === B ? 0xd8524a : 0x5c2220);
    layAll(ctx, o, C); const runs = []; for (let y = 14; y < 250; y++) for (let x = 66; x < 422;) { const c = B.c[y * 480 + x], e0 = B.e[y * 480 + x]; if (c < 0 || c === C.c[y * 480 + x]) { x++; continue; } let e = x + 1; while (e < 422 && B.c[y * 480 + e] === c && B.e[y * 480 + e] === e0) e++; runs.push([x, y, e - x, c, e0]); x = e; } runs.sort((a, b) => a[4] - b[4]);
    KEPT.set(keyOf(o), { clock: ctx.clock, runs });
  },
  lamp: (/** @type {any} */ o) => ({ x: 244, y: 120, radius: 260, color: o.light ?? 'fluor' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const k = stage(M, o, t, shot, 1.5, 1), T = held(t);
    // (the tube: two weak tries, a pause, then it holds; after that it only dips a little, slowly: no strobe)
    const on = k >= 1 || (k > 0.12 && k < 0.24) || (k > 0.5 && k < 0.62) || k > 0.8, weak = k < 1 ? 0.55 : 1 - 0.1 * clamp(Math.sin(T * 0.7) * Math.sin(T * 1.9) * 2 - 1.1); if (!on) return;
    const b = lit(r, o); let last = -1; for (const q of M.runs) { if (q[4] !== last) { last = q[4]; b.style({ z: 0.44, occ: 0, emis: Math.round(q[4] * weak) }); } b.rect(o.x + q[0], q[1], q[2], 1, weak < 0.9 ? dark(q[3], 0.42) : q[3]); } motes(r, t, o.x, seedOf(o), [60, 10, 360, 230], 8);
    if (o.passes !== false && k >= 1) { const u = ((shot?.localT ?? t) - 7) / 2.2; if (u > 0 && u < 1) passing(r, o.x, lerp(-220, 520, u), 170, 0.42); }
  },
};

// 21. A WANTED POSTER on old boards: wind under it, rain on it, a word painted over it. head, name, reward, lines, over
CLOSEUPS.wanted_poster = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 134, y: 12, w: 200, h: 262, slope: 0.03, lean: -0.03 }), ink = 0x29221c;
    for (let y = 0; y < 270; y++) for (let x = 0; x < 480; x++) { const n = Math.floor((x + 12) / 58), f = (x + 12) - n * 58, h = hash2(n, 1, s), gr = valueNoise(f / 2.4 + 2 * valueNoise(x / 9, y / 60, s), y / 52 + h * 40, s + n), kn = Math.hypot(f - 14 - 30 * h, (y - 270 * hash2(n, 2, s)) / 2.4); let l = 3 + (h - 0.5) * 1.6 + (gr > 0.7 ? 0.8 : gr < 0.28 ? -1 : 0); if (kn < 9) l -= kn < 3 ? 2 : kn % 3 < 1.2 ? 1 : 0.2; if (f < 2) l = 0.3; else if (f < 4) l += 1.2; C.put(x, y, TOP.oak[clamp(Math.round(l), 0, 8)], f < 5 ? -0.5 : 0, 0); }
    // what hung here before: corners of older sheets under their nails
    for (const [x, y, w, h, a] of [[96, 30, 70, 60, 0.2], [318, 186, 92, 70, -0.14], [352, 20, 70, 90, 0.1]]) sheet(C, plane({ x, y, w, h, slope: a, lean: -a }), { ramp: STOCK.grey, base: 4, seed: s + x, torn: 'tblr', shadow: [3, 4, 0.4] }); greek(C, plane({ x: 358, y: 34, w: 60, h: 60, slope: 0.1, lean: -0.1 }), 4, 6, 48, 9, { seed: s, lead: 6, k: 0.5 });
    sheet(C, P, { ramp: STOCK.buff, base: 5.8, seed: s, torn: 'b', tone: 1.3, fox: 12, wear: 1.5, rough: 1.6, folds: { v: [130], u: [100] }, stains: [[150, 30, 30], [30, 226, 22]], shadow: [5, 7, 0.6] });
    press(C, big(P, o.head ?? 'WANTED', 100, 14, 36, { style: 'slab', align: 'center', worn: 0.12, seed: s, fit: 176 }), ink); print(C, P, [o.sub ?? 'FOR WALKING OUT OF A LOCKED CELL'], 100, 54, { face: 'tiny', align: 'center' });
    mount(C, P, snapshot(104, 104, { scene: 'portrait', seed: s, ramp: P9([0x241e18, 0x4a4034, 0x84745c, 0xb49e7a, 0xd0bb92]), face: { hair: 'short', hat: true, beard: true, old: true, tie: false, seed: s, ...(o.face ?? {}) } }), 48, 64); for (let q = 0; q < 105; q++) for (const [u, v] of [[48 + q, 64], [48 + q, 168], [48, 64 + q], [152, 64 + q]]) { const [x, y] = P.at(u, v); C.tint(x, y, ink); C.mark(x, y); }
    press(C, big(P, o.name ?? 'ELIAS CROWE', 100, 174, 16, { style: 'slab', align: 'center', worn: 0.08, seed: s + 1, fit: 172 }), ink); press(C, big(P, o.reward ?? '$500 REWARD', 100, 197, 20, { style: 'slab', align: 'center', worn: 0.1, seed: s + 2, fit: 176 }), 0x7a2420); (o.lines ?? ['LAST SEEN MAY 2, 1887', 'AND AGAIN MAY 2, 1937']).forEach((/** @type {string} */ l, /** @type {number} */ i) => print(C, P, [l], 100, 222 + i * 11, { face: 'ui', align: 'center' }));
    for (const [u, v] of [[10, 9], [190, 9], [12, 244]]) { const [x, y] = P.at(u, v); C.shade(x + 2, y + 3, 0.5); C.shade(x + 3, y + 3, 0.5); C.ellipse(x, y, 3, 3, (a, b) => (a + b < -0.3 ? 0xa89888 : 0x3c3430)); for (let j = 4; j < 14; j++) C.tint(x, y + j, mixHex(C.at(x, y + j), 0x6a3a20, 0.5 * (1 - j / 14))); }
    C.soften((y) => 0); const S = o.over === '' ? null : script(plane({ x: 146, y: 139, w: 260, h: 90, slope: -0.16, lean: 0 }), [o.over ?? 'FOUND'], 0, 0, { size: 5.4, seed: s, thick: 4, dry: 0.14, slant: 0.06, tremble: 0.7 }); if (S) { const seen = new Set(), more = []; for (const q of S.px) for (const [i, j] of [[0, 0], [2, 1], [1, 3], [-2, 1], [0, -2]]) { const key = (q[1] + j) * 480 + q[0] + i; if (!seen.has(key)) { seen.add(key); more.push([q[0] + i, q[1] + j, 1, q[3]]); } } S.px = more; }
    layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: S ? inked(S, C, 0x7c1c1a) : [], P });
  },
  lamp: (/** @type {any} */ o) => ({ x: 110, y: 20, radius: 300, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const T = held(t, 10), k = stage(M, o, held(t), shot, 3.6, 2), b = lit(r, o); write(b.style(S_INK), o.x, M.ink, k);
    // paint runs from the letters, slowly, each at its own pace
    if (M.S && k > 0.3) { const n = 7; for (let i = 0; i < n; i++) { const q = M.S.px[Math.floor(hash2(i, 1, 4) * M.S.px.length * 0.9)], age = clamp((k - q[3]) * 1.6) * (0.4 + 0.6 * hash2(i, 2, 4)), h = Math.round(age * 44); if (h > 2) { b.rect(o.x + q[0], q[1], 2, h, 0x6c1a18); b.rect(o.x + q[0], q[1] + h, 2, 2, 0x9a302a); } } }
    // the loose corner (the nail there is gone) beats in the wind
    const w = Math.max(0, Math.sin(T * 2.1) * 0.6 + Math.sin(T * 5.3) * 0.4), n = Math.round(20 + 20 * w), [cx, cy] = M.P.at(197, 250); b.style({ z: 0.38, occ: 0 }); for (let i = 0; i < n; i++) { const a = Math.round(cx - i * 1.02), e = Math.round((n - i) * 0.85); b.rect(o.x + a - Math.round(e * 0.5), Math.round(cy - n + i), e, 1, STOCK.buff[i % 7 === 3 ? 3 : 4]); } if (r.fx) { r.fx.style({ blend: 'alpha', z: 0.45, lit: false, gain: 1 }); r.fx.rect(o.x + Math.round(cx - n - 6), Math.round(cy - n * 0.7), n, Math.round(n * 0.8), 0x05070b, 0.2); }
    for (let i = 0; i < 16; i++) { const x = Math.floor(hash2(i, 1, 9) * 480), y = Math.floor((hash2(i, 2, 9) * 300 + held(t, 24) * (330 + 90 * hash2(i, 3, 9))) % 300) - 16; b.style({ z: 0.3, occ: 0 }); b.rect(o.x + x, y, 1, 9 + (i % 4) * 2, 0x54687a); }
  },
};

// 22. A TAG ON A THING IN A BAG OF EVIDENCE: it turns on its string. no, item, place, by; back: what somebody wrote behind
CLOSEUPS.evidence_tag = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), B = new Cel(), P = plane({ x: 60, y: 60, w: 216, h: 118 });
    // steel shelves and boxes far behind; in front a clear bag with a shoe-sized dark thing in it
    C.each(0, 0, 480, 270, (x, y) => mixHex(0x0b1015, 0x263640, clamp(1 - Math.hypot(x - 90, y - 60) / 380) * 0.9)); [[64, 1], [158, 2], [238, 3]].forEach(([sy, j]) => {
      C.rect(0, sy, 480, 6, 0x33414a); C.rect(0, sy + 6, 480, 9, 0x080b0f);
      for (let x = -10 - 14 * j, i = 0; x < 480; i++) { const a = hash2(i, j, s), q = hash2(i, j + 9, s), w = a > 0.72 ? 12 + 8 * q : 40 + 46 * q, h = a > 0.72 ? 44 + 14 * q : 26 + 30 * a; if (a < 0.16) { x += w; continue; } C.rect(x, sy - h, w, h, a > 0.72 ? [0x3a2422, 0x22323a, 0x2e3a30][i % 3] : [0x4a3c2c, 0x3c3226, 0x54442f, 0x2c3238][Math.floor(q * 4)]); if (a <= 0.72) { C.rect(x, sy - h, w, 7, 0x5c4c36); if (q > 0.3) C.rect(x + w * 0.2, sy - h + 13, 16, 8, 0x6c6654); } x += w + 1 + 3 * q; }
    }); C.soften(6); C.z.fill(zToByte(0.49)); C.depth(0.47);
    C.each(226, 0, 230, 262, (x, y) => {
      const L = 232 + 5 * valueNoise(y / 30, 1, s) + (y < 20 ? 0 : 0), R = 450 - 6 * valueNoise(y / 26, 2, s), B0 = 252 - 7 * valueNoise(x / 30, 3, s); if (x < L || x > R || y > B0) return -1;
      const c = C.at(x, y), obj = g2(x, y), base = obj >= 0 ? obj : mixHex(c, 0x8aa0a8, 0.2); if (y >= 20 && y < 27) return y < 22 || y === 26 ? 0x8a2a24 : mixHex(base, 0xb03c34, 0.4); if (x < L + 2 || x > R - 2 || y > B0 - 2) return mixHex(base, 0xc4d4d8, 0.5); if (x < L + 7 || x > R - 7) return (y % 4 < 1 ? mixHex(base, 0xc4d4d8, 0.36) : mixHex(base, 0x0a1014, 0.2));
      // folds run from the thing to the corners
      const a = Math.atan2(y - 160, x - 340), d = Math.hypot(x - 340, y - 160), f = valueNoise(a * 5.2 + 20, d / 120, s + 2); if (d > 62) { if (f > 0.8) return mixHex(base, 0xc4d4d8, 0.34); if (f > 0.72) return mixHex(base, 0x0a1014, 0.36); }
      return base;
    });
    function g2(/** @type {number} */ x, /** @type {number} */ y) { const a = (x - 352) * 0.94 + (y - 160) * 0.34, b = -(x - 352) * 0.34 + (y - 160) * 0.94; if (Math.hypot(a + 46, b) < 30) { const q = Math.hypot(a + 46, b); return q > 24 ? [0x4a341e, 0x8a6a3b, 0xc9a46a][b < -8 ? 2 : b < 10 ? 1 : 0] : q > 21 ? 0x2a2018 : Math.abs(a + 46) < 2 && b < 0 && b > -17 ? 0x15151a : Math.abs(b - (a + 46) * 0.5) < 1.6 && a > -46 && a < -34 ? 0x15151a : Math.abs(q - 18) < 1.4 && Math.abs(Math.atan2(b, a + 46) * 1.91 % 1) < 0.24 ? 0x2a2a2c : 0xb8ae94; } if (a > -16 && a < 90 && Math.abs(b - 4 * Math.sin(a / 12)) < 3.4) return a % 8 < 3 ? 0x4a341e : 0x9a7a48; return -1; }
    for (const [x0, y0, x1, y1] of [[300, 60, 318, 104], [304, 60, 310, 76], [424, 176, 440, 214], [290, 232, 330, 236]]) C.line(x0, y0, x1, y1, 0xa8bcc4, 2); print(C, plane({ x: 250, y: 6, w: 200, h: 20 }), ['SEALED  DO NOT OPEN'], 4, 4, { face: 'ui', ink: 0xb8c8cc });
    const side = (/** @type {boolean} */ f) => { B.c.fill(-1); sheet(B, P, { ramp: STOCK.manila, base: 6, seed: s + (f ? 0 : 2), tone: 1.1, fox: 7, wear: 1.5, rough: 0.4, shadow: null, shape: (u, v) => v > 20 - Math.min(u, 216 - u) * 0.5 || Math.min(u, 216 - u) > 40 }); B.ellipse(168, 76, 9, 9, 0x8a2a24); B.ellipse(168, 76, 4.5, 4.5, 0x10151a); if (f) { press(B, big(P, o.head ?? 'EVIDENCE', 108, 30, 15, { style: 'block', align: 'center', worn: 0.08, seed: s }), 0x8a2a24); [['CASE', o.no ?? '0417-B'], ['ITEM', o.item ?? 'Watch, still going'], ['FOUND', o.place ?? 'In the sealed room']].forEach(([a, b], i) => { print(B, P, [a], 14, 54 + i * 21, { face: 'ui' }); for (let u = 48; u < 204; u++) { const [x, y] = P.at(u, 65 + i * 21); B.tint(x, y, 0x8a7350); B.mark(x, y); } press(B, script(P, [b], 54, 49 + i * 21, { size: 1.6, seed: s + i, thick: 1.4 }).px, INK.blue); }); } else press(B, script(P, o.back ?? ['It was mine.', 'I lost it in 1987.'], 18, 40, { size: 2.2, lead: 32, seed: s + 5, thick: 1.6 }).px, INK.red); return lift(B, 0, 0, 320, 220, 168, 76); };
    layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, a: side(true), b: side(false) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 110, y: 24, radius: 320, color: o.light ?? 'head' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const T = held(t), k = stage(M, o, T, shot, 2.8, 4), a = ease(k) * Math.PI + 0.2 * Math.sin(T * 0.7), c = Math.cos(a), sw = Math.sin(T * 1.6) * 0.05 * (1 + (k > 0 && k < 1 ? 1 : 0)), X = 176, Y = 84, b = lit(r, o);
    b.style({ z: 0.45, occ: 0 }); for (let i = 0; i < 90; i++) { const u = i / 90; b.rect(o.x + Math.round(X + u * 90), Math.round(Y - u * 74 + 16 * Math.sin(u * 3.1)), 2, 1, i % 5 < 2 ? 0xc8b48c : 0x8a7350); }
    if (Math.abs(c) > 0.06) { const S = c > 0 ? M.a : M.b; if (Math.abs(c) > 0.5) cast(r, S, X + 9, Y + 10, o.x, 0.3, 0.46); hang(b.style({ z: 0.38, occ: 0 }), S, X, Y, o.x, sw, Math.abs(c), Math.abs(c) < 0.45 ? 0.34 : Math.abs(c) < 0.8 ? 0.14 : 0); } else b.style({ z: 0.38, occ: 0 }).rect(o.x + X - 1, Y - 12, 3, 112, 0x664c30);
    gloss(r, o.x, [240, 20, 210, 220], 0.5 + 0.4 * Math.sin(T * 0.35), 0.06); motes(r, t, o.x, seedOf(o), [30, 10, 300, 220], 6);
  },
};

// 23. A PRINT COMING UP IN THE TRAY under a red lamp. scene, people, extra: as the others say; face
CLOSEUPS.darkroom_print = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 128, y: 52, w: 232, h: 168, slope: 0.06, lean: -0.09 }), E = P9([0x1c1a1a, 0x3a3836, 0x6c6864, 0x9c9890, 0xc4beb2]), T = (/** @type {number} */ l) => E[clamp(Math.round(l), 0, 8)], RD = P9([0x1a0c0c, 0x44201e, 0x80443e, 0xb4746a, 0xd49a8c]);
    table(C, { mat: 'black', kind: 'plain', y: 0, base: 2, seed: s }); C.rect(0, 0, 480, 16, 0x1a1a1c); for (let i = 0; i < 4; i++) { const x = 30 + i * 30; C.rect(x, -6, 20, 40, [0x3a2a20, 0x24303a, 0x3a2a20, 0x2c2c30][i]); C.rect(x + 3, 10, 14, 14, 0xa09a8c); } C.soften(focus(60, 9)); bokeh(C, [[60, 12, 13, 0xb03c34, 0.4], [410, 16, 24, 0xd84a3a, 0.62], [452, 44, 10, 0xb03c34, 0.4]]);
    // the tray: a lip, its wall, the bath
    C.poly([[74, 24], [414, 30], [446, 262], [42, 254]], (x, y) => T(5 - (x > 300 ? 0.8 : 0) + (valueNoise(x / 20, y / 20, s) > 0.72 ? 0.5 : 0))); C.poly([[84, 32], [405, 38], [434, 254], [54, 246]], (x, y) => T(2.2 + (y > 230 ? 1 : 0))); C.poly([[96, 42], [394, 47], [420, 244], [70, 238]], (x, y) => T(3 + (valueNoise(x / 46, y / 20, s + 2) > 0.6 ? 0.5 : 0)));
    sheet(C, P, { ramp: RD, base: 7, seed: s, tone: 0.1, fox: 0, wear: 0, rough: 0.1, shadow: [5, 7, 0.5] }); const base = new Cel(); base.c.set(C.c);
    const pic = snapshot(212, 148, { scene: o.scene ?? 'class', people: o.people ?? 7, extra: o.extra ?? true, far: 1, seed: s, face: o.face, ramp: RD }), steps = []; let prev = C;
    // five stages: the darks come first
    for (let q = 1; q <= 5; q++) { const D = new Cel(); D.c.set(base.c); mount(D, P, pic, 10, 10, { tint: (c, a, b) => { const lum = ((c >> 8) & 255) / 255, n = valueNoise(a / 26, b / 26, s + 7) * 0.24, v = clamp((q / 5) * 1.3 - lum * 0.5 - n + 0.06); return mixHex(RD[7], c, q === 5 ? 1 : Math.round(v * 4) / 4); } }); steps.push(change(base, D)); prev = D; }
    void prev; layAll(ctx, o, C); const steel = TOP.steel;
    KEPT.set(keyOf(o), { clock: ctx.clock, steps, tongs: sculpt([{ p: [[0, 0, 5, 6], [60, 34, 5, 12], [190, 110, 7, 20]], c: steel, b: 3 }, { p: [[8, 14, 5, 2], [66, 46, 5, 8], [190, 118, 7, 18]], c: steel, b: 2.4 }, { p: [[-4, -3, 6, 7], [6, 3, 6, 7]], c: P6([0x2a1010, 0x5c2220, 0x8a3a34]), b: 3 }], () => {}) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 400, y: 10, radius: 360, color: o.light ?? 'red' }),
  draw(r, t, o, shot) {
    const M = KEPT.get(keyOf(o)); if (!M) return; const n = M.steps.length, k = stage(M, o, t, shot, 7.5, 1), i = Math.min(n, Math.floor(k * n + (k > 0 ? 0.3 : 0))), b = lit(r, o), T = held(t); if (i > 0) { b.style({ z: 0.44, occ: 0 }); for (const q of M.steps[i - 1]) b.rect(o.x + q[0], q[1], q[2], 1, q[3]); }
    // the bath rocks: bands of red light run over it; the tongs push the sheet under
    if (r.fx) { r.fx.style({ blend: 'add', z: 0.43, lit: false, gain: 1 }); for (let y = 48; y < 238; y += 2) { const x0 = 96 - (y - 42) * 0.13 + 4, x1 = 394 + (y - 47) * 0.13 - 4; for (let q = 0; q < 3; q++) { const c = ((q * 130 + T * 26 + 26 * Math.sin(y / 15 + T * 1.3 + q) + y * 0.7) % 390) + 60, w = 8 + 9 * (0.5 + 0.5 * Math.sin(y / 9 + q * 2 + T)), a = Math.max(x0, Math.round(c)), e = Math.min(x1, Math.round(c + w)); if (e > a) r.fx.rect(o.x + Math.round(a), y, Math.round(e - a), 1, 0xd84a3a, 0.13); } } }
    const px = 322 + Math.round(6 * Math.sin(T * 0.9)), py = 176 + Math.round(4 * Math.sin(T * 0.9 + 1)); cast(r, M.tongs, px + 7, py + 10, o.x, 0.35); stamp(b.style(S_TOOL), M.tongs, px, py, o.x);
  },
};

// 24. A LIST ON A CLIPBOARD, ticked off one by one; one line stays open. title, items [], ticks: how many; open: the one that is passed over
CLOSEUPS.checklist_ticked = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 132, y: 44, w: 236, h: 280, slope: 0.055, lean: -0.08 }), items = o.items ?? ['Doors', 'Windows', 'Gas', 'Cellar hatch', 'Children: 4'], n = items.length, open = o.open ?? n - 1;
    table(C, { mat: 'steel', kind: 'plain', y: 0, base: 1.6, seed: s }); FAR.papers(C, 60, 70, 1.2, s); sheet(C, plane({ x: 112, y: 8, w: 276, h: 330, slope: 0.055, lean: -0.08 }), { ramp: P9([0x20140c, 0x46301c, 0x74522e, 0x9a7444, 0xbc9866]), base: 4, seed: s + 1, round: 10, tone: 0.5, fox: 14, wear: 1.3, shadow: [7, 9, 0.6] });
    sheet(C, plane({ x: 136, y: 40, w: 236, h: 280, slope: 0.07, lean: -0.1 }), { base: 4.6, seed: s + 3, shadow: null }); sheet(C, P, { ramp: STOCK.white, base: 6.2, seed: s, tone: 0.8, fox: 3, shadow: [2, 3, 0.35], stains: [[190, 210, 24]] });
    press(C, big(P, o.title ?? 'LAST ROUND', 20, 24, 17, { style: 'slab', worn: 0.06, seed: s, fit: 190 }), 0x24242a); print(C, P, [o.sub ?? 'NIGHT WATCH - 23:00'], 20, 46, { face: 'ui' }); const lead = o.lead ?? 30, strokes = /** @type {number[][][]} */ ([]);
    items.forEach((/** @type {string} */ l, /** @type {number} */ i) => { const v = 64 + i * lead; for (let q = 0; q < 14; q++) for (const [u, w] of [[20 + q, v], [20 + q, v + 14], [20, v + q], [34, v + q]]) { const [x, y] = P.at(u, w); C.tint(x, y, 0x4a4844); C.mark(x, y); } press(C, setLine(P, l, 46, v + 3, { machine: true, worn: 0.14, seed: s, double: true }), 0x24242a); for (let u = 46; u < 216; u++) { const [x, y] = P.at(u, v + 17); if (u % 3) C.tint(x, y, mixHex(C.at(x, y), 0x5c5a54, 0.4)); } if (i !== open) strokes.push([[20, v + 6], [26, v + 13], [39, v - 4]]); });
    if (o.query !== false) { const a = 54 + widthOf(items[open]), q = 62 + open * lead; strokes.push([[a, q + 5], [a + 4, q], [a + 11, q], [a + 13, q + 5], [a + 7, q + 10], [a + 6, q + 14]], [[a + 6, q + 19], [a + 6, q + 20]]); }
    // the clamp
    C.poly([[196, 0], [318, 0], [310, 46], [200, 42]], (x, y) => TOP.steel[clamp(Math.round(5.4 - (x - 196) / 60 - (y > 36 ? 2 : 0) + (y < 4 ? 1 : 0) + (valueNoise(x / 30, y / 2, s) > 0.72 ? 0.7 : 0)), 0, 8)]); C.ellipse(256, 20, 9, 9, TOP.steel[1]); C.ellipse(256, 21, 7, 7, TOP.cloth[2]); C.soften(focus(56, 10));
    const S = drawn(P, strokes, { thick: 3, dry: 0.08, seed: s }); layAll(ctx, o, C); KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, inkOf(o.ink, 'blue')), hand: handOf('write', { role: 'nurse', turn: 0.24, ...o, tool: o.tool ?? 'pen', k: 0.94 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 100, y: 30, radius: 330, color: o.light ?? 'head' }),
  draw(r, t, o, shot) { const M = KEPT.get(keyOf(o)); if (M) writes(r, t, o, shot, M, 7, { delay: 1, away: [44, 34] }); },
};

// 25. A PLAN OF A HOUSE, and a room that is not on it, drawn in. name, rooms [[label, u, v, w, h]], room [u, v, w, h], note
CLOSEUPS.plan_room = {
  paint(ctx, o) {
    const s = seedOf(o), C = new Cel(), P = plane({ x: 18, y: 30, w: 430, h: 270, slope: -0.03, lean: 0.06 }), ln = 0xa8c0cc, ramp = STOCK.blue;
    table(C, { mat: 'oak', y: 0, base: 2.6, turn: 0.1, seed: s, far: 220 }); FAR.mug(C, 436, 56, 1.1, 0x8a7a68); sheet(C, P, { ramp, base: 3.6, seed: s, tone: 0.9, fox: 0, folds: { u: [143, 286], v: [132] }, wear: 1, rough: 1, shadow: [5, 7, 0.55] });
    const wall = (/** @type {number} */ u0, /** @type {number} */ v0, /** @type {number} */ u1, /** @type {number} */ v1, k = 0.85) => { const n = Math.max(Math.abs(u1 - u0), Math.abs(v1 - v0)); for (let i = 0; i <= n; i++) { const [x, y] = P.at(lerp(u0, u1, i / n), lerp(v0, v1, i / n)), c = C.at(x, y); if (c >= 0 && valueNoise(i / 6, u0 + v0, s) > 0.12) { C.tint(x, y, mixHex(c, ln, k)); C.mark(x, y); } } }, box = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ w, /** @type {number} */ h) => { for (const d of [0, 1, 4]) { wall(u - d, v - d, u + w + d, v - d, d === 1 ? 0.5 : 0.85); wall(u - d, v + h + d, u + w + d, v + h + d, d === 1 ? 0.5 : 0.85); wall(u - d, v - d, u - d, v + h + d, d === 1 ? 0.5 : 0.85); wall(u + w + d, v - d, u + w + d, v + h + d, d === 1 ? 0.5 : 0.85); } };
    for (let u = 12; u < 430; u += 24) wall(u, 6, u, 264, 0.1); for (let v = 12; v < 270; v += 24) wall(6, v, 424, v, 0.1);
    const rooms = o.rooms ?? [['HALL', 120, 92, 72, 128], ['PARLOR', 24, 92, 92, 74], ['KITCHEN', 24, 170, 92, 50], ['STUDY', 196, 92, 74, 58], ['STAIRS', 196, 154, 74, 66]]; for (const [l, u, v, w, h] of rooms) { box(u, v, w, h); print(C, P, [l], u + w / 2, v + 9, { face: 'ui', ink: 0xc8d8dc, align: 'center' }); print(C, P, [`${Math.round(w / 6)}x${Math.round(h / 6)}`], u + w / 2, v + 21, { face: 'tiny', ink: 0x8ab0c0, align: 'center' }); }
    for (let i = 0; i < 9; i++) wall(204 + i * 7, 190, 204 + i * 7, 214, 0.6); for (const [u, v, a] of [[120, 130, 1], [192, 120, -1], [120, 196, 1]]) { for (let i = 0; i < 18; i++) { const g = (i / 18) * 1.57, [x, y] = P.at(u - a * Math.cos(g) * 15, v + Math.sin(g) * 15); C.tint(x, y, ln); C.mark(x, y); } const [x, y] = P.at(u, v); void x; void y; wall(u, v, u - a * 15, v, 0.9); }
    wall(24, 236, 270, 236, 0.6); for (const u of [24, 120, 196, 270]) { wall(u, 231, u, 241, 0.8); } print(C, P, ['41 FT'], 150, 240, { face: 'ui', ink: 0xa8c0cc, align: 'center' });
    press(C, big(P, o.name ?? 'HOLLOW HOUSE', 24, 50, 16, { style: 'carved', fit: 230 }), 0xc4d6dc); print(C, P, [o.sub ?? 'GROUND FLOOR   SHEET 2 OF 3'], 24, 71, { face: 'ui', ink: 0xa8c0cc });
    const [u, v, w, h] = o.room ?? [274, 92, 88, 92], S = drawn(P, [[[u, v + 1], [u + w, v - 2], [u + w + 2, v + h], [u, v + h + 1]], [[u - 4, v + h * 0.42], [u + 8, v + h * 0.4]], [[u - 4, v + h * 0.58], [u + 8, v + h * 0.6]]], { thick: 3, dry: 0.1, seed: s }), N = script(P, o.note ?? ['there is', 'a light', 'in here'], u + 12, v + 10, { size: 1.8, lead: 24, seed: s, thick: 2, dry: 0.06, slant: 0.1 }), a = S.n / (S.n + N.n + 30); for (const q of S.px) q[3] *= a; for (const q of S.way) q[2] *= a; for (const q of N.px) S.px.push([q[0], q[1], q[2], a + (1 - a) * q[3]]); for (const q of N.way) S.way.push([q[0], q[1], a + 0.001 + (0.999 - a) * q[2], q[3]]);
    // a brass rule and weights at the edge of the sheet
    C.each(0, 250, 300, 20, (x, y) => (y > 251 + x * 0.02 ? [0xe8d0a0, 0xc9a46a, 0x8a6a3b][y < 254 + x * 0.02 ? 0 : x % 12 < 1 && y < 262 + x * 0.02 ? 2 : 1] : -1)); C.soften(focus(70, 12)); layAll(ctx, o, C);
    KEPT.set(keyOf(o), { clock: ctx.clock, S, ink: inked(S, C, inkOf(o.ink, 0xd05a48)), hand: handOf('write', { role: 'engineer', turn: -0.14, ...o, tool: o.tool ?? 'red', k: 0.92 }) });
  },
  lamp: (/** @type {any} */ o) => ({ x: 300, y: 30, radius: 340, color: o.light ?? 'lamp' }),
  draw(r, t, o, shot) { const M = KEPT.get(keyOf(o)); if (M) writes(r, t, o, shot, M, 7.5, { delay: 1.2, away: [50, 40], motes: [180, 10, 290, 190] }); },
};

// Where a tighter shot of a bay looks (px of the bay): the thing that changes
/**
 * The colours of what moves (hands, pens, cards), as single px among those most like them: the palette of a chapter is fitted to what was
 * painted, so a hand keeps its own skin and does not borrow the brown of the paper. @param {any} ctx @param {any} o
 */
function crumbs(ctx, o) {
  const M = KEPT.get(keyOf(o)), pb = ctx.L.surface, l = lampOf(o), n = new Map(); if (!M) return;
  const see = (/** @type {any} */ q, deep = 0) => { if (!q || typeof q !== 'object' || deep > 2) return; if (q.c instanceof Int32Array) { for (let i = 0; i < q.c.length; i += 3) if (q.c[i] >= 0) { const t = l.tone(q.c[i], 0.9); n.set(t, (n.get(t) ?? 0) + 1); } } else if (Array.isArray(q) ? q.length < 40 : q.constructor === Object) for (const v of Object.values(q)) see(v, deep + 1); };
  see(M); const a = pb.albedo, used = new Set();
  for (const [t] of [...n].sort((p, q) => q[1] - p[1] || p[0] - q[0]).slice(0, 44)) {
    let best = 1e9, at = -1;
    for (let i = 0; i < 2400; i++) { const y = Math.floor(hash2(i, 5, 31) * 134) * 2, x = Math.floor(hash2(i, 6, 31) * 238) * 2 + (((y >> 1) & 1) ^ (o.x & 1)), j = (y * pb.w + o.x + x) * 4, d = (a[j] - (t >> 16)) ** 2 + (a[j + 1] - ((t >> 8) & 255)) ** 2 + (a[j + 2] - (t & 255)) ** 2; if (d < best && !used.has(j)) { best = d; at = j; } }
    if (at >= 0) { used.add(at); a[at] = t >> 16; a[at + 1] = (t >> 8) & 255; a[at + 2] = t & 255; }
  }
}
const MARKS = /** @type {Record<string, number[]>} */ ({
  letter_written: [165, 160], report_stamped: [270, 180], ledger_struck: [150, 170], map_marked: [270, 150], typewriter_line: [195, 150], photo_held: [225, 125], photo_changes: [235, 125], newspaper_ringed: [285, 190], badge_turns: [196, 135], telegram_pasted: [165, 150],
  calendar_torn: [228, 150], notebook_pencil: [165, 130], child_drawing: [320, 165], door_sign: [214, 130], chalkboard_line: [145, 110], ticket_clipped: [270, 135], book_underlined: [185, 150], envelope_opened: [230, 110], punch_card: [248, 140], xray_box: [205, 140],
  wanted_poster: [225, 150], evidence_tag: [215, 140], darkroom_print: [245, 140], checklist_ticked: [195, 150], plan_room: [320, 150],
});
for (const [kind, def] of Object.entries(CLOSEUPS)) { const paint = def.paint; def.paint = (/** @type {any} */ ctx, /** @type {any} */ o) => { SIDE = sideOf(o); KEY = [SIDE * 0.62, -0.78]; paint(ctx, o); crumbs(ctx, o); }; def.mark = (/** @type {any} */ o) => [o.x + MARKS[kind][0], MARKS[kind][1]]; def.lights = () => []; }   // (their light is painted: Lamp)
// Colours that are drawn live and lie on no baked layer: the hand, its sleeve and cuff (for the palette of the chapter)
