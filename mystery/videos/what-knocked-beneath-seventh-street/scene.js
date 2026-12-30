// @ts-check
// Miya's Exit Interview — Episode 1: "What Knocked Beneath Seventh Street"
// Upgraded 7-chapter Cinema Multi-Shot + SCP Horror Pixelcore Worlds (?ch=1..7)
// Eliminates monotonous L->R slow pans & pixel judder via:
//   - Multi-shot editing ('hold' | 'follow' | 'pov' | 'vertical' | 'horror') with crisp 0.22s dark cuts
//   - Protagonist walk/follow & reverse-flee tracking at natural smooth speed (>=24 px/s)
//   - 1st-person handheld flashlight POV sweeping dark anomalies
//   - Genuine vertical shaft descent in Ch2 (worldH = 540)
//   - SCP horror entities in every chapter (reaching pale hands, watcher eyes, shadow stalker,
//     awakening vat specimen, towering Ceramic Wardens with glowing brass horns)

import {
  Z, bakeOcclusion, hash2, shapeRect, shapePoly, shapeEllipse,
  formFlat, formBevel, formRelief, formRound, formPlane, patternOf, paintSurface,
  createWind, createLife,
} from '../../pixelcore/engine/pixelcore.js';
import { createMarks } from '../../pixelcore/engine/marks.js';
import { falling } from '../../pixelcore/engine/marks/falling.js';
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
import {
  drawWatcherEyes, drawShadowStalker, drawReachingHands,
  drawVatSpecimen, drawWardenClose, addPovFlashlight, drawShotCutFade,
} from '../../pixelcore/sets/horror.js';
import { createMysteryFilm } from '../../pixelcore/sets/film.js';

const params = new URLSearchParams(globalThis.location?.search ?? '');
const CH = Math.max(1, Math.min(7, Number(params.get('ch')) || 1));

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
    if (fx < fg.w && fy < fg.h) {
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

function poseResearcher(res, simT, shot) {
  const walking = Boolean(shot && shot.walking);
  const dir = shot ? shot.dir : 1;
  res.heading = dir >= 0 ? 0 : Math.PI;
  if (walking && shot.actorX !== null) {
    // Ground-locked stride: 1 full 2-step walk cycle = 58px of travel for a 62px tall person (~0.9 step/s)
    const stridePx = 58;
    const dist = dir >= 0 ? shot.actorX : -shot.actorX;
    const stride = (((dist % stridePx) + stridePx) % stridePx) / stridePx;
    res.set('walk', stride);
    res.pose.bow = 0.06;
    res.pose.nod = Math.sin(stride * Math.PI * 2) * 0.04;
  } else {
    res.set('stand');
    res.pose.breath = Math.sin(simT * 1.6) * 1.2;
    res.pose.bow = 0.07;
    res.pose.nod = -0.04 + Math.sin(simT * 0.65) * 0.14;
    res.pose.hands = [11, 27, 7, 24];
  }
  res.build();
}

function addActorFlashlight(r, ax, ay, dir, t, flicker = 1.0) {
  const aim = dir >= 0 ? 0.08 + Math.sin(t * 0.9) * 0.12 : Math.PI - 0.08 - Math.sin(t * 0.9) * 0.12;
  r.addLight({
    name: 'actor_torch',
    x: ax + dir * 10,
    y: ay - 30,
    color: [1.0, 0.94, 0.80],
    intensity: 2.35 * flicker,
    radius: 260,
    kind: 'spot',
    dir: aim,
    angle: 22,
    edge: 10,
    width: 4,
    scatter: 0.68,
    front: 8,
  });
}

// ============================================================================
// CHAPTER DEFINITIONS (1..7) — Multi-Shot Cinema + SCP Horror
// ============================================================================
const CHAPTERS = {
  // --------------------------------------------------------------------------
  // CH 1: The Blast-Cap at Seventh Street (paras 1..20)
  // Shots: Locked rain street -> Protagonist walks into trench -> 1st-person POV
  //        on blast-cap crack + reaching pale fingers -> Reverse horror eyes in dark
  // --------------------------------------------------------------------------
  1: {
    air: 'rain',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.12, type: 'hold',   x0: 0,   y0: 0, actorX0: 156, dir: 1, zoom: 1.0 },
      { u0: 0.12, u1: 0.30, type: 'follow', x0: 80,  y0: 0, actorX0: 156, actorX1: 450, speed: 26 },
      { u0: 0.30, u1: 0.46, type: 'follow', x0: 360, y0: 0, actorX0: 450, actorX1: 720, speed: 24 },
      { u0: 0.46, u1: 0.62, type: 'pov',    x0: 930, y0: 0, focusX: 0.42, focusY: 0.52 },
      { u0: 0.62, u1: 0.76, type: 'pov',    x0: 950, y0: 0, zoom: 2.0, focusX: 0.36, focusY: 0.52 }, // Tight 8x close-up on reaching pale fingers!
      { u0: 0.76, u1: 0.88, type: 'horror', x0: 440, y0: 0, actorX0: 640, dir: -1, zoom: 1.0 },
      { u0: 0.88, u1: 1.00, type: 'horror', x0: 440, y0: 0, actorX0: 640, dir: -1, zoom: 2.0, focusX: 0.34, focusY: 0.58 }, // Tight close-up on culvert Shadow Stalker!
    ],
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

      // Massive concrete blast-cap wall (x: 948..1440) with deep vertical fracture & brass speaking tube
      const blast = shapeRect(948, 22, 492, 248);
      putSurf(blast, formRelief({ shape: blast, round: 6, bumps: [[0.06, 12]], seed: 111 }), STONE, 2, 'panels', { cell: 20 }, { z: Z.WALL, occ: 0 });
      const ledge = shapeRect(948, 222, 492, 48);
      putSurf(ledge, formBevel(ledge, { width: 2 }), STONE, 2, 'courses', { cell: 10, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      // Deep dark fissure where pale fingers emerge during POV shot
      surf.brush({ z: Z.WALL - 0.02, occ: 0 })
        .rect(1098, 72, 10, 148, SLATE[0])
        .line(1096, 62, 1102, 222, SLATE[0], 2)
        .line(1108, 78, 1106, 222, SALT[2], 1);
      const tube = shapeRect(1210, 142, 44, 12);
      putSurf(tube, formRound({ box: boxOf(tube), of: 'cylinderX', bands: 4 }), BRONZE, 3, 'panels', { cell: 10 }, { z: Z.PROP - 0.01, occ: 140 });
      surf.brush({ z: Z.PROP - 0.02, occ: 0 }).rect(1250, 138, 10, 20, BRONZE[4]).rect(1254, 140, 5, 16, SLATE[0]);
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[548, 0, 18, 62], [1010, 0, 22, 56]]);
    },
    setup({ app, stack, duration, seed, W, H, camera }) {
      const wind = createWind({ x: -16, gust: 14, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      const brine = life.add(createMedium({ way: cut({ edge: [468, 232, 480], depth: 38, swell: { high: 0.45 }, clear: { tint: 'BRINE' }, net: { alpha: 0.14 }, mirror: { alpha: 0.46, depth: 56 } }), colors: BRINE }));
      const drip = life.add(createMedium({ way: fall({ from: [534, 72, 2], onto: brine, rate: 2.0 }), colors: RAIN.slice(1), splash: 'ring' }));
      life.add(createMarks({ go: falling({ count: 145, speed: [240, 310], angle: 100, len: [6, 11], wind: 28, splash: 'crown', water: brine, zones: [{ box: [256, 62, 286, 168], alpha: 0.18 }] }), look: 'streak', colors: RAIN, alpha: 0.72, air: 'rain' }));
      life.add(createLobes({ moves: rise({ from: [1258, 148], dir: 0, len: 54, speed: 12, sway: 3 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const bLine1 = life.add(createThreads({ held: strung({ from: [398, 66], to: [670, 82], sag: 18 }), colors: SLATE.slice(0, 4), wind: 0.35 }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      const p1 = [0, 0];
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          for (let i = 0; i < drip.touched * 4; i += 4) brine.touch(drip.touches[i], 232, 34, 2);
          poseResearcher(res, simT, shot);
        },
        render(r, t, shot) {
          const k = knockEnv(t, duration, [0.58, 0.62, 0.66, 0.88]);
          app.renderer.setScreenShake(Math.abs(k) > 0.04 ? Math.round(k * 1.8) : 0, Math.abs(k) > 0.04 ? Math.round(k * 1.2) : 0);
          life.draw(r.batch, 0, r.camera);
          if (shot.actorX !== null && shot.type !== 'pov') {
            const groundY = shot.actorX < 440 ? 208 : 232;
            res.draw(r, Math.round(shot.actorX), groundY, Z.ACTOR, 'researcher');
            addActorFlashlight(r, Math.round(shot.actorX), groundY, shot.dir, t);
          }
          // SCP HORROR BEATS:
          if (shot.type === 'pov') {
            // 1st-person flashlight sweeps from fissure -> speaking tube -> back to fissure where pale hands emerge!
            const sweepX = 0.36 + 0.32 * Math.sin(shot.localU * Math.PI * 1.8);
            const sweepY = 0.48 + 0.08 * Math.cos(shot.localU * Math.PI * 2.2);
            const flicker = Math.sin(t * 29) > 0.94 ? 0.35 : 1.0;
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX, sweepY, strength: 3.4, angle: 24, flicker });
            if (shot.localU > 0.25) {
              drawReachingHands(r, 1106, 134, t, { count: 2, reach: Math.min(1, (shot.localU - 0.25) * 2.5), dir: 1 });
              drawWatcherEyes(r, 1103, 118, t, { pairs: 1, red: false, alpha: Math.min(1, (shot.localU - 0.35) * 2) });
            }
          } else if (shot.type === 'horror') {
            // Protagonist turns back: tall Shadow Stalker stands in the dark culvert mouth, stepping closer on bulb flickers!
            const blink = Math.sin(t * 7.5) > 0.85 ? 0.15 : 1.0;
            const step = shot.localU < 0.45 ? 0.25 : shot.localU < 0.78 ? 0.55 : 0.85;
            drawShadowStalker(r, 512 + Math.round(step * 42), 232, t, { scale: 1.08, proximity: step, redEyes: shot.localU > 0.75 });
            drawWatcherEyes(r, 476, 178, t, { pairs: 2, spread: 26, red: false, alpha: 0.85 });
            r.addLight({ name: 'trench_flicker', x: 580, y: 88, color: LIGHT_COLORS.lamp, intensity: 1.2 * blink, radius: 220, kind: 'point', scatter: 0.62 });
          }
          bLine1.at(0.52, p1);
          r.batch.style({ z: Z.PROP - 0.02, occ: 0, emis: 120 }).rect(Math.round(p1[0]) - 1, Math.round(p1[1]) + 2, 3, 4, GLOW[3]);
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          if (r.camera.x < 460) {
            r.addLight({ name: 'streetlamp', x: 64, y: 74, color: LIGHT_COLORS.lamp, intensity: 1.55, radius: 250, kind: 'spot', dir: Math.PI * 0.52, angle: 34, edge: 16, width: 12, scatter: 0.62, front: 12 });
            r.addLight({ name: 'floodlight', x: 350, y: 122, color: LIGHT_COLORS.key, intensity: 1.65, radius: 265, kind: 'spot', dir: 0.28, angle: 26, edge: 12, width: 10, scatter: 0.65, front: 12 });
          }
          if (r.camera.x > 160 && r.camera.x < 960) {
            r.addLight({ name: 'culvert_glow', x: 840, y: 148, color: LIGHT_COLORS.brine, intensity: 1.05, radius: 210, kind: 'point', scatter: 0.58 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 2: Forty Degrees Below Bedrock (paras 21..42) — TRUE VERTICAL SHAFT (worldH=540)!
  // Shots: Blast-cap breach hold -> Vertical funicular descent (TOP -> BOTTOM)
  //        -> Horror close-up: frosted glass handprint & pale eyes outside the car!
  // --------------------------------------------------------------------------
  2: {
    air: 'mist',
    worldW: 960,
    worldH: 540,
    shots: [
      { u0: 0.00, u1: 0.14, type: 'hold',     x0: 0,   y0: 0,   actorX0: 170, dir: 1, zoom: 1.0 },
      { u0: 0.14, u1: 0.36, type: 'vertical', x0: 240, y0: 0,   x1: 240, y1: 150, speed: 24 },
      { u0: 0.36, u1: 0.58, type: 'vertical', x0: 240, y0: 150, x1: 240, y1: 270, speed: 24, zoom: 1.5, focusX: 0.44, focusY: 0.48 }, // Medium close-up passing shaft stalker!
      { u0: 0.58, u1: 0.72, type: 'horror',   x0: 240, y0: 270, zoom: 1.0 },
      { u0: 0.72, u1: 0.84, type: 'horror',   x0: 240, y0: 270, zoom: 2.0, focusX: 0.56, focusY: 0.52 }, // Tight 8x close-up on frosted glass hands & stalker!
      { u0: 0.84, u1: 1.00, type: 'follow',   x0: 440, y0: 270, actorX0: 540, actorX1: 860, speed: 25 },
    ],
    paint({ layers: L }, { stack, seed, worldW, worldH }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 20);
      paintCavernStrata(bg2, stack, 'bg2', seed + 21, { x0: 0, x1: bg2.w });
      paintCavernStrata(bg1, stack, 'bg1', seed + 22, { x0: 0, x1: bg1.w });

      // Upper station landing (y: 0..230, x: 0..320)
      const upperFloor = shapeRect(0, 210, 320, 42);
      putSurf(upperFloor, formBevel(upperFloor, { width: 2 }), STONE, 2, 'courses', { cell: 12, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      // Deep vertical rock shaft walls (x: 240..720, y: 0..540)
      const leftWall = shapeRect(240, 0, 128, worldH);
      const rightWall = shapeRect(592, 0, 128, worldH);
      putSurf(leftWall, formRelief({ shape: leftWall, round: 5, bumps: [[0.06, 14]], seed: 201 }), STONE, 1, 'courses', { cell: 16, bond: 'ashlar' }, { z: Z.WALL, occ: 180 });
      putSurf(rightWall, formRelief({ shape: rightWall, round: 5, bumps: [[0.06, 14]], seed: 202 }), STONE, 1, 'courses', { cell: 16, bond: 'ashlar' }, { z: Z.WALL, occ: 180 });
      // Dark shaft void & vertical iron rails + depth markers every 60px
      surf.brush({ z: Z.WALL + 0.04, occ: 0 }).rect(368, 0, 224, worldH, SLATE[0]);
      for (let y = 16; y < worldH; y += 54) {
        surf.brush({ z: Z.PROP, occ: 120 }).rect(368, y, 224, 5, TIMBER[1]).rect(394, 0, 4, worldH, BRONZE[2]).rect(562, 0, 4, worldH, BRONZE[2]);
        surf.brush({ z: Z.PROP - 0.01, occ: 0 }).rect(352, y + 6, 12, 6, SALT[2]);
      }
      // Lower cavern landing (y: 470..540, x: 480..960)
      const lowFloor = shapeRect(480, 488, 480, 52);
      putSurf(lowFloor, formBevel(lowFloor, { width: 2 }), STONE, 2, 'courses', { cell: 12, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[0, 0, 20, 74], [936, 270, 24, 90]]);
    },
    setup({ app, stack, duration, seed, W, H, camera }) {
      const wind = createWind({ x: 0, y: -14, gust: 8, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [480, 510], dir: -90, len: 180, speed: 18, sway: 5 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 60 });
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseResearcher(res, simT, shot);
        },
        render(r, t, shot) {
          const k = knockEnv(t, duration, [0.68, 0.73, 0.77]);
          app.renderer.setScreenShake(Math.abs(k) > 0.04 ? Math.round(k * 2.0) : 0, Math.abs(k) > 0.04 ? Math.round(k * 1.4) : 0);
          life.draw(r.batch, 0, r.camera);
          // Bronze funicular car riding smoothly with the vertical camera!
          const carY = shot.type === 'vertical'
            ? Math.round(r.camera.y + 88)
            : (shot.type === 'hold' ? 76 : 362);
          const carX = 434;
          r.batch.style({ z: Z.PROP - 0.02, occ: 160, emis: 0 })
            .rect(carX, carY, 92, 108, BRONZE[1])
            .rect(carX + 4, carY + 4, 84, 100, BRONZE[2])
            .rect(carX + 12, carY + 14, 68, 48, SLATE[1]) // frosted glass viewport
            .line(480, 0, 480, carY, 2, BRONZE[3]);
          // Protagonist inside car or walking on station platform
          if (shot.type === 'hold') {
            res.draw(r, Math.round(shot.actorX), 210, Z.ACTOR, 'researcher');
            addActorFlashlight(r, Math.round(shot.actorX), 210, 1, t);
          } else if (shot.type === 'follow') {
            res.draw(r, Math.round(shot.actorX), 488, Z.ACTOR, 'researcher');
            addActorFlashlight(r, Math.round(shot.actorX), 488, 1, t);
            drawWatcherEyes(r, 892, 434, t, { pairs: 2, spread: 24, red: false, alpha: 0.9 });
          } else {
            // Inside funicular during vertical descent & horror glass beat
            res.draw(r, carX + 46, carY + 102, Z.ACTOR, 'researcher');
            if (shot.type === 'vertical' && shot.localU > 0.35) {
              // Dark watcher silhouette clinging to the shaft wall as the car descends past it!
              drawShadowStalker(r, 384, 340, t, { scale: 0.95, proximity: 0.5, redEyes: false });
            }
            if (shot.type === 'horror') {
              // Pale hands slam onto the frosted glass + huge eyes staring right outside!
              drawReachingHands(r, carX + 14, carY + 26, t, { count: 2, reach: Math.min(1, shot.localU * 2.2), dir: 1, z: Z.PROP - 0.04 });
              drawShadowStalker(r, carX + 114, carY + 106, t, { scale: 1.15, proximity: 0.75, redEyes: true });
            }
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          const flk = shot.type === 'horror' && Math.sin(t * 21) > 0.75 ? 0.25 : 1.0;
          r.addLight({ name: 'car_lamp', x: carX + 46, y: carY + 16, color: LIGHT_COLORS.amber, intensity: 1.7 * flk, radius: 220, kind: 'point', scatter: 0.65 });
          r.addLight({ name: 'shaft_deep', x: 480, y: 500, color: LIGHT_COLORS.brine, intensity: 1.2, radius: 240, kind: 'point', scatter: 0.55 });
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 3: The Brine-Lit Terraces (paras 43..64)
  // Shots: Protagonist follow down terraces -> 1st-person POV flashlight sweep
  //        -> Horror stalker stepping closer between lamp flickers
  // --------------------------------------------------------------------------
  3: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.22, type: 'follow', x0: 0,   y0: 0, actorX0: 120, actorX1: 480, speed: 26 },
      { u0: 0.22, u1: 0.40, type: 'follow', x0: 320, y0: 0, actorX0: 480, actorX1: 780, speed: 25 },
      { u0: 0.40, u1: 0.56, type: 'pov',    x0: 760, y0: 0, zoom: 1.0 },
      { u0: 0.56, u1: 0.70, type: 'pov',    x0: 780, y0: 0, zoom: 1.5, focusX: 0.60, focusY: 0.55 },
      { u0: 0.70, u1: 0.86, type: 'horror', x0: 940, y0: 0, actorX0: 1030, dir: 1, zoom: 1.0 },
      { u0: 0.86, u1: 1.00, type: 'horror', x0: 940, y0: 0, actorX0: 1030, dir: 1, zoom: 2.0, focusX: 0.64, focusY: 0.56 },
    ],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 30);
      paintCavernStrata(bg2, stack, 'bg2', seed + 31, { x0: 0, x1: bg2.w });
      paintCavernStrata(bg1, stack, 'bg1', seed + 32, { x0: 0, x1: bg1.w });
      paintVaultCeiling(surf, putSurf, 0, 42);
      const floor = shapeRect(0, 224, 1440, 46);
      putSurf(floor, formBevel(floor, { width: 2 }), STONE, 2, 'courses', { cell: 12, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      for (const px of [180, 420, 680, 940, 1220]) {
        const pil = shapeRect(px, 40, 34, 186);
        putSurf(pil, formBevel(pil, { width: 2 }), STONE, 1, 'courses', { cell: 10, bond: 'ashlar' }, { z: Z.WALL, occ: 180 });
        // Hanging quartz brine tube
        surf.brush({ z: Z.PROP, occ: 0, emis: 130 }).rect(px + 13, 66, 8, 54, BRINE[3]).rect(px + 15, 70, 4, 46, SALT[3]);
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[280, 0, 18, 70], [1080, 0, 22, 66]]);
    },
    setup({ stack, seed, W, H, camera }) {
      const wind = createWind({ x: -8, gust: 6, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      const brine = life.add(createMedium({ way: cut({ edge: [0, 236, 1440], depth: 34, swell: { high: 0.35 }, clear: { tint: 'BRINE' }, net: { alpha: 0.14 }, mirror: { alpha: 0.48, depth: 50 } }), colors: BRINE }));
      const drip = life.add(createMedium({ way: fall({ from: [710, 48, 2], onto: brine, rate: 1.6 }), colors: RAIN.slice(1), splash: 'ring' }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          for (let i = 0; i < drip.touched * 4; i += 4) brine.touch(drip.touches[i], 236, 30, 2);
          poseResearcher(res, simT, shot);
        },
        render(r, t, shot) {
          life.draw(r.batch, 0, r.camera);
          if (shot.actorX !== null && shot.type !== 'pov') {
            res.draw(r, Math.round(shot.actorX), 224, Z.ACTOR, 'researcher');
            addActorFlashlight(r, Math.round(shot.actorX), 224, shot.dir, t);
          }
          if (shot.type === 'pov') {
            const sweepX = 0.52 + 0.30 * Math.sin(shot.localU * Math.PI * 2.1);
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX, sweepY: 0.52, strength: 3.5, angle: 24 });
            // Shadow Stalker stands frozen behind pillar at x=1065; eyes gleam when beam passes!
            drawShadowStalker(r, 1065, 224, t, { scale: 1.05, proximity: 0.45, redEyes: false });
          } else if (shot.type === 'horror') {
            // Lamp flickers; each flicker the stalker is closer to the protagonist!
            const flk = Math.sin(t * 9.0) > 0.72 ? 0.12 : 1.0;
            const prox = shot.localU < 0.35 ? 0.35 : shot.localU < 0.70 ? 0.65 : 0.95;
            drawShadowStalker(r, 1340 - Math.round(prox * 135), 224, t, { scale: 1.15, proximity: prox, redEyes: prox > 0.7 });
            drawWatcherEyes(r, 1280, 145, t, { pairs: 3, spread: 24, red: false, alpha: 0.9 });
            r.addLight({ name: 'ch3_flk', x: 1180, y: 90, color: LIGHT_COLORS.brine, intensity: 1.35 * flk, radius: 240, kind: 'point', scatter: 0.6 });
          } else {
            // Subtle distant eyes watching from far dark arch while protagonist walks
            drawWatcherEyes(r, 640, 174, t, { pairs: 2, spread: 18, red: false, alpha: 0.7 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          for (const px of [197, 437, 697, 957, 1237]) {
            if (Math.abs(px - (r.camera.x + 240)) < 320) {
              r.addLight({ name: `q_${px}`, x: px, y: 92, color: LIGHT_COLORS.brine, intensity: 1.15, radius: 205, kind: 'point', scatter: 0.52 });
            }
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 4: The Vat-House and the Serial Plate 14,210 (paras 65..88)
  // Shots: Wide glowing vat conservatory -> Protagonist follow inspecting vats
  //        -> Horror close-up: specimen inside Vat 14,210 wakes up & presses glass!
  // --------------------------------------------------------------------------
  4: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.14, type: 'hold',   x0: 0,   y0: 0, actorX0: 110, dir: 1, zoom: 1.0 },
      { u0: 0.14, u1: 0.36, type: 'follow', x0: 80,  y0: 0, actorX0: 140, actorX1: 520, speed: 26 },
      { u0: 0.36, u1: 0.56, type: 'follow', x0: 420, y0: 0, actorX0: 520, actorX1: 860, speed: 24 },
      { u0: 0.56, u1: 0.72, type: 'horror', x0: 820, y0: 0, actorX0: 930, dir: 1, zoom: 1.0 },
      { u0: 0.72, u1: 0.86, type: 'horror', x0: 820, y0: 0, actorX0: 930, dir: 1, zoom: 1.5, focusX: 0.54, focusY: 0.50 },
      { u0: 0.86, u1: 1.00, type: 'horror', x0: 820, y0: 0, actorX0: 930, dir: 1, zoom: 2.0, focusX: 0.54, focusY: 0.48 }, // Tight 8x close-up on awakening Vat 14,210!
    ],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 40);
      paintCorridorBackdrop(bg2, stack, seed + 41, { x0: 0, x1: bg2.w });
      paintCavernStrata(bg1, stack, 'bg1', seed + 42, { x0: 0, x1: bg1.w });
      paintVaultCeiling(surf, putSurf, 0, 36);
      const floor = shapeRect(0, 226, 1440, 44);
      putSurf(floor, formBevel(floor, { width: 2 }), STONE, 2, 'courses', { cell: 12, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      // Giant amber containment vats along the conservatory
      for (const vx of [220, 460, 700, 1040, 1260]) {
        const tank = shapeRect(vx, 58, 76, 152);
        putSurf(tank, formRound({ box: boxOf(tank), of: 'cylinder', bands: 5 }), BRONZE, 2, 'panels', { cell: 16 }, { z: Z.WALL - 0.01, occ: 140 });
        surf.brush({ z: Z.WALL - 0.02, occ: 0, emis: 75 }).rect(vx + 8, 70, 60, 126, GLOW[1]);
        surf.brush({ z: Z.PROP, occ: 160 }).rect(vx - 4, 54, 84, 12, BRONZE[3]).rect(vx - 4, 206, 84, 20, BRONZE[2]);
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[0, 0, 18, 80], [1416, 0, 24, 86]]);
    },
    setup({ app, stack, duration, seed, W, H, camera }) {
      const wind = createWind({ x: -4, gust: 4, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [1078, 195], dir: -90, len: 110, speed: 14, sway: 4 }), look: veil({ ramp: 'MIST' }), colors: [GLOW[2], GLOW[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseResearcher(res, simT, shot);
        },
        render(r, t, shot) {
          const k = knockEnv(t, duration, [0.76, 0.81, 0.86]);
          app.renderer.setScreenShake(Math.abs(k) > 0.04 ? Math.round(k * 1.8) : 0, Math.abs(k) > 0.04 ? Math.round(k * 1.2) : 0);
          life.draw(r.batch, 0, r.camera);
          // Specimens suspended inside the amber vats!
          drawVatSpecimen(r, 258, 134, t, { awake: 0 });
          drawVatSpecimen(r, 498, 134, t + 1.4, { awake: 0 });
          drawVatSpecimen(r, 738, 134, t + 2.7, { awake: shot.type === 'follow' && shot.localU > 0.7 ? 0.5 : 0 });
          const awakeHero = shot.type === 'horror' ? Math.min(1, Math.max(0, (shot.localU - 0.18) * 2.2)) : 0;
          drawVatSpecimen(r, 1078, 134, t + 0.5, { awake: awakeHero });
          drawVatSpecimen(r, 1298, 134, t + 3.1, { awake: awakeHero * 0.85 });

          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 226, Z.ACTOR, 'researcher');
            addActorFlashlight(r, Math.round(shot.actorX), 226, shot.dir, t);
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          for (const vx of [258, 498, 738, 1078, 1298]) {
            if (Math.abs(vx - (r.camera.x + 240)) < 320) {
              r.addLight({ name: `vat_${vx}`, x: vx, y: 134, color: LIGHT_COLORS.amber, intensity: 1.55, radius: 225, kind: 'point', scatter: 0.62 });
            }
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 5: The Ceramic Wardens (paras 89..112)
  // Shots: Red alarm corridor -> Protagonist REVERSE FLEE (R -> L!) ->
  //        Close-range Ceramic Wardens blocking the bronze gate!
  // --------------------------------------------------------------------------
  5: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.16, type: 'hold',   x0: 880, y0: 0, actorX0: 1120, dir: -1, zoom: 1.0 },
      { u0: 0.16, u1: 0.38, type: 'follow', x0: 880, y0: 0, actorX0: 1120, actorX1: 720, speed: 32, dir: -1 },
      { u0: 0.38, u1: 0.58, type: 'follow', x0: 540, y0: 0, actorX0: 720,  actorX1: 340, speed: 34, dir: -1 },
      { u0: 0.58, u1: 0.72, type: 'horror', x0: 120, y0: 0, actorX0: 250, dir: 1, zoom: 1.0 },
      { u0: 0.72, u1: 0.86, type: 'horror', x0: 120, y0: 0, actorX0: 250, dir: 1, zoom: 1.5, focusX: 0.62, focusY: 0.52 },
      { u0: 0.86, u1: 1.00, type: 'horror', x0: 120, y0: 0, actorX0: 250, dir: 1, zoom: 2.0, focusX: 0.66, focusY: 0.48 }, // Tight 8x close-up on Ceramic Wardens!
    ],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 50);
      paintCorridorBackdrop(bg2, stack, seed + 51, { x0: 0, x1: bg2.w });
      paintCorridorBackdrop(bg1, stack, seed + 52, { x0: 0, x1: bg1.w });
      paintVaultCeiling(surf, putSurf, 0, 38);
      const floor = shapeRect(0, 224, 1440, 46);
      putSurf(floor, formBevel(floor, { width: 2 }), STONE, 2, 'courses', { cell: 12, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      // Heavy bronze containment gate arches
      for (const gx of [160, 520, 880, 1240]) {
        const arch = shapeRect(gx, 38, 28, 186);
        putSurf(arch, formBevel(arch, { width: 2 }), BRONZE, 2, 'panels', { cell: 14 }, { z: Z.WALL, occ: 180 });
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[120, 0, 18, 72], [960, 0, 20, 72]]);
    },
    setup({ app, stack, duration, seed, W, H, camera }) {
      const wind = createWind({ x: 12, gust: 10, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [460, 210], dir: -90, len: 90, speed: 16, sway: 5 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseResearcher(res, simT, shot);
        },
        render(r, t, shot) {
          const pulse = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 5.2));
          const k = knockEnv(t, duration, [0.72, 0.80, 0.88]);
          app.renderer.setScreenShake(Math.abs(k) > 0.04 ? Math.round(k * 2.2) : 0, Math.abs(k) > 0.04 ? Math.round(k * 1.4) : 0);
          life.draw(r.batch, 0, r.camera);
          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 224, Z.ACTOR, 'researcher');
            addActorFlashlight(r, Math.round(shot.actorX), 224, shot.dir, t);
          }
          // Towering Ceramic Wardens pursuing & closing in!
          if (shot.type === 'hold' || shot.type === 'follow') {
            const chaseX = Math.round((shot.actorX ?? 1120) + 150);
            drawWardenClose(r, chaseX, 224, t, { scale: 1.05, alarm: pulse });
            drawWardenClose(r, chaseX + 78, 224, t + 0.7, { scale: 0.95, alarm: pulse });
          } else {
            // Horror climax: 3 Ceramic Wardens step forward out of crimson alarm mist!
            const adv = Math.round(shot.localU * 58);
            drawWardenClose(r, 470 - adv, 224, t, { scale: 1.32, alarm: 1.0 });
            drawWardenClose(r, 545 - adv, 224, t + 0.6, { scale: 1.15, alarm: 0.9 });
            drawWardenClose(r, 415 - Math.round(adv * 0.7), 224, t + 1.2, { scale: 1.10, alarm: 0.85 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          for (const lx of [280, 640, 1000, 1300]) {
            if (Math.abs(lx - (r.camera.x + 240)) < 340) {
              r.addLight({ name: `al_${lx}`, x: lx, y: 54, color: LIGHT_COLORS.red, intensity: 1.65 * pulse, radius: 245, kind: 'point', scatter: 0.70 });
            }
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 6: The Weir-Keeper's Ledger & Flooded Hydraulic Organ (paras 113..134)
  // Shots: Flooded organ vault wide -> 1st-person POV flashlight scanning
  //        glowing mercury city map -> Horror: pale watchers rising from flooded water!
  // --------------------------------------------------------------------------
  6: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.16, type: 'hold',   x0: 0,   y0: 0, actorX0: 145, dir: 1, zoom: 1.0 },
      { u0: 0.16, u1: 0.34, type: 'follow', x0: 40,  y0: 0, actorX0: 145, actorX1: 480, speed: 24 },
      { u0: 0.34, u1: 0.52, type: 'pov',    x0: 480, y0: 0, zoom: 1.0 },
      { u0: 0.52, u1: 0.68, type: 'pov',    x0: 480, y0: 0, zoom: 1.5, focusX: 0.54, focusY: 0.56 },
      { u0: 0.68, u1: 0.84, type: 'horror', x0: 920, y0: 0, actorX0: 1020, dir: 1, zoom: 1.0 },
      { u0: 0.84, u1: 1.00, type: 'horror', x0: 920, y0: 0, actorX0: 1020, dir: 1, zoom: 2.0, focusX: 0.68, focusY: 0.56 },
    ],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 60);
      paintCavernStrata(bg2, stack, 'bg2', seed + 61, { x0: 0, x1: bg2.w });
      paintCorridorBackdrop(bg1, stack, seed + 62, { x0: 0, x1: bg1.w });
      paintVaultCeiling(surf, putSurf, 0, 38);
      // Giant bronze hydraulic organ pipes (left)
      for (let i = 0; i < 11; i++) {
        const px = 80 + i * 28;
        const ph = 110 + (i % 3) * 28;
        const pipe = shapeRect(px, 214 - ph, 14, ph);
        putSurf(pipe, formRound({ box: boxOf(pipe), of: 'cylinder', bands: 4 }), BRONZE, 3, 'panels', { cell: 12 }, { z: Z.WALL, occ: 160 });
      }
      // Stone table & glowing mercury city map (center x: 560..880)
      const table = shapeRect(560, 152, 300, 68);
      putSurf(table, formBevel(table, { width: 2 }), STONE, 2, 'courses', { cell: 14, bond: 'slabs' }, { z: Z.PROP, occ: 180 });
      surf.brush({ z: Z.PROP - 0.01, occ: 0, emis: 110 })
        .rect(584, 160, 252, 22, BRINE[3])
        .line(600, 170, 820, 170, SALT[3], 2)
        .line(680, 162, 720, 180, RED[2], 2);
      // Flooded stone floor
      const floor = shapeRect(0, 224, 1440, 46);
      putSurf(floor, formBevel(floor, { width: 2 }), STONE, 1, 'courses', { cell: 12, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[460, 0, 18, 72], [930, 0, 20, 72]]);
    },
    setup({ stack, seed, W, H, camera }) {
      const wind = createWind({ x: -6, gust: 5, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createMedium({ way: cut({ edge: [0, 230, 1440], depth: 40, swell: { high: 0.42 }, clear: { tint: 'BRINE' }, net: { alpha: 0.14 }, mirror: { alpha: 0.50, depth: 54 } }), colors: BRINE }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseResearcher(res, simT, shot);
        },
        render(r, t, shot) {
          life.draw(r.batch, 0, r.camera);
          if (shot.actorX !== null && shot.type !== 'pov') {
            res.draw(r, Math.round(shot.actorX), 224, Z.ACTOR, 'researcher');
            addActorFlashlight(r, Math.round(shot.actorX), 224, shot.dir, t);
          }
          if (shot.type === 'pov') {
            const sweepX = 0.50 + 0.30 * Math.sin(shot.localU * Math.PI * 1.9);
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX, sweepY: 0.60, strength: 3.4, angle: 26 });
            // Pulsing red anomaly veins across the mercury city map
            const p = Math.round(130 + 90 * Math.sin(t * 4.5));
            r.batch.style({ z: Z.PROP - 0.02, occ: 0, emis: p })
              .rect(696, 166, 8, 8, RED[2]).rect(748, 164, 6, 6, RED[2]).rect(632, 168, 6, 6, RED[2]);
            drawWatcherEyes(r, 854, 118, t, { pairs: 2, spread: 24, red: true, alpha: shot.localU });
          } else if (shot.type === 'horror') {
            // Multiple tall figures & eyes emerging from the flooded organ vault
            drawShadowStalker(r, 1240, 232, t, { scale: 1.12, proximity: 0.65, redEyes: true });
            drawShadowStalker(r, 1320, 232, t + 1.1, { scale: 1.0, proximity: 0.5, redEyes: false });
            drawWatcherEyes(r, 1180, 210, t, { pairs: 4, spread: 34, red: false, alpha: 0.95 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          r.addLight({ name: 'organ_brass', x: 220, y: 120, color: LIGHT_COLORS.brass, intensity: 1.35, radius: 240, kind: 'point', scatter: 0.55 });
          r.addLight({ name: 'map_glow', x: 710, y: 158, color: LIGHT_COLORS.brine, intensity: 1.4, radius: 230, kind: 'point', scatter: 0.6 });
          r.addLight({ name: 'vault_red', x: 1240, y: 120, color: LIGHT_COLORS.red, intensity: 1.15, radius: 220, kind: 'point', scatter: 0.55 });
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 7: The Bleed-Valve and the Second Knock (paras 135..157)
  // Shots: Protagonist fleeing ruptured steam -> Quiet concrete archive room
  //        -> Final horror beat: 3 knocks beneath the floor + shadow & eyes at the door!
  // --------------------------------------------------------------------------
  7: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.18, type: 'follow', x0: 0,   y0: 0, actorX0: 140, actorX1: 380, speed: 32 },
      { u0: 0.18, u1: 0.34, type: 'follow', x0: 240, y0: 0, actorX0: 380, actorX1: 610, speed: 32 },
      { u0: 0.34, u1: 0.52, type: 'hold',   x0: 700, y0: 0, actorX0: 960, dir: 1, zoom: 1.0 },
      { u0: 0.52, u1: 0.68, type: 'follow', x0: 740, y0: 0, actorX0: 960, actorX1: 1120, speed: 22 },
      { u0: 0.68, u1: 0.84, type: 'horror', x0: 960, y0: 0, actorX0: 1120, dir: 1, zoom: 1.0 },
      { u0: 0.84, u1: 1.00, type: 'horror', x0: 960, y0: 0, actorX0: 1120, dir: 1, zoom: 2.0, focusX: 0.82, focusY: 0.56 }, // Tight 8x close-up on pale hands & red eyes in doorway!
    ],
    paint({ layers: L }, { stack, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 70);
      paintCorridorBackdrop(bg2, stack, seed + 71, { x0: 0, x1: bg2.w });
      paintCorridorBackdrop(bg1, stack, seed + 72, { x0: 0, x1: bg1.w });
      paintVaultCeiling(surf, putSurf, 0, 36);
      // Left: ruptured bleed-valve tunnel (x: 0..660)
      const pipe = shapeRect(220, 42, 48, 182);
      putSurf(pipe, formRound({ box: boxOf(pipe), of: 'cylinder', bands: 4 }), BRONZE, 3, 'panels', { cell: 12 }, { z: Z.PROP, occ: 160 });
      // Right: quiet bare concrete room (x: 680..1440) with archive desk, moonlight window, glass of water, cracked door
      const wall = shapeRect(680, 34, 760, 192);
      putSurf(wall, formFlat(), STONE, 1, 'panels', { cell: 24 }, { z: Z.WALL, occ: 0 });
      paintArchiveDesk(surf, putSurf, { x: 820, groundY: 224 });
      // High moonlight window + water glass on bare concrete floor at x=1220
      surf.brush({ z: Z.WALL - 0.01, occ: 0, emis: 70 }).rect(1210, 56, 76, 44, MIST[2]);
      surf.brush({ z: Z.PROP - 0.01, occ: 0, emis: 90 }).rect(1216, 212, 8, 12, SALT[3]);
      // Slightly ajar dark room door on far right (x: 1348..1410)
      surf.brush({ z: Z.WALL - 0.02, occ: 0 }).rect(1348, 96, 54, 128, SLATE[0]);
      const floor = shapeRect(0, 224, 1440, 46);
      putSurf(floor, formBevel(floor, { width: 2 }), STONE, 2, 'courses', { cell: 12, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[648, 0, 24, 270]]);
    },
    setup({ app, stack, duration, seed, W, H, camera }) {
      const wind = createWind({ x: -12, gust: 10, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [246, 134], dir: -55, len: 130, speed: 34, spread: 0.65, sway: 6 }), look: veil({ ramp: 'MIST' }), colors: [SALT[2], MIST[3], MIST[1]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { BRINE, MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseResearcher(res, simT, shot);
        },
        render(r, t, shot) {
          const k = knockEnv(t, duration, [0.78, 0.85, 0.92]);
          app.renderer.setScreenShake(Math.abs(k) > 0.04 ? Math.round(k * 2.0) : 0, Math.abs(k) > 0.04 ? Math.round(k * 1.4) : 0);
          life.draw(r.batch, 0, r.camera);
          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 224, Z.ACTOR, 'researcher');
            if (shot.type === 'follow') addActorFlashlight(r, Math.round(shot.actorX), 224, shot.dir, t);
          }
          if (shot.type === 'horror') {
            // Final horror: pale fingers grip the ajar door frame + glowing eyes open in the doorway darkness!
            if (shot.localU > 0.28) {
              drawReachingHands(r, 1352, 152, t, { count: 2, reach: Math.min(1, (shot.localU - 0.28) * 2.4), dir: -1 });
            }
            if (shot.localU > 0.45) {
              drawWatcherEyes(r, 1372, 136, t, { pairs: 1, red: true, alpha: Math.min(1, (shot.localU - 0.45) * 2.5) });
            }
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          if (r.camera.x < 660) {
            r.addLight({ name: 'valve_amber', x: 240, y: 146, color: LIGHT_COLORS.amber, intensity: 1.6, radius: 245, kind: 'point', scatter: 0.72 });
          }
          if (r.camera.x > 460) {
            r.addLight({ name: 'desk_lamp', x: 891, y: 172, color: LIGHT_COLORS.brass, intensity: 1.35, radius: 215, kind: 'spot', dir: Math.PI * 0.5, angle: 48, edge: 20, width: 10, scatter: 0.58, front: 10 });
          }
          if (r.camera.x > 720) {
            r.addLight({ name: 'window_moon', x: 1248, y: 88, color: LIGHT_COLORS.key, intensity: 1.25, radius: 255, kind: 'spot', dir: Math.PI * 0.72, angle: 34, edge: 16, width: 42, scatter: 0.62, front: 16 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },
};

const spec = CHAPTERS[CH];
await createMysteryFilm({
  width: 480,
  height: 270,
  worldW: spec.worldW ?? 1440,
  worldH: spec.worldH ?? 270,
  duration: 24,
  seed: 7114 + CH * 100,
  envOverrides: { air: spec.air },
  shots: spec.shots,
  paintWorld: spec.paint,
  setupScene: spec.setup,
});
