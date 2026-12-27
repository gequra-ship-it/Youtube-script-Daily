// @ts-check
// Miya's Exit Interview — Canonical Pixelcore Palette, Character Rows & Lighting Presets
// Palette follows mystery/tools/art_spec.md:
//   Dark slate (#07090d, #141a24, #2b3040)
//   Warm brass (#8a6a3b, #c9a46a, #e3b566, #e8d9b8)
//   Muted crimson accent (#a5322a) + cold brine/telemetry accents.

import {
  buildPalette, registerPalette, rampFrom, litRamp, mixRamps,
  hexToLinear, withUrlEnv, layerStack,
} from '../engine/pixelcore.js';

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
export const RAIN     = [0x3c4d66, 0x647a96, 0x94acc4, 0xc8d8e6];
export const SALT     = [0x5a6572, 0x8894a0, 0xb8c2cc, 0xdce2e8];
export const TAB_GLOW = [0x1e4a5a, 0x488ca0, 0x8cd0dc, 0xd8f4f8];

export const LIGHT_COLORS = Object.freeze({
  key:   hexToLinear(0x6d84a8),
  brass: hexToLinear(0xe8be70),
  lamp:  hexToLinear(0xd8a85c),
  head:  hexToLinear(0xf2e4c4),
  red:   hexToLinear(0xd83c30),
  tab:   hexToLinear(0x68c4d8),
  amber: hexToLinear(0xb87638),
  fluor: hexToLinear(0xb8d4dc),
});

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

/** Build the canonical deferred-lighting environment for Miya's Exit Interview */
export function makeMysteryEnv(stack, overrides = {}) {
  const base = stack.apply({
    palette: 'mystery',
    litClamp: 0.85,
    sky: {
      top: hexToLinear(0x06080d),
      bottom: hexToLinear(0x141d2e),
      glow: { x: 0.78, y: 0.68, radius: 0.55, color: [0.06, 0.08, 0.12] },
    },
    ambient: {
      near: [0.09, 0.11, 0.16],
      far:  [0.14, 0.18, 0.25],
    },
    sun: {
      dir: [-0.55, 0.78],
      color: LIGHT_COLORS.key,
      intensity: 0.52,
      wrap: 0.35,
    },
    rim: { plane: true, gain: 0.85 },
    air: 'rain',
    bloom: { halo: 0, threshold: 0.62, intensity: 0.55 },
    lights: { dither: 0.015, wobble: 0.25 },
    ...overrides,
  });
  return withUrlEnv(base);
}

/** Register the channel's 256-color lit palette (includes exact ramps for water/mist/glow) */
export function registerMysteryPalette(env, name = 'mystery', extraRamps = []) {
  const sunMax = LIGHT_COLORS.key.map((c) => c * 0.55 * 1.4);
  const brassMid = LIGHT_COLORS.brass.map((c) => c * 1.3 * 1.8);
  const brassCore = LIGHT_COLORS.brass.map((c) => c * 1.45 * 2.8);
  const redLit = LIGHT_COLORS.red.map((c) => c * 0.9 * 1.8);
  const slice = (r, lo, hi) => r.slice(lo, hi);
  const litOpt = { steps: 5, from: 0, to: 1, litClamp: env.litClamp ?? 0.85, fill: env.ambient?.near ?? [0.09, 0.11, 0.16] };
  const farFill = env.ambient?.far ?? [0.14, 0.18, 0.25];

  registerPalette(name, buildPalette({
    exact: [GLOW, RED, RAIN, SALT, TAB_GLOW, MIST, BRINE],
    ramps: [
      SLATE, BRICK, TIMBER, STONE, BRONZE, TARP, FOLIAGE, PAPER,
      ...Object.values(RESEARCHER_ROW.colors),
      ...mixRamps(
        [slice(SLATE, 1, 5), slice(BRICK, 1, 5), slice(TIMBER, 1, 5), slice(STONE, 1, 6), slice(BRONZE, 1, 6), slice(TARP, 1, 5)],
        [sunMax, brassMid],
        litOpt,
      ),
      litRamp(slice(STONE, 2, 6), brassCore, { ...litOpt, steps: 7 }),
      litRamp(slice(BRONZE, 2, 6), brassCore, { ...litOpt, steps: 7 }),
      litRamp(slice(BRICK, 1, 5), brassCore, { ...litOpt, steps: 6 }),
      litRamp(slice(SLATE, 1, 5), redLit, { ...litOpt, steps: 4 }),
      litRamp(slice(SLATE, 1, 5), sunMax, { steps: 4, from: 0, to: 1, litClamp: litOpt.litClamp, fill: farFill, fog: hexToLinear(0x101724), fogAmount: 0.58 }),
      litRamp(slice(BRICK, 1, 5), sunMax, { steps: 4, from: 0, to: 1, litClamp: litOpt.litClamp, fill: farFill, fog: hexToLinear(0x101724), fogAmount: 0.40 }),
      ...extraRamps,
    ],
    merge: 0.015,
  }));
}
