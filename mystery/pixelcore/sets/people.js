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
//        face              one of FACES; left out: what the gesture does to a face, then expr (wide afraid sad angry calm …; unknown words are passed over)
//        clip              a recorded movement of sets/motion.js by name, or { name, t0, rate, from }: the whole body does it (walkDark openDoorIn pickUp sitNervous fall …); over pose and gesture
//        walk              the clip whose arms and back a walk has: walk walkDark walkHunted walkTired walkOld walkHurried walkSlow limp …
//        hands             how the fingers lie, one name of portraits/hands.js or [near, far]: relaxed fist point flat spread grip pinch knock clasp; left out: what the gesture needs
//
// ACTS are gestures with a course of their own, from the moment they are asked for (or from { name, t0 }, t0 in seconds of t): start freeze drop handsUp gasp turnLook lookRound slowTurn
// stagger cower recoil peek sigh · smoke drink type sweep count text tieShoe waveBig. They go on by themselves; what ends them is another gesture. They and all that stands still are drawn
// twelve times a second, on twos; feet on the ground are not.
// RUN. Who moves faster than 55 px/s (at 62 px) runs: nothing to ask for.
// joint('emote')           the place over the head (over the hat, the raised hands) where a sign may stand
// role  'woman', or 'woman:2': a second number is another person of that trade, with other clothes, hair, build (VARIANTS). Any of them can carry a film: nobody is the lead by himself,
//       the film names who it happened to. 'shadow' is a plain black shape without a face, for the rare hint at who tells it (far off, behind glass, in a doorway).
//
// FEET. They are laid down on world px and stay there until they are lifted. A walk advances by distance, so a slow body takes slow steps; when it stops
// the foot in the air comes down and the other one closes up, in time. No slip, no pop between walk and stand, a jump of 24 px or more is a cut.
// Everything else (hands, back, hips) goes from pose to pose on damped springs; a reset or a cut puts it there at once.

import { Z, hash1, materialId } from '../engine/pixelcore.js';
import { createBody } from '../engine/body.js';
import { onTwo } from '../engine/body/onTwo.js';
import { RESEARCHER_ROW, LIGHT_COLORS } from './palette.js';
import { laneOf } from './physics.js';
import { clip, CLIPS, solveFigure } from './motion.js';
import { createFigure, bonesOf, elbowOf, bonesOfPose, handOfPose, mixBones, tonesOf, LOOKS } from './portraits/figure.js';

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

const INK = [0x06070a, 0x06070a, 0x06070a, 0x06070a, 0x06070a];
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
  /** who tells the story, if at all: black from head to foot, nothing to be read in it */
  shadow:      { k: 1.01, row: { head: 0.17, build: 0.96, hem: 0.3, folds: 0, colors: { skin: INK, top: INK, legs: INK, shoes: INK, hair: INK } }, eyes: false, still: 1, idle: [] },
  /** a shape and no more: for who stands too far off, or should not be there */
  figure:      { k: 1.02, row: { head: 0.165, build: 0.92, hem: 0.2, folds: 0, colors: { skin: W.black, top: W.black, legs: W.black, shoes: W.black, hair: W.black } }, eyes: false, still: 1, idle: [] },
};
const ALIAS = { 'old man': 'oldMan', 'old woman': 'oldWoman', old_man: 'oldMan', old_woman: 'oldWoman', grandfather: 'oldMan', grandmother: 'oldWoman', police: 'policeman', officer: 'policeman', civilian: 'man', technician: 'engineer', miya: 'shadow', narrator: 'shadow', boy: 'child', chef: 'baker', cook: 'baker' };
/**
 * OTHERS OF THE SAME TRADE, asked for as 'woman:1', 'guard:2' …: [colours laid over the row, look laid over LOOKS, k, hold]. Two films that follow each other need not have the same man.
 * @type {Record<string, [Record<string, any>, Record<string, any>, number?, (string | null)?][]>}
 */
export const VARIANTS = {
  researcher:  [[{ over: W.olive, hair: W.chestnut }, { hair: 'crop', beard: 'short', face: 'square' }], [{ over: W.oilskin, legs: W.navy, hair: W.hair, hat: W.oilskin }, { hair: 'none', hat: 'hood', cut: 'coat', hem: 0.24, flare: 2, belt: 0 }], [{ over: W.rust, top: W.cream, hair: W.chestnut }, { face: 'soft', hair: 'long', build: 0.88, hem: 0.3 }, 0.95]],
  man:         [[{ top: W.navy, hair: W.hair, hat: W.red, skin: W.tan }, { hair: 'crop', hat: 'knit', beard: 'full', face: 'square', hem: 0.45, build: 1.14, collar: 'roll', marks: ['pack', 'strap'] }], [{ top: W.cream, legs: W.brown, hair: W.straw }, { hair: 'crop', beard: undefined, face: 'lean', hem: 0.48, collar: 'shirt', build: 0.9 }], [{ top: W.brown, legs: W.grey, hair: W.ash, hat: W.grey }, { hair: 'crop', hat: 'flat', beard: 'moustache', face: 'hook', cut: 'coat', hem: 0.3 }]],
  woman:       [[{ top: W.navy, legs: W.black, hair: W.straw }, { hair: 'bun', cut: 'coat', hem: 0.26, flare: 2, marks: ['scarf'] }], [{ top: W.olive, legs: W.trousers, hair: W.hair, skin: W.tan }, { hair: 'plaits', face: 'round', hem: 0.44, belt: 0, build: 0.94, marks: ['pack', 'strap'] }], [{ top: W.scrub, skirt: W.grey, legs: W.pale, hair: W.ash }, { hair: 'bob', face: 'hook', cut: 'dress', hem: 0.22, flare: 2, belt: 0, collar: 'white', glass: 'round' }]],
  guard:       [[{ top: W.grey, legs: W.trousers }, { face: 'soft', hair: 'bun', build: 0.92 }, 0.96], [{ top: W.khaki, legs: W.brown, skin: W.tan, hair: W.ash }, { hat: undefined, hair: 'ring', beard: 'moustache', build: 1.24 }]],
  doctor:      [[{ hair: W.chestnut, top: W.scrub }, { face: 'soft', hair: 'long', glass: undefined, build: 0.88 }, 0.95], [{ skin: W.tan, hair: W.hair, top: W.cream }, { face: 'round', hair: 'bald', beard: 'short', glass: undefined, build: 1.16 }]],
  nurse:       [[{ top: W.scrub, skirt: W.scrub, hair: W.straw }, { hat: undefined, hair: 'bob' }]],
  scientist:   [[{ hair: W.straw, legs: W.brown }, { face: 'lean', hair: 'mop', build: 1 }, 1.02]],
  worker:      [[{ top: W.rust, over: W.rust, legs: W.brown, skin: W.skin }, { face: 'soft', hair: 'plaits', beard: undefined, build: 0.94 }, 0.95]],
  miner:       [[{ top: W.navy, legs: W.black, hair: W.ash }, { face: 'round', beard: 'full', build: 1.16 }]],
  engineer:    [[{ top: W.navy, legs: W.navy, hair: W.hair }, { face: 'soft', hair: 'bun', beard: undefined, build: 0.9 }, 0.95], [{ top: W.oilskin, legs: W.oilskin, skin: W.tan, hat: W.cream }, { hair: 'crop', beard: undefined, face: 'round', hat: 'hard', build: 1.1 }]],
  sailor:      [[{ top: W.cream, legs: W.black, hair: W.straw }, { face: 'lean', hair: 'side', hat: undefined, beard: 'short', build: 0.98 }]],
  fisherman:   [[{ top: W.olive, legs: W.brown, hair: W.chestnut, hat: W.navy }, { hat: 'knit', beard: 'short', cut: 'jacket', hem: 0.42, flare: 1, build: 1.04 }]],
  farmer:      [[{ top: W.rust, over: W.brown, legs: W.brown, skin: W.skin }, { face: 'round', hair: 'plaits', beard: undefined, build: 0.94 }, 0.95]],
  driver:      [[{ top: W.navy, legs: W.trousers, hat: W.black }, { face: 'lean', beard: 'stubble', build: 0.98 }], [{ top: W.khaki, legs: W.navy, hair: W.hair }, { face: 'soft', hat: undefined, hair: 'plaits', beard: undefined, build: 0.9 }, 0.95]],
  operator:    [[{ top: W.rust, hair: W.chestnut }, { face: 'soft', hair: 'bob', collar: 'shirt', build: 0.86 }, 0.94]],
  archivist:   [[{ over: W.scrub, hair: W.ash }, { face: 'soft', hair: 'bun', build: 0.88, hem: 0.34 }, 0.93]],
  child:       [[{ top: W.oilskin, hair: W.straw }, { hair: 'crop', marks: ['pack', 'strap'] }]],
  girl:        [[{ top: W.red, skirt: W.red, hair: W.chestnut }, { hair: 'long', collar: 'round' }]],
  oldMan:      [[{ top: W.navy, legs: W.brown }, { hat: undefined, hair: 'ring', beard: 'full', glass: undefined, marks: [] }]],
  oldWoman:    [[{ shawl: W.olive, skirt: W.black, top: W.black }, { hat: 'hood', hair: 'none' }, 0.88, 'cane']],
  businessman: [[{ top: W.black, legs: W.black, hair: W.straw }, { face: 'soft', hair: 'bob', collar: 'shirt', build: 0.88 }, 0.95], [{ top: W.brown, legs: W.brown, hair: W.ash }, { face: 'round', hair: 'ring', beard: 'moustache', build: 1.22 }]],
  patient:     [[{ top: W.white, skirt: W.white, hair: W.chestnut }, { face: 'soft', hair: 'long' }, 0.93]],
};
/** @type {Map<string, any>} */ const OTHERS = new Map();
/** the n-th other one of a role @param {string} name @param {string} base @param {string} n */
function other(name, base, n) {
  let q = OTHERS.get(name); if (q) return q; const r = roleOf(base), key = ALIAS[base] ?? base; if (n === '0') return r; const v = VARIANTS[key]?.[+n - 1]; if (!v) throw new Error(`people: no "${name}" (${key} has ${VARIANTS[key]?.length ?? 0} others)`);
  const gone = 'hat' in v[1]; q = { ...r, k: v[2] ?? r.k, hold: v[3] ?? r.hold, look: { ...LOOKS[key], ...v[1] }, gear: gone ? (r.gear ?? []).filter((/** @type {any} */ g) => !HATS.some((h) => g.parts[h])) : r.gear, row: { ...r.row, colors: { ...r.row.colors, ...v[0] } } }; OTHERS.set(name, q); return q;
}
// nobody draws the shadow by lot from the list of roles: a film asks for it by name
Object.defineProperty(ROLES, 'shadow', { enumerable: false });
// they are found in ROLES by their name too, without standing in its list
for (const [k, v] of Object.entries(VARIANTS)) v.forEach((_, i) => Object.defineProperty(ROLES, `${k}:${i + 1}`, { get: () => roleOf(`${k}:${i + 1}`) }));
const HATS = ['crown', 'shell', 'felt', 'knit', 'toque', 'plate'];
/** how a role looks: a row of portraits/figure.js @param {string} name */
const lookOf = (name) => roleOf(name).look ?? LOOKS[ALIAS[name] ?? name] ?? LOOKS.man;
/** the role of a name, its aliases included; an unknown one throws with the list @param {string} name */
export function roleOf(name) {
  const i = name.indexOf(':'); if (i > 0) return other(name, name.slice(0, i), name.slice(i + 1));
  const k = ALIAS[name] ?? name; if (!ROLES[k]) throw new Error(`people: no role "${name}" (have: ${Object.keys(ROLES).join(', ')})`); return ROLES[k];
}
/** every ramp a role is painted in, for the palette of a chapter @param {string} name */
/** @param {string} name */
export const roleRamps = (name) => { const q = roleOf(name); return [...Object.values(q.row.colors), ...(q.gear ?? []).flatMap((/** @type {any} */ g) => Object.values(g.parts).map((/** @type {any} */ p) => p.ramp)), wornOf(name, q)]; };
/** the single tones a figure takes beside the ramps of its role: a buckle, a badge, a patch @param {string} name @param {any} q */
const wornOf = (name, q) => { const own = new Set(Object.values(q.row.colors).flatMap((/** @type {any} */ r) => Array.from(r))), L = tonesOf(q, q.row, W), k = lookOf(name), use = new Set(['w', 'W']), m = k.marks ?? [];
  const add = (/** @type {string} */ c) => { for (const x of c) use.add(x); }; if (k.belt || k.lamp || k.over === 'apron' || m.some((/** @type {string} */ x) => ['badge', 'buttons', 'cross', 'stripes', 'pack'].includes(x))) add('g'); if (k.lamp) add('geo'); if (m.includes('pouch') || m.includes('pack') || m.includes('strap') || m.includes('patch')) add('bB'); if (m.includes('scarf') || m.includes('patch') || k.hat === 'straw' || k.hat === 'nurse' || k.hair === 'plaits' || k.collar === 'tie') add('xX'); if (m.includes('bands') || k.rope) add('y'); if (k.glass) add('gi'); if (k.hat === 'bubble') add('gG'); if (k.face === 'soft') add('x'); if (m.includes('weights') || m.includes('scope') || k.collar === 'tie') add('IH');
  return [...use].map((c) => L[c]).filter((c) => c !== undefined && !own.has(c)); };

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
  think:  { near: [0.38, -0.22, 0.08], nod: 0.06 },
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
  openDoor: { near: [0.72, -0.05, -0.42], bow: 0.05 },
  talk:   { near: [0.52, 0.1, -0.34], wag: [0.07, 0.05, 0.1], hz: 0.42 },
  call:   { near: [0.27, 0.02, 0.24], nod: -0.02 },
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
  knock:    { keys: [[0, { near: [0.56, 0, 0.1], rate: 9 }], [0.5, { near: [0.74, 0, 0.14], rate: 40 }], [0.58, { near: [0.6, 0, 0.13], rate: 22 }], [0.76, { near: [0.74, 0, 0.14], rate: 40 }], [0.84, { near: [0.6, 0, 0.13], rate: 22 }], [1.02, { near: [0.74, 0, 0.14], rate: 40 }], [1.1, { near: [0.56, 0, 0.08], rate: 10 }], [2.6, {}]], loop: 2.8, from: 0 },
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
/**
 * Gestures that are recorded movement (sets/motion.js): what is played, one after the other; the last goes on. again: seconds after which one that ends begins once more. Who stands does it
 * with the whole body; who sits, crouches, carries or walks does it with back, head and arms and keeps his legs. What is not here has no clip, or must hold a thing or a place of the set,
 * and stays in ARMS and ACTS. @type {Record<string, { play: string[], again?: number }>}
 */
const RECORDED = { start: { play: ['start'] }, freeze: { play: ['freeze'] }, recoil: { play: ['recoil'] }, cower: { play: ['cower'] }, gasp: { play: ['gasp'] }, handsUp: { play: ['handsUp'] }, stagger: { play: ['stagger'] }, sigh: { play: ['sigh'], again: 4 }, knock: { play: ['knock'], again: 4.5 },
  openDoor: { play: ['openDoorEasy'] }, reach: { play: ['reach'] }, wave: { play: ['wave'], again: 2.7 }, waveBig: { play: ['waveBig'] }, shrug: { play: ['shrug'], again: 3 }, talk: { play: ['talk'] }, listen: { play: ['listenIn', 'listen'] }, cover: { play: ['coverEars'] }, hug: { play: ['hug'] }, lookRound: { play: ['lookRound'], again: 8.1 },
  coverMouth: { play: ['coverMouth'] }, cough: { play: ['cough'], again: 4 }, scratchHead: { play: ['scratchHead'] }, refuse: { play: ['refuse'] }, shiver: { play: ['shiver'] }, dizzy: { play: ['dizzy'] }, pickUp: { play: ['pickUp'] }, putDown: { play: ['putDown'] }, push: { play: ['push'] }, pull: { play: ['pull'] }, fall: { play: ['fall'] }, fallForward: { play: ['fallForward'] }, getUp: { play: ['getUp'] }, photo: { play: ['photo'] } };
/** the clip that the back and the arms of a pose follow while nobody asks for more */
const LIVING = /** @type {Record<string, string>} */ ({ sit: 'sit', crouch: 'crouch', kneel: 'kneelWork', phone: 'phone' });
/** the face that goes with a gesture or a pose when nobody names one */
const FACE_OF = /** @type {Record<string, string>} */ ({ cover: 'scream', think: 'doubt', pray: 'shut', hug: 'sad', shade: 'tense', listen: 'tense', wave: 'smile', talk: 'calm', up: 'fear', wipe: 'tired', call: 'scream' });
/** state.expr, in the words of whoever directs → a face; what is not known here is passed over @type {Record<string, string>} */
const EXPR = { wide: 'shock', afraid: 'fear', scared: 'fear', sad: 'sad', angry: 'angry', calm: 'calm', worried: 'worry', happy: 'smile', tired: 'tired', doubt: 'doubt', shut: 'shut' };
export const GESTURES = Object.freeze([...new Set([...Object.keys(ARMS), ...Object.keys(ACTS), ...Object.keys(RECORDED)])]);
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

// ---------------------------------------------------------------------------------------------------------------- how they are drawn
// portraits/figure.js draws everybody: flat cloth, a dark fold, an edge of light one dot wide, heads and hands dot by dot. Nobody has a portrait: a big person is the same drawing, bigger.
/** What a face can say, in the words of whoever directs → what the small heads have for it @type {Record<string, 'calm' | 'wide' | 'fear' | 'shut'>} */
export const FACES = Object.freeze({ calm: 'calm', worry: 'calm', fear: 'fear', shock: 'wide', scream: 'wide', tense: 'calm', angry: 'calm', sad: 'calm', tired: 'calm', smile: 'calm', doubt: 'calm', shut: 'shut', blank: 'calm' });
/** a small figure under a lamp of the set takes less of it: a slate coat has to stay slate, it is how one knows who it is */
let SMALL_MAT = -1;
const smallMat = () => { if (SMALL_MAT < 0) { try { SMALL_MAT = materialId({ lamps: 0.25 }); } catch { SMALL_MAT = 0; } } return SMALL_MAT; };
const JOINTS = ['pelvis', 'chest', 'neck', 'head', 'shoulder', 'elbow', 'wrist', 'hand', 'hip', 'knee', 'ankle', 'heel', 'ball', 'toe', 'flat2'];
/** the picture of a list of clips at second u @param {string[]} play @param {number} u @param {number} [again] */
function recorded(play, u, again) { let t = again ? u % again : u; for (let i = 0; i < play.length - 1; i++) { const d = CLIPS[play[i]].dur; if (t < d) return clip(play[i]).at(t); t -= d; } return clip(play[play.length - 1]).at(t); }
/** where in a clip of a walk the near foot comes down, 0..1 of its cycle @type {Map<string, number>} */ const STRIKES = new Map();
function strikeOf(/** @type {string} */ name) { let v = STRIKES.get(name); if (v === undefined) { const C = clip(name); let best = -9; v = 0; for (let k = 0; k < C.frames; k++) { const P = C.picture(k), e = P.feet[0] - (P.feet[2] > 0.03 ? 0.2 : 0); if (e > best) { best = e; v = k / C.frames; } } STRIKES.set(name, v); } return v; }
/** how the hands lie in a gesture, [near, far]: portraits/hands.js; '' : in a pocket, not seen @type {Record<string, [string, string]>} */
const HANDS = {
  hold: ['grip', 'relaxed'], torch: ['grip', 'relaxed'], fold: ['flat', 'flat'], hips: ['fist', 'fist'], pockets: ['', ''], think: ['pinch', 'relaxed'], watch: ['fist', 'relaxed'], read: ['grip', 'grip'], wipe: ['flat', 'relaxed'], shade: ['flat', 'relaxed'],
  listen: ['flat', 'relaxed'], pray: ['clasp', ''], hug: ['flat', 'flat'], wave: ['spread', 'relaxed'], up: ['spread', 'spread'], salute: ['flat', 'relaxed'], give: ['flat', 'relaxed'], reach: ['spread', 'relaxed'], shrug: ['spread', 'spread'], cover: ['flat', 'flat'],
  talk: ['relaxed', 'relaxed'], call: ['grip', 'relaxed'], point: ['point', 'relaxed'], start: ['spread', 'spread'], freeze: ['spread', 'spread'], drop: ['spread', 'spread'], handsUp: ['spread', 'spread'], gasp: ['flat', 'flat'], stagger: ['spread', 'spread'],
  cower: ['flat', 'flat'], recoil: ['spread', 'spread'], smoke: ['pinch', 'relaxed'], drink: ['grip', 'relaxed'], sweep: ['grip', 'grip'], count: ['pinch', 'pinch'], text: ['grip', 'relaxed'], tieShoe: ['pinch', 'pinch'], waveBig: ['spread', 'relaxed'],
  knock: ['knock', 'relaxed'], openDoor: ['grip', 'relaxed'],
  'pose carry': ['grip', 'grip'], 'pose climb': ['grip', 'grip'], 'pose drive': ['grip', 'grip'], 'pose row': ['grip', 'grip'], 'pose write': ['grip', 'pinch'], 'pose work': ['grip', 'grip'], 'pose phone': ['grip', 'relaxed'], 'pose point': ['point', 'relaxed'],
};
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
/** how far under the hand a thing reaches, px at 62: what lies on the floor lies on its lower edge @type {Record<string, number>} */
const LOWS = { lantern: 11, case: 12, crate: 4, box: 2, shopping: 14, umbrella: 1, torch: 2, cup: 1, book: 2, folder: 3, clipboard: 2, radio: 3, photo: 1, tray: 2, canister: 3, smartphone: 1, newspaper: 6 };
/** what falls on its face, and is then seen from the side */
const FLAT = new Set(['clipboard', 'clipboardPen', 'folder', 'book', 'photo', 'newspaper', 'notes', 'phone', 'smartphone', 'radio']);
const flatRenderer = (/** @type {any} */ r, /** @type {number} */ floor) => { const Y = (/** @type {number} */ y) => floor - 1 + Math.round((y - floor) * 0.28), wrap = (/** @type {any} */ b) => { const w = { style: (/** @type {any} */ q) => wrap(b.style(q)), rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ a, /** @type {number} */ c, /** @type {any} */ col) { b.rect(x, Y(y), a, Math.max(1, Y(y + c) - Y(y)), col); return w; }, line(/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {number} */ t, /** @type {any} */ col) { b.line(x0, Y(y0), x1, Y(y1), 1, col); return w; } }; return w; }; return { batch: { style: (/** @type {any} */ q) => wrap(r.batch.style(q)) }, time: r.time, fx: r.fx, addLight: (/** @type {any} */ q) => r.addLight(q) }; };
/** a thing drawn for somebody of 62 px, in the hand of somebody of another size; those marked fine know their size themselves */
function drawThing(/** @type {any} */ T, /** @type {any} */ r, /** @type {any} */ h) {
  const s = h.k; if (T.fine || Math.abs(s - 1) < 0.3) { T.draw(r, h); return; }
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
  const who = o.role ?? 'man', role = roleOf(who), seed = o.seed ?? 1, H = Math.max(14, Math.round((o.size ?? 62) * (role.k ?? 1)));
  const dye = dyeOf(o), dyed = (/** @type {any} */ c) => (dye ? Array.from(c, dye) : c), gear = role.gear ?? [];
  const row0 = o.row ? { ...role.row, ...o.row, colors: { ...role.row.colors, ...o.row.colors } } : role.row;
  const row = dye ? { ...row0, colors: Object.fromEntries(Object.entries(row0.colors).map(([k, v]) => [k, dyed(v)])) } : row0;
  const rims = o.rim ? [{ color: o.rim.color ?? o.rim, light: Array.from(o.rim.from ?? [-0.8, -0.5]) }] : null;
  const make = (/** @type {any} */ more) => {
    /** @type {any} */ let B = null;
    B = createBody({ built: onTwo(role.eyes === false ? { eyes: false } : {}), row, size: H, z: Z.ACTOR, ...more });
    return B;
  };
  /** @type {any} */ const body = make({}), p = body.pose, d = body.dims, b = d.hipV / 0.487, LF = d.lf ?? d.la * 0.96, L = d.la + LF;
  const gait = { half: 1, lift: 1, swing: 1, bow: 0, bob: 1, ...(o.gait ?? {}) }, half0 = 0.23 * b * (role.pace ?? 1) * gait.half, LIFT0 = Math.max(2, 0.06 * b) * (role.slow ? 0.7 : 1) * gait.lift, CYCLE0 = (2 * half0) / 0.62;
  const figure = createFigure(who, role, H, { look: lookOf(who), row: row0, W, dye, rim: rims ? { color: rims[0].color, from: rims[0].light } : null });
  /** @type {any} */ let K = null;
  /** the walk as it is now: longer, higher and with less time on the ground as it turns into a run */
  let half = half0, CYCLE = CYCLE0, LIFT = LIFT0, ON = 0.62;
  /** @type {any[]} */ const lying = [null, null];                       // a body whose light comes from above once it is laid down, for each side
  const head = new Float64Array(2), hand = [new Float64Array(2), new Float64Array(2)], foot = [new Float64Array(2), new Float64Array(2)];
  const fresh = () => ({ fresh: true, x: 0, y: 0, raw: 0, off: 0, ox: 0, run: 0, pace: 0, act: /** @type {any} */ (''), actT: 0, twos: -1, shake: 0, lost: /** @type {any} */ (null), fall: /** @type {any} */ (null), dir: 1, yaw: 0, turn: 1, ph: 0, go: 0, still: 9, walk: false, hip: d.hipV, bow: 0, nod: 0, look: 0, lean: 0, age: 0,
    feet: [{ x: 0, y: 0, from: 0, s: -1, q0: 0.62, left: 0, y0: 0 }, { x: 0, y: 0, from: 0, s: -1, q0: 0.62, left: 0, y0: 0 }],
    arm: [[0, 0, 0, 0], [0, 0, 0, 0]], state: /** @type {any} */ ({ x: 0, groundY: 0, dir: 1, pose: 'stand', t: 0 }) });
  /** the first picture of a clip on this body @type {Record<string, any>} */ const REST = {};
  /** where it was in the last pictures, for the cloth that comes after @type {number[]} */ let was = [];
  /** the clip that is on, and the one that was */ const CLIP = { on: /** @type {any} */ (null), off: /** @type {any} */ (null) };
  let S = fresh(); /** @type {any} */ const WORD = {};

  /** what the state asks for now, as plain numbers @param {any} st */
  const ask = (st) => {
    const t = st.t ?? 0, pose = st.pose === 'walk' || st.pose === 'run' ? 'stand' : st.pose ?? 'stand', A = STANCE[pose];
    if (!A) throw new Error(`people: no pose "${st.pose}" (have: ${POSES.join(', ')})`);
    const g = st.gesture ? (typeof st.gesture === 'string' ? { name: st.gesture } : st.gesture) : null;
    /** @type {any} */ let arms = A.arms ?? null, word = null;
    if (g) { const u = t - (g.t0 ?? S.actT); word = ACTS[g.name] ? actAt(g.name, u, WORD) : ARMS[g.name] ?? (RECORDED[g.name] ? {} : undefined); if (!word) throw new Error(`people: no gesture "${g.name}" (have: ${GESTURES.join(', ')})`); arms = { ...(arms ?? {}), ...word }; }
    else if (st.torch) arms = { ...(arms ?? {}), near: ARMS.torch.near };
    else if (pose === 'stand' && !S.walk && role.idle?.length && !role.still && !THINGS[st.hold !== undefined ? st.hold : o.hold !== undefined ? o.hold : role.hold]?.arm) {       // now and then it does something with its hands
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

  /** the recorded movement this state asks for @param {any} st */
  function wanted(st) {
    const c = st.clip ? (typeof st.clip === 'string' ? { name: st.clip } : st.clip) : null; if (c) { if (!CLIPS[c.name]) clip(c.name); return { key: `${c.name}@${c.t0 ?? ''}`, play: [c.name], x0: CLIP.on?.key === `${c.name}@${c.t0 ?? ''}` ? CLIP.on.x0 : st.x, t0: c.t0 ?? (CLIP.on?.key === `${c.name}@` ? CLIP.on.t0 : st.t ?? 0), rate: c.rate ?? 1, from: (c.from ?? 0) / 12 }; }
    const g = st.gesture ? (typeof st.gesture === 'string' ? { name: st.gesture } : st.gesture) : null, R = g ? RECORDED[g.name] : null; if (!g || !R || S.turn < 1) return null; const upper = !['stand', undefined].includes(st.pose) || S.walk || st.walking;
    return { key: g.name + (upper ? '~' : ''), upper, aim: g.aim, play: R.play, again: R.again, t0: g.t0 ?? S.actT, rate: 1, from: 0 };
  }
  /** its bones and its hands at second t @param {any} c @param {number} t */
  const played = (c, t) => {
    const C = CLIPS[c.play[0]]; if (c.x0 !== undefined && C.travel && C.loop) { const P = clip(c.play[0]).atDist(Math.abs(S.x - c.x0) / d.hipV), K2 = bonesOfPose(P, d, solveFigure), s = P.lag * d.hipV; for (const n of JOINTS) for (const q of typeof K2[n][0] === 'number' ? [K2[n]] : K2[n]) q[0] -= s; return { P, K: K2, hands: [handOfPose(P, 0), handOfPose(P, 1)] }; }
    const P = recorded(c.play, Math.max(0, t - c.t0) * c.rate + c.from, c.again); return { P, K: bonesOfPose(P, d, solveFigure), hands: [handOfPose(P, 0), handOfPose(P, 1)] };
  };
  /** the walk whose arms and back it has @param {any} st */
  const walkOf = (st) => { const w = S.run > 0.4 ? 'run' : typeof st.walk === 'string' ? st.walk : role.slow ? 'walkOld' : 'walk', C = clip(w), u = S.ph + strikeOf(w); const P = C.picture(Math.floor((u - Math.floor(u)) * C.frames)), m = S.run > 0.4 ? 1.1 : 1.3; for (const i of [0, 3]) P.hands[i] *= m; return P; };   // a drawn walk swings wider than a filmed one

  /** the place where foot i stands in this pose @param {any} q @param {number} i */
  const place = (q, i) => S.x + S.dir * q.A.feet[i] * b;

  function step(/** @type {number} */ dt, /** @type {any} */ st) {
    const raw = st.x ?? 0, y = st.groundY ?? 0, dir = (st.dir ?? 1) < 0 ? -1 : 1, dr = raw - S.raw;
    const cut = S.fresh || Math.abs(dr) > 24 || (st.pose !== 'climb' && Math.abs(y - S.y) > 24) || (st.shotIndex !== undefined && S.state.shotIndex !== undefined && st.shotIndex !== S.state.shotIndex && Math.abs(dr) > 4);
    if (cut) { const was = S.state; CLIP.on = CLIP.off = null; S = fresh(); S.x = raw; S.raw = raw; S.y = y; S.actT = st.t ?? 0; S.dir = dir; S.yaw = dir < 0 ? Math.PI : 0; S.turn = 1; S.state = was; }
    const first = S.fresh; S.fresh = false; S.state = { ...st };
    const now = !st.gesture ? '' : typeof st.gesture === 'string' ? st.gesture : st.gesture.name, t1 = st.t ?? 0; if (now !== S.act) { S.act = now; S.actT = t1; }
    if (st.hold !== undefined && S.lost && st.hold !== S.lost) S.lost = null;
    const want = wanted(st), t3 = st.t ?? 0, had = CLIP.on; if (want ? !had || had.key !== want.key : had) { if (had) CLIP.off = { ...had, until: t3 }; CLIP.on = want ? { ...want, since: first ? -9 : t3 } : null; }
    // thrown back by a fright it stands where it was thrown, and makes it good when it walks on
    const pre = ask(st); if (CLIP.on) pre.back = null; if (pre.back !== null) S.off += (-dir * pre.back * b - S.off) * (1 - Math.exp(-dt * pre.rate * 0.7)); else if (Math.abs(dr) > 1e-5 && S.off) { const go = Math.min(Math.abs(S.off), Math.abs(dr) * 0.3); S.off -= Math.sign(S.off) * go; }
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
    // feet that hold the ground are worked out at every tick; what only stands and acts is drawn on twos
    const two = Math.floor(t * 12 + 1e-6); if (first || S.walk || S.go > 0 || S.turn < 1 || S.feet[0].s >= 0 || S.feet[1].s >= 0 || st.pose === 'climb' || st.pose === 'row' || two !== S.twos) { S.twos = two; pose(q); }
  }
  /** the hand opens: what it held falls and lies there */
  function letGo(/** @type {any} */ q, /** @type {number} */ t) {
    const st = S.state, had = st.hold !== undefined ? st.hold : st.torch ? 'torch' : o.hold !== undefined ? o.hold : role.hold; if (!had || S.lost === had) return;
    const at2 = new Float64Array(2); pose(q); body.build(); body.hand(0, at2);                                      // (where the hand is, not where it was last drawn: a film may be entered anywhere)
    S.lost = had; S.fall = { what: had, t, x: at2[0], y: at2[1], at: S.x, dir: S.dir, st: { ...st } };
  }
  /** what the head is to show now @param {any} q @param {any} st */
  const sayOf = (q, st) => { const a = st.face ?? q.word?.face ?? EXPR[st.expr] ?? FACE_OF[q.name] ?? (q.pose === 'sleep' ? 'shut' : 'calm'), n = typeof a === 'string' ? a : a.name ?? 'calm'; if (!FACES[n]) throw new Error(`people: no face "${n}" (have: ${Object.keys(FACES).join(', ')})`); return FACES[n] === 'calm' && p.blink && H >= 50 ? 'shut' : FACES[n]; };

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
    p.breath = quiet * (q.still ? 0 : 1) * (1 - S.go) * (S.shake ? 1.6 : 1.25) * Math.sin(t * (role.slow ? 1.9 : 1.55) + seed * 1.3);
    const bl = (t + seed * 1.9) / 3.9, bn = Math.floor(bl); p.blink = (bl - bn) * 3.9 < 0.12 && hash1(bn, seed + 3) < 0.85 ? 1 : 0;
    if (S.shake && H > 40) p.lean += (Math.floor(t * 12) & 1 ? 0.5 : -0.5) * S.shake / H;                 // a shiver of one px, on twos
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

  /** which way the drawing looks: in the first half of a turn still the old way */ let side = 1;
  /** the bones of this moment, and the figure put together on them @param {any} q @param {any} st */
  function see(q, st) {
    let yaw = 0; side = S.dir; if (S.turn < 1) { const a = S.yaw; if (a < Math.PI / 2 - 0.1) { side = 1; yaw = a; } else if (a > Math.PI / 2 + 0.1) { side = -1; yaw = Math.PI - a; } else { side = 1; yaw = a; } }
    K = bonesOf(body, yaw); let hP = /** @type {any} */ (null), lookH = S.look;
    const t = st.t ?? 0, flat = yaw === 0 && q.pose !== 'climb', own2 = (/** @type {number} */ i) => smooth(S.arm[i][3]), live = LIVING[q.pose];
    /** back and arms of other bones on these hips; base: only what the back has moved since then */
    const wear = (/** @type {any} */ W2, /** @type {number} */ g, /** @type {number[]} */ arms, /** @type {any} */ base) => {
      const dx = K.pelvis[0] - W2.pelvis[0], dy = K.pelvis[1] - W2.pelvis[1], to = (/** @type {number[]} */ a, /** @type {number[]} */ c, /** @type {number} */ k) => [a[0] + (c[0] + dx - a[0]) * k, a[1] + (c[1] + dy - a[1]) * k, a[2] + (c[2] - a[2]) * k], step2 = (/** @type {number[]} */ a, /** @type {number[]} */ c, /** @type {number[]} */ o2) => [a[0] + (c[0] - o2[0] - W2.pelvis[0] + base.pelvis[0]) * g, a[1] + (c[1] - o2[1] - W2.pelvis[1] + base.pelvis[1]) * g, a[2]];
      for (const n of ['chest', 'neck', 'head']) K[n] = base ? step2(K[n], W2[n], base[n]) : to(K[n], W2[n], g); K.palm = [NaN, NaN];
      for (let i = 0; i < 2; i++) { const sh = K.shoulder[i], s2 = base ? step2(sh, W2.shoulder[i], base.shoulder[i]) : to(sh, W2.shoulder[i], g), m = [s2[0] - sh[0], s2[1] - sh[1]], o3 = [s2[0] - W2.shoulder[i][0], s2[1] - W2.shoulder[i][1]]; for (const n of ['elbow', 'wrist', 'hand']) { const e = K[n][i], w3 = W2[n][i], k = arms[i]; K[n][i] = [e[0] + m[0] + (w3[0] + o3[0] - e[0] - m[0]) * k, e[1] + m[1] + (w3[1] + o3[1] - e[1] - m[1]) * k, e[2] + (w3[2] - e[2]) * k]; } K.shoulder[i] = s2; }
    };
    const go = smooth(S.go);
    if (flat && go < 0.95 && !st.hands && (q.pose === 'stand' || live)) {     // at rest nobody is a post: breath and weight of somebody who was recorded
      const c = clip(live ?? (role.slow ? 'idleOld' : ['wide', 'afraid', 'scared'].includes(st.expr) ? 'idleNervous' : ['idle', 'idle2', 'idle3'][seed % 3])), P = c.at(t + (seed % 7) * 0.5), W2 = bonesOfPose(P, d, solveFigure), g = 1 - go; REST[c.name] ??= bonesOfPose(c.picture(0), d, solveFigure);
      const arm = live === 'phone' ? [1, 1] : live ? [q.held ? 0 : 1, 1] : [1 - own2(0), 1 - own2(1)]; wear(W2, g, [arm[0] * g, arm[1] * g], REST[c.name]); if (live && !q.word) hP = [handOfPose(P, 0), handOfPose(P, 1)];
    }
    if (go > 0.05 && flat) { const P = walkOf(st), old = role.slow ? 0.35 : 1; wear(bonesOfPose(P, d, solveFigure), go * old, [0, 1].map((i) => go * (1 - own2(i) * (S.run > 0.3 && !(i ? q.far : q.near) ? 0 : 1))), null); }   // walking: the legs are laid down by the way, the back and the arms are recorded
    const pics = (/** @type {number} */ from) => Math.floor((t - from) * 12 + 1e-6), C = CLIP.on, O = CLIP.off; let back = O && pics(O.until) < 2 && yaw === 0 ? played(O, O.until) : null;
    if (back) K = mixBones(K, back.K, 0.66 - 0.4 * pics(/** @type {any} */ (O).until));
    if (C?.upper && yaw === 0) { const m = played(C, t), n = pics(C.since), g = n < 2 ? 0.4 + 0.35 * n : 1, first = bonesOfPose(clip(C.play[0]).picture(0), d, solveFigure); wear(m.K, g, [q.held ? 0 : g, g], first); hP = m.hands; lookH = m.P.headYaw + S.look; }
    else if (C && yaw === 0) { const m = played(C, t), n = pics(C.since); K = n < 2 ? mixBones(K, m.K, 0.4 + 0.35 * n) : m.K; hP = m.hands; lookH = m.P.headYaw + (Math.abs(S.look) > 0.5 && !q.word ? S.look : 0); if (Math.abs(m.P.yaw) > 1.05 && Math.abs(m.P.yaw) < 2.1) K.yaw = m.P.yaw;
      if (C.aim) reachFor(C.aim, C.play[0], Math.max(0, t - C.t0) * 12); }
    const say = sayOf(q, st), h = HANDS[q.name] ?? HANDS[`pose ${q.pose}`], own = st.hands ? (typeof st.hands === 'string' ? [st.hands, st.hands] : st.hands) : null;
    const hands = own ?? (hP && !q.held ? hP : null) ?? [q.held ? 'grip' : h ? h[0] : S.run > 0.4 ? 'fist' : 'relaxed', q.held && THINGS[q.held]?.arm?.far ? 'grip'   : hP ? hP[1] : h ? h[1] : S.run > 0.4 ? 'fist' : 'relaxed'], turnH = lookH;
    // the cloth comes one or two pictures after the body
    const sway = (/** @type {any} */ c) => { if (!c || c.upper || c.x0 !== undefined) return 0; const at = (/** @type {number} */ v) => recorded(c.play, Math.max(0, v - c.t0) * c.rate + c.from, c.again).hipU; return (at(t) - at(t - 1 / 6)) * d.hipV; }, trail = clamp(((was[1] ?? S.x) - (was[3] ?? S.x)) * side * 0.35 + sway(C), -4 * H / 62, 4 * H / 62);
    figure.paint(K, { trail, hands, say, holds: Boolean(q.held) && S.turn >= 1, ...(yaw === 0 && turnH > 0.62 ? (turnH > 1.75 ? { head: 's', way: -1 } : { head: 'f' }) : {}) });
  }
  /** the near hand goes to a place of the set for as long as the clip has it there, elbow after it @param {number[]} at world px @param {string} name @param {number} n picture */
  function reachFor(at, name, n) {
    const k = CLIPS[name].keys, a = k.grip ?? k.there ?? 4, z2 = k.leave ?? 1e9, g = clamp(Math.min((n - a + 3) / 3, (z2 + 3 - n) / 3), 0, 1); if (!g) return;
    const s = K.shoulder[0], h = K.hand[0], x = h[0] + ((at[0] - S.x) * side - h[0]) * g, y = h[1] + (at[1] - S.y - h[1]) * g, D = Math.hypot(x - s[0], y - s[1]) || 1, r = Math.min(1, ((d.la + LF) * 0.99) / D), hx = s[0] + (x - s[0]) * r, hy = s[1] + (y - s[1]) * r, [ex, ey, ez] = elbowOf(s[0], -s[1], s[2], hx, -hy, h[2], d.la, LF), e = [ex, -ey, ez], b2 = Math.min(0.5, (0.045 * H) / (Math.hypot(hx - e[0], hy - e[1]) || 1));
    K.elbow[0] = e; K.hand[0] = [hx, hy, h[2]]; K.wrist[0] = [hx - (hx - e[0]) * b2, hy - (hy - e[1]) * b2, h[2]]; K.palm[0] = NaN;
  }
  const boxNow = () => { if (!K) { body.build(); see(ask(S.state), S.state); } const [a, c, w2, h2] = figure.box(), x = Math.round(S.x); return [side > 0 ? x + a : x - a - w2 + 1, Math.round(S.y) + c, w2, h2]; };
  const laid = () => S.state.pose === 'sleep' || S.state.pose === 'lie';
  /** somebody on his back: the standing body, turned by a quarter, px by px @param {any} r @param {number} z */
  function lay(r, z) {
    const st = S.state, i = (st.dir ?? 1) < 0 ? 1 : 0, sleep = st.pose === 'sleep', t = st.t ?? 0;
    const B = lying[i] ??= make({}), q = B.pose;
    const br = Math.sin(t * 1.25 + seed), rise = br > 0.25 ? 1 : 0;
    B.set('stand'); q.legs = 'free'; q.feet.set([0.02 * b, 0, 0.05 * b, 0]); q.feetZ.fill(NaN); q.heel.fill(0); q.toe = 0; q.bow = 0; q.nod = sleep ? 0.05 : -0.06; q.blink = sleep ? 1 : Math.sin(t * 1.7 + seed) > 0.985 ? 1 : 0;
    q.hands.set([0.085 * b + rise, 0.5 * b, 0.08 * b + rise, 0.46 * b]); q.handsZ.set([0.05 * b, -0.05 * b]); B.build();
    let low = -99; /** @type {number[]} */ const R = [];
    const tape = { style() { return tape; }, rect(/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ w, /** @type {number} */ h, /** @type {number} */ c) { R.push(i ? -(y + h) : y, -(x + w), h, w, c); if (-x > low) low = -x; return tape; } };
    K = bonesOf(B); K.flat = true; figure.paint(K, { say: sleep || q.blink ? 'shut' : sayOf(ask(st), st) }); figure.draw(tape, 0, 0, 0, 1);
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
    K = null; hand[0][0] = hand[1][0] = ox + (i ? 1 : -1) * Math.round(0.6 * b); hand[0][1] = hand[1][1] = oy - Math.round(0.17 * b); head[0] = ox + (i ? 1 : -1) * Math.round(0.92 * H); head[1] = oy - 2;
  }

  /** what lies on the floor after it was let go */
  function lying2(/** @type {any} */ r, /** @type {number} */ z, /** @type {number} */ k) {
    const f = S.fall, T = THINGS[f.what]; if (!T) return; const u = Math.max(0, (S.state.t ?? 0) - f.t), g = 373 * k, floor = -(LOWS[f.what] ?? 2) * k, v0 = -30 * k, hit = (-v0 + Math.sqrt(v0 * v0 + 2 * g * Math.max(0, floor - f.y))) / g, up = 0.28 * g * hit * 0.9, air = (2 * up) / g;
    const dy = u < hit ? f.y + v0 * u + 0.5 * g * u * u : u < hit + air ? floor - up * (u - hit) + 0.5 * g * (u - hit) ** 2 : floor, dx = f.x + f.dir * k * (10 * Math.min(u, hit) + 14 * clamp(u - hit, 0, air)), x = Math.round(f.at + S.ox + dx), y = Math.round(S.y + Math.min(floor, dy));
    const on = dye ? dyedRenderer(r, dye) : r; drawThing(T, u >= hit + air && FLAT.has(f.what) ? flatRenderer(on, Math.round(S.y)) : on, { x, y, fx: x + f.dir * 8 * k, fy: y, d: f.dir, z: z - 0.004, k, root: x, ground: Math.round(S.y), t: f.t + Math.min(u, hit + air), st: { ...f.st, aimAt: undefined }, seed, pose: 'stand', go: 0, act: '', u: 0, mouth: [x, y - 40], lost: true, o });
  }
  const api = {
    role, body, size: H, half, cycle: CYCLE,
    /** every colour it is painted in, for the palette */ ramps: [...(o.held ? [figure.colors()] : roleRamps(who)), ...(o.umbrella ? [o.umbrella] : []), ...(rims ? [[rims[0].color]] : []), ...(o.row?.colors ? Object.values(o.row.colors) : [])].map((c) => dyed(c)),
    /** @param {number} x @param {number} y */ reset(x, y) { was = []; CLIP.on = CLIP.off = null; S = fresh(); S.x = x; S.y = y; if (body.drape) body.drape.still(); return api; },
    /** @param {number} dt @param {any} state */ update(dt, state) { step(dt, state); const n = Math.floor((state.t ?? 0) * 12 + 1e-6); if (was[0] !== n) was = was[0] === n - 1 && Math.abs(S.x - was[1]) < 24 ? [n, S.x, was[1], was[2] ?? was[1]] : [n, S.x, S.x, S.x]; return api; },
    /** ox, oy: px the picture stands off its place, for a lane with a parallax of its own @param {any} r @param {{ z?: number, name?: string, ox?: number, oy?: number }} [q] */
    draw(r, q = {}) {
      const st = S.state, z = q.z ?? st.z ?? Z.ACTOR;
      if (q.ox || q.oy) { const x0 = S.x, y0 = S.y; S.x = Math.round(x0) + Math.round(q.ox ?? 0); S.y = Math.round(y0) + Math.round(q.oy ?? 0); S.ox = Math.round(q.ox ?? 0); try { api.draw(r, { z, name: q.name }); } finally { S.x = x0; S.y = y0; S.ox = 0; } return api; }
      if (laid()) { lay(r, z); return api; }
      const x = Math.round(S.x), y = Math.round(S.y), a = ask(st); body.build(); see(a, st);
      figure.draw(r.batch, x, y, z, side, o.silhouette ? {} : { mat: smallMat() });
      if (!o.silhouette) r.batch.style({ mat: 0 });
      for (let i = 0; i < 2; i++) { hand[i][0] = x + side * Math.round(K.hand[i][0]); hand[i][1] = y + Math.round(K.hand[i][1]); foot[i][0] = x + side * Math.round(K.flat2[i][0]); foot[i][1] = y + Math.round(K.flat2[i][1]); }
      head[0] = x + side * Math.round(K.head[0]); head[1] = y + Math.round(K.head[1]);
      const k = H / 62; if (o.bag && S.turn >= 1) THINGS[o.bag].draw(dye ? dyedRenderer(r, dye) : r, { x, y: y - Math.round(0.5 * H), fx: x, fy: y, d: S.dir, z, k, root: x, ground: y, t: st.t ?? 0, st, seed, pose: 'stand', go: S.go, o });
      if (S.fall) lying2(r, z, k);
      if (a.held && S.turn >= 1) { const T = THINGS[a.held]; if (!T) throw new Error(`people: nothing called "${a.held}" to hold (have: ${Object.keys(THINGS).join(', ')})`); drawThing(T, dye ? dyedRenderer(r, dye) : r, { what: a.held, x: hand[0][0], y: hand[0][1], fx: hand[1][0], fy: hand[1][1], d: S.dir, z, k, root: x, ground: y, t: a.t, st, seed, pose: a.pose, go: S.go, act: S.act, u: a.t - S.actT, mouth: [head[0] + S.dir * 0.075 * H, head[1] + 0.035 * H], top: head[1] - 0.1 * H, o }); }
      for (const g of gear) if (g.lamp && !st.dark && !dye) { const at3 = figure.lamp() ?? [7 * k, K.head[1] - 4 * k], lx = Math.round(x + side * at3[0]), ly = Math.round(y + at3[1]); r.batch.style({ z: z - 0.006, occ: 0, emis: 200 }).rect(lx - 1, ly, 2, 2, W.cream[4]); r.addLight({ name: `cap_lamp_${seed}`, x: lx + S.dir * 2, y: ly + 1, color: LIGHT_COLORS.head, intensity: 1.5, radius: 170, kind: 'spot', dir: S.dir > 0 ? 0.1 + p.nod * 0.6 : Math.PI - 0.1 - p.nod * 0.6, angle: 24, edge: 12, width: 3, scatter: 0.5, front: 8 }); }
      return api;
    },
    /** @param {string} name @returns {{ x: number, y: number, a: number }} */
    joint(name) {
      if (name === 'hand' || name === 'handNear') return { x: hand[0][0], y: hand[0][1], a: S.dir > 0 ? 0 : Math.PI };
      if (name === 'handFar') return { x: hand[1][0], y: hand[1][1], a: S.dir > 0 ? 0 : Math.PI };
      if (name === 'foot' || name === 'footNear') return { x: foot[0][0], y: foot[0][1], a: 0 };
      if (name === 'footFar') return { x: foot[1][0], y: foot[1][1], a: 0 };
      if (name === 'emote') { const up = laid() || !K ? head[1] - 8 : Math.max(Math.round(S.y) + figure.box()[1], head[1] - Math.round(0.24 * H)); return { x: Math.round(head[0]), y: Math.round(up) - Math.max(2, Math.round(0.05 * H)), a: 0 }; }
      if (name === 'head' && laid()) return { x: head[0], y: head[1], a: -Math.PI / 2 };
      if (!K) { if (name === 'head') return { x: head[0], y: head[1], a: 0 }; body.build(); see(ask(S.state), S.state); }
      const q = name.replace(/(Near|Far)$/, ''), i = name.endsWith('Far') ? 1 : 0, at2 = q === 'eye' ? [K.head[0] + 0.05 * H, K.head[1], 0] : q === 'chin' ? [K.head[0], K.head[1] + 0.08 * H, 0] : K[q === 'hips' ? 'pelvis' : q]; if (!at2) throw new Error(`people: no joint "${name}"`);
      const v = Array.isArray(at2[0]) ? at2[i] : at2; return { x: Math.round(S.x) + side * v[0], y: Math.round(S.y) + v[1], a: S.dir > 0 ? 0 : Math.PI };
    },
    /** world x and lift of both feet as they were laid down: for a check, for prints in snow */ feet: () => S.feet.map((F) => ({ x: F.x, y: F.y, air: F.s >= 0 })),
    box: () => (laid() ? [Math.round(S.x) - (H >> 1), Math.round(S.y) - 14, H, 14] : boxNow()),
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
