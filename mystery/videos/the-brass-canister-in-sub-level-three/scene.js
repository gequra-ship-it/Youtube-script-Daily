// @ts-check
// Miya's Exit Interview — Episode 2: "The Brass Canister in Sub-Level Three"
// 100% Bespoke 7-Chapter Visual Design (ZERO recycled Ep1 monsters or cave corridors):
//   - Distinct 1960s institutional / cognitohazard / memory-bleed visual language & palettes
//   - Ch1: Warm yellow-lit Sub-Level Three bay + animated 2:14 AM canister drop + curled slip
//   - Ch2: 1968 sepia TB sanatorium ward memory bleed over bolted concrete bay (iron beds, vintage nurse)
//   - Ch3: Bright daytime institutional bay & sunlit break alcove + Arthur Bell in blue coveralls + vanishing key afterimage
//   - Ch4: Bright rain-streaked morning cafeteria + moving tray-carrier brushing past Graham's surreal wall-through faceless void (snaps back at 8:12!)
//   - Ch5: Floor-to-ceiling blue-cloth ledger archive -> Harlan Vance's blindingly bare sterile office + 28 drifting keepsake ghosts
//   - Ch6: 3 AM fluorescent locker room -> 12-hour vigil -> vivid summer rain tin-roof wooden porch memory bleed with two children
//   - Ch7: Pre-dawn tiled lobby + animated mail courier cart + sleepy guard booth -> cool misty pine-forest dawn access road escape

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
import { createBody } from '../../pixelcore/engine/body.js';
import { onTwo } from '../../pixelcore/engine/body/onTwo.js';

import {
  SLATE, BRICK, TIMBER, STONE, BRONZE, BRINE, PAPER, RED, GLOW, MIST, RAIN,
  LIGHT_COLORS, RESEARCHER_ROW,
} from '../../pixelcore/sets/palette.js';
import { boxOf, makeSurfacePainter, paintArchiveDesk } from '../../pixelcore/sets/props.js';
import { drawShotCutFade } from '../../pixelcore/sets/horror.js';
import { createMysteryFilm } from '../../pixelcore/sets/film.js';

const params = new URLSearchParams(globalThis.location?.search ?? '');
const CH = Math.max(1, Math.min(7, Number(params.get('ch')) || 1));

// ============================================================================
// EPISODE-2 EXCLUSIVE PALETTES (1960s institutional, sepia memory, cafeteria, pine dawn)
// ============================================================================
const INST_CREAM = [0x26241d, 0x3f3c32, 0x625d4e, 0x8d8672, 0xbab39e];
const HOSP_GREEN = [0x13201b, 0x1f362e, 0x315247, 0x4b7466, 0x719a8c];
const CAFE_TILE  = [0x1d252b, 0x313e47, 0x4e606e, 0x788e9e, 0xa8becd];
const SEPIA_MEM  = [0x1c140e, 0x382819, 0x60442a, 0x916a42, 0xc79d6c];
const PINE_DAWN  = [0x0c161b, 0x172930, 0x26424a, 0x41666e, 0x759ba2];
const BLUE_CLOTH = [0x141d2a, 0x223247, 0x364d6b, 0x526e91, 0x7894b8];
const STERILE    = [0x1e2226, 0x343a40, 0x525a63, 0x79838e, 0xa8b2bd];

function paintInstitutionalRoom(surf, putSurf, worldW, {
  upperRamp = INST_CREAM, lowerRamp = HOSP_GREEN, floorRamp = SLATE,
  floorY = 216, ceilH = 34, x0 = 0, x1 = worldW,
} = {}) {
  const w = Math.max(1, x1 - x0);
  const ceil = shapeRect(x0, 0, w, ceilH);
  putSurf(ceil, formFlat(), upperRamp, 0, 'panels', { cell: 24 }, { z: Z.SURFACE - 0.01, occ: 160 });
  const upper = shapeRect(x0, ceilH, w, 108);
  putSurf(upper, formFlat(), upperRamp, 2, 'panels', { cell: 28 }, { z: Z.WALL + 0.02, occ: 60 });
  const wainscot = shapeRect(x0, ceilH + 108, w, floorY - (ceilH + 108));
  putSurf(wainscot, formFlat(), lowerRamp, 2, 'courses', { cell: 12, bond: 'running' }, { z: Z.WALL + 0.01, occ: 80 });
  const floor = shapeRect(x0, floorY, w, 270 - floorY);
  putSurf(floor, formBevel(floor, { width: 1 }), floorRamp, 2, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 180 });
  // Chair rail molding & baseboard
  surf.brush({ z: Z.WALL, occ: 0 })
    .rect(x0, ceilH + 106, w, 4, upperRamp[0])
    .rect(x0, floorY - 5, w, 5, lowerRamp[0]);
}

function paintPneumaticConsole(surf, putSurf, x, floorY = 216) {
  // Olive-sage 1960s pneumatic console bolted to the wall
  const body = shapeRect(x, floorY - 78, 64, 78);
  putSurf(body, formBevel(body, { width: 2 }), HOSP_GREEN, 2, 'panels', { cell: 16 }, { z: Z.PROP, occ: 170 });
  // Vertical brushed steel shaft rising 2m to a DEAD-END WELDED STEEL CAP
  const pipe = shapeRect(x + 24, floorY - 156, 16, 80);
  putSurf(pipe, formRound({ box: boxOf(pipe), of: 'cylinder', bands: 4 }), STERILE, 2, 'panels', { cell: 10 }, { z: Z.PROP - 0.01, occ: 140 });
  const cap = shapeRect(x + 17, floorY - 164, 30, 9);
  putSurf(cap, formBevel(cap, { width: 1 }), STERILE, 3, 'panels', { cell: 8 }, { z: Z.PROP - 0.02, occ: 150 });
  const b = surf.brush({ z: Z.PROP - 0.03, occ: 0 });
  // Welded flange bolts, pressure dial, sending breach, brass lever & wire basket
  b.rect(x + 19, floorY - 161, 3, 3, BRONZE[3])
    .rect(x + 30, floorY - 161, 3, 3, BRONZE[3])
    .rect(x + 41, floorY - 161, 3, 3, BRONZE[3])
    .rect(x + 12, floorY - 70, 14, 14, PAPER[3]) // pressure gauge dial
    .rect(x + 18, floorY - 64, 4, 1, RED[3])
    .rect(x + 10, floorY - 50, 22, 24, SLATE[0]) // sending breach
    .rect(x + 46, floorY - 56, 4, 24, BRONZE[3]) // brass lever
    .rect(x + 44, floorY - 58, 8, 5, BRONZE[4])
    // Wire receiving basket
    .rect(x + 66, floorY - 26, 28, 26, SLATE[0])
    .line(x + 66, floorY - 26, x + 94, floorY - 26, STERILE[3], 1)
    .line(x + 66, floorY - 14, x + 94, floorY - 14, STERILE[2], 1)
    .line(x + 73, floorY - 26, x + 73, floorY, STERILE[2], 1)
    .line(x + 80, floorY - 26, x + 80, floorY, STERILE[2], 1)
    .line(x + 87, floorY - 26, x + 87, floorY, STERILE[2], 1);
  // Wall-mounted CCTV camera aimed directly at the welded steel cap
  b.rect(x - 56, floorY - 168, 20, 10, STERILE[3])
    .rect(x - 36, floorY - 166, 6, 6, SLATE[1])
    .rect(x - 53, floorY - 165, 3, 3, RED[3]);
}

function paintWallClock(surf, x, y, minAngle = 0) {
  const b = surf.brush({ z: Z.PROP - 0.02, occ: 0 });
  b.rect(x - 10, y - 10, 20, 20, STERILE[2])
    .rect(x - 8, y - 8, 16, 16, PAPER[3])
    .rect(x, y - 6, 1, 6, SLATE[0])
    .rect(x, y, Math.round(Math.cos(minAngle) * 5) || 5, 1, SLATE[0]);
}

function drawBrassCanister(r, x, y, opts = {}) {
  const open = opts.open ?? false;
  const slip = opts.slip ?? false;
  const b = r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: opts.glow ? 85 : 0 });
  b.rect(x - 5, y - 13, 10, 13, BRONZE[2])
    .rect(x - 4, y - 12, 3, 11, BRONZE[4])
    .rect(x - 5, y - 10, 10, 1, BRONZE[1])
    .rect(x - 5, y - 3, 10, 1, BRONZE[1]);
  if (!open) b.rect(x - 5, y - 15, 10, 2, BRONZE[3]);
  else b.rect(x + 7, y - 3, 8, 3, BRONZE[3]);
  if (slip) {
    // Curled pale typewritten request slip
    b.rect(x - 4, y - 22, 8, 10, PAPER[3])
      .rect(x - 3, y - 20, 6, 1, SLATE[1])
      .rect(x - 3, y - 18, 5, 1, SLATE[1])
      .rect(x - 3, y - 16, 4, 1, SLATE[1]);
  }
}

// Bespoke Ep2 Cognitohazard: Optical Blind-Spot Cutout (NO monster eyes! The viewer's gaze slides straight through to the background wall!)
function drawCognitoBlindspot(r, x, y, t, opts = {}) {
  const active = opts.active ?? true;
  const seated = opts.seated ?? false;
  const coatColor = opts.coatColor ?? STERILE[2];
  const b = r.batch.style({ z: Z.ACTOR - 0.01, occ: 0 });
  const bodyY = seated ? y - 34 : y - 44;
  // Completely ordinary torso, collar, sleeves & hands
  b.rect(x - 9, bodyY, 18, seated ? 22 : 30, coatColor)
    .rect(x - 7, bodyY + 2, 14, seated ? 18 : 26, STERILE[3])
    .rect(x - 4, bodyY - 3, 8, 4, PAPER[3]); // crisp white collar
  if (!seated) {
    b.rect(x - 7, y - 14, 5, 14, SLATE[1]).rect(x + 2, y - 14, 5, 14, SLATE[1]);
  }
  const hx = x - 7;
  const hy = bodyY - 19;
  if (!active) {
    // Normal tired human face (after 8:12 AM when the blind spot snaps back!)
    b.rect(hx + 1, hy + 1, 12, 15, SEPIA_MEM[4])
      .rect(hx + 1, hy, 12, 4, SLATE[1]) // hair
      .rect(hx + 4, hy + 7, 2, 2, SLATE[0])
      .rect(hx + 9, hy + 7, 2, 2, SLATE[0]);
    return;
  }
  // SURREAL OPTICAL BLIND-SPOT: background wall tiles show through where his face should be,
  // framed by subtle shifting translucent shimmer lines so the brain cannot lock onto features!
  b.rect(hx, hy, 14, 16, CAFE_TILE[1]);
  const shift = Math.floor(t * 9) % 4;
  for (let row = 0; row < 16; row += 4) {
    b.rect(hx, hy + ((row + shift) % 16), 14, 1, CAFE_TILE[2]);
  }
  const shimmer = Math.round(55 + 45 * Math.sin(t * 6.5));
  const be = r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: shimmer });
  be.rect(hx - 1, hy + 1, 1, 14, PAPER[2])
    .rect(hx + 14, hy + 1, 1, 14, PAPER[2])
    .rect(hx + 2, hy + ((Math.floor(t * 15)) % 14), 10, 1, PAPER[3]);
}

// Bespoke Ep2 Figure: Ordinary seated/standing coworker, Arthur in blue coveralls, or Harlan in gray cardigan
function drawCivilian(r, x, y, opts = {}) {
  const coat = opts.coat ?? BLUE_CLOTH[2];
  const shirt = opts.shirt ?? PAPER[2];
  const seated = opts.seated ?? false;
  const dir = opts.dir ?? 1;
  const b = r.batch.style({ z: Z.ACTOR, occ: 0 });
  const topY = seated ? y - 34 : y - 46;
  b.rect(x - 8, topY, 16, seated ? 20 : 28, coat)
    .rect(x - 3, topY + 2, 6, 12, shirt)
    .rect(x - 5, topY - 14, 10, 13, SEPIA_MEM[4]) // head
    .rect(x - 5, topY - 15, 10, 4, opts.hair ?? SLATE[1])
    .rect(x + (dir > 0 ? 1 : -3), topY - 9, 2, 2, SLATE[0]); // eye
  if (!seated) {
    b.rect(x - 6, y - 18, 5, 18, SLATE[1]).rect(x + 1, y - 18, 5, 18, SLATE[1]);
  }
}

// Bespoke Ep2 Visual: 1968 Sanatorium Hospital Bed & Vintage Nurse Ghostly Bleed
function drawSanatoriumBleed(r, x, y, t, alpha) {
  if (alpha <= 0.05) return;
  const flicker = alpha * (0.78 + 0.22 * Math.sin(t * 4.5));
  const emis = Math.round(95 * flicker);
  const b = r.batch.style({ z: Z.ACTOR - 0.03, occ: 0, emis });
  // Sepia ghost iron hospital bed frame + white sheets
  b.rect(x, y - 32, 3, 32, SEPIA_MEM[3])
    .rect(x + 62, y - 26, 3, 26, SEPIA_MEM[3])
    .rect(x + 2, y - 18, 61, 8, PAPER[3])
    .rect(x + 4, y - 22, 14, 5, PAPER[2]) // pillow
    .rect(x + 2, y - 10, 61, 3, SEPIA_MEM[2]);
  // Hanging sepia curtain rail & vintage nurse cap silhouette
  b.rect(x - 10, y - 92, 84, 2, SEPIA_MEM[3])
    .rect(x + 70, y - 90, 10, 68, SEPIA_MEM[2]);
  // Ghostly 1968 nurse standing calmly by the bed
  const nx = x + 84;
  b.rect(nx - 6, y - 44, 12, 30, PAPER[2]) // white uniform
    .rect(nx - 4, y - 56, 8, 11, SEPIA_MEM[4])
    .rect(nx - 5, y - 59, 10, 4, PAPER[3]); // starched nurse cap
}

// Bespoke Ep2 Visual: 28 Fading Keepsake Ghosts behind Dr. Harlan Vance (wristwatch, maple leaf, ticket, penny, button...)
function drawKeepsakeGhosts(r, cx, cy, t, progress) {
  const count = Math.max(4, Math.min(28, Math.floor(8 + progress * 20)));
  for (let i = 0; i < count; i++) {
    const col = i % 7;
    const row = Math.floor(i / 7);
    const drift = ((t * 4.5 + i * 3.7) % 24);
    const gx = cx - 84 + col * 28 + Math.round(Math.sin(t * 0.9 + i) * 2);
    const gy = cy - 10 - row * 22 - Math.round(drift * 0.35);
    const pulse = 0.45 + 0.55 * Math.sin(t * 2.1 + i * 1.3);
    const b = r.batch.style({ z: Z.WALL - 0.03, occ: 0, emis: Math.round(90 * pulse) });
    const kind = i % 4;
    if (kind === 0) {
      // Wristwatch silhouette
      b.rect(gx, gy - 5, 2, 10, BRONZE[3]).rect(gx - 2, gy - 2, 6, 4, BRONZE[4]);
    } else if (kind === 1) {
      // Faded train ticket
      b.rect(gx - 4, gy - 2, 9, 5, PAPER[2]).rect(gx - 2, gy, 5, 1, SLATE[1]);
    } else if (kind === 2) {
      // Pressed maple leaf / cedar sprig
      b.rect(gx - 2, gy - 2, 5, 5, SEPIA_MEM[3]).rect(gx, gy - 4, 1, 8, SEPIA_MEM[4]);
    } else {
      // Copper penny / collar button
      b.rect(gx - 2, gy - 2, 5, 5, BRONZE[4]).rect(gx - 1, gy - 1, 3, 3, BRONZE[2]);
    }
  }
}

function poseActor(res, simT, shot) {
  const walking = Boolean(shot && shot.walking);
  const dir = shot ? shot.dir : 1;
  res.heading = dir >= 0 ? 0 : Math.PI;
  if (walking && shot.actorX !== null) {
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

// ============================================================================
// 7 BESPOKE CHAPTERS FOR EPISODE 2
// ============================================================================
const CHAPTERS = {
  // --------------------------------------------------------------------------
  // CH 1: Two Fourteen in the Morning (paras 1..17)
  // Warm yellow-lit 1960s Sub-Level Three bay -> animated 2:14 AM brass canister drop ->
  // smooth close-up on curled typed slip -> walking out into the quiet institutional hall
  // --------------------------------------------------------------------------
  1: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.22, type: 'hold',   x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 1.0 }, // Open right in the warm Sub-Level Three bay!
      { u0: 0.22, u1: 0.44, type: 'hold',   x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 1.85, focusX: 0.60, focusY: 0.64 }, // Smooth zoom-in on animated 2:14 AM brass canister & curled slip!
      { u0: 0.44, u1: 0.64, type: 'hold',   x0: 760, y0: 0, actorX0: 840, dir: 1, zoom: 1.0 }, // Back to wide bay as Dennis drinks coffee
      { u0: 0.64, u1: 1.00, type: 'follow', x0: 720, y0: 0, actorX0: 800, actorX1: 160, speed: 19, dir: -1 }, // Reverse R->L walk down warm institutional hall toward freight elevator
    ],
    paint({ layers: L }, { seed, worldW }) {
      const { surface: surf } = L;
      const putSurf = makeSurfacePainter(surf, seed + 10);
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: INST_CREAM, lowerRamp: HOSP_GREEN, floorRamp: SLATE });
      // Freight elevator at far left (x: 42..116)
      const elev = shapeRect(42, 82, 72, 134);
      putSurf(elev, formBevel(elev, { width: 2 }), STERILE, 2, 'panels', { cell: 24 }, { z: Z.PROP, occ: 160 });
      surf.brush({ z: Z.PROP - 0.01, occ: 0 }).line(78, 84, 78, 216, SLATE[0], 2).rect(120, 136, 8, 14, BRONZE[3]);
      // Institutional wooden doors & notice boards along corridor
      for (const dx of [240, 460, 650]) {
        const door = shapeRect(dx, 92, 48, 124);
        putSurf(door, formBevel(door, { width: 2 }), TIMBER, 2, 'boards', { cell: 8, along: 'v' }, { z: Z.PROP, occ: 140 });
      }
      // Sub-Level Three Bay: archive desk, wall clock (2:14), olive pneumatic console, Dennis's folding chair & space heater
      paintArchiveDesk(surf, putSurf, { x: 856, y: 170 });
      paintWallClock(surf, 902, 78, 0.35);
      paintPneumaticConsole(surf, putSurf, 988, 216);
      // Space heater with glowing orange coils & green filing cabinets
      const heater = shapeRect(1112, 194, 24, 22);
      putSurf(heater, formBevel(heater, { width: 1 }), STERILE, 2, 'panels', { cell: 8 }, { z: Z.PROP, occ: 130 });
      surf.brush({ z: Z.PROP - 0.02, occ: 0, emis: 160 }).rect(1116, 199, 16, 3, RED[3]).rect(1116, 205, 16, 3, BRONZE[4]);
      for (let i = 0; i < 3; i++) {
        const cab = shapeRect(1160 + i * 38, 114, 34, 102);
        putSurf(cab, formBevel(cab, { width: 2 }), HOSP_GREEN, 1, 'panels', { cell: 22 }, { z: Z.PROP, occ: 160 });
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.42, crevice: 0.32 });
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 2, gust: 2, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [1068, 198], dir: 0, len: 30, speed: 6, sway: 2 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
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
          // Shift partner Dennis seated in his folding chair sipping coffee & reading newspaper
          drawCivilian(r, 1138, 212, { coat: SEPIA_MEM[2], shirt: PAPER[2], seated: true, dir: -1 });
          // Animated brass canister dropping down into the wire basket in Shot 1!
          const dropY = shot.index === 0 ? Math.min(210, 140 + Math.round(shot.localU * 220)) : 210;
          drawBrassCanister(r, 1068, dropY, { open: shot.index >= 1, slip: shot.index >= 1, glow: shot.index === 1 });
          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          // Warm yellow task lamp + gentle warm institutional ceiling lights (NOT dark blue cave!)
          r.addLight({ name: 'task_lamp', x: 904, y: 146, color: LIGHT_COLORS.lamp, intensity: 2.1, radius: 220, kind: 'spot', dir: Math.PI * 0.5, angle: 46, edge: 18, width: 12, scatter: 0.60, front: 8 });
          r.addLight({ name: 'heater_glow', x: 1124, y: 204, color: [1.0, 0.58, 0.25], intensity: 0.85, radius: 110, kind: 'point', scatter: 0.55 });
          for (const lx of [160, 440, 740, 1040]) {
            r.addLight({ name: `inst_${lx}`, x: lx, y: 42, color: LIGHT_COLORS.key, intensity: 1.15, radius: 240, kind: 'spot', dir: Math.PI * 0.5, angle: 56, edge: 20, width: 16, scatter: 0.48, front: 10 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 2: The Capped Pipe — 1968 Sanatorium Memory Bleed (paras 18..32)
  // Sepia 1968 rural TB sanatorium ward on left -> bolted Sub-Level Three bay on right
  // When bolts loosen, sepia 1968 hospital beds & vintage nurses bleed over the concrete walls!
  // --------------------------------------------------------------------------
  2: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.34, type: 'pan',    x0: 0,   y0: 0, x1: 380, y1: 0, speed: 16 }, // Smooth pan across sepia 1968 TB sanatorium ward
      { u0: 0.34, u1: 0.58, type: 'hold',   x0: 760, y0: 0, actorX0: 845, dir: 1, zoom: 1.0 }, // Bolted Sub-Level Three bay with two engineers & wrench cart
      { u0: 0.58, u1: 0.82, type: 'hold',   x0: 760, y0: 0, actorX0: 845, dir: 1, zoom: 1.75, focusX: 0.62, focusY: 0.54 }, // Smooth zoom as 1968 sepia ward hallucination overtakes the room!
      { u0: 0.82, u1: 1.00, type: 'hold',   x0: 760, y0: 0, actorX0: 845, dir: 1, zoom: 1.0 }, // Snaps back to stark concrete once third tech tightens the bolts
    ],
    paint({ layers: L }, { seed }) {
      const { surface: surf } = L;
      const putSurf = makeSurfacePainter(surf, seed + 20);
      // Left half (x: 0..720): 1968 Rural Tuberculosis Sanatorium Ward (warm sepia plaster, tall arched windows, iron hospital beds)
      paintInstitutionalRoom(surf, putSurf, 1440, { upperRamp: SEPIA_MEM, lowerRamp: TIMBER, floorRamp: SEPIA_MEM, x0: 0, x1: 720 });
      for (const wx of [70, 220, 370, 520]) {
        const win = shapeRect(wx, 52, 84, 88);
        putSurf(win, formBevel(win, { width: 2 }), PAPER, 2, 'panels', { cell: 20 }, { z: Z.WALL - 0.01, occ: 50 });
        surf.brush({ z: Z.WALL - 0.02, occ: 0 }).line(wx + 42, 52, wx + 42, 140, TIMBER[1], 2).line(wx, 96, wx + 84, 96, TIMBER[1], 2);
      }
      // Three 1968 iron hospital beds along the ward
      for (const bx of [84, 290, 495]) {
        surf.brush({ z: Z.PROP, occ: 0 })
          .rect(bx, 180, 4, 36, SLATE[1])
          .rect(bx + 76, 186, 4, 30, SLATE[1])
          .rect(bx + 4, 196, 72, 10, PAPER[3])
          .rect(bx + 6, 191, 18, 6, PAPER[2])
          .rect(bx + 4, 206, 72, 4, SEPIA_MEM[1]);
      }

      // Right half (x: 720..1440): Concrete Sub-Level Three bay with pneumatic console & red socket-wrench cart
      paintInstitutionalRoom(surf, putSurf, 1440, { upperRamp: INST_CREAM, lowerRamp: HOSP_GREEN, floorRamp: SLATE, x0: 720, x1: 1440 });
      paintPneumaticConsole(surf, putSurf, 1050, 216);
      const cart = shapeRect(962, 180, 44, 36);
      putSurf(cart, formBevel(cart, { width: 1 }), RED, 2, 'panels', { cell: 12 }, { z: Z.PROP, occ: 140 });
      bakeOcclusion(surf, { reach: 4, contact: 0.42, crevice: 0.32 });
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 2, gust: 3, seed });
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
          // Two maintenance engineers standing dazed near the unbolted casing
          drawCivilian(r, 1024, 216, { coat: BLUE_CLOTH[2], shirt: PAPER[2], dir: 1 });
          drawCivilian(r, 1138, 216, { coat: BLUE_CLOTH[2], shirt: PAPER[2], dir: -1 });
          // In Shot 2 (memory bleed!), the 1968 sepia sanatorium bed & vintage nurse materialize right inside the concrete bay!
          if (shot.index === 2) {
            drawSanatoriumBleed(r, 1010, 216, t, Math.min(1, shot.localU * 1.6));
          }
          if (shot.actorX !== null && shot.index >= 1) {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          // Warm golden-sepia sunlight pouring through 1968 sanatorium windows on the left!
          for (const wx of [112, 262, 412, 562]) {
            r.addLight({ name: `sun_${wx}`, x: wx, y: 78, color: [1.0, 0.86, 0.62], intensity: 1.7, radius: 220, kind: 'spot', dir: Math.PI * 0.42, angle: 44, edge: 18, width: 28, scatter: 0.62, front: 10 });
          }
          // Concrete bay fluorescent + sepia glow during hallucination
          const sepiaShift = shot.index === 2 ? [1.0, 0.82, 0.56] : LIGHT_COLORS.key;
          r.addLight({ name: 'bay_main', x: 1060, y: 46, color: sepiaShift, intensity: 1.45, radius: 270, kind: 'spot', dir: Math.PI * 0.5, angle: 56, edge: 18, width: 16, scatter: 0.52, front: 10 });
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 3: The Weight of a House Key (paras 33..46)
  // Bright daytime institutional lighting: Arthur Bell hands over his bent brass house key ->
  // canister shoots UP the welded pipe -> sunlit third-floor break alcove where his grief is gone
  // --------------------------------------------------------------------------
  3: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.36, type: 'follow', x0: 40,  y0: 0, actorX0: 140, actorX1: 680, speed: 19 }, // Single smooth daytime walk to the bay
      { u0: 0.36, u1: 0.56, type: 'hold',   x0: 560, y0: 0, actorX0: 680, dir: 1, zoom: 1.0 }, // Arthur hands over bent brass key at desk
      { u0: 0.56, u1: 0.74, type: 'hold',   x0: 560, y0: 0, actorX0: 680, dir: 1, zoom: 1.85, focusX: 0.65, focusY: 0.42 }, // Smooth zoom on welded pipe as vacuum pulls canister up!
      { u0: 0.74, u1: 1.00, type: 'hold',   x0: 960, y0: 0, actorX0: 1070, dir: 1, zoom: 1.0 }, // Bright sunlit break alcove with Arthur smiling calmly
    ],
    paint({ layers: L }, { seed, worldW }) {
      const { surface: surf } = L;
      const putSurf = makeSurfacePainter(surf, seed + 30);
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: INST_CREAM, lowerRamp: HOSP_GREEN, floorRamp: CAFE_TILE });
      // Bright daytime bay (x: 680..940)
      paintArchiveDesk(surf, putSurf, { x: 710, y: 170 });
      paintPneumaticConsole(surf, putSurf, 840, 216);
      // Third-floor break alcove (x: 1020..1420): wide sunlit window, wooden table, thermos, mugs
      const win = shapeRect(1110, 52, 190, 86);
      putSurf(win, formBevel(win, { width: 2 }), CAFE_TILE, 4, 'panels', { cell: 32 }, { z: Z.WALL - 0.01, occ: 40 });
      const tbl = shapeRect(1152, 174, 96, 10);
      putSurf(tbl, formBevel(tbl, { width: 1 }), TIMBER, 2, 'boards', { cell: 6, along: 'u' }, { z: Z.PROP, occ: 130 });
      surf.brush({ z: Z.PROP, occ: 0 })
        .rect(1160, 184, 5, 32, SLATE[1]).rect(1236, 184, 5, 32, SLATE[1])
        .rect(1188, 162, 6, 12, RED[2]).rect(1204, 168, 6, 6, PAPER[3]); // thermos + paper cup
      bakeOcclusion(surf, { reach: 4, contact: 0.40, crevice: 0.30 });
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 1, gust: 2, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [872, 62], dir: 0, len: 38, speed: 12, sway: 2 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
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
          // Arthur Bell in faded blue coveralls by the desk (Shots 1..2) and smiling calmly in the break alcove (Shot 3)
          if (shot.index <= 2) {
            drawCivilian(r, 814, 216, { coat: BLUE_CLOTH[3], shirt: PAPER[2], hair: STERILE[3], dir: -1 });
            // Golden glint of the bent brass house key on the desk blotter before launch
            if (shot.index === 1) {
              r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 120 }).rect(760, 167, 8, 3, BRONZE[4]);
            }
          } else {
            drawCivilian(r, 1226, 212, { coat: BLUE_CLOTH[3], shirt: PAPER[2], hair: STERILE[3], seated: true, dir: -1 });
            // Faint golden brass-key memory drifting up and vanishing from Arthur's empty coat pocket
            const fade = Math.max(0, 1 - shot.localU * 1.1);
            if (fade > 0.05) {
              const ky = 176 - Math.round(shot.localU * 34);
              r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: Math.round(130 * fade) }).rect(1214, ky, 8, 3, BRONZE[4]).rect(1212, ky - 1, 3, 5, BRONZE[3]);
            }
          }
          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          // Bright, clean daytime fluorescent lighting throughout Ch3
          for (const lx of [160, 440, 740, 900, 1200]) {
            r.addLight({ name: `day_${lx}`, x: lx, y: 42, color: LIGHT_COLORS.key, intensity: 1.55, radius: 260, kind: 'spot', dir: Math.PI * 0.5, angle: 60, edge: 20, width: 18, scatter: 0.45, front: 10 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 4: The Missed Window — 7:12 AM Cafeteria Cognitohazard (paras 47..65)
  // Bright rain-streaked wing cafeteria packed with normal workers + moving coworker brushing past
  // Graham's elbow while Graham sits with a surreal wall-through optical blind-spot (snaps back at 8:12!)
  // --------------------------------------------------------------------------
  4: {
    air: 'rain',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.22, type: 'hold',   x0: 40,  y0: 0, actorX0: 140, dir: 1, zoom: 1.0 }, // Midnight bay with cold unscheduled canister
      { u0: 0.22, u1: 0.50, type: 'pan',    x0: 560, y0: 0, x1: 820, y1: 0, speed: 15 }, // Smooth pan across bright rain-streaked cafeteria as coworkers ignore Graham
      { u0: 0.50, u1: 0.72, type: 'hold',   x0: 820, y0: 0, actorX0: 910, dir: 1, zoom: 1.0 }, // Seated across the aisle from Graham
      { u0: 0.72, u1: 1.00, type: 'hold',   x0: 820, y0: 0, actorX0: 910, dir: 1, zoom: 2.0, focusX: 0.54, focusY: 0.54 }, // Smooth zoom on Graham's surreal faceless void -> snaps back to normal face at 8:12!
    ],
    paint({ layers: L }, { seed, worldW }) {
      const { surface: surf } = L;
      const putSurf = makeSurfacePainter(surf, seed + 40);
      // Left (x: 0..540): Midnight bay
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: INST_CREAM, lowerRamp: HOSP_GREEN, floorRamp: SLATE, x0: 0, x1: 540 });
      paintArchiveDesk(surf, putSurf, { x: 170, y: 170 });
      paintPneumaticConsole(surf, putSurf, 300, 216);
      paintWallClock(surf, 215, 78, -Math.PI * 0.5);

      // Right (x: 540..1440): Bright Institutional Wing Cafeteria (pale blue-gray tile, high frosted rain windows, long tables, coffee urn)
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: CAFE_TILE, lowerRamp: STERILE, floorRamp: CAFE_TILE, x0: 540, x1: 1440 });
      for (const wx of [640, 820, 1000, 1180]) {
        const win = shapeRect(wx, 46, 136, 56);
        putSurf(win, formBevel(win, { width: 2 }), CAFE_TILE, 4, 'panels', { cell: 24 }, { z: Z.WALL - 0.01, occ: 40 });
      }
      // Double cafeteria doors + security badge reader
      const dd = shapeRect(566, 90, 56, 126);
      putSurf(dd, formBevel(dd, { width: 2 }), STERILE, 2, 'panels', { cell: 22 }, { z: Z.PROP, occ: 140 });
      surf.brush({ z: Z.PROP - 0.02, occ: 0 }).rect(626, 138, 6, 10, RED[3]);
      // Coffee urn counter & long cafeteria tables with breakfast plates
      const urn = shapeRect(686, 160, 48, 56);
      putSurf(urn, formBevel(urn, { width: 1 }), STERILE, 3, 'panels', { cell: 16 }, { z: Z.PROP, occ: 130 });
      for (const tx of [790, 990, 1190]) {
        const top = shapeRect(tx, 174, 118, 10);
        putSurf(top, formBevel(top, { width: 1 }), PAPER, 2, 'panels', { cell: 20 }, { z: Z.PROP, occ: 120 });
        surf.brush({ z: Z.PROP, occ: 0 })
          .rect(tx + 8, 184, 5, 32, SLATE[1]).rect(tx + 105, 184, 5, 32, SLATE[1])
          .rect(tx + 24, 167, 18, 7, PAPER[3]).rect(tx + 78, 167, 16, 7, PAPER[3]);
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.40, crevice: 0.30 });
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: -8, gust: 6, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createMarks({ go: falling({ count: 65, speed: [180, 240], angle: 96, len: [5, 9], wind: 12, zones: [{ box: [0, 0, 620, 270], alpha: 0.0 }, { box: [620, 104, 820, 166], alpha: 0.0 }] }), look: 'streak', colors: RAIN, alpha: 0.52, air: 'rain' }));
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
          drawBrassCanister(r, 380, 210, { open: true, slip: true, glow: true });
          // Normal cafeteria patrons & security officer by the doors
          drawCivilian(r, 646, 216, { coat: BLUE_CLOTH[1], shirt: PAPER[2], dir: 1 }); // security guard
          drawCivilian(r, 830, 212, { coat: HOSP_GREEN[2], shirt: PAPER[2], seated: true, dir: 1 });
          drawCivilian(r, 1230, 212, { coat: SEPIA_MEM[2], shirt: PAPER[2], seated: true, dir: -1 });
          // Moving technician carrying a breakfast tray walking right past Graham's elbow without slowing down!
          const passerX = 760 + Math.round(((t * 22) % 520));
          drawCivilian(r, passerX, 216, { coat: STERILE[2], shirt: PAPER[3], dir: 1 });
          r.batch.style({ z: Z.ACTOR - 0.01, occ: 0 }).rect(passerX + 6, 186, 14, 3, PAPER[3]); // tray
          // GRAHAM REED seated at center table (x=1078): surreal wall-through optical blind-spot until 8:12 AM (end of Shot 3)!
          const blindActive = !(shot.index === 3 && shot.localU > 0.78);
          drawCognitoBlindspot(r, 1078, 210, t, { active: blindActive, seated: true, coatColor: STERILE[2] });
          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          // Warm midnight desk lamp on left + bright cool fluorescent morning cafeteria on right
          r.addLight({ name: 'mid_lamp', x: 215, y: 146, color: LIGHT_COLORS.lamp, intensity: 1.8, radius: 200, kind: 'spot', dir: Math.PI * 0.5, angle: 44, edge: 16, width: 10, scatter: 0.58, front: 8 });
          for (const lx of [720, 940, 1140, 1320]) {
            r.addLight({ name: `caf_${lx}`, x: lx, y: 42, color: [0.92, 0.96, 1.0], intensity: 1.65, radius: 260, kind: 'spot', dir: Math.PI * 0.5, angle: 62, edge: 20, width: 18, scatter: 0.44, front: 10 });
          }
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 5: Harlan's Ledger — 28 Trades & The Empty Room (paras 66..84)
  // Floor-to-ceiling blue-cloth ledger archive -> Dr. Harlan Vance's blindingly bare sterile office
  // Behind Harlan, 28 faint translucent keepsake ghosts drift upward and dissolve into emptiness
  // --------------------------------------------------------------------------
  5: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.28, type: 'pan',    x0: 0,   y0: 0, x1: 320, y1: 0, speed: 15 }, // Pan across 20 years of blue-cloth ledgers
      { u0: 0.28, u1: 0.56, type: 'follow', x0: 320, y0: 0, actorX0: 420, actorX1: 980, speed: 20 }, // Single midnight walk to Harlan's ajar glowing door
      { u0: 0.56, u1: 0.78, type: 'hold',   x0: 960, y0: 0, actorX0: 1050, dir: 1, zoom: 1.0 }, // Stark, completely bare office — "an empty room with all the furniture removed"
      { u0: 0.78, u1: 1.00, type: 'hold',   x0: 960, y0: 0, actorX0: 1050, dir: 1, zoom: 1.85, focusX: 0.58, focusY: 0.48 }, // Smooth zoom on Harlan & 28 vanishing keepsake ghosts
    ],
    paint({ layers: L }, { seed, worldW }) {
      const { surface: surf } = L;
      const putSurf = makeSurfacePainter(surf, seed + 50);
      // Left (x: 0..940): Archive room & low-lit midnight corridor
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: INST_CREAM, lowerRamp: BLUE_CLOTH, floorRamp: SLATE, x0: 0, x1: 940 });
      // Towering shelves of 20 years of faded blue-cloth ledgers!
      for (let i = 0; i < 6; i++) {
        const sx = 46 + i * 74;
        const shelf = shapeRect(sx, 62, 62, 154);
        putSurf(shelf, formBevel(shelf, { width: 2 }), TIMBER, 1, 'boards', { cell: 12, along: 'u' }, { z: Z.PROP, occ: 160 });
        for (let row = 0; row < 4; row++) {
          for (let b = 0; b < 6; b++) {
            surf.brush({ z: Z.PROP - 0.01, occ: 0 }).rect(sx + 6 + b * 8, 72 + row * 34, 6, 24, BLUE_CLOTH[(b + row) % 3 + 1]);
          }
        }
      }
      // Low floor strip lights along midnight corridor
      for (let lx = 540; lx < 900; lx += 84) {
        surf.brush({ z: Z.WALL - 0.02, occ: 0, emis: 120 }).rect(lx, 206, 28, 3, GLOW[2]);
      }

      // Right (x: 940..1440): Dr. Harlan Vance's STARK, BLINDINGLY BARE STERILE OFFICE (zero pictures, zero calendar, pure gray minimalism)
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: STERILE, lowerRamp: STERILE, floorRamp: STERILE, x0: 940, x1: 1440 });
      const desk = shapeRect(1148, 170, 128, 46);
      putSurf(desk, formBevel(desk, { width: 2 }), STERILE, 1, 'panels', { cell: 24 }, { z: Z.PROP, occ: 150 });
      surf.brush({ z: Z.PROP - 0.01, occ: 0 }).rect(1176, 169, 64, 3, HOSP_GREEN[2]); // single clean blotter
      bakeOcclusion(surf, { reach: 4, contact: 0.40, crevice: 0.30 });
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: 1, gust: 1, seed });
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
          // Dr. Harlan Vance seated calmly behind his bare metal desk (neat gray cardigan, wire glasses)
          drawCivilian(r, 1228, 208, { coat: STERILE[2], shirt: PAPER[3], hair: STERILE[4], seated: true, dir: -1 });
          // 28 faint ghostly keepsake silhouettes drifting upward & vanishing behind Harlan!
          if (shot.index >= 2) {
            drawKeepsakeGhosts(r, 1228, 150, t, shot.index === 3 ? 0.5 + shot.localU * 0.5 : shot.localU * 0.5);
          }
          if (shot.actorX !== null) {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          r.addLight({ name: 'arch_warm', x: 240, y: 46, color: LIGHT_COLORS.lamp, intensity: 1.4, radius: 260, kind: 'spot', dir: Math.PI * 0.5, angle: 56, edge: 20, width: 14, scatter: 0.52, front: 10 });
          // Stark, flat, blindingly clean white overhead light in Harlan's empty office
          const buzz = Math.sin(t * 24) > 0.94 ? 0.72 : 1.0;
          r.addLight({ name: 'harlan_flat', x: 1200, y: 42, color: [0.95, 0.98, 1.0], intensity: 1.95 * buzz, radius: 280, kind: 'spot', dir: Math.PI * 0.5, angle: 64, edge: 20, width: 20, scatter: 0.42, front: 10 });
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 6: The Brass Hairpin — 3 AM Locker Room -> 12-Hour Vigil -> Summer Rain Porch Memory Bleed (paras 85..109)
  // Refusing to send his sister's brass hairpin -> midnight second canister opens a hauntingly
  // vivid summer rain cedar porch memory with two children sitting side by side on the top step!
  // --------------------------------------------------------------------------
  6: {
    air: 'rain',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.30, type: 'follow', x0: 0,   y0: 0, actorX0: 110, actorX1: 560, speed: 19 }, // 3 AM empty locker room walk
      { u0: 0.30, u1: 0.54, type: 'hold',   x0: 460, y0: 0, actorX0: 560, dir: 1, zoom: 1.0 }, // 12-hour vigil at desk with brass hairpin & open canister
      { u0: 0.54, u1: 0.76, type: 'hold',   x0: 960, y0: 0, zoom: 1.0 }, // Midnight second slip opens the forgotten Summer Rain Wooden Porch!
      { u0: 0.76, u1: 1.00, type: 'hold',   x0: 960, y0: 0, zoom: 1.65, focusX: 0.54, focusY: 0.62 }, // Smooth zoom on the two children on the wet cedar porch steps
    ],
    paint({ layers: L }, { seed, worldW }) {
      const { surface: surf } = L;
      const putSurf = makeSurfacePainter(surf, seed + 60);
      // Left-to-center (x: 0..920): 3 AM staff locker room + Sub-Level Three vigil desk
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: INST_CREAM, lowerRamp: HOSP_GREEN, floorRamp: SLATE, x0: 0, x1: 920 });
      for (let i = 0; i < 8; i++) {
        const lkr = shapeRect(56 + i * 44, 94, 38, 122);
        putSurf(lkr, formBevel(lkr, { width: 1 }), BLUE_CLOTH, 2, 'panels', { cell: 18 }, { z: Z.PROP, occ: 150 });
        surf.brush({ z: Z.PROP - 0.01, occ: 0 }).rect(64 + i * 44, 108, 22, 3, SLATE[0]).rect(86 + i * 44, 150, 4, 8, BRONZE[3]);
      }
      paintArchiveDesk(surf, putSurf, { x: 590, y: 170 });
      paintWallClock(surf, 640, 78, -Math.PI * 0.5);
      paintPneumaticConsole(surf, putSurf, 740, 216);

      // Right (x: 920..1440): VIVID SUMMER RAIN WOODEN PORCH MEMORY (tin roof, wet cedar boards, garden edge, warm porch bulb!)
      const sky = shapeRect(920, 0, 520, 270);
      putSurf(sky, formFlat(), PINE_DAWN, 1, 'panels', { cell: 40 }, { z: Z.WALL + 0.04, occ: 0 });
      // Slanted tin porch roof & gutter
      const roof = shapePoly([[940, 36], [1420, 56], [1420, 72], [940, 52]]);
      putSurf(roof, formBevel(roof, { width: 2 }), STERILE, 2, 'panels', { cell: 18 }, { z: Z.SURFACE - 0.01, occ: 160 });
      // Wooden porch posts & cedar wall clapboards
      const houseWall = shapeRect(940, 52, 160, 164);
      putSurf(houseWall, formFlat(), SEPIA_MEM, 2, 'boards', { cell: 8, along: 'u' }, { z: Z.WALL, occ: 110 });
      // Warm glowing porch window
      surf.brush({ z: Z.WALL - 0.01, occ: 0, emis: 120 }).rect(984, 92, 54, 62, BRONZE[4]).rect(1010, 92, 2, 62, TIMBER[1]).rect(984, 122, 54, 2, TIMBER[1]);
      // Wet cedar porch deck & top steps
      const deck = shapeRect(940, 198, 290, 22);
      putSurf(deck, formBevel(deck, { width: 1 }), TIMBER, 2, 'boards', { cell: 6, along: 'u' }, { z: Z.SURFACE, occ: 160 });
      const step2 = shapeRect(1210, 218, 60, 18);
      putSurf(step2, formBevel(step2, { width: 1 }), TIMBER, 1, 'boards', { cell: 6, along: 'u' }, { z: Z.SURFACE, occ: 160 });
      const garden = shapeRect(920, 236, 520, 34);
      putSurf(garden, formFlat(), HOSP_GREEN, 1, 'courses', { cell: 12 }, { z: Z.SURFACE, occ: 170 });
      // Porch pillar
      const post = shapeRect(1212, 62, 10, 136);
      putSurf(post, formBevel(post, { width: 1 }), TIMBER, 2, 'boards', { cell: 6, along: 'v' }, { z: Z.PROP, occ: 130 });
      bakeOcclusion(surf, { reach: 4, contact: 0.40, crevice: 0.30 });
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: -12, gust: 10, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      // Silver summer rain drumming off the tin roof on the porch side only!
      life.add(createMarks({ go: falling({ count: 130, speed: [230, 300], angle: 98, len: [7, 12], wind: 18, zones: [{ box: [0, 0, 920, 270], alpha: 0.0 }, { box: [940, 56, 278, 144], alpha: 0.0 }] }), look: 'streak', colors: RAIN, alpha: 0.78, air: 'rain' }));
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
          // Open empty canister + glinting tarnished brass hairpin on desk
          drawBrassCanister(r, 650, 170, { open: true, slip: false });
          r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 140 }).rect(632, 168, 8, 2, BRONZE[4]);
          // Two small children sitting side by side on the top cedar porch step with knees tucked, watching the summer rain!
          const b = r.batch.style({ z: Z.ACTOR, occ: 0 });
          // Child 1 (left)
          b.rect(1168, 178, 11, 20, BLUE_CLOTH[3]).rect(1170, 168, 8, 10, SEPIA_MEM[4]).rect(1170, 166, 8, 4, TIMBER[1]);
          // Child 2 (sister, shoulders brushing close)
          b.rect(1181, 180, 11, 18, RED[2]).rect(1183, 170, 8, 10, SEPIA_MEM[4]).rect(1182, 168, 10, 5, TIMBER[0]);
          // Silver rainwater threads spilling from the clogged gutter!
          const dripB = r.batch.style({ z: Z.PROP - 0.02, occ: 0, emis: 80 });
          for (let i = 0; i < 4; i++) {
            const dy = (Math.floor(t * 95 + i * 44) % 168);
            dripB.rect(1234 + i * 4, 68 + dy, 1, 10, RAIN[2]);
          }
          if (shot.actorX !== null && shot.index <= 1) {
            res.draw(r, Math.round(shot.actorX), 216, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          r.addLight({ name: 'lkr_fl', x: 240, y: 42, color: LIGHT_COLORS.cold, intensity: 1.4, radius: 260, kind: 'spot', dir: Math.PI * 0.5, angle: 56, edge: 18, width: 16, scatter: 0.48, front: 10 });
          r.addLight({ name: 'vigil_lamp', x: 640, y: 146, color: LIGHT_COLORS.lamp, intensity: 1.9, radius: 210, kind: 'spot', dir: Math.PI * 0.5, angle: 44, edge: 16, width: 10, scatter: 0.58, front: 8 });
          // Warm golden-amber porch light illuminating the two children against the cool blue summer rain!
          r.addLight({ name: 'porch_bulb', x: 1120, y: 78, color: [1.0, 0.84, 0.55], intensity: 2.2, radius: 240, kind: 'spot', dir: Math.PI * 0.46, angle: 58, edge: 20, width: 14, scatter: 0.62, front: 10 });
          drawShotCutFade(r, r.camera.x, r.camera.y, W, H, shot.cutFade);
        },
      };
    },
  },

  // --------------------------------------------------------------------------
  // CH 7: The Hour Nobody Looks — 4:00 AM Invisible Exit -> Pine-Forest Dawn Road (paras 110..127)
  // Dimmed tiled lobby with glass security booth & animated mail courier cart passing straight by ->
  // pushing open the steel exit door into a cool misty pine-forest dawn access road!
  // --------------------------------------------------------------------------
  7: {
    air: 'mist',
    worldW: 1440,
    worldH: 270,
    shots: [
      { u0: 0.00, u1: 0.34, type: 'follow', x0: 40,  y0: 0, actorX0: 120, actorX1: 620, speed: 19 }, // 4:00 AM calm walk through dimmed lobby past mail courier cart
      { u0: 0.34, u1: 0.54, type: 'hold',   x0: 420, y0: 0, actorX0: 620, dir: 1, zoom: 1.0 }, // Passing glass security booth — sleepy guard's eyes sweep right past him
      { u0: 0.54, u1: 0.72, type: 'hold',   x0: 420, y0: 0, actorX0: 620, dir: 1, zoom: 1.7, focusX: 0.46, focusY: 0.52 }, // Smooth zoom on guard & narrator's unseen optical blind-spot
      { u0: 0.72, u1: 1.00, type: 'follow', x0: 880, y0: 0, actorX0: 940, actorX1: 1340, speed: 17 }, // Stepping outside onto the cool misty pine-forest pre-dawn access road!
    ],
    paint({ layers: L }, { seed, worldW }) {
      const { surface: surf } = L;
      const putSurf = makeSurfacePainter(surf, seed + 70);
      // Left-to-center (x: 0..880): Dimmed pre-dawn tiled ground-floor lobby & glass security booth
      paintInstitutionalRoom(surf, putSurf, worldW, { upperRamp: STERILE, lowerRamp: CAFE_TILE, floorRamp: CAFE_TILE, x0: 0, x1: 880 });
      // Glass security booth (x: 520..680)
      const boothBase = shapeRect(520, 152, 160, 64);
      putSurf(boothBase, formBevel(boothBase, { width: 2 }), STERILE, 2, 'panels', { cell: 20 }, { z: Z.PROP, occ: 150 });
      const boothGlass = shapeRect(526, 84, 148, 68);
      putSurf(boothGlass, formFlat(), CAFE_TILE, 3, 'panels', { cell: 28 }, { z: Z.PROP + 0.02, occ: 30 });
      // Push-bar glass/steel main exit door (x: 806..872)
      const exitDoor = shapeRect(808, 90, 62, 126);
      putSurf(exitDoor, formBevel(exitDoor, { width: 2 }), STERILE, 2, 'panels', { cell: 20 }, { z: Z.PROP, occ: 150 });
      surf.brush({ z: Z.PROP - 0.02, occ: 0, emis: 120 }).rect(820, 74, 34, 10, RED[3]); // glowing EXIT sign
      surf.brush({ z: Z.PROP - 0.02, occ: 0 }).rect(816, 154, 46, 5, BRONZE[4]); // push-bar

      // Right (x: 880..1440): COOL MISTY PINE-FOREST PRE-DAWN ACCESS ROAD (brand-new outdoor biome — NO Ep1 city!)
      const dawnSky = shapeRect(880, 0, 560, 210);
      putSurf(dawnSky, formFlat(), PINE_DAWN, 3, 'panels', { cell: 48 }, { z: Z.WALL + 0.05, occ: 0 });
      // Pale pre-dawn horizon band
      surf.brush({ z: Z.WALL + 0.04, occ: 0 }).rect(880, 138, 560, 72, PINE_DAWN[4]);
      // Layered pine-tree silhouettes along the valley access road
      for (let tx = 910; tx < 1420; tx += 36) {
        const th = 78 + ((tx * 17) % 44);
        const tri = shapePoly([[tx, 208 - th], [tx - 18, 208], [tx + 18, 208]]);
        putSurf(tri, formFlat(), PINE_DAWN, 0, 'panels', { cell: 12 }, { z: Z.WALL + 0.01, occ: 80 });
      }
      // Open chain-link service gate post & wet gravel/asphalt access road
      const road = shapeRect(880, 208, 560, 62);
      putSurf(road, formBevel(road, { width: 1 }), SLATE, 2, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 170 });
      // Simple yellow fence lamp posts (different from Ep1 city streetlamps)
      for (const lx of [1040, 1280]) {
        surf.brush({ z: Z.PROP, occ: 0 }).rect(lx, 86, 4, 122, STERILE[2]).rect(lx - 4, 82, 12, 5, BRONZE[3]);
      }
      bakeOcclusion(surf, { reach: 4, contact: 0.40, crevice: 0.30 });
    },
    setup({ app, stack, seed, W, H, camera }) {
      const wind = createWind({ x: -6, gust: 4, seed });
      const life = createLife({ wind, view: [W, H], seed, layers: stack });
      life.add(createLobes({ moves: rise({ from: [1150, 206], dir: 0, len: 56, speed: 5, sway: 4 }), look: veil({ ramp: 'MIST' }), colors: [MIST[2], MIST[1], MIST[0]] }));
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
          // Sleepy gate guard inside glass booth resting chin on hand + tiny desk fan
          drawCivilian(r, 600, 164, { coat: BLUE_CLOTH[1], shirt: PAPER[2], seated: true, dir: 1 });
          r.batch.style({ z: Z.PROP - 0.02, occ: 0 }).rect(632, 142, 8, 10, STERILE[3]);
          // Animated night courier pushing a mail cart right past the narrator in the lobby!
          const cartX = 480 - Math.round(((t * 24) % 420));
          drawCivilian(r, cartX, 216, { coat: HOSP_GREEN[2], shirt: PAPER[2], dir: -1 });
          r.batch.style({ z: Z.ACTOR - 0.01, occ: 0 }).rect(cartX - 24, 188, 20, 24, STERILE[3]).rect(cartX - 22, 192, 16, 6, PAPER[3]);
          if (shot.index === 1 || shot.index === 2) {
            // Unseen optical blind-spot right in front of the sleepy security guard!
            drawCognitoBlindspot(r, Math.round(shot.actorX ?? 620), 216, t, { active: true, seated: false, coatColor: SLATE[2] });
          } else if (shot.actorX !== null) {
            const gy = shot.actorX < 880 ? 216 : 208;
            res.draw(r, Math.round(shot.actorX), gy, Z.ACTOR, 'researcher');
          }
          life.draw(r.batch, 1); life.drawFx(r.fx); life.lights(r);
          r.addLight({ name: 'lobby_1', x: 240, y: 42, color: LIGHT_COLORS.cold, intensity: 1.25, radius: 260, kind: 'spot', dir: Math.PI * 0.5, angle: 58, edge: 18, width: 16, scatter: 0.46, front: 10 });
          r.addLight({ name: 'booth_l', x: 600, y: 92, color: LIGHT_COLORS.key, intensity: 1.55, radius: 230, kind: 'point', scatter: 0.52 });
          // Pre-dawn cool teal sky glow + warm yellow fence lamps along the pine access road
          r.addLight({ name: 'fence_a', x: 1042, y: 90, color: [1.0, 0.88, 0.58], intensity: 1.75, radius: 250, kind: 'spot', dir: Math.PI * 0.5, angle: 44, edge: 18, width: 12, scatter: 0.62, front: 10 });
          r.addLight({ name: 'fence_b', x: 1282, y: 90, color: [1.0, 0.88, 0.58], intensity: 1.75, radius: 250, kind: 'spot', dir: Math.PI * 0.5, angle: 44, edge: 18, width: 12, scatter: 0.62, front: 10 });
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
  envOverrides: { air: spec.air, bloom: { intensity: 0.34, radius: 14, threshold: 0.68 } },
  shots: spec.shots,
  paintWorld: spec.paint,
  setupScene: spec.setup,
});
