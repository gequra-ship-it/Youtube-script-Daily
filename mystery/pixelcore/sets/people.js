// @ts-check
// people — EVERY PERSON of Miya's Exit Interview: one body, createBody(onTwo()), dressed by a row in the style of RESEARCHER_ROW (palette.js).
//
//   const p = createPerson({ role: 'nurse', size: 62, seed: 3 });
//   p.reset(x, groundY);
//   p.update(dt, { x, groundY, dir: 1, pose: 'walk', t, walking: true });      // every tick of 1/60 s
//   p.draw(r);                                                                // the body, what it holds, and the lamp it carries
//   p.joint('hand')  →  { x, y, a }                                            // world px of the last draw: hand handFar head eye chest hip foot footFar
//
// state  x, groundY        the root: between the feet, on the floor row
//        dir 1 | -1        a change turns the body through the front view, no flip
//        pose              one of POSES. `walking: true` with pose 'stand' | 'carry' walks too (carry: with the load)
//        t                 seconds, for breath and gestures
//        gesture           one of GESTURES, or { name, k, aim: [x, y] in world px, side }: what the arms do over the pose
//        lookAt            [x, y] world px: the head follows it
//        hold              one of HELD in place of the role's own thing; null: empty hands
//        torch             true: a flashlight in the near hand that lights the scene · aimAt [x, y] where its beam goes
//        seatY             row of the seat for sit, drive, row (default: a chair of the body's own size)
//        rungY             row of any rung for climb (rungs are RUNG * size / 62 px apart) · bed: true draws a blanket over who sleeps
//        z                 depth (Z.ACTOR)
//
// FEET. They are laid down on world px and stay there until they are lifted. A walk advances by distance, so a slow body takes slow steps; when it stops
// the foot in the air comes down and the other one closes up, in time. No slip, no pop between walk and stand, a jump of 24 px or more is a cut.
// Everything else (hands, back, hips) goes from pose to pose on damped springs; a reset or a cut puts it there at once.

import { Z, hash1 } from '../engine/pixelcore.js';
import { createBody } from '../engine/body.js';
import { onTwo } from '../engine/body/onTwo.js';
import { RESEARCHER_ROW, LIGHT_COLORS } from './palette.js';

const TAU = Math.PI * 2;
const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
const smooth = (u) => { const c = clamp(u, 0, 1); return c * c * (3 - 2 * c); };

// ---------------------------------------------------------------------------------------------------------------- the wardrobe
/** Every ramp that people wear. Shared, so that a street full of roles costs the palette no more than a few. */
export const WARDROBE = Object.freeze({
  skin:    RESEARCHER_ROW.colors.skin,
  tan:     [0x2e1c16, 0x502f24, 0x784a38, 0xa06a50, 0xc28c6e],
  pale:    [0x463c3a, 0x705e58, 0x9a857c, 0xc2aca0, 0xe0d0c4],
  slate:   RESEARCHER_ROW.colors.over,
  ink:     RESEARCHER_ROW.colors.top,
  navy:    [0x0e1422, 0x18233a, 0x263655, 0x3a4f74, 0x587096],
  black:   [0x08090d, 0x10131a, 0x1c202a, 0x2c323e, 0x424a58],
  white:   [0x4a525c, 0x78828c, 0xa4aeb6, 0xccd4d8, 0xecf0ee],
  cream:   [0x4e463a, 0x7c705c, 0xaa9c80, 0xd0c4a4, 0xece2c6],
  olive:   [0x14180f, 0x262d1c, 0x3c452c, 0x566040, 0x76805a],
  khaki:   [0x2a2318, 0x483d2a, 0x6a5b40, 0x8e7c5a, 0xb09e7a],
  brown:   [0x1a120e, 0x31231a, 0x4c3728, 0x6a4e39, 0x8a6a4e],
  rust:    [0x2a1210, 0x4c2018, 0x743224, 0x9a4a34, 0xbe6a4c],
  oilskin: [0x3a2a10, 0x66491a, 0x946c24, 0xbe9236, 0xdeb858],
  scrub:   [0x12282a, 0x1e4244, 0x326062, 0x4c8080, 0x72a2a0],
  grey:    [0x1c1f26, 0x343942, 0x525963, 0x767d87, 0x9ca3ab],
  red:     [0x3a1212, 0x64201c, 0x8e322a, 0xb44c3e, 0xd07662],
  trousers: RESEARCHER_ROW.colors.legs,
  boot:    RESEARCHER_ROW.colors.shoes,
  hair:    RESEARCHER_ROW.colors.hair,
  chestnut: [0x1c120e, 0x33211a, 0x4e3428, 0x6c4a38],
  ash:     [0x3c4048, 0x626872, 0x8e959e, 0xbcc2c8],
  straw:   [0x4a3a20, 0x7a6236, 0xa88a50, 0xd0b478],
  brass:   [0x2e1f10, 0x5c4222, 0x8a6a3b, 0xbe9858, 0xe8cf98],
  glass:   [0x0a141c, 0x142a38, 0x28485c, 0x4c7488, 0xa8ccd8],
});
const W = WARDROBE;

// ---------------------------------------------------------------------------------------------------------------- what is worn on top of a row
// A piece of gear: { parts: { name: { ramp, layer … } }, add(fig, P, J, layer, k) }. k = px per share of the height. Drawn in the body's own space.
const on = (layer, fn) => (fig, P, J, at, H) => { if (at === layer) fn(fig, P, J, H); };
const GEAR = {
  /** a peaked cap: crown, band, visor over the eyes */
  cap: (ramp, badge) => ({ parts: { crown: { ramp, layer: 'head' }, visor: { ramp: W.black, layer: 'head', flat: true }, ...(badge ? { badge: { ramp: W.brass, layer: 'head', flat: true, base: 3 } } : {}) },
    add: on('head', (f, P, J, H) => {
      const u = J.headU, v = J.headV + J.headR * 0.55, r = J.headR;
      f.solid(1.05); f.ellipse(u + r * 0.05, v + r * 0.42, r * 1.16, r * 0.5, P.crown, 0.1); f.ellipse(u, v, r * 0.98, r * 0.34, P.crown); f.solid(0);
      f.capsule(u + r * 0.5, v - r * 0.24, u + r * 1.42, v - r * 0.38, 0.55, 0.5, P.visor);
      if (badge && f.front > -0.2) f.capsule(u + r * 0.82, v + r * 0.2, u + r * 0.84, v + r * 0.2, 0.7, 0.7, P.badge);
    }) }),
  /** a hard or steel helmet; lamp: a lit cap lamp */
  helmet: (ramp, o = {}) => ({ lamp: o.lamp, parts: { shell: { ramp, layer: 'head', finish: 'gloss' }, ...(o.lamp ? { cap: { ramp: W.cream, layer: 'head', flat: true, base: 4 } } : {}) },
    add: on('head', (f, P, J) => {
      const u = J.headU, v = J.headV + J.headR * 0.28, r = J.headR, d = o.deep ?? 0.84;
      f.solid(1.05); f.poly([[u - r * 1.14, v], [u - r * 1.02, v + r * 0.5], [u - r * 0.5, v + r * d], [u + r * 0.35, v + r * (d + 0.02)], [u + r * 0.95, v + r * 0.5], [u + r * 1.06, v]], P.shell);
      f.solid(0); f.capsule(u - r * 1.05, v, u + r * (o.brim ?? 1.3), v - 0.2, 0.6, 0.55, P.shell);
      if (o.lamp && f.front > -0.3) f.capsule(u + r * 0.98, v + r * 0.42, u + r * 1.12, v + r * 0.42, 0.95, 0.95, P.cap);
    }) }),
  /** a soft tall hat of a baker */
  toque: () => ({ parts: { toque: { ramp: W.white, layer: 'head' } }, add: on('head', (f, P, J) => {
    const u = J.headU, v = J.headV + J.headR * 0.6, r = J.headR;
    f.solid(1); f.ellipse(u - r * 0.16, v + r * 0.8, r * 1.1, r * 0.66, P.toque, 0.12); f.ellipse(u, v + r * 0.16, r * 0.92, r * 0.42, P.toque); f.solid(0);
  }) }),
  /** a flat or a wide hat. wide: how far the brim runs, in heads · high: its crown */
  hat: (ramp, wide = 1.7, high = 0.7, droop = 0) => ({ parts: { felt: { ramp, layer: 'head' } }, add: on('head', (f, P, J) => {
    const u = J.headU, v = J.headV + J.headR * 0.46, r = J.headR;
    f.solid(1); f.ellipse(u - r * 0.05, v + r * high * 0.5, r * 0.94, r * high * 0.66, P.felt); f.solid(0);
    f.capsule(u - r * wide, v - r * droop, u, v, 0.6, 0.75, P.felt); f.capsule(u, v, u + r * wide * 0.96, v - r * droop * 0.5, 0.75, 0.6, P.felt);
  }) }),
  /** a knitted cap */
  beanie: (ramp) => ({ parts: { knit: { ramp, layer: 'head', pattern: null } }, add: on('head', (f, P, J) => {
    const u = J.headU, v = J.headV + J.headR * 0.45, r = J.headR;
    f.solid(1.05); f.ellipse(u - r * 0.1, v + r * 0.16, r * 1.04, r * 0.66, P.knit, 0.1); f.solid(0); f.capsule(u - r * 0.95, v - r * 0.12, u + r * 0.82, v + 0.1, 0.9, 0.8, P.knit);
  }) }),
  nurseCap: () => ({ parts: { fold: { ramp: W.white, layer: 'head', flat: true, base: 4 }, cross: { ramp: W.red, layer: 'head', flat: true, base: 3 } }, add: on('head', (f, P, J) => {
    const u = J.headU, v = J.headV + J.headR * 0.78, r = J.headR;
    f.solid(1); f.poly([[u - r * 0.78, v - r * 0.1], [u - r * 0.5, v + r * 0.55], [u + r * 0.6, v + r * 0.62], [u + r * 0.74, v]], P.fold); f.solid(0); f.capsule(u + r * 0.34, v + r * 0.3, u + r * 0.38, v + r * 0.3, 0.6, 0.6, P.cross);
  }) }),
  bun: (ramp) => ({ parts: { bun: { ramp, layer: 'head', base: 1 } }, add: on('head', (f, P, J) => { f.solid(1); f.ellipse(J.headU - J.headR * 1.02, J.headV + J.headR * 0.42, J.headR * 0.46, J.headR * 0.44, P.bun); f.solid(0); }) }),
  beard: (ramp, long = 0.5) => ({ parts: { beard: { ramp, layer: 'head' } }, add: on('head', (f, P, J) => {
    if (f.front < -0.4) return; const u = J.headU, v = J.headV, r = J.headR;
    f.solid(0.9); f.poly([[u - r * 0.12, v - r * 0.18], [u + r * 0.9, v - r * 0.34], [u + r * 0.98, v - r * 0.72], [u + r * (0.5 + long * 0.3), v - r * (1 + long)], [u - r * 0.02, v - r * 0.94]], P.beard); f.solid(0);
  }) }),
  glasses: () => ({ parts: { wire: { ramp: W.glass, layer: 'head', flat: true, base: 4 } }, add: on('head', (f, P, J) => { if (f.front > -0.3) { f.capsule(J.headU + J.headR * 0.62, J.headV + J.headR * 0.02, J.headU + J.headR * 0.66, J.headV - J.headR * 0.02, 0.9, 0.9, P.wire); f.line(J.headU - J.headR * 0.1, J.headV + J.headR * 0.1, J.headU + J.headR * 0.5, J.headV + J.headR * 0.06, P.wire); } }) }),
  headset: () => ({ parts: { band: { ramp: W.black, layer: 'head', flat: true, base: 3 } }, add: on('head', (f, P, J) => { const u = J.headU, v = J.headV, r = J.headR; f.line(u - r * 0.15, v + r * 1.02, u - r * 0.15, v, P.band); f.capsule(u - r * 0.18, v - r * 0.05, u - r * 0.1, v - r * 0.05, 1.2, 1.2, P.band); f.line(u, v - r * 0.3, u + r * 0.95, v - r * 0.62, P.band); }) }),
  collar: (ramp) => ({ parts: { collar: { ramp, layer: 'body', flat: true, base: 4 } }, add: on('body', (f, P, J, H) => { if (f.front > -0.3) f.capsule(J.neckU + 0.03 * H, J.neckV - 0.012 * H, J.neckU + 0.05 * H, J.neckV - 0.02 * H, 1, 0.8, P.collar); }) }),
  tie: (ramp) => ({ parts: { shirt: { ramp: W.white, layer: 'body', flat: true, base: 3 }, tie: { ramp, layer: 'body', flat: true } }, add: on('body', (f, P, J, H) => {
    if (f.front < -0.3) return; const du = J.chestU - J.hipU, dv = Math.max(1, J.chestV - J.hipV), u = (v) => J.chestU + (v - J.chestV) * (du / dv) + 0.082 * H, v0 = J.neckV - 0.03 * H;
    f.capsule(u(v0) - 0.03 * H, v0, u(v0 - 0.09 * H) - 0.01 * H, v0 - 0.09 * H, 1.5, 0.8, P.shirt); f.line(u(v0) - 0.02 * H, v0, u(v0 - 0.14 * H), v0 - 0.14 * H, P.tie);
  }) }),
  /** reflecting bands of a work vest */
  bands: () => ({ parts: { band: { ramp: W.cream, layer: 'body', flat: true, base: 4 } }, add: on('body', (f, P, J, H) => {
    const du = J.chestU - J.hipU, dv = Math.max(1, J.chestV - J.hipV);
    for (const q of [0.62, 0.74]) { const k = 0.28 + (q - 0.62) * 3, u = J.hipU + du * k, v = J.hipV + dv * k; f.line(u - 0.062 * H, v, u + 0.07 * H, v, P.band); }
  }) }),
  scope: () => ({ parts: { tube: { ramp: W.black, layer: 'body', flat: true, base: 3 }, disc: { ramp: W.white, layer: 'body', flat: true, base: 4 } }, add: on('body', (f, P, J, H) => {
    if (f.front < -0.3) return; const u = J.chestU, v = J.chestV; f.line(J.neckU + 0.02 * H, J.neckV - 0.02 * H, u + 0.085 * H, v - 0.03 * H, P.tube); f.capsule(u + 0.085 * H, v - 0.05 * H, u + 0.085 * H, v - 0.05 * H, 0.9, 0.9, P.disc);
  }) }),
  belt: (ramp) => ({ parts: { pouch: { ramp, layer: 'body' } }, add: on('body', (f, P, J, H) => { f.solid(1.2); f.ellipse(J.hipU - 0.05 * H, J.hipV + 0.02 * H, 0.032 * H, 0.03 * H, P.pouch); f.ellipse(J.hipU + 0.055 * H, J.hipV + 0.025 * H, 0.024 * H, 0.026 * H, P.pouch); f.solid(0); }) }),
  cross: () => ({ parts: { cross: { ramp: W.brass, layer: 'body', flat: true, base: 4 } }, add: on('body', (f, P, J, H) => { if (f.front < -0.3) return; const u = J.chestU + 0.088 * H, v = J.chestV - 0.05 * H; f.line(u, v + 0.03 * H, u, v - 0.035 * H, P.cross); f.line(u - 1, v + 0.008 * H, u + 1, v + 0.008 * H, P.cross); }) }),
  /** the round helmet of a pressure suit, a dark visor ahead, a box of air on the back */
  bubble: (shell, glass, box) => ({ parts: { box: { ramp: box, layer: 'back' }, shell: { ramp: shell, layer: 'head', finish: 'gloss' }, visor: { ramp: glass, layer: 'head', finish: 'gloss' }, ring: { ramp: box, layer: 'head', flat: true } },
    add: (f, P, J, at, H) => {
      const u = J.headU, v = J.headV + 0.4, r = J.headR * 1.42;
      if (at === 'back') { const x = J.chestU - 0.145 * H, y = J.chestV; f.solid(1.5); f.poly([[x - 0.045 * H, y + 0.1 * H], [x + 0.06 * H, y + 0.1 * H], [x + 0.06 * H, y - 0.17 * H], [x - 0.045 * H, y - 0.17 * H]], P.box); f.solid(0); }
      if (at !== 'head') return;
      f.solid(1); f.ellipse(u, v, r, r, P.shell); if (f.front > -0.3) f.ellipse(u + r * 0.42, v + r * 0.06, r * 0.6, r * 0.56, P.visor); f.solid(0); f.capsule(u - r * 0.7, v - r * 0.92, u + r * 0.66, v - r * 0.96, 0.8, 0.8, P.ring);
    } }),
  /** a riveted copper diving helmet with a barred window */
  copper: () => ({ parts: { plate: { ramp: W.brass, layer: 'head', finish: 'metal' }, pane: { ramp: W.glass, layer: 'head', flat: true, base: 3 }, bar: { ramp: W.brass, layer: 'head', flat: true, base: 1 } }, add: on('head', (f, P, J) => {
    const u = J.headU, v = J.headV + 0.2, r = J.headR * 1.36;
    f.solid(1.05); f.poly([[u - r * 1.05, v - r * 1.05], [u - r * 0.75, v - r * 0.7], [u + r * 0.75, v - r * 0.7], [u + r * 1.1, v - r * 1.1]], P.plate); f.ellipse(u, v, r * 0.98, r, P.plate);
    if (f.front > -0.3) { f.ellipse(u + r * 0.5, v + r * 0.02, r * 0.44, r * 0.48, P.pane); f.line(u + r * 0.5, v + r * 0.4, u + r * 0.5, v - r * 0.4, P.bar); } f.solid(0);
  }) }),
  strap: (ramp) => ({ parts: { strap: { ramp, layer: 'body', flat: true, base: 1 } }, add: on('body', (f, P, J, H) => { f.line(J.neckU - 0.05 * H, J.neckV - 0.03 * H, J.hipU + 0.075 * H, J.hipV + 0.05 * H, P.strap); }) }),
};
/** the researcher's row with sleeves that close at the wrist: at 0.17 a raised arm shows the dark mouth of the sleeve as a stick */
const CUFF = 0.05, SLIM = { ...RESEARCHER_ROW, drape: { ...RESEARCHER_ROW.drape, sleeves: CUFF } };
const coat = (ramp, length, o = {}) => ({ ramp, length, sleeves: CUFF, open: 0.18, ...o });

// ---------------------------------------------------------------------------------------------------------------- the roles
/**
 * ROLES: name → { k: height against a grown-up, row: a row of onTwo(), gear: pieces above, hold: what it has in its hand by itself, idle: gestures it falls into,
 * bow: its stoop, pace: length of its step, slow: 1 for the old }.
 * @type {Record<string, any>}
 */
export const ROLES = {
  researcher:  { k: 1, row: SLIM, idle: ['think', 'watch', 'pockets'] },
  archivist:   { k: 0.97, row: { ...SLIM, colors: { ...RESEARCHER_ROW.colors, over: W.brown, top: W.cream, hair: W.chestnut } }, gear: [GEAR.glasses()], hold: 'folder', idle: ['think', 'read'] },
  guard:       { k: 1.03, row: { head: 0.17, build: 1.1, hem: 0.42, belt: true, boots: 0.14, folds: 1, colors: { skin: W.skin, top: W.navy, legs: W.black, shoes: W.black, hair: W.hair } }, gear: [GEAR.cap(W.navy, true), GEAR.belt(W.black)], idle: ['hips', 'fold', 'watch'] },
  policeman:   { k: 1.02, row: { head: 0.17, build: 1.08, hem: 0.3, belt: true, folds: 1, colors: { skin: W.skin, top: W.ink, legs: W.ink, shoes: W.black, hair: W.chestnut } }, gear: [GEAR.cap(W.black, true), GEAR.belt(W.brown)], idle: ['fold', 'hips'] },
  soldier:     { k: 1.02, row: { head: 0.17, build: 1.06, hem: 0.4, belt: true, folds: 3, pants: true, colors: { skin: W.tan, top: W.olive, legs: W.olive, shoes: W.black, hair: W.hair, pack: W.khaki } }, gear: [GEAR.helmet(W.olive, { brim: 1.12, deep: 0.9 }), GEAR.belt(W.khaki)], hold: 'rifle', idle: ['watch'] },
  doctor:      { k: 1, row: { head: 0.175, build: 0.98, hem: 0.25, sleeve: 'long', folds: 2, drape: coat('coat', 0.68), colors: { skin: W.skin, top: W.white, legs: W.grey, shoes: W.boot, hair: W.ash, coat: W.white } }, gear: [GEAR.scope()], hold: 'clipboard', idle: ['think', 'pockets', 'read'] },
  nurse:       { k: 0.94, row: { head: 0.182, build: 0.88, hem: 0.5, sleeve: 0.45, skirtHem: 0.27, colors: { skin: W.skin, top: W.white, skirt: W.white, legs: W.pale, shoes: W.white, hair: W.chestnut } }, gear: [GEAR.nurseCap(), GEAR.bun(W.chestnut)], idle: ['hold', 'watch'] },
  surgeon:     { k: 1, row: { head: 0.175, build: 0.98, hem: 0.3, folds: 2, colors: { skin: W.skin, top: W.scrub, legs: W.scrub, shoes: W.white, hat: W.scrub }, brim: 0 }, idle: ['hold'] },
  scientist:   { k: 0.98, row: { head: 0.178, build: 0.92, hem: 0.27, sleeve: 'long', folds: 2, hairLen: 0.05, drape: coat('coat', 0.66), colors: { skin: W.pale, top: W.cream, legs: W.trousers, shoes: W.boot, hair: W.hair, coat: W.cream } }, gear: [GEAR.glasses()], hold: 'clipboard', idle: ['think', 'read'] },
  worker:      { k: 1, row: { head: 0.172, build: 1.08, hem: 0.4, belt: true, folds: 2, overSpan: [0.8, 0.5], colors: { skin: W.tan, top: W.navy, over: W.oilskin, legs: W.navy, shoes: W.boot, hair: W.chestnut } }, gear: [GEAR.helmet(W.oilskin), GEAR.bands(), GEAR.belt(W.brown)], idle: ['hips', 'wipe'] },
  miner:       { k: 0.99, row: { head: 0.172, build: 1.08, hem: 0.38, belt: true, folds: 3, colors: { skin: W.tan, top: W.khaki, legs: W.brown, shoes: W.black, hair: W.hair, pack: W.brown } }, gear: [GEAR.helmet(W.brass, { lamp: true })], idle: ['wipe', 'hips'] },
  engineer:    { k: 1, row: { head: 0.172, build: 1.02, hem: 0.42, pants: true, belt: true, folds: 3, colors: { skin: W.skin, top: W.grey, legs: W.grey, shoes: W.boot, hair: W.chestnut } }, gear: [GEAR.belt(W.brown)], hold: 'wrench', idle: ['think', 'hips', 'wipe'] },
  sailor:      { k: 1, row: { head: 0.172, build: 1.04, hem: 0.42, folds: 2, colors: { skin: W.tan, top: W.navy, legs: W.navy, shoes: W.black, hair: W.chestnut } }, gear: [GEAR.beanie(W.black), GEAR.collar(W.white)], idle: ['hips', 'shade'] },
  captain:     { k: 1.02, row: { head: 0.172, build: 1.1, hem: 0.28, folds: 1, buttonRows: 2, colors: { skin: W.tan, top: W.ink, legs: W.black, shoes: W.black, hair: W.ash } }, gear: [GEAR.beard(W.ash, 0.3), GEAR.cap(W.white, true)], idle: ['shade', 'pockets'] },
  fisherman:   { k: 0.99, row: { head: 0.172, build: 1.12, hem: 0.26, folds: 2, boots: 0.2, colors: { skin: W.tan, top: W.oilskin, legs: W.olive, shoes: W.olive, hair: W.ash } }, gear: [GEAR.beard(W.ash, 0.5), GEAR.hat(W.oilskin, 1.5, 0.72, 0.34)], idle: ['shade', 'hips'] },
  farmer:      { k: 1, row: { head: 0.172, build: 1.04, hem: 0.44, sleeve: 0.55, overSpan: [0.68, 0.42], colors: { skin: W.tan, top: W.cream, over: W.navy, legs: W.navy, shoes: W.boot, hair: W.chestnut } }, gear: [GEAR.hat(W.straw, 1.85, 0.7, 0.08)], idle: ['hips', 'wipe', 'shade'] },
  priest:      { k: 1.01, row: { head: 0.172, build: 0.98, hem: 0.44, drape: { ramp: 'robe', length: 'floor', sleeves: 0.1, open: 0 }, colors: { skin: W.pale, top: W.black, legs: W.black, shoes: W.black, hair: W.ash, robe: W.black } }, gear: [GEAR.collar(W.white), GEAR.cross()], hold: 'book', idle: ['pray'] },
  nun:         { k: 0.95, row: { head: 0.18, build: 0.9, hem: 0.44, drape: { ramp: 'robe', length: 'floor', sleeves: 0.12, open: 0, hood: 'up' }, colors: { skin: W.pale, top: W.black, legs: W.black, shoes: W.black, hair: W.white, robe: W.black } }, gear: [GEAR.collar(W.white), GEAR.cross()], idle: ['pray'] },
  monk:        { k: 0.99, row: { head: 0.17, hem: 0.1, belt: true, drape: { ramp: 'robe', length: 'floor', hood: 'up', sleeves: true, open: 0 }, colors: { skin: W.skin, top: W.brown, legs: W.brown, shoes: W.boot, robe: W.brown } }, idle: ['pray'] },
  baker:       { k: 0.98, row: { head: 0.175, build: 1.16, hem: 0.42, sleeve: 0.55, overSpan: [0.66, 0.26], colors: { skin: W.skin, top: W.cream, over: W.white, legs: W.grey, shoes: W.boot, hair: W.chestnut } }, gear: [GEAR.toque()], idle: ['wipe', 'hips'] },
  blacksmith:  { k: 1.03, row: { head: 0.168, build: 1.22, hem: 0.42, sleeve: 0.5, overSpan: [0.72, 0.22], belt: true, colors: { skin: W.tan, top: W.grey, over: W.brown, legs: W.black, shoes: W.boot, hair: W.hair } }, gear: [GEAR.beard(W.hair, 0.5)], hold: 'hammer', idle: ['wipe', 'hips'] },
  driver:      { k: 1, row: { head: 0.172, build: 1.06, hem: 0.4, folds: 2, colors: { skin: W.skin, top: W.rust, legs: W.navy, shoes: W.boot, hair: W.chestnut, hat: W.olive }, brim: 3 }, idle: ['pockets', 'fold'] },
  operator:    { k: 0.97, row: { head: 0.178, build: 0.94, hem: 0.44, folds: 1, colors: { skin: W.pale, top: W.white, legs: W.trousers, shoes: W.boot, hair: W.hair } }, gear: [GEAR.tie(W.black), GEAR.headset()], idle: ['think', 'watch'] },
  child:       { k: 0.64, row: { head: 0.255, build: 0.92, hem: 0.44, folds: 1, colors: { skin: W.skin, top: W.red, legs: W.navy, shoes: W.boot, hair: W.chestnut } }, idle: ['pockets', 'wave'], pace: 0.9 },
  girl:        { k: 0.62, row: { head: 0.258, build: 0.84, hem: 0.5, skirtHem: 0.24, hairLen: 0.1, colors: { skin: W.pale, top: W.cream, skirt: W.cream, legs: W.pale, shoes: W.black, hair: W.hair } }, idle: ['hold'], pace: 0.9 },
  oldMan:      { k: 0.94, row: { head: 0.182, build: 0.94, hem: 0.3, folds: 3, colors: { skin: W.pale, top: W.brown, legs: W.grey, shoes: W.boot, hair: W.ash, hat: W.grey }, brim: 1 }, gear: [GEAR.beard(W.ash, 0.1), GEAR.glasses()], hold: 'cane', bow: 0.2, pace: 0.66, slow: 1, idle: ['watch'] },
  oldWoman:    { k: 0.89, row: { head: 0.188, build: 0.94, hem: 0.46, skirtHem: 0.14, drape: { ramp: 'shawl', length: 0.5, open: 0.14, width: 0.9 }, colors: { skin: W.pale, top: W.grey, skirt: W.slate, legs: W.pale, shoes: W.boot, hair: W.ash, shawl: W.rust } }, gear: [GEAR.bun(W.ash)], bow: 0.22, pace: 0.62, slow: 1, idle: ['hold'] },
  businessman: { k: 1.01, row: { head: 0.17, build: 1.02, hem: 0.38, folds: 1, colors: { skin: W.skin, top: W.grey, legs: W.grey, shoes: W.black, hair: W.hair } }, gear: [GEAR.tie(W.red)], hold: 'case', idle: ['watch', 'pockets'] },
  patient:     { k: 0.97, row: { head: 0.178, build: 0.9, hem: 0.5, sleeve: 0.5, skirtHem: 0.27, colors: { skin: W.pale, top: W.scrub, skirt: W.scrub, legs: W.pale, shoes: W.pale, hair: W.hair } }, bow: 0.1, pace: 0.8, idle: ['hug'] },
  woman:       { k: 0.95, row: { head: 0.178, build: 0.88, hem: 0.34, hairLen: 0.09, folds: 1, colors: { skin: W.skin, top: W.rust, legs: W.navy, shoes: W.boot, hair: W.chestnut } }, idle: ['fold', 'think'] },
  man:         { k: 1, row: { head: 0.174, build: 1, hem: 0.4, folds: 2, colors: { skin: W.skin, top: W.olive, legs: W.trousers, shoes: W.boot, hair: W.chestnut } }, idle: ['pockets', 'fold'] },
  diver:       { k: 1.06, row: { head: 0.17, build: 1.2, hem: 0.42, pants: true, belt: true, folds: 4, colors: { skin: W.khaki, top: W.khaki, legs: W.khaki, shoes: W.brass } }, gear: [GEAR.copper(), GEAR.belt(W.grey)], eyes: false, pace: 0.8, slow: 1, idle: [] },
  astronaut:   { k: 1.06, row: { head: 0.17, build: 1.24, hem: 0.42, pants: true, belt: true, folds: 4, form: { leg: [[0, 0.066, 0.064, 0.06], [0.8, 0.056, 0.05, 0.05], [1, 0.058, 0.04, 0.048], [1.42, 0.046, 0.058, 0.05], [2, 0.044, 0.046, 0.044]] }, colors: { skin: W.white, top: W.white, legs: W.white, shoes: W.grey } }, gear: [GEAR.bubble(W.white, W.glass, W.grey)], eyes: false, pace: 0.85, idle: [] },
  /** a shape and no more: for who stands too far off, or should not be there */
  figure:      { k: 1.02, row: { head: 0.165, build: 0.92, hem: 0.2, folds: 0, colors: { skin: W.black, top: W.black, legs: W.black, shoes: W.black, hair: W.black } }, eyes: false, still: 1, idle: [] },
};
const ALIAS = { 'old man': 'oldMan', 'old woman': 'oldWoman', old_man: 'oldMan', old_woman: 'oldWoman', grandfather: 'oldMan', grandmother: 'oldWoman', police: 'policeman', officer: 'policeman', civilian: 'man', technician: 'engineer', protagonist: 'researcher', miya: 'researcher', boy: 'child' };
/** the role of a name, its aliases included; an unknown one throws with the list @param {string} name */
export function roleOf(name) {
  const k = ALIAS[name] ?? name; if (!ROLES[k]) throw new Error(`people: no role "${name}" (have: ${Object.keys(ROLES).join(', ')})`); return ROLES[k];
}
/** every ramp a role is painted in, for the palette of a chapter @param {string} name */
export const roleRamps = (name) => { const q = roleOf(name); return [...Object.values(q.row.colors), ...(q.gear ?? []).flatMap((g) => Object.values(g.parts).map((p) => p.ramp))]; };

// ---------------------------------------------------------------------------------------------------------------- what they do
export const POSES = Object.freeze(['stand', 'walk', 'sit', 'kneel', 'crouch', 'work', 'carry', 'point', 'write', 'phone', 'sleep', 'lie', 'drive', 'row', 'climb']);
/** px between two rungs for a body of 62 px */
export const RUNG = 12;
// hands: [forward, outward, up] from the shoulder in arm lengths, as engine/anim/biped-poses.js has them; near, far
const ARMS = {
  hold:   { near: [0.56, -0.16, -0.36] },
  torch:  { near: [0.62, -0.06, -0.52] },
  fold:   { near: [0.36, -0.62, -0.42], far: [0.4, -0.56, -0.5] },
  hips:   { near: [0.02, 0.06, -0.64], far: [0.02, 0.06, -0.64] },
  pockets: { near: [0.1, 0.04, -0.78], far: [0.1, 0.04, -0.78] },
  think:  { near: [0.36, -0.22, 0.16], nod: 0.06 },
  watch:  { near: [0.46, -0.3, -0.12], nod: 0.2 },
  read:   { near: [0.56, -0.2, -0.2], far: [0.56, -0.2, -0.24], nod: 0.22 },
  wipe:   { near: [0.3, -0.12, 0.42], nod: 0.05, wag: [0.07, 0, 0.02], hz: 1.1 },
  shade:  { near: [0.3, -0.05, 0.42] },
  listen: { near: [0.14, 0.02, 0.38], headYaw: 0.35 },
  pray:   { near: [0.5, -0.32, -0.3], far: [0.5, -0.32, -0.3], nod: 0.28 },
  hug:    { near: [0.28, -0.7, -0.5], far: [0.3, -0.66, -0.56], bow: 0.08 },
  wave:   { near: [0.34, 0.42, 0.72], wag: [0.16, 0.06, 0.02], hz: 1.5 },
  up:     { near: [0.36, 0.26, 0.86], far: [0.16, 0.28, 0.92] },
  salute: { near: [0.24, 0.1, 0.4] },
  give:   { near: [0.86, -0.04, -0.22], bow: 0.08 },
  reach:  { near: [0.94, 0, 0.14], bow: 0.14 },
  shrug:  { near: [0.34, 0.5, -0.36], far: [0.34, 0.5, -0.36], wag: [0, 0, 0.05], hz: 0.5 },
  cover:  { near: [0.2, -0.1, 0.7], far: [0.12, -0.08, 0.72], bow: 0.3, nod: 0.3, drop: 0.08 },
  start:  { near: [0.4, 0.16, 0.08], far: [0.44, 0.1, 0.02], bow: -0.14 },
  talk:   { near: [0.52, 0.1, -0.34], wag: [0.07, 0.05, 0.1], hz: 0.42 },
  call:   { near: [0.24, 0.02, 0.34], nod: -0.02 },
  point:  { aim: true },
  none:   {},
};
export const GESTURES = Object.freeze(Object.keys(ARMS));
// what a pose asks of the legs: feet near and far (shares of b ahead of the root), hip height (share of b) or a seat, back, arms. legs: the mode of the body once it is there
const STANCE = {
  stand:  { feet: [-0.045, 0.06] },
  carry:  { feet: [-0.05, 0.07], arms: { near: [0.55, -0.12, -0.5], far: [0.55, -0.12, -0.5] }, bow: -0.08, hold: 'crate' },
  work:   { feet: [-0.1, 0.1], arms: { near: [0.72, -0.08, -0.44], far: [0.64, -0.05, -0.5], wag: [0.07, 0, 0.06], hz: 0.9 }, bow: 0.2, nod: 0.12 },
  point:  { feet: [-0.06, 0.08], arms: ARMS.point },
  write:  { feet: [-0.045, 0.06], arms: { near: [0.52, -0.2, -0.3], far: [0.5, -0.3, -0.46], wag: [0.05, 0, 0.02], hz: 1.7 }, nod: 0.26, hold: 'clipboardPen' },
  phone:  { feet: [-0.045, 0.06], arms: { ...ARMS.call }, hold: 'phone' },
  crouch: { feet: [-0.13, 0.15], heel: [0.62, 0], hip: 0.25, bow: 0.5, nod: -0.34, arms: { near: [0.6, -0.1, -0.5], far: [0.4, -0.2, -0.62] } },
  kneel:  { feet: [-0.29, 0.2], heel: [1.21, 0], hip: 0.29, bow: 0.12, legs: 'kneel', arms: { near: [0.42, -0.1, -0.66], far: [0.48, -0.1, -0.56] } },
  sit:    { feet: [0.27, 0.235], seat: 0.27, bow: 0.05, legs: 'sit', arms: { near: [0.46, -0.06, -0.72], far: [0.48, -0.08, -0.7] } },
  drive:  { feet: [0.4, 0.34], seat: 0.27, bow: -0.06, legs: 'sit', arms: { near: [0.8, -0.1, -0.26], far: [0.78, -0.1, -0.24], wag: [0, 0, 0.04], hz: 0.35 } },
  row:    { feet: [0.43, 0.4], seat: 0.17, legs: 'sit' },
  climb:  { feet: [0.16, 0.16] },
  sleep:  { feet: [0, 0], hold: null },
  lie:    { feet: [0, 0], hold: null },
};
/** things a hand can hold; each is drawn px by px round the hand: see THINGS */
const THINGS = {};

/** What a silhouette or the distance makes of a colour; null: nothing @param {any} o */
function dyeOf(o) {
  if (!o.silhouette && !(o.haze?.k > 0)) return null;
  const S = o.silhouette ? (o.silhouette === true ? SHADE : o.silhouette) : null, k = o.haze?.k ?? 0, h = o.haze?.color ?? 0, memo = new Map();
  return (/** @type {number} */ c) => {
    let v = memo.get(c); if (v !== undefined) return v; v = c;
    if (S) v = S[Math.min(S.length - 1, Math.floor((0.3 * (c >> 16) + 0.59 * ((c >> 8) & 255) + 0.11 * (c & 255)) / 256 * S.length * 1.15))];
    if (k > 0) { let m = 0; for (const s of [16, 8, 0]) m |= Math.round(((v >> s) & 255) * (1 - k) + ((h >> s) & 255) * k) << s; v = m; }
    memo.set(c, v); return v;
  };
}
/** the tones of a silhouette */
export const SHADE = Object.freeze([0x05070b, 0x0b0f17, 0x121824, 0x1c2534]);
/** a renderer whose batch paints in dyed colours and adds no light of its own @param {any} r @param {(c: number) => number} dye */
function dyedRenderer(r, dye) {
  const b = r.batch, t = { style(/** @type {any} */ s) { b.style(s.emis ? { ...s, emis: Math.round(s.emis * 0.4) } : s); return t; }, rect(x, y, w, h, c, a) { b.rect(x, y, w, h, dye(c), a); return t; },
    line(x0, y0, x1, y1, w, c) { b.line(x0, y0, x1, y1, w, dye(c)); return t; }, circle(x, y, q, c) { b.circle(x, y, q, dye(c)); return t; } };
  return { batch: t, addLight() {} };
}

/**
 * One person.
 * @param {{ role?: string, size?: number, seed?: number, row?: Record<string, any>, hold?: string | null, silhouette?: boolean | ArrayLike<number>, haze?: { color: number, k: number } }} [o]
 *   size: px a grown-up stands tall, 24 to 160; the role's own share of it follows · row: laid over the role's · silhouette: a dark shape with a hint of form (who passes near the
 *   lens, who stands far off against the light); four tones of your own dark to light · haze: how far its colours have gone to the colour of the distance, k 0..1
 */
export function createPerson(o = {}) {
  const role = roleOf(o.role ?? 'researcher'), seed = o.seed ?? 1, H = Math.max(14, Math.round((o.size ?? 62) * (role.k ?? 1)));
  const dye = dyeOf(o), dyed = (/** @type {any} */ c) => (dye ? Array.from(c, dye) : c), gear = role.gear ?? [];
  const parts = Object.fromEntries(gear.flatMap((/** @type {any} */ g) => Object.entries(g.parts).map(([k, v]) => [k, { .../** @type {any} */ (v), ramp: dyed(/** @type {any} */ (v).ramp) }])));
  const row0 = o.row ? { ...role.row, ...o.row, colors: { ...role.row.colors, ...o.row.colors } } : role.row;
  const row = dye ? { ...row0, colors: Object.fromEntries(Object.entries(row0.colors).map(([k, v]) => [k, dyed(v)])) } : row0;
  const make = (/** @type {any} */ more) => {
    /** @type {any} */ let B = null;
    const add = (/** @type {any} */ fig, /** @type {any} */ J, /** @type {string} */ layer) => { for (const g of gear) g.add(fig, fig.part, J, layer, H); };
    B = createBody({ built: onTwo(role.eyes === false ? { eyes: false } : {}), row, size: H, z: Z.ACTOR, ...(gear.length ? { parts, add } : {}), ...more });
    return B;
  };
  /** @type {any} */ const body = make({}), p = body.pose, d = body.dims, b = d.hipV / 0.487, LF = d.lf ?? d.la * 0.96, L = d.la + LF;
  const half = 0.23 * b * (role.pace ?? 1), CYCLE = (2 * half) / 0.62, LIFT = Math.max(2, 0.06 * b) * (role.slow ? 0.7 : 1);
  /** @type {any[]} */ const lying = [null, null];                       // a body whose light comes from above once it is laid down, for each side
  const head = new Float64Array(2), hand = [new Float64Array(2), new Float64Array(2)], foot = [new Float64Array(2), new Float64Array(2)];
  const fresh = () => ({ fresh: true, x: 0, y: 0, dir: 1, yaw: 0, turn: 1, ph: 0, go: 0, still: 9, walk: false, hip: d.hipV, bow: 0, nod: 0, look: 0, lean: 0, age: 0,
    feet: [{ x: 0, y: 0, from: 0, s: -1, q0: 0.62, left: 0, y0: 0 }, { x: 0, y: 0, from: 0, s: -1, q0: 0.62, left: 0, y0: 0 }],
    arm: [[0, 0, 0, 0], [0, 0, 0, 0]], state: /** @type {any} */ ({ x: 0, groundY: 0, dir: 1, pose: 'stand', t: 0 }) });
  let S = fresh();

  /** what the state asks for now, as plain numbers @param {any} st */
  const ask = (st) => {
    const t = st.t ?? 0, pose = st.pose === 'walk' || st.pose === 'run' ? 'stand' : st.pose ?? 'stand', A = STANCE[pose];
    if (!A) throw new Error(`people: no pose "${st.pose}" (have: ${POSES.join(', ')})`);
    const g = st.gesture ? (typeof st.gesture === 'string' ? { name: st.gesture } : st.gesture) : null;
    /** @type {any} */ let arms = A.arms ?? null, word = null;
    if (g) { word = ARMS[g.name]; if (!word) throw new Error(`people: no gesture "${g.name}" (have: ${GESTURES.join(', ')})`); arms = { ...(arms ?? {}), ...word }; }
    else if (st.torch) arms = { ...(arms ?? {}), near: ARMS.torch.near };
    else if (pose === 'stand' && !S.walk && role.idle?.length && !role.still && !THINGS[st.hold !== undefined ? st.hold : o.hold !== undefined ? o.hold : role.hold]?.arm) {       // now and then it does something with its hands
      const n = Math.floor((t + seed * 3.7) / 9.5), u = t + seed * 3.7 - n * 9.5, long = 2.2 + 1.6 * hash1(n, seed + 5);
      if (hash1(n, seed) < 0.62 && u > 2.4 && u < 2.4 + long) arms = ARMS[role.idle[Math.floor(hash1(n, seed + 9) * role.idle.length)]];
    }
    const held = st.hold !== undefined ? st.hold : st.torch ? 'torch' : A.hold !== undefined ? A.hold : o.hold !== undefined ? o.hold : pose === 'point' || g?.name === 'point' ? null : role.hold;
    // (what it carries asks for an arm of its own)
    const carry = held && THINGS[held]?.arm;
    if (carry && !(arms && arms.near) && pose !== 'climb' && pose !== 'row') arms = { ...(arms ?? {}), ...carry };
    const q = { t, pose, A, arms, held, hz: arms?.hz ?? 0.8, bow: (A.bow ?? 0) + (word?.bow ?? 0) + (role.bow ?? 0) + (pose === 'stand' ? 0.045 : 0), nod: (A.nod ?? 0) + (arms?.nod ?? 0), headYaw: arms?.headYaw ?? 0, hip: d.hipV, near: null, far: null, aim: null };
    if (A.hip) q.hip = A.hip * b; if (word?.drop) q.hip -= word.drop * b;
    if (A.seat) q.hip = st.seatY !== undefined ? (st.groundY ?? 0) - st.seatY : A.seat * H;
    if (pose === 'row') {                                                       // catch, pull, lift, and forward again
      const c = (t * 0.42 + seed * 0.13) % 1, pull = c < 0.45 ? smooth(c / 0.45) : 1 - smooth((c - 0.45) / 0.55), up = c > 0.45 ? Math.sin(((c - 0.45) / 0.55) * Math.PI) : 0;
      q.bow = 0.42 - 0.62 * pull; q.arms = { near: [0.9 - 0.5 * pull, 0, -0.34 - 0.16 * up + 0.08 * pull], far: [0.88 - 0.5 * pull, 0, -0.32 - 0.16 * up + 0.08 * pull] }; q.nod = -0.1;
    }
    const beat = Math.sin(t * TAU * q.hz + seed), w = q.arms?.wag;
    for (const k of /** @type {const} */ (['near', 'far'])) if (q.arms?.[k]) { const v = q.arms[k], s = w ? (k === 'near' ? beat : pose === 'drive' ? -beat : Math.cos(t * TAU * q.hz * 0.5 + seed)) : 0; q[k] = w ? [v[0] + w[0] * s, v[1] + w[1] * s, v[2] + w[2] * s] : v; }
    if (q.arms?.aim) {
      const at = g?.aim ?? st.aimAt ?? st.lookAt, sx = S.x, sy = S.y - (q.hip + (d.shV - d.hipV));
      const ax = at ? at[0] - sx : S.dir * 10, ay = at ? sy - at[1] : 1, n = Math.hypot(ax, ay) || 1;
      q.near = [(ax * S.dir) / n * 0.99, 0.02, (ay / n) * 0.99];
    }
    if (st.lookAt) {                                                            // the head follows, over the shoulder too
      const dx = (st.lookAt[0] - S.x) * S.dir, dy = S.y - 0.86 * H - st.lookAt[1];
      q.nod += clamp(-Math.atan2(dy, Math.max(12, Math.abs(dx))), -0.5, 0.5); if (dx < -6) q.headYaw = 1.15;
    }
    return q;
  };

  /** the place where foot i stands in this pose @param {any} q @param {number} i */
  const place = (q, i) => S.x + S.dir * q.A.feet[i] * b;

  function step(/** @type {number} */ dt, /** @type {any} */ st) {
    const x = st.x ?? 0, y = st.groundY ?? 0, dir = (st.dir ?? 1) < 0 ? -1 : 1, d0 = x - S.x;
    const cut = S.fresh || Math.abs(d0) > 24 || (st.pose !== 'climb' && Math.abs(y - S.y) > 24) || (st.shotIndex !== undefined && S.state.shotIndex !== undefined && st.shotIndex !== S.state.shotIndex && Math.abs(d0) > 4);
    if (cut) { const was = S.state; S = fresh(); S.x = x; S.y = y; S.dir = dir; S.yaw = dir < 0 ? Math.PI : 0; S.turn = 1; S.state = was; }
    const first = S.fresh; S.fresh = false; S.state = { ...st }; S.x = x; S.y = y;
    // round: through the front, a few held views
    if (dir !== S.dir) { S.dir = dir; S.turn = 0; S.feet.reverse(); }
    if (S.turn < 1) S.turn = Math.min(1, S.turn + dt / 0.3);
    const way = S.dir < 0 ? Math.PI : 0, k4 = Math.round(smooth(S.turn) * 4) / 4; S.yaw = way ? Math.PI * k4 : Math.PI * (1 - k4);

    // ---- feet
    const q0 = ask(st), moves = Math.abs(d0) > 1e-5 && !first && st.pose !== 'climb' && q0.A.seat === undefined && q0.A.hip === undefined, [n, f] = S.feet;
    if (dt > 0) S.still = moves ? 0 : S.still + dt;
    const going = S.still < 0.05 && (moves || S.walk);
    if (going && !S.walk) { S.walk = true; S.ph = n.x * S.dir <= f.x * S.dir ? 0.8 : 0.3; for (const F of S.feet) F.q0 = 0.62; }      // the foot behind goes first
    if (going) {
      S.ph += (d0 * S.dir) / CYCLE;
      for (let i = 0; i < 2; i++) {
        const F = S.feet[i], q = S.ph + i * 0.5 - Math.floor(S.ph + i * 0.5), u = S.dir * (F.x - S.x);
        if (q >= 0.62) {
          if (F.s < 0 || F.left > 0) { F.from = F.x; F.q0 = q; F.y0 = F.y; F.left = 0; }
          const k = clamp((q - F.q0) / Math.max(0.05, 1 - F.q0), 0, 1), to = S.x + S.dir * ((1 - q) * CYCLE + half);
          F.s = k; F.x = F.from + (to - F.from) * smooth(k); F.y = F.y0 * (1 - k) + LIFT * Math.sin(Math.PI * Math.pow(k, 0.8)) * Math.min(1, Math.abs(to - F.from) / half);
        } else if (F.s >= 0) { F.s = -1; F.y = 0; F.left = 0; }
        else if (u < -half * 1.55) { F.from = F.x; F.s = 0; }
      }
    } else {
      S.walk = false;
      for (let i = 0; i < 2; i++) {
        const F = S.feet[i], to = place(q0, i);
        if (first || cut) { F.x = to; F.y = 0; F.s = -1; F.left = 0; continue; }
        if (F.s >= 0 && F.left <= 0) { F.from = F.x; F.y0 = F.y; F.s = 0; F.left = 0.3; }                                     // in the air when the walk ended: it comes down
        if (F.s < 0 && Math.abs(to - F.x) > 1.3 && S.feet[1 - i].s < 0) { F.from = F.x; F.y0 = 0; F.s = 0; F.left = role.slow ? 0.46 : 0.34; }   // not where it should stand: a step
        if (F.s >= 0) {
          F.s = Math.min(1, F.s + dt / F.left); const k = F.s;
          F.x = F.from + (to - F.from) * smooth(k); F.y = F.y0 * (1 - smooth(k)) + LIFT * 0.62 * Math.sin(Math.PI * k) * Math.min(1, Math.abs(to - F.from) / (0.12 * b));
          if (F.s >= 1) { F.s = -1; F.y = 0; F.left = 0; }
        }
      }
    }
    S.go += ((S.walk ? 1 : 0) - S.go) * (first ? 1 : 1 - Math.exp(-dt * 7)); if (S.go < 0.02 && !S.walk) S.go = 0;
    S.age += dt;

    // ---- the rest of the body follows on springs
    const q = ask(st), e = first ? 1 : 1 - Math.exp(-dt * 7.5), es = first ? 1 : 1 - Math.exp(-dt * 6), t = q.t, quiet = role.still ? 0 : 1;
    const slot = Math.floor((t + seed * 5.3) / 7.3), lean = (hash1(slot, seed + 31) - 0.5) * 0.05 * quiet, glance = hash1(slot, seed + 41) < 0.4 && (t + seed * 5.3) % 7.3 < 1.5 ? 0.75 * quiet : 0;
    S.hip += (q.hip - S.hip) * es; S.bow += (q.bow + (S.walk ? 0.02 : 0) - S.bow) * e; S.nod += (q.nod + (q.pose === 'stand' && !S.walk ? 0.05 * Math.sin(t * 0.63 + seed) * quiet : 0) - S.nod) * e;
    S.look += ((q.headYaw || (q.pose === 'stand' && !S.walk ? glance : 0)) - S.look) * e; S.lean += ((S.walk || q.pose !== 'stand' ? 0 : lean) - S.lean) * (first ? 1 : 1 - Math.exp(-dt * 2.2));
    for (let i = 0; i < 2; i++) {
      const A = S.arm[i], to = i ? q.far : q.near;
      if (to) { const k = first || A[3] < 0.02 ? 1 : 1 - Math.exp(-dt * 11); for (let c = 0; c < 3; c++) A[c] += (to[c] - A[c]) * k; }
      A[3] += ((to ? 1 : 0) - A[3]) * (first ? 1 : 1 - Math.exp(-dt * (to ? 6.5 : 5.5))); if (A[3] < 0.012 && !to) A[3] = 0; if (A[3] > 0.985 && to) A[3] = 1;
    }
    pose(q);
  }

  /** the pose record of the body from S @param {any} q */
  function pose(q) {
    const t = q.t, rx = Math.round(S.x), dx = S.x - rx, quiet = role.still ? 0 : 1, down = Math.abs(S.hip - q.hip) < 0.8 && S.feet[0].s < 0 && S.feet[1].s < 0;
    body.set('stand'); p.yaw = S.turn < 1 ? S.yaw : NaN; p.turn = S.dir;
    p.dx = S.turn < 1 ? 0 : dx; p.legs = S.go > 0.3 ? 'walk' : down && q.A.legs ? q.A.legs : 'free'; p.seat = S.hip;
    p.crouch = p.legs === 'free' || p.legs === 'walk' ? d.hipV - S.hip : 0; p.stride = S.ph - Math.floor(S.ph); p.swing = 0.42 * S.go * (role.slow ? 0.6 : 1);
    // who stands on feet far apart has lower hips: the legs are no longer than they are
    const far = Math.max(Math.abs(S.feet[0].x - S.x), Math.abs(S.feet[1].x - S.x)); if (p.legs === 'free') p.crouch += Math.max(0, S.hip - Math.sqrt(Math.max(1, (d.ll * 2 + 0.6) ** 2 - far * far)) - d.shoe);
    p.bow = S.bow; p.nod = S.nod + S.go * 0.03 * Math.sin(p.stride * TAU * 2); p.headYaw = S.look; p.lean = S.lean * (1 - S.go);
    p.breath = quiet * (1 - S.go) * 1.25 * Math.sin(t * (role.slow ? 1.9 : 1.55) + seed * 1.3);
    const bl = (t + seed * 1.9) / 3.9, bn = Math.floor(bl); p.blink = (bl - bn) * 3.9 < 0.12 && hash1(bn, seed + 3) < 0.85 ? 1 : 0;
    p.look = 0; p.heel.fill(0); p.feetZ.fill(NaN);
    for (let i = 0; i < 2; i++) {
      const F = S.feet[i], u = S.dir * (F.x - S.x);
      if (S.turn < 1 || q.pose === 'climb') { p.feet[2 * i] = NaN; p.feet[2 * i + 1] = NaN; } else { p.feet[2 * i] = u; p.feet[2 * i + 1] = F.y; }
      // heel first, flat, over the ball; in the air the toes hang and come up again before they land
      let up = 0;
      if (S.go > 0.05) { if (F.s < 0) { const s = clamp(0.5 - u / (2 * half), 0, 1); up = s < 0.12 ? -0.3 * (1 - s / 0.12) : s < 0.56 ? 0 : 0.8 * Math.pow((s - 0.56) / 0.44, 1.4); } else up = F.s < 0.55 ? 0.8 * (1 - F.s / 0.55) : -0.9 * (F.s - 0.6); }
      up = up / 0.95 * S.go + (q.A.heel ? q.A.heel[i] * clamp(1 - Math.abs(S.hip - q.hip) / 8, 0, 1) * (1 - S.go) : 0);
      p.heel[i] = Math.abs(up) < 0.02 ? 0 : up;
    }
    const upper = d.shV - d.hipV, hip = S.hip, su = Math.sin(S.bow) * upper + S.lean * hip, sv = hip + Math.cos(S.bow) * upper;
    const swing = p.swing * Math.cos(TAU * p.stride);
    for (let i = 0; i < 2; i++) {
      const A = S.arm[i], w = smooth(A[3]);
      if (w <= 0.001) { p.hands[2 * i] = NaN; p.hands[2 * i + 1] = NaN; p.handsZ[i] = NaN; continue; }
      // from where it hangs (and swings) to where it is asked for, on an arc before the body
      const sw = (i ? 1 : -1) * swing * (S.go > 0.3 ? 1 : 0), a = sw - (S.go > 0.3 ? 0.07 : 0.17) - S.bow * 0.5, fo = a + (S.go > 0.3 ? 0.16 + 0.5 * clamp(sw * 2 + 0.25, 0, 1) : 0.42);
      const hu = Math.sin(a) * d.la + Math.sin(fo) * LF, hv = -Math.cos(a) * d.la - Math.cos(fo) * LF, arc = 0.2 * Math.sin(Math.PI * w) * L * (A[2] > -0.2 ? 1 : 0.4);
      p.hands[2 * i] = su + d.shNear + hu * (1 - w) + A[0] * L * w + arc; p.hands[2 * i + 1] = sv + hv * (1 - w) + A[2] * L * w; p.handsZ[i] = (i ? -1 : 1) * (d.across + (0.04 * (1 - w) + A[1] * w) * L);
    }
    if (q.pose === 'climb') climb();
    if (body.drape) { /* the cloth trails by itself while legs is 'walk' */ }
  }
  /** on a ladder: every limb holds a rung of the world and goes two rungs up in its turn */
  function climb() {
    const P = (RUNG * H) / 62, up = -(S.y - (S.state.rungY ?? 0)), k = (/** @type {number} */ off, /** @type {number} */ base) => { const u = up / (2 * P) + off, n = Math.floor(u); return 2 * P * (n + smooth((u - n - 0.5) / 0.5)) + base * P - up; };
    p.legs = 'free'; p.crouch = 0.06 * b; p.bow = 0.05; p.nod = -0.18;
    const near = k(0, 1), far = k(0.5, 0);
    p.feet[0] = 0.17 * b; p.feet[1] = Math.max(0, near); p.feet[2] = 0.17 * b; p.feet[3] = Math.max(0, far); p.heel[0] = p.heel[1] = 0.25;
    const top = Math.round((0.86 * b) / P); p.hands[0] = 0.25 * b; p.hands[1] = k(0.5, top - 1); p.hands[2] = 0.25 * b; p.hands[3] = k(0, top); p.handsZ[0] = 0.1 * b; p.handsZ[1] = -0.1 * b;
  }

  const laid = () => S.state.pose === 'sleep' || S.state.pose === 'lie';
  /** somebody on his back: the standing body, turned by a quarter, px by px @param {any} r @param {number} z */
  function lay(r, z) {
    const st = S.state, i = (st.dir ?? 1) < 0 ? 1 : 0, sleep = st.pose === 'sleep', t = st.t ?? 0;
    const B = lying[i] ??= make({ light: i ? [0.8, 0.6] : [0.8, -0.6], shadow: false }), q = B.pose;
    const br = Math.sin(t * 1.25 + seed), rise = br > 0.25 ? 1 : 0;
    B.set('stand'); q.legs = 'free'; q.feet.set([0.02 * b, 0, 0.05 * b, 0]); q.feetZ.fill(NaN); q.heel.fill(0); q.toe = 0; q.bow = 0; q.nod = sleep ? 0.05 : -0.06; q.blink = sleep ? 1 : Math.sin(t * 1.7 + seed) > 0.985 ? 1 : 0;
    q.hands.set([0.085 * b + rise, 0.5 * b, 0.08 * b + rise, 0.46 * b]); q.handsZ.set([0.05 * b, -0.05 * b]); B.build();
    let low = -99; /** @type {number[]} */ const R = [];
    const tape = { style() { return tape; }, rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c) { R.push(i ? -(y + h) : y, -(x + w), h, w, c); if (-x > low) low = -x; return tape; } };
    B.draw(/** @type {any} */ ({ batch: tape, time: 0, fx: null }), 0, 0);
    const ox = Math.round(S.x) + (i ? -1 : 1) * (H >> 1), oy = Math.round(S.y) - low, bt = r.batch.style({ z, occ: 0, emis: 0 });
    for (let k = 0; k < R.length; k += 5) bt.rect(ox + R[k], oy + R[k + 1], R[k + 2], R[k + 3], R[k + 4]);
    if (sleep && st.bed !== false) {                                            // a blanket from the chest to over the feet, which the breath lifts
      const c = dyed(st.blanket ?? W.grey), from = Math.round(0.24 * H), to = H + 2, s = i ? -1 : 1, by = Math.round(S.y); bt.style({ z: z - 0.002, occ: 0, emis: 0 });
      for (let u = from; u < to; u += 2) {
        const k = (u - from) / (to - from), lift = k < 0.34 ? 11 + rise : k < 0.8 ? 9 : k < 0.94 ? 12 : 8, h = Math.round((lift * H) / 62), x = ox + s * (u - H) + (s < 0 ? -1 : 0), fold = (u * 5 + Math.round(u / 7) * 3) % 11 < 2;
        bt.rect(x, by - h, 2, 1, c[4]).rect(x, by - h + 1, 2, 2, c[fold ? 2 : 3]).rect(x, by - h + 3, 2, h - 3, c[fold ? 1 : 2]);
      }
      bt.rect(s > 0 ? ox + from - H : ox - from + H - 2, by - Math.round((11 * H) / 62) - rise, 2, Math.round((9 * H) / 62), dyed(W.white)[3]);
    }
    hand[0][0] = hand[1][0] = ox + (i ? 1 : -1) * Math.round(0.6 * b); hand[0][1] = hand[1][1] = oy - Math.round(0.17 * b); head[0] = ox + (i ? 1 : -1) * Math.round(0.92 * H); head[1] = oy - 2;
  }

  const api = {
    role, body, size: H, half, cycle: CYCLE,
    /** every colour it is painted in, for the palette */ ramps: roleRamps(o.role ?? 'researcher').map((c) => dyed(c)),
    /** @param {number} x @param {number} y */ reset(x, y) { S = fresh(); S.x = x; S.y = y; if (body.drape) body.drape.still(); return api; },
    /** @param {number} dt @param {any} state */ update(dt, state) { step(dt, state); return api; },
    /** ox, oy: px the picture stands off its place, for a lane with a parallax of its own @param {any} r @param {{ z?: number, name?: string, ox?: number, oy?: number }} [q] */
    draw(r, q = {}) {
      const st = S.state, z = q.z ?? st.z ?? Z.ACTOR;
      if (q.ox || q.oy) { const x0 = S.x, y0 = S.y; S.x = Math.round(x0) + Math.round(q.ox ?? 0); S.y = Math.round(y0) + Math.round(q.oy ?? 0); try { api.draw(r, { z, name: q.name }); } finally { S.x = x0; S.y = y0; } return api; }
      if (laid()) { lay(r, z); return api; }
      body.build(); const x = Math.round(S.x), y = Math.round(S.y); body.draw(r, x, y, z, q.name);
      for (let i = 0; i < 2; i++) { body.hand(i, hand[i]); hand[i][0] += x; hand[i][1] += y; body.foot(i, foot[i]); foot[i][0] += x; foot[i][1] += y; }
      body.joint('head')(0, head);
      const a = ask(st); if (a.held && S.turn >= 1) { const T = THINGS[a.held]; if (!T) throw new Error(`people: nothing called "${a.held}" to hold (have: ${Object.keys(THINGS).join(', ')})`); T.draw(dye ? dyedRenderer(r, dye) : r, { x: hand[0][0], y: hand[0][1], fx: hand[1][0], fy: hand[1][1], d: S.dir, z, k: H / 62, root: x, ground: y, t: a.t, st, seed, pose: a.pose, go: S.go }); }
      for (const g of gear) if (g.lamp && !st.dark && !dye) { const lx = head[0] + S.dir * 7, ly = head[1] - 4; r.batch.style({ z: z - 0.006, occ: 0, emis: 200 }).rect(lx - 1, ly, 2, 2, W.cream[4]); r.addLight({ name: `cap_lamp_${seed}`, x: lx + S.dir * 2, y: ly + 1, color: LIGHT_COLORS.head, intensity: 1.5, radius: 170, kind: 'spot', dir: S.dir > 0 ? 0.1 + p.nod * 0.6 : Math.PI - 0.1 - p.nod * 0.6, angle: 24, edge: 12, width: 3, scatter: 0.5, front: 8 }); }
      return api;
    },
    /** @param {string} name @returns {{ x: number, y: number, a: number }} */
    joint(name) {
      if (name === 'hand' || name === 'handNear') return { x: hand[0][0], y: hand[0][1], a: S.dir > 0 ? 0 : Math.PI };
      if (name === 'handFar') return { x: hand[1][0], y: hand[1][1], a: S.dir > 0 ? 0 : Math.PI };
      if (name === 'foot' || name === 'footNear') return { x: foot[0][0], y: foot[0][1], a: 0 };
      if (name === 'footFar') return { x: foot[1][0], y: foot[1][1], a: 0 };
      if (name === 'head' && laid()) return { x: head[0], y: head[1], a: -Math.PI / 2 };
      const out = new Float64Array(3); body.joint(name)(0, out); return { x: out[0], y: out[1], a: out[2] };
    },
    /** world x and lift of both feet as they were laid down: for a check, for prints in snow */ feet: () => S.feet.map((F) => ({ x: F.x, y: F.y, air: F.s >= 0 })),
    box: () => (laid() ? [Math.round(S.x) - (H >> 1), Math.round(S.y) - 14, H, 14] : Array.from(body.bounds(Math.round(S.x), Math.round(S.y)))),
  };
  step(0, { x: 0, groundY: 0, dir: 1, pose: 'stand', t: 0 }); S.fresh = true;
  return api;
}

// ---------------------------------------------------------------------------------------------------------------- what is in their hands
// draw(r, h): h.x, h.y the near hand, h.fx, h.fy the far one, h.d the side it looks to, h.k size against 62 px. arm: where the arms go for it.
const bar = (/** @type {any} */ bt, x0, y0, x1, y1, w, c) => bt.line(Math.round(x0), Math.round(y0), Math.round(x1), Math.round(y1), w, c);
const at = (/** @type {any} */ h, du, dv) => [h.x + h.d * du * h.k, h.y - dv * h.k];
const block = (/** @type {any} */ bt, h, x, y, w, hh, c) => bt.rect(Math.round(h.d > 0 ? x : x - w + 1), Math.round(y), w, hh, c);
const LOW = { near: [0.16, 0.02, -0.94] };
Object.assign(THINGS, {
  clipboard: { arm: { near: [0.4, -0.2, -0.5] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), x = h.x - 1, y = h.y - 8; b.rect(x - 2, y, 7, 10, W.brown[2]).rect(x - 1, y + 1, 5, 8, W.cream[4]).rect(x, y + 3, 3, 1, W.slate[3]).rect(x, y + 5, 3, 1, W.slate[3]).rect(x, y, 3, 1, W.brass[3]); } },
  clipboardPen: { draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), x = h.fx + h.d; bar(b, x - 4, h.fy + 1, x + 5, h.fy - 2, 2, W.brown[2]); bar(b, x - 3, h.fy, x + 4, h.fy - 3, 1, W.cream[4]); bar(b, h.x, h.y - 3, h.x + h.d, h.y + 1, 1, W.black[3]); } },
  folder: { arm: { near: [0.3, -0.3, -0.5] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); block(b, h, h.x - h.d * 3, h.y - 7, 8, 10, W.khaki[2]); block(b, h, h.x - h.d * 2, h.y - 7, 7, 1, W.cream[4]); block(b, h, h.x - h.d * 3, h.y - 1, 8, 1, W.khaki[1]); } },
  book: { arm: { near: [0.44, -0.3, -0.42], far: [0.44, -0.3, -0.46] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); block(b, h, h.x - h.d * 1, h.y - 5, 6, 7, W.rust[1]); block(b, h, h.x + h.d * 4, h.y - 4, 1, 5, W.cream[3]); b.rect(h.x + h.d, h.y - 3, 2, 1, W.brass[3]); } },
  phone: { draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); bar(b, h.x + h.d, h.y - 4, h.x + h.d * 3, h.y + 3, 2, W.black[1]); b.rect(h.x, h.y - 5, 2, 2, W.black[3]); } },
  cup: { arm: { near: [0.5, -0.1, -0.3] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); b.rect(h.x + (h.d > 0 ? 0 : -3), h.y - 4, 4, 5, W.cream[3]).rect(h.x + (h.d > 0 ? 0 : -3), h.y - 4, 4, 1, W.brown[1]).rect(h.x + (h.d > 0 ? 3 : -3), h.y - 3, 1, 3, W.cream[2]); } },
  torch: { arm: ARMS.torch, draw(r, h) {
    const st = h.st, a0 = st.aimAt ? Math.atan2(st.aimAt[1] - h.y, st.aimAt[0] - h.x) : (h.d > 0 ? 0.08 + Math.sin(h.t * 0.9) * 0.1 : Math.PI - 0.08 - Math.sin(h.t * 0.9) * 0.1), cx = Math.cos(a0), cy = Math.sin(a0);
    const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); bar(b, h.x - cx * 2, h.y - cy * 2, h.x + cx * 5, h.y + cy * 5, 2, W.grey[1]); r.batch.style({ z: h.z - 0.006, occ: 0, emis: 190 }).rect(Math.round(h.x + cx * 6) - 1, Math.round(h.y + cy * 6) - 1, 2, 2, W.cream[4]);
    if (st.torchOff) return;
    r.addLight({ name: st.torchName ?? `torch_${h.seed}`, x: h.x + cx * 8, y: h.y + cy * 8, color: LIGHT_COLORS.head, intensity: st.torchIntensity ?? 2.2, radius: st.torchRadius ?? 250, kind: 'spot', dir: a0, angle: 22, edge: 10, width: 4, scatter: 0.66, front: 8, important: true });
  } },
  lantern: { arm: { near: [0.62, 0.02, -0.6] }, draw(r, h) {
    const s = Math.round(Math.sin(h.t * 1.9 + h.seed) * (0.6 + h.go)), x = h.x + s, y = h.y + 3, b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); bar(b, h.x, h.y, x, y, 1, W.grey[2]); b.rect(x - 3, y, 7, 2, W.black[3]).rect(x - 3, y + 8, 7, 2, W.black[2]).rect(x - 3, y + 2, 1, 6, W.black[3]).rect(x + 3, y + 2, 1, 6, W.black[2]);
    const f = 0.9 + 0.1 * Math.sin(h.t * 9 + Math.sin(h.t * 5.3) * 2); r.batch.style({ z: h.z - 0.006, occ: 0, emis: 185 }).rect(x - 2, y + 2, 5, 6, W.oilskin[4]).rect(x, y + 3, 1, 4, W.cream[4]);
    r.addLight({ name: `lantern_${h.seed}`, x, y: y + 5, color: LIGHT_COLORS.lamp, intensity: 1.35 * f, radius: 150, kind: 'point', scatter: 0.5, important: true });
  } },
  pick: { arm: { near: [0.34, -0.1, -0.66], far: [0.5, -0.1, -0.5] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), [ax, ay] = at(h, -5, -12), [bx, by] = at(h, 9, 14); bar(b, ax, ay, bx, by, 2, W.brown[3]); const [p0, q0] = at(h, 2, 17), [p1, q1] = at(h, 15, 9); bar(b, p0, q0, bx, by, 2, W.grey[3]); bar(b, bx, by, p1, q1, 2, W.grey[2]); } },
  shovel: { arm: { near: [0.34, -0.1, -0.66], far: [0.5, -0.1, -0.44] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), [ax, ay] = at(h, -8, 16), [bx, by] = at(h, 9, -15); bar(b, ax, ay, bx, by, 2, W.brown[3]); const [cx, cy] = at(h, 13, -22); bar(b, bx, by, cx, cy, 5, W.grey[2]); bar(b, bx, by, cx, cy, 2, W.grey[3]); } },
  hammer: { arm: LOW, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), up = h.pose === 'work' ? 1 : -1; const [ax, ay] = at(h, 2, -2 * up), [bx, by] = at(h, 7, 8 * up); bar(b, ax, ay, bx, by, 2, W.brown[3]); b.rect(Math.round(bx) - 3, Math.round(by) - 2, 7, 4, W.grey[2]).rect(Math.round(bx) - 3, Math.round(by) - 2, 7, 1, W.grey[4]); } },
  wrench: { arm: LOW, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), up = h.pose === 'work' ? 1 : -1, [ax, ay] = at(h, -1, -2 * up), [bx, by] = at(h, 4, 9 * up); bar(b, ax, ay, bx, by, 2, W.grey[3]); b.rect(Math.round(bx) - 2, Math.round(by) - 2, 2, 4, W.grey[4]).rect(Math.round(bx) + 1, Math.round(by) - 2, 2, 4, W.grey[3]); } },
  cane: { arm: { near: [0.36, 0, -0.78] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); bar(b, h.x + h.d, h.y, h.x + h.d * (4 + Math.round(h.go * 3 * Math.sin(h.t * 3))), h.ground - 1, 1, W.brown[3]); b.rect(h.x - (h.d > 0 ? 1 : 2), h.y - 2, 4, 2, W.brown[3]); } },
  rifle: { arm: { near: [0.34, -0.3, -0.6], far: [0.6, -0.4, -0.3] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), dx = h.fx - h.x, dy = h.fy - h.y, n = Math.hypot(dx, dy) || 1, ux = dx / n, uy = dy / n; bar(b, h.x - ux * 9, h.y - uy * 9 + 2, h.x, h.y, 4, W.brown[2]); bar(b, h.x, h.y, h.fx + ux * 2, h.fy + uy * 2, 3, W.brown[3]); bar(b, h.x + ux * 4, h.y + uy * 4 - 1, h.fx + ux * 15, h.fy + uy * 15 - 1, 1, W.grey[2]); } },
  rod: { arm: { near: [0.5, -0.1, -0.5], far: [0.68, -0.1, -0.36] }, draw(r, h) {
    const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), nod = Math.round(Math.sin(h.t * 1.1 + h.seed)), [ax, ay] = at(h, -5, -4), [bx, by] = at(h, 22, 17), [cx, cy] = at(h, 41, 25 + nod); bar(b, ax, ay, bx, by, 2, W.brown[3]); bar(b, bx, by, cx, cy, 1, W.brown[4]);
    const ly = h.st.lineY ?? h.ground + 18; bar(b, cx, cy, cx + h.d * 2, ly, 1, W.grey[3]); b.rect(Math.round(cx + h.d * 2) - 1, Math.round(ly) + nod, 3, 2, W.red[3]);
  } },
  broom: { arm: { near: [0.4, -0.1, -0.6], far: [0.56, -0.2, -0.24] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), sx = h.x + h.d * (12 + Math.round(4 * Math.sin(h.t * 2.6))); bar(b, h.fx + (h.fx - sx) * 0.2, h.fy - 8, sx, h.ground - 7, 2, W.brown[3]); b.rect(sx - 5, h.ground - 7, 10, 3, W.straw[1]).rect(sx - 6, h.ground - 4, 12, 4, W.straw[2]); } },
  crate: { arm: STANCE.carry.arms, draw(r, h) { const b = r.batch.style({ z: h.z - 0.003, occ: 0, emis: 0 }), w = Math.round(18 * h.k), t = Math.round(14 * h.k), x = h.d > 0 ? h.x - 3 : h.x - w + 4, y = h.y - t + 3; b.rect(x, y, w, t, W.brown[2]).rect(x, y, w, 2, W.brown[4]).rect(x, y + t - 2, w, 2, W.brown[1]).rect(x, y, 2, t, W.brown[3]).rect(x + w - 2, y, 2, t, W.brown[1]).rect(x + 2, y + (t >> 1) - 1, w - 4, 1, W.brown[1]); r.batch.style({ z: h.z - 0.005, occ: 0, emis: 0 }).rect(h.x - 1, h.y - 1, 3, 3, h.st.glove ?? W.skin[3]); } },
  box: { arm: STANCE.carry.arms, draw(r, h) { const b = r.batch.style({ z: h.z - 0.003, occ: 0, emis: 0 }), x = h.d > 0 ? h.x - 2 : h.x - 13, y = h.y - 10; b.rect(x, y, 16, 12, W.khaki[2]).rect(x, y, 16, 3, W.khaki[3]).rect(x, y + 11, 16, 1, W.khaki[1]).rect(x + 5, y + 5, 6, 3, W.cream[3]); } },
  case: { arm: { near: [0.06, 0.04, -0.97] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), y = h.y + 2; b.rect(h.x - 2, y - 1, 5, 1, W.brown[1]).rect(h.x - 7, y, 15, 10, W.brown[2]).rect(h.x - 7, y, 15, 2, W.brown[3]).rect(h.x - 7, y + 9, 15, 1, W.brown[0]).rect(h.x - 1, y + 3, 3, 2, W.brass[3]); } },
  canister: { arm: { near: [0.5, -0.2, -0.4], far: [0.5, -0.2, -0.46] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), y = h.y - 3; b.rect(h.x - 6, y, 14, 6, W.brass[2]).rect(h.x - 6, y, 14, 1, W.brass[4]).rect(h.x - 6, y + 5, 14, 1, W.brass[1]).rect(h.x - 7, y, 2, 6, W.brass[3]).rect(h.x + 7, y, 2, 6, W.brass[3]); } },
  photo: { arm: { near: [0.56, -0.16, -0.2] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); b.rect(h.x - 2, h.y - 8, 7, 8, W.cream[4]).rect(h.x - 1, h.y - 7, 5, 5, W.slate[2]).rect(h.x + 1, h.y - 5, 1, 3, W.cream[2]); } },
  radio: { arm: { near: [0.3, 0, 0.16] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); b.rect(h.x - 1, h.y - 4, 3, 7, W.black[2]).rect(h.x - 1, h.y - 9, 1, 5, W.black[3]); r.batch.style({ z: h.z - 0.006, occ: 0, emis: Math.sin(h.t * 3) > 0.2 ? 150 : 0 }).rect(h.x + 1, h.y - 4, 1, 1, W.red[4]); } },
  peel: { arm: { near: [0.44, -0.1, -0.56], far: [0.7, -0.1, -0.5] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), [ax, ay] = at(h, -12, -2), [bx, by] = at(h, 26, 3); bar(b, ax, ay, bx, by, 2, W.brown[3]); block(b, h, bx, by - 1, 12, 3, W.brown[4]); block(b, h, bx + h.d * 2, by - 5, 8, 4, W.straw[2]); } },
  tray: { arm: { near: [0.6, -0.1, -0.34], far: [0.6, -0.1, -0.38] }, draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }); block(b, h, h.x - h.d * 2, h.y, 14, 2, W.grey[3]); block(b, h, h.x + h.d * 2, h.y - 4, 4, 4, W.cream[3]); block(b, h, h.x + h.d * 8, h.y - 6, 2, 6, W.glass[3]); } },
  /** the oar of who rows: it turns in its rowlock; the blade is in the water while the hands pull */
  oar: { draw(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), px = h.root + h.d * 20 * h.k, py = h.ground - 14 * h.k, dx = px - h.x, dy = py - h.y, n = Math.hypot(dx, dy) || 1, l = 34 * h.k, ex = px + (dx / n) * l, ey = py + (dy / n) * l; bar(b, h.x, h.y, ex, ey, 2, W.brown[3]); bar(b, ex - (dx / n) * 9, ey - (dy / n) * 9, ex, ey, 4, W.brown[2]); } },
  steering: { draw(r, h) { const b = r.batch.style({ z: h.z + 0.002, occ: 0, emis: 0 }), x = h.x + h.d * 2; bar(b, x - h.d * 2, h.y - 6, x + h.d * 3, h.y + 6, 2, W.black[2]); } },
});
STANCE.drive.hold = 'steering'; STANCE.row.hold = 'oar';
export const HELD = Object.freeze(Object.keys(THINGS));

/** the ladder that fits who climbs: rungs on the rows a climber holds @param {any} r @param {number} x @param {number} y0 top @param {number} y1 foot @param {{ size?: number, rungY?: number, z?: number, ramp?: ArrayLike<number> }} [o] */
export function drawLadder(r, x, y0, y1, o = {}) {
  const P = (RUNG * (o.size ?? 62)) / 62, c = o.ramp ?? W.brown, b = r.batch.style({ z: o.z ?? Z.ACTOR + 0.02, occ: 0, emis: 0 }), at0 = o.rungY ?? 0;
  b.rect(x - 2, y0, 3, y1 - y0, c[2]).rect(x - 2, y0, 1, y1 - y0, c[3]);
  for (let n = Math.ceil((y0 - at0) / P); at0 + n * P <= y1; n++) b.rect(x - 5, Math.round(at0 + n * P), 9, 2, c[3]).rect(x - 5, Math.round(at0 + n * P) + 1, 9, 1, c[1]);
}

/** all ramps of this file, for RAMPS in palette.js */
export const PEOPLE_RAMPS = Object.freeze(Object.values(WARDROBE));
