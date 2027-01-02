// Cover "Sites and Night Shifts", 320 x 180 (or 180 x 180) dots: the gate of a site at night. One lit guard hut, the fence, the road in, a mast. The guard and his torch are laid by night_shift.py.
import * as P from '../../../pixelcore/sets/palette.js';
import { createMysteryFilm } from '../../../pixelcore/sets/film.js';
import { createSpace, spaceStack } from '../../../pixelcore/sets/scene3d.js';
const q = new URLSearchParams(location.search), W = Number(q.get('w') ?? 320), H = 180, GRADE = 'moonlit', HY = 104, PPM = 30, EYE = 1.6, F = 190, OFF = Number(q.get('off') ?? 0);
const space = createSpace({ rig: 'openLand', W, H, worldW: W, worldH: H, ground: Math.round(HY + EYE * PPM), grade: GRADE, seed: 5, hero: PPM * 1.75, f: F, horizon: HY / H, air: [16, 90] });
const L = space.lane, C = W / 2 / space.ppm + OFF;
function build(s) {
  s.sky({ clouds: 0.3, stars: 0.05, moon: false });
  const grass = 'snow';
  s.floor({ x0: C - 90, x1: C + 90, z0: 0.4, z1: 120, mat: grass });
  s.floor({ poly: [[C - 0.6, 0.4], [C + 4.2, 0.4], [C + 4.2, 60], [C - 0.6, 60]], y: 0.01, mat: 'asphalt', wet: 0.55 });
  s.ridge({ z: 110, h: 13, kind: 'forest', seed: 3 }); s.ridge({ z: 60, h: 8, kind: 'forest', seed: 9 });
  // the site behind the fence: two dark blocks, a mast
  s.box({ x: C + 9, z: 34, w: 15, d: 9, h: 6.4, mat: 'concrete', decals: { front: [0, 1, 2, 3, 4].map((i) => ({ kind: 'window', u0: 1.2 + i * 2.7, u1: 2.8 + i * 2.7, v0: 3.9, v1: 5.1, lit: i === 3 ? 'GLOW' : false })) } });
  s.box({ x: C - 7, z: 40, w: 9, d: 8, h: 4.2, mat: 'concrete' });
  // the fence with its gate standing open over the road
  const zf = 11.5; for (const [a, b] of [[C - 24, C - 1], [C + 4.6, C + 26]]) s.fence({ from: [a, zf], to: [b, zf], h: 2.5, kind: 'mesh', every: 2.3, mat: 'iron' });
  // the guard hut: his lit window toward us
  const hx = C - 4.1, hz = 8.2;
  s.box({ x: hx, z: hz, w: 3.1, d: 2.4, h: 2.5, mat: { k: 'plank', ramp: 'SLATE', tone: 2.6 }, decals: { front: [{ kind: 'window', u0: 0.35, u1: 2.1, v0: 1.0, v1: 2.05, lit: 'GLOW' }], right: [{ kind: 'door', u0: 0.9, u1: 1.8, v0: 0, v1: 2.05, lit: 'GLOW', pane: true }] } });
  s.box({ x: hx, z: hz, y: 2.5, w: 3.9, d: 3.2, h: 0.2, mat: 'ironLight' });
  s.lamp({ x: hx - 0.3, y: 1.5, z: hz - 1.9, kind: 'bulb', fixture: false, color: 'lamp', k: 1.5, r: 5, shadow: false });
  s.lamp({ x: C + 5, y: 4.6, z: 11, kind: 'down', color: 'cold', k: 2, r: 9, angle: 60 });
  s.lamp({ kind: 'sun', dir: [-0.6, -0.5, -0.28], color: 'moon', k: 0.35 });
}
await createMysteryFilm({
  width: W, height: H, worldW: W, worldH: H, seed: 7, duration: 10, stack: spaceStack({ grade: GRADE }), envOverrides: { ...P.gradeEnv(GRADE), air: 'clean' }, cameraKeys: [{ t: 0, x: 0, y: 0 }, { t: 10, x: 0, y: 0 }],
  paintWorld({ layers }) { build(space); space.bake(layers.space); },
  buildPalette({ env }) { return P.fitMysteryPalette(env, { layers: [], ramps: [P.RAMPS.GLOW], exact: [space.colors(env, { max: 120 })] }); },
  setupScene() { return { onBaked({ renderer, layer }) { space.attach(renderer, layer('space')); }, reset() {}, update() {}, render(r, t) { space.render(r, { camX: 0, camY: 0, t, defocus: 0 }); space.lights(r, { camX: 0, camY: 0, t }); } }; },
});
