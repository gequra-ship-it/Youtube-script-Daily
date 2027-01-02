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
//        face              one of FACES, or { name, … numbers of it }; left out: what the gesture does to a face, then expr (wide afraid sad angry calm …; unknown words are passed over)
//        light             from where a closeup is lit: [x, y] world px or { x, y, k, ambient } · rim: colour of the cold edge behind, null: none
//
// ACTS are gestures with a course of their own, from the moment they are asked for (or from { name, t0 }, t0 in seconds of t): start freeze drop handsUp gasp turnLook lookRound slowTurn
// stagger cower recoil peek sigh · smoke drink type sweep count text tieShoe waveBig. They go on by themselves; what ends them is another gesture. They and all that stands still are drawn
// twelve times a second, on twos; feet on the ground are not.
// RUN. Who moves faster than 55 px/s (at 62 px) runs: nothing to ask for.
// joint('emote')           the place over the head (over the hat, the raised hands) where a sign may stand
// Over 150 px a person has a portrait for a face: see THE FACE OF A CLOSEUP.
//
// FEET. They are laid down on world px and stay there until they are lifted. A walk advances by distance, so a slow body takes slow steps; when it stops
// the foot in the air comes down and the other one closes up, in time. No slip, no pop between walk and stand, a jump of 24 px or more is a cut.
// Everything else (hands, back, hips) goes from pose to pose on damped springs; a reset or a cut puts it there at once.

import { Z, hash1, materialId } from '../engine/pixelcore.js';
import { createBody } from '../engine/body.js';
import { onTwo } from '../engine/body/onTwo.js';
import { RESEARCHER_ROW, LIGHT_COLORS } from './palette.js';
import { laneOf } from './physics.js';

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
const ALIAS = { 'old man': 'oldMan', 'old woman': 'oldWoman', old_man: 'oldMan', old_woman: 'oldWoman', grandfather: 'oldMan', grandmother: 'oldWoman', police: 'policeman', officer: 'policeman', civilian: 'man', technician: 'engineer', protagonist: 'researcher', miya: 'researcher', boy: 'child', chef: 'baker', cook: 'baker' };
/** the role of a name, its aliases included; an unknown one throws with the list @param {string} name */
export function roleOf(name) {
  const k = ALIAS[name] ?? name; if (!ROLES[k]) throw new Error(`people: no role "${name}" (have: ${Object.keys(ROLES).join(', ')})`); return ROLES[k];
}
/** every ramp a role is painted in, for the palette of a chapter @param {string} name */
/** @param {string} name @param {boolean} [face] with what its portrait is painted in */
export const roleRamps = (name, face = false) => { const q = roleOf(name), h = face ? HEADS[ALIAS[name] ?? name] : null; return [...(h ? [fleshOf(q.row.colors.skin), ...FACE_RAMPS, h.hatRamp, h.mask].filter(Boolean) : []), ...Object.values(q.row.colors), ...(q.gear ?? []).flatMap((g) => Object.values(g.parts).map((p) => p.ramp))]; };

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
  talk:   { near: [0.52, 0.1, -0.34], wag: [0.07, 0.05, 0.1], hz: 0.42 },
  call:   { near: [0.24, 0.02, 0.34], nod: -0.02 },
  point:  { aim: true },
  none:   {},
};
// ---------------------------------------------------------------------------------------------------------------- acting
// A gesture with a course of its own. keys: [second, what is asked for from then on, …]; what a key does not name stays as it was. Hands as in ARMS. bow, nod, yaw (of the head) in
// radians · drop, back: the hips down, the whole body back, shares of b · rate: how hard the body goes there (1/s; 7 is calm, 34 a jerk) · face: one of FACES · still: it holds its breath ·
// shake · let: what is held is let go. Times: a body that is startled blinks at 0.04 s, the head goes at 0.06 to 0.12, the shoulders at 0.10 to 0.12, the arms at 0.13 to 0.19, the knees from
// 0.15 on; a drawn take is a short gathering, a pop to the widest pose, a hold, and a slow way out of it. loop: seconds after which it begins again at key `from`.
/** @type {Record<string, { keys: [number, any][], loop?: number, from?: number, hold?: string }>} */
const ACTS = {
  start:    { keys: [[0, { face: 'shut', bow: 0.1, nod: 0.16, drop: 0.035, rate: 32 }], [0.085, { face: 'shock', bow: -0.2, nod: -0.16, drop: -0.008, back: 0.07, near: [0.44, 0.2, 0.16], far: [0.5, 0.12, 0.06], rate: 36 }], [0.3, { bow: -0.13, nod: -0.06, drop: 0.03, back: 0.12, rate: 9 }], [1.1, { face: 'fear', near: [0.34, -0.2, -0.16], far: [0.4, -0.24, -0.26], bow: -0.07, rate: 4, shake: 1 }]] },
  freeze:   { keys: [[0, { face: 'shut', rate: 40, still: 1 }], [0.085, { face: 'shock', nod: -0.05, bow: -0.03, near: [0.16, 0.14, -0.84], far: [0.18, 0.14, -0.8], rate: 30 }], [1.6, { face: 'fear', shake: 1, rate: 5 }]] },
  drop:     { keys: [[0, { face: 'shut', bow: 0.06, nod: 0.1, rate: 30 }], [0.085, { let: 1, face: 'shock', bow: -0.14, nod: -0.1, near: [0.42, 0.14, -0.3], far: [0.4, 0.2, -0.4], back: 0.05, rate: 34 }], [0.5, { near: [0.3, 0.06, -0.62], far: [0.3, 0.1, -0.6], rate: 6 }], [1.3, { face: 'fear', nod: 0.1, shake: 1, rate: 5 }]] },
  handsUp:  { keys: [[0, { face: 'shock', near: [0.3, 0.1, -0.3], far: [0.3, 0.1, -0.3], nod: -0.08, bow: -0.08, rate: 24 }], [0.2, { near: [0.72, 0.12, 0.44], far: [0.84, 0.2, 0.52], back: 0.05, rate: 12 }], [1, { face: 'fear', near: [0.66, 0.12, 0.3], far: [0.78, 0.2, 0.38], rate: 4, shake: 1 }]] },
  gasp:     { keys: [[0, { face: 'shut', bow: 0.07, nod: 0.1, rate: 30 }], [0.085, { face: 'shock', bow: -0.14, nod: -0.1, near: [0.5, 0.02, 0], rate: 32 }], [0.26, { near: [0.3, -0.24, 0.1], far: [0.34, -0.4, -0.36], back: 0.05, bow: -0.05, nod: 0.04, rate: 14 }], [1.2, { face: 'fear', bow: 0.08, nod: 0.1, rate: 4, shake: 1 }]] },
  turnLook: { keys: [[0, { nod: 0.07, yaw: -0.1, rate: 14, face: 'doubt' }], [0.14, { yaw: 2.35, nod: 0, bow: -0.03, rate: 12 }], [1.3, { yaw: 2.35, face: 'worry' }], [2, { yaw: 0, bow: 0, rate: 8 }], [2.7, { face: 'worry', yaw: 0.4 }]] },
  lookRound: { keys: [[0, { yaw: 1.1, face: 'worry', rate: 9 }], [0.9, { yaw: -0.1, nod: 0.06 }], [1.6, { yaw: 0.5, nod: -0.24 }], [2.6, { yaw: 2.3, nod: 0 }], [3.6, { yaw: 0, nod: 0 }]], loop: 4.7, from: 0 },
  slowTurn: { keys: [[0, { gaze: 1, rate: 3, face: 'worry', still: 1 }], [0.7, { yaw: 0.5, rate: 2.4 }], [1.4, { yaw: 1.1 }], [2.1, { yaw: 1.7, face: 'fear' }], [2.8, { yaw: 2.35, shake: 1 }]] },
  stagger:  { keys: [[0, { face: 'shock', bow: 0.1, rate: 30 }], [0.08, { bow: -0.3, nod: 0.14, back: 0.16, near: [0.5, 0.3, 0.2], far: [0.3, 0.5, -0.1], rate: 24 }], [0.34, { bow: 0.12, back: 0.34, drop: 0.05, near: [0.3, 0.5, -0.2], far: [0.56, 0.3, 0.1], rate: 13 }], [0.66, { bow: -0.16, back: 0.48, drop: 0.07, near: [0.52, 0.34, -0.1], far: [0.2, 0.52, -0.3], rate: 11 }], [1.1, { bow: 0.14, nod: -0.1, drop: 0.05, near: [0.3, 0.16, -0.5], far: [0.34, 0.14, -0.46], rate: 6, face: 'fear', shake: 1 }]] },
  cower:    { keys: [[0, { face: 'shut', bow: 0.1, rate: 26 }], [0.1, { face: 'scream', bow: 0.34, drop: 0.12, back: 0.05, near: [0.4, 0.06, 0.3], far: [0.48, 0, 0.16], rate: 22 }], [0.35, { bow: 0.42, nod: 0.5, drop: 0.225, near: [0.2, -0.1, 0.3], far: [0.34, -0.16, 0.2], rate: 10 }], [0.8, { face: 'shut', shake: 2, rate: 6 }]] },
  recoil:   { keys: [[0, { face: 'shock', bow: -0.22, nod: 0.12, near: [0.6, 0.06, 0.16], far: [0.5, 0.1, 0.02], back: 0.1, rate: 30 }], [0.5, { near: [0.48, -0.02, 0.1], bow: -0.16, face: 'fear', rate: 6, shake: 1 }]] },
  peek:     { keys: [[0, { bow: 0.06, rate: 6, face: 'doubt' }], [0.4, { bow: 0.3, nod: -0.2, near: [0.3, 0.1, -0.7], drop: 0.03, rate: 4 }], [1.8, { bow: 0.36, nod: -0.26, rate: 2.5 }]] },
  sigh:     { keys: [[0, { face: 'shut', bow: -0.08, nod: -0.14, near: [0.3, -0.5, -0.24], rate: 5 }], [0.9, { face: 'tired', bow: 0.13, nod: 0.24, drop: 0.015, rate: 3 }], [2.2, { bow: 0.05, nod: 0.08, near: [0.3, -0.48, -0.3], rate: 3 }], [3.2, { bow: -0.04, nod: -0.04 }], [4.2, { bow: 0.07, nod: 0.12 }]], loop: 4.4, from: 2.2 },
  smoke:    { hold: 'cigarette', keys: [[0, { near: [0.34, -0.16, 0.2], far: [0.36, -0.2, 0.12], nod: 0.2, rate: 8 }], [1.5, { far: [0.14, 0.06, -0.86], nod: 0.02 }], [1.9, { near: [0.4, 0, -0.44], nod: -0.1 }], [4.6, { near: [0.42, 0.04, -0.5], nod: 0.04 }], [5, { near: [0.44, 0.04, -0.46], rate: 24 }], [5.15, { near: [0.42, 0.04, -0.52] }], [5.6, { rate: 7 }], [6.4, { near: [0.32, -0.16, 0.22], nod: 0.04, rate: 6, face: 'tired' }], [7.6, { near: [0.4, 0, -0.44], nod: -0.12, face: 'calm' }], [10, {}]], loop: 10.2, from: 1.9 },
  drink:    { hold: 'cup', keys: [[0, { near: [0.5, -0.1, -0.34], nod: 0.08, rate: 7 }], [1.6, { near: [0.3, -0.2, 0.14], nod: 0.06, rate: 6 }], [2, { near: [0.28, -0.2, 0.22], nod: -0.2, face: 'shut', rate: 7 }], [3, { near: [0.44, -0.14, -0.2], nod: 0, face: 'calm' }], [3.6, { near: [0.5, -0.1, -0.34], nod: 0.08 }], [7, {}]], loop: 7.4, from: 0 },
  type:     { keys: [[0, { near: [0.6, -0.14, -0.5], far: [0.62, -0.2, -0.48], nod: 0.24, bow: 0.1, rate: 12, tap: 1 }], [3.1, { near: [0.72, 0.02, -0.34], tap: 0, nod: 0.1 }], [3.5, { near: [0.56, -0.3, -0.4] }], [3.8, { near: [0.6, -0.14, -0.5], nod: 0.24, tap: 1 }], [6.4, { tap: 0, near: [0.5, -0.1, -0.56], nod: -0.04 }], [7.5, { tap: 1, near: [0.6, -0.14, -0.5], nod: 0.24 }], [9, {}]], loop: 9, from: 0 },
  sweep:    { hold: 'broom', keys: [[0, { near: [0.26, -0.1, -0.56], far: [0.44, -0.2, -0.16], bow: 0.16, nod: 0.16, rate: 6 }], [0.55, { near: [0.5, -0.1, -0.56], far: [0.56, -0.2, -0.2], bow: 0.26, rate: 9 }], [0.95, { near: [0.46, -0.1, -0.5], rate: 5 }], [1.3, { near: [0.26, -0.1, -0.56], far: [0.44, -0.2, -0.16], bow: 0.16 }], [1.85, { near: [0.5, -0.1, -0.56], far: [0.56, -0.2, -0.2], bow: 0.26, rate: 9 }], [2.3, { rate: 5 }], [2.6, { near: [0.26, -0.1, -0.56], far: [0.44, -0.2, -0.16], bow: 0.16 }], [3.15, { near: [0.5, -0.1, -0.56], far: [0.56, -0.2, -0.2], bow: 0.26, rate: 9 }], [3.7, { near: [0.34, -0.06, -0.5], far: [0.4, -0.16, -0.06], bow: -0.02, nod: -0.06, rate: 5 }], [5.2, {}]], loop: 5.4, from: 0 },
  count:    { hold: 'notes', keys: [[0, { near: [0.5, -0.24, -0.26], far: [0.5, -0.34, -0.38], nod: 0.28, rate: 12, tap: 2 }], [2.9, { near: [0.28, -0.22, 0.22], tap: 0, nod: 0.12 }], [3.25, { near: [0.5, -0.24, -0.26], nod: 0.28, tap: 2 }], [6, { tap: 0, near: [0.5, -0.2, -0.4], nod: -0.06 }], [7, {}]], loop: 7, from: 0 },
  text:     { hold: 'smartphone', keys: [[0, { near: [0.5, -0.24, -0.24], far: [0.1, 0.04, -0.94], nod: 0.34, rate: 7 }], [4.2, { nod: -0.02 }], [5.1, { nod: 0.34 }]], loop: 9, from: 0 },
  tieShoe:  { keys: [[0, { bow: 0.5, drop: 0.24, nod: 0.3, near: [0.5, -0.1, -0.84], far: [0.56, -0.14, -0.82], rate: 5, tap: 1 }]] },
  waveBig:  { keys: [[0, { near: [0.3, 0.2, 0.1], rate: 14 }], [0.14, { near: [0.66, 0.3, 0.66], face: 'smile', rate: 15 }], [0.38, { near: [0.38, 0.36, 0.86] }], [0.62, { near: [0.66, 0.3, 0.66] }], [0.86, { near: [0.38, 0.36, 0.86] }], [1.1, { near: [0.66, 0.3, 0.66] }], [1.34, { near: [0.3, 0.3, 0.6], rate: 7 }], [1.9, { near: [0.16, 0.06, -0.9], rate: 6 }]] },
};
/** what an act asks for at second u @param {string} name @param {number} u @param {any} out */
function actAt(name, u, out) {
  const A = ACTS[name], K = A.keys, from = A.from ?? 0; let v = Math.max(0, u); if (A.loop && v >= A.loop) v = from + ((v - from) % (A.loop - from));
  for (const k in out) delete out[k]; for (const [t, q] of K) { if (t > v + 1e-6) break; Object.assign(out, q); } return out;
}
/** the face that goes with a gesture or a pose when nobody names one */
const FACE_OF = /** @type {Record<string, string>} */ ({ cover: 'scream', think: 'doubt', pray: 'shut', hug: 'sad', shade: 'tense', listen: 'tense', wave: 'smile', talk: 'calm', up: 'fear', wipe: 'tired', call: 'scream' });
/** state.expr, in the words of whoever directs → a face; what is not known here is passed over @type {Record<string, string>} */
const EXPR = { wide: 'shock', afraid: 'fear', scared: 'fear', sad: 'sad', angry: 'angry', calm: 'calm', worried: 'worry', happy: 'smile', tired: 'tired', doubt: 'doubt', shut: 'shut' };
/** before the lens the same act is staged for a picture of head and shoulders: how the hands move over, [near, far, 1 = they change parts: the far hand goes to the mouth, the near arm would cover the face], and how much is left of crouching and bowing @type {Record<string, any>} */
const CLOSE = { start: [[0.04, 0.02, -0.34], [0.06, 0, -0.14]], drop: [[0, 0, -0.1], [0, 0, 0]], gasp: [[0, 0, 0.1], [0.04, -0.06, 0.26], 1], handsUp: [[-0.64, 0.3, 0], [-0.26, 0.12, -0.14]], cower: [[-0.02, 0, -0.16], [0.1, 0, -0.14]], recoil: [[0.02, 0.06, -0.3], [0, 0, -0.1]], stagger: [[0.06, -0.04, -0.38], [0.06, 0, -0.1]], smoke: [[0.1, 0.02, -0.06], [0.06, 0, -0.06]] };
export const GESTURES = Object.freeze([...Object.keys(ARMS), ...Object.keys(ACTS)]);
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

// ================================================================================================================ the face of a closeup
// Over 150 px (a head of 26 px and more) the head of the body gives way to a portrait: a skull worked out in the round (so that it turns, nods and takes the light of any lamp),
// toned in the steps of one ramp with the hue going from violet in the shade to ochre in the light, cleaned of lone px as a drawn portrait is, and over it eyes, brows, mouth,
// sweat and folds set px by px. The picture of a pose is kept until the pose changes; poses come in twelfths of a second (on twos).
//
// Places are (ahead, across, up) in heights of the head, from its middle; across + is the side nearer to who looks.

/** skin for a portrait: the ramp of a role's skin → seven steps, shade to light */
const FLESH = new Map([
  [W.skin, [0x22161e, 0x42282e, 0x67423e, 0x90604e, 0xb48468, 0xd4a988, 0xecccaa]],
  [W.tan,  [0x1c1218, 0x3a2022, 0x5e362e, 0x87523e, 0xaa7455, 0xca9a74, 0xe4c09a]],
  [W.pale, [0x2c2430, 0x50404c, 0x7c6468, 0xa88c84, 0xcab0a0, 0xe2d0be, 0xf4ead8]],
]);
const fleshOf = (/** @type {any} */ ramp) => FLESH.get(ramp) ?? /** @type {any} */ (FLESH.get(W.skin));
const INK = 0x140d14, SCLERA = [0x6e6872, 0xb4aeac, 0xe2ddd2], MOUTH = [0x1c0a12, 0x4a1a22, 0x8a4040], TEETH = [0x9a938c, 0xd8d2c4], DEW = [0x5a7480, 0x9cc0c8, 0xeaf6f4], LIP = [0x6a3a3a, 0x8e5550, 0xb0746a];
/** what the portraits draw besides the ramps of a role */
const FACE_RAMPS = [[INK, ...SCLERA], [...MOUTH, ...LIP], TEETH, DEW];

// A FACE IN ONE ROW. open: of the upper lid (1 calm, 1.5 torn open, 0 shut) · low: how far the lower lid comes up · in, out: the brow at the nose and at the temple, up + · jaw: how
// far it hangs · wide: of the mouth · curl: corners up + or down · teeth 0..1 · iris: its size (small: fear) · press: lips drawn in · gaze [ahead, up] · shake px · sweat 0..1 · flush
const CALM = { open: 0.7, low: 0, in: 0, out: 0, jaw: 0, wide: 1, curl: 0, teeth: 0, iris: 1, press: 0, gx: 0, gy: 0, shake: 0, sweat: 0, pale: 0 };
/** What a face can say. @type {Record<string, any>} */
export const FACES = Object.freeze({
  calm: CALM,
  worry:  { ...CALM, open: 0.84, in: 0.55, out: -0.25, curl: -0.35, wide: 0.92, press: 0.3 },
  fear:   { ...CALM, open: 1.08, in: 1, out: 0.05, jaw: 0.3, wide: 1.1, curl: -0.5, teeth: 0.8, iris: 0.76, shake: 1, sweat: 1, pale: 1 },
  shock:  { ...CALM, open: 1.3, low: -0.2, in: 0.9, out: 0.95, jaw: 0.8, wide: 0.74, curl: 0, teeth: 0.25, iris: 0.68, pale: 1 },
  scream: { ...CALM, open: 1.16, in: 0.75, out: 0.1, jaw: 1.25, wide: 1, curl: -0.1, teeth: 0.7, iris: 0.68, shake: 1, sweat: 0.6, pale: 1 },
  tense:  { ...CALM, open: 0.6, low: 0.25, in: -0.35, out: 0.1, press: 1, wide: 0.9, curl: -0.2, sweat: 0.4 },
  angry:  { ...CALM, open: 0.62, low: 0.2, in: -0.95, out: 0.3, jaw: 0.12, teeth: 1, wide: 1.05, curl: -0.6 },
  sad:    { ...CALM, open: 0.52, in: 0.8, out: -0.45, curl: -0.6, gy: -0.5 },
  tired:  { ...CALM, open: 0.42, in: 0.15, out: -0.2, curl: -0.15, gy: -0.3 },
  smile:  { ...CALM, open: 0.56, low: 0.35, out: 0.15, in: 0.1, wide: 1.2, curl: 0.8 },
  doubt:  { ...CALM, open: 0.54, in: -0.3, out: 0.55, curl: -0.25, wide: 0.86, press: 0.5 },
  shut:   { ...CALM, open: 0 },
  blank:  { ...CALM, open: 0.95, iris: 0.85 },
});
const FACE_KEYS = Object.keys(CALM);

// THE HEAD OF A ROLE: hair { cut, ramp, … }, hat { kind, ramp }, beard, glasses, age 0..1, and the build of the skull: jaw, nose, eye (its size), brow (how heavy), cheek, lips, soft 1 = a woman's or a
// child's brow and chin
/** @type {Record<string, any>} */
const HEADS = {
  researcher:  { hair: 'swept', age: 0.3, tired: 1, brow: 1.15, collar: 'turned', jaw: 1.04 },
  archivist:   { collar: 'shirt', collarRamp: W.cream, hair: 'side', glasses: 1, age: 0.5, nose: 1.1, jaw: 0.9 },
  guard:       { collar: 'stand', hair: 'crop', hat: 'peak', hatRamp: W.navy, badge: 1, jaw: 1.16, brow: 1.25, age: 0.45 },
  policeman:   { collar: 'stand', hair: 'crop', hat: 'peak', hatRamp: W.black, badge: 1, moustache: 1, jaw: 1.05, brow: 1.1, age: 0.4 },
  soldier:     { collar: 'stand', hair: 'crop', hat: 'helmet', hatRamp: W.olive, strap: 1, jaw: 1.06, age: 0.25 },
  doctor:      { collar: 'shirt', collarRamp: W.white, hair: 'side', age: 0.7, nose: 1.1, glasses: 0 },
  nurse:       { hair: 'bun', hat: 'nurse', soft: 1, eye: 1.12, lips: 1 },
  surgeon:     { collar: 'none', hair: 'none', hat: 'scrub', hatRamp: W.scrub, mask: W.scrub, age: 0.4 },
  scientist:   { hair: 'bob', glasses: 1, soft: 0.8, eye: 1.08, lips: 0.6 },
  worker:      { hair: 'crop', hat: 'hard', hatRamp: W.oilskin, jaw: 1.12, stubble: 1, age: 0.4, brow: 1.15 },
  miner:       { hair: 'crop', hat: 'hard', hatRamp: W.brass, lamp: 1, stubble: 1, dirt: 1, age: 0.5, jaw: 1.05 },
  engineer:    { hair: 'side', stubble: 1, age: 0.3 },
  sailor:      { hair: 'crop', hat: 'knit', hatRamp: W.black, stubble: 1, age: 0.4, jaw: 1.08 },
  captain:     { collar: 'stand', hair: 'crop', hat: 'peak', hatRamp: W.white, badge: 1, beard: 0.5, age: 0.8, nose: 1.1, brow: 1.2 },
  fisherman:   { collar: 'turned', hair: 'crop', hat: 'brim', hatRamp: W.oilskin, beard: 0.75, age: 0.9, nose: 1.15, brow: 1.2 },
  farmer:      { hair: 'crop', hat: 'brim', hatRamp: W.straw, wide: 1, stubble: 1, age: 0.6, nose: 1.1 },
  priest:      { collar: 'stand', collarRamp: W.black, hair: 'side', age: 0.8, jaw: 0.94, nose: 1.1 },
  nun:         { hair: 'none', hat: 'veil', soft: 1, age: 0.4 },
  monk:        { hair: 'none', hat: 'hood', hatRamp: W.brown, age: 0.5, stubble: 1 },
  baker:       { hair: 'crop', hat: 'toque', hatRamp: W.white, cheek: 1.25, jaw: 1.1, moustache: 1, age: 0.4 },
  blacksmith:  { hair: 'crop', beard: 0.8, jaw: 1.14, brow: 1.3, dirt: 1, age: 0.5, nose: 1.1 },
  driver:      { hair: 'crop', hat: 'peak', hatRamp: W.olive, soft: 0, stubble: 1, age: 0.4 },
  operator:    { collar: 'shirt', collarRamp: W.white, hair: 'swept', headset: 1, age: 0.1 },
  child:       { collar: 'round', hair: 'mop', child: 1, soft: 1, eye: 1.3, nose: 0.66 },
  girl:        { hair: 'long', child: 1, soft: 1, eye: 1.34, nose: 0.6 },
  oldMan:      { collar: 'shirt', collarRamp: W.cream, hair: 'ring', hat: 'flat', hatRamp: W.grey, age: 1, glasses: 1, nose: 1.2, brow: 1.1 },
  oldWoman:    { hair: 'bun', age: 1, soft: 0.7, nose: 1.08 },
  businessman: { collar: 'shirt', collarRamp: W.white, hair: 'side', age: 0.35, jaw: 1.06 },
  patient:     { collar: 'none', hair: 'mop', tired: 1, age: 0.2, stubble: 1, cheek: 0.84 },
  woman:       { hair: 'long', soft: 1, eye: 1.12, lips: 1 },
  man:         { hair: 'side', age: 0.2, stubble: 1 },
};

const mix = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ k) => a + (b - a) * k;
const smin = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ k) => { const h = Math.max(0, k - Math.abs(a - b)) / k; return Math.min(a, b) - h * h * k * 0.25; };
/** an ellipsoid, near enough */
const egg = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ c) => { const p = x / a, q = y / b, r = z / c, k0 = Math.sqrt(p * p + q * q + r * r), u = p / a, v = q / b, w = r / c, k1 = Math.sqrt(u * u + v * v + w * w) || 1e-6; return (k0 * (k0 - 1)) / k1; };
const rod = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number} */ ax, /** @type {number} */ ay, /** @type {number} */ az, /** @type {number} */ bx, /** @type {number} */ by, /** @type {number} */ bz, /** @type {number} */ r0, /** @type {number} */ r1) => {
  const dx = bx - ax, dy = by - ay, dz = bz - az, h = clamp(((x - ax) * dx + (y - ay) * dy + (z - az) * dz) / (dx * dx + dy * dy + dz * dz), 0, 1), X = x - ax - dx * h, Y = y - ay - dy * h, Z2 = z - az - dz * h;
  return Math.sqrt(X * X + Y * Y + Z2 * Z2) - (r0 + (r1 - r0) * h);
};
/** WHAT THE LAMPS DO TO A CLOSEUP. A white uniform under the key of a closeup burns out to one flat tone: bright cloth takes less of it. With o.held every colour keeps to its own ramp
 *  (a lamp moves a px along it, it does not mix it into another hue: a cheek that snaps to the green of a wall gives a portrait away); that needs every step of body.ramps to be an entry
 *  of the palette, so whoever builds the palette asks for it. Past the store of the engine: lit like the rest. */
const MATS = new Map(), KEEP = 0.3125;
const lumOf = (/** @type {number} */ c) => (0.3 * (c >> 16) + 0.59 * ((c >> 8) & 255) + 0.11 * (c & 255)) / 255;
const matOf = (/** @type {any} */ ramp, /** @type {boolean} */ held) => {
  const all = !ramp, bright = all || lumOf(ramp[Math.min(3, ramp.length - 1)]) > 0.72 && lumOf(ramp[1]) > 0.38; if (!held && !bright) return 0; const key = held ? ramp : all ? 'small' : 'bright';
  let id = MATS.get(key); if (id === undefined) { try { id = materialId(held ? { ramp, contrast: KEEP } : { lamps: all ? 0.25 : 0.5 }); } catch { id = 0; } MATS.set(key, id); } return id;
};
/* (a figure of 62 px under a lamp of the set takes less of it too: a slate coat has to stay slate, it is how one knows the hero) */
/** colour → the material of the ramp it is a step of @param {any[]} ramps */
const matsOf = (ramps, held = false) => { const m = new Map(); for (const q of ramps) if (q && typeof q !== 'number' && q.length > 2) for (const c of q) if (!m.has(c)) m.set(c, q); return (/** @type {number} */ c) => { const q = m.get(c); return q ? matOf(q, held) : 0; }; };
/** heads worked out already: a person and the line of light behind him ask for the same one @type {Map<string, any[]>} */
const MASSES = new Map();
const SKIN = 1, HAIR = 2, HAT = 3, TRIM = 4, BEARD = 5, NECK = 6, MASK = 7, COLLAR = 8;
/** collars: how high at the nape and in front, how far off the neck, how wide the gap in front, how broad the band */
const COLLARS = /** @type {Record<string, any>} */ ({ turned: [-0.34, -0.6, 0.075, 0.09, 0.3], stand: [-0.5, -0.6, 0.03, 0.02, 0.17], shirt: [-0.52, -0.68, 0.04, 0.07, 0.2], round: [-0.68, -0.78, 0.05, 0, 0.09] });

/**
 * The portrait of a role. draw(batch, x, y, view) lays it with the middle of the head on px (x, y).
 * (name: whose it is, for the store of heads · flat: nothing but its outline, in this colour)
 * @param {any} role its row @param {any} look its entry in HEADS @param {number} hh px from chin to crown @param {number} seed
 */
function createPortrait(role, look, hh, seed, name = '', flat = /** @type {number | undefined} */ (undefined), held = false) {
  const C = role.row.colors, flesh = fleshOf(C.skin), kid = look.child ? 1 : 0, soft = look.soft ?? 0, age = look.age ?? 0, jaw = look.jaw ?? 1, nose = (look.nose ?? 1) * (1 - 0.1 * soft), cheek = look.cheek ?? 1, heavy = look.brow ?? 1;
  const own = (/** @type {number} */ n) => hash1(n, seed + 71) - 0.5, long = (look.long ?? 1) * (1 + 0.05 * own(1)), apart = 1 + 0.07 * own(2), snub = 0.05 * own(3);
  const hairRamp = C.hair ?? W.hair, hatRamp = look.hatRamp ?? W.black, cut = look.hair ?? 'crop', hat = look.hat ?? null, beard = look.beard ?? 0;
  const size = Math.ceil(hh * 2.5), mid = size >> 1;
  const mat = new Uint8Array(size * size), tone = new Int8Array(size * size), deep = new Float32Array(size * size), pic = new Int32Array(size * size);
  const M = new Float64Array(9), P = new Float64Array(3), N = new Float64Array(3), T9 = new Float64Array(9), AT = new Float64Array(3), Q3 = new Float64Array(3);
  let hang = 0;                                                                  // how far the jaw is down, in heights
  const eyeU = kid ? -0.1 : -0.03, eyeF = kid ? 0.37 : 0.385, eyeS = (kid ? 0.165 : 0.158) * apart;

  function skin(/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) {
    const a = s < 0 ? -s : s, h = hang; if (u < eyeU) u = eyeU + (u - eyeU) / long;
    let d = egg(f + 0.06, s, u - 0.13, 0.47, 0.37, 0.385);                                                            // the skull
    d = smin(d, egg(f - 0.1, s, u + 0.08, 0.31, 0.29 * (0.5 + 0.5 * cheek), 0.38), 0.2);                              // the face
    d = smin(d, egg(f - 0.07, s, u + 0.27 + h * 0.6, 0.28, 0.245 * jaw, 0.2), 0.2);                                   // the jaw
    d = smin(d, egg(f - 0.285 - (kid ? 0 : 0.02), a - 0.03 * jaw * (1 - soft), u + 0.43 + h, 0.085, 0.075, 0.07), 0.13);  // the chin
    d = smin(d, egg(f - 0.24, a - 0.17, u + 0.13, 0.13, 0.095 * cheek, 0.12), 0.14);                                    // the cheekbones
    d = smin(d, rod(f, a, u, 0.36, 0.03, 0.07, 0.3, 0.25, 0.085, 0.05 * (1 - 0.35 * soft), 0.04), 0.08);              // the brow
    const q = egg(f - 0.5, a - eyeS, u - eyeU, 0.13, 0.105, 0.075); d = -smin(-d, q, 0.07);                           // where the eyes lie
    d = smin(d, egg(f - 0.325, a - eyeS, u - eyeU, 0.085, 0.09, 0.07), 0.03);
    d = smin(d, rod(f, s, u, 0.405, 0, 0.02, 0.44 + 0.075 * nose, 0, -0.155 + snub, 0.032, 0.05), 0.06);                     // the nose, its tip and wings
    d = smin(d, egg(f - 0.425, a - 0.052 * nose, u + 0.175, 0.05, 0.034, 0.036), 0.035);
    d = smin(d, egg(f - 0.375, s, u + 0.285 + h * 0.45, 0.07, 0.125, 0.055 + h * 0.3), 0.07);                         // the mouth stands out
    const e = egg(f + 0.05, a - 0.37, u + 0.06, 0.075, 0.032, 0.11); d = smin(d, e, 0.02);                            // the ears
    return d;
  }
  /** locks: ridges that run from the crown, so that hair breaks into strands with a lit side */
  function locks(/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u, /** @type {number} */ n, /** @type {number} */ twist) { const q = Math.atan2(s, f + 0.14) * n + u * twist; return Math.sin(q) * 0.5 + Math.sin(q * 1.73 + 1.3 + seed) * 0.5; }
  function hair(/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) {
    const a = s < 0 ? -s : s;
    if (cut === 'none') return 9;
    const thick = cut === 'crop' ? 0.014 : cut === 'ring' ? 0.03 : 0.045, top = egg(f + 0.075, s, u - 0.135, 0.47 + thick, 0.37 + thick, 0.39 + thick);
    // the line over the forehead and round the ear: in front of it there is skin
    const part = cut === 'side' ? -0.07 * clamp((s + 0.1) * 6, -1, 1) : 0, line = mix(0.37, 0.12, clamp((a - 0.1) / 0.26, 0, 1)) + part * 0.5, low = u < 0.27 ? (u > -0.02 ? 0.055 : u > -0.1 && a > 0.2 ? 0.03 : -0.1) : line + (u - 0.27) * 1.4;
    let d = Math.max(top, f - low, -0.3 - u + (f + 0.3) * 0.3);
    if (cut === 'ring') d = Math.max(d, u - 0.16);
    if (cut === 'swept') {                                                       // combed back with a lift over the forehead, one lock that fell out
      d = smin(d, egg(f - 0.12, s + 0.03, u - 0.46, 0.27, 0.3, 0.1), 0.07); d = Math.min(d, rod(f, s, u, 0.3, 0.1, 0.44, 0.435, 0.15, 0.27, 0.045, 0.014), rod(f, s, u, 0.34, 0.02, 0.44, 0.45, 0.05, 0.31, 0.04, 0.012));
    } else if (cut === 'side') d = smin(d, egg(f - 0.08, s + 0.07, u - 0.45, 0.32, 0.27, 0.085), 0.05);
    else if (cut === 'mop') { d = smin(d, egg(f - 0.07, s, u - 0.33, 0.37, 0.39, 0.22), 0.08); d = Math.max(d, -(u - 0.14 - 0.06 * Math.sin(s * 22 + 1) - 0.05 * Math.sin(s * 41)) - (f < 0.05 ? 9 : 0)); }
    else if (cut === 'bob') { d = smin(d, Math.max(egg(f + 0.1, s, u + 0.02, 0.46, 0.43, 0.5), f - 0.1 - (u > 0.2 ? 0.2 : 0), -0.36 - u), 0.05); d = smin(d, Math.max(egg(f - 0.04, s, u - 0.3, 0.4, 0.38, 0.22), -(u - 0.2 - 0.05 * Math.sin(s * 30))), 0.03); }
    else if (cut === 'long') { d = smin(d, Math.max(egg(f + 0.15, s, u + 0.32, 0.4, 0.42, 0.8), f - 0.07 - (u > 0.2 ? 0.2 : 0), -Math.max((s < 0 ? -s : s) - 0.2, -0.14 - f, u - 0.1)), 0.06); d = smin(d, Math.max(egg(f - 0.03, s, u - 0.29, 0.4, 0.38, 0.235), -(u - 0.4 + 1.15 * Math.abs(s + 0.05))), 0.03); }
    else if (cut === 'bun') { d = smin(d, egg(f + 0.5, s, u - 0.3, 0.16, 0.18, 0.17), 0.03); }
    return d + (cut === 'crop' ? 0.003 : 0.013) * locks(f, s, u, cut === 'long' || cut === 'bob' ? 13 : 10, cut === 'swept' ? 5 : 2.5);
  }
  /** the mass of a hat; its band, peak and badge are TRIM */
  function lid(/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) {
    if (!hat) return 9; const a = s < 0 ? -s : s;
    switch (hat) {
      case 'peak': { const v = u - 0.22 - (f + 0.1) * 0.12; return Math.min(Math.max(egg(f + 0.07, s, u - 0.1, 0.52, 0.43, 0.5), -v, v - 0.1), egg(f + 0.03, s, v - 0.2, 0.62, 0.54, 0.13)); }
      case 'helmet': return Math.max(egg(f + 0.06, s, u - 0.13, 0.58, 0.5, 0.5), -(u - 0.09 - (f < -0.1 ? -0.16 : 0) - (a > 0.3 ? -0.08 : 0)), -(egg(f + 0.06, s, u - 0.1, 0.53, 0.45, 0.45)));
      case 'hard': { const ridge = a < 0.05 ? 0.02 : 0; return Math.min(Math.max(egg(f + 0.06, s, u - 0.18, 0.56 + ridge, 0.46, 0.44 + ridge), -(u - 0.2)), egg(f - 0.1, s, u - 0.21 + (f > 0.3 ? (f - 0.3) * 0.16 : 0), 0.62, 0.47, 0.035)); }
      case 'knit': { const v = u - 0.2; return Math.min(Math.max(egg(f + 0.08, s, u - 0.16, 0.52, 0.42, 0.45) + 0.008 * Math.sin(Math.atan2(s, f + 0.1) * 26), -v), Math.max(egg(f + 0.06, s, u - 0.12, 0.55, 0.45, 0.48), -(v - 0.0), v - 0.13) + 0.01 * Math.sin(Math.atan2(s, f + 0.1) * 26)); }
      case 'flat': return Math.min(egg(f - 0.03, s, u - 0.37 + f * 0.12, 0.58, 0.47, 0.155), egg(f - 0.42, s, u - 0.25, 0.2, 0.28, 0.03));
      case 'brim': { const w = look.wide ? 0.95 : 0.8, h = u - 0.27 + (look.wide ? 0.1 : 0.34) * (f * f + s * s) * (f < 0 ? 1.1 : 0.55); return Math.min(Math.max(egg(f + 0.05, s, u - 0.2, 0.5, 0.41, 0.48), -(u - 0.25)), Math.max(Math.sqrt(f * f + s * s * 1.2) - w, Math.abs(h) - 0.022)); }
      case 'toque': { const v = u - 0.25; return Math.min(Math.max(egg(f + 0.06, s, u - 0.1, 0.5, 0.41, 0.7), -v, v - 0.26), egg(f + 0.1, s, u - 0.72, 0.56, 0.52, 0.27) + 0.018 * Math.sin(Math.atan2(s, f) * 9)); }
      case 'scrub': return Math.max(egg(f + 0.08, s, u - 0.14, 0.52, 0.42, 0.45), -(u - 0.18 - (f + 0.1) * 0.25)) + 0.006 * Math.sin(f * 30 + s * 9);
      case 'nurse': return Math.max(Math.abs(f + 0.02 + (u - 0.5) * 0.25) - 0.15, Math.abs(u - 0.56) - 0.1, a - 0.24 - (u - 0.45) * 0.5);
      case 'hood': case 'veil': { const o = egg(f + 0.14, s, u - 0.08, 0.62, 0.52, 0.62), i = egg(f - 0.2, s, u - 0.02, 0.5, 0.37, 0.52), fall = Math.max(egg(f + 0.16, s, u + 0.55, 0.5, 0.6, 0.7), -egg(f - 0.3, s, u + 0.4, 0.4, 0.3, 0.6)); return smin(Math.max(o, -i), fall, 0.1); }
      default: return 9;
    }
  }
  function trim(/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) {
    if (hat === 'peak') return Math.max(egg(f - 0.34, s, u - 0.265 + (f - 0.38) * 0.42, 0.34, 0.37, 0.034), 0.16 - f);
    if (hat === 'veil') { const a = egg(f + 0.07, s, u - 0.05, 0.55, 0.43, 0.56), i = egg(f - 0.16, s, u + 0.03, 0.46, 0.3, 0.44); return Math.max(a, -i, f - 0.42, -0.75 - u); }
    if (hat === 'helmet' && look.strap) { const a = Math.abs(s); return rod(f, a, u, 0.03, 0.36, 0.1, 0.16, 0.2, -0.44, 0.022, 0.022); }
    return 9;
  }
  const beardAt = (/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) => {
    let d = 9; const a = s < 0 ? -s : s, h = hang;
    if (beard) d = Math.max(smin(egg(f - 0.16, s, u + 0.34 + h * 0.8, 0.3, 0.265, 0.2), egg(f - 0.24, s, u + 0.46 + 0.14 * beard + h, 0.17, 0.19, 0.14 + 0.16 * beard), 0.1), u + 0.2 - (a > 0.2 ? 0.22 : 0) + (f > 0.3 && a < 0.1 ? 0.14 + h * 0.5 : 0)) + 0.012 * Math.sin(a * 34 + u * 6) + 0.01 * Math.sin(f * 40);
    if (beard || look.moustache) d = Math.min(d, rod(f, a, u, 0.475, 0.02, -0.225, 0.37, 0.16, -0.285, 0.034, 0.016) + 0.006 * Math.sin(a * 70));
    return d;
  };
  const neck = (/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) => rod(f, s, u, -0.06, 0, -0.25, -0.13, 0, -0.95, 0.175 * (1 - 0.2 * soft - 0.15 * kid), 0.2 * (1 - 0.2 * soft - 0.15 * kid));
  const maskAt = (/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) => (look.mask ? Math.max(Math.min(egg(f - 0.16, s, u + 0.25, 0.345, 0.3, 0.27), egg(f - 0.3, s, u + 0.22, 0.24, 0.15, 0.19)), u + 0.05, 0.06 - f) : 9);
  const COL = COLLARS[look.collar ?? (hat === 'hood' || hat === 'veil' ? 'none' : soft > 0.6 ? 'round' : 'shirt')] ?? null;
  const collar = (/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) => {
    const F = f + 0.1 - u * 0.11, R0 = 0.185 * (1 - 0.2 * soft - 0.15 * kid) + COL[2] + (u + 0.95) * (COL[0] > -0.4 ? 0.1 : 0.02), q = Math.sqrt(F * F + s * s * 0.94), ahead = clamp((F / (q || 1) + 0.35) / 1.35, 0, 1), top = mix(COL[0], COL[1], ahead * ahead);
    return Math.max(Math.abs(q - R0) - 0.022, u - top, top - COL[4] * (1 + 0.5 * ahead) - u, COL[3] && F > 0 ? COL[3] * clamp((u - top) * 3 + 1.4, 0.15, 1.3) - Math.abs(s) : -1);
  };
  // the collar and the foot of the neck sit on the shoulders: they stay when the head turns over them (T9: the axes of the trunk, AT: where the neck leaves it, in the picture)
  const PIVOT = [-0.08, -0.3];
  const trunk = () => { const x = X3 - AT[0], y = Y3 - AT[1], z = Z3 - AT[2]; Q3[0] = x * T9[0] + y * T9[1] + z * T9[2] + PIVOT[0]; Q3[1] = x * T9[3] + y * T9[4] + z * T9[5]; Q3[2] = x * T9[6] + y * T9[7] + z * T9[8] + PIVOT[1]; return Q3; };
  let what = 0, X3 = 0, Y3 = 0, Z3 = 0;
  function all(/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) {
    let d = skin(f, s, u); what = SKIN; let q = 9; const low = Y3 > AT[1] - 0.12, b = low ? trunk() : null; if (b) { q = smin(neck(f, s, Math.max(u, -0.42)), neck(b[0], b[1], b[2]), 0.05); if (q < d) { d = q; what = NECK; } }
    if (u > -1 && (q = hair(f, s, u)) < d) { d = q; what = HAIR; }
    if (beard || look.moustache) { q = beardAt(f, s, u); if (q < d) { d = q; what = BEARD; } }
    if (hat) { q = lid(f, s, u); if (q < d) { d = q; what = HAT; } q = trim(f, s, u); if (q < d) { d = q; what = TRIM; } }
    if (COL && b && b[2] < -0.3) { q = collar(b[0], b[1], b[2]); if (q < d) { d = q; what = COLLAR; } }
    if (look.mask) { q = maskAt(f, s, u); if (q < d) { d = q; what = MASK; } }
    return d;
  }
  /** from the picture (right, down, toward you; in heads) to the head */
  const into = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z) => { P[0] = x * M[0] + y * M[1] + z * M[2]; P[1] = x * M[3] + y * M[4] + z * M[5]; P[2] = x * M[6] + y * M[7] + z * M[8]; return P; };
  const field = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z) => { X3 = x; Y3 = y; Z3 = z; const q = into(x, y, z); return all(q[0], q[1], q[2]); };
  /** a place of the head → px of the picture [x, y, near] */
  const out = (/** @type {number} */ f, /** @type {number} */ s, /** @type {number} */ u) => [mid + (f * M[0] + s * M[3] + u * M[6]) * hh, mid + (f * M[1] + s * M[4] + u * M[7]) * hh, f * M[2] + s * M[5] + u * M[8]];

  const ramps = /** @type {any[]} */ ([]); ramps[SKIN] = ramps[NECK] = flesh; ramps[HAIR] = ramps[BEARD] = hairRamp; ramps[HAT] = hat === 'veil' ? W.black : hat === 'nurse' ? W.white : hatRamp; ramps[TRIM] = hat === 'veil' ? W.white : hat === 'helmet' ? W.brown : W.black; ramps[MASK] = look.mask ?? W.white; ramps[COLLAR] = look.collarRamp ?? C.coat ?? C.over ?? C.top;
  const matFor = matsOf([flesh, ...ramps.filter(Boolean)], held);
  // from light to step: where one step ends and the next begins
  const LIMITS = [0.1, 0.24, 0.42, 0.62, 0.85, 1.12], LIMITS5 = [0.16, 0.4, 0.7, 1.04], LIMITS4 = [0.22, 0.55, 1.0];

  /** the mass of the head under one light → mat, tone, deep @param {any} v */
  function model(v) {
    mat.fill(0); const L = v.light, ll = Math.hypot(L[0], L[1], L[2]) || 1, lx = L[0] / ll, ly = L[1] / ll, lz = L[2] / ll, amb = v.ambient ?? 0.2, key = v.key ?? 1;
    const y1 = Math.min(size, mid + Math.ceil(hh * 1.1));
    for (let y = 0; y < y1; y++) for (let x = 0; x < size; x++) {
      const X = (x + 0.5 - mid) / hh, Y = (y + 0.5 - mid) / hh; let z = 0.95, d = 0, hit = false;
      if (X * X + Y * Y > 1.5) continue;
      for (let n = 0; n < 34; n++) { d = field(X, Y, z); if (d < 0.004) { hit = true; break; } z -= Math.max(0.005, d * 0.8); if (z < -0.95) break; }
      if (!hit) continue;
      const i = y * size + x, m = what; mat[i] = m; deep[i] = z;
      const e = 0.012, d0 = field(X, Y, z); N[0] = field(X + e, Y, z) - d0; N[1] = field(X, Y + e, z) - d0; N[2] = field(X, Y, z + e) - d0; const l = Math.hypot(N[0], N[1], N[2]) || 1, nx = N[0] / l, ny = N[1] / l, nz = N[2] / l;
      const dl = nx * lx + ny * ly + nz * lz; let sh = 1;
      if (dl > 0) { let t = 0.05; for (let n = 0; n < 9; n++) { const q = field(X + nx * 0.02 + lx * t, Y + ny * 0.02 + ly * t, z + nz * 0.02 + lz * t); if (q < 0.006) { sh = 0.12; break; } t += Math.max(0.03, q); if (t > 0.9) break; } }
      const ao = clamp(field(X + nx * 0.09, Y + ny * 0.09, z + nz * 0.09) / 0.09, 0, 1);
      const q0 = into(X, Y, z), strand = m === HAIR ? locks(q0[0], q0[1], q0[2], cut === 'crop' ? 17 : 15, cut === 'swept' ? 6 : 3) : m === BEARD ? Math.sin(Math.abs(q0[1]) * 46 + q0[2] * 9 + Math.sin(q0[2] * 14) * 1.4) * 0.7 + 0.3 * Math.sin(q0[0] * 31) : 0;
      let k = amb * (0.45 + 0.55 * ao) * (1 - 0.25 * ny) + key * Math.max(0, dl) * sh * (0.6 + 0.4 * ao) + 0.1 * Math.max(0, -nx * lx + 0.3 * nz - 0.3 * ny) * ao;
      if (m === HAIR || m === BEARD) { const hx = lx, hy = ly, hz = lz + 1, hl = Math.hypot(hx, hy, hz), sp = (nx * hx + ny * hy + nz * hz) / hl; if (sp > 0.93 + 0.03 * strand && sh === 1) k += 0.34 * key; k *= 1 + 0.42 * strand; }
      if ((m === HAT && (hat === 'hard' || hat === 'helmet')) || (m === TRIM && hat === 'peak')) { const hz = lz + 1, hl = Math.hypot(lx, ly, hz), sp = (nx * lx + ny * ly + nz * hz) / hl; if (sp > 0.975 && sh === 1) k += 0.6; }
      const n = ramps[m].length, T = n > 5 ? LIMITS : n > 4 ? LIMITS5 : LIMITS4; let s = 0; while (s < T.length && k > T[s]) s++; tone[i] = Math.min(s, n - 1);
    }
    // where one form stands before another: a line on the farther one
    for (let y = 1; y < y1 - 1; y++) for (let x = 1; x < size - 1; x++) { const i = y * size + x; if (!mat[i] || mat[i] === NECK) continue; for (const o of [1, -1, size]) { const j = i + o; if (mat[j] && deep[j] - deep[i] > 0.09) { tone[i] = Math.max(0, tone[i] - (mat[i] === SKIN && mat[j] === SKIN ? 1 : 1)); break; } } }
    clean(); clean();
  }
  const was = new Int8Array(size * size), bare = new Int8Array(size * size); let lastMass = '';
  /** lone px join what lies round them: clusters, not noise */
  function clean() {
    was.set(tone);
    for (let y = 1; y < size - 1; y++) for (let x = 1; x < size - 1; x++) {
      const i = y * size + x, m = mat[i]; if (!m) continue; let same = 0, sum = 0, n = 0;
      for (const o of [1, -1, size, -size]) if (mat[i + o] === m) { n++; sum += was[i + o]; if (was[i + o] === was[i]) same++; }
      if (n > 1 && same === 0) tone[i] = Math.round(sum / n); else if (n === 4 && same === 1) { const q = [was[i + 1], was[i - 1], was[i + size], was[i - size]].filter((t) => t !== was[i]); if (q[0] === q[1] && q[1] === q[2]) tone[i] = q[0]; }
    }
  }
  const px = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => { if (x >= 0 && y >= 0 && x < size && y < size) pic[y * size + x] = c + 1; };
  const isSkin = (/** @type {number} */ x, /** @type {number} */ y) => mat[y * size + x] === SKIN;
  /** a step up or down of what is there, on skin */
  const shade = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ by) => { const i = y * size + x; if (mat[i] === SKIN) { tone[i] = clamp(tone[i] + by, 0, flesh.length - 1); pic[i] = flesh[tone[i]] + 1; } };
  /** how much of a side of the face is seen: of an eye at ±across */
  const seen = (/** @type {number} */ s) => { const c = Math.cos(0.42), q = Math.sin(0.42) * s; return M[2] * c + M[5] * q; };

  function eye(/** @type {number} */ side, /** @type {any} */ v) {
    const E = v.face, k = seen(side), at = out(eyeF, side * eyeS, eyeU); if (k < 0.16) return;
    const ahead = M[0] >= 0 ? 1 : -1, cx = at[0], cy = at[1], W2 = hh * 0.098 * (look.eye ?? 1) * Math.pow(k, 0.8), hi = hh * 0.052 * (look.eye ?? 1), x0 = Math.round(cx - W2), x1 = Math.round(cx + W2) - 1, n = x1 - x0;
    const open = E.open, dn = hi * (0.72 - E.low * 0.8), base = Math.round(cy), inner = side > 0 ? 1 : -1;
    // the iris, and where it looks
    const ir = Math.min(Math.max(1, W2 * (kid ? 0.4 : 0.56)), Math.max(hi > 2.4 ? 1.5 : 1, hi * 0.98 * E.iris * (0.6 + 0.4 * k))), ix = Math.round(cx + clamp(E.gx, -1, 1) * W2 * 0.5 + (0.12 * W2) * ahead * (1 - k)), iy = base - Math.round(E.gy * hi * 0.5 + 0.1 * hi), ramp = look.iris ?? W.grey;
    const on = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c) => { const m = mat[y * size + x]; if (m === SKIN || m === BEARD) px(x, y, c); }, roll = M[1] * 0, dusk = tone[clamp(Math.round(cy + hi * 2.2), 0, size - 1) * size + clamp(Math.round(cx), 0, size - 1)] < 3;
    if (n < 5) {                                                                  // (too few px for an iris, a pupil and a spark: what is left is where it looks)
      const ht = open < 0.12 ? 0 : clamp(Math.round(hi * open * 1.05), 1, 4), xi = clamp(Math.round(cx + clamp(E.gx, -1, 1) * 0.9 + 0.35 * ahead - 0.5), x0, x1 - 1);
      for (let x = x0; x <= x1; x++) { on(x, base - ht, INK); for (let y = base - ht + 1; y <= base + (ht ? Math.round(dn * 0.6) : 0); y++) on(x, y, (x === xi || x === xi + 1) && Math.abs(y - base + (ht >> 1) - 1) <= (E.iris > 0.8 ? 9 : 1) ? (x === xi + (ahead > 0 ? 0 : 1) ? (y > base ? ramp[1] : ramp[0]) : y > base ? ramp[1] : INK) : dusk ? SCLERA[0] : Math.abs(x - cx) > 1.6 ? SCLERA[1] : SCLERA[2]); if (ht) shade(x, base + Math.round(dn * 0.6) + 1, -1); }
      return;
    }
    for (let x = x0; x <= x1; x++) {
      const u = n > 0 ? ((x - x0) / n) * 2 - 1 : 0, w = u * ahead * inner, arc = 1 - Math.pow(Math.abs(w > 0 ? w * 0.96 : w), 2.2), low = 1 - Math.pow(Math.abs(u), 2.4);
      let top = base - Math.round(hi * open * 1.3 * arc + roll) , bot = base + Math.round(dn * low);
      if (open < 0.12) { top = bot = base + Math.round(dn * 0.8 * low); on(x, bot, INK); if (Math.abs(u) < 0.6) shade(x, bot - 2, 1); continue; }
      for (let y = top; y <= bot; y++) {
        const dx = x - ix + 0, dy = y - iy, r = Math.sqrt(dx * dx * (1 / Math.max(0.35, k)) + dy * dy);
        let c = y === top && hi * open > 2 ? SCLERA[1] : Math.abs(u) > 0.8 ? SCLERA[0] : SCLERA[2];
        if (v.key < 0.5 || dusk) c = y === top ? SCLERA[0] : SCLERA[1];
        if (r <= ir + 0.35) c = r <= Math.max(0.6, ir * 0.46) ? INK : r > ir - 0.45 && ir > 2.2 ? ramp[0] : y > iy ? ramp[2] : ramp[1];
        on(x, y, c);
      }
      // the lid: a dark line that thickens outward, the fold over it, the rim and the bag under the eye
      on(x, top - 1, INK); if (w < -0.25 && hi > 2.2 && !soft) on(x, top - 1, INK); if (soft && w < -0.45) on(x, top - 2, INK);
      if (hi > 2 && Math.abs(u) < 0.85 && open < 1.4) shade(x, top - 3 - (soft && w < -0.1 ? 1 : 0), -1);
      if (Math.abs(u) < 0.9) shade(x, bot + 1, -1);
      if ((look.tired || age > 0.6) && u * ahead * inner < 0.7 && Math.abs(u) < 0.8 && hi > 2) shade(x, bot + 1 + Math.round(hi * 0.9), -1);
    }
    if (soft && hi > 2) { const o = ahead * inner < 0 ? x1 + 1 : x0 - 1; if (open > 0.3) on(o, base - Math.round(0.35 * hi), INK); }
    // the spark of the lamp
    if (open > 0.35) { const gx = ix + (v.light[0] > 0 ? 1 : -1) * Math.max(1, Math.round(ir * 0.45)), gy = iy - Math.max(1, Math.round(ir * 0.45)); if (gy >= base - Math.round(hi * open * 1.25) + 0) { on(gx, gy, 0xf4f2e8); if (ir > 3.2) on(gx, gy + 1, 0xf4f2e8); } }
    if (E.tear && k > 0.5) { const tx = Math.round(cx + ahead * W2 * 0.4); for (let q = 0; q < Math.round(E.tear * hh * 0.2); q++) on(tx, base + Math.round(dn) + 1 + q, q % 4 === 3 ? DEW[1] : DEW[2]); }
  }
  function brow(/** @type {number} */ side, /** @type {any} */ v) {
    const E = v.face, k = seen(side); if (k < 0.1) return; const ahead = M[0] >= 0 ? 1 : -1, c = hairRamp, thick = Math.max(1, Math.round(hh * 0.034 * heavy * (1 - 0.3 * soft)));
    const over = 0.118 + 0.035 * (E.open > 1 ? E.open - 1 : 0), A = out(0.43, side * 0.045, eyeU + over - 0.012 + 0.05 * E.in), B = out(0.405, side * 0.15, eyeU + over + 0.022 + 0.022 * (E.in + E.out)), D = out(0.3, side * 0.262, eyeU + over - 0.006 + 0.045 * E.out);
    const x0 = Math.round(Math.min(A[0], D[0])), x1 = Math.round(Math.max(A[0], D[0])); void ahead;
    for (let x = x0; x <= x1; x++) {
      // (through the three points)
      const t = A[0] === D[0] ? 0 : (x - A[0]) / (D[0] - A[0]), tb = clamp((B[0] - A[0]) / (D[0] - A[0] || 1), 0.25, 0.75), y = t < tb ? mix(A[1], B[1], Math.sin((t / tb) * Math.PI * 0.5)) : mix(B[1], D[1], 1 - Math.cos(((t - tb) / (1 - tb)) * Math.PI * 0.5)), h = t < 0.08 ? Math.max(1, thick - 1) : t > 0.72 ? Math.max(1, thick - 1) : thick, Y = Math.round(y);
      for (let q = 0; q < h; q++) { const yy = Y - q, i = yy * size + x; if (mat[i] === SKIN) px(x, yy, role.row.colors.hair === W.ash || role.row.colors.hair === W.white ? c[q === h - 1 ? 2 : 1] : c[q === h - 1 && h > 1 ? Math.min(2, c.length - 1) : 1]); }
    }
    // the folds of fear between and over the brows
    if (E.in > 0.45 && side > 0) for (let e = 0; e < (E.in > 0.8 ? 2 : 1); e++) for (let s = -0.13; s < 0.17; s += 0.5 / hh) { const q = out(0.4, s, 0.24 + e * 0.075 - 0.25 * s * s), i = Math.round(q[1]) * size + Math.round(q[0]); if (mat[i] === SKIN) pic[i] = flesh[Math.max(0, tone[i] - 1)] + 1; }
    if (E.in < -0.3) for (let u = 0; u < 0.07; u += 0.5 / hh) { const q = out(0.43, side * 0.035, eyeU + 0.1 + u), i = Math.round(q[1]) * size + Math.round(q[0]); if (mat[i] === SKIN) pic[i] = flesh[Math.max(0, tone[i] - 2)] + 1; }
  }
  function mouth(/** @type {any} */ v) {
    if (look.mask) return; const E = v.face, front = M[2] * 0.95, w = 0.135 * E.wide * (1 - 0.12 * soft - 0.15 * kid), u0 = -0.272, h = hang;
    if (front < -0.3) return;
    const L = out(0.375 - 0.02 * E.wide, w, u0 + 0.045 * E.curl - h * 0.35), R = out(0.375 - 0.02 * E.wide, -w, u0 + 0.045 * E.curl - h * 0.35), Q = out(0.452, 0, u0 + 0.006 + 0.012 * E.in), B = out(0.43 - h * 0.2, 0, u0 - h * 1.25 - 0.004);
    const lo = Math.min(L[0], R[0], Q[0]), hi2 = Math.max(L[0], R[0], Q[0]), x0 = Math.round(lo), x1 = Math.round(hi2), far = R, near = L, lips = look.lips ? [LIP[0], LIP[1], LIP[2]] : null;
    const at = (/** @type {number} */ x, /** @type {number} */ my) => {      // a curve through both corners and the middle
      const a = near, b = far, q = Q; const t = x <= q[0] === a[0] <= q[0] ? (q[0] === a[0] ? 1 : clamp((x - a[0]) / (q[0] - a[0]), 0, 1)) : (q[0] === b[0] ? 1 : clamp((x - b[0]) / (q[0] - b[0]), 0, 1)), y = x <= q[0] === a[0] <= q[0] ? a[1] : b[1]; return [mix(y, my, Math.sin(t * Math.PI * 0.5)), t];
    };
    const tall = (B[1] - Q[1]); let n = 0;
    for (let x = x0; x <= x1; x++) {
      const [y0, t] = at(x, Q[1]), top = Math.round(y0), bot = Math.round(at(x, B[1])[0]), i = top * size + x; if (!isSkin(x, top) && mat[i] !== BEARD) continue; n++;
      const hairy = mat[i] === BEARD || beard || look.moustache;
      if (bot - top < 2) {
        px(x, top, hh > 44 ? (t < 0.15 ? flesh[1] : tall > 1 || lips ? MOUTH[0] : flesh[0]) : t < 0.3 ? flesh[Math.max(1, tone[i] - 2)] : lips ? MOUTH[1] : flesh[tone[i] > 2 ? 1 : 0]);
        if (E.press < 0.7 && !hairy) { if (lips) { if (t > 0.2) px(x, top - 1, lips[0]); if (t > 0.3) px(x, top + 1, lips[t > 0.55 ? 2 : 1]); } else { if (t > 0.45 && hh > 44) shade(x, top - 1, -1); if (t > 0.3) shade(x, top + 1, 1); } }
        if (t > 0.35 && !hairy) shade(x, top + 2 + (lips ? 1 : 0), -1);
      } else {
        const teeth = Math.round((bot - top) * 0.28 * E.teeth + (E.teeth > 0.2 ? 0.6 : 0)), tongue = bot - Math.round((bot - top) * 0.3);
        px(x, top - 1, lips ? lips[0] : flesh[1]);
        for (let y = top; y <= bot; y++) { let c = MOUTH[0]; if (y - top < teeth && t > 0.1) c = t > 0.35 ? TEETH[1] : TEETH[0]; else if (E.teeth > 0.6 && bot - y < teeth * 0.6 && t > 0.3) c = TEETH[0]; else if (y >= tongue && t > 0.4) c = MOUTH[1]; px(x, y, c); }
        px(x, bot + 1, lips ? lips[1] : flesh[t > 0.4 ? 3 : 2]); if (t > 0.4) shade(x, bot + 3, -1);
      }
    }
    // the corner runs on into the cheek
    for (const c of [L, R]) { const x = Math.round(c[0]), y = Math.round(c[1]), s = c === L ? -1 : 1; if (isSkin(x, y)) { if (hh > 44 || Math.abs(E.curl) > 0.35) shade(x + s * (M[0] >= 0 ? 1 : -1) * 1, y + (E.curl < 0 ? 1 : hh > 44 ? 0 : -1), hh > 44 ? -2 : -1); } }
  }
  /** folds and marks as lines on the skin, a step darker than where they run */
  function crease(/** @type {number[]} */ p, by = -1, far = true) {
    for (let k = 0; k + 5 < p.length; k += 3) for (let t = 0; t < 1; t += 0.6 / hh / Math.max(0.02, Math.hypot(p[k + 3] - p[k], p[k + 4] - p[k + 1], p[k + 5] - p[k + 2]))) for (const s of far ? [1, -1] : [1]) {
      const q = out(mix(p[k], p[k + 3], t), s * mix(p[k + 1], p[k + 4], t), mix(p[k + 2], p[k + 5], t)), x = Math.round(q[0] - 0.5), y = Math.round(q[1] - 0.5), i = y * size + x; if (x < 1 || y < 1 || x >= size - 1 || y >= size - 1 || mat[i] !== SKIN || q[2] * 1 < deep[i] - 0.07) continue; pic[i] = flesh[clamp(tone[i] + by, 0, 6)] + 1;
    }
  }

  let last = ''; /** @type {number[]} */ const R = []; let nNeck = 0;
  /**
   * @param {{ yaw: number, nod: number, tilt: number, dir: number, face: any, light: number[], key: number, ambient: number, warm?: number, rim?: any, sweat: number, drop: number }} v
   * yaw: 0 in profile, π/2 to the front
   */
  function build(v0) {
    // the smaller the head, the more its face has to say: a brow that moves by half a px does not move
    const G0 = v0.face, big = clamp(44 / hh, 1, 1.5), q9 = 1 + (big - 1) * 2, F = big > 1 ? { ...G0, in: G0.in * q9 * 1.15, out: G0.out * q9, curl: G0.curl * q9 * 1.1, jaw: Math.min(1.25, G0.jaw * (1 + (big - 1) * 0.5)), open: G0.open > 1 ? 1 + (G0.open - 1) * q9 : G0.open < 0.9 ? G0.open * (0.72 + 0.28 / big) : G0.open } : G0, v = { ...v0, face: F }, id = [v.yaw.toFixed(2), v.nod.toFixed(2), v.tilt.toFixed(2), v.dir, ...FACE_KEYS.map((k) => F[k].toFixed(2)), v.light.map((c) => c.toFixed(1)), v.key.toFixed(2), v.ambient.toFixed(2), (v.trunk ?? 0.5).toFixed(2), v.rim?.color, v.rim?.side, v.sweat.toFixed(1), v.drop].join();
    if (id === last) return; last = id;
    hang = 0.125 * F.jaw;
    // (worked out as it faces right; v.dir mirrors the picture of the axes, not the light)
    const cy = Math.cos(v.yaw), sy = Math.sin(v.yaw), cn = Math.cos(v.nod), sn = Math.sin(v.nod), ct = Math.cos(v.tilt), st = Math.sin(v.tilt), D = v.dir;
    const ax = [[cy * cn, sn, sy * cn], [-sy, 0, cy], [cy * sn, -cn, sy * sn]];      // ahead, across, up, as (right, down, near)
    for (let k = 0; k < 3; k++) { const [x, y, z] = ax[k]; M[k * 3] = (x * ct - y * st) * D; M[k * 3 + 1] = x * st + y * ct; M[k * 3 + 2] = z; }
    const tc = Math.cos(v.trunk ?? 0.5), ts = Math.sin(v.trunk ?? 0.5); T9.set([tc * D, 0, ts, -ts * D, 0, tc, 0, -1, 0]); for (let k = 0; k < 3; k++) AT[k] = PIVOT[0] * M[k] + PIVOT[1] * M[6 + k];
    const mass = [v.yaw.toFixed(2), v.nod.toFixed(2), v.tilt.toFixed(2), v.dir, F.jaw.toFixed(2), v.light.map((c) => c.toFixed(1)), v.key.toFixed(2), v.ambient.toFixed(2), (v.trunk ?? 0.5).toFixed(2)].join();
    if (mass === lastMass) tone.set(bare); else {
      const key = `${name}|${hh}|${seed}|${mass}`; let q = MASSES.get(key);
      if (q) { mat.set(q[0]); tone.set(q[1]); deep.set(q[2]); } else { model(v); q = [mat.slice(), tone.slice(), deep.slice()]; MASSES.set(key, q); if (MASSES.size > 24) MASSES.delete(MASSES.keys().next().value); }
      bare.set(tone); lastMass = mass;
    }
    if (flat !== undefined) { for (let i = 0; i < pic.length; i++) pic[i] = mat[i] ? flat + 1 : 0; runs(); return; }
    for (let i = 0; i < pic.length; i++) { const m = mat[i]; pic[i] = m ? ramps[m][tone[i]] + 1 : 0; }
    // wear
    if (age > 0.45) { crease([0.4, 0.075, -0.17, 0.35, 0.15, -0.25, 0.3, 0.165, -0.33]); crease([0.27, 0.25, -0.01, 0.2, 0.3, 0.02]); }
    if (age > 0.75) { crease([0.36, 0, 0.25, 0.3, 0.16, 0.24]); crease([0.34, 0, 0.32, 0.28, 0.14, 0.31]); crease([0.27, 0.25, -0.05, 0.2, 0.29, -0.06]); crease([0.33, 0.14, -0.31, 0.28, 0.16, -0.4]); }
    if (look.tired) crease([0.34, 0.2, -0.11, 0.38, 0.11, -0.13], -1);
    if (look.cheek < 0.9) crease([0.27, 0.23, -0.16, 0.25, 0.17, -0.32], -1);
    crease([-0.05, 0.39, 0.0, -0.08, 0.39, -0.06, -0.04, 0.39, -0.11], -2, true);                                    // the ear
    if (look.stubble || look.dirt) for (let y = 1; y < size - 1; y++) for (let x = 1; x < size - 1; x++) { const i = y * size + x; if (mat[i] !== SKIN) continue; const q = into((x + 0.5 - mid) / hh, (y + 0.5 - mid) / hh, deep[i]), f = q[0], a = Math.abs(q[1]), u = q[2];
      if (look.stubble && u < -0.22 - (a > 0.14 ? -0.1 * ((a - 0.14) * 8) : 0) + (f < 0.1 ? 0.2 : 0) && f > -0.02 && tone[i] > 2 && ((x + y) & 1) === 0 && !(u > -0.33 && a < 0.1 && f > 0.34)) pic[i] = flesh[tone[i] - 1] + 1;
      if (look.dirt && hash1(Math.floor(a * 9) * 7 + Math.floor((u + 1) * 8) * 31 + (q[1] > 0 ? 3 : 0), 11) > 0.74 && tone[i] > 1) pic[i] = flesh[tone[i] - 1] + 1; }
    // a helmet that has been worn: scratches that show light, a dent, dirt along the rim
    if (hat === 'hard' || hat === 'helmet') for (let k = 0; k < 7; k++) {
      const f = 0.42 * (hash1(k, seed + 61) * 1.5 - 0.5), u = 0.26 + 0.3 * hash1(k, seed + 62), q = out(f, 0.34 * (hash1(k, seed + 63) - 0.1), u), n = 1 + Math.round(hash1(k, seed + 64) * hh * 0.07), by = k < 4 ? 1 : -1, slant = k & 1 ? 1 : 0;
      for (let e = 0; e < n; e++) { const x = Math.round(q[0]) + e, y = Math.round(q[1]) + (slant ? e >> 1 : 0), i = y * size + x; if (mat[i] === HAT && mat[i - size] === HAT) pic[i] = ramps[HAT][clamp(tone[i] + by, 0, ramps[HAT].length - 1)] + 1; }
    }
    // nostrils
    for (const s of [1, -1]) { const q = out(0.455 + 0.02 * nose, s * 0.045 * nose, -0.2); if (seen(s) > 0.12 || s > 0) { const x = Math.round(q[0] - 0.5), y = Math.round(q[1] - 0.5); if (isSkin(x, y)) { px(x, y, flesh[0]); if (hh > 44 && seen(s) > 0.5) px(x - (M[0] >= 0 ? 1 : -1), y, flesh[1]); } } }
    mouth(v); eye(-1, v); eye(1, v); brow(-1, v); brow(1, v);
    if (look.glasses) glass(v);
    if (look.headset) headset();
    if (hat === 'peak' && look.badge) { const q = out(0.5, 0, 0.38), x = Math.round(q[0]), y = Math.round(q[1]); for (let a = -1; a < 2; a++) for (let b = -2; b < 2; b++) if (mat[(y + b) * size + x + a] === HAT) px(x + a, y + b, W.brass[b < 0 ? 4 : a > 0 ? 2 : 3]); }
    if (hat === 'nurse') { const q = out(0.14, 0.06, 0.56), x = Math.round(q[0]), y = Math.round(q[1]); for (const [a, b] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) if (mat[(y + b) * size + x + a] === HAT) px(x + a, y + b, W.red[3]); }
    if (hat === 'hard' && look.lamp) { const q = out(0.52, 0, 0.36), x = Math.round(q[0]), y = Math.round(q[1]); for (let a = -2; a < 3; a++) for (let b = -2; b < 3; b++) if (a * a + b * b < 6) px(x + a, y + b, a * a + b * b < 3 ? W.cream[4] : W.grey[1]); }
    if (v.sweat > 0) sweat(v);
    if (v.rim) { const s = v.rim.side; for (let y = 1; y < size - 1; y++) for (let x = 1; x < size - 1; x++) { const i = y * size + x, m = mat[i]; if (!m || (m === NECK && y > mid + hh * 0.9)) continue; if (!mat[i + s] || (!mat[i - size] && s * (x - mid) > 0)) pic[i] = v.rim.color + 1; else if (!mat[i + 2 * s] && m !== HAIR && v.rim.color2 !== undefined) pic[i] = v.rim.color2 + 1; } }
    runs();
  }
  function runs() {
    R.length = 0; nNeck = 0; for (const second of [0, 1]) { for (let y = 0; y < size; y++) for (let x = 0; x < size;) { const i = y * size + x, c = pic[i], nk = mat[i] === NECK ? 0 : 1; if (!c || nk !== second) { x++; continue; } let n = 1; while (x + n < size && pic[i + n] === c && (mat[i + n] === NECK ? 0 : 1) === second) n++; R.push(x - mid, y - mid, n, c - 1); x += n; } if (!second) nNeck = R.length; }
  }
  function glass(/** @type {any} */ v) {
    const ahead = M[0] >= 0 ? 1 : -1, c = W.black[1];
    for (const s of [-1, 1]) {
      const k = seen(s); if (k < 0.2) continue; const q = out(eyeF + 0.05, s * eyeS, eyeU - 0.01), rx = Math.max(2, Math.round(hh * 0.125 * Math.pow(k, 0.8))), ry = Math.round(hh * 0.1), x = Math.round(q[0]), y = Math.round(q[1]);
      for (let a = -rx; a <= rx; a++) { px(x + a * 1, y - ry, c); if (Math.abs(a) < rx) px(x + a, y + ry, c); } for (let b = -ry; b <= ry; b++) { if (Math.abs(b) < ry || b < 0) { px(x - rx, y + b, c); px(x + rx, y + b, c); } }
      const g = v.light[0] > 0 ? 1 : -1; for (let b = -ry + 2; b < ry - 1; b++) { const xx = x + g * (Math.round(rx * 0.45) - Math.round((b + ry) * 0.5) + 1); if (Math.abs(xx - x) < rx && (b < 0)) px(xx, y + b, W.glass[4]); }
      if (s > 0) { const e = out(-0.02, 0.385, eyeU + 0.03); const n = Math.abs(Math.round(e[0]) - (x - ahead * rx)); for (let a = 1; a < n; a++) { const X = x - ahead * (rx + a), Y = Math.round(mix(y - ry * 0.4, e[1], a / n)); if (mat[Y * size + X]) px(X, Y, c); } }
    }
    const a = out(0.47, 0.03, eyeU + 0.015), b = out(0.47, -0.03, eyeU + 0.015); for (let x = Math.round(Math.min(a[0], b[0])); x <= Math.round(Math.max(a[0], b[0])); x++) px(x, Math.round(a[1]), c);
  }
  function headset() { const e = out(-0.04, 0.42, -0.04), t = out(-0.06, 0.05, 0.56), x = Math.round(e[0]), y = Math.round(e[1]), r = Math.round(hh * 0.1); for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) if (a * a + b * b <= r * r) px(x + a, y + b, a * a + b * b < r * r * 0.4 ? W.black[3] : a + b < 0 ? W.black[4] : W.black[1]);
    for (let k = 0; k <= 1; k += 0.5 / hh) { const X = Math.round(mix(e[0], t[0], k * k)), Y = Math.round(mix(e[1] - r, t[1], Math.sin(k * 1.57))); px(X, Y, W.black[3]); px(X + 1, Y, W.black[1]); }
    const m = out(0.42, 0.16, -0.33); for (let k = 0; k <= 1; k += 0.5 / hh) px(Math.round(mix(e[0], m[0], k)), Math.round(mix(e[1] + r * 0.6, m[1], Math.sin(k * 1.57))), W.black[3]); px(Math.round(m[0]), Math.round(m[1]), W.black[1]); px(Math.round(m[0]), Math.round(m[1]) + 1, W.black[1]); }
  /** beads that swell at the temple and the brow, and run down in jerks */
  const BEADS = [[0.2, 0.31, 0.2, 0.2, 0.29, -0.3, 0], [0.37, 0.12, 0.26, 0.37, 0.24, -0.02, 0.45], [0.09, 0.345, 0.05, 0.13, 0.24, -0.38, 0.72], [0.36, -0.1, 0.24, 0.33, -0.2, 0.05, 0.2]];
  function sweat(/** @type {any} */ v) {
    for (let k = 0; k < BEADS.length; k++) {
      if (k / BEADS.length >= v.sweat) break; const B = BEADS[k], u = (v.drop / 30 + B[6]) % 1, run = u < 0.4 ? 0 : Math.floor(((u - 0.4) / 0.6) * 7) / 7, q = out(mix(B[0], B[3], run), mix(B[1], B[4], run), mix(B[2], B[5], run)), x = Math.round(q[0]), y = Math.round(q[1]);
      if (u < 0.08 || !isSkin(x, y)) continue;
      if (run > 0) for (let n = 1; n < 2 + Math.round(run * 5); n++) if (isSkin(x, y - 1 - n)) shade(x, y - 1 - n, 1);
      px(x, y, DEW[1]); if (u > 0.2) { px(x, y - 1, DEW[2]); if (hh > 36) { if (isSkin(x + 1, y)) px(x + 1, y, DEW[0]); if (isSkin(x, y + 1)) px(x, y + 1, DEW[0]); } }
    }
    // a wet forehead catches the lamp
    for (const [f, s, u] of [[0.39, 0.06, 0.2], [0.33, 0.19, 0.17], [0.38, -0.05, 0.27], [0.49, 0.01, -0.1]]) { const q = out(f, s, u), x = Math.round(q[0]), y = Math.round(q[1]), i = y * size + x; if (mat[i] === SKIN && tone[i] > 3) { px(x, y, flesh[6]); if (mat[i + 1] === SKIN) px(x + 1, y, flesh[6]); } }
  }
  return {
    ramps: [flesh, ...FACE_RAMPS, hairRamp, W.grey, ...ramps.filter((/** @type {any} */ q) => q && typeof q !== 'number')],
    build, size,
    /** part 0: the neck, 1: the head @param {any} b @param {number} x @param {number} y @param {number} part */
    draw(b, x, y, part) { let was2 = -1; for (let k = part ? nNeck : 0; k < (part ? R.length : nNeck); k += 4) { const m = flat === undefined ? matFor(R[k + 3]) : 0; if (m !== was2) b.style({ mat: was2 = m }); b.rect(x + R[k], y + R[k + 1], R[k + 2], 1, R[k + 3]); } b.style({ mat: 0 }); },
    /** rows from the middle of the head up to its highest px */ top() { let y = 0; for (let k = nNeck; k < R.length; k += 4) if (R[k + 1] < y) y = R[k + 1]; return -y; },
    place: out, mid,
  };
}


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
/** of each part of a body: 0 what the portrait takes the place of, 2 arms and hands, which may pass before it, 1 the rest @param {Record<string, number>} ids @param {string[]} gear */
function partsOf(ids, gear) {
  const K = new Uint8Array(64).fill(1); K[0] = 9; const onHead = new Set(['head', 'face', 'hair', 'glasses', 'hat', 'hood', 'crown', 'visor', 'badge', 'shell', 'cap', 'toque', 'felt', 'knit', 'fold', 'bun', 'beard', 'wire', 'band2']);
  for (const [n, id] of Object.entries(ids)) if (onHead.has(n) || (n === 'cross' && gear.includes('fold')) || (n === 'band' && !gear.includes('pouch'))) K[id] = 0; else if (/^(arm|hand|glove)(Near|Far)$/.test(n)) K[id] = 2;
  return K;
}
/** how far under the hand a thing reaches, px at 62: what lies on the floor lies on its lower edge @type {Record<string, number>} */
const LOWS = { lantern: 11, case: 12, crate: 4, box: 2, shopping: 14, umbrella: 1, torch: 2, cup: 1, book: 2, folder: 3, clipboard: 2, radio: 3, photo: 1, tray: 2, canister: 3, smartphone: 1, newspaper: 6 };
/** what falls on its face, and is then seen from the side */
const FLAT = new Set(['clipboard', 'clipboardPen', 'folder', 'book', 'photo', 'newspaper', 'notes', 'phone', 'smartphone', 'radio']);
const flatRenderer = (/** @type {any} */ r, /** @type {number} */ floor) => { const Y = (/** @type {number} */ y) => floor - 1 + Math.round((y - floor) * 0.28), wrap = (/** @type {any} */ b) => { const w = { style: (/** @type {any} */ q) => wrap(b.style(q)), rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ c, /** @type {any} */ col) { b.rect(x, Y(y), a, Math.max(1, Y(y + c) - Y(y)), col); return w; }, line(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ t, /** @type {any} */ col) { b.line(x0, Y(y0), x1, Y(y1), 1, col); return w; } }; return w; }; return { batch: { style: (/** @type {any} */ q) => wrap(r.batch.style(q)) }, time: r.time, fx: r.fx, addLight: (/** @type {any} */ q) => r.addLight(q) }; };
/** a thing drawn for somebody of 62 px, in the hand of somebody of another size; those marked fine know their size themselves */
function drawThing(/** @type {any} */ T, /** @type {any} */ r, /** @type {any} */ h) {
  const s = h.k, N = s > 1.8 && h.skin ? BEFORE_LENS[h.what] : null; if (N) { N(r, h); return; } if (T.fine || Math.abs(s - 1) < 0.3) { T.draw(r, h); return; }
  const cx = h.x, cy = h.y, X = (/** @type {number} */ x) => Math.round(cx + (x - cx) * s), Y = (/** @type {number} */ y) => Math.round(cy + (y - cy) * s), back = (/** @type {number} */ v, /** @type {number} */ c) => c + (v - c) / s;
  const wrap = (/** @type {any} */ b) => { const w = { style: (/** @type {any} */ q) => wrap(b.style(q)), rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ c, /** @type {any} */ col) { const x0 = X(x), y0 = Y(y); b.rect(x0, y0, Math.max(1, X(x + a) - x0), Math.max(1, Y(y + c) - y0), col); return w; }, line(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ t, /** @type {any} */ col) { b.line(X(x0), Y(y0), X(x1), Y(y1), Math.max(1, Math.round(t * s)), col); return w; } }; return w; };
  T.draw({ batch: { style: (/** @type {any} */ q) => wrap(r.batch.style(q)) }, time: r.time, fx: r.fx, addLight: (/** @type {any} */ q) => r.addLight({ ...q, x: X(q.x), y: Y(q.y), radius: (q.radius ?? 60) * Math.max(1, s) }) },
    { ...h, k: 1, fx: back(h.fx, cx), fy: back(h.fy, cy), root: back(h.root, cx), ground: back(h.ground, cy), mouth: [back(h.mouth[0], cx), back(h.mouth[1], cy)], top: back(h.top ?? 0, cy) });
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
 * @param {{ role?: string, size?: number, seed?: number, row?: Record<string, any>, hold?: string | null, silhouette?: boolean | ArrayLike<number>, haze?: { color: number, k: number }, rim?: any, gait?: any, umbrella?: any, bag?: any, held?: boolean }} [o]
 *   rim: a lit edge, for shapes against the light: a colour or { color, from: [x, y] } · gait: { half, lift, swing, bow, bob } against the plain walk, 1 = plain (bow: radians more) · umbrella: its ramp
 *   held: a closeup keeps to its own ramps under any lamp; every colour of .ramps has then to be in the palette
 *   size: px a grown-up stands tall, 24 to 300; the role's own share of it follows · row: laid over the role's · silhouette: a dark shape with a hint of form (who passes near the
 *   lens, who stands far off against the light); four tones of your own dark to light · haze: how far its colours have gone to the colour of the distance, k 0..1
 */
export function createPerson(o = {}) {
  const role = roleOf(o.role ?? 'researcher'), seed = o.seed ?? 1, H = Math.max(14, Math.round((o.size ?? 62) * (role.k ?? 1)));
  const dye = dyeOf(o), dyed = (/** @type {any} */ c) => (dye ? Array.from(c, dye) : c), gear = role.gear ?? [];
  const parts = Object.fromEntries(gear.flatMap((/** @type {any} */ g) => Object.entries(g.parts).map(([k, v]) => [k, { .../** @type {any} */ (v), ramp: dyed(/** @type {any} */ (v).ramp) }])));
  const row0 = o.row ? { ...role.row, ...o.row, colors: { ...role.row.colors, ...o.row.colors } } : role.row;
  const row = dye ? { ...row0, colors: Object.fromEntries(Object.entries(row0.colors).map(([k, v]) => [k, dyed(v)])) } : row0;
  const look = (o.size ?? 62) >= 150 && o.silhouette !== true ? HEADS[ALIAS[o.role ?? 'researcher'] ?? o.role ?? 'researcher'] : null, rims = o.rim ? [{ color: o.rim.color ?? o.rim, light: Array.from(o.rim.from ?? [-0.8, -0.5]) }] : null;
  const make = (/** @type {any} */ more) => {
    /** @type {any} */ let B = null;
    const add = (/** @type {any} */ fig, /** @type {any} */ J, /** @type {string} */ layer) => { for (const g of gear) g.add(fig, fig.part, J, layer, H); };
    B = createBody({ built: onTwo(role.eyes === false ? { eyes: false } : {}), row, size: H, z: Z.ACTOR, ...(o.silhouette ? {} : { mat: matOf(null, false) }), ...(rims ? { edge: rims } : {}), ...(gear.length ? { parts, add } : {}), ...more });
    return B;
  };
  /** @type {any} */ const body = make({}), p = body.pose, d = body.dims, b = d.hipV / 0.487, LF = d.lf ?? d.la * 0.96, L = d.la + LF;
  const gait = { half: 1, lift: 1, swing: 1, bow: 0, bob: 1, ...(o.gait ?? {}) }, half0 = 0.23 * b * (role.pace ?? 1) * gait.half, LIFT0 = Math.max(2, 0.06 * b) * (role.slow ? 0.7 : 1) * gait.lift, CYCLE0 = (2 * half0) / 0.62;
  const role0 = `${o.role ?? 'researcher'}/${Object.values(o.row ?? {}).length ? JSON.stringify(o.row) : ''}`;
  /** the walk as it is now: longer, higher and with less time on the ground as it turns into a run */
  let half = half0, CYCLE = CYCLE0, LIFT = LIFT0, ON = 0.62;
  /** @type {any} */ let face = null, clothMat = /** @type {any} */ (null); const facePart = look ? partsOf(body.fig.part, Object.keys(parts)) : null;
  /** @type {any[]} */ const lying = [null, null];                       // a body whose light comes from above once it is laid down, for each side
  const head = new Float64Array(2), hand = [new Float64Array(2), new Float64Array(2)], foot = [new Float64Array(2), new Float64Array(2)];
  const fresh = () => ({ fresh: true, x: 0, y: 0, raw: 0, off: 0, ox: 0, run: 0, pace: 0, act: /** @type {any} */ (''), actT: 0, twos: -1, shake: 0, lost: /** @type {any} */ (null), fall: /** @type {any} */ (null), face: /** @type {any} */ ({ ...CALM }), gaze: [0, 0], dir: 1, yaw: 0, turn: 1, ph: 0, go: 0, still: 9, walk: false, hip: d.hipV, bow: 0, nod: 0, look: 0, lean: 0, age: 0,
    feet: [{ x: 0, y: 0, from: 0, s: -1, q0: 0.62, left: 0, y0: 0 }, { x: 0, y: 0, from: 0, s: -1, q0: 0.62, left: 0, y0: 0 }],
    arm: [[0, 0, 0, 0], [0, 0, 0, 0]], state: /** @type {any} */ ({ x: 0, groundY: 0, dir: 1, pose: 'stand', t: 0 }) });
  let S = fresh(); /** @type {any} */ const WORD = {};

  /** what the state asks for now, as plain numbers @param {any} st */
  const ask = (st) => {
    const t = st.t ?? 0, pose = st.pose === 'walk' || st.pose === 'run' ? 'stand' : st.pose ?? 'stand', A = STANCE[pose];
    if (!A) throw new Error(`people: no pose "${st.pose}" (have: ${POSES.join(', ')})`);
    const g = st.gesture ? (typeof st.gesture === 'string' ? { name: st.gesture } : st.gesture) : null;
    /** @type {any} */ let arms = A.arms ?? null, word = null;
    if (g) { const u = t - (g.t0 ?? S.actT); word = ACTS[g.name] ? actAt(g.name, u, WORD) : ARMS[g.name]; if (!word) throw new Error(`people: no gesture "${g.name}" (have: ${GESTURES.join(', ')})`); arms = { ...(arms ?? {}), ...word }; }
    else if (st.torch) arms = { ...(arms ?? {}), near: ARMS.torch.near };
    else if (pose === 'stand' && !S.walk && role.idle?.length && !role.still && !look && !THINGS[st.hold !== undefined ? st.hold : o.hold !== undefined ? o.hold : role.hold]?.arm) {       // now and then it does something with its hands
      const n = Math.floor((t + seed * 3.7) / 9.5), u = t + seed * 3.7 - n * 9.5, long = 2.2 + 1.6 * hash1(n, seed + 5);
      if (hash1(n, seed) < 0.62 && u > 2.4 && u < 2.4 + long) arms = ARMS[role.idle[Math.floor(hash1(n, seed + 9) * role.idle.length)]];
    }
    let held = st.hold !== undefined ? st.hold : g && ACTS[g.name]?.hold ? ACTS[g.name].hold : st.torch ? 'torch' : A.hold !== undefined ? A.hold : o.hold !== undefined ? o.hold : pose === 'point' || g?.name === 'point' ? null : role.hold;
    if (held && S.lost === held) held = null;
    // (what it carries asks for an arm of its own)
    const carry = held && THINGS[held]?.arm;
    if (carry && !(arms && arms.near) && pose !== 'climb' && pose !== 'row') arms = { ...(arms ?? {}), ...carry };
    const q = { t, pose, A, arms, held, word, rate: word?.rate ?? 7.5, back: word?.back ?? null, still: word?.still ?? 0, shake: word?.shake ?? 0, name: g?.name ?? '', hz: arms?.hz ?? 0.8, bow: (A.bow ?? 0) + (word?.bow ?? 0) + (role.bow ?? 0) + (pose === 'stand' ? 0.045 : 0), nod: (A.nod ?? 0) + (arms?.nod ?? 0), headYaw: arms?.headYaw ?? arms?.yaw ?? 0, hip: d.hipV, near: null, far: null, aim: null };
    if (A.hip) q.hip = A.hip * b; if (word?.drop) q.hip -= word.drop * b;
    if (A.seat) q.hip = st.seatY !== undefined ? (st.groundY ?? 0) - st.seatY : A.seat * H;
    if (pose === 'row') {                                                       // catch, pull, lift, and forward again
      const c = (t * 0.42 + seed * 0.13) % 1, pull = c < 0.45 ? smooth(c / 0.45) : 1 - smooth((c - 0.45) / 0.55), up = c > 0.45 ? Math.sin(((c - 0.45) / 0.55) * Math.PI) : 0;
      q.bow = 0.42 - 0.62 * pull; q.arms = { near: [0.9 - 0.5 * pull, 0, -0.34 - 0.16 * up + 0.08 * pull], far: [0.88 - 0.5 * pull, 0, -0.32 - 0.16 * up + 0.08 * pull] }; q.nod = -0.1;
    }
    const beat = Math.sin(t * TAU * q.hz + seed), w = q.arms?.wag;
    for (const k of /** @type {const} */ (['near', 'far'])) if (q.arms?.[k]) { const v = q.arms[k], s = w ? (k === 'near' ? beat : pose === 'drive' ? -beat : Math.cos(t * TAU * q.hz * 0.5 + seed)) : 0; q[k] = w ? [v[0] + w[0] * s, v[1] + w[1] * s, v[2] + w[2] * s] : v; }
    if (look && held === 'radio' && !g && q.near) q.near = [q.near[0] + 0.16, q.near[1], q.near[2] - 0.34];   // (spoken into, not held before the eyes)
    if (look && word) { const c = CLOSE[g.name]; if (c) { if (c[2]) { const a = q.near; q.near = q.far; q.far = a; } if (q.near) q.near = q.near.map((v, k) => v + c[0][k]); if (q.far) q.far = q.far.map((v, k) => v + c[1][k]); } if (word.bow > 0.15) q.bow -= (word.bow - 0.15) * 0.75; if (word.drop) q.hip += word.drop * b * (word.drop > 0.1 ? 0.72 : 0.3); }
    if (word?.tap) {                                                            // keys, notes: one hand, then the other, never quite in time
      const n = Math.floor(t * 12), a = hash1(n, seed + 17) > 0.45 ? 1 : 0, c = hash1(n, seed + 23) > 0.5 ? 1 : 0;
      if (q.near) q.near = [q.near[0] + 0.05 * (hash1(n >> 1, seed + 29) - 0.5) + (word.tap === 2 ? 0.07 * (n % 5 < 2 ? 1 : 0) : 0), q.near[1], q.near[2] + 0.06 * a]; if (q.far && word.tap === 1) q.far = [q.far[0] + 0.05 * (hash1(n >> 1, seed + 37) - 0.5), q.far[1], q.far[2] + 0.06 * c];
    }
    if (q.arms?.aim) {
      const at = g?.aim ?? st.aimAt ?? st.lookAt, sx = S.x, sy = S.y - (q.hip + (d.shV - d.hipV));
      const ax = at ? at[0] - sx : S.dir * 10, ay = at ? sy - at[1] : 1, n = Math.hypot(ax, ay) || 1;
      q.near = [(ax * S.dir) / n * 0.99, 0.02, (ay / n) * 0.99];
    }
    if (st.lookAt) {                                                            // the head follows, over the shoulder too
      const dx = (st.lookAt[0] - S.x) * S.dir, dy = S.y - 0.86 * H - st.lookAt[1];
      q.nod += clamp(-Math.atan2(dy, Math.max(12, Math.abs(dx))), -0.5, 0.5); if (dx < -6) q.headYaw = 1.9;
    }
    return q;
  };

  /** the place where foot i stands in this pose @param {any} q @param {number} i */
  const place = (q, i) => S.x + S.dir * q.A.feet[i] * b;

  function step(/** @type {number} */ dt, /** @type {any} */ st) {
    const raw = st.x ?? 0, y = st.groundY ?? 0, dir = (st.dir ?? 1) < 0 ? -1 : 1, dr = raw - S.raw;
    const cut = S.fresh || Math.abs(dr) > 24 || (st.pose !== 'climb' && Math.abs(y - S.y) > 24) || (st.shotIndex !== undefined && S.state.shotIndex !== undefined && st.shotIndex !== S.state.shotIndex && Math.abs(dr) > 4);
    if (cut) { const was = S.state; S = fresh(); S.x = raw; S.raw = raw; S.y = y; S.actT = st.t ?? 0; S.dir = dir; S.yaw = dir < 0 ? Math.PI : 0; S.turn = 1; S.state = was; }
    const first = S.fresh; S.fresh = false; S.state = { ...st };
    const now = !st.gesture ? '' : typeof st.gesture === 'string' ? st.gesture : st.gesture.name, t1 = st.t ?? 0; if (now !== S.act) { S.act = now; S.actT = t1; }
    if (st.hold !== undefined && S.lost && st.hold !== S.lost) S.lost = null;
    // thrown back by a fright it stands where it was thrown, and makes it good when it walks on
    const pre = ask(st); if (pre.back !== null) S.off += (-dir * pre.back * b * (look ? 0.3 : 1) - S.off) * (1 - Math.exp(-dt * pre.rate * 0.7)); else if (look && S.off) S.off *= Math.exp(-dt * 2); else if (Math.abs(dr) > 1e-5 && S.off) { const go = Math.min(Math.abs(S.off), Math.abs(dr) * 0.3); S.off -= Math.sign(S.off) * go; }
    const d0 = first ? 0 : raw + S.off - S.x; S.raw = raw; S.x = raw + S.off; S.y = y;
    if (dt > 0) S.pace += ((first ? 0 : Math.abs(dr) / dt) - S.pace) * (1 - Math.exp(-dt * 9));
    S.run += ((S.pace > (S.run > 0.5 ? 46 : 55) * (H / 62) ? 1 : 0) - S.run) * (1 - Math.exp(-dt * 8)); if (S.run < 0.01) S.run = 0;
    ON = 0.62 - 0.24 * S.run; half = half0 * (1 + 0.1 * S.run); CYCLE = (2 * half) / ON; LIFT = LIFT0 + S.run * (0.2 * b - LIFT0);
    // round: through the front, a few held views
    if (dir !== S.dir) { S.dir = dir; S.turn = 0; S.feet.reverse(); }
    if (S.turn < 1) S.turn = Math.min(1, S.turn + dt / 0.3);
    const way = S.dir < 0 ? Math.PI : 0, k4 = Math.round(smooth(S.turn) * 4) / 4; S.yaw = way ? Math.PI * k4 : Math.PI * (1 - k4);

    // ---- feet
    const q0 = ask(st), moves = Math.abs(dr) > 1e-5 && !first && st.pose !== 'climb' && q0.A.seat === undefined && q0.A.hip === undefined, [n, f] = S.feet;
    if (dt > 0) S.still = moves ? 0 : S.still + dt;
    const going = S.still < 0.05 && (moves || S.walk);
    if (going && !S.walk) { S.walk = true; S.ph = n.x * S.dir <= f.x * S.dir ? 0.8 : 0.3; for (const F of S.feet) F.q0 = ON; }      // the foot behind goes first
    if (going) {
      S.ph += (d0 * S.dir) / CYCLE;
      for (let i = 0; i < 2; i++) {
        const F = S.feet[i], q = S.ph + i * 0.5 - Math.floor(S.ph + i * 0.5), u = S.dir * (F.x - S.x);
        if (q >= ON) {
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
        if (F.s < 0 && Math.abs(to - F.x) > 1.3 && S.feet[1 - i].s < 0) { F.from = F.x; F.y0 = 0; F.s = 0; F.left = q0.rate > 10 ? 0.15 : role.slow ? 0.46 : 0.34; }   // not where it should stand: a step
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
    const q = ask(st), e = first ? 1 : 1 - Math.exp(-dt * q.rate), es = first ? 1 : 1 - Math.exp(-dt * q.rate * 0.8), t = q.t, quiet = role.still || q.still || S.act && q.rate > 20 ? 0 : 1;
    S.shake = q.shake; if (q.word?.let && !S.fall && !first) letGo(q, t);
    const slot = Math.floor((t + seed * 5.3) / 7.3), lean = (hash1(slot, seed + 31) - 0.5) * 0.05 * quiet, glance = hash1(slot, seed + 41) < 0.4 && (t + seed * 5.3) % 7.3 < 1.5 ? 0.75 * quiet : 0;
    S.hip += (q.hip - S.hip) * es; S.bow += (q.bow + (S.walk ? 0.02 + gait.bow + 0.2 * S.run : 0) - S.bow) * e; S.nod += (q.nod + (q.pose === 'stand' && !S.walk ? 0.05 * Math.sin(t * 0.63 + seed) * quiet : 0) - S.nod) * e;
    S.look += ((q.headYaw || (q.pose === 'stand' && !S.walk ? glance : 0)) - S.look) * e; S.lean += ((S.walk || q.pose !== 'stand' ? 0 : lean) - S.lean) * (first ? 1 : 1 - Math.exp(-dt * 2.2));
    for (let i = 0; i < 2; i++) {
      const A = S.arm[i]; let to = i ? q.far : q.near;
      if (S.run > 0.3 && !to) { const c = (i ? 1 : -1) * Math.cos(TAU * (S.ph + 0.06)); to = [0.14 + 0.4 * c, -0.02 - 0.1 * Math.max(0, c), -0.44 + 0.24 * Math.max(0, c) + 0.06 * Math.min(0, c)]; }  // bent arms, against the legs
      if (to) { const k = first || A[3] < 0.02 ? 1 : 1 - Math.exp(-dt * (S.run > 0.3 ? 26 : Math.max(11, q.rate * 1.15))); for (let c = 0; c < 3; c++) A[c] += (to[c] - A[c]) * k; }
      A[3] += ((to ? 1 : 0) - A[3]) * (first ? 1 : 1 - Math.exp(-dt * (to ? Math.max(6.5, q.rate) : 5.5))); if (A[3] < 0.012 && !to) A[3] = 0; if (A[3] > 0.985 && to) A[3] = 1;
    }
    if (look) express(q, st, dt, first);
    // feet that hold the ground are worked out at every tick; what only stands and acts is drawn on twos
    const two = Math.floor(t * 12 + 1e-6); if (first || S.walk || S.go > 0 || S.turn < 1 || S.feet[0].s >= 0 || S.feet[1].s >= 0 || st.pose === 'climb' || st.pose === 'row' || two !== S.twos) { S.twos = two; pose(q); }
  }
  /** the hand opens: what it held falls and lies there */
  function letGo(/** @type {any} */ q, /** @type {number} */ t) {
    const st = S.state, had = st.hold !== undefined ? st.hold : st.torch ? 'torch' : o.hold !== undefined ? o.hold : role.hold; if (!had || S.lost === had) return;
    const at2 = new Float64Array(2); pose(q); body.build(); body.hand(0, at2);                                      // (where the hand is, not where it was last drawn: a film may be entered anywhere)
    S.lost = had; S.fall = { what: had, t, x: at2[0], y: at2[1], at: S.x, dir: S.dir, st: { ...st } };
  }
  /** the face goes to what it should say; the lids, the look and the shiver have times of their own */
  function express(/** @type {any} */ q, /** @type {any} */ st, /** @type {number} */ dt, /** @type {boolean} */ first) {
    const t = q.t, ask2 = st.face ?? q.word?.face ?? EXPR[st.expr] ?? FACE_OF[q.name] ?? (q.pose === 'sleep' ? 'shut' : look.tired ? 'tired' : 'calm'), name = typeof ask2 === 'string' ? ask2 : ask2.name ?? 'calm', F0 = FACES[name];
    if (!F0) throw new Error(`people: no face "${name}" (have: ${Object.keys(FACES).join(', ')})`);
    const F = typeof ask2 === 'string' ? F0 : { ...F0, ...ask2 }, k = first ? 1 : 1 - Math.exp(-dt * (q.rate > 20 ? 40 : 9)), afraid = F.iris < 0.8;
    for (const n of FACE_KEYS) S.face[n] += (F[n] * (n === 'open' && look.tired && name === 'calm' ? 0.8 : 1) - S.face[n]) * (n === 'sweat' ? Math.min(1, dt * 0.8 + (first ? 1 : 0)) : k);
    // the eyes jump and hold; afraid they dart
    const beat = afraid ? 0.55 : 1.9, n = Math.floor((t + seed * 0.77) / beat), h = hash1(n, seed + 51), v = hash1(n, seed + 52), to = st.lookAt ? (afraid ? (h - 0.5) * 0.7 : h < 0.25 ? -0.3 : 0.15) : q.word?.gaze ? -0.9 : h < 0.45 ? 0.1 : h < 0.72 ? 0.8 : -0.8;
    S.gaze[0] = to; S.gaze[1] = v < 0.7 ? 0 : v < 0.9 ? -0.6 : 0.4;
  }

  /** the pose record of the body from S @param {any} q */
  function pose(q) {
    const t = q.t, rx = Math.round(S.x), dx = S.x - rx, quiet = role.still ? 0 : 1, down = Math.abs(S.hip - q.hip) < 0.8 && !q.word?.drop && S.feet[0].s < 0 && S.feet[1].s < 0;
    body.set('stand'); p.yaw = S.turn < 1 ? S.yaw : NaN; p.turn = S.dir;
    p.dx = S.turn < 1 ? 0 : dx; p.legs = S.go > 0.3 ? 'walk' : down && q.A.legs ? q.A.legs : 'free'; p.seat = S.hip;
    p.crouch = p.legs === 'free' || p.legs === 'walk' ? d.hipV - S.hip : 0; p.stride = S.ph - Math.floor(S.ph); p.swing = 0.42 * S.go * (role.slow ? 0.6 : 1) * gait.swing;
    // the body rises over the leg that carries it, and in a run from step to step
    const bob = (0.012 * gait.bob + 0.03 * S.run) * b * S.go * Math.cos(2 * TAU * (S.ph - 0.06)); if (p.legs === 'walk' || p.legs === 'free') p.crouch += (S.run > 0.3 || gait.bob > 1 ? 1 : 0) * (0.03 * S.run * b + bob);
    // who stands on feet far apart has lower hips: the legs are no longer than they are
    const far = Math.max(Math.abs(S.feet[0].x - S.x), Math.abs(S.feet[1].x - S.x)); if (p.legs === 'free') p.crouch += Math.max(0, S.hip - Math.sqrt(Math.max(1, (d.ll * 2 + 0.6) ** 2 - far * far)) - d.shoe);
    p.bow = S.bow; p.nod = S.nod + S.go * 0.03 * Math.sin(p.stride * TAU * 2); p.headYaw = S.look; p.lean = S.lean * (1 - S.go);
    if (look && S.turn >= 1) p.yaw = S.dir > 0 ? 0.5 : Math.PI - 0.5;                                     // in a closeup the shoulders open toward the lens
    p.breath = quiet * (q.still ? 0 : 1) * (1 - S.go) * (S.shake ? 1.6 : 1.25) * Math.sin(t * (role.slow ? 1.9 : 1.55) + seed * 1.3);
    const bl = (t + seed * 1.9) / 3.9, bn = Math.floor(bl); p.blink = (bl - bn) * 3.9 < 0.12 && hash1(bn, seed + 3) < 0.85 ? 1 : 0;
    if (S.shake && H > 40) p.lean += (Math.floor(t * 12) & 1 ? 0.5 : -0.5) * S.shake / H;                 // a shiver of one px, on twos
    if (H > 80) { const open = S.act === 'start' || S.act === 'drop' || S.act === 'handsUp' || S.act === 'stagger' || S.act === 'recoil' || S.act === 'freeze'; p.grip[0] = q.held ? 'hold' : open ? 'open' : 'rest'; p.grip[1] = open ? 'open' : 'rest'; }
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

  /** what lies on the floor after it was let go */
  function lying2(/** @type {any} */ r, /** @type {number} */ z, /** @type {number} */ k) {
    const f = S.fall, T = THINGS[f.what]; if (!T) return; const u = Math.max(0, (S.state.t ?? 0) - f.t), g = 373 * k, floor = -(LOWS[f.what] ?? 2) * k, v0 = -30 * k, hit = (-v0 + Math.sqrt(v0 * v0 + 2 * g * Math.max(0, floor - f.y))) / g, up = 0.28 * g * hit * 0.9, air = (2 * up) / g;
    const dy = u < hit ? f.y + v0 * u + 0.5 * g * u * u : u < hit + air ? floor - up * (u - hit) + 0.5 * g * (u - hit) ** 2 : floor, dx = f.x + f.dir * k * (10 * Math.min(u, hit) + 14 * clamp(u - hit, 0, air)), x = Math.round(f.at + S.ox + dx), y = Math.round(S.y + Math.min(floor, dy));
    const on = dye ? dyedRenderer(r, dye) : r; drawThing(T, u >= hit + air && FLAT.has(f.what) ? flatRenderer(on, Math.round(S.y)) : on, { x, y, fx: x + f.dir * 8 * k, fy: y, d: f.dir, z: z - 0.004, k, root: x, ground: Math.round(S.y), t: f.t + Math.min(u, hit + air), st: { ...f.st, aimAt: undefined }, seed, pose: 'stand', go: 0, act: '', u: 0, mouth: [x, y - 40], lost: true, o });
  }
  /** the body without its head, the head of the portrait, then the hands before it */
  function portrait(/** @type {any} */ r, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {string | undefined} */ name) {
    const fig = body.fig, G = fig.G, part = G.part, tone = G.tone, col = fig.colors, bb = G.bb, K = /** @type {Uint8Array} */ (facePart), st = S.state, t = st.t ?? 0, two = Math.floor(t * 12 + 1e-6);
    const none = { style() { return none; }, rect() { return none; } }; body.draw(/** @type {any} */ ({ batch: none, time: r.time ?? 0, fx: r.fx }), x, y, z, name);
    // the far flap of an open coat comes forward a hand's breadth and is cloth on its outside: as the body has it, its dark inside stands out like a cape
    const lin = fig.part.lining, flap = Math.max(3, Math.round(0.03 * H));
    if (lin !== undefined) { const cloth = row.colors[row.drape?.ramp], coat2 = cloth ? [col.indexOf(cloth[1]), col.indexOf(cloth[2])] : null, s2 = fig.turn < 0 ? -1 : 1; if (coat2 && coat2[0] > 0 && coat2[1] > 0) for (let j = bb[1]; j <= bb[3]; j++) {
      let edge = -1; for (let i = s2 > 0 ? bb[2] : bb[0]; i >= bb[0] && i <= bb[2]; i -= s2) { const q = part[j * G.w + i]; if (q && q !== lin && K[q] === 1) { edge = i; break; } }
      if (edge < 0) continue; let n = 0; for (let i = edge + s2; i >= bb[0] && i <= bb[2] && part[j * G.w + i] === lin; i += s2) { const a = j * G.w + i; n++; if (n > flap) { part[a] = 0; tone[a] = 0; } else tone[a] = coat2[n === flap || part[a + s2] !== lin ? 1 : 0]; }
      }
      if (coat2 && coat2[0] > 0) for (let j = bb[1]; j <= bb[3]; j++) for (let i = bb[0], a = j * G.w + i; i <= bb[2]; i++, a++) if (part[a] === lin && tone[a] !== coat2[1]) tone[a] = coat2[0]; }
    const cm = dye ? null : clothMat ??= matsOf([...Object.values(row.colors), ...gear.flatMap((/** @type {any} */ g) => Object.values(g.parts).map((/** @type {any} */ q) => q.ramp))], Boolean(o.held));
    // the hands have the tone of the face: the body shades them a step deeper
    if (!dye && !o.silhouette) { const S5 = row.colors.skin, up = new Map(); for (let i = 1; i < S5.length - 1; i++) { const a = col.indexOf(S5[i]), c = col.indexOf(S5[i + 1]); if (a > 0 && c > 0) up.set(a, c); }
      const H2 = [fig.part.handNear, fig.part.handFar, fig.part.handMid]; for (let j = bb[1]; j <= bb[3]; j++) for (let i = bb[0], a = j * G.w + i; i <= bb[2]; i++, a++) if (part[a] && H2.includes(part[a])) tone[a] = up.get(tone[a]) ?? tone[a]; }
    const limbs = (/** @type {number} */ pass) => {
      const bt = r.batch.style({ z: pass === 1 ? z : z - 0.006, occ: 0, emis: 0 }); let was2 = 0, m = 0;
      for (let j = bb[1]; j <= bb[3]; j++) for (let i = bb[0]; i <= bb[2];) { const a = j * G.w + i, c = tone[a]; if (K[part[a]] !== pass) { i++; continue; } let n = 1; while (i + n <= bb[2] && tone[a + n] === c && K[part[a + n]] === pass) n++; if (cm && (m = cm(col[c])) !== was2) bt.style({ mat: was2 = m }); bt.rect(x + i - G.ox, y + j - G.oy, n, 1, col[c]); i += n; }
      if (was2) bt.style({ mat: 0 });
    };
    body.joint('head')(0, head); const hh = Math.round(0.1 + H * (row0.head ?? 0.175) * 1.06); face ??= createPortrait({ ...role, row }, look, hh, seed, role0, o.silhouette ? o.silhouette[1] ?? o.silhouette[0] : undefined, Boolean(o.held));
    const F = { ...S.face }, L = st.light ?? o.light ?? null, hx = head[0], hy = head[1], way = S.dir;
    // blinks: shut for one drawing, half open for the next
    const every = F.iris < 0.8 ? 5.2 : 3.4, bl = (t + seed * 1.9) / every, bn = Math.floor(bl), bu = Math.floor((bl - bn) * every * 12); if (S.face.open > 0.2 && hash1(bn, seed + 3) < 0.9 && bu < 2) F.open = bu ? F.open * 0.5 : 0;
    F.gx = S.gaze[0]; F.gy = S.gaze[1]; for (const n of FACE_KEYS) F[n] = Math.round(F[n] * 20) / 20;
    let light = [way * 0.62, -0.55, 0.55], key = 1, amb = 0.22;
    if (L) { const a = Array.isArray(L) ? L : [L.x, L.y], dx = a[0] - hx, dy = a[1] - hy, n = Math.hypot(dx, dy) || 1, q = 8; light = [Math.round((dx / n) * q) / q, Math.round((dy / n) * q) / q, 0.45]; key = L.k ?? 1; amb = L.ambient ?? 0.2; }
    const turn = S.turn < 1 ? (1 - smooth(S.turn)) * 1.5 : 0, yaw = Math.round((0.86 + turn + S.look * 0.66) * 14) / 14, rim = st.rim ?? null, jig = F.shake > 0.4 && (two & 1) ? 1 : 0;
    face.build({ yaw, nod: Math.round((S.nod * 0.8 + S.bow * 0.5) * 16) / 16, tilt: Math.round((S.lean * 2 + (S.act === 'start' || S.act === 'freeze' ? 0 : 0.05 * Math.sin(Math.floor(t / 2.7) * 2.1 + seed))) * 16) / 16, dir: way, trunk: S.turn < 1 ? (way > 0 ? S.yaw : Math.PI - S.yaw) : 0.5, face: F, light, key, ambient: amb, rim: rim === null ? null : { color: rim.color ?? rim, side: light[0] > 0 ? -1 : 1 }, sweat: F.sweat, drop: Math.floor(t * 8) });
    const X = Math.round(hx) + jig, Y = Math.round(hy) - Math.round(hh * (['hood', 'veil'].includes(look.hat) ? 0 : look.collar === 'turned' ? 0.04 : look.child ? 0.05 : look.soft ? 0.11 : 0.07)); r.batch.style({ z: z + 0.002, occ: 0, emis: 0 }); face.draw(r.batch, X, Y, 0);
    limbs(1);
    r.batch.style({ z: z - 0.003, occ: 0, emis: 0 }); face.draw(r.batch, X, Y, 1); limbs(2);
    head[0] = X; head[1] = Y;
  }

  const api = {
    role, body, size: H, half, cycle: CYCLE,
    /** every colour it is painted in, for the palette */ ramps: [...roleRamps(o.role ?? 'researcher', !!look), ...(look ? [...createPortrait({ ...role, row }, look, 30, seed, role0).ramps, ...Object.values(row.colors), ...gear.flatMap((/** @type {any} */ g) => Object.values(g.parts).map((/** @type {any} */ q) => q.ramp))] : []), ...(o.umbrella ? [o.umbrella] : []), ...(rims ? [[rims[0].color]] : []), ...(o.row?.colors ? Object.values(o.row.colors) : [])].map((c) => dyed(c)),
    /** @param {number} x @param {number} y */ reset(x, y) { S = fresh(); S.x = x; S.y = y; if (body.drape) body.drape.still(); return api; },
    /** @param {number} dt @param {any} state */ update(dt, state) { step(dt, state); return api; },
    /** ox, oy: px the picture stands off its place, for a lane with a parallax of its own @param {any} r @param {{ z?: number, name?: string, ox?: number, oy?: number }} [q] */
    draw(r, q = {}) {
      const st = S.state, z = q.z ?? st.z ?? Z.ACTOR;
      if (q.ox || q.oy) { const x0 = S.x, y0 = S.y; S.x = Math.round(x0) + Math.round(q.ox ?? 0); S.y = Math.round(y0) + Math.round(q.oy ?? 0); S.ox = Math.round(q.ox ?? 0); try { api.draw(r, { z, name: q.name }); } finally { S.x = x0; S.y = y0; S.ox = 0; } return api; }
      if (laid()) { lay(r, z); return api; }
      const x = Math.round(S.x), y = Math.round(S.y); if (rims) { const e = /** @type {any} */ (rims[0]); if (!o.rim) e.light[0] = -0.9 * S.dir; }
      body.build(); if (look) portrait(r, x, y, z, q.name); else body.draw(r, x, y, z, q.name);
      for (let i = 0; i < 2; i++) { body.hand(i, hand[i]); hand[i][0] += x; hand[i][1] += y; body.foot(i, foot[i]); foot[i][0] += x; foot[i][1] += y; }
      body.joint('head')(0, head);
      const k = H / 62; if (o.bag && S.turn >= 1) THINGS[o.bag].draw(dye ? dyedRenderer(r, dye) : r, { x, y: y - Math.round(0.5 * H), fx: x, fy: y, d: S.dir, z, k, root: x, ground: y, t: st.t ?? 0, st, seed, pose: 'stand', go: S.go, o });
      if (S.fall) lying2(r, z, k);
      const a = ask(st); if (a.held && S.turn >= 1) { const T = THINGS[a.held]; if (!T) throw new Error(`people: nothing called "${a.held}" to hold (have: ${Object.keys(THINGS).join(', ')})`); drawThing(T, dye ? dyedRenderer(r, dye) : r, { what: a.held, skin: look ? row.colors.skin : null, x: hand[0][0], y: hand[0][1], fx: hand[1][0], fy: hand[1][1], d: S.dir, z: look ? z - 0.008 : z, k, root: x, ground: y, t: a.t, st, seed, pose: a.pose, go: S.go, act: S.act, u: a.t - S.actT, mouth: [head[0] + S.dir * 0.075 * H, head[1] + 0.035 * H], top: head[1] - 0.1 * H, o }); }
      for (const g of gear) if (g.lamp && !st.dark && !dye) { const at3 = look && face ? face.place(0.52, 0, 0.36) : null, lx = Math.round(at3 ? head[0] + at3[0] - face.mid : head[0] + S.dir * 7 * k), ly = Math.round(at3 ? head[1] + at3[1] - face.mid : head[1] - 4 * k); if (at3) r.batch.style({ z: z - 0.006, occ: 0, emis: 210 }).rect(lx - 1, ly - 1, 3, 3, W.cream[4]); else r.batch.style({ z: z - 0.006, occ: 0, emis: 200 }).rect(lx - 1, ly, 2, 2, W.cream[4]); r.addLight({ name: `cap_lamp_${seed}`, x: lx + S.dir * 2, y: ly + 1, color: LIGHT_COLORS.head, intensity: 1.5, radius: 170, kind: 'spot', dir: S.dir > 0 ? 0.1 + p.nod * 0.6 : Math.PI - 0.1 - p.nod * 0.6, angle: 24, edge: 12, width: 3, scatter: 0.5, front: 8 }); }
      return api;
    },
    /** @param {string} name @returns {{ x: number, y: number, a: number }} */
    joint(name) {
      if (name === 'hand' || name === 'handNear') return { x: hand[0][0], y: hand[0][1], a: S.dir > 0 ? 0 : Math.PI };
      if (name === 'handFar') return { x: hand[1][0], y: hand[1][1], a: S.dir > 0 ? 0 : Math.PI };
      if (name === 'foot' || name === 'footNear') return { x: foot[0][0], y: foot[0][1], a: 0 };
      if (name === 'footFar') return { x: foot[1][0], y: foot[1][1], a: 0 };
      if (name === 'emote') { const b2 = laid() ? null : body.bounds(Math.round(S.x), Math.round(S.y)), y = b2 ? Math.max(b2[1], head[1] - Math.round(0.24 * H)) : head[1] - 8, top = look && face ? head[1] - face.top() : y; return { x: Math.round(head[0]), y: Math.round(Math.min(y, top)) - Math.max(2, Math.round(0.05 * H)), a: 0 }; }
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
/** THINGS BEFORE THE LENS: what a closeup shows of them, in its own px: an edge, a wear, the fingers that hold it. The others are drawn larger. @type {Record<string, (r: any, h: any) => void>} */
const BEFORE_LENS = {};
/** n fingers round an edge, from above: x the knuckles, w how far they reach over the thing (toward d) */
const fingers = (/** @type {any} */ b, /** @type {any} */ h, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, n = 4, t = 3) => {
  const S = h.skin; for (let i = 0; i < n; i++) { const l = w - (i === n - 1 ? 2 : i === 0 ? 1 : 0), Y = y + i * t; for (let k = 0; k < l; k++) { const X = x + h.d * k, c = k === l - 1 ? S[2] : k === (l >> 1) ? S[2] : S[3]; b.rect(X, Y, 1, t - 1, c); } b.rect(h.d > 0 ? x : x - l + 1, Y + t - 1, l, 1, S[1]).rect(x + h.d * (l - 2), Y, 1, 1, S[4]); }
};
Object.assign(BEFORE_LENS, {
  // an enamel mug: a dark mouth with what is in it, a chip at the rim, its ear toward whoever looks, a thread of steam
  cup(r, h) {
    const z = h.z - 0.004, b = r.batch.style({ z, occ: 0, emis: 0 }), x = Math.round(h.x - h.d * 1), y = Math.round(h.y - 11), w = 13, t = 15, C = W.cream, X = (/** @type {number} */ i, n = 1) => h.d > 0 ? x + i : x - i - n + 1;
    for (let i = 0; i < w; i++) { const c = C[i < 2 ? 2 : i < 7 ? 4 : i < 10 ? 3 : i < 12 ? 2 : 1], cut = i === 0 || i === w - 1 ? 1 : 0; b.rect(X(i), y + cut, 1, t - 2 * cut, c); }
    b.rect(X(1, w - 2), y - 1, w - 2, 1, C[4]).rect(X(1, w - 2), y, w - 2, 1, W.brown[0]).rect(X(3, w - 6), y + 1, w - 6, 1, W.brown[2]).rect(X(0, w), y + 2, w, 1, W.navy[2]).rect(X(9), y + 2, 1, 2, W.black[2]).rect(X(5, 2), y + t - 3, 2, 1, C[2]);
    fingers(b, h, X(-3), y + 4, 9); b.rect(X(w, 3), y + 4, 3, 2, C[2]).rect(X(w + 2, 2), y + 5, 2, 6, C[1]).rect(X(w, 3), y + 10, 3, 2, C[1]);
    if (h.act !== 'drink' || Math.hypot(h.mouth[0] - h.x, h.mouth[1] - h.y) > 9 * h.k) { const s = r.batch.style({ z: z + 0.001, occ: 0, emis: 20 }); for (let i = 1; i < 11; i++) { const q = Math.floor(h.t * 8); if ((i + q) % 7 === 0) continue; s.rect(X(6) + Math.round(Math.sin(i * 0.7 - q * 0.45) * (0.4 + i * 0.22)), y - 2 - i * 2, 1, 2, W.ash[i < 5 ? 3 : 2]); } }
  },
  // a board with a brass clip, a form filled in by hand, one corner lifted; the thumb lies on the paper
  clipboard(r, h) { board(r, h, Math.round(h.x - h.d * 4), Math.round(h.y - 20), h.x, h.y); },
  clipboardPen(r, h) { const x = Math.round(h.fx - h.d * 8), y = Math.round(h.fy - 15); board(r, h, x, y, h.fx, h.fy); const b = r.batch.style({ z: h.z - 0.006, occ: 0, emis: 0 }); bar(b, h.x + h.d * 2, h.y - 7, h.x + h.d * 6, h.y + 4, 2, W.slate[1]); b.rect(Math.round(h.x + h.d * 6), Math.round(h.y + 4), 1, 2, W.grey[3]); },
  folder(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), X = frame(h, Math.round(h.x - h.d * 9), 25), y = Math.round(h.y - 21), K2 = W.khaki; b.rect(X(3, 9), y - 3, 9, 3, K2[3]).rect(X(0, 25), y, 25, 30, K2[2]).rect(X(1, 23), y - 1, 23, 1, W.cream[4]).rect(X(0, 25), y, 25, 1, K2[4]).rect(X(24), y, 1, 30, K2[1]).rect(X(0, 25), y + 29, 25, 1, K2[1]).rect(X(5, 13), y + 7, 13, 6, W.cream[3]).rect(X(6, 9), y + 9, 9, 1, W.slate[2]).rect(X(6, 6), y + 11, 6, 1, W.slate[3]).rect(X(18, 4), y + 20, 4, 4, K2[1]).rect(X(19, 2), y + 21, 2, 2, K2[2]); fingers(b, h, X(-2), y + 16, 9); },
  book(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), X = frame(h, Math.round(h.x - h.d * 4), 19), y = Math.round(h.y - 15); b.rect(X(0, 18), y, 18, 24, W.rust[1]).rect(X(18, 2), y + 1, 2, 22, W.cream[3]).rect(X(18, 2), y + 11, 2, 1, W.cream[1]).rect(X(0, 3), y, 3, 24, W.rust[0]).rect(X(3, 15), y, 15, 1, W.rust[3]).rect(X(6, 8), y + 5, 8, 2, W.brass[3]).rect(X(7, 6), y + 9, 6, 1, W.brass[2]).rect(X(16, 2), y + 22, 2, 2, W.rust[2]).rect(X(14), y + 24, 1, 5, W.red[2]); fingers(b, h, X(-2), y + 11, 8); },
  // a print with a white border: somebody in front of a house, and a crease across a corner
  photo(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), X = frame(h, Math.round(h.x - h.d * 4), 21), y = Math.round(h.y - 23), G = W.grey; b.rect(X(0, 21), y, 21, 26, W.cream[4]).rect(X(20), y, 1, 26, W.cream[2]).rect(X(2, 17), y + 2, 17, 17, G[3]).rect(X(2, 17), y + 13, 17, 6, G[1]).rect(X(11, 8), y + 7, 8, 7, G[2]).rect(X(12, 6), y + 5, 6, 2, G[1]).rect(X(14, 2), y + 10, 2, 4, G[0]).rect(X(6, 3), y + 7, 3, 3, W.cream[2]).rect(X(5, 5), y + 10, 5, 8, G[0]); for (let i = 0; i < 6; i++) b.rect(X(20 - i), y + 5 - i, 1, 1, W.cream[2]); fingers(b, h, X(-3), y + 15, 7, 3); },
  phone(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), K2 = W.black, x = Math.round(h.x), y = Math.round(h.y); bar(b, x - h.d * 1, y - 13, x + h.d * 7, y + 9, 5, K2[1]); bar(b, x - h.d * 2, y - 12, x + h.d * 5, y + 8, 1, K2[3]); b.rect(h.d > 0 ? x - 5 : x, y - 17, 6, 6, K2[2]).rect(h.d > 0 ? x - 5 : x, y - 17, 6, 1, K2[3]).rect(h.d > 0 ? x + 5 : x - 10, y + 8, 6, 5, K2[2]); for (let i = 0; i < 9; i++) b.rect(x + h.d * (8 + (i & 1)), y + 13 + i * 2, 2, 1, K2[i & 1 ? 1 : 3]); fingers(b, h, x - h.d * 3, y - 6, 8); },
  radio(r, h) { const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), K2 = W.black, X = frame(h, Math.round(h.x - h.d * 3), 10), y = Math.round(h.y - 15); b.rect(X(1, 2), y - 15, 2, 15, K2[2]).rect(X(1), y - 15, 1, 15, K2[3]).rect(X(6, 3), y - 2, 3, 2, K2[3]).rect(X(0, 10), y, 10, 25, K2[2]).rect(X(0), y, 1, 25, K2[3]).rect(X(0, 10), y, 10, 1, K2[3]).rect(X(9), y + 1, 1, 24, K2[0]); for (let i = 0; i < 4; i++) b.rect(X(2, 6), y + 3 + i * 2, 6, 1, K2[0]); r.batch.style({ z: h.z - 0.006, occ: 0, emis: Math.sin(h.t * 3) > 0.2 ? 170 : 0 }).rect(X(8), y + 1, 1, 1, W.red[4]); fingers(r.batch.style({ z: h.z - 0.005, occ: 0, emis: 0 }), h, X(-2), y + 12, 7); },
});
/** column i of a thing w wide that begins at x, on the side the hand points to; n px from there on */
function frame(/** @type {any} */ h, /** @type {number} */ x, /** @type {number} */ w) { return (/** @type {number} */ i, n = 1) => h.d > 0 ? x + i : x - i - n + 1; }
function board(/** @type {any} */ r, /** @type {any} */ h, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ gx, /** @type {number} */ gy) {
  const b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), X = frame(h, x, 23); b.rect(X(0, 23), y, 23, 30, W.brown[2]).rect(X(0, 23), y, 23, 1, W.brown[4]).rect(X(22), y, 1, 30, W.brown[1]).rect(X(0, 23), y + 29, 23, 1, W.brown[0]).rect(X(2, 19), y + 3, 19, 25, W.cream[4]).rect(X(20), y + 4, 1, 24, W.cream[2]).rect(X(7, 9), y - 1, 9, 4, W.brass[2]).rect(X(7, 9), y - 1, 9, 1, W.brass[4]).rect(X(10, 3), y - 3, 3, 2, W.brass[1]);
  for (let i = 0; i < 8; i++) { const l = 5 + ((i * 7 + 3) % 9); b.rect(X(4, l), y + 6 + i * 2 + (i > 3 ? 2 : 0), l, 1, i === 0 ? W.slate[1] : W.slate[3]); if (i % 3 === 1) b.rect(X(l + 5, 2), y + 6 + i * 2 + (i > 3 ? 2 : 0), 2, 1, W.slate[2]); }
  b.rect(X(17, 4), y + 24, 4, 4, W.cream[2]).rect(X(19, 2), y + 26, 2, 2, W.brown[1]).rect(X(5, 9), y + 25, 9, 1, W.red[2]); fingers(b, h, X(-3), y + 15, 7);
}
/** an umbrella, seen from the side: a dome of cloth between ribs, its rim hanging in bows, held over the one who carries it. o.umbrella: its ramp (black) */
const DOME = W.black;
Object.assign(THINGS, {
  umbrella: { fine: true, arm: { near: [0.4, -0.08, -0.16] }, draw(r, h) {
    const c = h.o?.umbrella ?? DOME, k = h.k, R = Math.round((h.o?.wide ?? 23) * k), high = Math.round(12 * k), sway = Math.round(Math.sin(h.t * 1.3 + h.seed) * 0.6 * k), ahead = Math.round(3 * k * h.d) + sway, cx = h.root + ahead, top = Math.round((h.top || h.y - 30 * k) - 17 * k);
    if (h.lost) { const b0 = r.batch.style({ z: h.z, occ: 0, emis: 0 }); for (let i = 0; i < high; i++) { const w = Math.round(R * Math.sqrt(1 - (1 - (i + 1) / high) ** 2)); b0.rect(h.x - w, h.y + 1 - high + i, w * 2, 1, c[i < 2 ? 3 : i < high * 0.6 ? 2 : 1]); } bar(b0, h.x + h.d * R * 0.5, h.y - high + 2, h.x + h.d * R * 1.1, h.y, Math.max(1, Math.round(k)), W.brown[3]); return; }
    const back = r.batch.style({ z: h.z + 0.003, occ: 0, emis: 0 }), y0 = top + high; for (let x = -R + 2; x < R - 1; x++) { const q = Math.round(Math.sqrt(1 - (x / R) ** 2) * 2.4 * k); back.rect(cx + x, y0 - 1, 1, 1 + q, c[0]); }   // its dark inside
    const b = r.batch.style({ z: h.z - 0.005, occ: 0, emis: 0 }); bar(b, h.x, h.y + 3 * k, cx, top + 2, Math.max(1, Math.round(k)), W.grey[2]); bar(b, h.x, h.y + 2 * k, h.x, h.y + 5 * k, Math.max(1, Math.round(1.5 * k)), W.brown[3]);
    b.rect(cx, top - Math.max(2, Math.round(3 * k)), Math.max(1, Math.round(k)), Math.max(2, Math.round(3 * k)), c[1]);
    for (let x = -R; x <= R; x++) {
      const u = x / R, dome = Math.sqrt(Math.max(0, 1 - u * u)), yt = Math.round(y0 - high * Math.pow(dome, 0.9)), s = (Math.asin(clamp(u, -1, 1)) / Math.PI + 0.5) * 5, f = s - Math.floor(s), bow = Math.round(2.2 * k * Math.sin(Math.PI * f)), yb = y0 + Math.round(1.5 * k) - bow, rib = f < 0.14 / Math.max(0.5, k * 0.8) || f > 0.97;
      const lit = clamp(Math.round(2.2 - u * h.d * -0.9 + (f < 0.45 ? 0.3 : -0.3)), 1, 3); if (yb <= yt) { b.rect(cx + x, yt, 1, 1, c[1]); continue; }
      b.rect(cx + x, yt, 1, yb - yt, c[rib ? Math.max(0, lit - 1) : lit]); b.rect(cx + x, yt, 1, 1, c[Math.min(c.length - 1, lit + 1)]); if (yb - yt > 3) b.rect(cx + x, yb - 1, 1, 1, c[Math.max(0, lit - 1)]);
    }
    if (h.st.rain ?? h.o?.rain) for (let i = 0; i < 4; i++) { const u = (h.t * 1.7 + i * 0.37 + h.seed * 0.13) % 1, x = cx + Math.round(R * (i < 2 ? -1 : 1) * (i & 1 ? 0.97 : 0.6)), y = y0 + Math.round((2 + u * u * 46) * k); if (u > 0.3 || i & 1) b.rect(x, y, 1, u > 0.4 ? 2 : 1, W.glass[4]); }
  } },
  cigarette: { fine: true, arm: { near: [0.4, 0, -0.44] }, draw(r, h) {
    const k = h.k, u = h.act === 'smoke' ? h.u : 99, loop = u < 1.9 ? u : 1.9 + ((u - 1.9) % 8.3), z = h.z - 0.004, L = Math.max(2, Math.round(3 * k)), n = Math.hypot(h.mouth[0] - h.x, h.mouth[1] - h.y), near = n < 9 * k, b = r.batch.style({ z, occ: 0, emis: 0 }), x = Math.round(h.x + h.d), y = Math.round(h.y - k);
    if (k > 2) { const q = Math.round(k * 0.5); b.rect(h.d > 0 ? x : x - L, y - 2, L, q, W.cream[4]).rect(h.d > 0 ? x : x - 1, y - 2, 2, q, W.straw[2]); } else b.rect(h.d > 0 ? x : x - L + 1, y - 1, L, 1, W.cream[4]);
    const draws = (loop > 6.6 && loop < 7.5) || (loop > 1.1 && loop < 1.8), ex = x + h.d * L, glow = draws ? 220 : 90; if (u > 1 || u === 99) r.batch.style({ z: z - 0.002, occ: 0, emis: glow }).rect(h.d > 0 ? ex : ex + 1, y - (k > 2 ? 2 : 1), Math.max(1, Math.round(k * 0.5)), Math.max(1, Math.round(k * 0.5)), draws ? W.oilskin[4] : W.red[3]);
    if (u > 0.35 && u < 1.25) { const f = Math.floor(h.t * 12) % 3, fx = Math.round(h.fx + h.d * k), fy = Math.round(h.fy - 3 * k); b.rect(fx - 1, fy + 1, 2, Math.round(3 * k), W.brass[2]); r.batch.style({ z: z - 0.003, occ: 0, emis: 220 }).rect(fx - 1, fy - 1 - (f === 1 ? 1 : 0), 2, 2 + (f === 1 ? 1 : 0), W.oilskin[4]).rect(fx, fy, 1, 1, W.cream[4]);
      r.addLight({ name: `lighter_${h.seed}`, x: fx, y: fy, color: LIGHT_COLORS.lamp, intensity: 0.8 + 0.12 * f, radius: 46 * k, kind: 'point', scatter: 0.3 }); }
    else if (draws && near) r.addLight({ name: `ember_${h.seed}`, x: ex, y, color: LIGHT_COLORS.lamp, intensity: 0.35, radius: 22 * k, kind: 'point', scatter: 0 });
    // what is breathed out: three soft lumps that widen, slow down and rise; then the thread from the tip
    const out = loop - 7.7 > 0 ? loop - 7.7 : u > 1.9 && loop >= 1.9 && loop < 3 ? loop + 0.6 : -1, s = r.batch.style({ z: z + 0.001, occ: 0, emis: 20 });
    if (out > 0 && out < 2.7 && !h.o?.silhouette) {                                       // (a cone that leaves the lips fast, stands, curls up and comes apart: a smoke one sees through, so every second px, then every fourth)
      const N = k > 2 ? 26 : 18, put = (/** @type {number} */ X, /** @type {number} */ Y, /** @type {number} */ c, /** @type {number} */ thin) => { if (thin === 0 || (thin === 1 ? ((X + Y) & 1) === 0 : (X & 1) === 0 && ((Y + (X >> 1)) & 1) === 0)) s.rect(X, Y, 1, 1, c); };
      for (let i = 0; i < N; i++) {
        const a = Math.floor((out - (i / N) * 0.7) * 12) / 12; if (a <= 0 || a > 1.3 + 0.5 * hash1(i, h.seed + 7)) continue; const g = hash1(i, h.seed + 5) - 0.5, e = hash1(i, h.seed + 6), way = (1 - Math.exp(-a * 2.4)) * (9 + 7 * e), wide = g * (0.8 + way * 0.62), up = a * a * (1.1 + 1.6 * e) + Math.sin(a * 2.6 + i) * 0.5 * a;
        const X = Math.round(h.mouth[0] + h.d * (k > 2 ? way - 2.2 : 1 + way) * k), Y = Math.round(h.mouth[1] + (wide * 0.8 - up) * k), R = k > 2 ? Math.round(1.2 + a * (2.4 + 2 * e)) : a > 0.2 && e > 0.25 ? 1 : 0, thin = a < (k > 2 ? 0.25 : 0.6) ? 0 : a < 1.2 || k < 2 ? 1 : 2, c = W.ash[a < 0.4 ? 3 : a < 1.2 ? 2 : 1];
        for (let v = -R; v <= R; v++) for (let q = -R; q <= R; q++) if (q * q + v * v <= R * R + 0.5) put(X + q, Y + Math.round(v * 0.75), v < 0 && a < 1 && R > 1 ? W.ash[3] : c, thin);
      }
    }
    else if (!near && u > 1.9) for (let i = 1; i < 7; i++) { const X = ex + Math.round(Math.sin(i * 0.9 - Math.floor(h.t * 8) * 0.5) * i * 0.3 * k); s.rect(X, Math.round(y - i * 2 * k), 1, Math.max(1, Math.round(k)), W.ash[i < 3 ? 2 : 1]); }
  } },
  // the stick goes through both hands, so the brush goes where they push it; on the stroke it throws up a little dust
  broom: { arm: { near: [0.26, -0.1, -0.56], far: [0.44, -0.2, -0.16] }, fine: true, draw(r, h) {
    const k = h.k, b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), push = clamp((h.x - h.root) * h.d / (0.25 * 62 * k) - 0.45, -0.4, 0.7), foot = h.lost ? h.x + h.d * 20 * k : h.root + h.d * (17 + 13 * push) * k, y = h.ground - Math.round(7 * k), dx = h.fx - foot, dy = h.fy - y, n = Math.hypot(dx, dy) || 1, top = [h.fx + (dx / n) * 7 * k, h.fy + (dy / n) * 7 * k], w = Math.round(5 * k), t = Math.max(1, Math.round(1.6 * k));
    if (h.lost) { bar(b, h.x - h.d * 14 * k, h.ground - 2, foot, h.ground - 2, t, W.brown[3]); b.rect(Math.round(foot) - w, h.ground - Math.round(4 * k), 2 * w, Math.round(4 * k), W.straw[2]); return; }
    bar(b, top[0], top[1], foot, y, t, W.brown[3]); const X = Math.round(foot), bend = Math.round(push * 2 * k); b.rect(X - w + 1, y, 2 * w - 2, Math.max(1, Math.round(2 * k)), W.brown[2]);
    for (let i = -w; i < w; i++) { const long = h.ground - y - Math.round(2 * k) - ((i * 7) % 5 === 0 ? 1 : 0); b.rect(X + i, y + Math.round(2 * k), 1, Math.max(1, long >> 1), W.straw[i < 0 ? 3 : 2]); b.rect(X + i - h.d * Math.max(0, bend), y + Math.round(2 * k) + (long >> 1), 1, Math.max(1, long - (long >> 1)), W.straw[(i * 5 + 50) % 4 === 0 ? 1 : 2]); }
    if (h.act === 'sweep') { const u = h.u % 1.3 - 0.62; if (u > 0 && u < 0.6 && h.u < 4) { const q = Math.floor(u * 12) / 12, s = r.batch.style({ z: h.z - 0.006, occ: 0, emis: 0 }); for (let i = 0; i < 4; i++) { const R = Math.max(1, Math.round((1.6 - q * 2) * k)); s.rect(X + h.d * Math.round((w / k + 1 + i * 2 + q * 14 * (1 + i * 0.3)) * k), h.ground - R - Math.round(((i * 3) % 4) * q * 4 * k), R, R, W.ash[q < 0.25 ? 2 : 1]); } } }
  } },
  notes: { fine: true, arm: { near: [0.5, -0.24, -0.26], far: [0.5, -0.34, -0.38] }, draw(r, h) { const k = h.k, b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), n = Math.floor(h.t * 12) % 5, w = Math.round(7 * k), t = Math.round(4 * k), x = Math.round(h.fx), y = Math.round(h.fy - t); block(b, h, x, y, w, t, W.olive[3]); block(b, h, x, y, w, 1, W.cream[3]); block(b, h, x + h.d * Math.round(2 * k), y + Math.round(k), Math.round(3 * k), Math.max(1, Math.round(2 * k)), W.olive[2]); if (n < 2 && h.act === 'count') bar(b, x + h.d * w, y, x + h.d * (w - 1 - n * 2), y - Math.round((4 - n) * k), Math.max(1, Math.round(k)), W.cream[3]); } },
  smartphone: { fine: true, arm: { near: [0.5, -0.24, -0.24] }, draw(r, h) { const k = h.k, b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), x = Math.round(h.x + h.d * k), y = Math.round(h.y - 5 * k), t = Math.round(6 * k); b.rect(x, y, Math.max(2, Math.round(2 * k)), t, W.black[1]); r.batch.style({ z: h.z - 0.006, occ: 0, emis: 150 }).rect(h.d > 0 ? x - 1 : x + Math.max(2, Math.round(2 * k)), y + 1, 1, Math.max(2, t - 2), W.glass[4]); if (h.lit !== false) r.addLight({ name: `phone_${h.seed}`, x: x - h.d * 2, y: y + 2, color: LIGHT_COLORS.head, intensity: 0.4, radius: 24 * k, kind: 'point', scatter: 0, soft: true }); } },
  newspaper: { fine: true, arm: { near: [0.58, -0.04, -0.14], far: [0.58, -0.2, -0.18] }, draw(r, h) { const k = h.k, b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), w = Math.round(11 * k), t = Math.round(13 * k), x = Math.round(h.x - h.d * 2 * k), y = Math.round(h.y - 7 * k); for (let i = 0; i < w; i++) { const X = x + h.d * i, d2 = Math.round(Math.abs(i - w * 0.5) * 0.25); b.rect(X, y + d2, 1, t, W.cream[i < w * 0.5 ? 3 : 2]); if (i > 1 && i < w - 1 && i !== (w >> 1)) for (let q = 2; q < t - 1; q += 2) if ((i * 3 + q * 5) % 7 !== 0) b.rect(X, y + d2 + q, 1, 1, q < 4 ? W.grey[1] : W.cream[1]); } } },
  /** hung over the shoulder: how people really go to work. y: the hip */
  shoulderBag: { fine: true, draw(r, h) { const k = h.k, c = h.o?.bagRamp ?? W.brown, b = r.batch.style({ z: h.z - 0.0045, occ: 0, emis: 0 }), sw = Math.round(Math.sin(h.t * 5) * h.go * k), x = Math.round(h.x - h.d * 4 * k) + sw, y = Math.round(h.y), w = Math.round(9 * k), t = Math.round(8 * k); bar(b, x, y, h.x + h.d * 2 * k, y - 20 * k, Math.max(1, Math.round(k)), c[1]); b.rect(x - (w >> 1), y, w, t, c[2]).rect(x - (w >> 1), y, w, Math.max(1, Math.round(3 * k)), c[3]).rect(x - (w >> 1), y + t - 1, w, 1, c[1]).rect(x, y + Math.round(3 * k), 1, 1, W.brass[3]); } },
  shopping: { fine: true, arm: LOW, draw(r, h) { const k = h.k, b = r.batch.style({ z: h.z - 0.004, occ: 0, emis: 0 }), w = Math.round(9 * k), t = Math.round(11 * k), x = Math.round(h.x - w / 2), y = Math.round(h.y + 3 * k); bar(b, h.x, h.y, x + 1, y, 1, W.cream[1]); bar(b, h.x, h.y, x + w - 1, y, 1, W.cream[1]); b.rect(x, y, w, t, W.cream[2]).rect(x, y, 1, t, W.cream[3]).rect(x + w - 2, y + 1, 2, t - 1, W.cream[1]).rect(x + Math.round(2 * k), y - Math.round(2 * k), Math.max(1, Math.round(2 * k)), Math.round(2 * k), W.olive[3]); } },
});
STANCE.drive.hold = 'steering'; STANCE.row.hold = 'oar';
export const HELD = Object.freeze(Object.keys(THINGS));

/** the ladder that fits who climbs: rungs on the rows a climber holds @param {any} r @param {number} x @param {number} y0 top @param {number} y1 foot @param {{ size?: number, rungY?: number, z?: number, ramp?: ArrayLike<number> }} [o] */
export function drawLadder(r, x, y0, y1, o = {}) {
  const P = (RUNG * (o.size ?? 62)) / 62, c = o.ramp ?? W.brown, b = r.batch.style({ z: o.z ?? Z.ACTOR + 0.02, occ: 0, emis: 0 }), at0 = o.rungY ?? 0;
  b.rect(x - 2, y0, 3, y1 - y0, c[2]).rect(x - 2, y0, 1, y1 - y0, c[3]);
  for (let n = Math.ceil((y0 - at0) / P); at0 + n * P <= y1; n++) b.rect(x - 5, Math.round(at0 + n * P), 9, 2, c[3]).rect(x - 5, Math.round(at0 + n * P) + 1, 9, 1, c[1]);
}

// ================================================================================================================ the others
// WHO PASSES BY. crowd: { n, lanes, roles, x0, x1, dir, pace, rain, umbrellas, stops, scare, seed, rim }
//   n           how many are in one picture (480 px) on the average (5) · lanes: depths in metres, each with its share: [[2.4, 3], [5, 2], [-1.8, 1]]: far ones are small, near ones dark shapes
//   roles       from which they come (people of a street; a hospital, a harbour have their own: CROWDS) · dir 1 | -1: all one way; left out: both ways, most of them one
//   rain        umbrellas, collars up, a quicker step · stops 0..1: how many stand still on their way, and do something there
//   scare       { t, x, how: 'run' | 'look' | 'freeze' }: from second t on they have seen what is at x: a start that goes through them from near to far, then they run from it, stare at it or stand
// Everybody's way is worked out from the second alone; nobody is made twice alike: role, clothes, size, bag, step and what he does come from a seed, so that no two walk in step.
// Two or three who belong together go side by side, the one in the middle a little behind, and slower the more they are; who looks at a screen goes a fifth slower; the old slower still.

/** who one meets where @type {Record<string, string[]>} */
export const CROWDS = {
  street: ['man', 'woman', 'businessman', 'man', 'woman', 'oldMan', 'driver', 'oldWoman', 'woman', 'worker'],
  hospital: ['nurse', 'doctor', 'patient', 'nurse', 'oldMan', 'woman', 'surgeon'], harbour: ['sailor', 'worker', 'fisherman', 'sailor', 'captain', 'worker'],
  works: ['worker', 'engineer', 'worker', 'guard'], mine: ['miner', 'miner', 'engineer'], village: ['farmer', 'woman', 'oldWoman', 'oldMan', 'child', 'baker', 'man'], church: ['oldWoman', 'nun', 'man', 'priest', 'oldMan', 'woman'],
  lab: ['scientist', 'researcher', 'guard', 'engineer', 'scientist'], camp: ['soldier', 'soldier', 'guard'],
};
/** coats of a street: muted, one in six with a colour */
const COATS = [W.navy, W.black, W.grey, W.brown, W.slate, W.khaki, W.black, W.olive, W.grey, W.rust, W.navy, W.oilskin], LOCKS = [W.hair, W.chestnut, W.chestnut, W.hair, W.ash, W.straw], LEGS2 = [W.trousers, W.navy, W.black, W.grey, W.brown], DOMES = [W.black, W.black, W.navy, W.black, W.slate, W.rust, W.black, W.olive];
const STOPS = ['text', 'watch', 'text', 'lookRound', 'tieShoe', 'hips', 'smoke', 'think', 'shade', 'fold'];

/** the moments of a beat nobody may walk across, close to the lens */
const BARE = new Set(['quiet', 'hit', 'react', 'dread', 'look', 'reveal']);
/** @param {any} ctx @param {any} o */
function makeCrowd(ctx, o = {}) {
  const seed = o.seed ?? 7, W0 = ctx.W ?? 480, worldW = ctx.worldW ?? 960, x0 = o.x0 ?? 0, x1 = o.x1 ?? worldW, base = o.ground ?? ctx.ground ?? 216, hero = ctx.hero ?? 62, rain = o.rain ?? ctx.air === 'rain', lanes = (o.lanes ?? [[2.2, 3], [4.6, 3], [-1.7, 1]]).map((/** @type {any} */ l) => (Array.isArray(l) ? l : [l, 1]));
  const roles = Array.isArray(o.roles) ? o.roles : CROWDS[o.roles ?? 'street']; if (!roles) throw new Error(`crowd: no roles "${o.roles}" (have: ${Object.keys(CROWDS).join(', ')}, or a list)`);
  const total = Math.max(1, Math.round(((o.n ?? 5) * (x1 - x0)) / W0)), all = lanes.reduce((/** @type {number} */ a, /** @type {any} */ l) => a + l[1], 0), most = o.dir ?? (hash1(seed, 3) < 0.5 ? 1 : -1), H1 = (/** @type {number} */ i, /** @type {number} */ k) => hash1(i * 13 + k, seed + 101);
  /** @type {any[]} */ const who = []; const laneCache = new Map();
  const laneAt = (/** @type {number} */ d) => { let l = laneCache.get(d); if (!l) { const L = laneOf(ctx, { depth: d }), q = ctx.laneOf ? ctx.laneOf(d) : null; l = { par: q?.p ?? L.par, size: q?.size ?? hero * L.scale, scale: q?.scale ?? L.scale, z: q?.z ?? L.z, y: L.at(0, base, { camX: 0, camY: 0 }).y, at: (/** @type {any} */ shot, /** @type {any} */ r) => L.at(0, base, shot, r) }; laneCache.set(d, l); } return l; };
  // groups first, then those in them
  for (let g = 0, made = 0; made < total; g++) {
    let pick = H1(g, 1) * all, n = 0; while (n < lanes.length - 1 && pick >= lanes[n][1]) { pick -= lanes[n][1]; n++; }
    const depth = lanes[n][0], near = depth < 0, more = near || depth > 9 ? 1 : H1(g, 2) < 0.24 && made + 1 < total ? 2 : H1(g, 2) < 0.3 && made + 2 < total ? 3 : 1, dir = o.dir ?? (H1(g, 4) < 0.68 ? most : -most), speed = (o.pace ?? 1) * (31 + 9 * (H1(g, 5) - 0.5) * 2) * (rain ? 1.16 : 1) * (more > 1 ? 0.94 - 0.05 * more : 1), phase = (g * 0.618034 + 0.16 * H1(g, 6) + hash1(seed, 77)) % 1;
    for (let m = 0; m < more; m++) {
      const i = made++, j = (k) => H1(g * 7 + m * 3, 20 + k), role = roles[Math.floor(j(1) * roles.length)], R = roleOf(role), plain = ['man', 'woman', 'businessman', 'driver', 'oldMan', 'oldWoman'].includes(ALIAS[role] ?? role), old = R.slow ? 0.66 : 1;
      const coat2 = COATS[Math.floor(j(2) * COATS.length)], legs = LEGS2[Math.floor(j(3) * LEGS2.length)], locks2 = role.startsWith('old') ? W.ash : LOCKS[Math.floor(j(4) * LOCKS.length)], long = j(5) < (rain ? 0.8 : 0.45) && role !== 'oldWoman';
      /** @type {any} */ const row = plain ? { build: (R.row.build ?? 1) * (0.92 + 0.2 * j(6)), hem: long ? 0.24 + 0.05 * j(7) : R.row.hem, colors: { top: coat2, legs, hair: locks2, ...(j(8) < 0.3 && !R.row.colors.hat ? { hat: COATS[Math.floor(j(9) * 7)] } : {}) } } : undefined; if (row && j(8) < 0.3 && !R.row.colors.hat) row.brim = j(10) < 0.4 ? 0 : 1; if (row && j(11) < 0.16) row.colors.pack = COATS[Math.floor(j(12) * COATS.length)];
      const shelter = rain && (plain || ['doctor', 'priest', 'scientist', 'archivist', 'child'].includes(role)) && role !== 'oldMan' && j(13) < (o.umbrellas ?? 0.72), texts = !shelter && !rain && plain && !old.toString().startsWith('0.6') && j(14) < 0.2, hold = shelter ? 'umbrella' : texts ? 'smartphone' : plain && j(15) < 0.12 ? 'shopping' : role === 'businessman' ? 'case' : R.hold === 'cane' ? 'cane' : null;
      const d = depth + (m ? (m === 1 ? 0.55 : -0.5) * (near ? 0.5 : 1) : (j(16) - 0.5) * 0.5 * (near ? 0.6 : 1)), l = laneAt(Math.round(d * 20) / 20), size = l.size * (0.94 + 0.11 * j(17)) * (o.size ?? 1);
      const stops = []; const often = more > 1 || R.still ? 0 : (o.stops ?? 0.4); for (let q = 0; q < 3; q++) if (H1(g, 40 + q) < often * 0.5) stops.push({ at: (q + 0.15 + 0.7 * H1(g, 50 + q)) / 3, long: 3 + 6 * H1(g, 60 + q), what: shelter ? ['watch', 'lookRound', null][Math.floor(H1(g, 70 + q) * 3)] : STOPS[Math.floor(H1(g, 70 + q) * STOPS.length)] });
      const gait = { half: 0.88 + 0.26 * j(18), lift: 0.8 + 0.7 * j(19), swing: shelter || hold === 'smartphone' ? 0.5 : 0.6 + 0.9 * j(20), bow: (rain ? 0.07 : 0) + (j(21) - 0.4) * 0.09 + (texts ? 0.05 : 0), bob: 0.6 + 1.2 * j(22) };
      const shape = o.silhouette ?? near, rim = shape ? { color: o.rim ?? 0x3d5266, from: [most > 0 ? -0.6 : 0.6, -0.8] } : undefined;
      const P = createPerson({ role, size, seed: seed + i * 31 + 5, row, hold, silhouette: shape, haze: o.haze && depth > 3 ? { color: o.haze.color, k: o.haze.k * Math.min(1, depth / 14) } : undefined, rim, gait, umbrella: shelter ? DOMES[Math.floor(j(23) * DOMES.length)] : undefined, ...(plain && !shelter && j(24) < 0.25 ? { bag: 'shoulderBag' } : {}), ...(shelter ? { wide: 21 + 5 * j(25), rain: true } : {}) });
      who.push({ P, l, depth: d, dir, speed: speed * old * (texts && more < 2 ? 0.8 : 1), phase, side: m === 0 ? 0 : m === 1 ? (more === 3 ? -5 * dir : (j(27) - 0.5) * 7) : (j(26) - 0.5) * 9, stops, texts, shelter, talk: more > 1, m, g, seed: seed + i * 31, on: false, was: 0, near });
    }
    if (g > 400) break;
  }
  const room = 70;
  /** where somebody is at second t, and what he does there @param {any} q @param {number} t */
  const course = (q, t) => {
    const from = x0 - room, len = x1 - x0 + 2 * room, way = len / q.speed, rest = q.stops.reduce((/** @type {number} */ a, /** @type {any} */ s) => a + s.long, 0), T = way + rest; let u = (((t / T + q.phase) % 1) + 1) % 1 * T, gone = 0, stop = null, walking = true;
    for (const s of q.stops) { const at2 = s.at * way; if (u <= at2) break; if (u < at2 + s.long) { gone = at2 - u; stop = s; walking = false; break; } u -= s.long; } const w = stop ? u + gone : u;
    const x = q.dir > 0 ? from + w * q.speed : from + len - w * q.speed; return { x: x + q.side, walking, stop };
  };
  // WHO WALKS WHERE: of sixteen moments each group could have set out at, the one that keeps it clearest of the others over the first minute and that lets nobody stop before the people of the story.
  // (Any fixed spacing lets four of them cross in one place sooner or later.)
  const keep = Object.values(ctx.marks ?? {}).filter((/** @type {any} */ m) => m && typeof m.x === 'number').slice(0, 8), heads = who.filter((q) => q.m === 0), TS = 24, paths = /** @type {any[]} */ ([]);
  heads.forEach((q, g) => {
    let best = 1e9, pick = q.phase, line = null;
    for (let k = 0; k < 16; k++) {
      q.phase = ((k + 0.9 * hash1(g * 31 + k, seed + 201)) / 16 + g * 0.618034) % 1; let bad = 0, seen = 0; const way = new Float64Array(TS);
      for (let i = 0; i < TS; i++) { const c = course(q, i * 2.5); way[i] = c.x; if (c.x > x0 && c.x < x1) seen++; for (const m of keep) { const d = Math.abs(c.x - /** @type {any} */ (m).x); if (d < 46) bad += c.walking ? 0.25 : 6; } for (const w of paths) { const d = Math.abs(w.way[i] - c.x), lim = Math.abs(w.depth - q.depth) < 0.8 ? 46 : 30; if (d < lim) bad += (1 - d / lim) * (q.near !== w.near ? 0.4 : 2); } }
      bad += Math.max(0, TS * 0.6 - seen) * 0.15; if (bad < best - 1e-9) { best = bad; pick = q.phase; line = way; }
    }
    for (const m of who) if (m.g === q.g) m.phase = pick; paths.push({ way: line, depth: q.depth, near: q.near });
  });
  const S = o.scare, out = { x: 0, dir: 1, walking: true, gesture: /** @type {any} */ (null), lookAt: /** @type {any} */ (undefined) };
  const now = (/** @type {any} */ q, /** @type {number} */ t) => {
    const c = course(q, S ? Math.min(t, S.t) : t); out.x = c.x; out.dir = q.dir; out.walking = c.walking; out.lookAt = undefined;
    out.gesture = c.stop ? c.stop.what : q.texts ? { name: 'text', t0: 0 } : q.talk && hash1(Math.floor(t / 2.6), q.seed) < 0.4 ? 'talk' : null;
    if (S && t >= S.t) {
      const X = S.x ?? (x0 + x1) / 2, far = Math.abs(c.x - X), late = S.t + Math.min(0.9, far / 420) + 0.22 * hash1(q.seed, 9), at2 = [X * q.l.par, q.l.y - q.l.size * 0.6]; out.walking = c.walking && t < late; if (out.walking) { const d = (t - S.t) * q.speed * q.dir; out.x += d; return out; }
      if (c.walking) out.x += (late - S.t) * q.speed * q.dir; if (t < late) return out; const u = t - late, away = c.x < X ? -1 : 1; out.dir = c.x < X ? 1 : -1;
      const how = S.how ?? 'run', stands = 0.55 + 0.8 * hash1(q.seed, 10), bold = hash1(q.seed, 11);
      if (u < stands || (how !== 'run' || bold > 0.9)) { out.gesture = { name: how === 'freeze' ? 'freeze' : bold < 0.2 ? 'gasp' : bold > 0.86 ? 'drop' : bold > 0.72 ? 'freeze' : bold > 0.55 && how === 'run' ? 'stagger' : 'start', t0: late }; out.lookAt = at2; } else { out.dir = away; out.walking = true; out.gesture = null; out.x += away * (u - stands) * (88 + 34 * bold) * (q.P.role.slow ? 0.6 : 1); }
    }
    return out;
  };
  const feed = (/** @type {any} */ q, /** @type {number} */ t, /** @type {number} */ dt) => { const c = now(q, t); q.P.update(dt, { x: c.x * q.l.par, groundY: q.l.y, dir: c.dir, pose: c.walking ? 'walk' : 'stand', walking: c.walking, t, gesture: c.gesture ?? undefined, lookAt: c.lookAt, z: q.l.z }); return c.x; };
  const offs = new Map(), order = [...who].sort((a, b) => b.depth - a.depth);
  return {
    ramps: [...new Set(who.flatMap((q) => q.P.ramps))], who,
    reset() { for (const q of who) q.on = false; },
    update(/** @type {number} */ dt, /** @type {number} */ t, /** @type {any} */ shot) {
      offs.clear();
      for (const q of who) {
        let f = offs.get(q.l); if (!f) { f = q.l.at(shot); offs.set(q.l, f); }
        const c = now(q, t), sx = c.x * q.l.par + f.x - (shot?.camX ?? 0), seen = sx > -room * q.l.scale - 30 && sx < W0 + room * q.l.scale + 30, jump = q.on && Math.abs(c.x - q.was) > 40;
        if (!seen) { q.on = false; continue; }
        if (!q.on || jump) { const back = Math.min(1.2, Math.max(0, t)); q.P.reset(now(q, t - back).x * q.l.par, q.l.y); for (let k = 24; k > 0; k--) feed(q, t - (back * k) / 24, back / 24); q.on = true; }      // somebody seen for the first time has been walking already
        q.was = feed(q, t, dt);
      }
    },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { const beat = BARE.has(shot?.part ?? shot?.shot?.part); for (const q of order) if (q.on && !(beat && q.near)) { const f = q.l.at(shot, r); q.P.draw(r, { ox: Math.round(f.x), oy: Math.round(f.y - q.l.y), z: q.l.z + (q.m ? 0.0004 * q.m : 0) }); } },
    /** who is in the picture: [{ x, y, size, joint }] in px of the lane */ people: () => who.filter((q) => q.on).map((q) => ({ x: q.was, depth: q.depth, size: q.l.size, person: q.P })),
  };
}
/** one person as an actor, for who is not in the cast: { role, x, depth, dir, gesture, pose, hold, face, size } */
function makeOne(/** @type {any} */ ctx, /** @type {any} */ o = {}) {
  const d = o.depth ?? 0, L = laneOf(ctx, { depth: d }), q = ctx.laneOf ? ctx.laneOf(d) : null, base = o.y ?? o.ground ?? ctx.ground ?? 216, size = (q?.size ?? (ctx.hero ?? 62) * L.scale) * (o.scale ?? 1), par = q?.p ?? L.par, y0 = L.at(0, base, { camX: 0, camY: 0 }).y, shape = o.silhouette ?? d <= -1;
  const P = createPerson({ role: o.role ?? 'man', size, seed: o.seed ?? 1, row: o.row, ...(o.hold !== undefined ? { hold: o.hold } : {}), silhouette: shape, rim: o.rim ?? (shape ? { color: 0x3d5266, from: [-0.6, -0.8] } : undefined), gait: o.gait, umbrella: o.umbrella, rain: o.rain });
  const z = o.z ?? q?.z ?? L.z; let fresh = true; const from = o.x ?? 240, at = (/** @type {number} */ t) => { const w = o.track ? o.track(t) : null; return w ?? { x: o.speed && o.dir !== 0 ? from + (o.dir ?? 1) * o.speed * Math.max(0, t - (o.t0 ?? 0)) : from, dir: o.dir ?? 1, walking: Boolean(o.speed) && t > (o.t0 ?? 0) }; };
  const feed = (/** @type {number} */ t, /** @type {number} */ dt) => { const w = at(t); P.update(dt, { x: w.x * par, groundY: y0, dir: w.dir, walking: w.walking, pose: w.walking ? 'walk' : o.pose ?? 'stand', gesture: w.walking ? undefined : o.gesture, face: o.face, lookAt: o.lookAt, torch: o.torch, t, z }); };
  return { ramps: P.ramps, person: P, reset() { fresh = true; }, update(/** @type {number} */ dt, /** @type {number} */ t) { if (fresh) { P.reset(at(t).x * par, y0); fresh = false; } feed(t, dt); },
    draw(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ shot) { if (fresh) return; const f = L.at(0, base, shot, r); P.draw(r, { ox: Math.round(f.x), oy: Math.round(f.y - y0), z }); }, at: (/** @type {number} */ t) => ({ x: at(t).x, y: base - 54 * L.scale }) };
}
const STREET_RAMPS = [...new Set([...COATS, ...LOCKS, ...LEGS2, ...DOMES, W.skin, W.pale, W.tan, W.cream, W.white, W.boot, W.glass])];
export const PEOPLE_ACTORS = {
  crowd: { high: 62, ramps: [...STREET_RAMPS, [0x3d5266], SHADE], make: makeCrowd },
  person: { high: 62, ramps: [W.skin, W.boot], make: makeOne },
};

/** all ramps of this file, for RAMPS in palette.js */
export const PEOPLE_RAMPS = Object.freeze(Object.values(WARDROBE));
