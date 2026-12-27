// @ts-check
// Reusable multi-plane parallax backdrops for Miya's Exit Interview episodes (bg2 & bg1).

import {
  hash2, valueNoise, shapeRect, formFlat, formRelief, patternOf, paintSurface,
} from '../engine/pixelcore.js';
import { paintLobes } from '../engine/lobes.js';
import { heaped } from '../engine/lobes/heaped.js';
import { SLATE, BRICK, STONE, FOLIAGE, GLOW, MIST } from './palette.js';

/** Overcast stormy clouds across bg2 */
export function paintStormClouds(bg2, stack, env, { cover = 0.55, top = 8, height = 84 } = {}) {
  paintLobes(bg2, {
    laid: heaped({ cover }),
    box: [0, top, bg2.w, height],
    colors: [stack.tone('bg2', MIST[2]), stack.tone('bg2', MIST[0])],
    sun: env.sun,
  });
}

/** Distant 19th-century city tenement skyline with chimneys, water towers, and sparse warm windows */
export function paintCitySkyline(bg2, stack, seed = 101, { x0 = 0, x1 = bg2.w } = {}) {
  for (let bx = x0; bx < x1; ) {
    const bw = 26 + Math.floor(hash2(bx, 1, seed) * 34);
    const bh = 62 + Math.floor(hash2(bx, 2, seed) * 72);
    const by = bg2.h - bh;
    const tone = stack.tone('bg2', SLATE[1 + (bx % 2)]);
    const topTone = stack.tone('bg2', SLATE[3]);
    bg2.rect(bx, by, bw, bh, tone);
    bg2.rect(bx, by, bw, 2, topTone);

    if (hash2(bx, 5, seed) > 0.62) {
      const cx = bx + 6 + Math.floor(hash2(bx, 6, seed) * Math.max(4, bw - 14));
      bg2.rect(cx, by - 16, 5, 16, tone);
      bg2.rect(cx - 1, by - 17, 7, 2, topTone);
    } else if (hash2(bx, 7, seed) > 0.78 && bw > 36) {
      const tx = bx + Math.floor(bw * 0.45);
      bg2.rect(tx + 1, by - 7, 1, 7, tone);
      bg2.rect(tx + 9, by - 7, 1, 7, tone);
      bg2.rect(tx, by - 18, 11, 11, tone);
      bg2.rect(tx - 1, by - 21, 13, 3, topTone);
    }

    for (let wy = by + 10; wy < bg2.h - 24; wy += 12) {
      for (let wx = bx + 5; wx < bx + bw - 7; wx += 9) {
        if (hash2(wx, wy, seed + 3) > 0.89) {
          bg2.brush({ emis: 70 }).rect(wx, wy, 3, 4, GLOW[1]);
          bg2.brush({ emis: 0 });
        }
      }
    }
    bx += bw - 2;
  }
}

/** Mid-plane brick rowhouses across a dark street with recessed tenement windows */
export function paintBrickRowhouses(bg1, stack, seed = 201, { x0 = 0, x1 = bg1.w, guaranteeWindowBefore = 180 } = {}) {
  for (let bx = x0; bx < x1; ) {
    const bw = 54 + Math.floor(hash2(bx, 11, seed) * 42);
    const bh = 112 + Math.floor(hash2(bx, 12, seed) * 68);
    const by = bg1.h - bh;
    const wallShape = shapeRect(bx, by, bw, bh);
    paintSurface(bg1, wallShape, formFlat(), {
      ramp: BRICK.map((c) => stack.tone('bg1', c)),
      body: 2,
      pattern: patternOf('courses', { cell: 6, bond: 'running', seed: bx }),
      wear: 0.25,
      occ: 0,
      seed: bx + seed,
    }, { z: 0.72 });

    bg1.rect(bx - 1, by, bw + 2, 4, stack.tone('bg1', STONE[3]));
    bg1.rect(bx, by + 4, bw, 2, stack.tone('bg1', STONE[1]));

    for (let wy = by + 16; wy < bg1.h - 26; wy += 24) {
      for (let wx = bx + 8; wx < bx + bw - 16; wx += 18) {
        const litWin = hash2(wx, wy, seed + 21) > 0.85
          || (bx < guaranteeWindowBefore && wy > by + 36 && wy < by + 64 && wx === bx + 26);
        bg1.rect(wx - 1, wy - 2, 12, 2, stack.tone('bg1', STONE[3]));
        bg1.rect(wx - 1, wy + 15, 12, 2, stack.tone('bg1', STONE[2]));
        if (litWin) {
          bg1.brush({ emis: 92 }).rect(wx, wy, 10, 15, GLOW[2]);
          bg1.brush({ emis: 0 }).rect(wx + 4, wy, 2, 15, stack.tone('bg1', SLATE[1]));
          bg1.rect(wx, wy + 7, 10, 1, stack.tone('bg1', SLATE[1]));
        } else {
          bg1.rect(wx, wy, 10, 15, stack.tone('bg1', SLATE[0]));
          bg1.rect(wx + 4, wy, 1, 15, stack.tone('bg1', SLATE[2]));
          bg1.rect(wx, wy + 7, 10, 1, stack.tone('bg1', SLATE[2]));
        }
      }
    }
    bx += bw + 1;
  }
}

/** Subterranean rock / bedrock cavern strata behind underground sets */
export function paintCavernStrata(layer, stack, planeName, seed = 301, { x0 = 0, x1 = layer.w } = {}) {
  const shape = shapeRect(x0, 0, Math.max(1, x1 - x0), layer.h);
  paintSurface(layer, shape, formRelief({ shape, round: 10, bumps: [[0.04, 18], [0.11, 8]], seed }), {
    ramp: STONE.map((c) => stack.tone(planeName, c)),
    body: 1,
    pattern: patternOf('courses', { cell: 12, bond: 'rubble', seed: seed + 10 }),
    wear: 0.35,
    occ: 0,
    seed: seed + 10,
  }, { z: planeName === 'bg2' ? 0.84 : 0.72 });
}

/** Distant dark pine ridge + mist for rural / forest / lake mystery episodes */
export function paintForestBackdrop(layer, stack, planeName, seed = 401, { horizon = 0.56, treeStep = 14 } = {}) {
  const baseTone = stack.tone(planeName, FOLIAGE[1]);
  const hiTone = stack.tone(planeName, FOLIAGE[2]);
  for (let x = 0; x < layer.w; x++) {
    const ridge = Math.round(layer.h * (horizon + 0.1 * valueNoise(x / 90, 3.1, seed)));
    layer.rect(x, ridge, 1, layer.h - ridge, baseTone);
  }
  for (let tx = 4; tx < layer.w; tx += treeStep) {
    const th = 22 + Math.floor(hash2(tx, 41, seed) * 26);
    const ty = Math.round(layer.h * (horizon + 0.08 * valueNoise(tx / 90, 3.1, seed))) - Math.floor(th * 0.45);
    for (let row = 0; row < th; row++) {
      const half = Math.max(1, Math.floor((row / th) * 7));
      layer.rect(tx - half, ty + row, half * 2 + 1, 1, row % 4 === 0 ? hiTone : baseTone);
    }
  }
}

/** Institutional concrete Foundation corridor depth backdrop (for indoor / sub-site episodes) */
export function paintCorridorBackdrop(bg1, stack, seed = 501, { x0 = 0, x1 = bg1.w } = {}) {
  const shape = shapeRect(x0, 0, Math.max(1, x1 - x0), bg1.h);
  paintSurface(bg1, shape, formFlat(), {
    ramp: SLATE.map((c) => stack.tone('bg1', c)),
    body: 1,
    pattern: patternOf('panels', { cell: 24, seed }),
    wear: 0.2,
    occ: 0,
    seed,
  }, { z: 0.72 });
  // Repeating recessed observation bays / steel support ribs
  for (let rx = x0 + 28; rx < x1; rx += 96) {
    bg1.rect(rx, 24, 8, bg1.h - 24, stack.tone('bg1', SLATE[2]));
    bg1.rect(rx + 28, 72, 42, 34, stack.tone('bg1', SLATE[0]));
    bg1.rect(rx + 27, 70, 44, 2, stack.tone('bg1', STONE[3]));
  }
}
