// @ts-check
// Parametric Biome & Architectural Environment Builders for Miya's Exit Interview.
// Covers all major settings across the 90+ daily SCP mystery scripts with zero copy-paste monotony:
//   - BIOME_PALETTES              : curated era/mood ramps (institutional cream, sage, sepia, sterile, snow, ocean, aquarium, forest dawn, crimson bridge)
//   - paintInstitutionalInterior(): 1960s/1980s hospital, lab, office, cafeteria, archive rooms
//   - paintForestBiome()          : misty pine/woodland forest, gravel road, wooden cabin/porch
//   - paintSnowMountainBiome()    : jagged alpine peaks, snowdrifts, icy trail
//   - paintOceanShipBiome()       : open sea horizon, storm swells, ship deck, railing & cabin
//   - paintAquariumLabBiome()     : subterranean illuminated glass tank walls & steel observation walkway
//   - paintControlRoomBiome()     : radio station / radar / space warship bridge consoles & viewport

import { PLACES as institution } from './places/institution.js';
import { PLACES as settlement } from './places/settlement.js';
import { PLACES as nature } from './places/nature.js';
import { PLACES as water } from './places/water.js';
import { PLACES as works } from './places/works.js';
import {
  Z, shapeRect, shapePoly, formFlat, formBevel, formRelief, patternOf, paintSurface,
} from '../engine/pixelcore.js';
import { SLATE, TIMBER, STONE, BRONZE, BRINE, PAPER, RED, GLOW } from './palette.js';

export const BIOME_PALETTES = {
  INST_CREAM: [0x26241d, 0x3f3c32, 0x625d4e, 0x8d8672, 0xbab39e],
  HOSP_GREEN: [0x13201b, 0x1f362e, 0x315247, 0x4b7466, 0x719a8c],
  CAFE_TILE:  [0x1d252b, 0x313e47, 0x4e606e, 0x788e9e, 0xa8becd],
  SEPIA_MEM:  [0x1c140e, 0x382819, 0x60442a, 0x916a42, 0xc79d6c],
  STERILE:    [0x1e2226, 0x343a40, 0x525a63, 0x79838e, 0xa8b2bd],
  PINE_DAWN:  [0x0c161b, 0x172930, 0x26424a, 0x41666e, 0x759ba2],
  SNOW_ICE:   [0x151e29, 0x29394d, 0x4c6582, 0x85a0bd, 0xc8d9eb],
  DEEP_SEA:   [0x061018, 0x0c1f2e, 0x15354a, 0x23526e, 0x3d7999],
  AQUA_TANK:  [0x071a1d, 0x0f3338, 0x1a5459, 0x2c7d82, 0x52b0b0],
  BRIDGE_HUD: [0x090c12, 0x141b26, 0x222e40, 0x364761, 0x566d8f],
};

// 1. Institutional Interior (Hospital / Lab / Office / Cafeteria / Archive)
export function paintInstitutionalInterior(surf, putSurf, {
  x0 = 0, x1 = 1440, floorY = 216, ceilH = 34,
  upperRamp = BIOME_PALETTES.INST_CREAM,
  lowerRamp = BIOME_PALETTES.HOSP_GREEN,
  floorRamp = SLATE,
  windows = [],
  doors = [],
} = {}) {
  const w = Math.max(1, x1 - x0);
  const ceil = shapeRect(x0, 0, w, ceilH);
  putSurf(ceil, formFlat(), upperRamp, 0, 'panels', { cell: 24 }, { z: Z.SURFACE - 0.01, occ: 160 });
  const upper = shapeRect(x0, ceilH, w, 108);
  putSurf(upper, formFlat(), upperRamp, 2, 'panels', { cell: 28 }, { z: Z.WALL + 0.02, occ: 60 });
  const lower = shapeRect(x0, ceilH + 108, w, floorY - (ceilH + 108));
  putSurf(lower, formFlat(), lowerRamp, 2, 'courses', { cell: 12, bond: 'running' }, { z: Z.WALL + 0.01, occ: 80 });
  const floor = shapeRect(x0, floorY, w, 270 - floorY);
  putSurf(floor, formBevel(floor, { width: 1 }), floorRamp, 2, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 180 });
  surf.brush({ z: Z.WALL, occ: 0 })
    .rect(x0, ceilH + 106, w, 4, upperRamp[0])
    .rect(x0, floorY - 5, w, 5, lowerRamp[0]);
  for (const wx of windows) {
    const win = shapeRect(wx, ceilH + 16, 120, 60);
    putSurf(win, formBevel(win, { width: 2 }), BIOME_PALETTES.CAFE_TILE, 4, 'panels', { cell: 24 }, { z: Z.WALL - 0.01, occ: 40 });
  }
  for (const dx of doors) {
    const dr = shapeRect(dx, floorY - 124, 52, 124);
    putSurf(dr, formBevel(dr, { width: 2 }), TIMBER, 2, 'boards', { cell: 8, along: 'v' }, { z: Z.PROP, occ: 140 });
  }
}

// 2. Misty Pine Forest / Woodland Trail (Dawn, Dusk, Night, Rain)
export function paintForestBiome(bg2, bg1, surf, putSurf, stack, {
  x0 = 0, x1 = 1440, groundY = 208, seed = 301,
  skyRamp = BIOME_PALETTES.PINE_DAWN,
  groundRamp = SLATE,
  lampXs = [],
} = {}) {
  const w = Math.max(1, x1 - x0);
  if (bg2) {
    const sky = shapeRect(0, 0, bg2.w, bg2.h);
    paintSurface(bg2, sky, formFlat(), {
      ramp: skyRamp.map((c) => stack.tone('bg2', c)),
      body: 2, pattern: patternOf('panels', { cell: 48, seed }), wear: 0.15, occ: 0, seed,
    }, { z: 0.9 });
    bg2.brush({ z: 0.85, occ: 0 }).rect(0, Math.round(bg2.h * 0.52), bg2.w, Math.round(bg2.h * 0.48), stack.tone('bg2', skyRamp[4]));
  }
  if (bg1) {
    for (let tx = 18; tx < bg1.w; tx += 30) {
      const th = 72 + ((tx * 19 + seed) % 52);
      const tri = shapePoly([[tx, bg1.h - th], [tx - 17, bg1.h], [tx + 17, bg1.h]]);
      paintSurface(bg1, tri, formFlat(), {
        ramp: skyRamp.map((c) => stack.tone('bg1', c)),
        body: 0, pattern: patternOf('panels', { cell: 12, seed: tx }), wear: 0.1, occ: 0, seed: tx,
      }, { z: 0.65 });
    }
  }
  for (let tx = x0 + 24; tx < x1; tx += 46) {
    const th = 84 + ((tx * 23 + seed) % 48);
    const tri = shapePoly([[tx, groundY - th], [tx - 20, groundY], [tx + 20, groundY]]);
    putSurf(tri, formFlat(), skyRamp, 0, 'panels', { cell: 14 }, { z: Z.WALL + 0.01, occ: 70 });
  }
  const road = shapeRect(x0, groundY, w, 270 - groundY);
  putSurf(road, formBevel(road, { width: 1 }), groundRamp, 2, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 180 });
  for (const lx of lampXs) {
    surf.brush({ z: Z.PROP, occ: 0 }).rect(lx, groundY - 122, 4, 122, BIOME_PALETTES.STERILE[2]).rect(lx - 4, groundY - 126, 12, 5, BRONZE[3]);
  }
}

// 3. Snow Mountain & Alpine Ridge (Blizzard / Yeti / High-Altitude Scripts)
export function paintSnowMountainBiome(bg2, bg1, surf, putSurf, stack, {
  x0 = 0, x1 = 1440, groundY = 212, seed = 401,
} = {}) {
  const S = BIOME_PALETTES.SNOW_ICE;
  if (bg2) {
    const sky = shapeRect(0, 0, bg2.w, bg2.h);
    paintSurface(bg2, sky, formFlat(), {
      ramp: S.map((c) => stack.tone('bg2', c)),
      body: 1, pattern: patternOf('panels', { cell: 48, seed }), wear: 0.1, occ: 0, seed,
    }, { z: 0.9 });
    // Jagged distant mountain ridge
    const ridge = shapePoly([[0, bg2.h], [0, 118], [90, 62], [185, 110], [290, 44], [395, 102], [510, 56], [bg2.w, 108], [bg2.w, bg2.h]]);
    paintSurface(bg2, ridge, formBevel(ridge, { width: 3 }), {
      ramp: S.map((c) => stack.tone('bg2', c)),
      body: 3, pattern: patternOf('courses', { cell: 18, seed }), wear: 0.2, occ: 0, seed,
    }, { z: 0.78 });
  }
  if (bg1) {
    const mid = shapePoly([[0, bg1.h], [0, 148], [140, 108], [280, 142], [440, 96], [620, 138], [bg1.w, 116], [bg1.w, bg1.h]]);
    paintSurface(bg1, mid, formBevel(mid, { width: 2 }), {
      ramp: S.map((c) => stack.tone('bg1', c)),
      body: 2, pattern: patternOf('courses', { cell: 16, seed: seed + 3 }), wear: 0.2, occ: 0, seed: seed + 3,
    }, { z: 0.6 });
  }
  // Snowdrifts & icy ground trail
  const drift = shapePoly([[x0, 270], [x0, groundY + 4], [x0 + (x1 - x0) * 0.35, groundY - 6], [x0 + (x1 - x0) * 0.7, groundY + 4], [x1, groundY - 4], [x1, 270]]);
  putSurf(drift, formRelief({ shape: drift, round: 6, bumps: [[0.04, 10]], seed }), S, 4, 'courses', { cell: 20 }, { z: Z.SURFACE, occ: 160 });
}

// 4. Ocean & Ship Deck (Whaling Ship / Island / Lighthouse Scripts)
export function paintOceanShipBiome(bg2, bg1, surf, putSurf, stack, {
  x0 = 0, x1 = 1440, deckY = 204, seed = 501,
} = {}) {
  const O = BIOME_PALETTES.DEEP_SEA;
  const w = Math.max(1, x1 - x0);
  if (bg2) {
    const sky = shapeRect(0, 0, bg2.w, 142);
    paintSurface(bg2, sky, formFlat(), {
      ramp: O.map((c) => stack.tone('bg2', c)),
      body: 1, pattern: patternOf('panels', { cell: 48, seed }), wear: 0.1, occ: 0, seed,
    }, { z: 0.9 });
    const sea = shapeRect(0, 142, bg2.w, bg2.h - 142);
    paintSurface(bg2, sea, formFlat(), {
      ramp: O.map((c) => stack.tone('bg2', c)),
      body: 2, pattern: patternOf('courses', { cell: 14, seed }), wear: 0.25, occ: 0, seed,
    }, { z: 0.8 });
  }
  // Wooden ship deck + safety railing posts + wheelhouse cabin on right
  const deck = shapeRect(x0, deckY, w, 270 - deckY);
  putSurf(deck, formBevel(deck, { width: 2 }), TIMBER, 2, 'boards', { cell: 8, along: 'u' }, { z: Z.SURFACE, occ: 200 });
  const b = surf.brush({ z: Z.PROP, occ: 0 });
  b.rect(x0, deckY - 30, w, 3, TIMBER[2]).rect(x0, deckY - 16, w, 2, TIMBER[1]);
  for (let rx = x0 + 24; rx < x1; rx += 56) {
    b.rect(rx, deckY - 30, 4, 30, TIMBER[1]);
  }
  // Ship mast & wheelhouse on right side
  const mast = shapeRect(x0 + Math.round(w * 0.26), 24, 14, deckY - 24);
  putSurf(mast, formBevel(mast, { width: 1 }), TIMBER, 1, 'boards', { cell: 6, along: 'v' }, { z: Z.PROP + 0.01, occ: 130 });
  const cabin = shapeRect(x1 - 260, deckY - 116, 220, 116);
  putSurf(cabin, formBevel(cabin, { width: 2 }), SLATE, 2, 'panels', { cell: 24 }, { z: Z.WALL, occ: 160 });
  surf.brush({ z: Z.WALL - 0.01, occ: 0, emis: 120 }).rect(x1 - 230, deckY - 88, 64, 34, BRONZE[4]);
}

// 5. Subterranean Aquarium Observation Lab (Aquarium / Underwater Dream Scripts)
export function paintAquariumLabBiome(surf, putSurf, {
  x0 = 0, x1 = 1440, floorY = 216, ceilH = 32,
} = {}) {
  const A = BIOME_PALETTES.AQUA_TANK;
  const w = Math.max(1, x1 - x0);
  const ceil = shapeRect(x0, 0, w, ceilH);
  putSurf(ceil, formFlat(), SLATE, 0, 'panels', { cell: 20 }, { z: Z.SURFACE - 0.01, occ: 180 });
  // Giant glowing teal underwater glass wall spanning the corridor!
  const glass = shapeRect(x0, ceilH, w, floorY - ceilH - 28);
  putSurf(glass, formFlat(), A, 2, 'panels', { cell: 36 }, { z: Z.WALL + 0.02, occ: 30 });
  // Heavy vertical steel tank mullions every 160px
  for (let mx = x0 + 60; mx < x1; mx += 160) {
    const mullion = shapeRect(mx, ceilH, 16, floorY - ceilH);
    putSurf(mullion, formBevel(mullion, { width: 2 }), SLATE, 1, 'panels', { cell: 16 }, { z: Z.PROP, occ: 160 });
  }
  const curb = shapeRect(x0, floorY - 28, w, 28);
  putSurf(curb, formBevel(curb, { width: 1 }), SLATE, 2, 'panels', { cell: 20 }, { z: Z.PROP + 0.01, occ: 170 });
  const floor = shapeRect(x0, floorY, w, 270 - floorY);
  putSurf(floor, formBevel(floor, { width: 2 }), SLATE, 1, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 200 });
}

// 6. Radio Station / Radar / Space Warship Control Room
export function paintControlRoomBiome(surf, putSurf, {
  x0 = 0, x1 = 1440, floorY = 216, ceilH = 34,
} = {}) {
  const B = BIOME_PALETTES.BRIDGE_HUD;
  const w = Math.max(1, x1 - x0);
  const ceil = shapeRect(x0, 0, w, ceilH);
  putSurf(ceil, formFlat(), B, 0, 'panels', { cell: 20 }, { z: Z.SURFACE - 0.01, occ: 180 });
  const wall = shapeRect(x0, ceilH, w, floorY - ceilH);
  putSurf(wall, formFlat(), B, 1, 'panels', { cell: 24 }, { z: Z.WALL + 0.02, occ: 100 });
  const floor = shapeRect(x0, floorY, w, 270 - floorY);
  putSurf(floor, formBevel(floor, { width: 1 }), SLATE, 2, 'courses', { cell: 18, bond: 'slabs' }, { z: Z.SURFACE, occ: 190 });
  // Wide dark observation viewport & rows of glowing CRT console desks
  for (let vx = x0 + 80; vx < x1 - 180; vx += 320) {
    surf.brush({ z: Z.WALL - 0.01, occ: 0 }).rect(vx, ceilH + 16, 220, 68, SLATE[0]);
    const desk = shapeRect(vx - 10, floorY - 46, 240, 46);
    putSurf(desk, formBevel(desk, { width: 2 }), B, 2, 'panels', { cell: 18 }, { z: Z.PROP, occ: 160 });
    // Glowing CRT monitors + red/amber status LEDs
    const eb = surf.brush({ z: Z.PROP - 0.02, occ: 0, emis: 135 });
    for (let m = 0; m < 4; m++) {
      eb.rect(vx + 8 + m * 54, floorY - 70, 38, 22, BIOME_PALETTES.AQUA_TANK[3]);
      eb.rect(vx + 12 + m * 54, floorY - 40, 6, 3, m % 2 === 0 ? RED[3] : GLOW[3]);
    }
  }
}

// 7. Rural Village / Farmhouse / Inn / Bakery / Department Store Street
export function paintVillageStreetBiome(bg2, bg1, surf, putSurf, stack, {
  x0 = 0, x1 = 1440, groundY = 212, seed = 701,
  skyRamp = BIOME_PALETTES.PINE_DAWN,
  houseRamp = BIOME_PALETTES.SEPIA_MEM,
} = {}) {
  const w = Math.max(1, x1 - x0);
  if (bg2) {
    const sky = shapeRect(0, 0, bg2.w, bg2.h);
    paintSurface(bg2, sky, formFlat(), {
      ramp: skyRamp.map((c) => stack.tone('bg2', c)),
      body: 1, pattern: patternOf('panels', { cell: 48, seed }), wear: 0.1, occ: 0, seed,
    }, { z: 0.9 });
  }
  // Row of gabled wooden/brick village houses & storefronts
  for (let hx = x0 + 30; hx < x1 - 140; hx += 210) {
    const hh = 112 + ((hx * 13 + seed) % 30);
    const body = shapeRect(hx, groundY - hh, 165, hh);
    putSurf(body, formBevel(body, { width: 2 }), houseRamp, 2, 'boards', { cell: 10, along: 'u' }, { z: Z.WALL, occ: 130 });
    const roof = shapePoly([[hx - 10, groundY - hh], [hx + 82, groundY - hh - 34], [hx + 175, groundY - hh]]);
    putSurf(roof, formBevel(roof, { width: 2 }), SLATE, 1, 'courses', { cell: 12 }, { z: Z.WALL - 0.01, occ: 150 });
    // Warm lit windows + doorway
    const eb = surf.brush({ z: Z.WALL - 0.02, occ: 0, emis: 110 });
    eb.rect(hx + 22, groundY - hh + 24, 28, 30, BRONZE[4])
      .rect(hx + 114, groundY - hh + 24, 28, 30, BRONZE[4]);
    surf.brush({ z: Z.PROP, occ: 0 }).rect(hx + 68, groundY - 62, 30, 62, TIMBER[1]);
  }
  // Dirt/paved village street + wooden fence rail
  const street = shapeRect(x0, groundY, w, 270 - groundY);
  putSurf(street, formBevel(street, { width: 1 }), SLATE, 2, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 190 });
}

// 8. Bridge, Night Highway, Railway Track & Telegraph Poles
export function paintBridgeHighwayBiome(bg2, bg1, surf, putSurf, stack, {
  x0 = 0, x1 = 1440, roadY = 206, seed = 801, railway = false,
} = {}) {
  const w = Math.max(1, x1 - x0);
  if (bg2) {
    const sky = shapeRect(0, 0, bg2.w, bg2.h);
    paintSurface(bg2, sky, formFlat(), {
      ramp: BIOME_PALETTES.BRIDGE_HUD.map((c) => stack.tone('bg2', c)),
      body: 1, pattern: patternOf('panels', { cell: 48, seed }), wear: 0.1, occ: 0, seed,
    }, { z: 0.9 });
  }
  // Steel bridge truss arches / telegraph poles every 180px
  const b = surf.brush({ z: Z.PROP, occ: 0 });
  for (let px = x0 + 60; px < x1; px += 180) {
    b.rect(px, 44, 6, roadY - 44, SLATE[1])
      .rect(px - 18, 56, 42, 4, SLATE[2]) // telegraph crossarm
      .line(px, 58, px + 180, 58, SLATE[2], 1); // power/telegraph wire
  }
  // Guardrail + road deck (or railway ties + rails)
  b.rect(x0, roadY - 22, w, 3, SLATE[3]);
  const deck = shapeRect(x0, roadY, w, 270 - roadY);
  putSurf(deck, formBevel(deck, { width: 2 }), SLATE, 1, 'courses', { cell: 18, bond: 'slabs' }, { z: Z.SURFACE, occ: 200 });
  if (railway) {
    const rb = surf.brush({ z: Z.SURFACE - 0.01, occ: 0 });
    rb.rect(x0, roadY + 2, w, 3, BIOME_PALETTES.STERILE[3]);
    for (let tx = x0; tx < x1; tx += 18) rb.rect(tx, roadY + 5, 8, 4, TIMBER[1]);
  } else {
    // Dashed amber highway center line
    const hb = surf.brush({ z: Z.SURFACE - 0.01, occ: 0 });
    for (let dx = x0 + 16; dx < x1; dx += 48) hb.rect(dx, roadY + 12, 24, 3, BRONZE[3]);
  }
}

// 9. Workshop / Blacksmith Forge / Ice or Ivory Warehouse
export function paintWorkshopForgeBiome(surf, putSurf, {
  x0 = 0, x1 = 1440, floorY = 216, ceilH = 34,
  wallRamp = BIOME_PALETTES.SEPIA_MEM,
} = {}) {
  const w = Math.max(1, x1 - x0);
  const ceil = shapeRect(x0, 0, w, ceilH);
  putSurf(ceil, formFlat(), TIMBER, 0, 'boards', { cell: 10, along: 'u' }, { z: Z.SURFACE - 0.01, occ: 180 });
  const wall = shapeRect(x0, ceilH, w, floorY - ceilH);
  putSurf(wall, formFlat(), wallRamp, 1, 'boards', { cell: 12, along: 'v' }, { z: Z.WALL + 0.02, occ: 90 });
  const floor = shapeRect(x0, floorY, w, 270 - floorY);
  putSurf(floor, formBevel(floor, { width: 1 }), STONE, 1, 'courses', { cell: 16, bond: 'slabs' }, { z: Z.SURFACE, occ: 200 });
  // Workbenches, hanging tools & storage crates
  for (let bx = x0 + 90; bx < x1 - 140; bx += 280) {
    const bench = shapeRect(bx, floorY - 44, 110, 10);
    putSurf(bench, formBevel(bench, { width: 1 }), TIMBER, 2, 'boards', { cell: 6, along: 'u' }, { z: Z.PROP, occ: 140 });
    surf.brush({ z: Z.PROP, occ: 0 })
      .rect(bx + 6, floorY - 34, 6, 34, TIMBER[1])
      .rect(bx + 98, floorY - 34, 6, 34, TIMBER[1]);
    // Iron anvil beside bench
    surf.brush({ z: Z.PROP - 0.01, occ: 0 })
      .rect(bx + 132, floorY - 22, 26, 8, SLATE[2])
      .rect(bx + 138, floorY - 14, 14, 14, SLATE[1]);
  }
}

// 10. Desert Dunes (Under the Sand) or Infinite Descending Stairwell
export function paintDesertStairsBiome(bg2, bg1, surf, putSurf, stack, {
  x0 = 0, x1 = 1440, mode = 'desert', seed = 901,
} = {}) {
  const w = Math.max(1, x1 - x0);
  if (mode === 'stairs') {
    // Deep concrete infinite stairwell descending diagonally left -> right
    const wall = shapeRect(x0, 0, w, 270);
    putSurf(wall, formFlat(), STONE, 1, 'courses', { cell: 16, bond: 'running' }, { z: Z.WALL + 0.02, occ: 100 });
    for (let i = 0; i < 40; i++) {
      const sx = x0 + i * 36;
      const sy = 80 + ((i * 12) % 150);
      const step = shapeRect(sx, sy, 38, 270 - sy);
      putSurf(step, formBevel(step, { width: 1 }), SLATE, 2, 'courses', { cell: 12 }, { z: Z.SURFACE, occ: 180 });
    }
    return;
  }
  // Arid desert dunes under deep twilight sky
  const D = BIOME_PALETTES.SEPIA_MEM;
  if (bg2) {
    const sky = shapeRect(0, 0, bg2.w, bg2.h);
    paintSurface(bg2, sky, formFlat(), {
      ramp: BIOME_PALETTES.BRIDGE_HUD.map((c) => stack.tone('bg2', c)),
      body: 1, pattern: patternOf('panels', { cell: 48, seed }), wear: 0.1, occ: 0, seed,
    }, { z: 0.9 });
  }
  const dune = shapePoly([[x0, 270], [x0, 206], [x0 + w * 0.25, 188], [x0 + w * 0.55, 212], [x0 + w * 0.8, 192], [x1, 208], [x1, 270]]);
  putSurf(dune, formRelief({ shape: dune, round: 6, bumps: [[0.03, 10]], seed }), D, 3, 'courses', { cell: 24 }, { z: Z.SURFACE, occ: 150 });
}

// ---- the v2 places, put together from places/*.js; the painters above are the old flat ones, kept for old scenes ----

/** one table out of several; a kind may be there only once @param {Record<string, Record<string, any>>} parts */
function join(parts) {
  /** @type {Record<string, any>} */
  const out = {};
  for (const [file, table] of Object.entries(parts)) for (const [kind, def] of Object.entries(table)) {
    if (Object.hasOwn(out, kind)) throw new Error(`two kinds are called "${kind}" (${file} has the second)`);
    out[kind] = def;
  }
  return out;
}
export const BIOMES = join({ institution, settlement, nature, water, works });
