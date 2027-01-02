// @ts-check
// The page of shoot.mjs: one still place at the dots of the thumbnail (320 x 180 and larger), or one shot of a chapter. Copied beside the engine when it runs.
const Q = /** @type {any} */ (globalThis).__thumb;
import { createLife, createWind } from './engine/pixelcore.js';
import * as P from './sets/palette.js';
import { createMysteryFilm } from './sets/film.js';
import { createSpace, spaceStack, KIT, dress } from './sets/scene3d.js';
if (Q.chapter) {
  const { runEpisode } = await import('./sets/episode.js'), c = Q.chapter;
  await runEpisode({ slug: 'thumb', seed: c.seed ?? 7, objects: {}, chapters: { 1: { rows: [{ p: 1, type: 'hold', on: 'eye', size: 'wide', len: 8 }], ...c, marks: { eye: c.look ?? [240, 160], ...c.marks } } } });
} else {
  const s = Q.stage, W = s.W ?? 320, H = s.H ?? 180, grade = s.grade ?? 'night', g = globalThis;
  const space = createSpace({ rig: s.rig ?? 'room', W, H, worldW: W, worldH: H, ground: s.ground ?? 150, grade, seed: s.seed ?? 5, hero: s.hero ?? 78, f: s.f ?? 300, horizon: s.horizon ?? 0.5, air: s.air ?? [9, 26], ...(s.ambient ? { ambient: s.ambient } : {}), ...(s.outdoor === undefined ? {} : { outdoor: s.outdoor }) });
  const made = await import(/** @type {any} */ (s.build)), kit = { KIT, dress, RAMPS: P.RAMPS, P, spec: s, W, H, core: Q.core };
  await createMysteryFilm({
    width: W, height: H, worldW: W, worldH: H, seed: s.seed ?? 5, duration: 10, stack: spaceStack({ grade, ...(s.stack ?? {}) }), envOverrides: { ...P.gradeEnv(grade), air: s.haze ?? 'clean', ...(s.env ?? {}) },
    cameraKeys: [{ t: 0, x: 0, y: 0 }, { t: 10, x: 0, y: 0 }],
    paintWorld({ layers }) { made.default(space, kit); space.bake(layers.space); },
    buildPalette({ env }) { return P.fitMysteryPalette(env, { layers: [], ramps: made.ramps?.(kit) ?? [], exact: [space.colors(env, { max: 170 }), ...(made.exact?.(kit) ?? [])] }); },
    setupScene({ stack, seed, camera }) {
      const life = createLife({ wind: createWind({ x: 0, gust: 0, seed }), view: [W, H], seed, layers: stack });
      const now = made.live?.(space, kit, life);
      return { onBaked(/** @type {any} */ { renderer, layer }) { space.attach(renderer, layer('space')); }, reset() { life.reset(); }, update(/** @type {number} */ dt, /** @type {number} */ t) { life.update(dt, camera); now?.update?.(dt, t); },
        render(/** @type {any} */ r, /** @type {number} */ t) { space.render(r, { camX: 0, camY: 0, t, defocus: s.defocus ?? 0 }); space.lights(r, { camX: 0, camY: 0, t }); now?.draw?.(r, t); } };
    },
  });
  void g;
}
