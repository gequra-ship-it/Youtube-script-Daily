// @ts-check
// Miya's Exit Interview — Canonical Pixelcore Palette, Character Rows & Lighting Presets
// Palette follows mystery/tools/art_spec.md:
//   Dark slate (#07090d, #141a24, #2b3040)
//   Warm brass (#8a6a3b, #c9a46a, #e3b566, #e8d9b8)
//   Muted crimson accent (#a5322a) + cold brine/telemetry accents.

//
// HOW A CHAPTER KEEPS ITS COLOURS (no blotches, no rings):
//   1. every ramp anyone paints with is in RAMPS (add your own with defineRamp);
//   2. fitMysteryPalette(env, { layers }) reads the colours that were really baked, lights each one the way the
//      renderer will (gfx/shade.js) under the lamps of the chapter, and picks the at most 256 entries that hold them;
//   3. lamps come from addSetLight(): the engine gives a spot a soft GI disc 30 % down its beam, and with the full
//      share of bounce that disc is the white ring seen on every wall. Set lamps carry SPOT_GI of it.

import {
  registerPalette, rampFrom, airRamps, addAreaLight,
  hexToLinear, hexToOklab, oklabToHex, withUrlEnv, layerStack,
} from '../engine/pixelcore.js';
import { lightModel, shownHex } from '../engine/gfx/shade.js';

export const SLATE    = rampFrom([0x0b0f17, 0x18202e, 0x2c3648, 0x485468, 0x707d92], 7);
export const BRICK    = rampFrom([0x161216, 0x2c2022, 0x4b3330, 0x704d42, 0x946d5a], 7);
export const TIMBER   = rampFrom([0x141010, 0x2a1f1a, 0x483529, 0x6b503c, 0x8f6f54], 7);
export const STONE    = rampFrom([0x141820, 0x29303c, 0x48515f, 0x6f7987, 0x9aa3ae], 7);
export const BRONZE   = rampFrom([0x1e150e, 0x4a341e, 0x8a6a3b, 0xc9a46a, 0xe8d0a0], 7);
export const BRINE    = rampFrom([0x08131d, 0x132636, 0x264458, 0x4a7084, 0x8cb0be], 7);
export const TARP     = rampFrom([0x1b1a14, 0x3b3522, 0x655734, 0x917c48, 0xb8a166], 6);
export const FOLIAGE  = rampFrom([0x0a1312, 0x152522, 0x243b35, 0x3a564c, 0x567468], 6);
export const PAPER    = rampFrom([0x3b352c, 0x6d6352, 0xa89b82, 0xd4c8ae, 0xede2cb], 5);

export const RED      = [0x4c1414, 0x8a2420, 0xc83a30, 0xff6e58, 0xffc0a4];
export const GLOW     = [0x8a5c28, 0xc9964c, 0xe8be70, 0xf6e2b4, 0xfff8e4];
export const MIST     = [0x141c28, 0x243042, 0x3c4c62, 0x5c6f86, 0x8aa0b8];
/** greys without a hue, for a picture that lost its colour */
export const ASH      = [0x0b0c0d, 0x1a1b1d, 0x2c2e30, 0x424547, 0x5d6062, 0x7c7f81, 0xa0a3a4, 0xc8cacb];
export const RAIN     = [0x3c4d66, 0x647a96, 0x94acc4, 0xc8d8e6];
export const SALT     = [0x5a6572, 0x8894a0, 0xb8c2cc, 0xdce2e8];
export const TAB_GLOW = [0x1e4a5a, 0x488ca0, 0x8cd0dc, 0xd8f4f8];

// ---- ramps by place -------------------------------------------------------------------------------------------------
/** the curated era and mood ramps (biomes.js re-exports them under the same name) */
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

const B7 = (/** @type {number[]} */ r) => rampFrom(r, 7);
/** one step per pixel cluster: 7-step versions of the place ramps and the stuffs the sets are built of */
export const SET_RAMPS = {
  CREAM:   B7(BIOME_PALETTES.INST_CREAM),
  GREEN:   B7(BIOME_PALETTES.HOSP_GREEN),
  TILE:    B7(BIOME_PALETTES.CAFE_TILE),
  SEPIA:   B7(BIOME_PALETTES.SEPIA_MEM),
  STEEL:   B7(BIOME_PALETTES.STERILE),
  PINE:    B7(BIOME_PALETTES.PINE_DAWN),
  SNOW:    B7(BIOME_PALETTES.SNOW_ICE),
  SEA:     B7(BIOME_PALETTES.DEEP_SEA),
  AQUA:    B7(BIOME_PALETTES.AQUA_TANK),
  NAVY:    B7(BIOME_PALETTES.BRIDGE_HUD),
  SAND:    B7([0x2a2018, 0x4e3c28, 0x7c6142, 0xab8a5e, 0xd6b986]),
  SOIL:    B7([0x120f0e, 0x241d1a, 0x3a2f28, 0x56483b, 0x766452]),
  GRASS:   B7([0x0e1512, 0x1b2a20, 0x2f4430, 0x4c6442, 0x74875a]),
  RUST:    B7([0x1c100d, 0x3c2019, 0x683524, 0x935034, 0xbd7a50]),
  OXBLOOD: B7([0x1a0c0e, 0x35161a, 0x5c2226, 0x863430, 0xb0584a]),
  CLOTH:   B7([0x1a1e26, 0x343b49, 0x5d6778, 0x919bab, 0xcad0d8]),
  PLASTER: B7([0x1d2024, 0x373b41, 0x5c6066, 0x888b8e, 0xb7b7b3]),
  COPPER:  B7([0x1b1210, 0x432519, 0x7b4427, 0xb06a3a, 0xdba06a]),
  IRON:    B7([0x0c0d10, 0x1a1d22, 0x2c3138, 0x454c55, 0x69727c]),
  INK:     [0x06080d, 0x0d131c, 0x161f2c, 0x202b3b],
  CRT:     [0x0b1f1c, 0x17443a, 0x2f8a6c, 0x7fd8a8, 0xd6ffe4],
  FLAME:   [0x5a1a10, 0xb0401c, 0xe8842c, 0xffc860, 0xfff2c0],
};

// ---- light colours --------------------------------------------------------------------------------------------------
const LIGHTS = Object.freeze({
  key:   hexToLinear(0x6d84a8),
  brass: hexToLinear(0xe8be70),
  lamp:  hexToLinear(0xd8a85c),
  head:  hexToLinear(0xf2e4c4),
  red:   hexToLinear(0xd83c30),
  tab:   hexToLinear(0x68c4d8),
  amber: hexToLinear(0xb87638),
  fluor: hexToLinear(0xb8d4dc),
  cold:  hexToLinear(0xa8c4dc),
  brine: hexToLinear(0x4a8ca0),
  moon:  hexToLinear(0x8ca6cc),
  fire:  hexToLinear(0xf08a3c),
  crt:   hexToLinear(0x62c894),
  sodium: hexToLinear(0xe09a44),
  day:   hexToLinear(0xd6dce0),
});
/** Linear light colours by name. A name that is not here throws: an undefined colour would light the set pure white. */
/** (The film of episode 2 asked for a `brine` that did not exist then, got white, and was lit and published like that: read from here it stays white. By name, as all
 * sets of today ask, 'brine' is the blue green of LIGHTS.) */
export const LIGHT_COLORS = new Proxy({ ...LIGHTS, brine: [1, 1, 1] }, { get: (t, k) => (typeof k === 'string' && !(k in t) && k !== 'then' && k !== 'toJSON' ? named(k) : /** @type {any} */ (t)[k]) });
const named = (/** @type {string} */ k) => {
  if (!(k in LIGHTS)) throw new Error(`LIGHT_COLORS.${k}: no such light (have: ${Object.keys(LIGHTS).join(' ')})`);
  return /** @type {any} */ (LIGHTS)[k];
};
/** a light colour by name, by 0xRRGGBB or as linear rgb @param {any} c @param {string} [d] */
export const lightColor = (c, d = 'lamp') => (c === undefined || c === null ? named(d) : typeof c === 'string' ? named(c) : typeof c === 'number' ? hexToLinear(c) : c);

/** Standard Foundation researcher / archivist field silhouette (onTwo body row) */
export const RESEARCHER_ROW = {
  head: 0.175,
  build: 0.96,
  hem: 0.24,
  sleeve: 'long',
  belt: true,
  boots: 0.14,
  drape: { ramp: 'over', length: 0.68, hood: 'down', sleeves: true, open: 0.18 },
  colors: {
    skin:  [0x3a2a24, 0x604438, 0x8a6452, 0xb48a72, 0xd4ae94],
    top:   [0x121720, 0x1e2634, 0x303b4c, 0x465468, 0x607084],
    legs:  [0x0d1018, 0x181e28, 0x262f3c, 0x384354],
    shoes: [0x100e10, 0x201a18, 0x342a24, 0x4c3e34],
    hair:  [0x0d0c10, 0x1c1a22, 0x2e2b36, 0x44404e],
    over:  [0x141922, 0x222a38, 0x344052, 0x4c5a6e, 0x6a788c],
  },
};

/** Every ramp the channel paints with, by name. fitMysteryPalette() and registerMysteryPalette() read it. */
export const RAMPS = {
  SLATE, BRICK, TIMBER, STONE, BRONZE, BRINE, TARP, FOLIAGE, PAPER, RED, GLOW, MIST, RAIN, SALT, TAB_GLOW,
  ...SET_RAMPS,
  SKIN: RESEARCHER_ROW.colors.skin, COAT: RESEARCHER_ROW.colors.over, TOP: RESEARCHER_ROW.colors.top,
  LEGS: RESEARCHER_ROW.colors.legs, SHOES: RESEARCHER_ROW.colors.shoes, HAIR: RESEARCHER_ROW.colors.hair,
};
/** Add a ramp of your own (an episode, a role's clothes), dark to light. Returns it. @param {string} name @param {number[]} colors */
export function defineRamp(name, colors) {
  const had = /** @type {any} */ (RAMPS)[name];
  if (had && had.join() !== Array.from(colors).join()) throw new Error(`defineRamp: "${name}" is taken by another ramp`);
  /** @type {any} */ (RAMPS)[name] = colors;
  return colors;
}

// ---- moods ----------------------------------------------------------------------------------------------------------
/**
 * @typedef {{ near?: number[], far?: number[], key?: number, keyK?: number, dir?: number[], sky?: [number, number], glow?: any, haze?: number,
 *   air?: string, lamp?: string, sat?: number, contrast?: number, exposure?: number, tint?: number[], bloom?: number, skyRamp?: number[], day?: boolean }} Mood
 */
const mood = (/** @type {Mood} */ o) => Object.freeze(o);
/**
 * GRADES: a chapter's hour, weather and era in one word. near / far = ambient (linear) on the play plane and behind it ·
 * key, keyK, dir = the key's colour, strength and direction · haze = what distance goes to · skyRamp = the painted sky of an outdoor
 * set, top first · lamp = the light colour lamps of the set have when they name none.
 */
export const GRADES = Object.freeze({
  // hours and weather
  night:       mood({ near: [0.10, 0.12, 0.17], far: [0.14, 0.18, 0.25], key: 0x6d84a8, keyK: 0.52, haze: 0x101724, air: 'mist', lamp: 'lamp', skyRamp: [0x070b14, 0x0b1120, 0x111a2c, 0x1a2639, 0x26354a] }),
  moonlit:     mood({ near: [0.11, 0.14, 0.20], far: [0.16, 0.21, 0.30], key: 0x8ca6cc, keyK: 0.85, haze: 0x16233a, air: 'mist', lamp: 'lamp', skyRamp: [0x0a1222, 0x101c32, 0x192a46, 0x26405f, 0x3b5a7a] }),
  storm:       mood({ near: [0.09, 0.11, 0.15], far: [0.13, 0.17, 0.22], key: 0x6d84a8, keyK: 0.45, haze: 0x131b26, air: 'rain', lamp: 'lamp', skyRamp: [0x0a0e15, 0x10161f, 0x18212d, 0x232f3e, 0x303f50] }),
  overcast:    mood({ near: [0.21, 0.23, 0.26], far: [0.27, 0.30, 0.34], key: 0xaab8c6, keyK: 0.6, haze: 0x56636f, air: 'mist', lamp: 'lamp', day: true, skyRamp: [0x3b4652, 0x4a5763, 0x5c6a75, 0x707e87, 0x86939a] }),
  dawn:        mood({ near: [0.15, 0.17, 0.20], far: [0.22, 0.24, 0.27], key: 0xe0ac84, keyK: 0.75, dir: [-0.9, 0.5], haze: 0x3a4652, air: 'mist', lamp: 'lamp', skyRamp: [0x182438, 0x26364a, 0x40505e, 0x75696a, 0xb08a70, 0xd8ac80] }),
  dusk:        mood({ near: [0.14, 0.13, 0.18], far: [0.20, 0.18, 0.24], key: 0xd88a5c, keyK: 0.7, dir: [0.9, 0.5], haze: 0x3a3040, air: 'dust', lamp: 'brass', skyRamp: [0x161a30, 0x262440, 0x44324c, 0x70464e, 0xa4664e, 0xd09458] }),
  noon:        mood({ near: [0.27, 0.27, 0.27], far: [0.32, 0.33, 0.35], key: 0xe8dcc0, keyK: 0.95, haze: 0x8494a0, air: 'dust', lamp: 'head', day: true, skyRamp: [0x46647e, 0x5b7a92, 0x7590a2, 0x93a8b2, 0xb2bdbd] }),
  blizzard:    mood({ near: [0.20, 0.23, 0.28], far: [0.26, 0.30, 0.37], key: 0xb4c6da, keyK: 0.55, haze: 0x5a6e84, air: 'snow', lamp: 'lamp', day: true, skyRamp: [0x32414f, 0x41525f, 0x536673, 0x687c89, 0x80929e] }),
  polar_night: mood({ near: [0.12, 0.15, 0.20], far: [0.17, 0.22, 0.30], key: 0x8ca6cc, keyK: 0.7, haze: 0x1c2c42, air: 'snow', lamp: 'lamp', skyRamp: [0x080e1c, 0x0e1a2c, 0x15293c, 0x1e3e4c, 0x2e5a5e] }),
  sandstorm:   mood({ near: [0.22, 0.18, 0.14], far: [0.28, 0.23, 0.17], key: 0xd8a868, keyK: 0.6, haze: 0x6a5238, air: 'dust', lamp: 'head', day: true, skyRamp: [0x4a3a2a, 0x614b34, 0x7a5f40, 0x94754e, 0xac8c60] }),
  deepsea:     mood({ near: [0.07, 0.13, 0.17], far: [0.09, 0.19, 0.25], key: 0x5aa0b0, keyK: 0.55, dir: [0, 1], haze: 0x0c2a38, air: 'water', lamp: 'tab', skyRamp: [0x1c4a5c, 0x153c4e, 0x0f2e3e, 0x0a212f, 0x071722] }),
  void:        mood({ near: [0.10, 0.11, 0.16], far: [0.13, 0.14, 0.21], key: 0xa8b4d0, keyK: 0.7, haze: 0x0a0c16, air: 'clean', lamp: 'tab', skyRamp: [0x05060c, 0x070912, 0x0a0d18, 0x0e1220, 0x131828] }),
  // rooms and eras
  fluorescent: mood({ near: [0.15, 0.17, 0.18], far: [0.19, 0.21, 0.23], key: 0x8a9ca8, keyK: 0.35, haze: 0x202a30, air: 'dust', lamp: 'fluor', sat: 0.94 }),
  clinical:    mood({ near: [0.17, 0.19, 0.20], far: [0.20, 0.23, 0.25], key: 0x9ab0bc, keyK: 0.4, haze: 0x24303a, air: 'dust', lamp: 'cold', sat: 0.9 }),
  archive:     mood({ near: [0.11, 0.11, 0.12], far: [0.14, 0.14, 0.17], key: 0x7a7c88, keyK: 0.35, haze: 0x171a20, air: 'dust', lamp: 'lamp' }),
  candle:      mood({ near: [0.10, 0.09, 0.10], far: [0.12, 0.12, 0.16], key: 0x6a7090, keyK: 0.3, haze: 0x14131a, air: 'smoke', lamp: 'fire' }),
  forge:       mood({ near: [0.11, 0.09, 0.09], far: [0.14, 0.12, 0.13], key: 0x8a7064, keyK: 0.35, haze: 0x1c1414, air: 'smoke', lamp: 'fire' }),
  sepia:       mood({ near: [0.17, 0.14, 0.11], far: [0.21, 0.17, 0.13], key: 0xc09a6c, keyK: 0.5, haze: 0x2e2418, air: 'dust', lamp: 'brass', sat: 0.72, tint: [1.06, 1, 0.88] }),
  crimson:     mood({ near: [0.12, 0.07, 0.08], far: [0.16, 0.09, 0.11], key: 0x9a4a48, keyK: 0.45, haze: 0x1e0e12, air: 'smoke', lamp: 'red' }),
  blackout:    mood({ near: [0.065, 0.075, 0.10], far: [0.09, 0.10, 0.14], key: 0x56688a, keyK: 0.3, haze: 0x0a0e16, air: 'dust', lamp: 'head' }),
  e1890s:      mood({ near: [0.13, 0.11, 0.10], far: [0.16, 0.14, 0.13], key: 0xa08a70, keyK: 0.4, haze: 0x1e1814, air: 'smoke', lamp: 'fire', sat: 0.85, tint: [1.04, 1, 0.93] }),
  e1930s:      mood({ near: [0.13, 0.13, 0.13], far: [0.16, 0.16, 0.18], key: 0x96907e, keyK: 0.45, haze: 0x1c1c1e, air: 'dust', lamp: 'brass', sat: 0.8, tint: [1.03, 1, 0.94] }),
  e1960s:      mood({ near: [0.16, 0.16, 0.14], far: [0.19, 0.19, 0.18], key: 0xa4a088, keyK: 0.45, haze: 0x24241e, air: 'dust', lamp: 'head', tint: [1.02, 1, 0.95] }),
  e1980s:      mood({ near: [0.14, 0.15, 0.17], far: [0.17, 0.19, 0.22], key: 0x8a94a8, keyK: 0.4, haze: 0x1c222c, air: 'dust', lamp: 'fluor', sat: 1.02 }),
  modern:      mood({ near: [0.14, 0.16, 0.19], far: [0.18, 0.20, 0.25], key: 0x8ea4c0, keyK: 0.45, haze: 0x18202c, air: 'dust', lamp: 'cold' }),
});

/** @param {string} name @returns {Mood} */
export function gradeOf(name) {
  const g = /** @type {Record<string, Mood>} */ (GRADES)[name];
  if (!g) throw new Error(`no grade "${name}" (have: ${Object.keys(GRADES).join(' ')})`);
  return g;
}
/** A mood as env overrides, for makeMysteryEnv(stack, { ...gradeEnv('storm'), ... }). @param {string} name */
export function gradeEnv(name) {
  const g = gradeOf(name), sky = g.skyRamp ?? [0x06080d, 0x0c121e, 0x141d2e], last = hexToLinear(sky[sky.length - 1]);
  return {
    sky: { top: hexToLinear(sky[0]), bottom: last, glow: { x: 0.78, y: 0.68, radius: 0.55, color: last.map((c) => c * 0.35) } },
    ambient: { near: g.near, far: g.far, form: 0.35 },
    sun: { dir: g.dir ?? [-0.55, 0.78], color: hexToLinear(g.key ?? 0x6d84a8), intensity: g.keyK ?? 0.5, wrap: 0.35 },
    air: g.air ?? 'dust',
    grade: { saturation: g.sat ?? 1, contrast: g.contrast ?? 1, exposure: g.exposure ?? 1, tint: g.tint ?? [1, 1, 1], dither: 0.02 },
  };
}

// ---- planes and light ------------------------------------------------------------------------------------------------
/** Default 4-plane depth stack (bg2 far -> bg1 mid -> surface play -> fore near) */
export function makeMysteryStack(overrides = {}) {
  return layerStack({
    planes: [
      { name: 'bg1', depth: 0.45, parallax: 0.52, haze: 0.34, detail: 0.72 },
      { name: 'bg2', depth: 0.80, parallax: 0.24, haze: 0.62, detail: 0.45 },
    ],
    near: 1,
    haze: { color: 0x101724, from: 0.18, to: 0.68, daylight: false },
    ...overrides,
  });
}

/**
 * The 5-plane stack the BIOMES are composed for: bg3 (sky, far ridge) -> bg2 -> bg1 -> surface (play) -> fore, with the haze of the
 * chapter's mood. Spacing is logarithmic: near planes slide clearly, far ones hardly. @param {{ grade?: string } & Record<string, any>} [o]
 */
export function makeDeepStack({ grade = 'night', ...overrides } = {}) {
  const g = gradeOf(grade);
  return layerStack({
    planes: [
      { name: 'bg1', depth: 0.30, parallax: 0.62, haze: 0.22, detail: 0.85 },
      { name: 'bg2', depth: 0.60, parallax: 0.34, haze: 0.42, detail: 0.55 },
      { name: 'bg3', depth: 0.90, parallax: 0.14, haze: 0.62, detail: 0.35 },
    ],
    near: 1,
    haze: { color: g.haze ?? 0x101724, from: 0.14, to: 0.6, daylight: false },
    ...overrides,
  });
}

/**
 * Build the deferred-lighting environment. `overrides.grade` may be the NAME of a mood in GRADES; every other key replaces its
 * whole block, as before.
 */
export function makeMysteryEnv(stack, overrides = {}) {
  const { grade, ...rest } = /** @type {any} */ (overrides), named = typeof grade === 'string';
  const base = stack.apply({
    palette: 'mystery',
    litClamp: 0.85,
    sky: {
      top: hexToLinear(0x06080d),
      bottom: hexToLinear(0x141d2e),
      glow: { x: 0.78, y: 0.68, radius: 0.55, color: [0.06, 0.08, 0.12] },
    },
    ambient: {
      near: [0.10, 0.12, 0.17],
      far:  [0.14, 0.18, 0.25],
    },
    sun: {
      dir: [-0.55, 0.78],
      color: LIGHTS.key,
      intensity: 0.52,
      wrap: 0.35,
    },
    rim: { plane: true, gain: 0.85 },
    air: 'rain',
    bloom: { halo: 0, threshold: 0.62, intensity: 0.55 },
    // (wobble bends the contours of a falloff, penumbra softens what a beam or a shelf throws; dither past .02 stipples)
    lights: { dither: 0.02, wobble: 0.5, wobbleScale: 11, penumbra: 0.18, shadowMin: 0.25 },
    ...(named ? gradeEnv(grade) : grade ? { grade } : {}),
    ...rest,
  });
  return withUrlEnv(base);
}

/** the share of bounce a set lamp has: at 1 the engine's GI disc of a spot shows on the wall as a bright round plate */
export const SPOT_GI = 0.22;

/**
 * One light of a set, from a plain record: BIOMES' lights(), OBJECTS' lights() and an episode's `lights` all speak it.
 *   lamp     a hanging or ceiling lamp, a cone down            { x, y, color, k, radius, angle, dir, scatter }
 *   window   light that comes in and lands on the floor        { x, y (sill middle), w, h, floor, color, k }
 *   beam     a hard cone with slats or leaves in it            { x, y, dir, angle, cookie, color, k }
 *   glow     a small pool round a screen, a fire, a dial       { x, y, radius, color, k, flicker }
 *   fill     light from out of view, no core, no fixture       { x, y, radius, aspect, color, k }
 * flicker: 'tube' | 'flame' | 'fail' | 'none'. All of it is a pure function of t; what flickers feeds no bounce, so a room never boils.
 * @param {any} r @param {any} l @param {number} [t]
 */
export function addSetLight(r, l, t = 0) {
  const x = l.x, y = l.y, name = l.id ?? l.name ?? `${l.kind}_${Math.round(x)}_${Math.round(y)}`;
  if (!Number.isFinite(x) || !Number.isFinite(y)) throw new Error(`light "${name}": x and y must be numbers, got ${x}, ${y}`);
  const fl = l.flicker ?? 'none', s = (l.seed ?? Math.round(x * 7 + y * 13)) % 97, k = (l.k ?? l.intensity ?? 1) * flickerAt(fl, t, s), still = fl === 'none';
  const color = lightColor(l.color, l.kind === 'window' ? 'moon' : 'lamp'), more = { important: l.important, on: l.on, z: l.z };
  switch (l.kind) {
    case 'lamp': case 'pendulum':
      r.addLight({ name, x, y, color, intensity: 1.35 * k, radius: l.radius ?? 230, kind: 'spot', dir: l.dir ?? Math.PI / 2, angle: l.angle ?? 54, edge: l.edge ?? 22,
        width: l.width ?? 12, scatter: l.scatter ?? 0.28, front: l.front ?? 8, gi: still ? l.gi ?? SPOT_GI : 0, ...more });
      break;
    case 'beam':
      r.addLight({ name, x, y, color, intensity: 1.5 * k, radius: l.radius ?? 260, kind: 'spot', dir: l.dir ?? 1.2, angle: l.angle ?? 26, edge: l.edge ?? 8,
        width: l.width ?? 18, scatter: l.scatter ?? 0.7, cookie: l.cookie ?? { kind: 'bars', count: 4, width: 0.6 }, front: l.front ?? 0, gi: still ? l.gi ?? 0.15 : 0, ...more });
      break;
    case 'window':
      if (l.floor) {
        addAreaLight(r, { shape: 'rect', x: x - (l.w ?? 60) / 2, y: y - (l.h ?? 60), w: l.w ?? 60, h: l.h ?? 60, edges: 'b', offset: 4, color, intensity: 0.3 * k, radius: l.radius ?? 110,
          floor: l.floor, through: l.through ?? [2, 2], fall: l.fall ?? [0.2, 0.6], sunlight: l.sun ?? 2 });
      } else r.addLight({ name, x, y, color, intensity: 0.45 * k, radius: l.radius ?? 130, soft: true, aspect: l.aspect ?? 0.8, gi: 0.3, scatter: 0, ...more });
      break;
    case 'glow':
      r.addLight({ name, x, y, color, intensity: 0.62 * k, radius: l.radius ?? 70, kind: 'point', soft: l.soft ?? true, aspect: l.aspect ?? 1, scatter: l.scatter ?? 0, gi: still ? l.gi ?? 0.3 : 0, ...more });
      break;
    case 'fill':
      r.addLight({ name, x, y, color, intensity: 0.4 * k, radius: l.radius ?? 190, kind: 'point', soft: true, aspect: l.aspect ?? 0.6, scatter: 0, gi: still ? l.gi ?? 0.35 : 0, ...more });
      break;
    default: throw new Error(`light kind "${l.kind}" (have: lamp pendulum beam window glow fill)`);
  }
}
/** How bright a lamp burns at t, 0..1, in held steps of 1/12 s. @param {string} kind @param {number} t @param {number} [s] seed */
export function flickerAt(kind, t, s = 0) {
  if (kind === 'none' || !kind) return 1;
  const n = Math.floor(t * 12), h = frac(Math.sin((n + s * 31) * 12.9898) * 43758.5453), slow = frac(Math.sin((Math.floor(t / 3) + s * 17) * 78.233) * 43758.5453);
  if (kind === 'flame') return 0.84 + 0.16 * h;
  if (kind === 'tube') return slow > 0.72 && h > 0.6 ? 0.55 : 1;
  if (kind === 'fail') return h > 0.55 ? 1 : h > 0.25 ? 0.5 : 0.18;
  throw new Error(`flicker "${kind}" (have: none flame tube fail)`);
}
const frac = (/** @type {number} */ v) => v - Math.floor(v);

// ---- the palette of a chapter ------------------------------------------------------------------------------------------
/** ramps that live effects are held to step by step: always in the palette, exactly */
const EXACT = [GLOW, RED, RAIN, SALT, TAB_GLOW, MIST, SET_RAMPS.FLAME, SET_RAMPS.INK];
const CHROMA = 1.7;                     // a wrong hue shows before a wrong lightness

/**
 * THE PALETTE OF A CHAPTER: every colour that was baked (and every ramp drawn live), lit the way the renderer lights it, from deep
 * shade to the middle of each lamp's pool, then the `max` entries that hold them best. Call it after the bake, with the layers:
 *   registerPalette(env.palette, fitMysteryPalette(env, { layers: baked.layers, lights: ['lamp', 'cold'] }));
 * Without `layers` it holds all of RAMPS, each a little coarser. Same input, same entries.
 * @param {any} env @param {{ layers?: ReadonlyArray<any> | null, ramps?: ReadonlyArray<ArrayLike<number>>, lights?: ReadonlyArray<any>, exact?: ReadonlyArray<ArrayLike<number>>, max?: number, dims?: ReadonlyArray<number> }} [o]
 *   ramps: colours drawn live (people, movers) · lights: names or linear colours of the chapter's lamps · exact: more ramps to keep to the step
 *   dims: exposures the picture is turned down to (0..1): its colours are held there too
 * @returns {number[]} at most 256 colours
 */
export function fitMysteryPalette(env, o = {}) {
  const max = Math.min(256, o.max ?? 250), lamps = (o.lights ?? ['lamp', 'cold']).map((c) => lightColor(c));
  const m = lightModel({ ...env, palette: null }, {}), dark = m.D.behind;
  /** albedo + place → how many px @type {Map<number, number>} */
  const seen = new Map(), add = (/** @type {number} */ hex, /** @type {number} */ zb, /** @type {number} */ emis, /** @type {number} */ n) => {
    const place = zb >= 247 ? 3 : zb / 255 > 0.85 ? 2 : zb / 255 > dark ? 1 : 0, key = hex * 64 + place * 16 + (emis >> 4);
    seen.set(key, (seen.get(key) ?? 0) + n);
  };
  for (const l of o.layers ?? []) {
    const a = l.albedo, u = l.aux, n = l.width * l.height * 4;
    // (every second px of every second row tells the same colours)
    for (let y = 0; y < l.height; y += 2) for (let x = (y >> 1) & 1; x < l.width; x += 2) { const i = (y * l.width + x) * 4; if (i < n && u[i]) add((a[i] << 16) | (a[i + 1] << 8) | a[i + 2], u[i], u[i + 1], 1); }
  }
  const live = o.ramps ?? (o.layers ? [] : Object.values(RAMPS));
  for (const r of live) for (let i = 0; i < r.length; i++) add(r[i], 107, 0, o.layers ? 60 : 40);
  /** @type {Map<number, number>} the colours asked for → weight */
  const want = new Map(), ask = (/** @type {number} */ hex, /** @type {number} */ w) => want.set(hex, (want.get(hex) ?? 0) + w);
  const P = [
    [{ facing: 'front' }, 1], [{ facing: 'top' }, 0.6], [{ facing: 'key' }, 0.4], [{ facing: 'away' }, 0.5], [{ facing: 'front', sun: 0 }, 0.7], [{ facing: 'down', sun: 0, ao: 0.5 }, 0.3],
  ], U = [[0.1, 1], [0.28, 1], [0.55, 1], [0.95, 1], [1.5, 0.9], [2.3, 0.7], [3.4, 0.4]];
  const zs = [0.46, 0.76, 0.9, 1];
  for (const [key, count] of seen) {
    const hex = Math.floor(key / 64), place = (key >> 4) & 3, emis = (key & 15) / 15, w = Math.sqrt(count), z = zs[place];
    if (place === 3) { ask(shownHex(hex, m, { z: 1 }), w * 1.4); continue; }
    if (emis > 0) { ask(shownHex(hex, m, { z, emis }), w); if (emis > 0.3) continue; }
    for (const [where, k] of P) ask(shownHex(hex, m, { z, .../** @type {any} */ (where) }), w * /** @type {number} */ (k) * (place ? 1.3 : 1));
    if (place) continue;
    for (const c of lamps) for (const [u, k] of U) ask(shownHex(hex, m, { z, facing: 'front', lamp: c.map((/** @type {number} */ v) => v * u) }), w * k * 0.5);
  }
  // what a lamp's beam in the air makes of the commonest tones behind it
  if (env.air && env.air !== 'clean') {
    const top = [...want].sort((a, b) => b[1] - a[1] || a[0] - b[0]).slice(0, 14).map((e) => e[0]);
    for (const c of lamps) for (const r of airRamps(top, env, { lamps: [{ color: c, intensity: 1.35, scatter: 0.3 }], sky: false })) for (const h of r) ask(h, 4);
  }
  if (o.dims?.length) {
    const all = [...want].sort((a, b) => b[1] - a[1] || a[0] - b[0]).slice(0, 700), w1 = all.length ? all[all.length >> 2][1] : 1;
    for (const r of o.exact ?? []) for (let i = 0; i < r.length; i++) all.push([r[i], w1]);
    for (const k of o.dims) for (const [h, w] of all) { const c = [16, 8, 0].map((q) => Math.pow(((h >> q) & 255) / 255, 2.2) * k).map((v) => Math.round(Math.pow(v, 1 / 2.2) * 255)); ask((c[0] << 16) | (c[1] << 8) | c[2], w * 0.5); }
    ask(0x020305, 1e3);
  }
  /** @type {number[]} */
  const out = [], have = new Set(), keep = (/** @type {number} */ h) => { if (!have.has(h)) { have.add(h); out.push(h); } };
  keep(0x05070b);
  for (const r of [...EXACT, ...(o.exact ?? [])]) for (let i = 0; i < r.length; i++) keep(r[i]);
  for (const h of nearestSet([...want], out, max)) keep(h);
  return out.slice(0, 256);
}

/** The colours that hold a weighted cloud best beside those that are fixed: farthest first, then four rounds of settling. */
function nearestSet(/** @type {[number, number][]} */ cloud, /** @type {number[]} */ fixed, /** @type {number} */ max) {
  cloud.sort((a, b) => b[1] - a[1] || a[0] - b[0]);
  const N = cloud.length, L = new Float64Array(N * 3), W = new Float64Array(N), near = new Float64Array(N).fill(1e9), own = new Int32Array(N).fill(-1);
  const put = (/** @type {number} */ h, /** @type {Float64Array} */ A, /** @type {number} */ i) => { const q = hexToOklab(h); A[i * 3] = q[0]; A[i * 3 + 1] = q[1] * CHROMA; A[i * 3 + 2] = q[2] * CHROMA; };
  cloud.forEach((c, i) => { put(c[0], L, i); W[i] = Math.pow(c[1], 0.3); });
  const C = new Float64Array((max + 1) * 3);
  let n = 0;
  const take = () => { for (let i = 0; i < N; i++) { const a = L[i * 3] - C[n * 3], b = L[i * 3 + 1] - C[n * 3 + 1], c = L[i * 3 + 2] - C[n * 3 + 2], d = a * a + b * b + c * c; if (d < near[i]) { near[i] = d; own[i] = n; } } n++; };
  for (const h of fixed) { put(h, C, n); take(); }
  const first = n;
  while (n < max) {
    let best = -1, far = 1e-5;
    for (let i = 0; i < N; i++) { const v = near[i] * W[i]; if (v > far) { far = v; best = i; } }
    if (best < 0) break;
    C[n * 3] = L[best * 3]; C[n * 3 + 1] = L[best * 3 + 1]; C[n * 3 + 2] = L[best * 3 + 2];
    take();
  }
  const S = new Float64Array(n * 4);
  for (let round = 0; round < 4; round++) {
    S.fill(0);
    for (let i = 0; i < N; i++) { const k = own[i], w = cloud[i][1]; S[k * 4] += L[i * 3] * w; S[k * 4 + 1] += L[i * 3 + 1] * w; S[k * 4 + 2] += L[i * 3 + 2] * w; S[k * 4 + 3] += w; }
    for (let k = first; k < n; k++) if (S[k * 4 + 3] > 0) for (let c = 0; c < 3; c++) C[k * 3 + c] = S[k * 4 + c] / S[k * 4 + 3];
    if (round < 3) for (let i = 0; i < N; i++) { let d0 = 1e9, at = 0; for (let k = 0; k < n; k++) { const a = L[i * 3] - C[k * 3], b = L[i * 3 + 1] - C[k * 3 + 1], c = L[i * 3 + 2] - C[k * 3 + 2], d = a * a + b * b + c * c; if (d < d0) { d0 = d; at = k; } } own[i] = at; }
  }
  /** @type {number[]} */
  const out = [];
  for (let k = first; k < n; k++) out.push(oklabToHex(C[k * 3], C[k * 3 + 1] / CHROMA, C[k * 3 + 2] / CHROMA));
  return out;
}

/** Register the channel's palette before a bake: all of RAMPS and `extraRamps`, lit. fitMysteryPalette() after the bake is finer. */
export function registerMysteryPalette(env, name = 'mystery', extraRamps = [], o = {}) {
  const ramps = [...Object.values(RAMPS), ...extraRamps.map((/** @type {any} */ r) => (Array.isArray(r) ? r : rampFrom(r.anchors, r.steps, r)))];
  registerPalette(name, fitMysteryPalette(env, { ...o, ramps }));
}
