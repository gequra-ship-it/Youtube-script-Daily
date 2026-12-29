// @ts-check
// Miya's Exit Interview — Episode 1: "What Knocked Beneath Seventh Street"
// Full 7-chapter continuous Pixelcore worlds (?ch=1..7, 480x270 -> 1920x1080 integer 4x)
//   ch=1  The Blast-Cap at Seventh Street      (03:00 rain, sinkhole trench, curved culvert, speaking tube)
//   ch=2  Forty Degrees Below Bedrock          (blast-cap opening, bronze funicular descent, frosted handprint)
//   ch=3  The Brine-Lit Terraces               (vaulted cavern, glowing hanging quartz brine tubes, stone steps)
//   ch=4  The Vat-House and the Serial Plate   (Grand Conservatory dome, waterwheel lanterns, amber vats 14,210)
//   ch=5  The Ceramic Wardens                  (hard amber alarm, white-ceramic brass-horned wardens, bronze gate)
//   ch=6  The Weir-Keeper's Ledger             (flooded brass hydraulic organ vault, glowing mercury city map)
//   ch=7  The Bleed-Valve and the Second Knock (ruptured steam escape -> quiet concrete room, glass on floor)

import {
  Z, bakeOcclusion, hash2, shapeRect, shapePoly, shapeEllipse,
  formFlat, formBevel, formRelief, formRound, formPlane, patternOf, paintSurface,
  createWind, createLife,
} from '../../pixelcore/engine/pixelcore.js';
import { createMarks } from '../../pixelcore/engine/marks.js';
import { falling } from '../../pixelcore/engine/marks/falling.js';
import { shed } from '../../pixelcore/engine/marks/shed.js';
import { createMedium } from '../../pixelcore/engine/medium.js';
import { cut } from '../../pixelcore/engine/medium/cut.js';
import { fall } from '../../pixelcore/engine/medium/fall.js';
import { createLobes } from '../../pixelcore/engine/lobes.js';
import { rise } from '../../pixelcore/engine/lobes/rise.js';
import { veil } from '../../pixelcore/engine/lobes/veil.js';
import { createThreads } from '../../pixelcore/engine/threads.js';
import { strung } from '../../pixelcore/engine/threads/strung.js';
import { createBody } from '../../pixelcore/engine/body.js';
import { onTwo } from '../../pixelcore/engine/body/onTwo.js';

import {
  SLATE, BRICK, TIMBER, STONE, BRONZE, BRINE, TARP, PAPER, RED, GLOW, MIST, RAIN, SALT, TAB_GLOW,
  LIGHT_COLORS, RESEARCHER_ROW,
} from '../../pixelcore/sets/palette.js';
import {
  paintStormClouds, paintCitySkyline, paintBrickRowhouses, paintCavernStrata, paintCorridorBackdrop,
} from '../../pixelcore/sets/backdrops.js';
import {
  boxOf, makeSurfacePainter, paintStreetSegment, paintStreetlamp,
  paintChainFence, paintBarricade, paintTarpScaffolding, paintTripodFloodlight,
  paintTimberShoring, paintCurvedCulvert, paintArchiveDesk,
} from '../../pixelcore/sets/props.js';
import { createMysteryFilm } from '../../pixelcore/sets/film.js';

const params = new URLSearchParams(globalThis.location?.search ?? '');
const CH = Math.max(1, Math.min(7, Number(params.get('ch')) || 1));

// Tall white-ceramic brass-horned Warden silhouette (Chapter 5 & 6)
const WARDEN_ROW = {
  head: 0.16, build: 1.18, hem: 0.18, sleeve: 'long', belt: true, boots: 0.16,
  drape: { ramp: 'over', length: 0.72, hood: 'up', sleeves: true, open: 0.08 },
  colors: {
    skin:  [0x4a341e, 0x8a6a3b, 0xc9a46a, 0xe8d0a0, 0xfff4d4], // brass horn face
    top:   [0x5a626d, 0x88929e, 0xb6bec8, 0xd8dee6, 0xf2f4f8], // glazed white ceramic
    legs:  [0x48505a, 0x707884, 0x9aa2ae, 0xc4ccd6],
    shoes: [0x2a1e14, 0x4e3824, 0x785838, 0xa47c52],           // bronze bolted boots
    hair:  [0x3a404a, 0x626a76, 0x8c94a0, 0xb8c0ca],
    over:  [0x525a64, 0x7c8692, 0xa8b2be, 0xd0d8e0, 0xecf0f4],
  },
};

function knockEnv(t, dur, beats) {
  let k = 0;
  for (const u of beats) {
    const dt = t - u * dur;
    if (dt >= 0 && dt < 0.45) k = Math.max(k, Math.exp(-dt * 9.5) * Math.cos(dt * 36));
  }
  return k;
}

function paintForeCorners(fg, boxes) {
  for (const [fx, fy, fw, fh] of boxes) {
    if (fx < fg.w) {
      const ps = shapeRect(fx, fy, fw, fh);
      paintSurface(fg, ps, formBevel(ps, { width: 2 }), {
        ramp: [0x06080d, 0x0d121a, 0x161d28, 0x222c3c],
        body: 1, pattern: patternOf('boards', { cell: 6, along: 'v', seed: fx }),
        wear: 0.2, occ: 0, seed: fx,
      }, { z: 0.22 });
    }
  }
}

function paintVaultCeiling(surf, putSurf, y0 = 0, h = 44) {
  const ceil = shapePoly([[0, y0], [1440, y0], [1440, h + 6], [1080, h], [720, h + 8], [360, h], [0, h + 6]]);
  putSurf(ceil, formBevel(ceil, { width: 3 }), STONE, 1, 'courses', { cell: 14, bond: 'ashlar' }, { z: Z.SURFACE - 0.01, occ: 220 });
}

// ============================================================================
// CHAPTER DEFINITIONS (1..7)
// ============================================================================
const CHAPTERS = {
  // --------------------------------------------------------------------------
  // CH 1: The Blast-Cap at Seventh Street (paras 1..20)
  // --------------------------------------------------------------------------
  1: {
    air: 'rain',
    keys: [{ u: 0, x: 0, y: 0 }, { u: 0.16, x: 90, y: 0 }, { u: 0.42, x: 360, y: 0 }, { u: 0.72, x: 640, y: 0 }, { u: 1, x: 960, y: 0 }],
    paint({ layers: L }, { stack, env, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed);
      paintStormClouds(bg2, stack, env);
      paintCitySkyline(bg2, stack, seed);
      const split = Math.round(bg1.w * 0.62);
      paintBrickRowhouses(bg1, stack, seed, { x0: 0, x1: split });
      paintCavernStrata(bg1, stack, 'bg1', seed + 9, { x0: split - 24, x1: bg1.w });

      paintStreetSegment(surf, putSurf);
      paintStreetlamp(surf, putSurf, { x: 64, topY: 46, groundY: 208, sign: true });
      paintChainFence(surf);
      paintBarricade(surf, putSurf);
      paintTarpScaffolding(surf, putSurf);
      paintTripodFloodlight(surf, { x: 342, headY: 120, groundY: 206, facing: 1 });
      paintTimberShoring(surf, putSurf);
      paintCurvedCulvert(surf, putSurf, { seed });

      // Massive concrete blast-cap wall on the right (x: 948..1440) with brass speaking tube & salt crust
      const blast = shapeRect(948, 22, 492, 248);
      putSurf(blast, formRelief({ shape: blast, round: 6, bumps: [[0.06, 12]], seed: 111 }), STONE, 2, 'panels', { cell: 20 }, { z: Z.WALL, occ: 0 });
      const ledge = shapeRect(948, 222, 492, 48);
      putSurf(ledge, formBevel(ledge, { width: 2 }), STONE, 2, 'courses', { cell: 10, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      // Hairline brine seepage seam + brass speaking tube protruding from masonry at x = 1196
      surf.brush({ z: Z.WALL - 0.015, occ: 0 })
        .line(1060, 62, 1056, 148, SLATE[0], 1).line(1056, 148, 1062, 222, SLATE[0], 1).line(1062, 148, 1064, 222, SALT[2], 1);
      const tube = shapeRect(1176, 142, 42, 12);
      putSurf(tube, formRound({ box: boxOf(tube), of: 'cylinderX', bands: 4 }), BRONZE, 3, 'panels', { cell: 10 }, { z: Z.PROP - 0.01, occ: 140 });
      surf.brush({ z: Z.PROP - 0.02, occ: 0 }).rect(1214, 138, 10, 20, BRONZE[4]).rect(1218, 140, 5, 16, SLATE[0]).rect(1216, 156, 8, 3, SALT[3]);
      // Seismic logger tripod at x = 712
      surf.brush({ z: Z.PROP, occ: 140 }).line(714, 212, 704, 233, SLATE[3], 1).line(714, 212, 724, 233, SLATE[2], 1).rect(708, 202, 13, 10, SLATE[3]);
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[548, 0, 18, 62], [1010, 0, 22, 56]]);
    },
    setup({ app, stack, duration, seed, W, H, camera }) {
      const wind = createWind({ x: -16, gust: 14, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      const brine = life.add(createMedium({ way: cut({ edge: [468, 232, 480], depth: 38, swell: { high: 0.45 }, clear: { tint: 'BRINE' }, net: { alpha: 0.14 }, mirror: { alpha: 0.46, depth: 56 } }), colors: BRINE }));
      const drip = life.add(createMedium({ way: fall({ from: [534, 72, 2], onto: brine, rate: 2.0 }), colors: RAIN.slice(1), splash: 'ring' }));
      life.add(createMarks({ go: falling({ count: 150, speed: [240, 310], angle: 100, len: [6, 11], wind: 28, splash: 'crown', water: brine, zones: [{ box: [256, 62, 286, 168], alpha: 0.18 }] }), look: 'streak', colors: RAIN, alpha: 0.72, air: 'rain' }));
      // Warm cedar puff from the brass speaking tube at x = 1222, y = 148
      life.add(createLobes({ moves: rise({ from: [1224, 148], dir: 0, len: 54, speed: 12, sway: 3 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const bLine1 = life.add(createThreads({ held: strung({ from: [398, 66], to: [670, 82], sag: 18 }), colors: SLATE.slice(0, 4), wind: 0.35 }));
      const bLine2 = life.add(createThreads({ held: strung({ from: [670, 82], to: [948, 70], sag: 16 }), colors: SLATE.slice(0, 4), wind: 0.3 }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 }); res.heading = 0;
      const p1 = [0, 0], p2 = [0, 0];
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT) {
          life.update(dt, camera);
          for (let i = 0; i < drip.touched * 4; i += 4) brine.touch(drip.touches[i], 232, 34, 2);
          res.set('stand'); res.pose.breath = Math.sin(simT * 1.45) * 1.2; res.pose.bow = 0.08; res.pose.nod = -0.06 + Math.sin(simT * 0.45) * 0.14; res.pose.hands = [11, 28, 7, 25]; res.build();
        },
        render(r, t) {
          const k = knockEnv(t, duration, [0.28, 0.32, 0.36]);
          app.renderer.setScreenShake(Math.abs(k) > 0.04 ? Math.round(k * 1.5) : 0, Math.abs(k) > 0.04 ? Math.round(k * 1.0) : 0);
          life.draw(r.batch, 0, r.camera);
          res.draw(r, 626, 232, Z.ACTOR, 'researcher');
          r.batch.style({ z: Z.ACTOR - 0.01, occ: 0, emis: 115 }).rect(636, 198, 7, 5, TAB_GLOW[2]).rect(637, 199, 5, 3, TAB_GLOW[3]);
          bLine1.at(0.52, p1); bLine2.at(0.48, p2);
          r.batch.style({ z: Z.PROP - 0.02, occ: 0, emis: 120 }).rect(Math.round(p1[0]) - 1, Math.round(p1[1]) + 2, 3, 4, GLOW[3]).rect(Math.round(p2[0]) - 1, Math.round(p2[1]) + 2, 3, 4, GLOW[3]);
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const cx = r.camera.x;
          if (cx < 540) {
            r.addLight({ name: 'streetlamp', x: 92, y: 56, color: LIGHT_COLORS.lamp, intensity: 1.32, radius: 215, kind: 'spot', dir: Math.PI * 0.5, angle: 34, edge: 14, width: 10, scatter: 0.72, front: 12 });
            r.addLight({ name: 'beacon', x: 118, y: 166, color: LIGHT_COLORS.red, intensity: 0.85 * (0.58 + 0.42 * Math.sin(t * 3.14)), radius: 84, kind: 'point', scatter: 0.45, gi: 0.4 });
            r.addLight({ name: 'flood', x: 350, y: 127, color: LIGHT_COLORS.brass, intensity: 1.55, radius: 285, kind: 'spot', dir: 0.44, angle: 22, edge: 10, width: 10, scatter: 0.86, front: 16 });
          }
          if (cx > 120 && cx < 980) {
            r.addLight({ name: 'b1', x: p1[0], y: p1[1] + 5, color: LIGHT_COLORS.lamp, intensity: 1.05, radius: 150, kind: 'point', scatter: 0.5 });
            r.addLight({ name: 'b2', x: p2[0], y: p2[1] + 5, color: LIGHT_COLORS.lamp, intensity: 1.0, radius: 146, kind: 'point', scatter: 0.48 });
            r.addLight({ name: 'headlamp', x: 633, y: 179, color: LIGHT_COLORS.head, intensity: 1.4, radius: 245, kind: 'spot', dir: -0.05 + Math.sin(t * 0.45) * 0.22, angle: 13, edge: 6, width: 4, scatter: 0.82, front: 18 });
            r.addLight({ name: 'tab', x: 639, y: 200, color: LIGHT_COLORS.tab, intensity: 0.62, radius: 62, kind: 'point', soft: true, gi: 0.35 });
          }
          if (cx > 580) {
            r.addLight({ name: 'tube_lamp', x: 1196, y: 120, color: LIGHT_COLORS.brass, intensity: 1.25, radius: 210, kind: 'point', scatter: 0.58 });
          }
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 2: Forty Degrees Below Bedrock (paras 21..40) — Blast-Cap -> Bronze Funicular -> Frosted Handprint
  // --------------------------------------------------------------------------
  2: {
    air: 'dust',
    keys: [{ u: 0, x: 0, y: 0 }, { u: 0.32, x: 260, y: 0 }, { u: 0.68, x: 680, y: 0 }, { u: 1, x: 960, y: 0 }],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 20);
      paintCavernStrata(bg2, stack, 'bg2', seed + 21);
      paintCavernStrata(bg1, stack, 'bg1', seed + 22);
      paintVaultCeiling(surf, putSurf, 0, 52);

      // Left: Blast-cap breach with bent rebar & Vance's humming canisters
      const blast = shapePoly([[0, 0], [160, 0], [160, 62], [116, 98], [104, 152], [124, 214], [124, 270], [0, 270]]);
      putSurf(blast, formRelief({ shape: blast, round: 6, bumps: [[0.06, 12]], seed: 201 }), STONE, 2, 'panels', { cell: 18 }, { z: Z.SURFACE - 0.01, occ: 220 });
      surf.brush({ z: Z.PROP - 0.02, occ: 180 }).line(108, 108, 138, 114, SLATE[3], 2).line(104, 152, 142, 146, SLATE[3], 2);
      // Vaulted limestone alcove & descending bedrock tunnel wall
      const alcove = shapeRect(110, 52, 1330, 190);
      putSurf(alcove, formRound({ box: boxOf(alcove), of: 'cylinderX', bands: 4 }), STONE, 3, 'courses', { cell: 11, bond: 'ashlar' }, { z: Z.WALL, occ: 0 });
      for (let rx = 180; rx < 1400; rx += 110) {
        const rib = shapeRect(rx, 50, 12, 190);
        putSurf(rib, formBevel(rib, { width: 2 }), STONE, 4, 'courses', { cell: 8 }, { z: Z.WALL - 0.02, occ: 60 });
      }
      // Inclined iron rails descending across the whole 3-screen shaft
      const floor = shapePoly([[0, 224], [1440, 252], [1440, 270], [0, 270]]);
      putSurf(floor, formPlane({ origin: [200, 236], pitch: 52, horizon: 135 }), STONE, 2, 'courses', { cell: 9, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      surf.brush({ z: Z.SURFACE - 0.01, occ: 140 }).line(120, 222, 1420, 248, SLATE[4], 3).line(120, 228, 1420, 254, BRONZE[2], 2);

      // Hero: Ornate Bronze Funicular Car (x = 240..464)
      const car = shapeRect(246, 106, 214, 110);
      putSurf(car, formBevel(car, { width: 3 }), BRONZE, 3, 'panels', { cell: 16 }, { z: Z.PROP - 0.02, occ: 200 });
      const cupola = shapeRect(284, 86, 138, 18);
      putSurf(cupola, formBevel(cupola, { width: 2 }), BRONZE, 2, 'panels', { cell: 12 }, { z: Z.PROP - 0.03, occ: 200 });
      surf.brush({ z: Z.PROP - 0.04, occ: 0, emis: 122 }).rect(258, 118, 34, 88, GLOW[2]).rect(264, 122, 22, 52, GLOW[3]);
      for (let wi = 0; wi < 4; wi++) {
        const wx = 304 + wi * 36;
        surf.brush({ z: Z.PROP - 0.036, occ: 0, emis: 0 }).rect(wx - 2, 118, 28, 50, BRONZE[1]);
        surf.brush({ z: Z.PROP - 0.04, occ: 0, emis: 122 }).rect(wx, 122, 24, 44, GLOW[2]).rect(wx + 4, 126, 16, 24, GLOW[3]);
        surf.brush({ z: Z.PROP - 0.043, occ: 0, emis: 0 }).rect(wx + 11, 120, 2, 46, BRONZE[1]).rect(wx, 140, 24, 2, BRONZE[1]);
      }

      // Zone 3 (x = 980..1380): Deep bedrock arrival + close-up frosted brass-framed viewport with elongated 5-finger handprint!
      const glassFrame = shapeRect(1060, 74, 236, 144);
      putSurf(glassFrame, formBevel(glassFrame, { width: 4 }), BRONZE, 2, 'panels', { cell: 16 }, { z: Z.PROP - 0.01, occ: 180 });
      // Frosted cold blue-slate glass pane
      surf.brush({ z: Z.PROP - 0.02, occ: 0 }).rect(1074, 88, 208, 116, BRINE[1]).rect(1080, 94, 196, 104, BRINE[2]);
      // Pale elongated five-finger handprint pressed on the outside of the fogged glass
      surf.brush({ z: Z.PROP - 0.03, occ: 0, emis: 64 })
        .rect(1168, 152, 26, 24, SALT[2])
        .rect(1166, 122, 4, 32, SALT[3])
        .rect(1173, 112, 4, 40, SALT[3])
        .rect(1180, 108, 4, 44, SALT[3])
        .rect(1187, 115, 4, 37, SALT[3])
        .rect(1195, 134, 4, 24, SALT[3]);
      surf.brush({ emis: 0 });
      // Brass fathom depth gauge beside window
      const gauge = shapeEllipse(1018, 148, 20, 20);
      putSurf(gauge, formRound({ box: boxOf(gauge), of: 'dome' }), BRONZE, 3, undefined, {}, { z: Z.PROP - 0.02, occ: 120 });
      surf.brush({ z: Z.PROP - 0.03, occ: 0, emis: 90 }).rect(1012, 142, 12, 12, GLOW[2]);
      surf.brush({ z: Z.PROP - 0.035, occ: 0, emis: 0 }).line(1018, 148, 1024, 142, RED[2], 1);

      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[490, 0, 20, 56], [960, 0, 22, 58]]);
    },
    setup({ stack, seed, W, H, camera }) {
      const wind = createWind({ x: -8, gust: 6, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [350, 232], w: 140, len: 80, speed: 9, spread: 0.45, sway: 4 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      life.add(createMarks({ go: shed({ path: (t, out) => { out[0] = 680 + Math.sin(t * 2.1) * 260; out[1] = 56; }, rate: 12, life: 2.2, speed: [8, 20], gravity: 18 }), colors: [STONE[3], SALT[2], GLOW[2]], alpha: 0.78 }));
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt) { life.update(dt, camera); },
        render(r, t) {
          life.draw(r.batch, 0, r.camera); life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const cx = r.camera.x, p = 1 + Math.sin(t * 1.2) * 0.05;
          if (cx < 620) {
            r.addLight({ name: 'door_spill', x: 256, y: 160, color: LIGHT_COLORS.brass, intensity: 1.6 * p, radius: 260, kind: 'spot', dir: Math.PI - 0.1, angle: 36, edge: 16, width: 26, scatter: 0.78, front: 22 });
            r.addLight({ name: 'cabin', x: 360, y: 146, color: LIGHT_COLORS.brass, intensity: 1.35 * p, radius: 225, kind: 'point', scatter: 0.55 });
          }
          if (cx > 260 && cx < 1050) {
            r.addLight({ name: 'shaft_lamp1', x: 640, y: 82, color: LIGHT_COLORS.lamp, intensity: 1.1, radius: 190, kind: 'point', scatter: 0.5 });
            r.addLight({ name: 'shaft_lamp2', x: 860, y: 92, color: LIGHT_COLORS.lamp, intensity: 1.0, radius: 185, kind: 'point', scatter: 0.5 });
          }
          if (cx > 680) {
            r.addLight({ name: 'hand_glow', x: 1178, y: 148, color: LIGHT_COLORS.tab, intensity: 1.15 * p, radius: 215, kind: 'point', soft: true, scatter: 0.62 });
            r.addLight({ name: 'gauge_l', x: 1018, y: 148, color: LIGHT_COLORS.brass, intensity: 0.85, radius: 120, kind: 'point', scatter: 0.45 });
          }
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 3: The Brine-Lit Terraces (paras 41..65) — Quartz Brine Tubes & Stepped Underground City
  // --------------------------------------------------------------------------
  3: {
    air: 'mist',
    keys: [{ u: 0, x: 0, y: 0 }, { u: 0.35, x: 320, y: 0 }, { u: 0.7, x: 680, y: 0 }, { u: 1, x: 960, y: 0 }],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 30);
      paintCavernStrata(bg2, stack, 'bg2', seed + 31);
      // Distant stepped subterranean terrace silhouettes on bg1
      for (let tier = 0; tier < 3; tier++) {
        const ty = 132 + tier * 36;
        bg1.rect(0, ty, bg1.w, bg1.h - ty, stack.tone('bg1', STONE[1 + (tier % 2)]));
        for (let bx = 18 + tier * 24; bx < bg1.w; bx += 78) {
          bg1.rect(bx, ty - 28, 42, 28, stack.tone('bg1', STONE[2]));
          bg1.brush({ emis: 65 }).rect(bx + 18, ty - 34, 4, 8, TAB_GLOW[2]);
          bg1.brush({ emis: 0 });
        }
      }
      paintVaultCeiling(surf, putSurf, 0, 40);

      // Stepped pale limestone terraces descending gently left -> right + windowless stone facades with copper pipes
      for (let i = 0; i < 6; i++) {
        const sx = i * 240, sy = 192 + i * 7;
        const step = shapeRect(sx, sy, 246, 270 - sy);
        putSurf(step, formBevel(step, { width: 2 }), STONE, 3, 'courses', { cell: 9, bond: 'ashlar' }, { z: Z.SURFACE, occ: 210 });
        // Windowless limestone building behind each terrace with copper roof pipe & brass speaker horn
        const bld = shapeRect(sx + 28, 72, 168, sy - 72);
        putSurf(bld, formBevel(bld, { width: 2 }), STONE, 2, 'courses', { cell: 10, bond: 'ashlar' }, { z: Z.WALL, occ: 0 });
        surf.brush({ z: Z.WALL - 0.02, occ: 100 }).rect(sx + 20, 68, 184, 5, BRONZE[3]).rect(sx + 104, 73, 10, 12, BRONZE[4]);
        // Recessed stone alcove niche (where figures count silently)
        surf.brush({ z: Z.WALL - 0.015, occ: 0 }).rect(sx + 88, sy - 58, 42, 58, SLATE[0]);
      }

      // Hanging glowing quartz brine tubes suspended from copper ceiling brackets!
      for (let qx = 120; qx < 1380; qx += 220) {
        surf.brush({ z: Z.PROP - 0.01, occ: 100 }).rect(qx + 5, 38, 2, 28, BRONZE[3]).rect(qx, 66, 12, 4, BRONZE[4]).rect(qx, 114, 12, 4, BRONZE[4]);
        surf.brush({ z: Z.PROP - 0.02, occ: 0, emis: 126 }).rect(qx + 2, 70, 8, 44, TAB_GLOW[2]).rect(qx + 4, 74, 4, 36, TAB_GLOW[3]);
        surf.brush({ emis: 0 });
      }
      // Subterranean brine river channel bed along bottom right
      const riverBed = shapeRect(720, 232, 720, 38);
      putSurf(riverBed, formFlat(), BRINE, 1, 'courses', { cell: 10 }, { z: Z.WALL + 0.02, occ: 0 });

      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[460, 0, 18, 54], [940, 0, 20, 52]]);
    },
    setup({ stack, seed, W, H, camera }) {
      const wind = createWind({ x: -6, gust: 5, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      const river = life.add(createMedium({ way: cut({ edge: [720, 232, 720], depth: 38, swell: { high: 0.5 }, clear: { tint: 'BRINE' }, net: { alpha: 0.16 }, mirror: { alpha: 0.48, depth: 56 } }), colors: BRINE }));
      const drip = life.add(createMedium({ way: fall({ from: [980, 44, 2], onto: river, rate: 1.6 }), colors: TAB_GLOW.slice(1), splash: 'ring' }));
      life.add(createLobes({ moves: rise({ from: [1080, 234], w: 220, len: 82, speed: 8, spread: 0.5, sway: 4 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 58 }); res.heading = 0;
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT) {
          life.update(dt, camera);
          for (let i = 0; i < drip.touched * 4; i += 4) river.touch(drip.touches[i], 232, 28, 2);
          res.set('stand'); res.pose.breath = Math.sin(simT * 1.4) * 1.1; res.pose.hands = [10, 26, 6, 24]; res.build();
        },
        render(r, t) {
          life.draw(r.batch, 0, r.camera);
          res.draw(r, 410, 200, Z.ACTOR, 'researcher');
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const cx = r.camera.x, p = 1 + Math.sin(t * 0.9) * 0.05;
          for (const qx of [126, 346, 566, 786, 1006, 1226]) {
            if (qx > cx - 220 && qx < cx + 700) {
              r.addLight({ name: `q_${qx}`, x: qx, y: 92, color: LIGHT_COLORS.tab, intensity: 1.2 * p, radius: 195, kind: 'point', scatter: 0.58 });
            }
          }
          if (cx < 720) {
            r.addLight({ name: 'head3', x: 416, y: 152, color: LIGHT_COLORS.head, intensity: 1.25, radius: 220, kind: 'spot', dir: 0.06 + Math.sin(t * 0.4) * 0.16, angle: 15, edge: 7, width: 4, scatter: 0.78, front: 16 });
          }
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 4: The Vat-House and the Serial Plate (paras 66..88) — Grand Conservatory & Amber Vats (14,210)
  // --------------------------------------------------------------------------
  4: {
    air: 'dust',
    keys: [{ u: 0, x: 0, y: 0 }, { u: 0.36, x: 340, y: 0 }, { u: 0.72, x: 700, y: 0 }, { u: 1, x: 960, y: 0 }],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 40);
      paintCavernStrata(bg2, stack, 'bg2', seed + 41);
      paintCorridorBackdrop(bg1, stack, seed + 42);
      paintVaultCeiling(surf, putSurf, 0, 46);

      // Domed Grand Conservatory back wall + stone floor
      const back = shapeRect(0, 44, 1440, 186);
      putSurf(back, formRound({ box: boxOf(back), of: 'cylinderX', bands: 4 }), STONE, 2, 'courses', { cell: 12, bond: 'ashlar' }, { z: Z.WALL, occ: 0 });
      const floor = shapeRect(0, 226, 1440, 44);
      putSurf(floor, formPlane({ origin: [0, 234], pitch: 58, horizon: 135 }), SLATE, 2, 'tiles', { cell: 14 }, { z: Z.SURFACE, occ: 220 });

      // Row of tall glowing amber glass suspension vats with bronze caps, filter pipes & mechanical brass counters!
      for (let i = 0; i < 6; i++) {
        const vx = 120 + i * 214;
        const isCallum = i === 4; // Vat #14,210
        // Bronze base pedestal & upper collar
        const base = shapeRect(vx - 6, 206, 84, 22);
        putSurf(base, formBevel(base, { width: 2 }), BRONZE, 2, 'panels', { cell: 12 }, { z: Z.PROP, occ: 180 });
        const cap = shapeRect(vx - 6, 68, 84, 16);
        putSurf(cap, formBevel(cap, { width: 2 }), BRONZE, 3, 'panels', { cell: 12 }, { z: Z.PROP, occ: 180 });
        // Mechanical serial counter plate above vat
        surf.brush({ z: Z.PROP - 0.02, occ: 80 }).rect(vx + 12, 54, 48, 12, SLATE[2]).rect(vx + 15, 56, 42, 8, SLATE[0]);
        surf.brush({ z: Z.PROP - 0.025, occ: 0, emis: isCallum ? 120 : 75 }).rect(vx + 18, 58, 36, 4, GLOW[isCallum ? 3 : 1]);
        // Warm amber fluid glass cylinder
        surf.brush({ z: Z.PROP - 0.015, occ: 0, emis: isCallum ? 116 : 96 }).rect(vx, 84, 72, 122, GLOW[1]).rect(vx + 8, 88, 56, 114, GLOW[2]);
        // Suspended tranquil silhouette floating inside vat
        surf.brush({ z: Z.PROP - 0.022, occ: 0, emis: 0 })
          .rect(vx + 28, 108, 14, 15, BRONZE[0])   // head
          .rect(vx + 24, 124, 22, 34, BRONZE[0])   // torso
          .rect(vx + 25, 158, 8, 28, BRONZE[0])    // left leg
          .rect(vx + 37, 158, 8, 28, BRONZE[0]);   // right leg
        // Vertical bronze glass ribs & overhead filter conduit
        surf.brush({ z: Z.PROP - 0.03, occ: 100 }).rect(vx, 84, 3, 122, BRONZE[3]).rect(vx + 69, 84, 3, 122, BRONZE[3]).rect(vx + 34, 44, 4, 24, BRONZE[2]);
      }

      // Tall brass waterwheel lanterns between vats
      for (let lx = 64; lx < 1400; lx += 214) {
        const post = shapeRect(lx, 118, 6, 110);
        putSurf(post, formRound({ box: boxOf(post), of: 'cylinder' }), BRONZE, 2, 'streaks', { cell: 6 }, { z: Z.PROP - 0.01, occ: 120 });
        surf.brush({ z: Z.PROP - 0.02, occ: 0, emis: 128 }).rect(lx - 2, 104, 10, 14, GLOW[4]);
        surf.brush({ emis: 0 });
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[480, 0, 18, 52], [950, 0, 18, 52]]);
    },
    setup({ stack, seed, W, H, camera }) {
      const wind = createWind({ x: 4, gust: 3, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      // Slow rising bubbles & dust motes inside the Conservatory hall
      life.add(createMarks({ go: shed({ path: (t, out) => { out[0] = 156 + (Math.floor(t * 7) % 6) * 214 + Math.sin(t * 9) * 20; out[1] = 200; }, rate: 16, life: 2.6, speed: [12, 24], gravity: -14 }), colors: [GLOW[2], GLOW[3], GLOW[4]], alpha: 0.8 }));
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt) { life.update(dt, camera); },
        render(r, t) {
          life.draw(r.batch, 0, r.camera); life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const cx = r.camera.x, p = 1 + Math.sin(t * 1.1) * 0.05;
          for (const lx of [67, 281, 495, 709, 923, 1137, 1351]) {
            if (lx > cx - 220 && lx < cx + 700) {
              r.addLight({ name: `l_${lx}`, x: lx, y: 112, color: LIGHT_COLORS.brass, intensity: 1.3 * p, radius: 215, kind: 'point', scatter: 0.56 });
            }
          }
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 5: The Ceramic Wardens (paras 89..121) — Hard Amber Alarm, Iron Catwalk, Two White-Ceramic Wardens
  // --------------------------------------------------------------------------
  5: {
    air: 'smoke',
    keys: [{ u: 0, x: 0, y: 0 }, { u: 0.35, x: 340, y: 0 }, { u: 0.72, x: 700, y: 0 }, { u: 1, x: 960, y: 0 }],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 50);
      paintCavernStrata(bg2, stack, 'bg2', seed + 51);
      paintCorridorBackdrop(bg1, stack, seed + 52);
      paintVaultCeiling(surf, putSurf, 0, 42);

      // Stone passage wall + upper iron catwalk & ladder
      const wall = shapeRect(0, 42, 1440, 190);
      putSurf(wall, formFlat(), STONE, 2, 'courses', { cell: 11, bond: 'ashlar' }, { z: Z.WALL, occ: 0 });
      // Upper iron catwalk deck (y = 104) & vertical ladder at x = 448
      const catwalk = shapeRect(0, 102, 920, 8);
      putSurf(catwalk, formBevel(catwalk, { width: 1 }), SLATE, 3, 'panels', { cell: 10 }, { z: Z.PROP - 0.01, occ: 180 });
      surf.brush({ z: Z.PROP - 0.01, occ: 100 });
      for (let rx = 16; rx < 910; rx += 32) surf.rect(rx, 84, 2, 18, SLATE[3]);
      surf.rect(0, 84, 920, 2, SLATE[4]);
      // Ladder rungs down from catwalk
      surf.rect(444, 106, 2, 124, SLATE[4]).rect(462, 106, 2, 124, SLATE[4]);
      for (let ry = 114; ry < 228; ry += 12) surf.rect(446, ry, 16, 2, SLATE[3]);

      // Flooded passage bed (y = 230..270)
      const bed = shapeRect(0, 230, 1440, 40);
      putSurf(bed, formFlat(), BRINE, 1, 'courses', { cell: 10 }, { z: Z.WALL + 0.02, occ: 0 });

      // Heavy bronze containment gate & spoked locking wheel on right (x = 1120..1240)
      const gate = shapeRect(1126, 68, 104, 162);
      putSurf(gate, formBevel(gate, { width: 4 }), BRONZE, 2, 'panels', { cell: 18 }, { z: Z.PROP - 0.02, occ: 210 });
      const wheel = shapeEllipse(1178, 152, 22, 22);
      putSurf(wheel, formRound({ box: boxOf(wheel), of: 'dome' }), BRONZE, 4, undefined, {}, { z: Z.PROP - 0.03, occ: 160 });
      // Jammed carbine rifle wedged through the bronze wheel spokes
      surf.brush({ z: Z.PROP - 0.04, occ: 120 }).line(1144, 174, 1212, 130, SLATE[4], 3);

      // Amber warning ceiling lamps
      for (let ax = 160; ax < 1360; ax += 280) {
        surf.brush({ z: Z.PROP - 0.02, occ: 80 }).rect(ax - 8, 42, 16, 6, SLATE[3]);
        surf.brush({ z: Z.PROP - 0.025, occ: 0, emis: 128 }).rect(ax - 5, 48, 10, 5, RED[3]);
        surf.brush({ emis: 0 });
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[510, 0, 18, 54], [990, 0, 20, 54]]);
    },
    setup({ stack, seed, W, H, camera }) {
      const wind = createWind({ x: -10, gust: 8, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createMedium({ way: cut({ edge: [0, 230, 1440], depth: 40, swell: { high: 0.55 }, clear: { tint: 'BRINE' }, net: { alpha: 0.14 }, mirror: { alpha: 0.42, depth: 50 } }), colors: BRINE }));
      // Two tall white-ceramic brass-horned Wardens advancing slowly
      const w1 = createBody({ built: onTwo(), row: WARDEN_ROW, size: 78 }); w1.heading = 0;
      const w2 = createBody({ built: onTwo(), row: WARDEN_ROW, size: 76 }); w2.heading = 0;
      // Trailing heavy canvas pressure hoses
      life.add(createThreads({ held: strung({ from: [460, 224], to: [630, 214], sag: 14 }), colors: [TARP[1], TARP[2], TARP[3]], wind: 0.2 }));
      life.add(createThreads({ held: strung({ from: [540, 226], to: [720, 216], sag: 12 }), colors: [TARP[1], TARP[2], TARP[3]], wind: 0.2 }));
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT) {
          life.update(dt, camera);
          w1.set('stand'); w1.pose.breath = Math.sin(simT * 0.9) * 0.8; w1.pose.bow = 0.06; w1.build();
          w2.set('stand'); w2.pose.breath = Math.sin(simT * 0.9 + 1.5) * 0.8; w2.pose.bow = 0.05; w2.build();
        },
        render(r, t) {
          life.draw(r.batch, 0, r.camera);
          w1.draw(r, 640, 230, Z.ACTOR, 'warden1');
          w2.draw(r, 736, 230, Z.ACTOR, 'warden2');
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const cx = r.camera.x, alarm = 0.72 + 0.28 * Math.sin(t * 2.4);
          for (const ax of [160, 440, 720, 1000, 1280]) {
            if (ax > cx - 220 && ax < cx + 700) {
              r.addLight({ name: `al_${ax}`, x: ax, y: 54, color: LIGHT_COLORS.amber, intensity: 1.4 * alarm, radius: 220, kind: 'spot', dir: Math.PI * 0.5, angle: 44, edge: 18, width: 10, scatter: 0.68, front: 12 });
            }
          }
          if (cx > 680) {
            r.addLight({ name: 'gate_red', x: 1178, y: 148, color: LIGHT_COLORS.red, intensity: 0.85, radius: 150, kind: 'point', scatter: 0.45 });
          }
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 6: The Weir-Keeper's Ledger (paras 122..141) — Hydraulic Organ Vault & Mercury City Map
  // --------------------------------------------------------------------------
  6: {
    air: 'mist',
    keys: [{ u: 0, x: 0, y: 0 }, { u: 0.36, x: 340, y: 0 }, { u: 0.72, x: 700, y: 0 }, { u: 1, x: 960, y: 0 }],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 60);
      paintCavernStrata(bg2, stack, 'bg2', seed + 61);
      paintCavernStrata(bg1, stack, 'bg1', seed + 62);
      paintVaultCeiling(surf, putSurf, 0, 38);

      const wall = shapeRect(0, 38, 1440, 180);
      putSurf(wall, formRound({ box: boxOf(wall), of: 'cylinderX', bands: 4 }), STONE, 1, 'courses', { cell: 12, bond: 'ashlar' }, { z: Z.WALL, occ: 0 });

      // Towering bronze hydraulic organ pipes of the Weir-Keeper (left & center)
      for (let px = 48; px < 920; px += 26) {
        const ph = 90 + Math.floor(hash2(px, 61, seed) * 78);
        const pipe = shapeRect(px, 214 - ph, 14, ph);
        putSurf(pipe, formRound({ box: boxOf(pipe), of: 'cylinder' }), BRONZE, 2 + (px % 2), 'streaks', { cell: 6 }, { z: Z.PROP, occ: 160 });
      }
      // Deep flooded chamber floor (waist-deep dark water y = 212..270)
      const bed = shapeRect(0, 212, 1440, 58);
      putSurf(bed, formFlat(), BRINE, 0, 'courses', { cell: 12 }, { z: Z.WALL + 0.02, occ: 0 });

      // Hero Zone 3 (x = 1020..1360): Glowing Mercury-Lens Optical Projector displaying the City Map with Red Dots!
      const lensRing = shapeEllipse(1190, 134, 78, 66);
      putSurf(lensRing, formRound({ box: boxOf(lensRing), of: 'dome' }), BRONZE, 3, undefined, {}, { z: Z.PROP - 0.01, occ: 180 });
      const lensPool = shapeEllipse(1190, 134, 66, 54);
      surf.brush({ z: Z.PROP - 0.02, occ: 0, emis: 105 });
      for (let dy = -52; dy <= 52; dy++) {
        const hw = Math.round(64 * Math.sqrt(Math.max(0, 1 - (dy * dy) / (54 * 54))));
        surf.rect(1190 - hw, 134 + dy, hw * 2, 1, TAB_GLOW[1]);
      }
      // Pale glowing street grid & river bend inside the mercury lens
      surf.brush({ z: Z.PROP - 0.025, occ: 0, emis: 120 });
      for (let gy = 98; gy <= 170; gy += 14) surf.rect(1140, gy, 100, 1, TAB_GLOW[3]);
      for (let gx = 1146; gx <= 1236; gx += 18) surf.rect(gx, 92, 1, 84, TAB_GLOW[3]);
      // Dozens of crimson vault dots beneath the city streets
      surf.brush({ z: Z.PROP - 0.03, occ: 0, emis: 135 });
      for (const [dx, dy] of [[1158, 112], [1182, 126], [1204, 118], [1170, 144], [1214, 142], [1192, 158], [1152, 138], [1226, 128]]) {
        surf.rect(dx, dy, 4, 4, RED[3]);
      }
      surf.brush({ emis: 0 });
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[490, 0, 18, 52], [960, 0, 20, 52]]);
    },
    setup({ stack, seed, W, H, camera }) {
      const wind = createWind({ x: -5, gust: 4, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createMedium({ way: cut({ edge: [0, 212, 1440], depth: 58, swell: { high: 0.45 }, clear: { tint: 'BRINE' }, net: { alpha: 0.14 }, mirror: { alpha: 0.52, depth: 62 } }), colors: BRINE }));
      life.add(createLobes({ moves: rise({ from: [1190, 214], w: 160, len: 76, speed: 7, spread: 0.45, sway: 4 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt) { life.update(dt, camera); },
        render(r, t) {
          life.draw(r.batch, 0, r.camera); life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const cx = r.camera.x, p = 1 + Math.sin(t * 0.85) * 0.06;
          if (cx < 720) {
            r.addLight({ name: 'org1', x: 240, y: 120, color: LIGHT_COLORS.brass, intensity: 1.15 * p, radius: 220, kind: 'point', scatter: 0.55 });
            r.addLight({ name: 'org2', x: 580, y: 126, color: LIGHT_COLORS.brass, intensity: 1.15 * p, radius: 220, kind: 'point', scatter: 0.55 });
          }
          if (cx > 560) {
            r.addLight({ name: 'merc_glow', x: 1190, y: 134, color: LIGHT_COLORS.tab, intensity: 1.55 * p, radius: 255, kind: 'point', scatter: 0.68 });
            r.addLight({ name: 'dot_pulse', x: 1190, y: 134, color: LIGHT_COLORS.red, intensity: 0.55 * (0.6 + 0.4 * Math.sin(t * 2.2)), radius: 130, kind: 'point', soft: true, gi: 0.35 });
          }
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 7: The Bleed-Valve and the Second Knock (paras 142..157) — Steam Escape -> Quiet Concrete Room & Glass
  // --------------------------------------------------------------------------
  7: {
    air: 'smoke',
    keys: [{ u: 0, x: 0, y: 0 }, { u: 0.4, x: 380, y: 0 }, { u: 0.78, x: 840, y: 0 }, { u: 1, x: 960, y: 0 }],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 70);
      paintCavernStrata(bg2, stack, 'bg2', seed + 71);
      paintCorridorBackdrop(bg1, stack, seed + 72);

      // Left (0..620): Ruptured bronze bleed-valve & fractured pipe gallery
      const vault = shapeRect(0, 32, 660, 198);
      putSurf(vault, formFlat(), STONE, 2, 'courses', { cell: 11, bond: 'ashlar' }, { z: Z.WALL, occ: 0 });
      const valve = shapeEllipse(240, 146, 26, 26);
      putSurf(valve, formRound({ box: boxOf(valve), of: 'dome' }), BRONZE, 3, undefined, {}, { z: Z.PROP, occ: 180 });
      surf.brush({ z: Z.PROP - 0.01, occ: 160 }).rect(0, 140, 620, 12, BRONZE[2]);
      const floorL = shapeRect(0, 224, 660, 46);
      putSurf(floorL, formPlane({ origin: [0, 232], pitch: 58, horizon: 135 }), STONE, 2, 'courses', { cell: 10 }, { z: Z.SURFACE, occ: 220 });

      // Right (660..1440): Quiet dark bare concrete room — archivist desk + empty drinking glass on bare concrete floor!
      const wallR = shapeRect(660, 0, 780, 224);
      putSurf(wallR, formFlat(), SLATE, 1, 'panels', { cell: 24 }, { z: Z.WALL, occ: 0 });
      const floorR = shapeRect(660, 224, 780, 46);
      putSurf(floorR, formPlane({ origin: [660, 234], pitch: 58, horizon: 135 }), STONE, 2, 'panels', { cell: 16 }, { z: Z.SURFACE, occ: 220 });
      // Dark tall apartment window on right showing cold night rain sky
      surf.brush({ z: Z.WALL - 0.015, occ: 0 }).rect(1224, 48, 86, 122, SLATE[0]);
      surf.brush({ z: Z.WALL - 0.02, occ: 80 }).rect(1222, 46, 90, 4, SLATE[3]).rect(1222, 168, 90, 4, SLATE[3]).rect(1265, 48, 4, 122, SLATE[2]);
      // Archivist desk with banker's lamp & folded napkin
      paintArchiveDesk(surf, putSurf, { x: 820, floorY: 224 });
      // Final iconic hero prop: Empty glass resting upside-down on the bare concrete floor (x = 1152, y = 210)
      surf.brush({ z: Z.PROP - 0.02, occ: 40 })
        .rect(1148, 206, 14, 18, BRINE[3])
        .rect(1150, 208, 10, 14, BRINE[1])
        .rect(1149, 206, 12, 2, SALT[3])
        .rect(1149, 222, 12, 2, SALT[2]);
      // Faint hairline crack in the bare concrete beneath the glass
      surf.brush({ z: Z.SURFACE - 0.01, occ: 0 }).line(1134, 225, 1155, 228, SLATE[0], 1).line(1155, 228, 1178, 226, SLATE[0], 1);

      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[648, 0, 24, 270]]); // clean doorway transition pillar between underground & room!
    },
    setup({ app, stack, duration, seed, W, H, camera }) {
      const wind = createWind({ x: -12, gust: 10, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      // Violent steam jet escaping the ruptured bleed-valve on the left
      life.add(createLobes({ moves: rise({ from: [246, 134], dir: -55, len: 130, speed: 34, spread: 0.65, sway: 6 }), look: veil({ ramp: 'MIST' }), colors: [SALT[2], MIST[3], MIST[1]] }));
      life.add(createLobes({ moves: rise({ from: [420, 150], dir: -90, len: 95, speed: 24, spread: 0.5, sway: 5 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt) { life.update(dt, camera); },
        render(r, t) {
          // Final three-beat knock rising through the bare concrete floor beneath the glass!
          const k = knockEnv(t, duration, [0.84, 0.89, 0.94]);
          app.renderer.setScreenShake(Math.abs(k) > 0.04 ? Math.round(k * 1.4) : 0, Math.abs(k) > 0.04 ? Math.round(k * 1.1) : 0);
          life.draw(r.batch, 0, r.camera); life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const cx = r.camera.x;
          if (cx < 660) {
            r.addLight({ name: 'valve_amber', x: 240, y: 146, color: LIGHT_COLORS.amber, intensity: 1.55, radius: 245, kind: 'point', scatter: 0.72 });
            r.addLight({ name: 'escape_lamp', x: 520, y: 92, color: LIGHT_COLORS.lamp, intensity: 1.15, radius: 195, kind: 'point', scatter: 0.55 });
          }
          if (cx > 420) {
            // Warm banker's lamp on the archivist desk
            r.addLight({ name: 'desk_lamp', x: 891, y: 172, color: LIGHT_COLORS.brass, intensity: 1.35, radius: 215, kind: 'spot', dir: Math.PI * 0.5, angle: 48, edge: 20, width: 10, scatter: 0.58, front: 10 });
          }
          if (cx > 680) {
            // Cold moonlight slant from the window onto the empty glass on the bare concrete floor
            r.addLight({ name: 'window_moon', x: 1265, y: 88, color: LIGHT_COLORS.key, intensity: 1.25, radius: 255, kind: 'spot', dir: Math.PI * 0.72, angle: 34, edge: 16, width: 42, scatter: 0.62, front: 16 });
          }
        },
      };
    },
  },
};

const spec = CHAPTERS[CH];
await createMysteryFilm({
  width: 480,
  height: 270,
  worldW: 1440,
  worldH: 270,
  duration: 24,
  seed: 7114 + CH * 100,
  envOverrides: { air: spec.air },
  extraRamps: CH === 5 ? Object.values(WARDEN_ROW.colors) : [],
  cameraKeys: spec.keys,
  paintWorld: spec.paint,
  setupScene: spec.setup,
});
