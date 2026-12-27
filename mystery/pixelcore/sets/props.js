// @ts-check
// Reusable play-plane (surface) architectural sets and props for Miya's Exit Interview.

import {
  Z, hash2, shapeRect, shapePoly, shapeEllipse,
  formFlat, formBevel, formRelief, formRound, formPlane,
  patternOf, paintSurface,
} from '../engine/pixelcore.js';
import { SLATE, BRICK, TIMBER, STONE, BRONZE, BRINE, TARP, PAPER, RED, GLOW, SALT } from './palette.js';

export const boxOf = (s) => [s.x, s.y, s.w, s.h];

/** Convenience factory returning putSurf(shape, form, ramp, body, patKind, patOpts, opts) */
export function makeSurfacePainter(surf, seed = 7114) {
  return (shape, form, ramp, body, patKind, patOpts = {}, opts = {}) =>
    paintSurface(surf, shape, form, {
      ramp,
      body,
      pattern: patKind ? patternOf(patKind, { seed, ...patOpts }) : undefined,
      wear: opts.wear ?? 0.25,
      occ: opts.occ ?? 180,
      seed: opts.seed ?? seed,
    }, { z: opts.z ?? Z.SURFACE });
}

/** Wet city asphalt street with curb shimmer and excavated earth cut */
export function paintStreetSegment(surf, putSurf, { x0 = 0, x1 = 424, roadY = 206, dropTo = 234, dropEnd = 474 } = {}) {
  const roadTop = shapeRect(x0, roadY, x1 - x0, 12);
  putSurf(roadTop, formPlane({ origin: [x0, roadY + 6], pitch: 58, horizon: 135 }), SLATE, 2, 'panels', { cell: 16 }, { z: Z.SURFACE, occ: 180 });

  const roadEarth = shapePoly([
    [x0, roadY + 12], [x1, roadY + 12], [x1 + 26, dropTo], [dropEnd, dropTo], [dropEnd, 270], [x0, 270],
  ]);
  putSurf(roadEarth, formRelief({ shape: roadEarth, round: 5, bumps: [[0.08, 12]], seed: 101 }), BRICK, 1, 'courses', { cell: 9, bond: 'rubble' }, { z: Z.SURFACE, occ: 220 });

  surf.brush({ z: Z.SURFACE - 0.005, occ: 0 }).rect(x0, roadY, x1 - x0 - 2, 2, SLATE[4]);
  surf.brush({ z: Z.SURFACE - 0.006, occ: 0 })
    .rect(x0 + 18, roadY + 5, 96, 2, BRINE[2])
    .rect(x0 + 182, roadY + 6, 134, 2, BRINE[2]);
}

/** Tall cast-iron streetlamp with optional street sign bracket and emissive bulb */
export function paintStreetlamp(surf, putSurf, { x = 64, topY = 46, groundY = 208, sign = true } = {}) {
  const lampPole = shapeRect(x, topY, 5, groundY - topY);
  putSurf(lampPole, formRound({ box: boxOf(lampPole), of: 'cylinder' }), SLATE, 3, 'streaks', { cell: 6 }, { z: Z.PROP, occ: 160 });
  if (sign) {
    surf.brush({ z: Z.PROP - 0.002, occ: 120 })
      .rect(x - 10, topY + 68, 28, 7, SLATE[2])
      .rect(x - 8, topY + 70, 24, 3, STONE[4]);
  }
  surf.brush({ z: Z.PROP, occ: 180 })
    .rect(x, topY - 2, 26, 4, SLATE[3])
    .rect(x + 22, topY, 12, 4, SLATE[2])
    .rect(x + 20, topY + 4, 16, 3, SLATE[4]);
  surf.brush({ z: Z.PROP - 0.004, occ: 0, emis: 118 }).rect(x + 23, topY + 7, 10, 4, GLOW[3]);
  surf.brush({ emis: 0 });
}

/** Chain-link construction fence */
export function paintChainFence(surf, { x0 = 14, x1 = 326, topY = 148, groundY = 206 } = {}) {
  surf.brush({ z: Z.WALL + 0.01, occ: 0 });
  for (let fx = x0; fx <= x1; fx += 64) {
    surf.rect(fx, topY - 2, 3, groundY - topY + 4, SLATE[3]);
    surf.rect(fx + 1, topY - 2, 1, groundY - topY + 4, SLATE[4]);
  }
  surf.rect(x0, topY, x1 - x0, 2, SLATE[3]);
  surf.rect(x0, topY + 28, x1 - x0, 1, SLATE[2]);
  for (let fy = topY + 4; fy < groundY - 2; fy += 6) {
    for (let fx = x0 + 2; fx < x1 - 2; fx += 6) {
      const off = ((fy - (topY + 4)) / 6) % 2 === 0 ? 0 : 3;
      surf.rect(fx + off, fy, 1, 2, SLATE[2]);
      surf.rect(fx + off + 2, fy + 2, 1, 2, SLATE[1]);
    }
  }
}

/** Timber excavation barricade with muted hazard stripes and red warning beacon */
export function paintBarricade(surf, putSurf, { x = 96, width = 136, groundY = 208, beacon = true } = {}) {
  for (const bx of [x + 6, x + Math.round(width * 0.5), x + width - 8]) {
    const post = shapeRect(bx, groundY - 36, 5, 36);
    putSurf(post, formBevel(post, { width: 1 }), TIMBER, 2, 'boards', { cell: 4 }, { z: Z.PROP - 0.01, occ: 160 });
  }
  const rail = shapeRect(x, groundY - 32, width, 9);
  putSurf(rail, formBevel(rail, { width: 1 }), TIMBER, 3, 'boards', { cell: 5, along: 'u' }, { z: Z.PROP - 0.02, occ: 160 });
  for (let hx = x + 8; hx < x + width - 8; hx += 24) {
    surf.brush({ z: Z.PROP - 0.025, occ: 0 }).rect(hx, groundY - 31, 10, 7, TARP[3]);
    surf.brush({ z: Z.PROP - 0.025, occ: 0 }).rect(hx + 10, groundY - 31, 8, 7, RED[1]);
  }
  if (beacon) {
    surf.brush({ z: Z.PROP - 0.03, occ: 120 }).rect(x + 18, groundY - 39, 9, 7, SLATE[2]);
    surf.brush({ z: Z.PROP - 0.032, occ: 0, emis: 122 }).rect(x + 20, groundY - 44, 5, 5, RED[3]);
    surf.brush({ emis: 0 });
  }
}

/** Scaffolding poles + sagging rain tarp */
export function paintTarpScaffolding(surf, putSurf, { x0 = 256, x1 = 540, topY = 56 } = {}) {
  const mid = Math.round((x0 + x1) / 2);
  for (const px of [x0 + 10, mid, x1 - 10]) {
    const sp = shapeRect(px, topY, 4, 152 + (px > 420 ? 28 : 0));
    putSurf(sp, formRound({ box: boxOf(sp), of: 'cylinder' }), SLATE, 3, 'streaks', { cell: 5 }, { z: Z.WALL - 0.02, occ: 140 });
  }
  const q1 = Math.round(x0 + (x1 - x0) * 0.26);
  const q3 = Math.round(x0 + (x1 - x0) * 0.74);
  const tarpShape = shapePoly([
    [x0, topY], [q1, topY + 10], [mid, topY + 3], [q3, topY + 14], [x1, topY + 6],
    [x1, topY + 16], [q3, topY + 23], [mid, topY + 13], [q1, topY + 19], [x0, topY + 9],
  ]);
  putSurf(tarpShape, formRelief({ shape: tarpShape, round: 4, bumps: [[0.06, 8]], seed: 205 }), TARP, 2, 'weave', { cell: 5 }, { z: Z.PROP - 0.04, occ: 210 });
}

/** Heavy industrial tripod work floodlight */
export function paintTripodFloodlight(surf, { x = 342, headY = 120, groundY = 206, facing = 1 } = {}) {
  surf.brush({ z: Z.PROP - 0.02, occ: 140 })
    .line(x, headY + 14, x - 16, groundY, SLATE[3], 2)
    .line(x, headY + 14, x + 16, groundY, SLATE[2], 2)
    .line(x, headY + 14, x, groundY, SLATE[3], 2)
    .rect(x - 8, headY, 16, 14, SLATE[2])
    .rect(x - 6, headY - 2, 12, 3, TARP[3]);
  const lensX = facing >= 0 ? x + 4 : x - 9;
  surf.brush({ z: Z.PROP - 0.025, occ: 0, emis: 128 }).rect(lensX, headY + 2, 5, 10, GLOW[4]);
  surf.brush({ emis: 0 });
}

/** Timber-shored excavation wall + vertical steel I-beams + stepped entrance ramp */
export function paintTimberShoring(surf, putSurf, { x0 = 434, width = 256, topY = 78, floorY = 236, ramp = true } = {}) {
  if (ramp) {
    for (let st = 0; st < 5; st++) {
      const sx = x0 - 26 + st * 13, sy = 208 + st * 5;
      const step = shapeRect(sx, sy, 15, 270 - sy);
      putSurf(step, formBevel(step, { width: 1 }), TIMBER, 2 + (st % 2), 'boards', { cell: 5, along: 'u' }, { z: Z.SURFACE, occ: 200 });
    }
  }
  const shoringWall = shapeRect(x0, topY, width, floorY - topY);
  putSurf(shoringWall, formBevel(shoringWall, { width: 2 }), TIMBER, 2, 'boards', { cell: 9, along: 'u' }, { z: Z.WALL, occ: 0 });
  for (let ix = x0 + 22; ix < x0 + width - 10; ix += 70) {
    const ibeam = shapeRect(ix, topY - 2, 9, floorY - topY + 2);
    putSurf(ibeam, formBevel(ibeam, { width: 2 }), SLATE, 2, 'panels', { cell: 12 }, { z: Z.WALL - 0.03, occ: 120 });
  }
  const crossBeam = shapeRect(x0, topY + 40, width, 10);
  putSurf(crossBeam, formBevel(crossBeam, { width: 2 }), TIMBER, 3, 'boards', { cell: 6, along: 'u' }, { z: Z.WALL - 0.04, occ: 120 });
}

/** 19th-century curved brick culvert with pitch-black recessed arched drainage mouth */
export function paintCurvedCulvert(surf, putSurf, { x0 = 666, x1 = 948, archX = 788, floorY = 236, seed = 7114 } = {}) {
  const culvertWall = shapePoly([
    [x0, 78], [x0 + 64, 62], [x0 + 194, 52], [x1, 56], [x1, floorY], [x0, floorY],
  ]);
  putSurf(culvertWall, formRound({ box: boxOf(culvertWall), of: 'cylinderX', bands: 5 }), BRICK, 2, 'courses', { cell: 7, bond: 'running' }, { z: Z.WALL, occ: 0 });

  // Recessed dark sewer opening (nearer than Z.WALL so it cuts cleanly into brick)
  surf.brush({ z: Z.WALL - 0.012, occ: 0 });
  for (let y = 136; y < floorY - 2; y++) {
    const dy = y < 166 ? (166 - y) / 30 : 0;
    const inset = Math.round(dy * dy * 34);
    const span = Math.max(6, 84 - inset * 2);
    surf.rect(archX - 42 + inset, y, span, 1, SLATE[0]);
    if (y > 168 && y % 5 === 0) surf.rect(archX - 36, y, span - 12, 1, BRINE[0]);
  }
  for (let a = 0; a <= 12; a++) {
    const ang = Math.PI + (a / 12) * Math.PI;
    const vx = Math.round(archX + Math.cos(ang) * 44);
    const vy = Math.round(166 + Math.sin(ang) * 32);
    const vs = shapeRect(vx - 4, vy - 4, 8, 8);
    putSurf(vs, formBevel(vs, { width: 1 }), STONE, 3, 'courses', { cell: 6 }, { z: Z.WALL - 0.025, occ: 100 });
  }

  // Trench bed + pale salt rim deposits
  const trenchBed = shapeRect(466, floorY - 4, x1 - 412, 38);
  putSurf(trenchBed, formFlat(), BRINE, 1, 'courses', { cell: 10, bond: 'rubble' }, { z: Z.WALL + 0.02, occ: 0 });
  surf.brush({ z: Z.PROP - 0.01, occ: 0 });
  for (let sx = 474; sx < x1; sx += 11) {
    const sw = 4 + Math.floor(hash2(sx, 33, seed) * 7);
    const sy = floorY - 6 + Math.floor(hash2(sx, 34, seed) * 3);
    surf.rect(sx, sy, sw, 2, SALT[1 + (sx % 3)]);
  }
}

/** Institutional SCP / Sub-Site concrete corridor section (reusable for indoor episodes) */
export function paintFoundationCorridor(surf, putSurf, { x0 = 0, x1 = 480, floorY = 228, ceilY = 38 } = {}) {
  const wall = shapeRect(x0, ceilY, x1 - x0, floorY - ceilY);
  putSurf(wall, formFlat(), STONE, 2, 'panels', { cell: 24 }, { z: Z.WALL, occ: 0 });

  const ceiling = shapeRect(x0, 0, x1 - x0, ceilY);
  putSurf(ceiling, formBevel(ceiling, { width: 2 }), SLATE, 2, 'panels', { cell: 18 }, { z: Z.SURFACE, occ: 220 });

  const floor = shapeRect(x0, floorY, x1 - x0, 270 - floorY);
  putSurf(floor, formPlane({ origin: [x0, floorY + 12], pitch: 58, horizon: 135 }), SLATE, 2, 'tiles', { cell: 14 }, { z: Z.SURFACE, occ: 220 });

  // Steel rib pillars + overhead conduit pipes + recessed ceiling fixture housings
  for (let px = x0 + 64; px < x1 - 32; px += 120) {
    const pillar = shapeRect(px, ceilY, 12, floorY - ceilY);
    putSurf(pillar, formBevel(pillar, { width: 2 }), SLATE, 3, 'panels', { cell: 14 }, { z: Z.WALL - 0.03, occ: 120 });
    // Overhead lamp fixture between pillars
    surf.brush({ z: Z.PROP - 0.01, occ: 80 }).rect(px + 44, ceilY, 24, 4, SLATE[3]);
    surf.brush({ z: Z.PROP - 0.015, occ: 0, emis: 120 }).rect(px + 47, ceilY + 4, 18, 3, GLOW[3]);
    surf.brush({ emis: 0 });
  }
  // Baseboard stripe (muted amber-brass)
  surf.brush({ z: Z.WALL - 0.01, occ: 0 }).rect(x0, floorY - 36, x1 - x0, 3, BRONZE[2]);
}

/** Heavy steel containment blast door with warning light & keypad (reusable indoor hero prop) */
export function paintContainmentDoor(surf, putSurf, { x = 200, floorY = 228 } = {}) {
  const frame = shapeRect(x - 6, floorY - 114, 72, 114);
  putSurf(frame, formBevel(frame, { width: 2 }), SLATE, 2, 'panels', { cell: 12 }, { z: Z.WALL - 0.035, occ: 160 });
  const leaf = shapeRect(x, floorY - 106, 60, 106);
  putSurf(leaf, formBevel(leaf, { width: 3 }), SLATE, 3, 'panels', { cell: 16 }, { z: Z.WALL - 0.04, occ: 160 });
  surf.brush({ z: Z.WALL - 0.045, occ: 0 })
    .rect(x + 29, floorY - 106, 2, 106, SLATE[0])
    .rect(x + 12, floorY - 64, 36, 6, TARP[3])
    .rect(x + 68, floorY - 58, 7, 11, SLATE[2]);
  surf.brush({ z: Z.WALL - 0.05, occ: 0, emis: 126 }).rect(x + 70, floorY - 55, 3, 3, RED[3]);
  surf.brush({ emis: 0 });
}

/** Archivist wooden desk with stacked incident folders, brass desk lamp & reel tape recorder */
export function paintArchiveDesk(surf, putSurf, { x = 140, floorY = 228 } = {}) {
  const top = shapeRect(x, floorY - 36, 86, 6);
  putSurf(top, formBevel(top, { width: 1 }), TIMBER, 3, 'boards', { cell: 5, along: 'u' }, { z: Z.PROP, occ: 180 });
  for (const lx of [x + 4, x + 76]) {
    const leg = shapeRect(lx, floorY - 30, 6, 30);
    putSurf(leg, formBevel(leg, { width: 1 }), TIMBER, 2, 'boards', { cell: 4 }, { z: Z.PROP, occ: 160 });
  }
  // Stacked manila incident dossiers
  surf.brush({ z: Z.PROP - 0.01, occ: 100 })
    .rect(x + 10, floorY - 42, 22, 6, PAPER[2])
    .rect(x + 12, floorY - 45, 18, 3, PAPER[3])
    .rect(x + 42, floorY - 46, 20, 10, SLATE[2]); // tape deck
  // Brass banker's lamp on right edge of desk
  surf.brush({ z: Z.PROP - 0.01, occ: 100 })
    .rect(x + 70, floorY - 54, 3, 18, BRONZE[3])
    .rect(x + 65, floorY - 58, 13, 5, BRONZE[2]);
  surf.brush({ z: Z.PROP - 0.015, occ: 0, emis: 128 }).rect(x + 67, floorY - 53, 9, 3, GLOW[4]);
  surf.brush({ emis: 0 });
}
