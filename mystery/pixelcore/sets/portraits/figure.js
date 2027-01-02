// @ts-check
// figure — THE PEOPLE OF A PICTURE, 24 to 180 px tall, as a sprite artist draws them: flat cloth in two tones and a dark one for folds, an edge of light one dot wide, a head out of
// heads12.js, hands out of hands.js. Arms and legs are bones with a shoulder, an elbow, a wrist, a hip, a knee and an ankle; knees bend ahead and elbows behind, never the other way.
// Nothing is shaded px by px and nothing is rounded off: what is flat stays flat, the light of a place is for the engine.
//
//   const F = createFigure('guard', role, 62);  F.paint(K, { dir: 1, hands: ['fist', 'relaxed'], face: 'wide' });  F.draw(batch, x, y, z)
//
// K, the bones (px from the root on the floor, x ahead, y DOWN): { pelvis, chest, neck, head, shoulder: [near, far], elbow, wrist, hand, hip, knee, ankle, ball, toe } each [x, y, z],
// z towards who looks. It is what solveFigure() of sets/motion.js hands out (knuckle stands in for hand); bonesOf(body) makes it of a body of engine/body/onTwo.js.

import { sheet } from './dots.js';
import { FACE12, WIDE12, FEAR12, SHUT12, HAIR12, HAT12, BEARD12, GLASS12, LAMP12, MASK12, FACE8, HAIR8, HAT8, FAR } from './heads12.js';
import { handSprite } from './hands.js';

const R = Math.round, TAU = Math.PI * 2;
/**
 * WHAT A ROLE LOOKS LIKE. face hair hat beard glass: heads12.js · cut: coat (open, to hem) jacket (to the hips) robe dress · hem: how high over the floor the coat or skirt ends, shares of
 * the height · flare: how much wider it gets · sleeve: 1 long, less: bare from there · collar: high shirt tie roll white round open · over: apron bib vest · belt · boots: shares of the
 * height · build: breadth · marks: badge scope bands cross pouch pack air strap buttons patch stripes hood scarf shawl
 * @type {Record<string, any>}
 */
export const LOOKS = {
  researcher:  { face: 'lean', hair: 'swept', cut: 'coat', hem: 0.27, flare: 1, collar: 'high', belt: 1 },
  archivist:   { gloves: 'wW', face: 'lean', hair: 'side', glass: 'round', cut: 'jacket', hem: 0.4, collar: 'shirt', marks: ['patch'], build: 0.92 },
  guard:       { face: 'square', hair: 'crop', hat: 'peak', cut: 'jacket', hem: 0.45, collar: 'shirt', belt: 1, marks: ['badge', 'pouch'], build: 1.1, boots: 0.1 },
  policeman:   { face: 'lean', hair: 'crop', hat: 'peak', beard: 'moustache', cut: 'jacket', hem: 0.38, collar: 'high', belt: 1, marks: ['badge', 'buttons', 'pouch'], build: 1.04 },
  soldier:     { face: 'square', hair: 'crop', hat: 'helmet', cut: 'jacket', hem: 0.42, collar: 'high', belt: 1, marks: ['pouch', 'pack'], build: 1.08, boots: 0.15 },
  doctor:      { face: 'hook', hair: 'side', glass: 'half', cut: 'coat', hem: 0.3, collar: 'shirt', marks: ['scope'] },
  nurse:       { face: 'soft', hair: 'bun', hat: 'nurse', cut: 'dress', hem: 0.27, flare: 2, sleeve: 0.5, collar: 'white', belt: 1, build: 0.88 },
  surgeon:     { face: 'lean', hair: 'none', hat: 'scrub', cut: 'jacket', hem: 0.42, sleeve: 0.5, collar: 'open' },
  scientist:   { face: 'soft', hair: 'bob', glass: 'round', cut: 'coat', hem: 0.33, collar: 'shirt', build: 0.9 },
  worker:      { face: 'round', hair: 'crop', hat: 'hard', beard: 'stubble', cut: 'jacket', hem: 0.46, collar: 'shirt', over: 'vest', belt: 1, marks: ['bands'], build: 1.12 },
  miner:       { face: 'lean', hair: 'crop', hat: 'hard', lamp: 1, beard: 'short', cut: 'jacket', hem: 0.43, collar: 'roll', belt: 1, marks: ['pack', 'strap'], build: 1.04, boots: 0.13 },
  engineer:    { face: 'lean', hair: 'crop', beard: 'short', cut: 'jacket', hem: 0.47, suit: 1, collar: 'high', belt: 1, marks: ['pouch'] },
  sailor:      { face: 'square', hair: 'crop', hat: 'knit', beard: 'stubble', cut: 'jacket', hem: 0.46, collar: 'roll', build: 1.1 },
  captain:     { face: 'hook', hair: 'crop', hat: 'peak', beard: 'full', cut: 'jacket', hem: 0.36, collar: 'high', marks: ['badge', 'buttons', 'stripes'], build: 1.12 },
  fisherman:   { face: 'round', hair: 'crop', hat: 'sou', beard: 'full', cut: 'coat', hem: 0.28, flare: 2, collar: 'high', build: 1.14, boots: 0.2 },
  farmer:      { face: 'lean', hair: 'crop', hat: 'straw', beard: 'stubble', cut: 'jacket', hem: 0.48, sleeve: 0.55, collar: 'shirt', over: 'bib', build: 1 },
  priest:      { face: 'lean', hair: 'side', cut: 'robe', hem: 0.05, flare: 1, collar: 'white', marks: ['buttons', 'cross'], build: 0.92 },
  nun:         { face: 'soft', hair: 'none', hat: 'veil', cut: 'robe', hem: 0.05, flare: 3, collar: 'none', belt: 1, marks: ['cross'], build: 0.86 },
  monk:        { face: 'hook', hair: 'none', hat: 'hood', beard: 'long', cut: 'robe', hem: 0.05, flare: 2, collar: 'none', rope: 1, wideSleeve: 1, build: 1 },
  baker:       { face: 'round', hair: 'crop', hat: 'toque', beard: 'moustache', cut: 'jacket', hem: 0.46, sleeve: 0.55, collar: 'round', over: 'apron', build: 1.2 },
  blacksmith:  { face: 'square', hair: 'bald', beard: 'full', cut: 'jacket', hem: 0.47, sleeve: 0.5, collar: 'round', over: 'apron', build: 1.24 },
  driver:      { face: 'round', hair: 'crop', hat: 'flat', beard: 'moustache', cut: 'jacket', hem: 0.45, collar: 'shirt', build: 1.12 },
  operator:    { face: 'lean', hair: 'slick', hat: 'headset', cut: 'jacket', hem: 0.48, collar: 'tie', belt: 1, build: 0.9 },
  child:       { face: 'child', hair: 'mop', cut: 'jacket', hem: 0.44, collar: 'round', build: 0.95, marks: ['scarf'] },
  girl:        { face: 'child', hair: 'plaits', cut: 'dress', hem: 0.24, flare: 2, collar: 'white', build: 0.85 },
  oldMan:      { face: 'hook', hair: 'ring', hat: 'flat', beard: 'moustache', glass: 'round', cut: 'jacket', hem: 0.38, collar: 'shirt', build: 0.95, marks: ['scarf'] },
  oldWoman:    { face: 'hook', hair: 'bun', cut: 'dress', hem: 0.13, flare: 2, collar: 'none', marks: ['shawl'], build: 0.98 },
  businessman: { face: 'square', hair: 'slick', cut: 'jacket', hem: 0.43, collar: 'tie', build: 1.02 },
  patient:     { face: 'lean', hair: 'mop', cut: 'dress', hem: 0.27, flare: 1, sleeve: 0.5, collar: 'open', build: 0.84 },
  woman:       { face: 'soft', hair: 'long', cut: 'jacket', hem: 0.37, flare: 1, collar: 'high', belt: 1, build: 0.88 },
  man:         { face: 'round', hair: 'side', beard: 'stubble', cut: 'jacket', hem: 0.44, collar: 'shirt' },
  diver:       { face: 'lean', hair: 'none', hat: 'copper', cut: 'jacket', hem: 0.45, suit: 1, collar: 'none', belt: 1, marks: ['weights'], build: 1.3, boots: 0.07, thick: 1.25 },
  astronaut:   { face: 'lean', hair: 'none', hat: 'bubble', cut: 'jacket', hem: 0.45, suit: 1, collar: 'none', belt: 1, marks: ['air', 'patch'], build: 1.26, boots: 0.09, thick: 1.3 },
  shadow:      { face: 'lean', hair: 'logo', cut: 'jacket', hem: 0.45, collar: 'vee', flat: 1, build: 1.02 },
  figure:      { face: 'lean', hair: 'crop', cut: 'coat', hem: 0.24, collar: 'high', flat: 1, build: 0.92 },
};
const lum = (/** @type {number} */ c) => 0.3 * (c >> 16) + 0.59 * ((c >> 8) & 255) + 0.11 * (c & 255);
/** four tones of a ramp: dark fold, shade, cloth, edge of light @param {ArrayLike<number>} r */
const four = (r) => (r.length > 4 ? [r[0], r[1], r[2], r[3]] : [r[0], r[1], r[2], r[3] ?? r[2]]);

/** the letters of a role → its colours, all out of the ramps it wears @param {any} role a row of ROLES @param {any} [row] laid over its own @param {any} [W] the wardrobe */
export function tonesOf(role, row = role.row, W = /** @type {any} */ ({})) {
  const c = row.colors, D = row.drape, coat = D ? c[D.ramp] : c.top, second = D ? c.top : c.over ?? c.top, skirt = c.skirt ?? coat, legs = c.legs, hatOf = (/** @type {any} */ g) => g.parts.crown ?? g.parts.shell ?? g.parts.felt ?? g.parts.knit ?? g.parts.toque ?? g.parts.plate, gear = role.gear ?? [], dome = gear.map(hatOf).find(Boolean)?.ramp ?? c.hat ?? (row.drape?.hood === 'up' ? coat : W.black);
  /** @type {Record<string, number>} */ const L = {}; const set = (/** @type {string} */ k, /** @type {ArrayLike<number>} */ r) => { const q = four(r); for (let i = 0; i < 4; i++) L[k[i]] = q[i]; };
  set('KkcC', coat); set('UutT', second); set('VvqE', skirt); set('JjlL', legs); set('0123', c.shoes ?? legs); set('QQpP', dome); const h = c.hair ?? c.skin, light = lum(h[2]) > 90; L.a = h[light ? 2 : 1]; L.h = h[3]; L.z = h[light ? 1 : 0];
  const s = c.skin; L.o = s[0]; L.n = s[1]; L.d = s[2]; L.s = s[3] ?? s[2]; L.e = s[4]; L.m = s[3];
  L.w = W.white?.[4] ?? 0xecf0ee; L.W = W.white?.[2] ?? 0xa4aeb6; L.x = W.red?.[3] ?? 0xb44c3e; L.X = W.red?.[1] ?? 0x64201c; L.g = W.brass?.[3] ?? 0xbe9858; L.G = W.brass?.[1] ?? 0x5c4222; L.b = W.brown?.[3] ?? 0x6a4e39; L.B = W.brown?.[1] ?? 0x31231a; L.y = W.cream?.[4] ?? 0xece2c6; L.i = W.glass?.[4] ?? 0xa8ccd8; L.I = W.black?.[1] ?? 0x10131a; L.H = W.black?.[3] ?? 0x2c323e;
  // the far arm has letters of its own: its sleeve is as light as the near one (on a cloth that is nearly black: its edge of light), so that no hand ever hangs in the air; its hand is one shade darker
  L.f = lum(L.c) - lum(L.K) < 14 || lum(L.c) < 30 ? L.C : L.c; L['4'] = L.d; L['5'] = L.n; L['7'] = L.j; L['8'] = L.J;
  if (gear.some((/** @type {any} */ g) => g.parts.toque || g.parts.fold)) { L.w = (W.white ?? [])[4] ?? L.w; } return L;
}

/** the elbow between a shoulder and a hand: it folds one way only, the forearm towards the front of the upper arm (u ahead, v up) @returns {number[]} */
export function elbowOf(/** @type {number} */ su, /** @type {number} */ sv, /** @type {number} */ sz, /** @type {number} */ hu, /** @type {number} */ hv, /** @type {number} */ hz, /** @type {number} */ upper, /** @type {number} */ fore) {
  const du = hu - su, dv = hv - sv, dz = hz - sz, D = Math.hypot(du, dv) || 0.01, n = Math.min(Math.hypot(D, dz), (upper + fore) * 0.998), a = (upper * upper - fore * fore + n * n) / (2 * n), h = Math.sqrt(Math.max(0, upper * upper - a * a)), t = a / n;
  return [su + du * t + (dv / D) * h * 0.92, sv + dv * t - (du / D) * h * 0.92, sz + dz * t];
}

/** the bones of a body of onTwo.js in px, knees and ankles worked out @param {any} body @param {number} yaw how far it is turned from its side view, radians @returns {any} */
export function bonesOf(body, yaw = 0) {
  const J = body.J, p = body.pose, d = body.dims, c = Math.cos(yaw), s = Math.sin(yaw), at = (/** @type {number} */ u, /** @type {number} */ v, /** @type {number} */ z = 0) => [u * c - z * s, -v, z * c + u * s], ll = d.ll, H = d.H;
  /** @type {any} */ const K = { H, yaw, pelvis: at(J.hipU, J.hipV), chest: at(J.chestU, J.chestV), neck: at(J.neckU, J.neckV), head: at(J.headU, J.headV), shoulder: [], elbow: [], wrist: [], hand: [], hip: [], knee: [], ankle: [], heel: [], ball: [], toe: [], flat2: [], bow: J.bow };
  for (let i = 0; i < 2; i++) {
    const su = J.shU[i], sv = J.shV[i], sz = J.shZ[i], hu = J.handU[i], hv = J.handV[i], hz = J.handZ[i], [eu, ev, ez] = elbowOf(su, sv, sz, hu, hv, hz, d.la, d.lf ?? d.la * 0.96), n = Math.hypot(hu - eu, hv - ev, hz - ez) || 1, b = 0.045 * H / n;
    K.shoulder.push(at(su, sv, sz)); K.elbow.push(at(eu, ev, ez)); K.wrist.push(at(hu - (hu - eu) * b, hv - (hv - ev) * b, hz - (hz - ez) * b)); K.hand.push(at(hu, hv, hz));
    // the foot: flat, or up about its ball, or up about its heel
    const fu = J.footU[i], fv = J.footV[i], a = p.heel?.[i] ?? 0, z = J.footZ[i] * (0.4 + 0.9 * Math.abs(s)), up = d.shoe, ball = 0.072 * H, back = -0.035 * H, toe = 0.118 * H, ca = Math.cos(a), sa = Math.sin(a);
    const pu = a > 0 ? fu + ball : fu + back, turn = (/** @type {number} */ x, /** @type {number} */ y) => { const X = x - (pu - fu); return [pu + X * ca + y * sa, fv - X * sa + y * ca]; }, an = turn(0, up), he = turn(back, 0), ba = turn(ball, 0), to = a > 0 ? [fu + toe, fv] : turn(toe, 0);
    const hz2 = (i ? -1 : 1) * d.hw * (0.42 + 0.25 * Math.abs(s)), hipU = J.hipU, hipV = J.hipV; let du = an[0] - hipU, dv = an[1] - hipV, L = Math.hypot(du, dv) || 1; const reach = 2 * ll * 0.999; if (L > reach) { du *= reach / L; dv *= reach / L; L = reach; }
    const half = L / 2, up2 = Math.sqrt(Math.max(0, ll * ll - half * half)), ku = hipU + du / 2 - (dv / L) * up2, kv = hipV + dv / 2 + (du / L) * up2;
    const lift = i && H >= 44 && !K.flat ? 1 : 0; an[1] += lift; he[1] += lift; ba[1] += lift; to[1] += lift;
    K.flat2.push(at(fu, fv, z)); K.hip.push(at(hipU, hipV, hz2)); K.knee.push(at(ku, kv, hz2 * 0.9)); K.ankle.push(at(an[0], an[1], z)); K.heel.push(at(he[0], he[1], z)); K.ball.push(at(ba[0], ba[1], z)); K.toe.push(at(to[0], to[1], z));
  }
  return K;
}

/** the bones of a pose of sets/motion.js, in the lengths of a body of onTwo.js @param {any} P a pose @param {any} d body.dims @param {(P: any, o: any, out?: any) => any} solve solveFigure @param {any} [out] kept for the next time */
export function bonesOfPose(P, d, solve, out) {
  const H = d.H, fore = d.lf ?? d.la * 0.96, J = solve(P, { leg: [d.ll, d.ll], arm: [d.la, fore * 0.86], ankle: d.shoe, trunk: d.shV - d.hipV, neck: 0.045 * H, head: 0.185 * H, hand: 0.055 * H, foot: 0.072 * H, shoulder: d.sw * 0.85, hip: d.hw * 0.42, view: 0 }, out), leg = 2 * d.ll + d.shoe, lift = H >= 44 && P.lie < 0.5 ? 1 : 0, far = (/** @type {number[]} */ q) => [q[0], q[1] - lift, q[2]];
  /** @type {any} */ const K = { H, J, yaw: 0, bow: P.bow, palm: [0, 0], flat2: [], hand: [] }; for (const n of ['pelvis', 'chest', 'neck', 'head']) K[n] = Array.from(J[n]); for (const n of ['shoulder', 'elbow', 'wrist', 'hip', 'knee']) K[n] = [Array.from(J[n][0]), Array.from(J[n][1])]; for (const n of ['ankle', 'heel', 'ball', 'toe']) K[n] = [Array.from(J[n][0]), far(J[n][1])];
  for (let i = 0; i < 2; i++) { const w = J.wrist[i], k = J.knuckle[i], n = Math.hypot(k[0] - w[0], k[1] - w[1]); K.hand.push([w[0] + (k[0] - w[0]) * 0.75, w[1] + (k[1] - w[1]) * 0.75, w[2] + (k[2] - w[2]) * 0.75]); K.palm[i] = n > 0.022 * H ? Math.atan2(k[1] - w[1], k[0] - w[0]) : NaN; K.flat2.push([P.feet[3 * i] * leg, -P.feet[3 * i + 2] * leg, 0]); }
  return K;
}
/** the same bones, turned about the line from head to feet @param {any} K @param {number} a @param {any} d */
export function turned(K, a, d) {
  const c = Math.cos(a), s = Math.sin(a), f = (/** @type {number[]} */ q, /** @type {number} */ z) => { const x = q[0]; q[0] = x * c - z * s; q[2] = z * c + x * s; };
  for (const n of ['pelvis', 'chest', 'neck', 'head']) f(K[n], K[n][2]); for (const n of ['shoulder', 'elbow', 'wrist', 'hand', 'hip', 'knee', 'ankle', 'heel', 'ball', 'toe', 'flat2']) for (let i = 0; i < 2; i++) { const e = i ? -1 : 1, leg = ['hip', 'knee', 'ankle', 'heel', 'ball', 'toe', 'flat2'].includes(n); f(K[n][i], leg ? e * d.hw * (0.45 + 0.35 * Math.abs(s)) : n === 'shoulder' ? e * d.sw * 0.58 : K[n][i][2] + (Math.abs(K[n][i][2]) < d.sw * 0.7 ? e * d.sw * 0.3 : 0)); }
  K.yaw = a; K.palm = [NaN, NaN]; K.out = null; return K;
}
/** the hand of a pose by the curl of its fingers: a name of hands.js @param {any} P @param {number} i */
export const handOfPose = (P, i) => { const t = P.curl[3 * i], a = P.curl[3 * i + 1], r = P.curl[3 * i + 2]; return a < 0.3 && r > 0.5 ? 'point' : r > 0.82 ? 'fist' : r > 0.5 ? 'grip' : a > 0.35 && t > 0.3 ? 'pinch' : r > 0.14 ? 'relaxed' : t < 0.12 ? 'spread' : 'flat'; };
/** between two sets of bones, for the one or two pictures in which a movement goes over into another @param {any} A @param {any} B @param {number} k */
export function mixBones(A, B, k) {
  const m = (/** @type {number[]} */ a, /** @type {number[]} */ b) => a.map((v, i) => v + (b[i] - v) * k); /** @type {any} */ const K = { ...B, palm: k < 0.5 ? A.palm : B.palm };
  for (const n of ['pelvis', 'chest', 'neck', 'head']) K[n] = m(A[n], B[n]); for (const n of ['shoulder', 'elbow', 'wrist', 'hand', 'hip', 'knee', 'ankle', 'heel', 'ball', 'toe', 'flat2']) K[n] = [m(A[n][0], B[n][0]), m(A[n][1], B[n][1])]; return K;
}

/**
 * A figure, ready to be drawn in any pose.
 * @param {string} name a name of LOOKS @param {any} role its row of ROLES (ramps) @param {number} H px it stands tall @param {{ look?: any, row?: any, W?: any, dye?: ((c: number) => number) | null, rim?: { color: number, from: number[] } | null }} [o]
 */
export function createFigure(name, role, H, o = {}) {
  name = name.split(':')[0];
  const q = o.look ?? LOOKS[name] ?? LOOKS.man, k = H / 62, L = tonesOf(role, o.row ?? role.row, o.W), pal = new Int32Array(128), w = (/** @type {number} */ n, least = 1) => Math.max(least, R(n * k)), B = (q.build ?? 1) * (role.k < 0.8 ? 0.9 : 1), T = q.thick ?? 1, has = (/** @type {string} */ m) => q.marks?.includes(m);
  for (const c in L) { if (name === 'shadow' || name === 'miya' || name === 'narrator') L[c] = c === 'G' ? 0x5c4222 : c === 'g' ? 0x8a6a3b : L.c; pal[c.charCodeAt(0)] = o.dye ? o.dye(L[c]) : L[c]; }
  const pad = Math.ceil(H * 1.1) + 12, S = sheet(pad * 2, H + 58, -pad, -H - 34), far = H < 46 && role.k >= 0.8 || H < 30, big = H >= 112;
  /** @type {number[]} */ let runs = [], over = []; let top = 0, lampAt = /** @type {number[] | null} */ (null);

  /** a piece of an arm or a leg: as broad all along as its two ends say, an edge of light on one side @param {string} c @param {number[]} a @param {number[]} b @param {string} [lit] @param {string} [dim] */
  const limb = (c, a, b, wa, wb, lit = '', dim = '') => {
    const x0 = R(a[0]), y0 = R(a[1]), x1 = R(b[0]), y1 = R(b[1]), dx = x1 - x0, dy = y1 - y0, steep = Math.abs(dy) >= Math.abs(dx), n = Math.max(Math.abs(dx), Math.abs(dy), 1), m = Math.min(Math.abs(dx), Math.abs(dy)) / n, f = Math.sqrt(1 + m * m);
    for (let i = 0; i <= n; i++) { const t = i / n, x = R(x0 + dx * t), y = R(y0 + dy * t), W2 = Math.max(1, R((wa + (wb - wa) * t) * f)), h = W2 >> 1; if (steep) { S.box(c, x - h, y, W2, 1); if (dim && W2 > 3) S.box(dim, x - h, y); if (lit && W2 > 2) S.box(lit, x - h + W2 - 1, y); } else { S.box(c, x, y - h, 1, W2); if (dim && W2 > 3) S.box(dim, x, y - h + W2 - 1); if (lit && W2 > 2) S.box(lit, x, y - h); } }
  };
  /** a joint: a block with its corners off @param {string} c @param {number[]} p @param {number} s */
  const joint = (c, p, s) => { const x = R(p[0]) - (s >> 1), y = R(p[1]) - (s >> 1); if (s > 3) { S.box(c, x + 1, y, s - 2, s); S.box(c, x, y + 1, s, s - 2); } else S.box(c, x, y, s, s); };
  const mid = (/** @type {number[]} */ a, /** @type {number[]} */ b, /** @type {number} */ t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 0];

  /** a foot in its shoe @param {any} K @param {number} i @param {string} c mass @param {string} e its light @param {string} u the sole */
  function shoe(K, i, c, e, u) {
    const a = K.ankle[i], h = K.heel[i], b = K.ball[i], t = K.toe[i], tall = w(3, 2), flat = Math.abs(h[1] - b[1]) < 1.1 * k, x0 = R(h[0]), y0 = R(h[1]), x1 = R(t[0]), y1 = R(t[1]);
    if (flat) { const n = Math.max(w(5), R((x1 - x0 + 1) * (K.out?.[i] ?? 1))), y = R((h[1] + b[1]) / 2); S.box(c, x0, y - tall, n - w(1), tall); S.box(c, x0, y - tall + 1, n, tall - 1); S.box(c, R(a[0]) - w(2), y - tall - w(1), w(4, 2), w(2)); S.box(u, x0, y - 1, n, 1); if (e) S.box(e, x0 + R(n * 0.55), y - tall, Math.max(1, R(n * 0.2)), 1); return; }
    const up = (/** @type {number[]} */ p, /** @type {number} */ r) => { const X = b[0] - h[0], Y = b[1] - h[1], n = Math.hypot(X, Y) || 1; return [p[0] + (Y / n) * r, p[1] - (X / n) * r]; }, pts = [h, b, t, up(t, tall * 0.7), up(b, tall * 0.95), up(mid(h, b, 0.55), tall * 1.2), up(h, tall * 1.1)];
    S.poly(c, pts.flatMap((p) => [R(p[0]), R(p[1]) - 1])); joint(c, a, w(4, 2)); S.line(u, [x0, y0 - 1, R(b[0]), R(b[1]) - 1, x1, y1 - 1]); if (e) { const g = up(b, tall * 0.9); S.box(e, R(g[0]), R(g[1])); }
  }
  /** a leg: thigh, knee, shin, ankle @param {any} K @param {number} i */
  function leg(K, i) {
    const dark = i === 1, bare = q.bare || name === 'nurse' || name === 'patient' || name === 'girl' || name === 'oldWoman', [c, e, f] = dark ? (bare ? ['d', '', 'n'] : ['j', '', 'J']) : bare ? ['s', '', 'd'] : ['l', 'L', 'j'], a = K.hip[i], n = K.knee[i], g = K.ankle[i], wide = (B - 1) * 0.5 + 1, tw = w(6.4 * wide * T, 3), kw = w(5 * wide * T, 2), cw = w(4.6 * wide * T, 2), aw = w(3.4 * T, 2);
    if (q.barefoot) shoe(K, i, dark ? 'd' : 's', '', dark ? 'n' : 'd'); else shoe(K, i, dark ? '1' : '2', dark ? '' : '3', '0');
    const calf = mid(n, g, 0.36), low = q.shorts ? (dark ? 'd' : 's') : c, lit = q.shorts ? '' : e; limb(c, a, n, tw, kw, e); if (!q.shorts) joint(c, n, kw); limb(low, n, calf, kw, cw, lit); limb(low, calf, g, cw, aw, lit); if (q.shorts) { const u = mid(n, g, 0.16); limb(c, n, u, kw + 1, kw + 2, e); S.box(f, R(u[0]) - ((kw + 2) >> 1), R(u[1]), kw + 2, 1); }
    // the fold in the hollow of the knee, and the knee itself
    const bend = Math.atan2(n[1] - a[1], n[0] - a[0]) - Math.atan2(g[1] - n[1], g[0] - n[0]), deep = Math.abs(Math.atan2(Math.sin(bend), Math.cos(bend))); if (H >= 40 && deep > 0.4) { S.box(f, R(n[0]) - (kw >> 1), R(n[1]), w(2), 1); if (!dark) S.box(e, R(n[0]) + (kw >> 1) - 1, R(n[1]) - 1, 1, w(2)); } else if (H >= 52 && !dark) S.box(f, R(n[0]) - (kw >> 1), R(n[1]) + 1, w(2), 1);
    if (q.boots) { const u = mid(n, g, 1 - Math.min(0.95, (q.boots * H) / Math.max(1, Math.hypot(n[0] - g[0], n[1] - g[1])))), y = dark ? '1' : '2'; limb(y, u, g, cw, aw + 1, dark ? '' : '3'); S.box('0', R(u[0]) - (cw >> 1), R(u[1]), cw, 1); }
    else if (q.suit && T > 1) S.box(f, R(g[0]) - (aw >> 1), R(g[1]) - w(2), aw, 1);
  }
  /** an arm in its sleeve, and its hand @param {any} K @param {number} i @param {{ hands: string[], lower?: boolean, upper?: boolean }} v */
  function arm(K, i, v) {
    const dark = i === 1, c = dark ? 'f' : 'c', e = dark ? '' : 'C', f = 'K', s = K.shoulder[i], n = K.elbow[i], g = K.wrist[i], up = w(4.6 * (0.5 + B / 2) * T, 2), el = w(4 * T, 2), wr = w((q.wideSleeve ? 5 : 3.2) * T, 2), cut = q.sleeve ?? 1, bare = dark ? '4' : 's', skin = '';
    const rim = (/** @type {number[]} */ a, /** @type {number[]} */ b, /** @type {number} */ wa, /** @type {number} */ wb) => { if (H >= 40) limb(f, a, b, wa + 2, wb + 2); };   // one dark dot round it, where it lies over the body or before a pale ground
    if (v.upper !== false) { rim(mid(s, n, 0.25), n, up, el); if (cut <= 0.5) { const m = mid(s, n, cut * 1.7); limb(bare, m, n, w(3.4), w(3.2), skin); limb(c, s, m, up, up, e); S.box(f, R(m[0]) - (up >> 1), R(m[1]), up, 1); } else limb(c, s, n, up, el, e); joint(c, s, up); if (!dark && H >= 50) S.box(e, R(s[0]) - w(1) + 1, R(s[1]) - (up >> 1), w(2), 1); }
    if (v.lower === false) return;
    const mc = cut < 1 ? bare : c, me = cut < 1 ? skin : e, W2 = cut < 1 ? w(3) : el, W3 = cut < 1 ? w(2.4, 2) : wr; rim(n, g, W2, W3); if (v.upper === false) joint(cut <= 0.5 ? bare : c, n, W2); else joint(cut <= 0.5 ? bare : c, n, cut <= 0.5 ? w(3.2) : el); limb(mc, n, g, W2, W3, me);
    if (cut > 0.5 && cut < 1) { const m = mid(n, g, 0.15); limb(c, n, m, el, el, e); }
    // a fold where the elbow closes
    const bend = Math.atan2(n[1] - s[1], n[0] - s[0]) - Math.atan2(g[1] - n[1], g[0] - n[0]); if (H >= 50 && Math.abs(Math.sin(bend)) > 0.5 && !dark) { const m = mid(n, mid(s, g, 0.5), 0.35); S.box(f, R(m[0]), R(m[1]), w(1), w(1)); }
    hand(K, i, v.hands[i]);
  }
  /** the hand on the wrist @param {any} K @param {number} i @param {string} what @param {any} [to] */
  function hand(K, i, what, to = S) {
    const n = K.elbow[i], g = K.wrist[i], p = K.hand[i], dark = i === 1; if (!what) return; let a = Math.atan2(p[1] - n[1], p[0] - n[0]); if (K.palm?.[i] !== undefined && Number.isFinite(K.palm[i])) a = K.palm[i]; if (far) { to.box(dark ? '5' : 's', R(p[0]) - 1, R(p[1]) - 1, 2, 2); return; }
    if (q.gloves === 'bB') limb(dark ? 'B' : 'b', mid(g, n, 0.5), g, w(5), w(4), ''); const cuff = q.sleeve && q.sleeve < 1 ? '' : 'K'; if (cuff && H >= 40 && to === S) { const r = (w((q.wideSleeve ? 5 : 3.2) * T, 2) >> 1), sx = Math.abs(Math.cos(a)) < 0.7; if (sx) S.box(cuff, R(g[0]) - r, R(g[1]), r * 2 + (T > 1 ? 1 : 0), 1); else S.box(cuff, R(g[0]), R(g[1]) - r, 1, r * 2); }
    const h = handSprite(what, H, a), t = sheet(h.w, h.h); t.stamp(0, 0, h.rows); if (dark) t.swap('s', 'd'); if (q.gloves) t.swap('s', q.gloves[0]).swap('d', q.gloves[1]).swap('n', q.gloves === 'wW' ? 'H' : 'K'); if (T > 1) t.swap('s', dark ? 'j' : 'L').swap('d', dark ? 'J' : 'l').swap('n', 'J'); if (dark) t.swap('d', '4').swap('n', '5').swap('j', '7').swap('J', '8'); to.lay(t, R(p[0]) - h.x, R(p[1]) - h.y);
  }
  /** the corners of the trunk from its side: [back, front] at the shoulders, the chest, the waist, the hips @param {any} K */
  function trunk(K, fr) {
    const N = K.neck, C = K.chest, P = K.pelvis, ax = P[0] - N[0], ay = P[1] - N[1], n = Math.hypot(ax, ay) || 1, ux = ay / n, uy = -ax / n, lean = (/** @type {number[]} */ p, /** @type {number} */ out) => [R(p[0] + ux * out), R(p[1] + uy * out)], wide = (/** @type {number} */ a, /** @type {number} */ b) => (a + (b - a) * fr) * k * B;
    const at = (/** @type {number} */ t) => mid(N, P, t), row = (/** @type {number} */ t, /** @type {number} */ back, /** @type {number} */ front) => { const m = at(t); return [lean(m, -back), lean(m, front)]; }; void C;
    return [row(0.06, wide(3.4, 4.8), wide(2.6, 4.8)), row(0.2, wide(5.6, 7.2), wide(4.6, 7.2)), row(0.45, wide(5.4, 6.5), wide(5.4, 6.5)), row(0.78, wide(4.4, 5.8), wide(4.4, 5.8)), row(1.02, wide(5, 6.4), wide(4.6, 6.4))];
  }
  /** the trunk in its clothes, skirts and tails with it @param {any} K @param {number} fr 0 from the side, 1 from the front or behind @param {boolean} back */
  function torso(K, fr, back, v0 = /** @type {any} */ ({})) {
    const t = trunk(K, fr), flatten = (/** @type {number[][][]} */ rows) => [...rows.map((r) => r[1]), ...rows.slice().reverse().map((r) => r[0])].flat(), skirted = q.cut === 'coat' || q.cut === 'robe' || q.cut === 'dress' || q.hem < 0.42, sk = q.cut === 'dress' ? ['V', 'v', 'q', 'E'] : ['K', 'k', 'c', 'C'];
    const waist = t[3], hips = t[4], hemY = R(-Math.max(q.hem * H, 2 + k));
    // down on the floor, or bent flat: the cloth lies along the thighs, it does not hang
    const laid = fr < 0.5 && (-K.pelvis[1] < 0.27 * H || Math.abs(K.neck[1] - K.pelvis[1]) < 0.5 * Math.hypot(K.neck[0] - K.pelvis[0], K.neck[1] - K.pelvis[1]));
    if (skirted && laid) {
      const long = q.cut === 'robe' ? 1 : q.cut === 'jacket' ? 0.55 : 0.85;
      for (const i of [1, 0]) { const e = mid(K.hip[i], K.knee[i], long); limb(i ? sk[1] : sk[2], K.hip[i], e, w(8.5 * (0.5 + B / 2)), w(7), i ? '' : sk[3]); if (q.cut === 'robe') limb(i ? sk[1] : sk[2], K.knee[i], mid(K.knee[i], K.ankle[i], 0.8), w(7), w(6), i ? '' : sk[3]); }
    } else if (skirted) {
      // the skirt hangs from the hips and lies on the legs: behind the one that is behind, before the one that is before
      const flare = (q.flare ?? 1) * k, y = Math.max(hips[0][1] + 2, Math.min(hemY, hips[0][1] + R((0.47 - q.hem) * H) + 2)), atY = (/** @type {number} */ i) => { const a = K.hip[i], n = K.knee[i], g = K.ankle[i]; if (n[1] >= y) return a[0] + (n[0] - a[0]) * Math.min(1, (y - a[1]) / Math.max(1, n[1] - a[1])); return n[0] + (g[0] - n[0]) * Math.max(0, Math.min(1, (y - n[1]) / Math.max(1, g[1] - n[1]))); };
      const xs = [atY(0), atY(1)], kn = [K.knee[0], K.knee[1]].filter((p) => p[1] < y), half = 3 * k * B, lo = Math.min(...xs) - half - flare, hi = Math.max(...xs) + half + flare * 0.5, loF = Math.min(lo, K.pelvis[0] - 5.4 * k * B - flare), hiF = Math.max(hi, K.pelvis[0] + 4.6 * k * B + flare * 0.5), tl = v0.trail ?? 0, x0 = R((fr > 0.5 ? 0 : -Math.max(0, tl)) + (fr > 0.5 ? K.pelvis[0] - 6.6 * k * B - flare : -hips[0][1] < 0.34 * H ? Math.max(loF, hips[0][0] - 2 * k) : loF)), x1 = R((fr > 0.5 ? 0 : Math.max(0, -tl)) + (fr > 0.5 ? K.pelvis[0] + 6.6 * k * B + flare : hiF));
      const front = (kn.length || Math.min(K.knee[0][1], K.knee[1][1]) < K.pelvis[1] + 9 * k) && fr < 0.5 ? (kn.length ? kn : [K.knee[0], K.knee[1]]).reduce((a, b) => (b[0] > a[0] ? b : a)) : null, lap = front && front[0] + 3 * k > hips[1][0] ? [R(front[0] + 2.6 * k), R(front[1] - 2.4 * k)] : null, sit = lap && lap[1] < hips[1][1] + 5 * k && -K.pelvis[1] < 0.4 * H;
      const high = front && !sit && front[0] > hips[1][0] + 3 * k && front[1] < K.pelvis[1] + 10.5 * k, stay = Math.min(...xs) === xs[0] ? 0 : 1, sx = high ? R(Math.max(x0 + 5 * k, Math.min(xs[stay], K.pelvis[0] + 2 * k) + half)) : 0;
      const pts = high ? [...waist[1], ...lap, R(front[0] + 2 * k), R(front[1] + 3 * k), Math.max(sx, R(K.pelvis[0] + 3 * k)), R(Math.max(front[1] + 3 * k, hips[1][1] + 6 * k)), sx, y, x0, y, hips[0][0] - R(flare * 0.3), hips[0][1], ...waist[0]] : [...waist[1], ...(lap ? lap : [hips[1][0] + R(flare * 0.3), hips[1][1]]), lap ? Math.max(lap[0], Math.min(x1, lap[0] + 1)) : x1, y, sit ? R(front[0] - 3 * k) : x0, y, ...(sit ? [hips[0][0], R(hips[0][1] + 2 * k)] : [hips[0][0] - R(flare * 0.3), hips[0][1]]), ...waist[0]];
        // a coat is open in front: the leg that goes ahead comes out of it, and the cloth stays with the other one
      const step2 = high && q.cut !== 'dress' && q.cut !== 'robe', i2 = front === K.knee[0] ? 0 : 1, out2 = step2 ? mid(K.hip[i2], K.knee[i2], 0.62) : null;
      if (step2) { const d2 = i2 === 1; if (d2) { limb('j', K.hip[1], K.knee[1], w(6.4), w(5)); } S.poly(sk[d2 ? 1 : 2], [...waist[1], R(hips[1][0] + k), hips[1][1], R(out2[0] + 2.6 * k), R(out2[1] - 2 * k), R(out2[0] + 1.4 * k), R(out2[1] + 4 * k), R(K.pelvis[0]), R(hips[1][1] + 8 * k), ...waist[0]]); S.poly(sk[2], [...waist[1], hips[1][0], hips[1][1], Math.max(sx - w(1), x0 + w(4)), y, x0, y, hips[0][0] - R(flare * 0.3), hips[0][1], ...waist[0]]); }
      else S.poly(sk[2], pts);
      if (H >= 36) {
        const px = R(K.pelvis[0]), fx = step2 ? Math.max(sx - w(1), x0 + w(4)) : high ? sx : lap ? Math.max(lap[0], Math.min(x1, lap[0] + 1)) : x1;
        // the half turned from the light is one flat shade; one fold, one edge of light
        if (fr < 0.5 && !sit) { const m = R(x0 + (fx - x0) * 0.42); S.poly(sk[1], [hips[0][0] - R(flare * 0.3), hips[0][1] - 1, px - w(1), hips[0][1] - 1, m, y, x0, y], sk[2]); }
        if (fr >= 0.5) S.poly(sk[1], [waist[0][0], waist[0][1], px - w(1), waist[0][1], px - w(2), y, x0, y], sk[2]);
        if (!high) S.line(sk[3], [...(lap ? lap : [hips[1][0] + R(flare * 0.3), hips[1][1]]), fx, y]);
        if (q.cut === 'coat' && !back && !sit && !high) S.line(sk[0], [R(waist[1][0] - 2 * k), waist[1][1] + 1, R(fx - Math.max(2, (fx - x0) * 0.28)), y]);
        if (q.cut === 'robe' || q.cut === 'dress') for (const g of q.cut === 'robe' ? [0.28, 0.66] : [0.6]) S.line(sk[0], [R(x0 + (fx - x0) * (0.3 + g * 0.4)), R(hips[0][1] + (y - hips[0][1]) * 0.3), R(x0 + (fx - x0) * g), y - 1], sk[1] + sk[2]);
        if (!sit) S.line(sk[0], [x0, y, fx, y], sk[1] + sk[2]);
      }
    }
    S.poly('c', flatten(t)); const m = (/** @type {number} */ r, /** @type {number} */ f) => [R(t[r][0][0] + (t[r][1][0] - t[r][0][0]) * f), R(t[r][0][1] + (t[r][1][1] - t[r][0][1]) * f)];
    if (H >= 36) { S.poly('k', [...t[0][0], ...m(0, 0.5), ...m(1, 0.46), ...m(2, 0.42), ...m(3, 0.42), ...m(4, 0.42), ...t[4][0], ...t[3][0], ...t[2][0], ...t[1][0]], 'c'); if (!back) S.line('C', [...t[1][1], ...t[2][1], ...t[3][1]], 'ck'); else S.line('C', [...t[0][1], ...t[1][1]], 'ck'); }
    if (!skirted) { // a jacket: its lower edge, and the trousers under it
      const e = mid(K.neck, K.pelvis, Math.min(1.14, (0.84 - q.hem) / 0.35)); if (q.suit) { S.line('K', [...t[3][0], ...t[3][1]]); } else if (H >= 36) { S.poly('c', [...t[3][1], ...t[4][1], t[4][1][0], R(e[1]) + w(1), t[4][0][0], R(e[1]) + w(1), ...t[4][0], ...t[3][0]]); S.poly('k', [...t[3][0], ...m(3, 0.42), m(4, 0.42)[0], R(e[1]) + w(1), t[4][0][0], R(e[1]) + w(1), ...t[4][0]], 'c'); S.line('K', [t[4][0][0], R(e[1]) + w(1), t[4][1][0], R(e[1]) + w(1)]); } }
    details(K, t, m, fr, back);
  }
  /** what is on the clothes @param {any} K @param {number[][][]} t @param {(r: number, f: number) => number[]} m */
  function details(K, t, m, fr, back) {
    if (H < 36) return; const f = fr > 0.5, fx = f ? 0.5 : 0.84, line = (/** @type {string} */ c, /** @type {number[]} */ p) => S.line(c, p);
    if (q.over === 'vest') { S.poly('t', [...m(1, 0.12), ...m(1, 0.9), ...t[2][1], ...t[3][1], ...t[3][0], ...t[2][0]]); S.poly('u', [...m(1, 0.12), ...m(1, 0.4), ...m(2, 0.38), ...m(3, 0.4), ...t[3][0], ...t[2][0]], 't'); }
    if ((q.over === 'bib' || q.over === 'apron') && !back) { const b = q.over === 'apron' ? 'tTuU' : 'tTuU', a0 = f ? 0.2 : 0.52; S.poly(b[0], [...m(1, a0), ...m(1, f ? 0.8 : 1), ...t[2][1], ...t[3][1], ...t[4][1], ...m(4, f ? 0 : 0.2), ...m(3, f ? 0 : 0.3), ...m(2, a0)]); line(b[1], f ? [...m(1, a0), ...m(1, 0.8)] : [...m(1, 0.98), ...m(2, 1), ...m(3, 1)]); line(b[2], [...m(1, a0), ...m(2, a0), ...m(3, f ? 0 : 0.3)]);
      line(b[0], [...m(0, 0.4), ...m(1, a0)]); if (q.over === 'apron') { const y = R(-(q.apron ?? 0.26) * H), n = Math.max(K.knee[0][0], K.knee[1][0]), lap = Math.min(K.knee[0][1], K.knee[1][1]) > y - 14 * k; if (lap) { const x1 = R(Math.max(t[4][1][0], Math.min(n + 2 * k, t[4][1][0] + 5 * k))); S.poly(b[0], [...m(4, f ? 0 : 0.25), ...t[4][1], x1, y, R(x1 - 9 * k), y]); line(b[1], [...t[4][1], x1, y]); line(b[3], [x1, y, R(x1 - 9 * k), y]); } } }
    if (q.belt || q.over === 'apron') { line(q.cut === 'dress' ? 'V' : q.marks?.includes('weights') ? 'H' : 'K', [...t[3][0], ...t[3][1]]); if (!back && q.cut !== 'dress') S.box('g', m(3, f ? 0.5 : 0.9)[0], m(3, f ? 0.5 : 0.9)[1], w(1), w(1)); }
    if (q.rope) { line('y', [...t[3][0], ...t[3][1]]); if (!back) line('y', [...m(3, 0.8), m(3, 0.8)[0] + w(1), m(3, 0.8)[1] + w(9)]); }
    if (has('weights')) for (const g of [0.15, 0.5, 0.85]) S.box('H', m(3, g)[0] - 1, m(3, g)[1], w(3), w(3)).box('I', m(3, g)[0] - 1, m(3, g)[1] + w(3) - 1, w(3), 1);
    if (has('pouch')) { const p = m(3, 0.28); S.box('B', p[0] - w(2), p[1], w(4), w(4)); S.box('b', p[0] - w(2), p[1], w(4), 1); }
    if (has('strap')) line('B', [...m(0, 0.5), ...m(1, 0.7), ...m(3, 0.95)]);
    if (has('braces')) for (const g of f ? [0.28, 0.72] : [0.8]) line('B', [...m(0, g), ...m(1, g), ...m(3, g)]);
    if (has('bands')) { for (const r of [2, 3]) { const a = t[r][0], b = t[r][1], d = r === 3 ? -w(3) : 0; line('y', [a[0], a[1] + d, b[0], b[1] + d]); } }
    if (back) return;
    if (q.cut === 'coat' || (q.cut === 'jacket' && !q.over && !q.suit && !['roll', 'round', 'high'].includes(q.collar))) line('K', f ? [...m(0, 0.5), ...m(3, 0.5)] : [...m(1, 0.9), ...m(2, 0.8), ...m(3, 0.76), ...m(4, 0.76)]);
    if (q.collar === 'tie') { const a = m(0, f ? 0.5 : 0.9), b = m(2, f ? 0.5 : 0.94); S.poly('w', [a[0] - w(1), a[1], a[0] + w(1), a[1], ...b]); line(name === 'businessman' ? 'x' : 'I', [...a, ...b]); }
    if (q.collar === 'shirt' && q.cut !== 'dress' && !q.over) { const a = m(0, f ? 0.5 : 0.86), b = m(1, f ? 0.5 : 1); S.poly('T', [a[0] - w(1), a[1], a[0] + w(1), a[1], ...b], 'ckKC'); }
    if (has('buttons')) for (const g of [0.25, 0.55, 0.85]) { const a = m(1, f ? 0.55 : 0.86), b = m(3, f ? 0.55 : 0.86); S.box('g', R(a[0] + (b[0] - a[0]) * g), R(a[1] + (b[1] - a[1]) * g)); }
    if (has('badge')) { const p = m(1, f ? 0.72 : 0.78); S.box('g', p[0], p[1] + w(1), w(1), w(2)); }
    if (has('scope')) { const a = m(0, 0.8), b = m(1, 0.95), c = m(2, 0.9); line('I', [...a, ...b, ...c]); S.box('w', c[0], c[1], w(1), w(2)); }
    if (has('cross')) { const p = m(2, f ? 0.5 : 0.9); S.box('g', p[0], p[1] - w(2), w(1), w(5)).box('g', p[0] - 1, p[1] - w(1), w(1) + 2, w(1)); }
    if (has('patch')) { const p = m(1, f ? 0.3 : 0.7); S.box(name === 'astronaut' ? 'x' : 'B', p[0], p[1] + w(2), w(2), w(2)); }
  }
  /** neck and collar @param {any} K */
  function neck(K, fr, back) {
    const n = K.neck, h = K.head, a = mid(n, h, -0.1), b = mid(n, h, 0.72), c = q.collar; if (q.hat === 'copper' || q.hat === 'bubble') return; limb(back ? 'd' : 'n', a, b, w(4.6), w(4.4));
    if (H < 36) return; const x = R(n[0]), y = R(n[1]), f = fr > 0.5;
    if (c === 'high') { S.poly('c', [x - w(4), y + w(1), x - w(4), y - w(3), x - w(1), y - w(3), x + w(3), y - w(1), x + w(4), y + w(2)]); S.poly('k', [x - w(4), y + w(1), x - w(4), y - w(3), x - w(2), y - w(3), x, y + w(2)], 'c'); S.line('C', [x - w(1), y - w(3), x + w(3), y - w(1), x + w(4), y + w(1)]); if (!back) S.line('K', [x + w(f ? 0 : 2), y - w(1), x + w(f ? 0 : 3), y + w(3)]); }
    else if (c === 'vee') return;
    else if (c === 'roll' && q.fur) { S.box('W', x - w(5), y - w(2), w(11), w(4)); S.box('y', x - w(4), y - w(2), w(10), w(3)); S.box('W', x - w(2), y, w(2), w(1)); S.box('W', x + w(2), y - w(1), w(2), w(1)); }
    else if (c === 'roll') { S.poly('k', [x - w(3), y + 1, x - w(3), y - w(3), x + w(3), y - w(2), x + w(3), y + 1]); S.line('C', [x - w(3), y - w(3), x + w(3), y - w(2)]); }
    else if (c === 'shirt' || c === 'tie') { const g = c === 'tie' ? 'w' : q.cut === 'coat' || name === 'archivist' ? 'T' : 'C'; S.line(g, [x - w(3), y - w(1), x + w(3), y + w(1)]); S.line(g === 'w' ? 'W' : 'c', [x - w(3), y, x + w(2), y + w(1)]); }
    else if (c === 'white') { S.box('w', x - w(3), y - w(1), w(6), w(2)); if (!back) S.box('W', x - w(3), y, w(3), w(1)); }
    else if (c === 'round' || c === 'open') S.line('C', [x - w(3), y, x + w(3), y + w(1)]);
    if (has('scarf')) { const g = ['x', 'X']; S.box(g[0], x - w(3), y - w(2), w(7), w(3)).box(g[1], x - w(3), y, w(7), 1); S.box(g[1], x - w(4), y, w(2), w(6)); }
  }
  /** headphones, laid round the neck @param {any} K @param {boolean} front */
  function phones(K, front) {
    const x = R(K.neck[0]), y = R(K.neck[1]) + w(3); if (H < 40) return; const cup = (/** @type {number} */ u) => S.box('I', u, y - w(2), w(4), w(5)).box('H', u, y - w(2), w(4), 1).box('H', u + w(1), y, w(2), w(2));
    if (front) { S.line('H', [x - w(5), y - w(2), x - w(3), y - w(4)]).line('H', [x + w(5), y - w(2), x + w(3), y - w(4)]); cup(x - w(6)); cup(x + w(3)); } else { S.line('H', [x - w(5), y - w(3), x - w(4), y - w(1), x, y + w(1)]); cup(x + w(1)); }
  }
  /** the head: a drawing of dots, never a shape with light on it @param {any} K @param {string} view s f b @param {number} way 1 ahead, -1 looks behind @param {string} say */
  function headOf(K, view, way, say) {
    const V = /** @type {'s'} */ (view === 'q' ? 's' : view), t = sheet(25, 34, -6, -9), small = far, hat = small ? HAT8[FAR[q.hat]] : HAT12[q.hat], hw = small ? 9 : 13, hh = small ? 8 : 12, x0 = -(hw >> 1);
    if (H < 30) { const n = Math.max(3, R(H * 0.15)); t.box('a', -(n >> 1), 0, n, n).box('d', view === 'b' ? 20 : 0, 1, n - (n >> 1), n - 1); if (q.hat) t.box('p', -(n >> 1), -1, n, 2); }
    else {
      const P = small ? { face: FACE8.lean, hair: HAIR8[FAR[q.hair]] } : { face: FACE12[q.face], hair: HAIR12[q.hair] };
      if (view !== 'b') t.stamp(x0, 0, /** @type {any} */ (P.face)[view] ?? P.face.s);
      if (!small && view !== 'b') {
        const E = view === 'q' ? null : say === 'wide' ? WIDE12 : say === 'fear' ? FEAR12 : say === 'shut' ? SHUT12 : null; if (E) { const r = /** @type {any} */ (E)[view]; const lift = q.face === 'child' ? 1 : 0; t.stamp(x0, r[0] + lift, r[1], 'dsoenx'); }
        if (q.beard && !(say === 'wide' && q.beard === 'moustache')) t.stamp(x0, 0, /** @type {any} */ (BEARD12)[q.beard][V], q.beard === 'long' || q.beard === 'full' ? '' : 'dsnoe'); if (q.glass) t.stamp(x0, 0, /** @type {any} */ (GLASS12)[q.glass][V]);
      }
      if (q.mask) { if (small) t.swap('d', 'I').swap('s', 'H'); else if (view !== 'b') t.stamp(x0, 0, MASK12[V === 'f' ? 'f' : 's']); }
      if (P.hair) t.stamp(x0, 0, P.hair[V]); if (hat) t.stamp(x0 - (hat.wide ?? 0), -hat.up, hat[V]);
      if (q.lamp && !small && view !== 'b') { const l = /** @type {any} */ (LAMP12)[V]; t.stamp(x0 + l[0], -1 + l[1] - 1, l[2]); }
    }
    const p = K.head, n = K.neck, scale = big ? 2 : 1, d = scale > 1 ? twice(t) : t, chin = (small ? 8 : 12) * scale, nx = R(p[0]), down = R(p[1] + (H < 30 ? 2 : (small ? 4.2 : q.face === 'child' ? 5 : 5.6) * scale)), y = Math.min(down, R(n[1]) + w(1)) - chin + 1; void nx;
    const ux = p[0] - n[0], uy = p[1] - n[1];
    if (Math.abs(ux) > 1.25 * Math.abs(uy)) {                                      // lying, or on all fours: the same drawing, a quarter turned
      const s = ux < 0 ? 1 : -1, X = R(n[0]) + s, Y = Math.min(R(n[1]), -(s > 0 ? 5 : 6) * scale); top = 1e9; for (let j = 0; j < d.h; j++) for (let i = 0; i < d.w; i++) { const c = d.d[j * d.w + i]; if (c) { const yy = Y - s * way * (i + d.ox); S.box(String.fromCharCode(c), X + s * (j + d.oy - chin), yy); top = Math.min(top, yy); } } lampAt = null; return;
    }
    S.at(R(p[0]), y); for (let j = 0; j < d.h; j++) for (let i = 0; i < d.w; i++) { const c = d.d[j * d.w + i]; if (c) S.box(String.fromCharCode(c), way * (i + d.ox), j + d.oy); } S.at(); top = y - (hat?.up ?? 0) * scale;
    lampAt = q.lamp ? [R(p[0]) + way * 5 * scale, y + 2 * scale] : null;
  }

  return {
    look: q, tones: L, H,
    /** every colour it can be drawn in */ colors: () => Object.values(L),
    /** the highest row of the head, as it was last drawn */ top: () => top, lamp: () => lampAt,
    /** dots of the last pose: [x, y, n, colour letter …] facing right */ runs: () => runs,
    /**
     * @param {any} K bones @param {{ hands?: string[], say?: string, head?: 's' | 'q' | 'f' | 'b', way?: number, holds?: boolean, over?: boolean, trail?: number, tuck?: boolean }} [v] trail: px the hem is behind · head: its view · way -1: it looks behind · over: the head lies before the arms (cower, cover) · holds: the near hand comes once more over what it holds
     */
    paint(K, v = {}) {
      S.clear(); const hands = v.hands ?? ['relaxed', 'relaxed'], turn = Math.abs(Math.cos(K.yaw ?? 0)), fr = turn < 0.45 ? 1 : 0, half = !fr && turn < 0.92 ? 0.45 : 0, back = (fr || half) > 0 && Math.sin(K.yaw ?? 0) < 0, view = v.head ?? (back ? 'b' : fr ? 'f' : half ? 'q' : 's'), way = v.way ?? 1;
      const before = K.hand[1][2] > -0.045 * H || (K.hand[1][0] > K.chest[0] + 7 * k && K.hand[1][1] < K.pelvis[1] + 2 && K.hand[1][2] > -0.09 * H);
      if (fr) { arm(K, 1, { hands }); arm(K, 0, { hands }); leg(K, 1); leg(K, 0); torso(K, 1, back); neck(K, 1, back); headOf(K, view, 1, v.say ?? 'calm'); if (!back) { arm(K, 1, { hands, upper: false }); arm(K, 0, { hands, upper: false }); } }
      else {
        arm(K, 1, { hands, lower: !before }); if (has('basket')) { const x = R(K.chest[0] - 4 * k * B), y = R(K.neck[1] - k), h = w(21), n = w(10); S.poly('b', [x - n, y, x, y, x - w(1), y + h, x - n + w(3), y + h]); S.poly('B', [x - n, y, x - n + w(4), y, x - n + w(5), y + h, x - n + w(3), y + h]); for (let j = w(3); j < h; j += w(4)) S.line('B', [x - n + 1, y + j, x - 1, y + j], 'b'); S.line('g', [x - n, y, x, y]); }
        if (has('pack') || has('air')) { const a = K.chest, W2 = w(7), H2 = w(has('air') ? 20 : 15), x = R(a[0] - 5 * k * B) - W2 + 1, y = R(K.neck[1] + 2 * k); S.box(has('air') ? 'l' : 'b', x, y, W2, H2).box(has('air') ? 'j' : 'B', x, y, w(3), H2).box(has('air') ? 'L' : 'g', x + w(3), y, W2 - w(3), 1).box(has('air') ? 'J' : 'B', x, y + H2 - 1, W2, 1).box(has('air') ? 'J' : 'B', x, y + R(H2 * 0.45), W2, 1); }
        leg(K, 1); leg(K, 0); torso(K, half, back, v); neck(K, half, back); headOf(K, view, way, v.say ?? 'calm');
        if (has('shawl')) { const n = K.neck, c = K.chest, e = K.elbow[0]; S.poly('c', [R(n[0] - 4 * k), R(n[1] - k), R(n[0] + 3 * k), R(n[1]), R(c[0] + 7 * k), R(c[1] + 3 * k), R(c[0] + 2 * k), R(c[1] + 9 * k), R(Math.min(e[0], c[0]) - 5 * k), R(c[1] + 8 * k), R(c[0] - 7 * k), R(c[1])]); }
        if (before) arm(K, 1, { hands, upper: false }); arm(K, 0, { hands: v.over ? ['', ''] : hands });
        if (v.over) { headOf(K, view, way, v.say ?? 'calm'); const p = [K.head[0] - 3 * k, K.head[1] - 4 * k, 0]; hand({ ...K, hand: [p, p], wrist: [[p[0] - 2 * k, p[1] + 1, 0], p], palm: [-0.25, NaN] }, 0, 'flat'); }   // both arms over it, and still a head, not a sack with hands
        if (v.tuck) { const g = mid(K.shoulder[0], K.elbow[0], 0.72); S.box('s', R(g[0]) - w(1), R(g[1]), w(3), w(2)); S.box('d', R(g[0]) - w(1), R(g[1]) + w(2), w(2), 1); }   // the far hand, laid on the near arm
        if (has('stripes')) { const g = mid(K.wrist[0], K.elbow[0], 0.12), g2 = mid(K.wrist[0], K.elbow[0], 0.34); for (const p of [g, g2]) S.box('g', R(p[0]) - w(1), R(p[1]), w(3), 1); }
      }
      if (has('phones') && !back) phones(K, Boolean(fr || half));
      if (has('chain') && H >= 40) { const a = K.ankle[0], b = K.ankle[1], x0 = R(Math.min(a[0], b[0])), x1 = R(Math.max(a[0], b[0])); for (let x = x0; x <= x1; x++) if ((x - x0) % 3 < 2) S.box('W', x, -w(2) + (x > x0 + 1 && x < x1 - 1 ? 1 : 0)); }
      if (q.collar === 'vee' && !back && H >= 30) { const x = R(K.neck[0]), y = R(K.neck[1]); if (fr || half) S.line('g', [x - w(3), y - w(1), x, y + w(5)]).line('g', [x + w(3), y - w(1), x, y + w(5)]); else S.line('g', [x, y - w(1), x + w(3), y + w(4)]); }   // the one line of light on who tells it
      runs = S.runs(); over = []; if (v.holds && !fr) { const t = sheet(32, 32, R(K.hand[0][0]) - 16, R(K.hand[0][1]) - 16); hand(K, 0, hands[0], t); over = t.runs(); }
      return runs;
    },
    /** @param {any} b a batch @param {number} x @param {number} y @param {number} z @param {number} dir @param {any} [st] more for batch.style */
    draw(b, x, y, z, dir, st = {}) {
      const put = (/** @type {number[]} */ A, /** @type {number} */ q2) => { b.style({ z: q2, occ: 0, emis: 0, ...st }); for (let i = 0; i < A.length; i += 4) b.rect(dir < 0 ? x - A[i] - A[i + 2] + 1 : x + A[i], y + A[i + 1], A[i + 2], 1, pal[A[i + 3]]); };
      const rim = o.rim; if (rim) { const s = (rim.from[0] >= 0 ? 1 : -1), up = rim.from[1] < -0.3 ? -1 : 0; b.style({ z: z + 0.001, occ: 0, emis: 0 }); for (let i = 0; i < runs.length; i += 4) { const X = dir < 0 ? x - runs[i] - runs[i + 2] + 1 : x + runs[i]; b.rect(X + s, y + runs[i + 1], runs[i + 2], 1, rim.color); if (up) b.rect(X, y + runs[i + 1] - 1, runs[i + 2], 1, rim.color); } }
      put(runs, z); if (over.length) put(over, z - 0.007);
    },
    box() { let a = 1e9, c = 1e9, d = -1e9, e = -1e9; for (let i = 0; i < runs.length; i += 4) { a = Math.min(a, runs[i]); d = Math.max(d, runs[i] + runs[i + 2]); c = Math.min(c, runs[i + 1]); e = Math.max(e, runs[i + 1] + 1); } return [a, c, d - a, e - c]; },
  };
}
/** each dot becomes four, and corners that were steps become slopes again: a head for figures of 112 px and more, without one new colour @param {any} t */
function twice(t) {
  const W = t.w, H = t.h, d = t.d, o = sheet(W * 2, H * 2, t.ox * 2, t.oy * 2), g = (/** @type {number} */ x, /** @type {number} */ y) => (x < 0 || y < 0 || x >= W || y >= H ? 0 : d[y * W + x]);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const p = g(x, y), a = g(x, y - 1), b = g(x + 1, y), c = g(x - 1, y), e = g(x, y + 1), i = (y * 2) * W * 2 + x * 2, j = i + W * 2; o.d[i] = c === a && c !== e && a !== b ? a : p; o.d[i + 1] = a === b && a !== c && b !== e ? b : p; o.d[j] = e === c && e !== b && c !== a ? c : p; o.d[j + 1] = b === e && b !== a && e !== c ? e : p; }
  return o;
}
void TAU;
