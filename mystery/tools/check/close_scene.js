// The stage of close_check.mjs: one layout, nobody in it, the camera at two places (paragraph 1 and 2). ?kind= &layout= &grade= &weather= &cones=0
import { runEpisode } from '../../pixelcore/sets/episode.js';
const q = new URLSearchParams(globalThis.location?.search ?? ''), at = [240, 720];
await runEpisode({ slug: 'close_check', seed: 4711, chapters: { 1: {
  grade: q.get('grade') ?? 'moonlit', worldW: 1440, minShots: 1, paras: [1, 2], people: [],
  biome: { kind: q.get('kind'), layout: q.get('layout') ?? undefined, ...(q.get('weather') ? { weather: q.get('weather') } : {}) },
  rows: at.map((x, i) => ({ p: i + 1, type: 'drift', x, dx: 1 })),
  ...(q.get('cones') === '0' ? { env: { lights: { dither: 0, scatter: { seam: 0 }, wobble: 0.5, wobbleScale: 11, penumbra: 0.18, shadowMin: 0.25, budget: 16 } } } : {}),
} } });
