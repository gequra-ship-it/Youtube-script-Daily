// @ts-check
// Miya's Exit Interview — Episode 2: "The Brass Canister in Sub-Level Three"
// 7-Chapter Cinema Multi-Shot + SCP Horror Pixelcore Worlds (?ch=1..7)
// Follows all channel rules:
//   - Single uninterrupted smooth walks (zoom locked at 1.0x during movement, no stop-and-go)
//   - Ground-locked walk stride (stridePx = 58 for 62px character, zero foot-slip)
//   - Smooth ~2.8s eased close-up zoom transitions on POV/Horror beats
//   - SCP cognitohazard & uncanny horror entities tailored to each chapter

import {
  Z, bakeOcclusion, shapeRect, shapePoly, shapeEllipse,
  formFlat, formBevel, formRelief, formRound, patternOf, paintSurface,
  createWind, createLife,
} from '../../pixelcore/engine/pixelcore.js';
import { createMarks } from '../../pixelcore/engine/marks.js';
import { falling } from '../../pixelcore/engine/marks/falling.js';
import { createLobes } from '../../pixelcore/engine/lobes.js';
import { rise } from '../../pixelcore/engine/lobes/rise.js';
import { veil } from '../../pixelcore/engine/lobes/veil.js';
import { createThreads } from '../../pixelcore/engine/threads.js';
import { strung } from '../../pixelcore/engine/threads/strung.js';
import { createBody } from '../../pixelcore/engine/body.js';
import { onTwo } from '../../pixelcore/engine/body/onTwo.js';

import {
  SLATE, BRICK, TIMBER, STONE, BRONZE, BRINE, TARP, PAPER, RED, GLOW, MIST, RAIN, SALT,
  LIGHT_COLORS, RESEARCHER_ROW,
} from '../../pixelcore/sets/palette.js';
import {
  paintStormClouds, paintCitySkyline, paintBrickRowhouses, paintCorridorBackdrop,
} from '../../pixelcore/sets/backdrops.js';
import {
  boxOf, makeSurfacePainter, paintStreetSegment, paintStreetlamp,
  paintChainFence, paintArchiveDesk,
} from '../../pixelcore/sets/props.js';
import {
  drawWatcherEyes, drawShadowStalker, drawReachingHands,
  addPovFlashlight, drawShotCutFade,
} from '../../pixelcore/sets/horror.js';
import { createMysteryFilm } from '../../pixelcore/sets/film.js';

const params = new URLSearchParams(globalThis.location?.search ?? '');
const CH = Math.max(1, Math.min(7, Number(params.get('ch')) || 1));

// Olive-enamel housing ramp for the 1960s pneumatic console
const OLIVE = [0x121814, 0x1e2820, 0x2c3a2e, 0x3f5241, 0x566b56];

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

function paintCinderblockHall(surf, putSurf, worldW, floorY = 216, ceilH = 38) {
  const ceil = shapeRect(0, 0, worldW, ceilH);
  putSurf(ceil, formBevel(ceil, { width: 2 }), STONE, 1, 'courses', { cell: 16, bond: 'ashlar' }, { z: Z.SURFACE - 0.01, occ: 200 });
  const wall = shapeRect(0, ceilH, worldW, floorY - ceilH);
  putSurf(wall, formFlat(), STONE, 1, 'courses', { cell: 14, bond: 'running' }, { z: Z.WALL + 0.02, occ: 90 });
  const floor = shapeRect(0, floorY, worldW, 270 - floorY);
  putSurf(floor, formBevel(floor, { width: 2 }), SLATE, 2, 'courses', { cell: 18, bond: 'slabs' }, { z: Z.SURFACE, occ: 210 });
  // Baseboard stripe & ceiling conduit pipe
  surf.brush({ z: Z.WALL, occ: 0 })
    .rect(0, floorY - 5, worldW, 5, SLATE[0])
    .rect(0, ceilH + 3, worldW, 3, SLATE[2]);
}

function paintPneumaticConsole(surf, putSurf, x, floorY = 216) {
  // Olive-enamel housing bolted to the cinderblock wall
  const body = shapeRect(x, floorY - 76, 62, 76);
  putSurf(body, formBevel(body, { width: 2 }), OLIVE, 2, 'panels', { cell: 18 }, { z: Z.PROP, occ: 180 });
  // Vertical steel pneumatic pipe rising 2 meters and ending in a WELDED STEEL CAP (dead-end!)
  const pipe = shapeRect(x + 23, floorY - 156, 16, 82);
  putSurf(pipe, formRound({ box: boxOf(pipe), of: 'cylinder', bands: 4 }), SLATE, 2, 'panels', { cell: 10 }, { z: Z.PROP - 0.01, occ: 150 });
  // Welded steel cap flange at top of pipe (stops well below ceiling!)
  const cap = shapeRect(x + 17, floorY - 163, 28, 8);
  putSurf(cap, formBevel(cap, { width: 1 }), SLATE, 3, 'panels', { cell: 8 }, { z: Z.PROP - 0.02, occ: 160 });
  // Rivets/bolts along flange & sending breach hatch + brass lever + wire receiving basket
  const b = surf.brush({ z: Z.PROP - 0.03, occ: 0 });
  b.rect(x + 19, floorY - 161, 3, 3, BRONZE[3])
    .rect(x + 29, floorY - 161, 3, 3, BRONZE[3])
    .rect(x + 40, floorY - 161, 3, 3, BRONZE[3])
    // Sending breach slot
    .rect(x + 10, floorY - 58, 22, 26, SLATE[0])
    .rect(x + 12, floorY - 56, 18, 22, SLATE[1])
    // Brass lever
    .rect(x + 44, floorY - 54, 4, 22, BRONZE[3])
    .rect(x + 42, floorY - 56, 8, 5, BRONZE[4])
    // Wire receiving basket beside console
    .rect(x + 64, floorY - 26, 26, 26, SLATE[0])
    .line(x + 64, floorY - 26, x + 90, floorY - 26, SLATE[3], 1)
    .line(x + 64, floorY - 14, x + 90, floorY - 14, SLATE[2], 1)
    .line(x + 70, floorY - 26, x + 70, floorY, SLATE[2], 1)
    .line(x + 77, floorY - 26, x + 77, floorY, SLATE[2], 1)
    .line(x + 84, floorY - 26, x + 84, floorY, SLATE[2], 1);
  // Wall-mounted CCTV camera aimed directly at the welded cap
  b.rect(x - 54, floorY - 166, 18, 10, SLATE[3])
    .rect(x - 36, floorY - 164, 5, 6, SLATE[1])
    .rect(x - 52, floorY - 164, 3, 3, RED[3]);
}

function paintWallClock(surf, x, y, handAngle = 0) {
  const b = surf.brush({ z: Z.PROP - 0.02, occ: 0 });
  b.rect(x - 9, y - 9, 18, 18, SLATE[2])
    .rect(x - 7, y - 7, 14, 14, PAPER[3])
    .rect(x, y - 5, 1, 5, SLATE[0])
    .rect(x, y, Math.round(Math.cos(handAngle) * 4) || 4, 1, SLATE[0]);
}

function drawBrassCanister(r, x, y, opts = {}) {
  const open = opts.open ?? false;
  const slip = opts.slip ?? false;
  const b = r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: opts.glow ? 80 : 0 });
  // Scarred brass cylinder
  b.rect(x - 5, y - 12, 10, 12, BRONZE[2])
    .rect(x - 4, y - 11, 3, 10, BRONZE[4])
    .rect(x - 5, y - 10, 10, 1, BRONZE[1])
    .rect(x - 5, y - 3, 10, 1, BRONZE[1]);
  if (!open) {
    b.rect(x - 5, y - 14, 10, 2, BRONZE[3]);
  } else {
    // Open lid resting beside canister
    b.rect(x + 7, y - 3, 8, 3, BRONZE[3]);
  }
  if (slip) {
    // Curled pale typed slip protruding from canister
    b.rect(x - 3, y - 19, 6, 8, PAPER[3])
      .rect(x - 2, y - 17, 4, 1, SLATE[1])
      .rect(x - 2, y - 15, 3, 1, SLATE[1]);
  }
}

function drawFacelessAnomaly(r, x, y, t, opts = {}) {
  // SCP cognitohazard: seated/standing human body whose face/head dissolves into a blank void
  const intensity = opts.intensity ?? 1.0;
  if (intensity <= 0.02) return;
  const jitter = Math.round(Math.sin(t * 23) * 1.4 * intensity);
  const b = r.batch.style({ z: Z.ACTOR - 0.01, occ: 0 });
  // Gray shirt & shoulders (completely normal below the collar)
  b.rect(x - 10, y - 36, 20, 22, SLATE[2])
    .rect(x - 8, y - 34, 16, 18, SLATE[3])
    .rect(x - 4, y - 38, 8, 4, PAPER[1]); // collar
  // Blank cognitohazard void where the face should be — eyes slide off it
  const vx = x - 8 + jitter;
  const vy = y - 55;
  b.rect(vx, vy, 16, 18, SLATE[0]);
  // Subtle eerie static / blank-out rim
  const pulse = 0.5 + 0.5 * Math.sin(t * 5.2);
  const bEmis = r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: Math.round(90 * intensity * pulse) });
  bEmis.rect(vx - 1, vy, 1, 18, MIST[2])
    .rect(vx + 16, vy, 1, 18, MIST[2])
    .rect(vx + 2, vy + 5 + (Math.floor(t * 12) % 7), 12, 1, SLATE[2]);
}

function poseActor(res, simT, shot) {
  const walking = Boolean(shot && shot.walking);
  const dir = shot ? shot.dir : 1;
  res.heading = dir >= 0 ? 0 : Math.PI;
  if (walking && shot.actorX !== null) {
    // Ground-locked stride: 1 full 2-step walk cycle = 58px of travel for a 62px tall person
    const stridePx = 58;
    const dist = dir >= 0 ? shot.actorX : -shot.actorX;
    const stride = (((dist % stridePx) + stridePx) % stridePx) / stridePx;
    res.set('walk', stride);
    res.pose.bow = 0.05;
    res.pose.nod = Math.sin(stride * Math.PI * 2) * 0.03;
  } else {
    res.set('stand');
    res.pose.breath = Math.sin(simT * 1.5) * 1.1;
    res.pose.bow = 0.06;
    res.pose.nod = -0.03 + Math.sin(simT * 0.6) * 0.12;
    res.pose.hands = [11, 27, 7, 24];
  }
  res.build();
}

function addActorTorch(r, ax, ay, dir, t, intensity = 2.0) {
  const aim = dir >= 0 ? 0.06 + Math.sin(t * 0.8) * 0.1 : Math.PI - 0.06 - Math.sin(t * 0.8) * 0.1;
  r.addLight({
    name: 'actor_torch',
    x: ax + dir * 10,
    y: ay - 30,
    color: [1.0, 0.94, 0.80],
    intensity,
    radius: 230,
    kind: 'spot',
    dir: aim,
    angle: 24,
    edge: 12,
    width: 4,
    scatter: 0.62,
    front: 8,
  });
}

// ============================================================================
// CHAPTER DEFINITIONS (1..7)
// ============================================================================
const CHAPTERS = {
  // --------------------------------------------------------------------------
  // CH 1: Two Fourteen in the Morning (paras 1..17)
  // Sub-Level Three corridor -> cinderblock pneumatic bay -> 2:14 AM brass canister drop
  // --------------------------------------------------------------------------
  1: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.14, type: 'hold',   x0: 0,   y0: 0, actorX0: 140, dir: 1, zoom: 1.0 },
      { u0: 0.14, u1: 0.48, type: 'follow', x0: 40,  y0: 0, actorX0: 140, actorX1: 810, speed: 20 },
      { u0: 0.48, u1: 0.64, type: 'pov',    x0: 760, y0: 0, zoom: 1.0, focusX: 0.54, focusY: 0.54 },
      { u0: 0.64, u1: 0.78, type: 'pov',    x0: 760, y0: 0, zoom: 1.9, focusX: 0.56, focusY: 0.66 }, // Smooth zoom-in on warm brass canister & curled slip
      { u0: 0.78, u1: 0.90, type: 'horror', x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 1.0 },
      { u0: 0.90, u1: 1.00, type: 'horror', x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 2.0, focusX: 0.55, focusY: 0.34 }, // Smooth zoom-in on welded pipe cap & eyes in the dark
    ],
    paint({ layers: L }, { stack, seed, worldW }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 10);
      paintCorridorBackdrop(bg1, stack, seed + 11);
      paintCinderblockHall(surf, putSurf, worldW, 216, 38);

      // Steel freight elevator doors on left (x: 48..112) & corridor pillars
      const elev = shapeRect(48, 84, 68, 132);
      putSurf(elev, formBevel(elev, { width: 2 }), SLATE, 2, 'panels', { cell: 24 }, { z: Z.PROP, occ: 160 });
      surf.brush({ z: Z.PROP - 0.01, occ: 0 }).line(82, 86, 82, 216, SLATE[0], 2).rect(122, 136, 8, 14, BRONZE[2]);
      for (const px of [260, 480, 690]) {
        const pil = shapeRect(px, 38, 22, 178);
        putSurf(pil, formBevel(pil, { width: 2 }), STONE, 2, 'courses', { cell: 16 }, { z: Z.PROP + 0.02, occ: 140 });
      }

      // Sub-Level Three bay: archive desk, green ledger, wall clock (2:14), and pneumatic console
      paintArchiveDesk(surf, putSurf, { x: 856, y: 170 });
      paintWallClock(surf, 896, 86, 0.4);
      paintPneumaticConsole(surf, putSurf, 986, 216);
      // Filing cabinets behind desk
      for (let i = 0; i < 3; i++) {
        const cab = shapeRect(1130 + i * 38, 114, 34, 102);
        putSurf(cab, formBevel(cab, { width: 2 }), SLATE, 2, 'panels', { cell: 22 }, { z: Z.PROP, occ: 170 });
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[380, 0, 18, 56], [1160, 0, 22, 58]]);
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 3, gust: 4, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [1017, 64], dir: 0, len: 38, speed: 7, sway: 2 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const cord = life.add(createThreads({ held: strung({ from: [740, 42], to: [1090, 42], sag: 12 }), colors: SLATE.slice(0, 4), wind: 0.15 }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      const p1 = [0, 0];
      return {
        registerRamps: { MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseActor(res, simT, shot);
        },
        render(r, t, shot) {
          app.renderer.setScreenShake(0, 0);
          life.draw(r.batch, 0, r.camera);
          // Brass canister sitting in wire basket (with curled typed slip during POV/horror)
          drawBrassCanister(r, 1063, 210, { open: shot.index >= 3, slip: shot.index >= 3, glow: shot.index >= 2 });
          if (shot.actorX !== null && shot.type !== 'pov') {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
            addActorTorch(r, Math.round(shot.actorX), 216, shot.dir, t, 1.85);
          }
          if (shot.type === 'pov') {
            const sweepX = 0.54 + 0.10 * Math.sin(shot.localU * Math.PI * 1.5);
            const sweepY = 0.56 + 0.08 * Math.cos(shot.localU * Math.PI * 1.2);
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX, sweepY, strength: 3.0, angle: 24 });
          } else if (shot.type === 'horror') {
            // Uncanny pale eyes & vapor hovering above the dead-end welded cap
            drawWatcherEyes(r, 1018, 56, t, { pairs: 1, red: false, alpha: Math.min(1, 0.35 + shot.localU * 0.65) });
            if (shot.index === 5) {
              drawReachingHands(r, 1002, 74, t, { count: 2, reach: Math.min(1, shot.localU * 1.8), dir: -1 });
            }
          }
          cord.at(0.5, p1);
          r.batch.style({ z: Z.PROP - 0.02, occ: 0, emis: 120 }).rect(Math.round(p1[0]) - 1, Math.round(p1[1]) + 1, 3, 4, GLOW[3]);
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          // Warm yellow task lamp on desk + cold overhead corridor strip lights
          r.addLight({ name: 'desk_lamp', x: 902, y: 148, color: LIGHT_COLORS.lamp, intensity: 1.85, radius: 190, kind: 'spot', dir: Math.PI * 0.5, angle: 42, edge: 16, width: 10, scatter: 0.58, front: 8 });
          for (const lx of [160, 460, 760, 1020]) {
            r.addLight({ name: `ceil_${lx}`, x: lx, y: 46, color: LIGHT_COLORS.cold, intensity: 0.95, radius: 220, kind: 'spot', dir: Math.PI * 0.5, angle: 50, edge: 18, width: 14, scatter: 0.52, front: 10 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 2: The Capped Pipe (paras 18..32)
  // 1968 demolished TB sanatorium annex -> bolted Sub-Level Three bay & unbolted casing horror
  // --------------------------------------------------------------------------
  2: {
    air: 'rain',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.16, type: 'hold',   x0: 0,   y0: 0, actorX0: 150, dir: 1, zoom: 1.0 },
      { u0: 0.16, u1: 0.52, type: 'follow', x0: 40,  y0: 0, actorX0: 150, actorX1: 860, speed: 20 },
      { u0: 0.52, u1: 0.68, type: 'pov',    x0: 840, y0: 0, zoom: 1.0, focusX: 0.52, focusY: 0.45 },
      { u0: 0.68, u1: 0.84, type: 'horror', x0: 840, y0: 0, actorX0: 930, dir: 1, zoom: 1.0 },
      { u0: 0.84, u1: 1.00, type: 'horror', x0: 840, y0: 0, actorX0: 930, dir: 1, zoom: 1.9, focusX: 0.58, focusY: 0.52 }, // Smooth zoom-in on 1968 shadow figures behind unbolted console
    ],
    paint({ layers: L }, { stack, env, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 20);
      paintStormClouds(bg2, stack, env);
      paintCitySkyline(bg2, stack, seed + 21);
      paintBrickRowhouses(bg1, stack, seed + 22, { x0: 0, x1: Math.round(bg1.w * 0.56) });
      // Left half: 1968 demolished rural brick sanatorium rubble & wet road
      paintStreetSegment(surf, putSurf);
      paintStreetlamp(surf, putSurf, { x: 78, topY: 48, groundY: 208, sign: false });
      const ruin = shapePoly([[220, 62], [580, 74], [590, 212], [210, 212]]);
      putSurf(ruin, formRelief({ shape: ruin, round: 4, bumps: [[0.06, 12]], seed: 202 }), BRICK, 1, 'courses', { cell: 12, bond: 'running' }, { z: Z.WALL, occ: 140 });
      // Broken dark sanatorium windows
      for (const wx of [270, 360, 450, 525]) {
        surf.brush({ z: Z.WALL - 0.01, occ: 0 }).rect(wx, 94, 34, 54, SLATE[0]).rect(wx + 2, 96, 30, 50, BRINE[0]);
      }
      // Right half (x: 680..1440): Concrete Sub-Level Three containment bay
      const bayWall = shapeRect(680, 34, 760, 182);
      putSurf(bayWall, formFlat(), STONE, 1, 'courses', { cell: 14, bond: 'running' }, { z: Z.WALL, occ: 120 });
      const bayCeil = shapeRect(680, 0, 760, 36);
      putSurf(bayCeil, formBevel(bayCeil, { width: 2 }), STONE, 1, 'courses', { cell: 16 }, { z: Z.SURFACE - 0.01, occ: 200 });
      const bayFloor = shapeRect(680, 216, 760, 54);
      putSurf(bayFloor, formBevel(bayFloor, { width: 2 }), SLATE, 2, 'courses', { cell: 18, bond: 'slabs' }, { z: Z.SURFACE, occ: 210 });
      paintPneumaticConsole(surf, putSurf, 1080, 216);
      // Maintenance wrench cart next to console
      const cart = shapeRect(994, 178, 48, 38);
      putSurf(cart, formBevel(cart, { width: 1 }), RED, 1, 'panels', { cell: 12 }, { z: Z.PROP, occ: 150 });
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[664, 0, 22, 68], [1280, 0, 20, 62]]);
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: -14, gust: 12, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createMarks({ go: falling({ count: 110, speed: [220, 290], angle: 100, len: [6, 10], wind: 22, zones: [{ box: [680, 0, 760, 270], alpha: 0.0 }] }), look: 'streak', colors: RAIN, alpha: 0.65, air: 'rain' }));
      life.add(createLobes({ moves: rise({ from: [1110, 148], dir: 0, len: 46, speed: 9, sway: 3 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseActor(res, simT, shot);
        },
        render(r, t, shot) {
          app.renderer.setScreenShake(0, 0);
          life.draw(r.batch, 0, r.camera);
          drawBrassCanister(r, 1156, 210, { open: false, slip: false });
          if (shot.actorX !== null && shot.type !== 'pov') {
            const gy = shot.actorX < 680 ? 208 : 216;
            res.draw(r, Math.round(shot.actorX), gy, Z.ACTOR, 'researcher');
            addActorTorch(r, Math.round(shot.actorX), gy, shot.dir, t, 1.9);
          }
          if (shot.type === 'pov') {
            const sweepX = 0.50 + 0.14 * Math.sin(shot.localU * Math.PI * 1.6);
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX, sweepY: 0.44, strength: 3.1, angle: 24 });
          } else if (shot.type === 'horror') {
            // 1968 sanatorium phantom silhouettes emerging when the casing bolts were loosened
            const flick = Math.sin(t * 9.5) > 0.86 ? 0.25 : 1.0;
            drawShadowStalker(r, 1138, 216, t, { scale: 1.02, proximity: 0.55 + shot.localU * 0.35, redEyes: shot.index === 4 });
            drawWatcherEyes(r, 1106, 152, t, { pairs: 2, spread: 22, red: false, alpha: 0.8 });
            r.addLight({ name: 'bay_flick', x: 1110, y: 66, color: LIGHT_COLORS.lamp, intensity: 1.3 * flick, radius: 220, kind: 'point', scatter: 0.62 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          if (r.camera.x < 560) {
            r.addLight({ name: 'old_lamp', x: 78, y: 74, color: LIGHT_COLORS.lamp, intensity: 1.5, radius: 250, kind: 'spot', dir: Math.PI * 0.52, angle: 34, edge: 16, width: 12, scatter: 0.62, front: 12 });
          }
          if (r.camera.x > 420) {
            r.addLight({ name: 'bay_cold', x: 960, y: 48, color: LIGHT_COLORS.cold, intensity: 1.2, radius: 250, kind: 'spot', dir: Math.PI * 0.5, angle: 46, edge: 16, width: 14, scatter: 0.55, front: 10 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 3: The Weight of a House Key (paras 33..46)
  // Daytime handoff with Arthur Bell -> vacuum hiss up the welded pipe -> break alcove
  // --------------------------------------------------------------------------
  3: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.14, type: 'hold',   x0: 0,   y0: 0, actorX0: 150, dir: 1, zoom: 1.0 },
      { u0: 0.14, u1: 0.48, type: 'follow', x0: 40,  y0: 0, actorX0: 150, actorX1: 720, speed: 20 },
      { u0: 0.48, u1: 0.64, type: 'pov',    x0: 660, y0: 0, zoom: 1.0, focusX: 0.50, focusY: 0.50 },
      { u0: 0.64, u1: 0.78, type: 'pov',    x0: 660, y0: 0, zoom: 1.8, focusX: 0.50, focusY: 0.42 }, // Smooth zoom-in on brass lever & pipe pressure drop
      { u0: 0.78, u1: 0.90, type: 'horror', x0: 940, y0: 0, actorX0: 1040, dir: 1, zoom: 1.0 },
      { u0: 0.90, u1: 1.00, type: 'horror', x0: 940, y0: 0, actorX0: 1040, dir: 1, zoom: 1.8, focusX: 0.66, focusY: 0.54 }, // Quiet horror in third-floor break alcove
    ],
    paint({ layers: L }, { stack, seed, worldW }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 30);
      paintCorridorBackdrop(bg1, stack, seed + 31);
      paintCinderblockHall(surf, putSurf, worldW, 216, 38);

      // East corridor doors & service lift
      for (const dx of [120, 340, 540]) {
        const door = shapeRect(dx, 96, 48, 120);
        putSurf(door, formBevel(door, { width: 2 }), TIMBER, 1, 'boards', { cell: 8, along: 'v' }, { z: Z.PROP, occ: 140 });
      }
      // Bay console & desk (x: 740..940)
      paintArchiveDesk(surf, putSurf, { x: 740, y: 170 });
      paintPneumaticConsole(surf, putSurf, 868, 216);

      // Third-floor break alcove on right (x: 1060..1400): small table, chairs, water cooler, frosted window
      const win = shapeRect(1140, 62, 140, 74);
      putSurf(win, formBevel(win, { width: 2 }), BRINE, 1, 'panels', { cell: 24 }, { z: Z.WALL - 0.01, occ: 80 });
      const tbl = shapeRect(1168, 174, 88, 10);
      putSurf(tbl, formBevel(tbl, { width: 1 }), TIMBER, 2, 'boards', { cell: 6, along: 'u' }, { z: Z.PROP, occ: 140 });
      surf.brush({ z: Z.PROP, occ: 0 }).rect(1176, 184, 5, 32, SLATE[1]).rect(1244, 184, 5, 32, SLATE[1]);
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[630, 0, 18, 52], [1030, 0, 18, 54]]);
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 2, gust: 3, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [899, 64], dir: 0, len: 42, speed: 11, sway: 2 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseActor(res, simT, shot);
        },
        render(r, t, shot) {
          app.renderer.setScreenShake(0, 0);
          life.draw(r.batch, 0, r.camera);
          if (shot.index < 3) drawBrassCanister(r, 944, 210, { open: false, slip: false });
          if (shot.actorX !== null && shot.type !== 'pov') {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          if (shot.type === 'pov') {
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX: 0.50, sweepY: 0.44, strength: 2.6, angle: 28 });
          } else if (shot.type === 'horror') {
            // Eerie shadow silhouette behind the break alcove table & watcher eyes in the frosted glass
            drawShadowStalker(r, 1264, 216, t, { scale: 0.96, proximity: 0.45 + shot.localU * 0.3, redEyes: false });
            drawWatcherEyes(r, 1210, 96, t, { pairs: 2, spread: 28, red: false, alpha: 0.72 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          // Brighter daytime fluorescent lighting in Ch3
          for (const lx of [160, 460, 780, 920, 1210]) {
            r.addLight({ name: `day_${lx}`, x: lx, y: 46, color: LIGHT_COLORS.key, intensity: 1.35, radius: 240, kind: 'spot', dir: Math.PI * 0.5, angle: 54, edge: 18, width: 16, scatter: 0.50, front: 10 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 4: The Missed Window (paras 47..65)
  // Rainy November Friday -> midnight cold canister -> 7:12 AM Cafeteria Faceless Blind-Spot!
  // --------------------------------------------------------------------------
  4: {
    air: 'rain',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.16, type: 'hold',   x0: 0,   y0: 0, actorX0: 150, dir: 1, zoom: 1.0 },
      { u0: 0.16, u1: 0.48, type: 'follow', x0: 40,  y0: 0, actorX0: 150, actorX1: 790, speed: 20 },
      { u0: 0.48, u1: 0.66, type: 'horror', x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 1.0 },
      { u0: 0.66, u1: 0.82, type: 'horror', x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 1.5, focusX: 0.62, focusY: 0.52 },
      { u0: 0.82, u1: 1.00, type: 'horror', x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 2.0, focusX: 0.62, focusY: 0.48 }, // Smooth zoom-in on Graham's blank faceless cognitohazard void!
    ],
    paint({ layers: L }, { stack, seed, worldW }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 40);
      paintCorridorBackdrop(bg1, stack, seed + 41);
      paintCinderblockHall(surf, putSurf, worldW, 216, 38);

      // Left (x: 0..560): Sub-Level Three bay with midnight cold canister
      paintArchiveDesk(surf, putSurf, { x: 180, y: 170 });
      paintPneumaticConsole(surf, putSurf, 320, 216);
      paintWallClock(surf, 230, 86, -Math.PI * 0.5); // Midnight!

      // Right (x: 680..1440): Wing Cafeteria with high rain-streaked frosted windows & long tables
      for (const wx of [760, 940, 1120, 1290]) {
        const win = shapeRect(wx, 52, 130, 56);
        putSurf(win, formBevel(win, { width: 2 }), BRINE, 1, 'panels', { cell: 22 }, { z: Z.WALL - 0.01, occ: 70 });
      }
      // Double doors with red badge reader (x: 700..750)
      const dd = shapeRect(692, 92, 52, 124);
      putSurf(dd, formBevel(dd, { width: 2 }), SLATE, 2, 'panels', { cell: 22 }, { z: Z.PROP, occ: 150 });
      surf.brush({ z: Z.PROP - 0.02, occ: 0 }).rect(748, 140, 6, 10, RED[3]);

      // Cafeteria long tables & benches
      for (const tx of [880, 1020, 1180]) {
        const top = shapeRect(tx, 174, 96, 10);
        putSurf(top, formBevel(top, { width: 1 }), PAPER, 1, 'panels', { cell: 18 }, { z: Z.PROP, occ: 130 });
        surf.brush({ z: Z.PROP, occ: 0 })
          .rect(tx + 8, 184, 5, 32, SLATE[1])
          .rect(tx + 83, 184, 5, 32, SLATE[1])
          .rect(tx + 22, 166, 18, 8, PAPER[3]); // plate of eggs + milk carton
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[650, 0, 20, 58], [1340, 0, 22, 56]]);
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: -10, gust: 8, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createMarks({ go: falling({ count: 70, speed: [190, 250], angle: 96, len: [5, 9], wind: 14, zones: [{ box: [0, 0, 750, 270], alpha: 0.0 }, { box: [750, 108, 690, 162], alpha: 0.0 }] }), look: 'streak', colors: RAIN, alpha: 0.5, air: 'rain' }));
      life.add(createLobes({ moves: rise({ from: [396, 204], dir: 0, len: 34, speed: 7, sway: 2 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseActor(res, simT, shot);
        },
        render(r, t, shot) {
          app.renderer.setScreenShake(0, 0);
          life.draw(r.batch, 0, r.camera);
          drawBrassCanister(r, 396, 210, { open: true, slip: true, glow: true });
          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          // Graham Reed seated at cafeteria table (x=1058): during the 60-minute blind spot, his face is an uncanny empty void!
          drawFacelessAnomaly(r, 1058, 210, t, { intensity: shot.index >= 2 ? 1.0 : 0.45 });
          if (shot.type === 'horror') {
            // Watcher eyes peering through the rain-streaked high frosted cafeteria window
            drawWatcherEyes(r, 1010, 78, t, { pairs: 2, spread: 34, red: shot.index === 4, alpha: 0.85 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          for (const lx of [220, 420, 860, 1060, 1260]) {
            r.addLight({ name: `caf_${lx}`, x: lx, y: 46, color: LIGHT_COLORS.cold, intensity: 1.25, radius: 240, kind: 'spot', dir: Math.PI * 0.5, angle: 52, edge: 18, width: 16, scatter: 0.52, front: 10 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 5: Harlan's Ledger (paras 66..84)
  // Archive cabinets (20 years of ledgers) -> midnight corridor -> Harlan's stark empty office
  // --------------------------------------------------------------------------
  5: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.14, type: 'hold',   x0: 0,   y0: 0, actorX0: 140, dir: 1, zoom: 1.0 },
      { u0: 0.14, u1: 0.50, type: 'follow', x0: 40,  y0: 0, actorX0: 140, actorX1: 880, speed: 20 },
      { u0: 0.50, u1: 0.66, type: 'pov',    x0: 880, y0: 0, zoom: 1.0, focusX: 0.56, focusY: 0.56 },
      { u0: 0.66, u1: 0.82, type: 'horror', x0: 940, y0: 0, actorX0: 1030, dir: 1, zoom: 1.0 },
      { u0: 0.82, u1: 1.00, type: 'horror', x0: 940, y0: 0, actorX0: 1030, dir: 1, zoom: 2.0, focusX: 0.64, focusY: 0.48 }, // Smooth zoom-in on Harlan's hollow silhouette in his empty office
    ],
    paint({ layers: L }, { stack, seed, worldW }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 50);
      paintCorridorBackdrop(bg1, stack, seed + 51);
      paintCinderblockHall(surf, putSurf, worldW, 216, 38);

      // Left (x: 40..440): 20 years of archive cabinets & blue-cloth ledgers
      for (let i = 0; i < 6; i++) {
        const cab = shapeRect(60 + i * 58, 92, 46, 124);
        putSurf(cab, formBevel(cab, { width: 2 }), SLATE, 2, 'panels', { cell: 24 }, { z: Z.PROP, occ: 170 });
        surf.brush({ z: Z.PROP - 0.01, occ: 0 }).rect(76 + i * 58, 108, 14, 4, PAPER[2]).rect(76 + i * 58, 146, 14, 4, PAPER[2]);
      }
      // Low floor strip lights along midnight corridor (x: 460..920)
      for (let sx = 490; sx < 900; sx += 90) {
        surf.brush({ z: Z.WALL - 0.02, occ: 0, emis: 110 }).rect(sx, 206, 26, 3, GLOW[2]);
      }
      // Right (x: 960..1440): Dr. Harlan Vance's stark, completely bare office (no photos, no calendar, only desk & clean blotter)
      const doorFrame = shapeRect(952, 76, 16, 140);
      putSurf(doorFrame, formBevel(doorFrame, { width: 2 }), SLATE, 1, 'panels', { cell: 16 }, { z: Z.PROP, occ: 170 });
      const desk = shapeRect(1140, 168, 124, 48);
      putSurf(desk, formBevel(desk, { width: 2 }), SLATE, 2, 'panels', { cell: 22 }, { z: Z.PROP, occ: 170 });
      // Clean green blotter & gray manuals behind him
      surf.brush({ z: Z.PROP - 0.01, occ: 0 }).rect(1166, 167, 56, 3, OLIVE[3]);
      const shelf = shapeRect(1310, 96, 86, 120);
      putSurf(shelf, formBevel(shelf, { width: 2 }), SLATE, 1, 'panels', { cell: 22 }, { z: Z.PROP, occ: 160 });
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[430, 0, 20, 56], [936, 0, 18, 60]]);
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 1, gust: 2, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseActor(res, simT, shot);
        },
        render(r, t, shot) {
          app.renderer.setScreenShake(0, 0);
          life.draw(r.batch, 0, r.camera);
          if (shot.actorX !== null && shot.type !== 'pov') {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
            if (shot.actorX < 940) addActorTorch(r, Math.round(shot.actorX), 216, shot.dir, t, 1.7);
          }
          if (shot.type === 'pov') {
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX: 0.56, sweepY: 0.56, strength: 2.5, angle: 26 });
          } else if (shot.type === 'horror') {
            // Dr. Harlan Vance seated behind desk — completely still, hollow, pale eyes under flat buzzing bulb
            const buzz = Math.sin(t * 27) > 0.92 ? 0.55 : 1.0;
            drawShadowStalker(r, 1236, 212, t, { scale: 0.92, proximity: 0.4 + shot.localU * 0.4, redEyes: false });
            drawWatcherEyes(r, 1236, 148, t, { pairs: 1, red: false, alpha: 0.92 });
            r.addLight({ name: 'office_buzz', x: 1210, y: 46, color: LIGHT_COLORS.cold, intensity: 1.55 * buzz, radius: 240, kind: 'spot', dir: Math.PI * 0.5, angle: 44, edge: 16, width: 14, scatter: 0.55, front: 10 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          r.addLight({ name: 'arch_lamp', x: 220, y: 48, color: LIGHT_COLORS.lamp, intensity: 1.15, radius: 220, kind: 'spot', dir: Math.PI * 0.5, angle: 46, edge: 16, width: 12, scatter: 0.55, front: 10 });
          r.addLight({ name: 'office_spill', x: 980, y: 120, color: LIGHT_COLORS.cold, intensity: 1.05, radius: 190, kind: 'point', scatter: 0.52 });
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 6: The Brass Hairpin (paras 85..109)
  // 3 AM empty locker room -> 12-hour vigil in Sub-Level Three -> midnight second canister
  // --------------------------------------------------------------------------
  6: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.14, type: 'hold',   x0: 0,   y0: 0, actorX0: 145, dir: 1, zoom: 1.0 },
      { u0: 0.14, u1: 0.48, type: 'follow', x0: 40,  y0: 0, actorX0: 145, actorX1: 820, speed: 20 },
      { u0: 0.48, u1: 0.64, type: 'pov',    x0: 780, y0: 0, zoom: 1.0, focusX: 0.52, focusY: 0.58 },
      { u0: 0.64, u1: 0.78, type: 'pov',    x0: 780, y0: 0, zoom: 1.9, focusX: 0.54, focusY: 0.62 }, // Smooth zoom-in on open brass canister & tarnished hairpin on blotter
      { u0: 0.78, u1: 0.90, type: 'horror', x0: 780, y0: 0, actorX0: 850, dir: 1, zoom: 1.0 },
      { u0: 0.90, u1: 1.00, type: 'horror', x0: 780, y0: 0, actorX0: 850, dir: 1, zoom: 2.0, focusX: 0.60, focusY: 0.50 }, // Smooth zoom-in on midnight canister & encroaching shadows
    ],
    paint({ layers: L }, { stack, seed, worldW }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 60);
      paintCorridorBackdrop(bg1, stack, seed + 61);
      paintCinderblockHall(surf, putSurf, worldW, 216, 38);

      // Left (x: 40..540): 3 AM empty staff locker room
      for (let i = 0; i < 10; i++) {
        const lkr = shapeRect(64 + i * 44, 96, 38, 120);
        putSurf(lkr, formBevel(lkr, { width: 1 }), SLATE, 2, 'panels', { cell: 18 }, { z: Z.PROP, occ: 160 });
        surf.brush({ z: Z.PROP - 0.01, occ: 0 })
          .rect(72 + i * 44, 108, 22, 3, SLATE[0])
          .rect(72 + i * 44, 114, 22, 3, SLATE[0])
          .rect(94 + i * 44, 152, 4, 8, BRONZE[2]);
      }
      // Wooden bench in locker room
      const bench = shapeRect(120, 194, 220, 8);
      putSurf(bench, formBevel(bench, { width: 1 }), TIMBER, 2, 'boards', { cell: 6, along: 'u' }, { z: Z.PROP - 0.01, occ: 130 });

      // Right (x: 780..1360): Sub-Level Three bay during the 12-hour vigil
      paintArchiveDesk(surf, putSurf, { x: 890, y: 170 });
      paintWallClock(surf, 940, 84, -Math.PI * 0.5);
      paintPneumaticConsole(surf, putSurf, 1040, 216);
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[580, 0, 20, 56], [1260, 0, 20, 58]]);
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 2, gust: 4, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [1116, 202], dir: 0, len: 42, speed: 8, sway: 2 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseActor(res, simT, shot);
        },
        render(r, t, shot) {
          app.renderer.setScreenShake(0, 0);
          life.draw(r.batch, 0, r.camera);
          // Open empty brass canister on desk + tiny brass hairpin gleam
          drawBrassCanister(r, 954, 170, { open: true, slip: false });
          r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 110 }).rect(936, 168, 7, 2, BRONZE[4]);
          // Second midnight canister in wire basket during horror beat
          if (shot.index >= 4) drawBrassCanister(r, 1116, 210, { open: true, slip: true, glow: true });
          if (shot.actorX !== null && shot.type !== 'pov') {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          if (shot.type === 'pov') {
            addPovFlashlight(r, r.camera.x, r.camera.y, W, H, t, { sweepX: 0.52, sweepY: 0.60, strength: 2.8, angle: 24 });
          } else if (shot.type === 'horror') {
            // As the 72-hour blind penalty begins at midnight, shadows & pale hands gather around the console
            drawShadowStalker(r, 1152, 216, t, { scale: 1.06, proximity: 0.5 + shot.localU * 0.4, redEyes: shot.index === 5 });
            drawReachingHands(r, 1056, 116, t, { count: 2, reach: Math.min(1, shot.localU * 1.9), dir: -1 });
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          r.addLight({ name: 'locker_fl', x: 260, y: 46, color: LIGHT_COLORS.cold, intensity: 1.35, radius: 260, kind: 'spot', dir: Math.PI * 0.5, angle: 54, edge: 18, width: 16, scatter: 0.52, front: 10 });
          r.addLight({ name: 'vigil_lamp', x: 940, y: 146, color: LIGHT_COLORS.lamp, intensity: 1.9, radius: 190, kind: 'spot', dir: Math.PI * 0.5, angle: 40, edge: 16, width: 10, scatter: 0.60, front: 8 });
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 7: The Hour Nobody Looks (paras 110..127)
  // 4:00 AM final blind hour -> glass security lobby booth -> push-bar exit -> misty pre-dawn road!
  // --------------------------------------------------------------------------
  7: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.14, type: 'hold',   x0: 0,   y0: 0, actorX0: 140, dir: 1, zoom: 1.0 },
      { u0: 0.14, u1: 0.46, type: 'follow', x0: 40,  y0: 0, actorX0: 140, actorX1: 680, speed: 20 },
      { u0: 0.46, u1: 0.62, type: 'horror', x0: 460, y0: 0, actorX0: 660, dir: 1, zoom: 1.0 },
      { u0: 0.62, u1: 0.76, type: 'horror', x0: 460, y0: 0, actorX0: 660, dir: 1, zoom: 1.7, focusX: 0.44, focusY: 0.54 }, // Smooth zoom-in on sleepy security guard looking straight past him!
      { u0: 0.76, u1: 1.00, type: 'follow', x0: 920, y0: 0, actorX0: 980, actorX1: 1320, speed: 18 }, // Stepping out into the cool pre-dawn access road without looking back!
    ],
    paint({ layers: L }, { stack, env, seed }) {
      const { bg2, bg1, surface: surf, fore } = L;
      const putSurf = makeSurfacePainter(surf, seed + 70);
      paintStormClouds(bg2, stack, env);
      paintCitySkyline(bg2, stack, seed + 71);
      // Left-to-center (x: 0..920): Dimmed pre-dawn ground-floor lobby & glass security booth
      const lCeil = shapeRect(0, 0, 920, 38);
      putSurf(lCeil, formBevel(lCeil, { width: 2 }), STONE, 1, 'courses', { cell: 16 }, { z: Z.SURFACE - 0.01, occ: 200 });
      const lWall = shapeRect(0, 38, 920, 178);
      putSurf(lWall, formFlat(), STONE, 1, 'courses', { cell: 14 }, { z: Z.WALL + 0.02, occ: 90 });
      const lFloor = shapeRect(0, 216, 920, 54);
      putSurf(lFloor, formBevel(lFloor, { width: 2 }), SLATE, 2, 'courses', { cell: 18, bond: 'slabs' }, { z: Z.SURFACE, occ: 210 });

      // Sub-Level Three desk with basement key left neatly on blotter (far left)
      paintArchiveDesk(surf, putSurf, { x: 64, y: 170 });
      // Glass security booth (x: 560..710)
      const boothBase = shapeRect(560, 152, 148, 64);
      putSurf(boothBase, formBevel(boothBase, { width: 2 }), SLATE, 2, 'panels', { cell: 20 }, { z: Z.PROP, occ: 160 });
      const boothGlass = shapeRect(566, 86, 136, 66);
      putSurf(boothGlass, formFlat(), BRINE, 1, 'panels', { cell: 28 }, { z: Z.PROP + 0.02, occ: 40 });
      // Steel exit door with push-bar (x: 848..912)
      const exitDoor = shapeRect(850, 92, 58, 124);
      putSurf(exitDoor, formBevel(exitDoor, { width: 2 }), SLATE, 3, 'panels', { cell: 20 }, { z: Z.PROP, occ: 160 });
      surf.brush({ z: Z.PROP - 0.02, occ: 0 }).rect(858, 154, 42, 5, BRONZE[3]).rect(864, 76, 30, 10, RED[3]);

      // Right (x: 920..1440): Pre-dawn open exterior — chain fence, yellow fence lights, wet asphalt access road!
      const road = shapeRect(920, 208, 520, 62);
      putSurf(road, formBevel(road, { width: 2 }), SLATE, 1, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 190 });
      paintChainFence(surf);
      paintStreetlamp(surf, putSurf, { x: 1080, topY: 46, groundY: 208, sign: false });
      paintStreetlamp(surf, putSurf, { x: 1310, topY: 46, groundY: 208, sign: false });
      bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });
      paintForeCorners(fore, [[908, 0, 20, 66]]);
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: -8, gust: 6, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [1160, 206], dir: 0, len: 52, speed: 6, sway: 4 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
      const res = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
      return {
        registerRamps: { MIST },
        reset() { life.reset(); },
        update(dt, simT, shot) {
          life.update(dt, camera);
          poseActor(res, simT, shot);
        },
        render(r, t, shot) {
          app.renderer.setScreenShake(0, 0);
          life.draw(r.batch, 0, r.camera);
          // Sleepy gate guard silhouette inside glass security booth (x=634)
          r.batch.style({ z: Z.PROP - 0.01, occ: 0 })
            .rect(624, 122, 20, 30, SLATE[1])
            .rect(628, 108, 12, 14, SLATE[2]);
          if (shot.type === 'horror') {
            // Uncanny cognitohazard: guard's eyes sweep straight past him without recognition
            drawWatcherEyes(r, 634, 114, t, { pairs: 1, red: false, alpha: 0.88 });
            drawFacelessAnomaly(r, Math.round(shot.actorX ?? 660), 216, t, { intensity: 0.85 });
          } else if (shot.actorX !== null) {
            const gy = shot.actorX < 920 ? 216 : 208;
            res.draw(r, Math.round(shot.actorX), gy, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          // Dimmed lobby lights + warm yellow fence lamps on pre-dawn access road
          r.addLight({ name: 'booth_light', x: 634, y: 98, color: LIGHT_COLORS.cold, intensity: 1.35, radius: 220, kind: 'point', scatter: 0.56 });
          r.addLight({ name: 'lobby_dim', x: 260, y: 48, color: LIGHT_COLORS.cold, intensity: 0.95, radius: 220, kind: 'spot', dir: Math.PI * 0.5, angle: 48, edge: 18, width: 14, scatter: 0.52, front: 10 });
          r.addLight({ name: 'fence_1', x: 1080, y: 74, color: LIGHT_COLORS.lamp, intensity: 1.65, radius: 260, kind: 'spot', dir: Math.PI * 0.52, angle: 36, edge: 16, width: 12, scatter: 0.64, front: 12 });
          r.addLight({ name: 'fence_2', x: 1310, y: 74, color: LIGHT_COLORS.lamp, intensity: 1.65, radius: 260, kind: 'spot', dir: Math.PI * 0.52, angle: 36, edge: 16, width: 12, scatter: 0.64, front: 12 });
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
  duration: 42,
  seed: 8200 + CH * 101,
  envOverrides: { air: spec.air, bloom: { intensity: 0.36, radius: 14, threshold: 0.66 } },
  shots: spec.shots,
  paintWorld: spec.paint,
  setupScene: spec.setup,
});
