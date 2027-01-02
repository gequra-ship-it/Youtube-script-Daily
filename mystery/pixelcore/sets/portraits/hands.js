// @ts-check
// hands — THE HANDS, dot by dot, in three sizes. Each is the NEAR hand of somebody who looks to the right, drawn three times: e the arm goes ahead (thumb above), s it hangs (thumb ahead),
// d between the two. Up and behind are mirrors. 'x' marks nothing: the middle of the palm is given by at. Letters: s skin in light · d in shadow · n folds and gaps.
//
//   handSprite('grip', size, angle) → { rows, x, y, fx, fy }   size: px the figure stands tall · angle: of the forearm, radians, screen (y down), 0 = ahead
//   drawBigHand(S, x, y, { angle, size, curl: [thumb, index, middle, ring, little], spread, thumb })   five fingers with their joints, for inserts

import { sheet } from './dots.js';

/** @typedef {{ e: [string, number, number], s: [string, number, number], d: [string, number, number] }} Three */
/** figure of 50 to 92 px: four, five dots @type {Record<string, Three>} */
export const SMALL = {
  relaxed: { e: ['.ss../dsss./ddsss/.ddd.', 1, 1], s: ['.ds./ddss/ddss/ddd./.d..', 1, 1], d: ['ds.../dsss./ddss./.dds./..d..', 1, 1] },
  fist:    { e: ['.sss/dsss/dnsn/.ddd', 1, 1], s: ['ddss/dsss/dnss/.nd.', 1, 1], d: ['.ss./dsss/ddns/.dd.', 1, 1] },
  point:   { e: ['.ss..../dssssss/dns..../.dd....', 1, 1], s: ['ddss/ddss/dnd./.s../.s../.s..', 1, 1], d: ['.ss.../dsss../dnss../.dds../....s./.....s', 1, 1] },
  flat:    { e: ['.s..../dsssss/ddddd./......', 1, 1], s: ['.ds./ddss/ddss/ddd./dd../.d..', 1, 1], d: ['.ss.../dsss../dddss./..ddss/....d.', 1, 1] },
  spread:  { e: ['.s..s./.s.s../dsssss/dds.../.d.ss./.....s', 1, 2], s: ['.ds../ddss./ddsss/dsds./d.s.s/d.s..', 1, 1], d: ['.s..../.ss..s/dsssss/ddss../.dsss./.s..ss/.s....', 1, 2] },
  grip:    { e: ['.ss./dsns/dsns/.dnd', 1, 1], s: ['ddss/nsns/dnsn/.dd.', 1, 1], d: ['.ss./dsns/dnsn/.dd.', 1, 1] },
  pinch:   { e: ['.ss../dssss/ddsn./.dd..', 1, 1], s: ['.ds./ddss/dds./.ds./..s.', 1, 1], d: ['.ss../dsss./ddsss/.dn..', 1, 1] },
  knock:   { e: ['.sss/dsns/dssn/.dds', 1, 1], s: ['ddss/dsss/snsn/.dd.', 1, 1], d: ['.ss./dsss/dsns/.dds', 1, 1] },
  clasp:   { e: ['.ssss./dsnsns/ddnsns/.ddnd.', 2, 1], s: ['.dss./ddsns/dsnss/dnsn./.dd..', 2, 1], d: ['.sss./dsnss/ddnsn/.ddd.', 2, 1] },
};
/** figure of 93 to 180 px: a mitten, its thumb and its forefinger apart @type {Record<string, Three>} */
export const MIDDLE = {
  relaxed: { e: ['..sss..../.dssss.../ddsssss../dddsnssss/ddddsnsss/.dddddns./...dddd..', 3, 3], s: ['..dds../.ddsss./.ddssss/.ddssss/dddsns./dddsns./ddnss../ddnd.../.dd....', 3, 3], d: ['.dss...../ddsssss../dddsssss./.dddsnss./.ddddsns./...dddns./....dddn./......dd.', 3, 3] },
  fist:    { e: ['..ssss./.dssnss/ddsssns/dddnnss/dddsnsn/.dddnd./..ddd..', 3, 3], s: ['..ddss./.ddssss/dddssss/ddnnsss/ddsnnss/.dnsnd./..ddd..', 3, 3], d: ['..sss../.dssss./ddssnss/dddnsns/ddddnsn/.ddddd./...dd..', 3, 3] },
  point:   { e: ['..sss......./.dssssssssss/ddssssssssdd/dddnns....../dddsnn....../.ddddd....../..ddd.......', 3, 3], s: ['..ddss./.ddssss/dddssss/ddsnns./ddsn.../.dsd.../..sd.../..sd.../..sd.../..sd...', 3, 3], d: ['..sss...../.dsssss.../ddsssss.../dddnssss../dddsnnsss./.dddd..sss/..dd....ss', 3, 3] },
  flat:    { e: ['...ss....../..ssss...../ddsssssssss/dddssssssss/ddddddddd../.dddddd....', 3, 3], s: ['..dds../.ddsss./.ddssss/dddssss/dddss.s/dddss../dddss../dddss../.dds.../.dd....', 3, 3], d: ['.dsss...../ddsssss.../ddds.sss../.ddddssss./..ddddssss/....dddsss/......ddd.', 3, 3] },
  spread:  { e: ['....s....../...ss...ss./...ss.sss../.dssssss.../ddsssssssss/dddsssss.../.dddsssss../..ddd..sss./..dd.....s.', 3, 4], s: ['...dds..../..ddsss.../.dddssss../.dddssssss/ddddsss.ss/dds.ss.s../ds..ss..s./ds..s...s./d...s.....', 4, 3], d: ['..ss......./..sss....s./.dssss..ss./dddssssss../dddssssss../.dddsssssss/..ddds..sss/..dd.ss..../..dd..ss.../...d...s...', 3, 4] },
  grip:    { e: ['..ssss./.dssnss/ddssnss/dddsnss/dddsnss/.dddnsd/...dnd.', 3, 3], s: ['..ddss./.ddssss/ddnsnss/dsnsnss/dsnsnsn/.dnddn./..d....', 3, 3], d: ['..sss../.dssns./ddssnss/dddsnss/.dddnsn/..ddnd.', 3, 3] },
  pinch:   { e: ['..sss..../.dsssss../ddsssssss/dddsnnsn./dddsns.../.ddddd.../..ddd....', 3, 3], s: ['..ddss./.ddssss/dddssss/ddsnss./dds.s../.dsss../..sss../...n...', 3, 3], d: ['..sss..../.dsssss../ddsssssss/dddnnsss./ddddn.ss./.dddd..../..dd.....', 3, 3] },
  knock:   { e: ['..sssss/.dssnss/ddsssns/dddssss/dddsnss/.dddsn./..dddd.', 3, 3], s: ['..ddss./.ddssss/dddssss/ddsssss/snsnsn./sdsdsd.', 3, 3], d: ['..ssss./.dssssss/ddssssns/dddsssss/.dddnsn./..dddd..', 3, 3] },
  clasp:   { e: ['..ssssss../.dssnsnsss/ddssnsnsns/dddnsnsnss/.dddnsnsn./..ddddddd.', 4, 3], s: ['..ddsss../.ddssssss/dddsnsnss/ddsnsnsns/dsnsnsnsd/.dnsnsnd./..ddddd..', 4, 3], d: ['..sssss../.dssnsnss/ddssnsnss/dddnsnsns/.dddnsnd./..ddddd..', 4, 3] },
};
const FLIP = (/** @type {string} */ rows) => rows.split('/').reverse().join('/');
const WIDE = (/** @type {string[]} */ L) => Math.max(...L.map((q) => q.length));
const MIRROR = (/** @type {string} */ rows) => { const L = rows.split('/'), w = WIDE(L); return L.map((q) => q.padEnd(w, '.').split('').reverse().join('')).join('/'); };
/** @type {Map<string, any>} */ const KEPT = new Map();
/** the drawing of a hand for a forearm that points along angle; x, y: the dot of it that lies on the middle of the palm @param {string} name @param {number} size @param {number} angle */
export function handSprite(name, size, angle) {
  const T = (size > 92 ? MIDDLE : SMALL)[name]; if (!T) throw new Error(`hands: no hand "${name}" (have: ${Object.keys(SMALL).join(', ')})`);
  let a = Math.atan2(Math.sin(angle), Math.cos(angle)); const up = a < -0.36, back = Math.abs(a) > Math.PI / 2 + 0.3, b = Math.abs(back ? Math.PI - Math.abs(a) : Math.abs(a)), w = b < 0.42 ? 'e' : b > 1.08 ? 's' : 'd', key = `${name}|${size > 92}|${w}|${up}|${back}`;
  let q = KEPT.get(key); if (q) return q; let [rows, x, y] = T[w]; const L = rows.split('/');
  if (up && w !== 'e') { rows = FLIP(rows); y = L.length - 1 - y; } if (back) { rows = MIRROR(rows); x = WIDE(L) - 1 - x; }
  KEPT.set(key, q = { rows, x, y, w: WIDE(L), h: L.length }); return q;
}

/** how the fingers of a hand lie: thumb, forefinger, middle, ring, little: 0 straight to 1 closed; spread: radians between two @type {Record<string, { curl: number[], spread: number, thumb: number }>} */
export const CURLS = {
  relaxed: { curl: [0.25, 0.28, 0.36, 0.44, 0.52], spread: 0.05, thumb: 0.5 }, fist: { curl: [0.9, 1, 1, 1, 1], spread: 0, thumb: 0.1 }, point: { curl: [0.8, 0, 1, 1, 1], spread: 0.02, thumb: 0.15 },
  flat: { curl: [0.05, 0, 0, 0, 0], spread: 0.02, thumb: 0.3 }, spread: { curl: [0, 0, 0, 0, 0.05], spread: 0.26, thumb: 1.05 }, grip: { curl: [0.55, 0.72, 0.74, 0.76, 0.8], spread: 0.01, thumb: 0.35 },
  pinch: { curl: [0.45, 0.48, 0.62, 0.74, 0.84], spread: 0.03, thumb: 0.35 }, knock: { curl: [0.7, 0.86, 0.9, 0.94, 0.97], spread: 0, thumb: 0.2 }, clasp: { curl: [0.5, 0.66, 0.68, 0.7, 0.74], spread: 0, thumb: 0.3 },
};
/**
 * A HAND BEFORE THE LENS, 24 dots and more from wrist to fingertip: a palm and five fingers of three joints each, flat: n the dark round it and between the fingers, d, s and no more; no nails, no knuckles, every dot two dots wide and high (dot). Joints bend
 * one way only. S: a sheet of dots.js · x, y: the wrist · angle: where the hand points · size: dots from the wrist to the tip of the middle finger · side 1: the thumb above (seen from the
 * back) | -1 below · sleeve: letters of a cuff [mass, light]
 * @param {any} S @param {number} x @param {number} y @param {{ angle?: number, size?: number, name?: string, curl?: number[], spread?: number, thumb?: number, side?: number, sleeve?: string[] | null, dot?: number }} [o]
 */
export function drawBigHand(S, x, y, o = {}) {
  const e = o.dot ?? 2; if (e > 1) {                                              // drawn small, laid down in big dots
    const n = Math.ceil(((o.size ?? 44) / e) * 1.7) + 4, T = sheet(2 * n, 2 * n, -n, -n), X = Math.round(x / e) * e, Y = Math.round(y / e) * e; drawBigHand(T, 0, 0, { ...o, size: (o.size ?? 44) / e, dot: 1 });
    const A = T.runs(); for (let i = 0; i < A.length; i += 4) S.box(String.fromCharCode(A[i + 3]), X + A[i] * e, Y + A[i + 1] * e, A[i + 2] * e, e); return S;
  }
  const N = CURLS[o.name ?? 'relaxed'] ?? CURLS.relaxed, curl = o.curl ?? N.curl, spread = o.spread ?? N.spread, thumb = o.thumb ?? N.thumb, n = o.size ?? 44, k = o.side ?? 1, a = o.angle ?? 0, c = Math.cos(a), s = Math.sin(a), R = Math.round;
  /** hand space: u towards the fingers, v towards the thumb, in shares of the hand */ const P = (/** @type {number} */ u, /** @type {number} */ v) => [R(x + (u * c + v * k * s) * n), R(y + (u * s - v * k * c) * n)];
  const poly = (/** @type {string} */ col, /** @type {number[][]} */ q) => S.poly(col, q.flatMap(([u, v]) => P(u, v)));
  if (o.sleeve) { poly(o.sleeve[0], [[-0.5, 0.25], [-0.04, 0.21], [-0.04, -0.21], [-0.5, -0.26]]); poly(o.sleeve[1], [[-0.1, 0.22], [-0.04, 0.22], [-0.04, -0.22], [-0.1, -0.22]]); }
  const fore = curl[1] > 0.6, G = Math.max(0.018, 0.9 / n), L = [0, 0.5, 0.54, 0.5, 0.4], W = [0, 0.1, 0.105, 0.1, 0.085], root = [0, [0.5, 0.155], [0.52, 0.05], [0.5, -0.055], [0.46, -0.15]];
  /** one finger: three bones that fold towards the palm; seen from the back a closed bone is a short one */
  const finger = (/** @type {number} */ i) => {
    const [u0, v0] = /** @type {number[]} */ (root[i]), dir = (2.3 - i) * spread, q = curl[i], len = L[i], w = W[i] / 2, b = [0.46, 0.3, 0.24].map((e, j) => e * len * Math.cos(Math.min(1.5, q * [1.15, 1.75, 1.25][j])));
    let u = u0, v = v0; const pts = [[u, v]]; for (let j = 0; j < 3; j++) { const d = Math.max(b[j], q > 0.55 && j ? -0.06 : 0.02); u += Math.cos(dir) * d; v += Math.sin(dir) * d; pts.push([u, v]); }
    const far = pts.reduce((m, p) => (p[0] > m[0] ? p : m), pts[0]), sx = -Math.sin(dir), cx = Math.cos(dir), edge = (/** @type {number[]} */ p, /** @type {number} */ e, /** @type {number} */ out = 0) => [p[0] + sx * e + cx * out, p[1] + cx * e];
    poly('n', [edge(pts[0], w + G, -0.1), edge(far, w + G), edge(far, w * 0.5, 0.045), edge(far, -w * 0.5, 0.045), edge(far, -w - G), edge(pts[0], -w - G, -0.1)]);
    poly('d', [edge(pts[0], w, -0.1), edge(far, w), edge(far, w * 0.5, 0.03), edge(far, -w * 0.5, 0.03), edge(far, -w), edge(pts[0], -w, -0.1)]);
    poly('s', [edge(pts[0], w, -0.02), edge(far, w, -0.01), edge(far, w * 0.4, 0.015), edge(far, 0, 0.01), edge(pts[0], w * 0.1, -0.02)]);
    if (q >= 0.55) { const t = pts[1]; poly('s', [edge(t, w, -0.03), edge(t, w, 0.02), edge(t, -w * 0.5, 0.02), edge(t, -w * 0.5, -0.03)]); }
  };
  const palm = () => {
    poly('n', [[-0.05, 0.135], [0.2, 0.19], [0.44, 0.24], [0.56, 0.2], [0.58, 0.02], [0.52, -0.2], [0.42, -0.23], [0.1, -0.18], [-0.05, -0.135]]);
    poly('d', [[-0.05, 0.12], [0.2, 0.17], [0.44, 0.22], [0.54, 0.185], [0.56, 0.02], [0.5, -0.185], [0.42, -0.21], [0.1, -0.16], [-0.05, -0.12]]);
    poly('s', [[-0.05, 0.12], [0.2, 0.17], [0.44, 0.22], [0.54, 0.185], [0.555, 0.04], [0.4, 0.02], [0.16, 0.04], [-0.05, 0.02]]);
  };
  for (const i of [4, 3, 2, 1]) if (!fore) finger(i); palm(); if (fore) for (const i of [4, 3, 2, 1]) finger(i);
  // the thumb: two bones from the heel of the hand, over the palm when it closes
  const q = curl[0], t0 = [0.14, 0.15], d0 = thumb * 0.95 + 0.12 - q * 0.3, t1 = [t0[0] + 0.24 * Math.cos(d0), t0[1] + 0.24 * Math.sin(d0)], d1 = d0 - q * 1.25, t2 = [t1[0] + 0.21 * Math.cos(d1), t1[1] + 0.21 * Math.sin(d1)], w = 0.06;
  const side = (/** @type {number[]} */ p, /** @type {number} */ d, /** @type {number} */ e, /** @type {number} */ out = 0) => [p[0] - Math.sin(d) * e + Math.cos(d) * out, p[1] + Math.cos(d) * e + Math.sin(d) * out];
  for (const [col, g] of /** @type {[string, number][]} */ ([['n', G], ['d', 0]])) poly(col, [side(t0, d0, w * 1.2 + g, -0.06), side(t1, (d0 + d1) / 2, w + g), side(t2, d1, w * 0.85 + g), side(t2, d1, w * 0.4, 0.035 + g), side(t2, d1, -w * 0.5, 0.03 + g), side(t2, d1, -w * 0.9 - g), side(t1, (d0 + d1) / 2, -w - g), side(t0, d0, -w * 1.1, -0.02)]);
  poly('s', [side(t0, d0, w * 1.1, -0.04), side(t1, (d0 + d1) / 2, w), side(t2, d1, w * 0.8), side(t2, d1, 0, 0.01), side(t1, (d0 + d1) / 2, 0), side(t0, d0, 0.01)]);
  return S;
}
